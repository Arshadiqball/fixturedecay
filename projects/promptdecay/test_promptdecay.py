import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import promptdecay

class PromptDecayTests(unittest.TestCase):
    def test_lists_lower_scores(self):
        self.assertEqual(promptdecay.dropped({"a": 1.0, "b": 0.5}, {"a": 0.4, "b": 0.5}), ["a"])

    def test_missing_fixture_counts_as_dropped(self):
        self.assertEqual(promptdecay.dropped({"a": 1.0, "b": 1.0}, {"b": 1.0}), ["a"])

    def test_improvement_is_not_listed(self):
        self.assertEqual(promptdecay.dropped({"a": 0.2}, {"a": 0.9}), [])

    def test_empty_before_rejected(self):
        with self.assertRaises(ValueError):
            promptdecay.dropped({}, {"a": 1})

if __name__ == "__main__":
    unittest.main()
