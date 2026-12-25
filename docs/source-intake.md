# Source intake and validation plan — CONQUEST

Last updated: 2026-12-25. This register distinguishes data actually used in the existing prototype from proposed sources. A listed reference is not evidence that its records have been imported or its claims verified.

## 1. Existing inputs and reproducibility

The existing repository does not contain copied upstream raw datasets. The pinned URLs, versions, Git blob hashes and attribution are in [sources.json](../sources.json), [geo_sources.json](../geo_sources.json) and [atlas_sources.json](../atlas_sources.json). [README](../README.md) documents the Python reproduction commands and limitations.

| Source | Actual use | Status |
|---|---|---|
| [Historical Generals: generals.csv](https://raw.githubusercontent.com/connor122721/historic-generals-wikiscraping/4be6df4e0d7791c3fe25ff85a5311938884285d5/data/generals.csv) | Aggregate records (19,420 rows) | analyzed |
| [Historical Generals: battles.csv](https://raw.githubusercontent.com/connor122721/historic-generals-wikiscraping/4be6df4e0d7791c3fe25ff85a5311938884285d5/data/battles.csv) | Detailed records (13,067 rows) | analyzed |
| [Every Battle: battles.csv](https://raw.githubusercontent.com/Tristan-Hotham/every-battle/a83e829feb1b71495dd27e2656c9d1d3255b70e2/data/battles.csv) | Catalog (20,202 rows); save as catalog.csv | analyzed |
| [Historical basemaps](https://github.com/aourednik/historical-basemaps) | 9 analyzed snapshots, 30 approximate polity–year area entries; 13 atlas frames total | analyzed |

The catalog sources share Wikipedia/Wikidata provenance. Agreement does not independently verify a historical event. The geographical files are available through the pinned manifest rather than copied here. Results: [summary](../results/summary.json), [territories](../results/territories.json), [atlas](../results/atlas-map.json).

For a local copy, download the repository ZIP (Code > Download ZIP), extract it, and run from the extracted directory with Python 3.10+:
```bash
python analysis.py --download
python territory_analysis.py --download
python candidate_audit.py
python export_dashboard_data.py
python atlas_export.py
python -m unittest discover -s tests -v
```
The existing scripts save raw inputs in `data/raw/` (ignored by git), verify source hashes and produce aggregate outputs. This network-based end-to-end reproduction is still to be verified as described in the README.

## 2. Download next — original data, not results or screenshots

Download the following three files first. Keep original filenames and archives intact; upload the files to the working conversation or make them available in the local project workspace. Do not push raw archives to public GitHub yet.

| Priority | Source and download | Acquisition status | Intended analysis |
|---|---|---|---|
| 1 | [Seshat Social Complexity Variables](https://seshat-db.com/sc/scvars/) — click **Download All (.CSV)** | not imported; exact export version and license to inspect | Polity and period alignment; population, administration and urban context where available |
| 2 | [Taagepera empire sizes XLS](https://irows.ucr.edu/research/citemp/data/empsizes.xls) ([UCR study linking file](https://irows.ucr.edu/papers/irows22/irows22.htm)) | not imported; workbook availability, unit conventions and reuse terms to inspect | Compare published territorial estimates against mapped areas for comparable dates and entities |
| 3 | [Cliopatria geojson ZIP](https://github.com/Seshat-Global-History-Databank/cliopatria/blob/main/cliopatria.geojson.zip) — use the file's download control; [repository](https://github.com/Seshat-Global-History-Databank/cliopatria) | prior archive retrieval unsuccessful; not imported; identify downloaded version/hash | Compare area estimates and boundary coverage; note shared source lineage, differing area methods and temporal coverage |

For each source, record actual download date, upstream URL, release/commit (if available), original file name, SHA-256, license and citation before parsing. Keep the original files unchanged. The proposed sources have not yet been inspected in full, so no claim is made about exact coverage of the ten commanders or their states.

## 3. Next-stage datasets (optional until the first three are inspected)

| Source | How to obtain | Proposed use and limitations |
|---|---|---|
| [Pleiades](https://pleiades.stoa.org/downloads) | [archival releases](https://github.com/isawnyu/pleiades.datasets/releases); places CSV and names CSV or JSON | Historical place-name reconciliation and non-operational map context; CC BY 3.0 with attribution |
| [Reba, Reitsma & Seto historical urban population](https://data.nasa.gov/dataset/historical-urban-population-3700-bc-ad-2000) | [Paper with Figshare data citations](https://pmc.ncbi.nlm.nih.gov/articles/PMC4896125/): [data 1](https://doi.org/10.6084/m9.figshare.2059494), [data 2](https://doi.org/10.6084/m9.figshare.2059497), [data 3](https://doi.org/10.6084/m9.figshare.2059500) | Historic city population estimates; report temporal and geographic uncertainty; verify data terms |
| [Digital Prosopography of the Roman Republic](https://romanrepublic.ac.uk/) ([code](https://github.com/kingsdigitallab/dprr-django)) | inspect linked-data/export access and reuse terms | Roman Republican political careers, where covered; not a battle-outcome dataset |
| [Coin Hoards of the Roman Empire](https://chre.ashmus.ox.ac.uk/) and [OCRE](https://numismatics.org/ocre/) | inspect export and separate data/image terms | Optional archaeological context for Roman Empire; do not infer wealth or military strength from hoard counts |

## 4. Reading folder (reference material, separate from numerical dataset files)

Save PDFs locally where the publisher offers them. Links do not imply permission to republish the full documents. For web editions, keep a link and precise author/work/edition reference; quotes require verification and translation attribution.

Academic papers:
- Bennett et al. (2025), [Cliopatria](https://doi.org/10.1038/s41597-025-04516-9).
- Taagepera, [Size and Duration of Empires: Systematics of Size](https://escholarship.org/uc/item/8vx325vq).
- Turchin et al. (2018), [Quantitative historical analysis uncovers a single dimension of complexity](https://pmc.ncbi.nlm.nih.gov/articles/PMC5777031/).
- Reba, Reitsma & Seto (2016), [Spatializing 6,000 years of global urbanization](https://doi.org/10.1038/sdata.2016.34).
- [Upward sweeps of empire and city growth since the Bronze Age](https://irows.ucr.edu/papers/irows22/irows22.htm).

Historical texts for qualitative source criticism (not yet systematically coded in this project):
- Alexander, Caesar, Pompey: [Plutarch, Parallel Lives](https://penelope.uchicago.edu/Thayer/e/roman/texts/plutarch/lives/) and [Cassius Dio, Roman History](https://penelope.uchicago.edu/thayer/e/roman/texts/cassius_dio/home.html).
- Hannibal and Scipio: [Polybius, Histories](https://penelope.uchicago.edu/thayer/e/roman/texts/polybius/home.html).
- Belisarius: [Procopius, History of the Wars](https://www.gutenberg.org/ebooks/16764).
- Khalid ibn al-Walid: [al-Baladhuri, Origins of the Islamic State](https://en.wikisource.org/wiki/The_Origins_of_the_Islamic_State), digitized translation, check proofreading.
- Genghis Khan and Subutai: [Secret History of the Mongols, de Rachewiltz translation](https://cdn.angkordatabase.asia/libs/docs/Rachewiltz-The-Secret-History-of-the-Mongols.pdf); [Columbia University context](https://afe.easia.columbia.edu/mongols/pop/genghis/genghis_pop.htm).
- Aurelian: Roman coinage evidence via OCRE and CHRE (above); a historical textual reference still needs validation.

Chronicles have different dates, perspectives, genres and biases; later narratives are not contemporary evidence. Document citations and relevant passages individually. Never treat a quote or narrative as a verified numerical observation merely because it is old.

## 5. Integration gates

1. **Inventory:** immutable original downloads, checksums, citation, license, schema, row count, missingness and coverage.
2. **Normalize:** explicitly map polity IDs, historical names, year conventions, date intervals and units; preserve original values and unmatched records.
3. **Analyze:** only comparable territory observations; differences and source dependency, uncertainty, missingness, urban and institutional context. No extrapolated history or forced matches.
4. **Validate:** tests, documented data transformations, traceability to source records, review of outliers; no unsupported causal claims.
5. **Publish:** aggregate outputs, transformation examples, charts and source metadata as versioned JSON for Lovable; link to original material instead of redistributing documents or restricted raw data. Retain honest used / candidate / unavailable labels.

Local archive suggestion (outside the public repo, or inside its ignored data/raw directory): `raw/` and `papers/`. Keep a private local backup. Public GitHub receives permitted source manifests, code, reproducible results and methodology documentation, not unreviewed raw files.
