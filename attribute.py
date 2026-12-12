"""Discover Airbnb service attributes and report associated review sentiment."""

import logging
from collections import Counter
from functools import wraps
from pathlib import Path
import sys
import time

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
# Support the Agora source checkout bundled with this project.
if (BASE_DIR / "agora" / "agora" / "__init__.py").is_file():
    sys.path.insert(0, str(BASE_DIR / "agora"))

from agora.agent import AgentError, Blackboard, Controller
from agora.llm import ClaudeLLMProvider
from agora.logs import configure_logging, trace
from agora.roles import TaskAgent, check_and_write_outputs
from agora.specs import load_agent
from agora.tools import tool
import tools

CLAUDE_HAIKU = "claude-haiku-4-5-20251001"
CLAUDE_SONNET = "claude-sonnet-5-5"

# The functions in tools.py are not decorated for Agora registration.
tool(tools.prepare_reviews)
tool(tools.model_topics)


def llm_lightweight(max_tokens=4096):
    return ClaudeLLMProvider(model=CLAUDE_HAIKU, max_tokens=max_tokens)


def llm_complex(max_tokens=4096):
    return ClaudeLLMProvider(model=CLAUDE_SONNET, max_tokens=max_tokens)


@tool
def classify_sentiment(reviews):
    """Return compound scores in input order, as required by the YAML agent."""
    if "comments" not in reviews.columns:
        raise ValueError("Reviews must have a comments column.")
    if not reviews["comments"].map(lambda text: isinstance(text, str)).all():
        raise ValueError("Review comments must all be text.")
    if reviews.empty:
        return []
    return tools.classify_sentiment(reviews)["compound"].tolist()


@tool
def calculate_attribute_sentiment(sentiments, theta, service_attributes):
    """Compute topic-weighted sentiment, prevalence, and the overall baseline."""
    scores = np.asarray(sentiments, dtype=float)
    weights = np.asarray(theta, dtype=float)
    if scores.ndim != 1 or scores.size == 0:
        raise ValueError("Sentiments must be a nonempty list of compound scores.")
    if weights.ndim != 2 or weights.shape[0] != scores.size or weights.shape[1] == 0:
        raise ValueError("Topic rows must align with sentiment rows.")
    if not np.isfinite(scores).all() or not np.isfinite(weights).all():
        raise ValueError("Scores and topic weights must be finite.")
    if (np.abs(scores) > 1).any():
        raise ValueError("Compound scores must be between -1 and 1.")
    if (weights < 0).any() or not np.allclose(weights.sum(axis=1), 1):
        raise ValueError("Topic weights must be nonnegative and sum to one per review.")
    overall = float(scores.mean())
    results = {}
    seen = set()
    for topic_id, attribute in service_attributes.items():
        index = int(topic_id)
        if str(index) != str(topic_id) or not 0 <= index < weights.shape[1] or index in seen:
            raise ValueError(f"Invalid or duplicate topic ID: {topic_id}")
        seen.add(index)
        topic_weights = weights[:, index]
        total = float(topic_weights.sum())
        sentiment = float(np.dot(topic_weights, scores) / total) if total else None
        results[topic_id] = {
            "attribute": attribute,
            "sentiment": sentiment,
            "share": total / scores.size,
            "sentiment_gap": sentiment - overall if sentiment is not None else None,
        }
    return {"attribute_sentiments": results, "overall_sentiment": overall}


class ValidatedScreeningAgent(TaskAgent):
    """Publish screening decisions only after they partition the input topic IDs."""

    def execute(self, blackboard, user_input=None):
        inputs = {slot: blackboard.get(slot) for slot in self.in_slots}
        messages = [{"role": "user", "content": self.prompt.format(**inputs)}]
        expected = {str(topic_id) for topic_id in inputs["topic_words"]}
        for attempt in range(3):
            response = self.llm_provider.complete(messages)
            result = self.parser.parse(response)
            if not result["json"]:
                raise AgentError(f"{self.name}: expected a ```json block in the response")
            outputs = result["json"][0]
            if not isinstance(outputs, dict):
                raise AgentError(f"{self.name}: expected a dict of outputs")
            kept = outputs.get("service_attributes")
            rejected = outputs.get("rejected_topics")
            if not isinstance(kept, dict) or not isinstance(rejected, dict):
                raise AgentError(
                    f"{self.name}: service_attributes and rejected_topics must be objects")
            kept_ids = {str(topic_id) for topic_id in kept}
            rejected_ids = {str(topic_id) for topic_id in rejected}
            overlap = sorted(kept_ids & rejected_ids)
            missing = sorted(expected - (kept_ids | rejected_ids))
            unexpected = sorted((kept_ids | rejected_ids) - expected)
            if not overlap and not missing and not unexpected:
                check_and_write_outputs(self.name, blackboard, outputs, self.out_slots)
                trace(self.name, inputs, outputs)
                return
            details = (f"overlapping IDs {overlap}; missing IDs {missing}; "
                       f"unexpected IDs {unexpected}")
            if attempt == 2:
                raise AgentError(
                    f"{self.name}: invalid topic coverage after 3 attempts: {details}")
            correction = (f"Correct {details}; return every supplied topic ID in exactly "
                          "one of service_attributes or rejected_topics and add no IDs.")
            print(f"{self.name} retry {attempt + 1}/2: {correction}", flush=True)
            messages.extend([{"role": "assistant", "content": response},
                             {"role": "user", "content": correction}])


def _add_progress(agent, number):
    """Wrap execution without changing the controller or reading other agents' outputs."""
    execute = agent.execute

    @wraps(execute)
    def execute_with_progress(blackboard, user_input=None):
        print(f"[{number}/7] {agent.name} running...", flush=True)
        started = time.perf_counter()
        try:
            result = execute(blackboard, user_input=user_input)
        except Exception:
            print(f"[{number}/7] {agent.name} failed after "
                  f"{time.perf_counter() - started:.2f}s", flush=True)
            raise
        print(f"[{number}/7] {agent.name} finished in "
              f"{time.perf_counter() - started:.2f}s", flush=True)
        outputs = {slot: blackboard.get(slot) for slot in agent.out_slots}
        if agent.name == "DataPreparation":
            for step, count in outputs["cleaning_stats"].items():
                print(f"  {step}: {count}", flush=True)
        elif agent.name == "TopicModeling":
            print(f"  theta shape: {outputs['theta'].shape}", flush=True)
            for topic_id, words in outputs["topic_words"].items():
                print(f"  Topic {topic_id}: {', '.join(words[:5])}", flush=True)
        elif agent.name == "AttributeLabeler":
            for topic_id, label in outputs["attributes"].items():
                print(f"  Topic {topic_id}: {label}", flush=True)
        elif agent.name == "ThemeScreening":
            for topic_id, label in outputs["service_attributes"].items():
                print(f"  Kept {topic_id}: {label}", flush=True)
            for topic_id, reason in outputs["rejected_topics"].items():
                print(f"  Rejected {topic_id}: {reason}", flush=True)
        elif agent.name == "SentimentClassifier":
            scores = np.asarray(outputs["sentiments"], dtype=float)
            print(f"  Scores: {scores.size}", flush=True)
            if scores.size:
                print(f"  Mean: {scores.mean()}; positive (>= 0.05): "
                      f"{100 * np.mean(scores >= 0.05):.2f}%; negative (<= -0.05): "
                      f"{100 * np.mean(scores <= -0.05):.2f}%", flush=True)
        elif agent.name == "SentimentByAttribute":
            print(f"  Overall sentiment: {outputs['overall_sentiment']}", flush=True)
            rows = sorted(outputs["attribute_sentiments"].items(),
                          key=lambda item: (item[1]["sentiment_gap"] is None,
                                            item[1]["sentiment_gap"] or 0))
            for topic_id, row in rows:
                print(f"  Topic {topic_id} ({row['attribute']}): "
                      f"sentiment={row['sentiment']}, share={row['share']}, "
                      f"gap={row['sentiment_gap']}", flush=True)
        elif agent.name == "HostReport":
            for item in outputs["insights"]:
                print(f"  {item['insight']}", flush=True)
        return result

    agent.execute = execute_with_progress


def warn_topic_coverage(blackboard):
    """Warn if screening omits, duplicates, or invents topic IDs."""
    expected = {str(topic_id) for topic_id in blackboard.get("topic_words", {})}
    kept = blackboard.get("service_attributes", {})
    rejected = blackboard.get("rejected_topics", {})
    counts = Counter(str(topic_id) for topic_id in list(kept) + list(rejected))
    missing = expected - counts.keys()
    unexpected = counts.keys() - expected
    duplicates = {topic_id for topic_id, count in counts.items() if count != 1}
    if missing or unexpected or duplicates:
        print("WARNING: screening must cover every topic ID exactly once. "
              f"Missing: {sorted(missing)}; unexpected: {sorted(unexpected)}; "
              f"duplicates: {sorted(duplicates)}", flush=True)
        return False
    print(f"Topic coverage check passed for {len(expected)} topics.", flush=True)
    return True


def build_team(corpus_file=None, num_topics=15, stopwords=None):
    """Load the seven agent specifications in dependency order."""
    if isinstance(num_topics, bool) or not isinstance(num_topics, int) or num_topics < 1:
        raise ValueError("num_topics must be a positive integer.")
    corpus_path = Path(corpus_file) if corpus_file is not None else Path("data/reviews.csv")
    if not corpus_path.is_absolute():
        corpus_path = BASE_DIR / corpus_path
    if not corpus_path.is_file():
        raise FileNotFoundError(corpus_path)
    if stopwords is None:
        comments = pd.read_csv(corpus_path, usecols=["comments"])["comments"]
        stopwords = tools.build_stopwords(comments)
    blackboard = Blackboard({
        "corpus_file": str(corpus_path),
        "num_topics": num_topics,
        "stopwords": list(stopwords),
    })
    controller = Controller(blackboard, "insights")
    for number, (filename, provider) in enumerate([
        ("data_preparation.yaml", None),
        ("topic_modeling.yaml", None),
        ("theme_labeler.yaml", llm_lightweight()),
        ("theme_screening.yaml", llm_lightweight()),
        ("sentiment_classifier.yaml", None),
        ("sentiment_by_attribute.yaml", None),
        ("host_report.yaml", llm_complex()),
    ], 1):
        agent = load_agent(BASE_DIR / "agents" / filename, provider)
        if filename == "theme_screening.yaml":
            agent = ValidatedScreeningAgent(
                name=agent.name, llm_provider=agent.llm_provider,
                in_slots=agent.in_slots, out_slots=agent.out_slots, prompt=agent.prompt)
        if filename == "host_report.yaml":
            # Agora supplies only input slots referenced by prompt placeholders.
            agent.prompt += (
                "\nService attributes: {service_attributes}\n"
                "Attribute sentiments: {attribute_sentiments}\n"
                "Overall sentiment: {overall_sentiment}\n"
            )
        _add_progress(agent, number)
        controller.add_agent(agent)
    return blackboard, controller


def save_report(blackboard, output_file=None):
    """Write host insights and the results supporting them as UTF-8 Markdown."""
    insights = blackboard.get("insights")
    if insights is None:
        raise RuntimeError("The agent workflow did not produce insights.")
    output_path = Path(output_file) if output_file else BASE_DIR / "report.md"
    with output_path.open("x", encoding="utf-8") as report:
        report.write("# Airbnb host insights\n\n")
        for i, item in enumerate(insights, 1):
            report.write(f"{i}. {item['insight']}\n")
            report.write(f"   - Evidence: {item['evidence']}\n")
            report.write(f"   - Recommendation: {item['implication']}\n")
        report.write("\n# Analysis notes\n\n")
        report.write(f"Source: {blackboard.get('corpus_file')}\n\n")
        report.write(f"Topic count: {blackboard.get('num_topics')}. "
                     "This is a starting configuration, not an experimentally validated optimum.\n\n")
        report.write(f"Stop words: {', '.join(blackboard.get('stopwords', []))}\n\n")
        report.write("Cleaning uses tools.prepare_reviews in order: missing/blank comments; "
                     "HTML tag removal and whitespace normalization; duplicate comments; "
                     "reviews with fewer than five words; non-English reviews detected by langid; "
                     "automated cancellation/posting messages; sampling up to 10,000 reviews "
                     "(seed 42); and index reset. Counts follow each filtering step.\n\n")
        for step, count in blackboard.get("cleaning_stats", {}).items():
            report.write(f"- {step}: {count}\n")
        report.write(f"\nOverall VADER compound sentiment: {blackboard.get('overall_sentiment')}\n\n")
        report.write("Attribute scores are whole-review sentiment weighted by topic proportions. "
                     "Shares are topic prevalence fractions, not explicit mention rates. "
                     "Accepted shares need not sum to one.\n\n")
        report.write("## Service attributes\n\n")
        for topic_id, result in blackboard.get("attribute_sentiments", {}).items():
            report.write(f"- Topic {topic_id} ({result['attribute']}): "
                         f"sentiment={result['sentiment']}, share={result['share']}, "
                         f"sentiment_gap={result['sentiment_gap']}\n")
        report.write("\n## Rejected topics\n\n")
        attributes = blackboard.get("attributes", {})
        rejected = blackboard.get("rejected_topics", {})
        for topic_id, reason in rejected.items():
            label = attributes.get(topic_id, attributes.get(str(topic_id), "Unknown topic"))
            report.write(f"- Topic {topic_id} ({label}): {reason}\n")
        if not rejected:
            report.write("No topics rejected.\n")
    return output_path


if __name__ == "__main__":
    log_dir = BASE_DIR / "logs"
    trace_file = log_dir / "trace.jsonl"
    existing = [path for path in (BASE_DIR / "report.md", trace_file) if path.exists()]
    if existing:
        raise FileExistsError("Preserving existing outputs; ask before replacing them: "
                              + ", ".join(str(path) for path in existing))
    log_dir.mkdir(exist_ok=True)
    configure_logging(logging.INFO, trace_file=str(trace_file))
    blackboard, controller = build_team()
    controller.run()
    warn_topic_coverage(blackboard)
    print("Report saved to:", save_report(blackboard))
