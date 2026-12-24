import unittest
from export_dashboard_data import merge_outputs

class ExportTests(unittest.TestCase):
    def inputs(self):
        return (
            {"commander_event_assignments": 2, "distinct_source_event_urls": 1, "linkage": {"label_and_year": 1}},
            {"approximate_border_pairs": 1, "selected_label_snapshot_pairs": 1},
            {"commander_event_assignments": 2, "distinct_source_events": 1,
             "exact_title_year_assignments": 1, "confirmed_additional_links": 0},
        )

    def test_consistent_inputs(self):
        self.assertEqual(merge_outputs(*self.inputs())["schema_version"], "1.0")

    def test_inconsistent_counts(self):
        linkage, territory, candidates = self.inputs()
        candidates["exact_title_year_assignments"] = 2
        with self.assertRaises(ValueError):
            merge_outputs(linkage, territory, candidates)

if __name__ == "__main__":
    unittest.main()
