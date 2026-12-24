#!/usr/bin/env python3
"""Create a map-ready manifest and broad regional event index from pinned sources.

This export deliberately contains historical border-file references and regional anchors,
not exact battle coordinates, dates, routes or individual tactical details.
"""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from pathlib import Path
from analysis import COHORT, astronomical_year, build_index, integer, names, normal, obtain_sources, read_csv, wiki_title

ROOT = Path(__file__).resolve().parent

def strict_candidate(row, index):
    keys = {normal(row["battle"]), normal(wiki_title(row["url"]))} - {""}
    candidates = {item["qid"]: item for key in keys for item in index.get(key, [])}
    year = astronomical_year(row["year"])
    matches = [item for item in candidates.values()
               if year is not None and integer(item["year"]) == year]
    return matches[0] if len(matches) == 1 else None

def display_title(label):
    # Some catalog labels encode a year in parentheses; export names, not event dates.
    return re.sub(r"\s*\(\d{3,4}(?:\s*(?:BCE|BC|CE|AD))?\)\s*$", "", label, flags=re.I).strip()

def export_atlas(manifest, battles, catalog):
    cohort = {name for name, _ in COHORT}
    idx = build_index(catalog)
    country_region = {country: region["id"] for region in manifest["regions"] for country in region["countries"]}
    commander_era = {name: era["id"] for era in manifest["eras"] for name in era["commanders"]}
    highlights = set(manifest["highlight_titles"])
    events = {}
    for row in battles:
        participants = (names(row["commanders1"]) | names(row["commanders2"])) & cohort
        if not participants:
            continue
        item = strict_candidate(row, idx)
        if item is None:
            continue
        qid = item["qid"]
        if qid in events:
            raise ValueError("Unexpected repeated catalog QID; review before export.")
        country = item.get("country", "").strip()
        title = display_title(item["label"])
        events[qid] = {
            "id": qid, "title": title,
            "commanders": sorted(participants),
            "era_ids": sorted({commander_era[name] for name in participants}),
            "modern_country_label": country or None,
            "region_id": country_region.get(country),
            "highlight": title in highlights,
            "catalog_url": f"https://www.wikidata.org/wiki/{qid}",
            "linkage": "strict_title_year",
        }
    ordered = sorted(events.values(), key=lambda r: (not r["highlight"], r["title"].casefold()))
    mapped = [e for e in ordered if e["region_id"]]
    counts = Counter(r["region_id"] for r in mapped)
    frame_years = {frame["year"] for frame in manifest["frames"]}
    if any(set(era["frames"]) - frame_years for era in manifest["eras"]):
        raise ValueError("Era references an absent frame")
    if any(era["default_year"] not in era["frames"] for era in manifest["eras"]):
        raise ValueError("Era default is not one of its frames")
    return {
        "schema_version": "1.0",
        "source": manifest["source"],
        "frames": manifest["frames"],
        "eras": manifest["eras"],
        "regions": [{**r, "mapped_event_count": counts[r["id"]]} for r in manifest["regions"]],
        "events": ordered,
        "counts": {
            "frames": len(manifest["frames"]), "eras": len(manifest["eras"]),
            "strict_distinct_events": len(ordered), "regional_events": len(mapped),
            "unmapped_events": len(ordered)-len(mapped),
            "editorial_highlights": sum(e["highlight"] for e in ordered),
        },
        "highlight_policy": manifest["highlight_policy"],
        "notes": manifest["notes"],
        "event_sources": [
            {"name": "Historical Generals", "url": "https://github.com/connor122721/historic-generals-wikiscraping", "license": "CC BY-SA 4.0"},
            {"name": "Every Battle in History", "url": "https://github.com/Tristan-Hotham/every-battle", "license": "CC BY 4.0"},
        ],
        "data_quality_note": "Strict catalog linkage is not independent historical confirmation. Events with no region remain list-only. Region anchors are broad illustrative labels; they are not event locations. The graphical map's state-year does not date the listed events."
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data" / "raw")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "atlas-map.json")
    args = parser.parse_args()
    obtain_sources(args.data_dir, args.download)
    manifest = json.loads((ROOT / "atlas_sources.json").read_text(encoding="utf-8"))
    result = export_atlas(manifest, read_csv(args.data_dir / "battles.csv"),
                          read_csv(args.data_dir / "catalog.csv"))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}: {result['counts']}")

if __name__ == "__main__":
    main()
