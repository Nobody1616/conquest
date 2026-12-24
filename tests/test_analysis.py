import unittest
from analysis import normal, astronomical_year, build_index, match_status, outcome_for, git_blob_sha

class TestLinkage(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normal("  Étude – Example  "), "etude example")

    def test_bce(self):
        self.assertEqual(astronomical_year("-44"), -43)
        self.assertEqual(astronomical_year("44"), 44)
        self.assertIsNone(astronomical_year(""))

    def test_exact_link_and_conflict(self):
        index = build_index([{"qid": "Q1", "label": "Example event", "year": "-43"}])
        row = {"battle": "Example event", "year": "-44", "url": "https://en.wikipedia.org/wiki/Example_event"}
        self.assertEqual(match_status(row, index), "label_and_year")
        row["year"] = "-45"
        self.assertEqual(match_status(row, index), "label_only_year_differs")
        self.assertEqual(match_status(row, {}), "no_label_match")

    def test_ambiguous(self):
        index = build_index([{"qid": "Q1", "label": "Example", "year": "100"},
                             {"qid": "Q2", "label": "Example", "year": "100"}])
        self.assertEqual(match_status({"battle": "Example", "year": "100", "url": ""}, index), "ambiguous")

    def test_outcome_side(self):
        row = {"commanders1": "First; Other", "commanders2": "Second", "outcome_side1": "1.0"}
        self.assertEqual(outcome_for(row, "First"), "wins")
        self.assertEqual(outcome_for(row, "Second"), "losses")
        self.assertEqual(outcome_for(row, "Not listed"), "unknown")

    def test_blob_hash(self):
        self.assertEqual(git_blob_sha(b"hello\n"), "ce013625030ba8dba906f756967f9e9ca394464a")

if __name__ == "__main__":
    unittest.main()
