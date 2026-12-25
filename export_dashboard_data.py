#!/usr/bin/env python3
"""Build a single static dashboard payload from reproducible aggregate calculations."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = "https://github.com/Nobody1616/conquest"

def merge_outputs(linkage, territory, candidates, research=None):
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
    data = {
        "schema_version": "1.0",
        "project": {
            "title": "CONQUEST — Beyond the Battlefield",
            "subtitle": "Historical outcomes, political geography, and source reliability",
            "repository": REPO,
            "scope": "Exploratory historical data analysis; not a ranking, prediction, or census.",
            "status": "Analysis prototype; manual candidate review and independent historical validation pending.",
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
        ],
        "documentation": {
            "methodology": REPO + "/blob/main/docs/methodology.md",
            "territorial_case_studies": REPO + "/blob/main/docs/territorial-analysis.md",
            "pinned_sources": REPO + "/blob/main/sources.json",
            "pinned_map_sources": REPO + "/blob/main/geo_sources.json",
        },
    }

    if research is not None:
        if research.get("schema_version") != "2.0":
            raise ValueError("Unexpected research data schema")
        if len(research["map_comparison"]["rows"]) != territory["selected_label_snapshot_pairs"]:
            raise ValueError("Extended map comparison count disagrees with baseline")
        data["research_v2"] = research
        data["project"]["status"] = "Extended research analyses complete; manual event review and independent historical validation pending."
        data["sources"].extend([
            {"name":"Cliopatria","url":"https://github.com/Seshat-Global-History-Databank/cliopatria","role":"Compared historical polity polygons and source area estimates","license":"CC BY 4.0"},
            {"name":"Taagepera's empire sizes (UCR)","url":"https://irows.ucr.edu/papers/irows22/irows22.htm","role":"Selected published footprint estimates compared for the same years","license":"Underlying data reuse terms not independently established; no raw workbook redistribution"},
            {"name":"Chandler's historical city populations (UCR)","url":"https://irows.ucr.edu/papers/irows22/irows22.htm","role":"Selected historical urban population estimates","license":"Underlying data reuse terms not independently established; no raw workbook redistribution"},
            {"name":"Pleiades","url":"https://pleiades.stoa.org/downloads","role":"Reviewed settlement IDs and name-form coverage","license":"CC BY 3.0; Pleiades contributors"},
            {"name":"Seshat Polaris 2026","url":"https://seshatdatabank.info/data","role":"Context-variable coding coverage audit; not republishing original values","license":"Verify underlying data terms; no raw workbook redistribution"},
        ])
        data["documentation"]["research_v2"] = REPO + "/blob/main/docs/research-v2.md"
        data["documentation"]["extended_sources"] = REPO + "/blob/main/extended_sources.json"
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, default=ROOT / "results")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "dashboard-data.json")
    args = parser.parse_args()
    inputs = [(args.results_dir / fname) for fname in ("summary.json", "territories.json", "candidate-audit.json")]
    extra = args.results_dir / "research-v2.json"
    research = json.loads(extra.read_text(encoding="utf-8")) if extra.is_file() else None
    data = merge_outputs(*(json.loads(p.read_text(encoding="utf-8")) for p in inputs), research=research)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.output} (schema {data['schema_version']}).")

if __name__ == "__main__":
    main()
