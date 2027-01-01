import unittest

from search import rank
from summarize import summarize


class SearchTests(unittest.TestCase):
    def test_length_normalization_and_ties(self):
        docs = {"b": "cat", "a": "Cat!", "c": "cat and dog", "d": "dog"}
        self.assertEqual([name for name, _ in rank("CAT", docs)], ["a", "b", "c"])

    def test_empty_and_missing(self):
        for docs in ({}, {"a": ""}, {"b": "dog"}):
            self.assertEqual(rank("cat", docs), [])

    def test_rare_terms_get_more_weight(self):
        docs = {"x": "tree", "y": "tree", "z": "pine"}
        self.assertEqual(rank("pine tree", docs)[0][0], "z")


class SummaryTests(unittest.TestCase):
    def test_deduplication_and_original_order(self):
        text = "Rain fell. Birds sang loudly. Birds sang loudly."
        self.assertEqual(summarize(text, 2), "Rain fell. Birds sang loudly.")
        self.assertEqual(summarize(text, 1), "Birds sang loudly.")

    def test_no_content(self):
        self.assertEqual(summarize(""), "")
        self.assertEqual(summarize("It is."), "")

    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            summarize("Hello.", 0)
