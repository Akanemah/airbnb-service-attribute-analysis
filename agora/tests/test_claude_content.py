"""Offline regression checks for Claude responses containing non-text blocks."""

from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agora.llm import ClaudeLLMProvider


class ClaudeContentTests(unittest.TestCase):
    def complete(self, blocks, stop_reason="end_turn"):
        response = SimpleNamespace(
            content=blocks, stop_reason=stop_reason,
            usage=SimpleNamespace(input_tokens=1, output_tokens=1))
        with patch("agora.llm.anthropic.Anthropic") as client:
            client.return_value.messages.create.return_value = response
            provider = ClaudeLLMProvider()
            return provider.complete([{"role": "user", "content": "Synthetic test"}])

    def test_text_only_is_preserved(self):
        text = '```json\n{"insights": []}\n```'
        self.assertEqual(self.complete([SimpleNamespace(type="text", text=text)]), text)

    def test_thinking_and_other_blocks_are_excluded(self):
        blocks = [SimpleNamespace(type="thinking", thinking="Synthetic hidden content"),
                  SimpleNamespace(type="text", text="First visible block"),
                  SimpleNamespace(type="redacted_thinking", data="Synthetic opaque data"),
                  SimpleNamespace(type="text", text="Second visible block")]
        self.assertEqual(self.complete(blocks), "First visible block\nSecond visible block")

    def test_absent_text_is_an_explicit_error(self):
        for blocks in ([], [SimpleNamespace(type="thinking", thinking="Synthetic")]):
            with self.subTest(blocks=len(blocks)):
                with self.assertRaisesRegex(
                        ValueError, r"Claude returned no text content \(stop_reason=max_tokens\)"):
                    self.complete(blocks, stop_reason="max_tokens")


if __name__ == "__main__":
    unittest.main()
