import math
import unittest
from territory_analysis import ring_area_km2, polygon_area_km2, geometry_area_km2, fingerprint, EARTH_RADIUS_KM

class AreaTests(unittest.TestCase):
    def test_equatorial_rectangle(self):
        ring = [[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]
        expected = EARTH_RADIUS_KM ** 2 * math.radians(1) * math.sin(math.radians(1))
        self.assertAlmostEqual(ring_area_km2(ring), expected, places=7)
        self.assertAlmostEqual(ring_area_km2(list(reversed(ring))), expected, places=7)

    def test_dateline(self):
        a = [[179, 0], [-179, 0], [-179, 1], [179, 1], [179, 0]]
        b = [[0, 0], [2, 0], [2, 1], [0, 1], [0, 0]]
        self.assertAlmostEqual(ring_area_km2(a), ring_area_km2(b), places=6)

    def test_hole_and_multipolygon(self):
        outer = [[0, 0], [2, 0], [2, 2], [0, 2], [0, 0]]
        inner = [[0.5, 0.5], [1, 0.5], [1, 1], [0.5, 1], [0.5, 0.5]]
        expected = ring_area_km2(outer) - ring_area_km2(inner)
        self.assertAlmostEqual(polygon_area_km2([outer, inner]), expected, places=7)
        geom = {"type": "MultiPolygon", "coordinates": [[outer, inner], [inner]]}
        self.assertAlmostEqual(geometry_area_km2(geom), ring_area_km2(outer), places=7)

    def test_geometry_fingerprint_ignores_properties(self):
        geom = {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 0]]]}
        a = [{"geometry": geom, "properties": {"name": "A"}}]
        b = [{"geometry": geom, "properties": {"name": "B"}}]
        self.assertEqual(fingerprint(a), fingerprint(b))

if __name__ == "__main__":
    unittest.main()
