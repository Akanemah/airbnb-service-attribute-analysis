"""Offline tests for stop-word detection; never construct an LLM client."""

from contextlib import nullcontext
import io
import sys
import unittest
from unittest.mock import Mock, patch

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
import tools


class StopwordTests(unittest.TestCase):
    def setUp(self):
        self.names_file = Mock()
        self.names_file.exists.return_value = False
        self.buffer = io.StringIO()
        self.names_file.open.return_value = nullcontext(self.buffer)
        patcher = patch.object(tools, "STOPWORD_NAMES_FILE", self.names_file)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_names_custom_words_and_protected_service_terms(self):
        comments = ["We met Amy and Graeme and used WiFi TV AC Netflix BBQ."] * 20
        words = tools.build_stopwords(comments)
        self.assertEqual(words, sorted(set(words)))
        self.assertTrue(set(ENGLISH_STOP_WORDS).issubset(words))
        self.assertTrue(tools.CUSTOM_STOP_WORDS.issubset(words))
        self.assertTrue({"amy", "graeme"}.issubset(words))
        self.assertFalse(tools.PROTECTED_SERVICE_WORDS.intersection(words))
        self.assertEqual(self.buffer.getvalue(), "amy\ngraeme\n")
        self.assertTrue({"clean", "room", "host", "location"}.isdisjoint(words))

    def test_sentence_initial_names_do_not_qualify(self):
        comments = ["Amy helped. Graeme cooked! Lucille smiled? Alan waved.\n"
                    "Julie arrived<br/>Hugh stayed.</p>Robert left."] * 30
        words = tools.build_stopwords(comments)
        self.assertTrue({"amy", "graeme", "lucille", "alan", "julie", "hugh", "robert"}
                        .isdisjoint(words))
        self.assertEqual(self.buffer.getvalue(), "")

    def test_frequency_and_capitalization_boundaries(self):
        comments = (["We met Casey."] * 90 + ["We met casey."] * 10
                    + ["We met Jodie."] * 89 + ["We met jodie."] * 11
                    + ["We met Julian."] * 19)
        words = tools.build_stopwords(comments)
        self.assertIn("casey", words)
        self.assertNotIn("jodie", words)
        self.assertNotIn("julian", words)
        self.assertEqual(self.buffer.getvalue(), "casey\n")

    def test_total_frequency_counts_initial_occurrences_but_ratio_excludes_them(self):
        words = tools.build_stopwords(["Quinn welcomed guests."] * 19 + ["We met Quinn."])
        self.assertIn("quinn", words)
        self.assertEqual(self.buffer.getvalue(), "quinn\n")

    def test_missing_comments_are_ignored_and_same_file_is_reused(self):
        comments = [None, float("nan")] + ["We met Amy."] * 20
        first = tools.build_stopwords(comments)
        self.names_file.exists.return_value = True
        self.names_file.read_text.return_value = self.buffer.getvalue()
        self.assertEqual(tools.build_stopwords(comments), first)
        self.assertEqual(self.names_file.open.call_count, 1)

    def test_different_existing_names_file_is_preserved(self):
        self.names_file.exists.return_value = True
        self.names_file.read_text.return_value = "previous\n"
        with self.assertRaisesRegex(FileExistsError, "Preserving existing"):
            tools.build_stopwords(["We met Amy."] * 20)
        self.names_file.open.assert_not_called()


if __name__ == "__main__":
    unittest.main(testRunner=unittest.TextTestRunner(stream=sys.stdout, verbosity=2))
