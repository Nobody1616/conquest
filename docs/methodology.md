# CONQUEST — Detailed methodology and findings

**Historical military data analysis & geospatial visualization**

An exploratory, reproducible study of how source coverage and data quality influence numerical comparisons of ancient and medieval commanders. The objective is not to identify the "greatest" commander, but to understand the limits of the recorded evidence and how military outcomes relate to longer-term political history.

## Phase 1: Source linkage audit

**Research question:** How much do historical outcome summaries change when the underlying recorded events are restricted to records that can be linked by normalized English title and year in a second public catalog?

| Metric | Preliminary result |
| --- | ---: |
| Selected commanders | 10 |
| Commander–event assignments | 202 |
| Distinct event URLs in the primary source | 188 |
| Unambiguous title-and-year links | 85 (42.08%) |
| No matching normalized English title | 114 |
| Title match with missing year | 1 |
| Title match with different year | 2 |
| Primary aggregate counts reproduced | 10/10 |

The exact-match subset changes the apparent outcome distribution. For Hannibal, the primary source records 17 victories in 27 assignments (62.96%); the linked subset contains 9 victories in 12 assignments (75.00%). This is a descriptive sensitivity check, not a claim about historical accuracy or a prediction of military performance.

The two catalogs derive from the Wikipedia/Wikidata ecosystem and are **not independent historical witnesses**. A failed automated match may represent a spelling difference, a missing English label, a chronology discrepancy, different catalog scope, or a missing record. The linked subset is selected, not random; the outcome figures refer to the sources, not a complete historical career. Multiple commanders can share an event, so assignments must not be counted as distinct battles.

## Phase 2: Historical political geography

The second analysis measures the mapped area of selected political entities across nine dated snapshots from [Historical basemaps](https://github.com/aourednik/historical-basemaps), pinned in [geo_sources.json](../geo_sources.json). It connects the commander analysis to political continuity without attributing territorial changes to individuals.

| Finding | Result |
| --- | --- |
| Selected political label/year pairs | 30 |
| Approximate boundaries | 30/30 |
| Identical successor-state geometries across 1279 and 1300 | 3 of 4 |
| Alexander's empire, 323 BCE snapshot | ~4.98 million km² mapped area |
| Source chronology flag | 1200 Mongol Empire label excluded |

Rome and Carthage show very different geographic changes across the selected centuries, while Alexander's political successors are represented as separate entities. Repeated Mongol successor geometries show why apparent territorial stability can reflect the resolution of the underlying dataset. All areas are approximate gross mapped areas rounded to 1,000 km², not established historical land measurements.

Explore the [territorial analysis and case studies](territorial-analysis.md), the [computed geographic results](../results/territories.json) and the [reproducible code](../territory_analysis.py).

## Phase 3: Candidate linkage sensitivity

The strict linkage baseline uses unambiguous normalized English label or source-URL title plus converted year. The primary source's negative BCE year is converted to astronomical notation to match the Wikidata catalog (e.g., 44 BCE corresponds to astronomical year −43). Distinct event URLs and commander-event assignments are reported separately because multiple selected commanders may share an event.

Strict linkage yields **83 of 188 distinct events** and **85 of 202 commander-event assignments**. There are 105 unresolved distinct events (117 assignments).

For each unresolved record, `candidate_audit.py` examines all English-labeled catalog records from its converted source year. This is the blocking rule; it cannot detect alternatives from a different year or those missing a year. The procedure:

1. Normalize case, punctuation, and diacritics; remove generic title words (e.g., "of", "battle", "siege").
2. Calculate token-set Jaccard similarity and symmetric sequence similarity. Take the larger of the two.
3. Keep the best score for each distinct catalog QID across both the source title and source URL title.
4. A possible candidate needs to exceed a chosen threshold and have a margin of at least 0.10 above the runner-up.
5. Repeat with thresholds 0.70, 0.80 and 0.90, without promoting any uncertain candidate to strict results.

| Minimum similarity | Distinct review candidates | Review-candidate assignments | Distinct unresolved with no qualifying candidate |
| --- | ---: | ---: | ---: |
| 0.70 | 22 | 24 | 83 |
| 0.80 | 12 | 13 | 93 |
| 0.90 | 6 | 7 | 99 |

All 105 distinct unresolved events fall into either the review-candidate or no-candidate category in these runs; none met the implemented ambiguous-candidate class. This is not evidence that candidates are correct. A score is not a calibrated likelihood, and there is no independent labeled validation set. Precision and recall cannot be estimated from these results alone. This exploration addresses the question of **how matching rules alter the review workload**, not how many additional links have been verified.

The original CSVs were fully read through the connector; local Python used a source projection containing all selected event records and all catalog records relevant to exact matching or the same-year candidate search. The set of 361 relevant catalog rows was built from the full catalog. The outputs only contain aggregates; specific candidate records are deliberately not published.

Outputs: [candidate audit](../results/candidate-audit.json) · [code](../candidate_audit.py) · [dashboard export](../results/dashboard-data.json).

## Presentation export

`export_dashboard_data.py` combines the three aggregate result JSON files, verifies their overlapping counts, and produces a single frontend-ready JSON with schema version 1.0, including the additive research_v2 object when available. The Lovable brief specifies how to present the results without turning review candidates into confirmed links or inventing missing historical data. The dashboard itself is not yet built or deployed.

## Data and provenance

Three CSV inputs from two projects, pinned to verified Git commit and blob hashes in [sources.json](../sources.json). [Historical Generals](https://github.com/connor122721/historic-generals-wikiscraping) supplies both detailed source records and an existing commander overview. [Every Battle in History](https://github.com/Tristan-Hotham/every-battle) supplies a Wikidata catalog for title/year linkage only, not independent outcome labels. Its original report is available at [Zenodo](https://doi.org/10.5281/zenodo.23857870).

- Historical Generals data: Wikipedia contributors, CC BY-SA 4.0; prepared by connor122721. The published aggregates derived from that data retain CC BY-SA 4.0.
- Every Battle in History: Wikidata contributors (CC0), compiled by Tristan Hotham; catalog CC BY 4.0. Credit and source links are retained.
- The input files are downloaded on demand rather than republished. Only aggregate outputs are committed.
- Historical basemaps (repository GPL-3.0, aourednik and contributors): source of nine historical snapshots; original geometry not republished. [Geospatial source manifest](../geo_sources.json).
- [Cliopatria](https://github.com/Seshat-Global-History-Databank/cliopatria), CC BY 4.0, was initially unavailable. It is now retrieved and compared in [research v2](research-v2.md); this is a cross-source comparison, not proof of historical accuracy.
- Published comparison: [Ethan Arsht (2017)](https://medium.com/data-science/napoleon-was-the-best-general-ever-and-the-math-proves-it-86efed303eeb). That earlier analysis also acknowledged gaps in coverage, especially around the Mongol figures.

## Reproduce

Python 3.10+; standard library only. From the repository root:

```bash
python analysis.py --download
python candidate_audit.py
python territory_analysis.py --download
python export_dashboard_data.py
python -m unittest discover -s tests -v
```

Downloads are verified against the pinned Git blob hashes. The analysis writes [results/summary.json](../results/summary.json). The pipeline calculates outcome counts from the detailed records, reconciles them with the published overview, and computes exact-title/year linkage and subset sensitivity. A negative BCE year in the primary table is converted to astronomical notation to compare with the Wikidata catalog. Candidate labels are normalized for punctuation, accents and capitalization; matching uses both source title and Wikipedia URL title. Multiple same-year candidates are marked ambiguous.

The initial results were calculated from the full source CSVs via GitHub, then checked using the Python implementation with a local projection of the real selected records and all relevant catalog candidates. For the geospatial analysis, two independent implementations agreed for all 30 selected label-year pairs; 16 total automated tests pass. Full network-based CLI reproduction remains to be run in an environment with access to the pinned raw GitHub URLs.

## Roadmap

- [x] Pin and inspect source files.
- [x] Recompute source outcomes and establish an exact-match baseline.
- [x] Export aggregate results and add linkage tests.
- [x] Generate candidate matches for unresolved events and audit threshold sensitivity.
- [ ] Manually validate candidates using explicit independent sources; no precision/recall estimate yet.
- [x] Analyze historical map snapshots from Historical basemaps and document uncertainty.
- [x] Compare with Cliopatria (research v2).
- [ ] Review possible polygon overlap and source ancestry; independent historical validation remains open.
- [x] Add three preliminary historical case studies on the distinction between recorded results and political continuity.
- [ ] Build a static interactive research report using the verified results.

**Scope:** educational historical data analysis. Source uncertainty and limitations are central; no claims of a complete historical record or actionable military predictions.

AI assistance was used for data-processing code and project setup. Results should be reviewed and understood before presenting the project.
