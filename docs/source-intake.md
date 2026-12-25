# CONQUEST — Used sources and original data

This public register lists only sources that contributed to an executed analysis or documented historical/methodological context. Sources collected for possible future work are not presented here as used. Raw files are retained locally and not pushed into the repository.

## Executed analyses: original files

| Source | Files | Actual contribution |
|---|---|---|
| [Historical Generals](https://github.com/connor122721/historic-generals-wikiscraping) | generals.csv, battles.csv | Outcome aggregation and detailed records |
| [Every Battle in History](https://github.com/Tristan-Hotham/every-battle) | catalog.csv | Title/year linkage and candidate sensitivity |
| [Historical Basemaps](https://github.com/aourednik/historical-basemaps) | GeoJSON snapshots | 9 analyzed maps (one audit-only label), 13 display frames; 30 areas |
| [Cliopatria](https://github.com/Seshat-Global-History-Databank/cliopatria) | cliopatria.geojson.zip | 22 cross-map matches; same-year comparison with published area estimates |
| [Taagepera empire sizes](https://irows.ucr.edu/research/citemp/data/empsizes.xls) | empsizes.xls | 19 selected exact-year published area comparisons |
| [Chandler city populations](https://irows.ucr.edu/research/citemp/data/citypopsizes.xls) | citypopsizes.xls | Historical population grid for 8 cities |
| [Seshat Polaris-2026](https://github.com/Seshat-Global-History-Databank/build_polaris_dataset) | Polaris2026.xlsx | 9 societal variables; temporal coverage by political context |
| [Pleiades](https://pleiades.stoa.org/downloads) | places and names CSV.gz | Reviewed place IDs and name-form coverage |

Exact source files, attribution and version checks: [CSV sources](../sources.json), [baseline maps](../geo_sources.json), [atlas frames](../atlas_sources.json), [research v2](../extended_sources.json).

Original files are available in the downloaded local CONQUEST-Sources archive. The 1200 CE baseline map used only in the original audit (not an atlas display frame) was acquired separately on the full-data rerun; the pinned URL is in geo_sources.json and the territory script downloads it with --download.

## Method and historical references actually consulted

The methods for each source and five research/method references are documented in [research-v2.md](research-v2.md). Historical context references for the original selected case studies are linked in [territorial-analysis.md](territorial-analysis.md) and the map manifest. No additional chronicles or inaccessible datasets are claimed to have been analyzed.

## Reproducibility and limitations

The original data and new archives have been successfully read in full and validated against source hashes. [README](../README.md) describes the commands. Underlying data reuse terms differ; the public repository contains code, source links, selected derived outputs and provenance, not full source datasets. Missing or unmatched records are explicit, and agreement is not independent verification.
