import unittest

from fixture import normalize_label


class LabelSpacingTest(unittest.TestCase):
    def test_collapse_consecutive_whitespace(self):
        self.assertEqual(normalize_label("  Demo   Name  "), "DEMO NAME")

    def test_collapse_whitespace_and_preserve_nfc(self):
        self.assertEqual(normalize_label("  Cafe\u0301 \t  Name  "), "CAF\u00c9 NAME")
