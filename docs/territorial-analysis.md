# Political continuity and the limits of historical map data

## 1. What is measured?

These are **approximate mapped areas**, not exact historical territories, using nine dated GeoJSON snapshots from [Historical basemaps](https://github.com/aourednik/historical-basemaps) (aourednik and contributors). The rectangles and polygons are processed using a spherical area approximation, then rounded to the nearest 1,000 km². Exact source labels and file revisions are retained in [geo_sources.json](../geo_sources.json). All 30 selected label/year pairs have source border precision 1, meaning approximate. The 1200 snapshot is excluded from the comparative results because its Mongol polity label predates the commonly used 1206 date.

Where multiple features have the same name, their gross areas are summed; this is not a polygon union. Historical boundaries can overlap and reflect uncertain claims, so the figures should not be interpreted as precise jurisdictional areas. Source geometries are not republished.

## 2. Rome and Carthage: a difference between recorded outcomes and political continuity

| Snapshot | Rome mapped area (km², approx.) | Carthage mapped area (km², approx.) |
| --- | ---: | ---: |
| 400 BCE | 7,000 | 631,000 |
| 323 BCE | 17,000 | 690,000 |
| 300 BCE | 38,000 | 682,000 |
| 200 BCE | 518,000 | 86,000 |
| 100 BCE | 1,224,000 | Not selected / not comparable |
| 1 BCE | 4,300,000 | Not selected / not comparable |

The snapshots at 300 BCE and 200 BCE suggest substantial changes in the **mapped political footprint** of both states. These are century-scale changes, not a measurement of territory gained or lost by an individual commander. The source labels for Rome and Carthage change between snapshots, which also limits strict comparability.

The primary commander dataset records Hannibal with 17 wins in 27 assignments (62.96%). The Oxford Classical Dictionary confirms that Carthage nevertheless lost the Second Punic War. This is a meaningful counterexample to treating recorded victories as a measure of political success. Caesar's recorded outcomes likewise cannot be credited with the centuries of Roman political development represented by the series.

Historical context: [Eve MacDonald, Hannibal, Oxford Classical Dictionary](https://doi.org/10.1093/acrefore/9780199381135.013.2930); [Dexter Hoyos, Punic Wars, Oxford Classical Dictionary](https://doi.org/10.1093/acrefore/9780199381135.013.5433).

## 3. Alexander: territorial scale is not the same as political survival

The map attributes approximately **4.98 million km²** to the Empire of Alexander in the 323 BCE snapshot. The 300 BCE snapshot has different named political entities, including the Kingdom of Antigonus, Kingdom of Lysimachus, Ptolemaic Kingdom and Seleucid Kingdom. We display them separately instead of summing their areas, because there is no validated non-overlapping successor-state union. This is consistent with the historical account that Alexander's empire fragmented politically after his death; the Met describes the subsequent Hellenistic kingdoms and transregional cultural continuity.

Historical context: [The Metropolitan Museum of Art, Art of the Hellenistic Age and the Hellenistic Tradition](https://www.metmuseum.org/pt/essays/art-of-the-hellenistic-age-and-the-hellenistic-tradition).

## 4. Mongol successor states: the limits of repeated snapshots

| Source label | 1279 CE (km², approx.) | 1300 CE (km², approx.) | Geometry identical? |
| --- | ---: | ---: | --- |
| Great Khanate | 10,493,000 | 10,493,000 | No |
| Chagatai Khanate | 3,321,000 | 3,321,000 | Yes |
| Ilkhanate | 3,784,000 | 3,784,000 | Yes |
| Khanate of the Golden Horde | 5,248,000 | 5,248,000 | Yes |

All four feature areas coincide at the reported rounding precision, and three geometries are exact matches between files. This is evidence of repeated spatial information in the **source dataset**, not evidence of no historical change. We do not present the 1200 snapshot as a valid founding-year baseline: its source label is earlier than the conventional 1206 date discussed in historical scholarship. We also avoid attributing later successor-state territory personally to Genghis Khan or Subutai.

Historical context: [Ruth W. Dunnell, The Rise of Chinggis Khan and the United Empire, 1206–1260, Cambridge University Press](https://www.cambridge.org/core/books/abs/cambridge-history-of-the-mongol-empire/rise-of-chinggis-khan-and-the-united-empire-12061260/40F64848E13817221B45FB39EA4EC88E); [Columbia University, Asia for Educators — Chinggis Khan](https://afe.easia.columbia.edu/mongols/pop/genghis/genghis_pop.htm).

## 5. Next steps

- The original retrieval problem was resolved. [Research v2](research-v2.md) compares compatible snapshot areas with Cliopatria; independent validation is not established.
- Review historical entity matching and potential feature overlaps before deriving finer claims.
- Present the results as an interactive, accessible historical data story; use uncertainty labels and discrete source snapshots rather than misleading year-to-year interpolation.

The map calculations were carried out independently in JavaScript on the retrieved source files and in Python on a local projection containing all target geometries. Every rounded area and feature count agreed. Four additional automated tests verified the spherical area method, including a dateline-crossing polygon and a polygon with a hole. The full network-download CLI remains to be reproduced in an environment with access to raw GitHub.
