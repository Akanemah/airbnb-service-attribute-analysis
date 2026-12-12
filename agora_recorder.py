"""
agora_recorder — record what an agora agent pipeline does, for replay in Agent Chain Replay.

Usage:
    python agora_recorder.py claims.py -o trace.json
    python agora_recorder.py claims.py -o trace.json --stub-llm stub_responses.json

The script is run as __main__ (so its own `if __name__ == "__main__":` block drives it).
The recorder patches agora.agent at class level before the script imports it, so the
pipeline code itself is unchanged. Recorded events:

    run_start / run_end            controller.run() boundaries
    iteration                      a new pass of the controller's while-loop
    check                          agent.can_execute() and its result
    start / end / error            agent.execute()
    read / write / take            Blackboard access (actor = agent or "controller")
    llm_request / llm_response     llm_provider.complete() (prompt and response text)
    tool_call / tool_result        a ToolAgent's tool function (if exposed as agent.tool)
    input_needed                   agent.needs_human_input() returned a request

--stub-llm takes a JSON object {agent_name: response_text}. Every provider call made
inside that agent returns the canned text instead of calling the API (no key needed).
"""
import argparse
import json
import os
from pathlib import Path
import runpy
import sys
import time
import traceback
from contextlib import contextmanager


def _jsonable(value, limit=20000):
    try:
        json.dumps(value)
        out = value
    except (TypeError, ValueError):
        out = repr(value)
    if isinstance(out, str) and len(out) > limit:
        out = out[:limit] + f"... [truncated {len(out) - limit} chars]"
    return out


class Recorder:
    def __init__(self, stub=None):
        self.events = []
        self.t0 = time.perf_counter()
        self.actor_stack = ["controller"]
        self.stub = stub or {}
        self.iteration = 0

    @property
    def actor(self):
        return self.actor_stack[-1]

    def emit(self, type_, **fields):
        ev = {"seq": len(self.events), "t": round((time.perf_counter() - self.t0) * 1000, 2),
              "type": type_, "actor": self.actor, "iteration": self.iteration}
        ev.update({k: _jsonable(v) for k, v in fields.items()})
        self.events.append(ev)
        return ev

    @contextmanager
    def acting(self, name):
        self.actor_stack.append(name)
        try:
            yield
        finally:
            self.actor_stack.pop()

    # ------------------------------------------------------------------ patching
    def install(self):
        import agora.agent as A
        rec = self

        # Blackboard ------------------------------------------------------------
        bb_init, bb_get, bb_update, bb_take = (A.Blackboard.__init__, A.Blackboard.get,
                                               A.Blackboard.update, A.Blackboard.take)

        def init(self, data):
            bb_init(self, data)
            rec.emit("blackboard_init", data=dict(data))

        def get(self, key, default=None):
            value = bb_get(self, key, default)
            rec.emit("read", slot=key, value=value, empty=value is None)
            return value

        def update(self, key, value):
            bb_update(self, key, value)
            rec.emit("write", slot=key, value=value)

        def take(self, key):
            value = bb_take(self, key)
            rec.emit("take", slot=key, value=value)
            return value

        A.Blackboard.__init__, A.Blackboard.get = init, get
        A.Blackboard.update, A.Blackboard.take = update, take

        # Controller --------------------------------------------------------------
        add_agent, stream_events, run = (A.Controller.add_agent, A.Controller.stream_events,
                                         A.Controller.run)

        def wrapped_add_agent(self, agent):
            rec.wrap_agent(agent)
            if not hasattr(rec, "_controllers"):
                rec._controllers = []
            if self not in rec._controllers:
                rec._controllers.append(self)
            add_agent(self, agent)

        def wrapped_stream(self, max_iterations=5):
            # Mirror the controller's own iteration count: a pass starts each time the
            # while-condition (a read of the solution topic by the controller) succeeds.
            gen = stream_events(self, max_iterations=max_iterations)
            sent = None
            while True:
                try:
                    event = gen.send(sent) if sent is not None else next(gen)
                except StopIteration:
                    return
                if event.get("type") == "input_needed":
                    rec.emit("input_needed", agent=event.get("agent"), request=event)
                sent = yield event

        def wrapped_run(self, max_iterations=5):
            rec.emit("run_start", solution_topic=self.solution_topic,
                     agents=[a.name for a in self.agents], max_iterations=max_iterations)
            try:
                return run(self, max_iterations=max_iterations)
            finally:
                rec.emit("run_end", solution=bb_get(self.blackboard, self.solution_topic),
                         solved=bb_get(self.blackboard, self.solution_topic) is not None)

        A.Controller.add_agent = wrapped_add_agent
        A.Controller.stream_events = wrapped_stream
        A.Controller.run = wrapped_run

        # Detect controller-loop iterations from the while-condition read.
        orig_get = A.Blackboard.get

        def get_with_iter(self, key, default=None):
            for c in getattr(rec, "_controllers", []):
                if c.blackboard is self and key == c.solution_topic and rec.actor == "controller":
                    value = bb_get(self, key, default)
                    if value is None:
                        rec.iteration += 1
                        rec.emit("iteration", n=rec.iteration)
                    rec.emit("read", slot=key, value=value, empty=value is None, loop_guard=True)
                    return value
            return orig_get(self, key, default)

        A.Blackboard.get = get_with_iter

    def wrap_agent(self, agent):
        rec = self
        cls = type(agent).__name__
        can, exe, hum = agent.can_execute, agent.execute, agent.needs_human_input

        def can_execute(blackboard):
            with rec.acting(agent.name):
                ok = bool(can(blackboard))
                rec.emit("check", agent=agent.name, result=ok)
            return ok

        def needs_human_input(blackboard):
            with rec.acting(agent.name):
                return hum(blackboard)

        def execute(blackboard, user_input=None):
            with rec.acting(agent.name):
                rec.emit("start", agent=agent.name, user_input=user_input)
                t = time.perf_counter()
                try:
                    out = exe(blackboard, user_input=user_input)
                except Exception as e:
                    rec.emit("error", agent=agent.name, message=str(e),
                             traceback=traceback.format_exc())
                    raise
                rec.emit("end", agent=agent.name,
                         ms=round((time.perf_counter() - t) * 1000, 2))
                return out

        agent.can_execute, agent.execute, agent.needs_human_input = can_execute, execute, needs_human_input
        llm0 = getattr(agent, "llm_provider", None)
        rec.emit("agent_added", agent=agent.name, cls=cls,
                 provider=type(llm0).__name__ if llm0 else None,
                 system=getattr(llm0, "system", None),
                 model=getattr(llm0, "model", None))

        # Providers are often shared between agents (one ClaudeLLMProvider for the team),
        # so wrap each provider object once and attribute calls to whichever agent is acting.
        llm = getattr(agent, "llm_provider", None)
        if llm is not None and not getattr(llm, "_agora_recorded", False):
            complete = llm.complete

            def wrapped_complete(messages, *args, **kwargs):
                who = rec.actor
                prompt = messages[-1]["content"] if messages else ""
                rec.emit("llm_request", agent=who, prompt=prompt)
                t = time.perf_counter()
                if who in rec.stub:
                    response, stubbed = rec.stub[who], True
                else:
                    response, stubbed = complete(messages, *args, **kwargs), False
                rec.emit("llm_response", agent=who, response=response, stubbed=stubbed,
                         ms=round((time.perf_counter() - t) * 1000, 2))
                return response

            llm.complete = wrapped_complete
            llm._agora_recorded = True

        # ToolAgent: record calls to its tool function
        tool = getattr(agent, "tool", None)
        if callable(tool) and not getattr(tool, "_agora_recorded", False):
            tool_name = getattr(tool, "__name__", type(tool).__name__)

            def wrapped_tool(*args, **kwargs):
                rec.emit("tool_call", agent=rec.actor, tool=tool_name, args=list(args), kwargs=kwargs)
                t = time.perf_counter()
                try:
                    result = tool(*args, **kwargs)
                except Exception as e:
                    rec.emit("tool_error", agent=rec.actor, tool=tool_name, message=str(e))
                    raise
                rec.emit("tool_result", agent=rec.actor, tool=tool_name, result=result,
                         ms=round((time.perf_counter() - t) * 1000, 2))
                return result

            wrapped_tool._agora_recorded = True
            try:
                agent.tool = wrapped_tool
            except AttributeError:
                pass

    def dump(self, path, script, status):
        with open(script, encoding="utf-8") as f:
            source = f.read()
        trace = {
            "format": "agora-trace/1",
            "script": os.path.basename(script),
            "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "status": status,
            "stubbed_agents": sorted(self.stub),
            "source": source,
            "events": self.events,
        }
        with open(path, "x", encoding="utf-8") as f:
            json.dump(trace, f, indent=1, ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script", help="agora pipeline script, run as __main__")
    ap.add_argument("-o", "--out", default="trace.json")
    ap.add_argument("--stub-llm", help="JSON file {agent_name: canned response}")
    args = ap.parse_args()

    if Path(args.out).exists():
        raise FileExistsError(f"Preserving existing trace; ask before replacing it: {args.out}")

    stub = None
    if args.stub_llm:
        with open(args.stub_llm, encoding="utf-8") as f:
            stub = json.load(f)
        os.environ.setdefault("ANTHROPIC_API_KEY", "stub")
        os.environ.setdefault("OPENAI_API_KEY", "stub")

    rec = Recorder(stub)
    sys.path.insert(0, os.path.dirname(os.path.abspath(args.script)))
    # Install patches before running the target, including from a source checkout.
    framework_root = Path(__file__).resolve().parent / "agora"
    if (framework_root / "agora" / "__init__.py").is_file():
        sys.path.insert(0, str(framework_root))
    rec.install()
    status = "ok"
    try:
        runpy.run_path(args.script, run_name="__main__")
    except Exception as e:
        status = f"failed: {e}"
        traceback.print_exc()
    finally:
        rec.dump(args.out, args.script, status)
        print(f"Recorded {len(rec.events)} events -> {args.out} ({status})")


if __name__ == "__main__":
    main()
