# CONQUEST — Beyond the Battlefield

**An exploratory study of historical military outcomes, political geography and data reliability.**

[Deutsch: Projekt einfach erklärt](docs/README-DE.md) · [Methodology](docs/methodology.md) · [Source inventory & downloads](docs/source-intake.md) · [Territorial case studies](docs/territorial-analysis.md) · [Dashboard data](results/dashboard-data.json) · [Atlas map data](results/atlas-map.json)

| Scope | Data quality | Spatial analysis |
| :--- | :--- | :--- |
| **10** commanders | **85/202** strict title/year links (42.1%) | **9** map snapshots |
| **188** distinct source events | **12** additional review candidates at 0.80 (not verified) | **30** approximate area estimates |

## 1. What was built

A reproducible Python data pipeline that compares recorded outcomes for ten ancient and medieval commanders, audits how well two public event catalogs agree, and analyzes historical political boundaries. The repository includes downloadable-source manifests, tests, case studies and a frontend-ready JSON export for an interactive research report.

**Status:** analysis, dashboard export and atlas map export complete for this prototype; interactive dashboard not yet deployed. Independent territory validation and manual candidate review remain open.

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
    H -.-> J[Planned Lovable research dashboard]
```

**Stack:** Python 3.10+ · CSV · GeoJSON · JSON · standard-library unit tests · Git/GitHub · Lovable (planned presentation).

| Source | Use |
| --- | --- |
| [Historical Generals](https://github.com/connor122721/historic-generals-wikiscraping) | Commander-event outcomes and published aggregate counts |
| [Every Battle in History](https://github.com/Tristan-Hotham/every-battle) | Second catalog for normalized label/year linkage; correlated with Wikipedia |
| [Historical basemaps](https://github.com/aourednik/historical-basemaps) | Approximate historical political boundaries |
| [Historical references](docs/territorial-analysis.md) | Oxford, Metropolitan Museum of Art, Cambridge and Columbia University context |

Source versions, Git blob hashes, attribution and licenses: [CSV sources](sources.json) · [map sources](geo_sources.json) · [atlas sources](atlas_sources.json).

### Reproduce the analysis

```bash
git clone https://github.com/Nobody1616/conquest.git
cd conquest
python analysis.py --download
python candidate_audit.py
python territory_analysis.py --download
python export_dashboard_data.py
python atlas_export.py
python -m unittest discover -s tests -v
```

No paid API or third-party Python package is required. The scripts check pinned source file hashes before reading raw data. Source files are downloaded on demand rather than copied into this repository.

## 4. What broke and how it was addressed

| Issue encountered | Response |
| --- | --- |
| The two source catalogs handle years before the common era differently | Convert the primary source's negative BCE years to the catalog's astronomical year convention. |
| Many source labels do not match exactly | Keep strict results separate; generate possible same-year review candidates and test three similarity thresholds. No unverified match is promoted. |
| A large Cliopatria archive could not be retrieved through the available GitHub connector | Use pinned Historical basemaps snapshots for the prototype; independent Cliopatria validation is still pending. |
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
| Software checks | 19 automated tests passed locally |

These findings describe the input data and matching process—not a complete historical record, causal relationship, verified ranking of military ability, or proof that unmatched events did not occur.

### Explore the work

- [Full methodology and limitations](docs/methodology.md)
- [Territorial case studies: Rome, Carthage, Alexander, Mongol successor states](docs/territorial-analysis.md)
- [Source linkage results](results/summary.json) · [candidate audit](results/candidate-audit.json) · [territory results](results/territories.json)
- [Atlas-first Lovable redesign](docs/lovable-redesign.md) · [atlas map documentation](docs/atlas-map.md) · [atlas map JSON export](results/atlas-map.json)
- [Original Lovable build brief](docs/lovable-prompt.md) · [dashboard JSON export](results/dashboard-data.json)

### Next steps

1. Acquire and inspect the additional sources using the [source intake plan](docs/source-intake.md); review possible catalog links and compare territory estimates against Cliopatria and Taagepera where comparable.
2. Build and verify the atlas-first interactive dashboard using the aggregate and map exports; browser runtime retrieval still needs to be tested.
3. Publish the live demo and update this README with screenshots.

**Transparency:** AI assistance was used for the code, analysis and documentation. Full source CSVs and map snapshots were read through GitHub; local Python checks used relevant source projections, and full network-based reproduction with the pinned raw URLs remains to be tested. The collected test results are local, not a claim of CI status.
