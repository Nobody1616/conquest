#!/usr/bin/env python3
"""Build a single static dashboard payload from reproducible aggregate calculations."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = "https://github.com/Nobody1616/conquest"

def merge_outputs(linkage, territory, candidates):
    if linkage["commander_event_assignments"] != candidates["commander_event_assignments"]:
        raise ValueError("Source audit assignment counts disagree.")
    if linkage["distinct_source_event_urls"] != candidates["distinct_source_events"]:
        raise ValueError("Source audit event counts disagree.")
    if linkage["linkage"]["label_and_year"] != candidates["exact_title_year_assignments"]:
        raise ValueError("Source audit strict counts disagree.")
    if candidates["confirmed_additional_links"] != 0:
        raise ValueError("Unexpected change to the current unverified candidate policy.")
    if territory["approximate_border_pairs"] != territory["selected_label_snapshot_pairs"]:
        raise ValueError("Unexpected change to current selected map border precision.")
    return {
        "schema_version": "1.0",
        "project": {
            "title": "CONQUEST — Beyond the Battlefield",
            "subtitle": "Historical outcomes, political geography, and source reliability",
            "repository": REPO,
            "scope": "Exploratory historical data analysis; not a ranking, prediction, or census.",
            "status": "Analysis prototype; candidate review and independent territory validation pending.",
        },
        "linkage": linkage,
        "candidate_audit": candidates,
        "territory": territory,
        "sources": [
            {"name": "Historical Generals", "url": "https://github.com/connor122721/historic-generals-wikiscraping",
             "role": "Outcome and commander-event data; Wikipedia-derived", "license": "CC BY-SA 4.0"},
            {"name": "Every Battle in History", "url": "https://github.com/Tristan-Hotham/every-battle",
             "role": "Wikidata label-year linkage catalog; not independent historical verification", "license": "CC BY 4.0 (compiled catalog)"},
            {"name": "Historical basemaps", "url": "https://github.com/aourednik/historical-basemaps",
             "role": "Nine historical map snapshots; approximate boundaries", "license": "GPL-3.0 repository; original geometry not republished"},
            {"name": "Cliopatria", "url": "https://github.com/Seshat-Global-History-Databank/cliopatria",
             "role": "Pending independent territory comparison; not used for current results", "license": "CC BY 4.0"},
        ],
        "documentation": {
            "methodology": REPO + "/blob/main/docs/methodology.md",
            "territorial_case_studies": REPO + "/blob/main/docs/territorial-analysis.md",
            "pinned_sources": REPO + "/blob/main/sources.json",
            "pinned_map_sources": REPO + "/blob/main/geo_sources.json",
        },
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, default=ROOT / "results")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "dashboard-data.json")
    args = parser.parse_args()
    inputs = [(args.results_dir / fname) for fname in ("summary.json", "territories.json", "candidate-audit.json")]
    data = merge_outputs(*(json.loads(p.read_text(encoding="utf-8")) for p in inputs))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.output} (schema {data['schema_version']}).")

if __name__ == "__main__":
    main()
