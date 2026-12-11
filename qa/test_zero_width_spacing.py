import unittest

from fixture import normalize_label


class ZeroWidthSpacingTest(unittest.TestCase):
    def test_treat_zero_width_space_as_word_separator(self):
        self.assertEqual(normalize_label("alpha\u200bbeta"), "ALPHA BETA")

    def test_treat_bom_as_word_separator(self):
        self.assertEqual(normalize_label("  alpha\ufeffbeta  "), "ALPHA BETA")
