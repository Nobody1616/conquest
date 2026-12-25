# Lovable update: integrate research v2 into the existing CONQUEST multipage atlas

Preserve the current atlas-first layout, bilingual EN/DE switch, responsive map, hero and navigation. The new data is already analyzed; do not invent numbers or recreate Python calculations in the frontend.

**Data input:** fetch [dashboard-data.json](https://raw.githubusercontent.com/Nobody1616/conquest/main/results/dashboard-data.json). It retains the existing schema and adds an optional top-level `research_v2` object. The same object is also available as [research-v2.json](https://raw.githubusercontent.com/Nobody1616/conquest/main/results/research-v2.json). Existing [atlas-map.json](https://raw.githubusercontent.com/Nobody1616/conquest/main/results/atlas-map.json) remains the map input. If unavailable, show an explicit loading/error state; never substitute sample numbers. Distinguish comparison from historical validation.

## Separate pages, clear hierarchy

1. **Atlas**: retain the large map. Link to the new Findings pages rather than crowding the hero. Show source boundary/date precision. No fictional historical boundary interpolation or exact battle coordinates.
2. **Findings / Erkenntnisse**: 4 headline cards using `research_v2.map_comparison`, `published_area_comparison`, `seshat_context_coverage` and `urban_context`. Show comparable/total and denominator, then chart signed or absolute differences with consistent definition. Use a source-selector and click-to-expand matched case records. Do not style positive differences as victory or accuracy. Include the excluded records as an accessible audit table.
3. **Compare / Vergleich**: display selected same-year footprint estimates side by side (km², label, date, source, absolute and percent difference). Separate data controls for the two comparison denominators; render only matched cases in charts; expose unmatched cases in an audit tab. Do not rank commander ability from state area.
4. **Context / Kontext**: source availability matrix for the nine selected Polaris variables and time-quality donut or stacked bar (within period / undated or partial / outside period). Show actual coverage counts, not fabricated social development scores. For the city estimates chart use `urban_context.cities[].estimates`; respect null as missing, with gaps and accessible details. Link to Pleiades settlement records.
5. **Methodology / Methodik**: full page explaining raw data → hash verification → schema normalization → polity/ID/date crosswalk → exclusions → calculations → JSON. Include a concrete worked example (323 BCE, Alexander's empire) from the data, with all three source estimates displayed together. Show input row counts, date quality and missingness. Link to the actual scripts, tests and source manifest. The new method is cross-source comparison; independent historical validation remains open.
6. **Sources / Quellen**: render only the actual `sources` metadata from dashboard-data.json and used method references from [research-v2.md](https://github.com/Nobody1616/conquest/blob/main/docs/research-v2.md). Do not show research-backlog links as used sources. Link the source manifests and code; explain the AI-assisted workflow.

## UX

Use editorial atlas typography, clean spacing, clear chart axes and units, responsive tables, accessible keyboard navigation, purposeful hover/pressed/focus states, and lightweight transitions. Maintain selected language across page navigation; translate only interface text and explanatory copy, not source identifiers or original source labels. No decorative charts, fabricated numbers, unsupported quotes or false accuracy claims. Respect reduced-motion preferences. Verify each displayed total and chart denominator using actual JSON.

This brief is an implementation handoff, not a claim that the live Lovable project has already been updated.
