# Lovable build brief — CONQUEST: Beyond the Battlefield

> **Latest version:** For the current atlas-first layout and real interactive historical borders, use the [Lovable redesign brief](lovable-redesign.md) with [atlas-map.json](../results/atlas-map.json). That revision replaces this original no-map layout guidance.

**Copy the instructions below into a new Lovable project.** Add the [dashboard-data.json](../results/dashboard-data.json) file from this repository as the sole numerical input (download it via GitHub's Raw button if Lovable cannot open the public raw URL). Keep the analysis repository intact until the generated website has been checked.

---

## Role and objective

Create a polished, responsive, English-language static research report about historical military outcome data, political geography and source reliability. This is a portfolio **data-analysis and data-storytelling website**, not a CRUD application, not a game, not a military ranking, and not a live tactical simulation. The design should feel like a premium modern historical atlas combined with a scientific editorial feature — visually striking, intentional and easy to understand. Prioritize evidence, clarity and accessibility.

Project title: **CONQUEST**  
Subtitle: **Beyond the Battlefield**  
Description: *What recorded victories reveal — and what historical data cannot tell us.*

Repository: https://github.com/Nobody1616/conquest

## Data contract — do not make up results

Use the single real, generated JSON file:
https://raw.githubusercontent.com/Nobody1616/conquest/main/results/dashboard-data.json

Copy the provided file unchanged into the project at `public/data/dashboard-data.json` (or store it as a typed static import). Validate its schema_version equals "1.0", and show a clear error/retry state if it is not available. All displayed numeric values must derive from this data. If the attachment or URL is inaccessible, ask for the file instead of fabricating data. No external API, paid service, backend, Supabase, login, authentication or database. Do not overwrite any analysis scripts or result files in the source repository.

Top-level keys:
- `project`: project title, description and repository URL
- `linkage`: results of strict source linkage, including 10 commander records with win/loss/draw counts, linked subset percentages and linkage categories
- `candidate_audit`: strict event counts, three threshold options and counts of possible review candidates
- `territory`: map snapshot estimates, source labels, approximate precision, Roman/Carthaginian series and repeated geometry audit
- `sources`, `documentation`: citations, source repositories and methodology links

Important verified overview values (compute from the JSON; these are sanity checks):
- 10 selected commanders, 188 distinct source events, 202 commander-event assignments.
- 85 of 202 assignments (42.08%) strict title/year links; 83 of 188 unique events.
- 105 unresolved unique events, 117 unresolved assignments. At similarity thresholds 0.70, 0.80, 0.90: 22, 12, 6 distinct **possible review candidates** respectively and 24, 13, 7 assignments. None is confirmed.
- 9 historical map snapshots, 30 selected political-label/year pairs, 30 coded approximate. One 1200 snapshot is excluded from comparative conclusions; display its exclusion reason only in the source audit.
- 3 of 4 Mongol successor-state geometries exactly identical between the two selected source snapshots; all 4 approximate areas coincide at the reporting precision.
- Hannibal's recorded win fraction is 17/27 (62.96%) in the primary source and 9/12 (75%) in the linked subset. Different denominators and incomplete evidence; no causal inference.
- Cliopatria is now used in the separate research_v2 analysis. Render its data only from research_v2, not as independent historical validation. See [research-v2 brief](lovable-research-v2.md).

## Visual direction

Editorial design, not a generic card-heavy SaaS admin panel. Use a dark ink background (#101417), muted warm parchment text (#F2E9DB), bronze accent (#BE955E), muted slate blue comparison accent (#87A3B5), subdued neutral dividers; subtle paper texture optional but never impair readability. Serif display headings (e.g. Playfair Display or Cormorant Garamond with fallback), highly legible modern sans body (e.g. Inter with fallback), tabular numbers. Strong type hierarchy, generous spacing, a clear visual grid, contrast compliant with WCAG AA, restrained shadows, no excessive rounded pills or glows.

Use authentic historical portraits or public-domain artwork only when sourced and credited (for example Wikimedia Commons / museum open-access collections). If verified assets are unavailable, use a clean typography-first treatment; do not invent or misuse portraits. Never render fake historical borders, routes, or placeholder coordinates. Since the verified JSON does not contain original geometries, the report should display discrete area snapshots and linked data-source references rather than fake interactive maps. A later map section can use properly licensed source geometries only after verification and attribution.

## Information architecture

### 1. Overview — the research story

Desktop: asymmetric hero, bold large "CONQUEST" typographic title, a one-line research question and a compact historical editorial image or a restrained contextual texture (not a generic world map). CTA buttons "Explore the analysis" and "View methodology" scroll to relevant sections; a small GitHub link opens the repository.

Below the hero: four real headline metrics (10 commanders; 188 distinct events; 42.1% strict assignment linkage; 9 map snapshots). Small labels clarify the denominators. Don't overwhelm with redundant card copy. An accessible editorial section briefly explains:
- Why victory rates alone are misleading.
- What data was used.
- What was actually calculated.

Add a prominent finding card: "The same historical record can give different percentages depending on which records are included." Display Hannibal's exact two fractions and difference, properly labeled. Emphasize that outcomes are recorded data, not a complete career.

### 2. Commander Explorer — interactive comparison

Use two searchable, keyboard-accessible selectors / compact commander cards. Let users choose any two commanders from `linkage.commanders`; default to Julius Caesar and Genghis Khan. Clearly label polity and recorded event-assignment counts. Avoid assigning rank, overall score, or "best" commander. Use a segmented control with two views:
- "Recorded outcomes": separate wins, losses, draws, unknowns (show actual count; 0 is different from missing).
- "Source coverage": strict link count, no label match, missing year, differing year, ambiguous.

Use paired horizontally aligned bars or small multiples with consistent scale. Number count + proportion, denominator beside every rate, chart legend. Include linked-subset win fraction if available and emphasize its denominator. If the subset is small, visibly warn that it is selected and not random. A Compare button is unnecessary if selection updates instantly. Hover and focus show useful exact values. Allow reset to default. Do not label the strict links as independently confirmed historical facts.

### 3. Source Lab — data quality, not just win rate

Design as a clean analysis workbench with a readable source-to-result flow:
Historical Generals + Wikidata catalog → normalized labels/year → strict title/year links → unresolved → potential candidates for review.

Show both units:
- 188 distinct events, 83 strict links.
- 202 commander-event assignments, 85 strict links.
Use a visible two-option "Distinct events | Assignments" control that changes all counts and percentages consistently. Avoid mixing units.

Display strict linkage as a horizontal stacked bar with labeled count and percentage. Add an interactive three-position threshold selector (0.70, 0.80, 0.90). When changing it, update candidate counts and unresolved noncandidate counts from the corresponding `threshold_sweep` item. Always keep the strict-link metric unchanged. Show "possible candidates — not verified." Explain that 0.80 is a similarity threshold, not an 80% probability. No extrapolation between the three tested thresholds. No model accuracy/precision/recall claims.

Use a compact context card explaining source dependency (Wikipedia and Wikidata) and dates before the common era. Link to `docs/methodology.md` and source manifests.

### 4. Political geography — discrete snapshots and historical context

Build a high-quality visualization using the actual `territory.series` data. Time axis labels BCE/CE; calculate real intervals or use discrete points explicitly labelled as source snapshots. Show approximate mapped km² (use "million km²" on large labels and tooltip with rounded km²). Missing values stay missing, not zero. Do not extrapolate or infer personal territorial gains; do not rank commanders by conquest.

Three case study sections:
- **Rome and Carthage**: two aligned series across available snapshots, with an explanation of the contrast between documented battlefield outcomes and political change. No estimate is attributed to Caesar or Hannibal personally.
- **Alexander and the successor kingdoms**: one selected approximately 4.98 million km² mapped snapshot followed by separate successor labels and their individual mapped areas at 300 BCE. Do not sum potentially overlapping political units; the sources do not provide a validated combined area.
- **Mongol successor states**: 1279/1300 side-by-side table or dot chart from `mongol_successor_geometry_audit`. Use a small status marker where identical_geometry is true. Explain why a recorded identical geometry does not prove no historical change.

Display "All selected boundaries approximate" with a link to the methodology and Historical basemaps source. Separate the exclusion note (1200 Mongol Empire label) and the cross-source comparison now in research_v2 (not independent validation). Do not show 1200 area in comparisons.

### 5. Methodology and sources

Concise scannable cards for the three scripts and export. Include the exact GitHub links from data, clear attribution/license notes, definition of distinct event/assignment, how percentages are calculated and how approximate spherical area estimates are computed. Include a small technical pipeline diagram and explicit limitations. Cite the historical case-study document for contextual claims.

Add footer links to source repository, README, methodology and original data sources. Mention AI-assisted project transparency without claiming manual historical verification. No filler landing-page sections, no fake screenshots, testimonials, achievements, research institution affiliations or status claims.

## Interaction and polish

- Sticky but compact navigation with active section indication on scroll. Mobile: accessible compact menu and anchors.
- Use real controls with keyboard navigation and ARIA labels. Selected states distinct; hover, focus-visible, pressed states; 150–220ms transition, subtle easing. Avoid native-looking radio buttons where a segmented control is clearer.
- Let charts update smoothly, without reloading or animating the entire screen. Entry motion is subtle and only once; honor prefers-reduced-motion. No long animation blocking reading.
- Tooltips on chart marks: values and denominator; accessible table alternative. Ensure mobile touch users have access to the same values.
- Responsive: desktop rich two-column composition; tablet resilient layout; phones single-column, charts horizontally legible; no page-level horizontal overflow.
- Numbers use consistent rounding and locale; exact raw values are available through tooltips.
- Handle loading, missing data and schema mismatch clearly. Buttons must perform their advertised actions.

## Implementation expectations

Use React/TypeScript + Tailwind (or the existing Lovable stack), reusable accessible chart components (Recharts is fine), and static data import. No backend. Keep derived quantities in small pure helper functions; validate denominators before dividing. Add an error boundary or explicit data-load error state. Use actual data labels and case-study copy, not lorem ipsum. Portability: relative asset paths and a static production build deployable to Vercel or GitHub Pages with base-path configuration.

Before submission, verify that the generated page:
1. Shows all ten commanders using real records; default comparison and alternative selections work.
2. Shows 85/202 and 83/188 correctly when the unit toggle changes.
3. Threshold selection displays exactly 22/12/6 candidate distinct events, or 24/13/7 candidate assignments; strict linkage remains unchanged.
4. Shows Hannibal denominators 27 and 12. Source percentages are descriptive, labeled, not a ranking.
5. Uses real area values, approximate labels, no invented maps, no false zero for missing Carthage entries, and no 1200 comparison.
6. Shows all sources, limitation notes and functional GitHub links.
7. Works at 375px, 768px and 1440px widths with readable text, accessible focus and no clipping.

Return the complete responsive working research page. Keep the original JSON and provenance unchanged.

---

**Deployment plan:** Preview the generated site and recheck the real numbers before connecting it to the public repository or deploying to GitHub Pages/Vercel. The current repository remains the reproducible analysis deliverable; the frontend is not yet published.
