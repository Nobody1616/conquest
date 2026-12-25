# CONQUEST — Beyond the Battlefield

**An exploratory study of historical military outcomes, political geography and data reliability.**

[Deutsch: Projekt einfach erklärt](docs/README-DE.md) · [Methodology](docs/methodology.md) · [Used sources](docs/source-intake.md) · [Research v2](docs/research-v2.md) · [Territorial case studies](docs/territorial-analysis.md) · [Dashboard data](results/dashboard-data.json) · [Atlas map data](results/atlas-map.json)

| Scope | Data quality | Spatial analysis |
| :--- | :--- | :--- |
| **10** commanders | **85/202** strict title/year links (42.1%) | **9** map snapshots |
| **188** distinct source events | **12** additional review candidates at 0.80 (not verified) | **30** approximate area estimates |

## 1. What was built

A reproducible Python data pipeline that compares recorded outcomes for ten ancient and medieval commanders, audits how well two public event catalogs agree, and analyzes historical political boundaries. The repository includes downloadable-source manifests, tests, case studies, cross-source territorial and context analyses and a frontend-ready JSON export for an interactive research report.

**Status:** original analyses reproduced on full raw files and research v2 completed. Dashboard and atlas data exports are ready; the public Lovable frontend has not been verified. Independent historical validation and manual candidate review remain open.

## Research v2 — new findings

| Evidence analysis | Result |
|---|---|
| Cross-map comparison | 22/30 original polity–year pairs matched; median absolute area disagreement 23.06% relative to Cliopatria |
| Published estimates | 19 selected exact-year comparisons with Taagepera; median absolute difference 18.16% relative to published estimates |
| Context data reliability | 16/18 reviewed Polaris contexts; 60/177 nonempty coding rows inside polity dates; 110 undated/partial and 7 outside |
| Urban context | 8 Pleiades-linked cities, 24/40 historical population observations from Chandler |

[Full data preparation and methods](docs/research-v2.md) · [Research v2 JSON](results/research-v2.json) · [Lovable integration brief](docs/lovable-research-v2.md)

These are descriptive comparisons, not error measurements against historical ground truth.

## 2. Why it was built

A win-rate table can look convincing while hiding incomplete records, different definitions and historical uncertainty. A field commander's recorded victories also do not necessarily imply lasting political success.

**Research questions**
- How sensitive are recorded performance summaries to catalog coverage and matching rules?
- How does the mapped political footprint of states change across historical snapshots?
- What can these data support, and what can they not establish?

## 3. How it fits together

```mermaid
flowchart TD
    A[Historical Generals CSV] --> C[Python: clean and reconcile outcomes]
    B[Wikidata event catalog] --> D[Python: exact linkage and candidate audit]
    C --> D
    E[Historical Basemaps GeoJSON] --> F[Python: calculate and audit map areas]
    D --> G[Aggregate JSON results]
    F --> G
    G --> H[Dashboard and atlas data exports]
    G --> I[Case studies and methodology]
    K[Cliopatria, Taagepera, Polaris, Pleiades, Chandler] --> L[Python: source crosswalk and coverage audit]
    L --> H
    H -.-> J[Lovable research dashboard handoff]
```

**Stack:** Python 3.10+ · pandas · xlrd · openpyxl · CSV · XLS/XLSX · GeoJSON · JSON · unit tests · Git/GitHub · Lovable (planned presentation).

| Source | Use |
| --- | --- |
| [Historical Generals](https://github.com/connor122721/historic-generals-wikiscraping) | Commander-event outcomes and published aggregate counts |
| [Every Battle in History](https://github.com/Tristan-Hotham/every-battle) | Second catalog for normalized label/year linkage; correlated with Wikipedia |
| [Historical basemaps](https://github.com/aourednik/historical-basemaps) | Approximate historical political boundaries |
| [Cliopatria](https://github.com/Seshat-Global-History-Databank/cliopatria) | Cross-source mapped area comparison |
| [Taagepera and Chandler workbooks (UCR)](https://irows.ucr.edu/papers/irows22/irows22.htm) | Historical published estimates of area and urban population |
| [Seshat Polaris-2026](https://seshatdatabank.info/data) | Societal context coverage and temporal-quality audit |
| [Pleiades](https://pleiades.stoa.org/downloads) | Reviewed settlement IDs and historical-name coverage |
| [Historical references](docs/territorial-analysis.md) | Oxford, Metropolitan Museum of Art, Cambridge and Columbia University context |

Source versions, hashes and attribution: [CSV sources](sources.json) · [map sources](geo_sources.json) · [atlas sources](atlas_sources.json) · [extended sources](extended_sources.json). Only actual analysis and context sources are listed.

### Reproduce the analysis

```bash
git clone https://github.com/Nobody1616/conquest.git
cd conquest
python analysis.py --download
python candidate_audit.py
python territory_analysis.py --download
python atlas_export.py
python -m pip install -r requirements-research.txt
python extended_analysis.py --download
python export_dashboard_data.py
python -m unittest discover -s tests -v
```

No paid API is required. The v1 analysis uses the standard library; the v2 workbook readers use pinned pandas, xlrd and openpyxl. A changed download fails the hash check; use the local original archive via `python extended_analysis.py --source-dir /path/to/CONQUEST-Sources/Datasets`. Source files are not copied into this repository.

## 4. What broke and how it was addressed

| Issue encountered | Response |
| --- | --- |
| The two source catalogs handle years before the common era differently | Convert the primary source's negative BCE years to the catalog's astronomical year convention. |
| Many source labels do not match exactly | Keep strict results separate; generate possible same-year review candidates and test three similarity thresholds. No unverified match is promoted. |
| A large Cliopatria archive could not be retrieved through the available GitHub connector | Used pinned Historical basemaps snapshots for the prototype; the archive was later acquired and compared in research v2. Independent historical validation remains open. |
| Three Mongol successor-state geometries are identical across two map snapshots | Detect repeated geometry by hashing coordinates, rather than describing the repeated records as proof of historical stability. |
| Sources can share events or overlapping boundaries | Count commander–event assignments separately from unique source events; report gross mapped areas, not unvalidated territory unions. |

## 5. The result

| Finding | Evidence |
| --- | --- |
| Primary source aggregation | All 10 commander summaries reproduced from detailed source records |
| Strict source linkage | 85 of 202 assignments; 83 of 188 distinct events |
| Candidate sensitivity | Among 105 unresolved distinct events: 22 candidates at 0.70, 12 at 0.80, 6 at 0.90; 0 additional confirmed links |
| Outcome sensitivity | Hannibal: 17/27 wins (62.96%) in the primary source vs 9/12 (75.00%) within the linked subset |
| Political geography | 30 selected label/snapshot pairs; all have approximate boundaries |
| Geometry reuse | 3 of 4 Mongol successor-state geometries exactly identical across 1279/1300 source snapshots |
| Atlas export | 13 source-map snapshots, 7 historical contexts, 78 region-linked events (out of 83 strict distinct links) |
| Software checks | 25 automated tests passed locally (19 original + 6 new) |

These findings describe the input data and matching process—not a complete historical record, causal relationship, verified ranking of military ability, or proof that unmatched events did not occur.

### Explore the work

- [Full methodology and limitations](docs/methodology.md)
- [Territorial case studies: Rome, Carthage, Alexander, Mongol successor states](docs/territorial-analysis.md)
- [Source linkage results](results/summary.json) · [candidate audit](results/candidate-audit.json) · [territory results](results/territories.json)
- [Atlas-first Lovable redesign](docs/lovable-redesign.md) · [atlas map documentation](docs/atlas-map.md) · [atlas map JSON export](results/atlas-map.json)
- [Original Lovable build brief](docs/lovable-prompt.md) · [dashboard JSON export](results/dashboard-data.json)

### Next steps

1. Independently review possible catalog links, source ancestry and map outliers (cross-source comparison complete; not independent validation).
2. Update the existing Lovable dashboard using the [research-v2 brief](docs/lovable-research-v2.md); verify live data loading and charts.
3. Publish the live demo and update this README with screenshots.

**Transparency:** AI assistance was used for the code, analysis and documentation. All original CSV and map snapshots and the new archived input files were read locally in full and hash-checked. Full data analyses were run and local tests passed. No CI or independent historical validation is claimed. The new analysis and documentation were prepared with AI assistance.
