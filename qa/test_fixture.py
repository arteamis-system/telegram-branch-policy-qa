import unittest

from fixture import normalize_label


class LabelTest(unittest.TestCase):
    def test_trim_and_uppercase(self):
        self.assertEqual(normalize_label("  demo  "), "DEMO")

    def test_collapse_internal_spaces(self):
        self.assertEqual(normalize_label("  demo   item  "), "DEMO ITEM")
