#!/usr/bin/env python3
"""Compute cautious, reproducible historical snapshot-area estimates from public GeoJSON."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from urllib.request import Request, urlopen

from analysis import git_blob_sha

ROOT = Path(__file__).resolve().parent
EARTH_RADIUS_KM = 6371.0088
ROUND_KM2 = 1000

def ring_area_km2(ring):
    """Spherical trapezoidal area with short longitude differences (WGS84 lon/lat)."""
    if len(ring) < 4:
        return 0.0
    terms = []
    for p, q in zip(ring, ring[1:] + ring[:1]):
        lon1, lat1 = map(math.radians, p[:2])
        lon2, lat2 = map(math.radians, q[:2])
        dl = (lon2 - lon1 + math.pi) % (2 * math.pi) - math.pi
        terms.append(dl * (math.sin(lat1) + math.sin(lat2)))
    return abs(math.fsum(terms)) * EARTH_RADIUS_KM ** 2 / 2

def polygon_area_km2(rings):
    if not rings:
        return 0.0
    return max(0.0, ring_area_km2(rings[0]) - math.fsum(ring_area_km2(r) for r in rings[1:]))

def geometry_area_km2(geometry):
    kind = geometry["type"]
    if kind == "Polygon":
        return polygon_area_km2(geometry["coordinates"])
    if kind == "MultiPolygon":
        return math.fsum(polygon_area_km2(p) for p in geometry["coordinates"])
    raise ValueError(f"Unsupported geometry: {kind}")

def round_area(area):
    return round(area / ROUND_KM2) * ROUND_KM2

def fingerprint(features):
    """Exact geometry comparison, independent of feature property/feature order."""
    signatures = sorted(json.dumps(f["geometry"], sort_keys=True, separators=(",", ":"))
                        for f in features)
    return hashlib.sha256(json.dumps(signatures).encode()).hexdigest()

def summarize(manifest, snapshots):
    rows = []
    identities = {}
    for item in manifest["inputs"]:
        year = item["year"]
        features = snapshots[year]["features"]
        for label in item["labels"]:
            selected = [f for f in features if f["properties"].get("NAME") == label]
            if not selected:
                raise ValueError(f"Missing target {label!r} in {year}")
            area = math.fsum(geometry_area_km2(f["geometry"]) for f in selected)
            row = {
                "year": year,
                "source_label": label,
                "map_area_km2_rounded": round_area(area),
                "feature_count": len(selected),
                "border_precision_codes": sorted({f["properties"].get("BORDERPRECISION") for f in selected}),
                "excluded_from_comparison": item.get("exclude_from_comparison", False),
            }
            if row["excluded_from_comparison"]:
                row["exclusion_reason"] = item["reason"]
            rows.append(row)
            identities[(year, label)] = fingerprint(selected)
    lookup = {(r["year"], r["source_label"]): r for r in rows}
    roman_labels = [(-400, "Roman Republic"), (-323, "Rome"), (-300, "Roman Republic"),
                    (-200, "Rome"), (-100, "Roman Republic"), (-1, "Roman Empire")]
    carthaginian_labels = [(-400, "Carthaginian Empire"), (-323, "Carthaginian Empire"),
                          (-300, "Carthaginian Empire"), (-200, "Carthage")]
    def series(labels):
        return [{"year": y, "source_label": n, "map_area_km2_rounded": lookup[y, n]["map_area_km2_rounded"]}
                for y, n in labels]
    mongol_labels = ["Great Khanate", "Chagatai Khanate", "Ilkhanate", "Khanate of the Golden Horde"]
    reuse = [{
        "source_label": n,
        "first_year": 1279, "second_year": 1300,
        "identical_geometry": identities[1279, n] == identities[1300, n],
        "first_area_km2_rounded": lookup[1279, n]["map_area_km2_rounded"],
        "second_area_km2_rounded": lookup[1300, n]["map_area_km2_rounded"],
    } for n in mongol_labels]
    return {
        "analysis": "conquest-geospatial-v0.1",
        "source_commit": manifest["source"]["commit"],
        "snapshot_count": len(manifest["inputs"]),
        "selected_label_snapshot_pairs": len(rows),
        "approximate_border_pairs": sum(r["border_precision_codes"] == [1] for r in rows),
        "excluded_pairs": sum(r["excluded_from_comparison"] for r in rows),
        "unit": "km²",
        "round_to_km2": ROUND_KM2,
        "area_method": "spherical trapezoidal approximation; gross feature area, not spatial union",
        "rows": rows,
        "series": {"roman_polity": series(roman_labels), "carthaginian_polity": series(carthaginian_labels)},
        "mongol_successor_geometry_audit": reuse,
        "identical_successor_geometries": sum(r["identical_geometry"] for r in reuse),
        "same_rounded_successor_areas": sum(r["first_area_km2_rounded"] == r["second_area_km2_rounded"] for r in reuse),
        "limitations": [
            "All selected boundaries are coded approximate (source BORDERPRECISION=1).",
            "Map years are coarse snapshots, not years of individual campaigns.",
            "Multiple same-name features are summed, not unioned; potential overlap is unresolved.",
            "Different source labels do not guarantee consistent political or legal entity definitions.",
            "Successor states are shown separately; their areas are not added as an empire total.",
            "Identical source geometries imply no new spatial detail in this dataset, not no historical change.",
            "The 1200 Mongol Empire label is excluded from comparisons because of chronology uncertainty.",
            "The area measurements are a description of source polygons; compare with research-v2.json; independent historical validation remains open."
        ],
    }

def obtain(manifest, data_dir, download):
    data_dir.mkdir(parents=True, exist_ok=True)
    snapshots = {}
    for entry in manifest["inputs"]:
        path = data_dir / entry["file"]
        if not path.exists() and download:
            req = Request(entry["raw_url"], headers={"User-Agent": "Conquest-research/0.1"})
            with urlopen(req, timeout=90) as response:
                data = response.read()
            if git_blob_sha(data) != entry["git_blob_sha"]:
                raise RuntimeError(f"Unexpected source revision: {entry['file']}")
            path.write_bytes(data)
        if not path.exists():
            raise FileNotFoundError(f"{path} missing. Run with --download.")
        data = path.read_bytes()
        if git_blob_sha(data) != entry["git_blob_sha"]:
            raise RuntimeError(f"Source hash differs: {entry['file']}")
        snapshots[entry["year"]] = json.loads(data)
    return snapshots

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data" / "raw" / "maps")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "territories.json")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "geo_sources.json").read_text(encoding="utf-8"))
    result = summarize(manifest, obtain(manifest, args.data_dir, args.download))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}: {result['snapshot_count']} snapshots and "
          f"{result['selected_label_snapshot_pairs']} label-year pairs.")

if __name__ == "__main__":
    main()
