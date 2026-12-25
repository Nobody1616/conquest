#!/usr/bin/env python3
"""Cross-source historical geography, context coverage and urban estimates.

No inference of battlefield locations, individual performance, or causal mechanisms.
Source archives are pinned and kept outside the published repository.
"""
from __future__ import annotations
import argparse
import csv
import gzip
import hashlib
import json
import math
import statistics
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from urllib.request import Request, urlopen

import pandas as pd
from territory_analysis import geometry_area_km2

ROOT = Path(__file__).resolve().parent
# Editorial polity-level correspondences: not inferred from fuzzy labels.
BASEMAP_CROSSWALK = {
    "Roman Republic": "Roman Republic", "Rome": "Roman Republic",
    "Roman Empire": "Roman Empire", "Carthaginian Empire": "Carthage",
    "Carthage": "Carthage", "Achaemenid Empire": "Achaemenid Empire",
    "Empire of Alexander": "Macedonian Empire", "Ptolemaic Kingdom": "Ptolemaic Kingdom",
    "Seleucid Kingdom": "Seleucid Empire", "Kingdom of Lysimachus": "Kingdom of Lysimachus",
    "Chagatai Khanate": "Chagatai Khanate", "Ilkhanate": "Ilkhanate",
    "Khanate of the Golden Horde": "Golden Horde",
}
# Conservative, predeclared sample of the published Taagepera dates (no interpolation).
# Cases with no unique active matching polity are excluded and reported.
TAAGEPERA_CASES = [
    ("Achaemenid Persia", "Achaemenid Empire", -500),
    ("Achaemenid Persia", "Achaemenid Empire", -390),
    ("Alexander", "Macedonian Empire", -330), ("Alexander", "Macedonian Empire", -323),
    ("Carthage", "Carthage", -400), ("Carthage", "Carthage", -220),
    ("Rome", "Roman Republic", -200), ("Rome", "Roman Republic", -100),
    ("Rome", "Roman Empire", 117), ("Rome", "Roman Empire", 275),
    ("Seleucid", "Seleucid Empire", -270), ("Seleucid", "Seleucid Empire", -100),
    ("Ptolemaic Egypt", "Ptolemaic Kingdom", -301), ("Ptolemaic Egypt", "Ptolemaic Kingdom", -180),
    ("Mongol-Yuan", "Mongol Empire", 1227), ("Mongol-Yuan", "Mongol Empire", 1250),
    ("Golden Horde", "Golden Horde", 1310), ("Chagatai", "Chagatai Khanate", 1310),
    ("Il-Khan", "Ilkhanate", 1310),
]
SESHAT_CASES = [
    ("Achaemenid Empire", "ir_achaemenid_emp"), ("Macedonian Empire", "gr_macedonian_emp"),
    ("Carthage", None), ("Early Roman Republic", "it_roman_rep_1"),
    ("Middle Roman Republic", "it_roman_rep_2"), ("Late Roman Republic", "it_roman_rep_3"),
    ("Roman Principate", "it_roman_principate"), ("Roman Dominate", "tr_roman_dominate"),
    ("East Roman Empire", "tr_east_roman_emp"), ("Rashidun Caliphate", None),
    ("Mongol Empire", "mn_mongol_emp"), ("Great Yuan", "cn_yuan_dyn"),
    ("Ilkhanate", "ir_il_khanate"), ("Chagatai Khanate", "uz_chagatai_khanate"),
    ("Golden Horde", "ru_golden_horde"), ("Seleucid Empire", "ir_seleucid_emp"),
    ("Ptolemaic Kingdom I", "eg_ptolemaic_k_1"), ("Ptolemaic Kingdom II", "eg_ptolemaic_k_2"),
]
CONTEXT_VARS = (
    "polity_territory", "polity_population", "population_of_the_largest_settlement",
    "administrative_level", "settlement_hierarchy", "formal_legal_code",
    "full_time_bureaucrat", "market", "written_record",
)
# Manually inspected settlement IDs, not battle sites or coordinates.
CITY_CROSSWALK = {
    "Rome": "423025", "Alexandria": "727070", "Carthage": "314921",
    "Athens": "579885", "Constantinople": "520998", "Antioch": "658381",
    "Babylon": "893951", "Damascus": "678106",
}
CITY_YEARS = (-430, -200, 100, 500, 1300)

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def obtain(manifest, base, download):
    for source in manifest["inputs"]:
        path = base / source["path"]
        if not path.exists() and download:
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(path.suffix + ".part")
            try:
                with urlopen(Request(source["url"], headers={"User-Agent": "CONQUEST research"}), timeout=120) as r, tmp.open("wb") as f:
                    for block in iter(lambda: r.read(1024 * 1024), b""):
                        f.write(block)
                if sha256(tmp) != source["sha256"]:
                    raise ValueError(f"Upstream snapshot changed: {source['name']}. Use the archived original.")
                tmp.replace(path)
            finally:
                tmp.unlink(missing_ok=True)
        if not path.is_file() or sha256(path) != source["sha256"]:
            raise ValueError(f"Missing or wrong source: {path}. Use original archive with verified hashes.")

def load_clio(path):
    with zipfile.ZipFile(path) as z:
        with z.open("cliopatria.geojson") as f:
            j = json.load(f)
    by_name = defaultdict(list)
    for feat in j["features"]:
        p = feat["properties"]
        if p["Type"] == "POLITY":
            by_name[p["Name"]].append(feat)
    return len(j["features"]), sum(len(v) for v in by_name.values()), dict(by_name)

def unique_active(index, name, year):
    matches = [f for f in index.get(name, []) if f["properties"]["FromYear"] <= year <= f["properties"]["ToYear"]]
    if len(matches) != 1:
        return ("missing_at_year" if not matches else "ambiguous_at_year"), None
    f = matches[0]
    p = f["properties"]
    if not f.get("geometry") or f["geometry"]["type"] not in {"Polygon", "MultiPolygon"}:
        return "unsupported_geometry", None
    area = geometry_area_km2(f["geometry"])
    if not math.isfinite(area) or area <= 0:
        return "invalid_area", None
    return "matched", {"clio_label": name, "clio_valid_from": p["FromYear"],
                       "clio_valid_to": p["ToYear"], "clio_reported_km2": round(p["Area"]),
                       "clio_spherical_km2": round(area), "clio_wikidata": p.get("Wikidata")}

def signed_difference_pct(first, reference):
    return round(100 * (first-reference)/reference, 2) if reference > 0 else None

def summary_diffs(rows, field):
    vals = [abs(r[field]) for r in rows if r.get(field) is not None]
    return {"matched": len(vals), "median_absolute_pct": round(statistics.median(vals), 2) if vals else None,
            "within_25_pct": sum(v <= 25 for v in vals)}

def map_comparison(existing, index):
    rows = []
    for old in existing["rows"]:
        label, year = old["source_label"], old["year"]
        row = {"year": year, "basemaps_label": label, "basemaps_area_km2_rounded": old["map_area_km2_rounded"],
               "basemaps_feature_count": old["feature_count"]}
        if old.get("excluded_from_comparison"):
            row["status"] = "excluded_existing_audit"
        elif label not in BASEMAP_CROSSWALK:
            row["status"] = "not_equivalent_or_unreviewed_label"
        else:
            status, m = unique_active(index, BASEMAP_CROSSWALK[label], year)
            row["status"] = status
            if m:
                row.update(m)
                row["difference_pct_vs_clio"] = signed_difference_pct(row["basemaps_area_km2_rounded"], row["clio_spherical_km2"])
                row["difference_km2"] = row["basemaps_area_km2_rounded"] - row["clio_spherical_km2"]
        rows.append(row)
    return {"rows": rows, "status_counts": dict(Counter(r["status"] for r in rows)),
            **summary_diffs(rows, "difference_pct_vs_clio")}

def number(v):
    try:
        n = float(v)
        return n if math.isfinite(n) else None
    except (TypeError, ValueError):
        return None

def published_estimates(frame, index):
    rows = []
    for empire, name, year in TAAGEPERA_CASES:
        row = {"year": year, "taagepera_label": empire, "clio_label": name}
        matches = frame[(frame["Empire"] == empire) & (frame["Year"] == year)]
        if len(matches) != 1:
            row["status"] = "missing_or_nonunique_estimate"
        else:
            rec = matches.iloc[0]
            average = number(rec["Average"])
            if average is None or average <= 0:
                row["status"] = "invalid_estimate"
            else:
                status, m = unique_active(index, name, year)
                row["status"] = status
                if m:
                    row.update(m)
                    a = round(average * 1_000_000)
                    row["published_estimate_km2"] = a
                    row["published_reference"] = str(rec["Source"]).strip()
                    row["published_uncertainty_range"] = [round(number(rec[k])*1_000_000) if number(rec[k]) is not None else None for k in ("Min","Max")]
                    row["difference_pct_vs_estimate"] = signed_difference_pct(m["clio_spherical_km2"], a)
        rows.append(row)
    return {"workbook_total_rows": len(frame), "rows": rows, "status_counts": dict(Counter(r["status"] for r in rows)),
            **summary_diffs(rows, "difference_pct_vs_estimate")}

def date_quality(row, start, end):
    a,b = number(row["year_from"]), number(row["year_to"])
    if a is None or b is None:
        return "undated_or_partial"
    if a > b:
        return "reversed_interval"
    if a < start or b > end:
        return "outside_polity_period"
    return "within_polity_period"

def present(v):
    if pd.isna(v):
        return False
    return str(v).strip().casefold() not in {"", "unknown", "nan", "none", "n/a", "?", "u"}

def seshat_coverage(polities, sc):
    cases = []
    by_var = defaultdict(Counter)
    quality = Counter()
    for label, pid in SESHAT_CASES:
        if not pid:
            cases.append({"label": label, "status": "no_reviewed_id", "polity_id": None})
            continue
        hit = polities[polities.polity_id == pid]
        if len(hit) != 1:
            cases.append({"label": label, "status": "missing_or_nonunique_id", "polity_id": pid})
            continue
        p = hit.iloc[0]
        start, end = int(p.start_year), int(p.end_year)
        d = sc[(sc.polity_id == pid) & sc.variable_name.isin(CONTEXT_VARS)]
        out = Counter()
        codes = set()
        for _,r in d.iterrows():
            v = r.variable_name
            has_value = present(r.value_from) or present(r.value_to)
            out["rows"] += 1
            by_var[v]["rows"] += 1
            if has_value:
                codes.add(v)
                out["nonempty_rows"] += 1
                by_var[v]["nonempty_rows"] += 1
                flag = date_quality(r, start, end)
                out[flag] += 1
                by_var[v][flag] += 1
                quality[flag] += 1
                if bool(r.is_disputed) or bool(r.is_uncertain):
                    out["flagged_rows"] += 1
        cases.append({"label": label, "polity_id": pid, "status": "matched",
                      "variable_count_with_nonempty_value": len(codes), "selected_variable_count": len(CONTEXT_VARS),
                      "coding_rows": out["rows"], "nonempty_rows": out["nonempty_rows"],
                      "dated_inside_period_rows": out["within_polity_period"],
                      "undated_or_partial_rows": out["undated_or_partial"],
                      "outside_period_rows": out["outside_polity_period"],
                      "reversed_interval_rows": out["reversed_interval"],
                      "source_flagged_nonempty_rows": out["flagged_rows"]})
    return {"workbook_polity_rows": len(polities), "workbook_social_complexity_rows": len(sc),
            "selected_variables": list(CONTEXT_VARS), "polities": cases,
            "matched_polities": sum(r["status"]=="matched" for r in cases),
            "selected_polities": len(cases), "nonempty_rows": sum(quality.values()),
            "date_quality": dict(quality), "variables": [{"variable": v, **dict(by_var[v])} for v in CONTEXT_VARS],
            "note":"Counts of coding coverage only. Nonempty does not mean correct; undated rows are not assigned an arbitrary year. Original Seshat values are not republished."}

def urban_context(cities, places_path, names_path):
    wanted = set(CITY_CROSSWALK.values())
    places, aliases = {}, defaultdict(set)
    with gzip.open(places_path,"rt",encoding="utf-8-sig",newline="") as f:
        rr = csv.DictReader(f); n_places=0
        for r in rr:
            n_places += 1
            if r["id"] in wanted:
                if r["id"] in places:
                    raise ValueError("Duplicate selected Pleiades place ID")
                places[r["id"]] = r
    with gzip.open(names_path,"rt",encoding="utf-8-sig",newline="") as f:
        rr=csv.DictReader(f); n_names=0
        for r in rr:
            n_names += 1
            pid = r["pid"].rstrip("/").split("/")[-1]
            name = r["nameTransliterated"].strip() or r["nameAttested"].strip()
            if pid in wanted and name:
                aliases[pid].add(name)
    out=[]
    for city,pid in CITY_CROSSWALK.items():
        if pid not in places or "settlement" not in places[pid]["featureTypes"]:
            raise ValueError(f"Missing reviewed settlement {pid}")
        p = places[pid]
        records=[]
        for y in CITY_YEARS:
            rows = cities[(cities.City.astype(str).str.strip().str.casefold()==city.casefold()) & (cities.year==y)]
            val = number(rows.iloc[0]["PopK"]) if len(rows)==1 else None
            if val is not None and val<=0: val=None
            records.append({"year":y,"population_estimate":round(val*1000) if val is not None else None,
                            "status":"estimate" if val is not None else ("nonunique" if len(rows)>1 else "missing"),
                            "reference_page":str(rows.iloc[0]["Source"]) if val is not None else None})
        out.append({"city":city,"pleiades_id":pid,"pleiades_url":f"https://pleiades.stoa.org/places/{pid}",
                    "pleiades_title":p["title"],"distinct_name_forms":len(aliases[pid]),"estimates":records})
    return {"workbook_rows":len(cities),"pleiades_place_rows":n_places,"pleiades_name_rows":n_names,
            "selected_cities":len(out),"selected_years":list(CITY_YEARS),"available_estimates":sum(r["population_estimate"] is not None for c in out for r in c["estimates"]),
            "possible_estimates":len(out)*len(CITY_YEARS),"cities":out,
            "note":"Contextual historical urban estimates, not population censuses or evidence of a military result. Name counts describe catalog entries, not historical city prominence. No missing values filled."}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir",type=Path,default=ROOT/"data/raw/research")
    parser.add_argument("--download",action="store_true")
    parser.add_argument("--territories",type=Path,default=ROOT/"results/territories.json")
    parser.add_argument("--output",type=Path,default=ROOT/"results/research-v2.json")
    a=parser.parse_args()
    manifest=json.loads((ROOT/"extended_sources.json").read_text())
    obtain(manifest,a.source_dir,a.download)
    base=a.source_dir/"Planned"
    n,pol,index=load_clio(base/"Cliopatria/cliopatria.geojson.zip")
    old=json.loads(a.territories.read_text())
    emp=pd.read_excel(base/"Taagepera/empsizes.xls",sheet_name="Taagepera",engine="xlrd")
    city=pd.read_excel(base/"Taagepera/citypopsizes.xls",sheet_name="Sheet1",engine="xlrd")
    x=base/"Seshat/Polaris2026.xlsx"
    polities=pd.read_excel(x,sheet_name="Polities",engine="openpyxl")
    sc=pd.read_excel(x,sheet_name="Social complexity",engine="openpyxl")
    result={
        "schema_version":"2.0","title":"CONQUEST – cross-source research",
        "source_manifest":"extended_sources.json",
        "cliopatria_inventory":{"feature_count":n,"polity_feature_count":pol,"unique_polity_labels":len(index)},
        "map_comparison":map_comparison(old,index),
        "published_area_comparison":published_estimates(emp,index),
        "seshat_context_coverage":seshat_coverage(polities,sc),
        "urban_context":urban_context(city,base/"Pleiades/pleiades-places-latest.csv.gz",base/"Pleiades/pleiades-names-latest.csv.gz"),
        "limitations":["Political entity correspondences are manually selected and not independent historical verification.",
                        "Cliopatria and Historical Basemaps may share map ancestry. Boundaries and sovereignty definitions are approximate.",
                        "Both mapped areas use the same spherical method (baseline rounded to 1000 km², gross features), separate source-reported area retained.",
                        "Taagepera historical estimates and mapped areas can disagree, not a measurement of accuracy. No nearest-year matching or interpolating.",
                        "Polaris coverage audit includes missing and out-of-period data; original coded values are not published.",
                        "Urban estimates are selected contextual observations; missingness is preserved and Pleiades identifiers are not battle coordinates."],
    }
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")
    print("Wrote",a.output)
    for k in ("map_comparison","published_area_comparison"):
        print(k,{kk:vv for kk,vv in result[k].items() if kk!="rows"})
    print("Seshat",result["seshat_context_coverage"]["matched_polities"],result["seshat_context_coverage"]["date_quality"])
    print("Urban",result["urban_context"]["available_estimates"],"/",result["urban_context"]["possible_estimates"])

if __name__=="__main__":
    main()
