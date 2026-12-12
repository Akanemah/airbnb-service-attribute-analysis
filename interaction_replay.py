"""
Interaction replay: test the Statement Decomposer with inputs recorded
from the Change Extractor, without re-running upstream agents
"""

import os
from pathlib import Path

from agora.agent import Blackboard
from agora.llm import ClaudeLLMProvider
from agora.logs import read_trace
from claim_checker import StatementDecomposerAgent

TRACE = "logs/trace.jsonl"

def replay_statement_decomposer():
    recorded = read_trace(TRACE, agent="ChangeExtractor")[-1]["outputs"]
    statement_decomposer = StatementDecomposerAgent("StatementDecomposer",
        ClaudeLLMProvider(system="You are a careful editor"))
    blackboard = Blackboard(recorded)
    statement_decomposer.execute(blackboard)
    claims = blackboard.get("claims")
    print(claims)

replay_statement_decomposer()