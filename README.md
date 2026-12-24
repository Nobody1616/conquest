# CONQUEST — Beyond the Battlefield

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

The second analysis measures the mapped area of selected political entities across nine dated snapshots from [Historical basemaps](https://github.com/aourednik/historical-basemaps), pinned in [geo_sources.json](geo_sources.json). It connects the commander analysis to political continuity without attributing territorial changes to individuals.

| Finding | Result |
| --- | --- |
| Selected political label/year pairs | 30 |
| Approximate boundaries | 30/30 |
| Identical successor-state geometries across 1279 and 1300 | 3 of 4 |
| Alexander's empire, 323 BCE snapshot | ~4.98 million km² mapped area |
| Source chronology flag | 1200 Mongol Empire label excluded |

Rome and Carthage show very different geographic changes across the selected centuries, while Alexander's political successors are represented as separate entities. Repeated Mongol successor geometries show why apparent territorial stability can reflect the resolution of the underlying dataset. All areas are approximate gross mapped areas rounded to 1,000 km², not established historical land measurements.

Explore the [territorial analysis and case studies](docs/territorial-analysis.md), the [computed geographic results](results/territories.json) and the [reproducible code](territory_analysis.py).

## Data and provenance

Three CSV inputs from two projects, pinned to verified Git commit and blob hashes in [sources.json](sources.json). [Historical Generals](https://github.com/connor122721/historic-generals-wikiscraping) supplies both detailed source records and an existing commander overview. [Every Battle in History](https://github.com/Tristan-Hotham/every-battle) supplies a Wikidata catalog for title/year linkage only, not independent outcome labels. Its original report is available at [Zenodo](https://doi.org/10.5281/zenodo.23857870).

- Historical Generals data: Wikipedia contributors, CC BY-SA 4.0; prepared by connor122721. The published aggregates derived from that data retain CC BY-SA 4.0.
- Every Battle in History: Wikidata contributors (CC0), compiled by Tristan Hotham; catalog CC BY 4.0. Credit and source links are retained.
- The input files are downloaded on demand rather than republished. Only aggregate outputs are committed.
- Historical basemaps (repository GPL-3.0, aourednik and contributors): source of nine historical snapshots; original geometry not republished. [Geospatial source manifest](geo_sources.json).
- [Cliopatria](https://github.com/Seshat-Global-History-Databank/cliopatria), CC BY 4.0, is planned as a second historical border source; retrieval of the large archive failed, so independent geometric validation is pending.
- Published comparison: [Ethan Arsht (2017)](https://medium.com/data-science/napoleon-was-the-best-general-ever-and-the-math-proves-it-86efed303eeb). That earlier analysis also acknowledged gaps in coverage, especially around the Mongol figures.

## Reproduce

Python 3.10+; standard library only. From the repository root:

```bash
python analysis.py --download
python territory_analysis.py --download
python -m unittest discover -s tests -v
```

Downloads are verified against the pinned Git blob hashes. The analysis writes [results/summary.json](results/summary.json). The pipeline calculates outcome counts from the detailed records, reconciles them with the published overview, and computes exact-title/year linkage and subset sensitivity. A negative BCE year in the primary table is converted to astronomical notation to compare with the Wikidata catalog. Candidate labels are normalized for punctuation, accents and capitalization; matching uses both source title and Wikipedia URL title. Multiple same-year candidates are marked ambiguous.

The initial results were calculated from the full source CSVs via GitHub, then checked using the Python implementation with a local projection of the real selected records and all relevant catalog candidates. For the geospatial analysis, two independent implementations agreed for all 30 selected label-year pairs; 10 total automated tests pass. Full network-based CLI reproduction remains to be run in an environment with access to the pinned raw GitHub URLs.

## Roadmap

- [x] Pin and inspect source files.
- [x] Recompute source outcomes and establish an exact-match baseline.
- [x] Export aggregate results and add linkage tests.
- [ ] Review unresolved matches under documented criteria and estimate false-link risk on a small manually checked sample.
- [x] Analyze historical map snapshots from Historical basemaps and document uncertainty.
- [ ] Validate against Cliopatria and review possible polygon overlap.
- [x] Add three preliminary historical case studies on the distinction between recorded results and political continuity.
- [ ] Build a static interactive research report using the verified results.

**Scope:** educational historical data analysis. Source uncertainty and limitations are central; no claims of a complete historical record or actionable military predictions.

AI assistance was used for data-processing code and project setup. Results should be reviewed and understood before presenting the project.
