#!/usr/bin/env python3
"""Explore possible alternative record links without treating candidates as confirmed."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

from analysis import (
    COHORT, astronomical_year, build_index, integer, match_status,
    names, normal, obtain_sources, read_csv, wiki_title,
)

ROOT = Path(__file__).resolve().parent
THRESHOLDS = (0.70, 0.80, 0.90)
MARGIN = 0.10
GENERIC = {
    "battle", "siege", "war", "campaign", "operation", "expedition", "conflict",
    "in", "of", "the", "at", "on", "near", "a", "an", "and", "for",
}

def signature(label):
    return [token for token in normal(label).split() if token not in GENERIC]

def similarity(left, right):
    a, b = signature(left), signature(right)
    if not a or not b:
        return 0.0
    x, y = set(a), set(b)
    jaccard = len(x & y) / len(x | y)
    # SequenceMatcher can depend on argument order; make the score symmetric.
    aa, bb = " ".join(a), " ".join(b)
    character = (SequenceMatcher(None, aa, bb, autojunk=False).ratio() +
                 SequenceMatcher(None, bb, aa, autojunk=False).ratio()) / 2
    return max(jaccard, character)

def year_index(catalog):
    by_year = defaultdict(list)
    for row in catalog:
        year = integer(row["year"])
        if year is not None and normal(row["label"]):
            by_year[year].append(row)
    return by_year

def candidate_scores(row, by_year):
    year = astronomical_year(row["year"])
    if year is None:
        return None
    labels = {row["battle"], wiki_title(row["url"])} - {""}
    scores = {}
    for candidate in by_year.get(year, []):
        score = max((similarity(label, candidate["label"]) for label in labels), default=0.0)
        scores[candidate["qid"]] = max(score, scores.get(candidate["qid"], 0.0))
    return sorted(scores.values(), reverse=True)

def classify(scores, threshold, margin=MARGIN):
    if scores is None:
        return "missing_source_year"
    if not scores or scores[0] < threshold:
        return "no_candidate"
    # A single clear candidate needs both a high similarity and separation.
    second = scores[1] if len(scores) > 1 else 0.0
    if scores[0] - second + 1e-12 >= margin:
        return "review_candidate"
    return "ambiguous_candidates"

def summarize_candidates(battles, catalog):
    cohort = {name for name, _ in COHORT}
    exact_index = build_index(catalog)
    by_year = year_index(catalog)
    events = {}
    for row in battles:
        participants = (names(row["commanders1"]) | names(row["commanders2"])) & cohort
        if not participants:
            continue
        # Input reports one record per source URL; refuse silently conflicting duplicates.
        if row["url"] in events:
            raise ValueError("Duplicate event URL in selected cohort")
        events[row["url"]] = (row, participants, match_status(row, exact_index))
    exact_events = sum(status == "label_and_year" for _, _, status in events.values())
    exact_assignments = sum(len(p) for _, p, status in events.values() if status == "label_and_year")
    unresolved = [(row, participants, status, candidate_scores(row, by_year))
                  for row, participants, status in events.values() if status != "label_and_year"]
    kinds = ("review_candidate", "ambiguous_candidates", "no_candidate", "missing_source_year")
    sweeps = []
    tables = {}
    for threshold in THRESHOLDS:
        event_counts = Counter({k: 0 for k in kinds})
        assignment_counts = Counter({k: 0 for k in kinds})
        per_commander = {name: Counter({k: 0 for k in kinds}) for name, _ in COHORT}
        for _, participants, _, scores in unresolved:
            kind = classify(scores, threshold)
            event_counts[kind] += 1
            assignment_counts[kind] += len(participants)
            for p in participants:
                per_commander[p][kind] += 1
        sweeps.append({"minimum_similarity": threshold, "minimum_margin": MARGIN,
                       "distinct_events": dict(event_counts),
                       "commander_event_assignments": dict(assignment_counts)})
        tables[threshold] = [{"name": name, **dict(per_commander[name])} for name, _ in COHORT]
    return {
        "analysis": "conquest-candidate-audit-v0.1",
        "distinct_source_events": len(events),
        "commander_event_assignments": sum(len(p) for _, p, _ in events.values()),
        "exact_title_year_events": exact_events,
        "exact_title_year_assignments": exact_assignments,
        "unresolved_events": len(unresolved),
        "unresolved_assignments": sum(len(p) for _, p, _, _ in unresolved),
        "threshold_sweep": sweeps,
        "default_threshold": 0.80,
        "default_per_commander": tables[0.80],
        "confirmed_additional_links": 0,
        "notes": [
            "Only candidate labels from the same converted source year are considered.",
            "The score is the maximum of token-set Jaccard similarity and symmetric character similarity after generic terms are removed.",
            "A clear review candidate passes the threshold and leads the second candidate by at least 0.10.",
            "Similarity is not a probability of a true match. None of the new candidates is independently verified.",
            "The thresholds are exploratory; there is no labeled ground-truth set and no measured precision or recall.",
            "Unresolved candidates must not be incorporated into the confirmed linkage rate or the outcome calculations.",
            "English-language labels and year availability may bias the result. Shared catalog origins are not independent historical verification."
        ],
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data" / "raw")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "candidate-audit.json")
    args = parser.parse_args()
    obtain_sources(args.data_dir, args.download)
    report = summarize_candidates(read_csv(args.data_dir / "battles.csv"),
                                  read_csv(args.data_dir / "catalog.csv"))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}: {report['unresolved_events']} unresolved distinct events.")

if __name__ == "__main__":
    main()
