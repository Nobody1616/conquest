# Research v2 — How consistent is the historical evidence?

## Research questions

The first CONQUEST analysis examined coverage of recorded events. This extension asks whether territorial estimates agree across sources, whether societal context can be compared at matching dates, and how much historical urban evidence is available. The unit of analysis is an observation of a polity or city at a stated year or source interval, **not a commander or individual battle**.

## Results at a glance

| Analysis | Result | Interpretation |
|---|---:|---|
| Historical Basemaps versus Cliopatria | 22 of 30 original polity/snapshot pairs comparable | 8 remain excluded, unmatched or unreviewed |
| Median absolute map-area difference | 23.06% | Relative to Cliopatria, for the 22 matched pairs; not historical measurement error |
| Cliopatria versus Taagepera | 19 selected same-year comparisons | 18.16% median absolute difference relative to the published estimate |
| Seshat Polaris-2026 | 16 of 18 selected contexts have reviewed polity IDs | 2 have no reviewed equivalent in this release |
| Polaris temporal quality | 60 of 177 nonempty selected coding rows lie within the polity period | 110 undated/partly dated; 7 outside the stated period |
| Urban context | 24 of 40 city/year cells have an estimate | 16 remain missing |

All values are computed in [research-v2.json](../results/research-v2.json). They are descriptive results from an editorial subset, not representative of all historical civilizations or all historical records.

## Data lineage: original files → output

```mermaid
flowchart LR
    A[Historical Basemaps GeoJSON] --> C[Reviewed polity and year crosswalk]
    B[Cliopatria GeoJSON ZIP] --> C
    D[Taagepera XLS] --> E[Exact-year estimates and unit conversion]
    C --> F[Area comparisons and exclusion audit]
    E --> F
    G[Polaris workbook] --> H[9 context variables and temporal coverage]
    I[Chandler XLS] --> J[City / year grid, missing values preserved]
    K[Pleiades names and places CSV.gz] --> J
    F --> L[Validated research-v2.json]
    H --> L
    J --> L
    L --> M[Dashboard JSON and methodology]
```

Every input has a retrieval date, URL, original filename, size and SHA-256 in [extended_sources.json](../extended_sources.json). Original geometry, workbook files and entire raw source tables are not redistributed here. The downloaded archive can be retained privately. The script refuses an input with the wrong hash; a mutable upstream URL changing is an explicit reproducibility issue rather than a silent update.

### 1. Data profiling and preparation

| Original source | Input profile | Transformation |
|---|---|---|
| Cliopatria | 13,246 features; 12,869 polity records; 1,594 distinct polity labels in the pinned revision | Load ZIP; discard RELATION records; use one active POLITY feature for a reviewed label and exact year |
| Taagepera empire sizes | 701 data rows | Read `Average` column (million km² per published methodology); multiply by 1,000,000; use exact year only |
| Polaris-2026 | 626 polity rows; 26,033 Social complexity rows | Reviewed ID mapping, nine non-military context variables; count coded coverage and date quality |
| Chandler city population workbook | 4,455 rows in populated sheet | `PopK` → people by ×1,000; fixed 8-city × 5-year grid; retain missing cells |
| Pleiades | 42,573 place rows; 44,810 name rows | Reviewed ancient settlement IDs; match names through parent `pid` and count distinct name forms |

The source files were read in full, not inferred from web snippets. The source counts describe the pinned snapshots, not the current live portals. No synthetic data, duplicate filling or estimated missing values are used.

### 2. Historical geography: examine disagreement, not accuracy

For Historical Basemaps, the v1 calculation sums spherical areas of matching polygon features and rounds to 1,000 km². Cliopatria is queried for an exact signed historical year inside a feature's inclusive validity interval. We require exactly one POLITY feature. Its area is recomputed using the same spherical polygon method; the source's own reported equal-area calculation is retained separately. The baseline is rounded and uses gross features rather than a geometric union, so small states and potentially overlapping features must be treated with caution.

Example (323 BCE, Alexander's empire): the existing map estimates about **4.975 million km²**; the matched Cliopatria polygon yields approximately **4.704 million km²** with the same spherical method; signed difference **+5.76%** relative to Cliopatria. Taagepera's same-year estimate is **5.2 million km²**; the Cliopatria value differs from that estimate by **−9.54%**. These three estimates are not interchangeable and none is guaranteed correct.

For the Seleucid label at 100 BCE, the baseline and Cliopatria differ dramatically; the Cliopatria and Taagepera numbers are much closer. This flags source-definition or map-resolution problems for further historical inspection. It is not permission to discard a source or claim one is ground truth. Small denominators, differing periods, rounding and geographic coverage can substantially affect percentage differences.

**Exclusion audit:** four baseline labels were not mapped when equivalence was unclear, three mapped names had no active Cliopatria POLITY feature at their year, and the suspect 1200 Mongol Empire baseline remains excluded. No successor states are automatically added together. The source's comparable label is not necessarily exactly equivalent in sovereignty or territory.

### 3. Polaris: auditable coverage rather than invented exact context

The 18 manually selected political contexts include Carthage and Rashidun Caliphate as unmatched examples; 16 are assigned explicit Polaris IDs. The analysis examines nine societal variables: polity territory, polity population, largest settlement population, administrative level, settlement hierarchy, formal legal code, full-time bureaucrat, market and written record. It does not use the Warfare sheet.

A nonempty value is defined as at least one non-null, nonempty, non-obvious-unknown value. That is a coding-coverage measure, not proof of correctness. For each nonempty row with a matched polity, both date endpoints must be present, ordered, and inside the polity's recorded start/end interval to count as temporally inside. 110 rows had incomplete/no dates and 7 were outside the parent interval. Some labels or broad historical periods can differ between sources, and source flags do not prove or disprove validity. We do not silently assign undated rows to a specific year or derive causal conclusions. Original Seshat values stay in the private workbook; only coverage summaries are published.

### 4. Urban context: different evidence type

The preselected eight ancient settlements have been matched manually to Pleiades IDs (Rome, Alexandria in Egypt, Carthage, Athens, Constantinople, Antioch, Babylon, Damascus). The Pleiades names export contains several name forms for many places; this illustrates why exact string joins are fragile. Population observations draw only on Chandler's selected dates: 430 BCE, 200 BCE, 100 CE, 500 CE and 1300 CE. For example, the workbook estimates 150,000 for Rome and 300,000 for Alexandria at its 200 BCE observation; these are historical estimates, not verified census counts. Blank or nonunique values are retained as null. The geographic place IDs refer to settlements and not event sites.

## Area difference definitions

- Map comparison: (rounded Basemaps area − Cliopatria spherical area) / Cliopatria spherical area × 100.
- Published-estimate comparison: (Cliopatria spherical area − Taagepera estimate) / Taagepera estimate × 100.
- Median absolute difference: median of magnitudes for matched rows only; nonmatched rows excluded from denominator, never filled as zero.
- Years follow the sources' signed historical year convention for map/estimate dates; no interpolation or conversion of a 0 to 1 BCE.

## Actual source references

- [Bennett et al., Cliopatria (2025)](https://doi.org/10.1038/s41597-025-04516-9): dataset structure and area methodology; [pinned dataset](https://github.com/Seshat-Global-History-Databank/cliopatria).
- [Taagepera, Systematics of Size](https://escholarship.org/uc/item/8vx325vq): paper confirms size expressed in square megameters (1 million square kilometers). [UCR compilation](https://irows.ucr.edu/papers/irows22/irows22.htm) links the two original workbooks and explains their provenance.
- [Seshat data release](https://seshatdatabank.info/data) identifies Polaris-2026 as their current snapshot; [workbook repository](https://github.com/Seshat-Global-History-Databank/build_polaris_dataset). No other Seshat CSV was used.
- [Pleiades downloads](https://pleiades.stoa.org/downloads): place/name export documentation and CC BY 3.0. Credit Pleiades contributors, snapshot December 25, 2026.
- [Historical Basemaps](https://github.com/aourednik/historical-basemaps), original v1 inputs.

A citation is included if the source supplied data or informed a specific method. Other materials collected privately are not listed as used. Underlying workbook terms were not independently settled; raw files are not publicly redistributed. Sources potentially share historical atlases; the word "independent" cannot be inferred from distinct repositories.

## Reproduce

From the repository directory, after reproducing the original v1 analysis as in the README:

```bash
python -m pip install -r requirements-research.txt
python extended_analysis.py --source-dir /path/to/CONQUEST-Sources/Datasets
python export_dashboard_data.py
python -m unittest discover -s tests -v
```

Alternatively, `python extended_analysis.py --download` attempts to obtain the precise snapshots beneath the ignored `data/raw/research/` directory. If a mutable source changed, provide the archived source file (matching the manifest). The full-data runs were successful locally. The 25 software tests (19 previous plus 6 new), run locally, cover linkage, geography, exclusions, date intervals and missingness. No CI or independent historical review is claimed.

## Limits and follow-up

- The selected cases are exploratory and not random or comprehensive. No estimate is ground truth.
- Source ancestry, differing boundaries, year resolution, map overlap, and population estimates require caution.
- Raw files are traceable and hash-checked, but reconstructing a reliable historical census or military record is not the aim.
- The analysis and documentation were prepared with AI assistance and require human review and understanding before presentation.
- [Lovable update brief](lovable-research-v2.md) consumes the actual output; the live Lovable project is not changed by this repository commit.
