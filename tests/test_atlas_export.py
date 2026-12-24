import unittest
from atlas_export import strict_candidate, display_title
from analysis import build_index

class AtlasTests(unittest.TestCase):
    def test_title_year_unique(self):
        index = build_index([{"qid": "Q1", "label": "Example", "year": "-43"}])
        row = {"battle": "Example", "url": "", "year": "-44"}
        self.assertEqual(strict_candidate(row,index)["qid"], "Q1")

    def test_ambiguous(self):
        index = build_index([{"qid": "Q1", "label": "Example", "year": "100"},
                             {"qid": "Q2", "label": "Example", "year": "100"}])
        self.assertIsNone(strict_candidate({"battle": "Example", "url": "", "year": "100"},index))

    def test_display(self):
        self.assertEqual(display_title("Example event (1234)"), "Example event")
        self.assertEqual(display_title("Example event"), "Example event")

if __name__ == "__main__":
    unittest.main()
