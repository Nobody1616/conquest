import unittest
import pandas as pd
from extended_analysis import unique_active, signed_difference_pct, date_quality, present, map_comparison, summary_diffs

def feature(start,end,kind="Polygon"):
    return {"properties":{"FromYear":start,"ToYear":end,"Area":1234,"Wikidata":"Q1"},
            "geometry":{"type":kind,"coordinates":[[[0,0],[1,0],[1,1],[0,1],[0,0]]]}}

class TestExtended(unittest.TestCase):
    def test_inclusive_exact_year_and_no_nearest(self):
        index={"A":[feature(-500,-400)]}
        self.assertEqual(unique_active(index,"A",-400)[0],"matched")
        self.assertEqual(unique_active(index,"A",-399)[0],"missing_at_year")
    def test_ambiguous_or_unsupported(self):
        self.assertEqual(unique_active({"A":[feature(1,10),feature(10,20)]},"A",10)[0],"ambiguous_at_year")
        self.assertEqual(unique_active({"A":[feature(1,10,"Point")]},"A",10)[0],"unsupported_geometry")
    def test_percent_sign_and_zero(self):
        self.assertEqual(signed_difference_pct(125,100),25)
        self.assertEqual(signed_difference_pct(75,100),-25)
        self.assertIsNone(signed_difference_pct(100,0))
        self.assertEqual(summary_diffs([{"d":-25},{"d":15},{"d":None}],"d")["median_absolute_pct"],20)
    def test_date_quality(self):
        self.assertEqual(date_quality({"year_from":-320,"year_to":-315},-330,-312),"within_polity_period")
        self.assertEqual(date_quality({"year_from":-359,"year_to":-359},-330,-312),"outside_polity_period")
        self.assertEqual(date_quality({"year_from":None,"year_to":None},-330,-312),"undated_or_partial")
        self.assertEqual(date_quality({"year_from":10,"year_to":3},1,20),"reversed_interval")
    def test_nonempty_not_unknown(self):
        for v in [None,float("nan"),"", "unknown","?","N/A"]:
            self.assertFalse(present(v))
        self.assertTrue(present(0))
        self.assertTrue(present("P"))
    def test_excluded_crosswalk_remains_unmatched(self):
        data={"rows":[{"source_label":"Mongol Empire","year":1200,"map_area_km2_rounded":1,"feature_count":1,"excluded_from_comparison":True},
                      {"source_label":"Great Khanate","year":1300,"map_area_km2_rounded":1,"feature_count":1}]}
        counts=map_comparison(data,{})["status_counts"]
        self.assertEqual(counts,{"excluded_existing_audit":1,"not_equivalent_or_unreviewed_label":1})
if __name__ == "__main__":
    unittest.main()
