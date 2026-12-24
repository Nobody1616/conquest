# Atlas map data and presentation

The atlas layer extends the existing analysis without inventing historical borders or conflating political territory with a commander's individual outcomes.

## What was prepared

- **13** pinned historical GeoJSON source files (8 usable frames already in the area analysis and 5 new display-only frames).
- **7** commander-based historical contexts with discrete available map years.
- **83** distinct strict-linked source events. Of these, **78** have a broad modern-country region; **5** remain in a list without map placement.
- **16** editorial example highlights; no quantitative ranking of historical importance.

The geographical boundaries are from [Historical basemaps](https://github.com/aourednik/historical-basemaps), commit `2bc211ee968eef5706857a171e68c199ae47c80f`. All frame file names, raw URLs and blob hashes are in [atlas_sources.json](../atlas_sources.json). The source's work-in-progress historical boundaries are not a precise historical record. Original geometry is retrieved directly from the attributed source, not copied into the portfolio repository. The browser runtime retrieval of those public raw URLs still needs to be tested in the generated frontend. Five newly added source files were read via the GitHub connector. The 1200 source snapshot remains excluded for chronology reasons.

## How the map should work

A user chooses a broad commander-based historical context, then one of its historical map snapshots. The map displays the real source polygon geometry and selected polity labels. Political areas shown alongside the map come from [territories.json](../results/territories.json) only; display-only frames have no area estimate. The maps are discrete snapshots, not a continuous reconstruction.

A separate events layer groups strict catalog links into broad regions by modern country labels. Regional markers are illustrative anchors for groups, **not exact event sites**. Event names and commander associations are exposed without event dates, specific attack locations, timelines of attacks, tactical details, routes or casualty figures. The context selection determines the event list, not the exact map year. This keeps the analysis historical and avoids falsely implying that every event took place at the selected state-map snapshot.

The event index was calculated from the original pinned CSVs, on a local projection containing all selected source records and all exact-label catalog candidates. Results match the previously reported 83 distinct strict links. The new map tests check unique matching, ambiguity and title display.

## Reproduce

From repository root, using the same downloaded CSVs as the original analysis:

```bash
python atlas_export.py --download
python -m unittest discover -s tests -v
```

The script produces [results/atlas-map.json](../results/atlas-map.json). The existing [dashboard-data.json](../results/dashboard-data.json) remains unchanged and supplies the numerical analysis. The two JSON files are loaded by the planned frontend. The complete design/implementation brief for Lovable is [lovable-redesign.md](lovable-redesign.md).

## Limitations

- Strict label/year linkage is not independent historical verification; unmatched events are not necessarily false.
- Historical boundary polygons are approximate and may change according to the source's editorial conventions.
- Region anchors are illustrative broad geographical labels, not derived exact event coordinates; they must not be presented as precise battle sites.
- The 13 source-map snapshots are a navigation set, not 13 independently analyzed area years. The analysis itself records 9 historical snapshots, including the excluded 1200 source record; 8 of those can be selected in the atlas. Five more are intentionally display-only.
- This file is an implementation-ready data export, not a claim that the Lovable frontend is published or that browser rendering has been validated.

