import unittest
from candidate_audit import signature, similarity, classify, candidate_scores, year_index

class CandidateTests(unittest.TestCase):
    def test_signature(self):
        self.assertEqual(signature("Battle of the Example"), ["example"])
        self.assertEqual(similarity("Battle of Example", "Siege near Example"), 1.0)
        self.assertEqual(similarity("Battle of the", "Siege of a"), 0.0)

    def test_symmetric(self):
        self.assertAlmostEqual(similarity("Alpha Beta", "Beta Alpha"), similarity("Beta Alpha", "Alpha Beta"))

    def test_threshold_and_margin(self):
        self.assertEqual(classify([0.90, 0.70], 0.80), "review_candidate")
        self.assertEqual(classify([0.90, 0.85], 0.80), "ambiguous_candidates")
        self.assertEqual(classify([0.79], 0.80), "no_candidate")
        self.assertEqual(classify(None, 0.80), "missing_source_year")

    def test_only_same_converted_year(self):
        row = {"battle": "Example", "year": "-44", "url": ""}
        idx = year_index([
            {"qid": "Q1", "label": "Example", "year": "-44"},
            {"qid": "Q2", "label": "Unrelated", "year": "-43"}
        ])
        self.assertEqual(len(candidate_scores(row, idx)), 1)
        self.assertLess(candidate_scores(row, idx)[0], 0.80)

if __name__ == "__main__":
    unittest.main()
