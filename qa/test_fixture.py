import unittest

from fixture import normalize_label


class LabelTest(unittest.TestCase):
    def test_trim_and_uppercase(self):
        self.assertEqual(normalize_label("  demo  "), "DEMO")

    def test_normalize_to_nfc(self):
        decomposed = normalize_label("  Cafe\u0301  ")
        self.assertEqual(decomposed, "CAF\u00c9")
        self.assertEqual(decomposed, normalize_label("Caf\u00e9"))
