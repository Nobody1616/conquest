#!/usr/bin/env python3
"""Reproducible historical-source linkage audit; Python 3.10+, no dependencies."""
import argparse
import csv
import hashlib
import json
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
COHORT = [
    ("Alexander the Great", "Macedon"), ("Hannibal", "Carthage"),
    ("Scipio Africanus", "Rome"), ("Julius Caesar", "Rome"),
    ("Pompey", "Rome"), ("Aurelian", "Rome"),
    ("Belisarius", "Eastern Roman Empire"), ("Khalid ibn al-Walid", "Caliphate"),
    ("Genghis Khan", "Mongol Empire"), ("Subutai", "Mongol Empire"),
]
STATUSES = (
    "label_and_year", "no_label_match", "label_only_no_year",
    "label_only_year_differs", "ambiguous",
)

def normal(text):
    chars = unicodedata.normalize("NFKD", text).lower()
    return " ".join("".join(
        c if c.isalnum() else "" if unicodedata.category(c).startswith("M") else " "
        for c in chars
    ).split())

def wiki_title(url):
    if "/wiki/" not in url:
        return ""
    return unquote(url.split("/wiki/", 1)[1].split("#", 1)[0]).replace("_", " ")

def names(text):
    return {v.strip() for v in text.split(";") if v.strip()}

def astronomical_year(value):
    # Source A uses negative BCE chronology; Source B uses astronomical years.
    try:
        year = int(value)
    except (ValueError, TypeError):
        return None
    return year + 1 if year < 0 else year

def integer(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None

def build_index(catalog):
    index = defaultdict(list)
    for row in catalog:
        key = normal(row["label"])
        if key:
            index[key].append(row)
    return index

def match_status(row, index):
    keys = {normal(row["battle"]), normal(wiki_title(row["url"]))} - {""}
    candidates = {item["qid"]: item for key in keys for item in index.get(key, [])}
    if not candidates:
        return "no_label_match"
    wanted = astronomical_year(row["year"])
    matches = [item for item in candidates.values()
               if wanted is not None and integer(item["year"]) == wanted]
    if len(matches) == 1:
        return "label_and_year"
    if len(matches) > 1 or len(candidates) > 1:
        return "ambiguous"
    if wanted is None or integer(next(iter(candidates.values()))["year"]) is None:
        return "label_only_no_year"
    return "label_only_year_differs"

def outcome_for(row, name):
    left = name in names(row["commanders1"])
    right = name in names(row["commanders2"])
    if left == right:
        return "unknown"
    try:
        outcome = float(row["outcome_side1"])
    except (ValueError, TypeError):
        return "unknown"
    if outcome not in {0, 0.5, 1}:
        return "unknown"
    score = outcome if left else 1 - outcome
    return {0: "losses", 0.5: "draws", 1: "wins"}[score]

def pct(a, b):
    return round(100 * a / b, 2) if b else None

def summarize(battles, generals, catalog):
    index = build_index(catalog)
    source_counts = {row["general"]: row for row in generals}
    cohort = {name: polity for name, polity in COHORT}
    per = {name: [] for name in cohort}
    distinct = set()
    for row in battles:
        participants = (names(row["commanders1"]) | names(row["commanders2"])) & cohort.keys()
        if not participants:
            continue
        distinct.add(row["url"])
        status = match_status(row, index)
        for name in participants:
            per[name].append((status, outcome_for(row, name)))
    people = []
    total_status = Counter({s: 0 for s in STATUSES})
    total_outcomes = Counter()
    matched_outcomes = Counter()
    for name, polity in COHORT:
        entries = per[name]
        status = Counter({s: 0 for s in STATUSES})
        status.update(s for s, _ in entries)
        outcomes = Counter(o for _, o in entries)
        matched = Counter(o for s, o in entries if s == "label_and_year")
        raw = source_counts.get(name)
        actual = {k: outcomes[k] for k in ("wins", "losses", "draws")}
        reconciled = raw is not None and len(entries) == int(raw["battles"]) and all(
            actual[k] == int(raw[k]) for k in actual
        )
        all_known = sum(actual.values())
        match_known = sum(matched[k] for k in actual)
        people.append({
            "name": name, "polity": polity, "recorded_assignments": len(entries),
            **actual, "unknown_outcomes": outcomes["unknown"],
            "source_aggregate_reconciles": reconciled,
            "linkage": dict(status), "linkage_rate_pct": pct(status["label_and_year"], len(entries)),
            "recorded_win_pct": pct(outcomes["wins"], all_known),
            "linked_subset_win_pct": pct(matched["wins"], match_known),
            "linked_subset_known_outcomes": match_known,
        })
        total_status.update(status)
        total_outcomes.update(outcomes)
        matched_outcomes.update(matched)
    n = sum(len(x) for x in per.values())
    return {
        "analysis": "conquest-v0.1",
        "cohort_size": len(COHORT),
        "commander_event_assignments": n,
        "distinct_source_event_urls": len(distinct),
        "linkage": dict(total_status),
        "linkage_rate_pct": pct(total_status["label_and_year"], n),
        "aggregate_reconciliation_count": sum(p["source_aggregate_reconciles"] for p in people),
        "linkage_rate_by_recorded_outcome_pct": {
            o: pct(matched_outcomes[o], total_outcomes[o]) for o in ("wins", "losses", "draws")
        },
        "commanders": people,
    }

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def git_blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}".encode() + bytes(1) + data).hexdigest()

def obtain_sources(data_dir, download):
    manifest = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    data_dir.mkdir(parents=True, exist_ok=True)
    for source in manifest["analysis_inputs"]:
        path = data_dir / source["file"]
        if not path.exists() and download:
            request = Request(source["raw_url"], headers={"User-Agent": "Conquest-research/0.1"})
            with urlopen(request, timeout=90) as response:
                data = response.read()
            if git_blob_sha(data) != source["git_blob_sha"]:
                raise RuntimeError(f"Unexpected source revision for {source['file']}")
            path.write_bytes(data)
        if not path.exists():
            raise FileNotFoundError(f"{path} missing. Run with --download.")
        if git_blob_sha(path.read_bytes()) != source["git_blob_sha"]:
            raise RuntimeError(f"{path} differs from the pinned source snapshot.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="Download three pinned public CSVs")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data" / "raw")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "summary.json")
    args = parser.parse_args()
    obtain_sources(args.data_dir, args.download)
    result = summarize(*(read_csv(args.data_dir / name)
                       for name in ("battles.csv", "generals.csv", "catalog.csv")))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}: {result['commander_event_assignments']} assignments, "
          f"{result['linkage_rate_pct']}% exact label/year linkage.")

if __name__ == "__main__":
    main()
