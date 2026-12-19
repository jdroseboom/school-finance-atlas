# Design drafts: notes (written overnight, 2026-12-17)

Open `index.html` in this folder (or http://127.0.0.1:4400/ while the local server runs) to see every draft.
All drafts use the real Illinois content captured from the dev server; no facts, citations or claims were added.
The live site and the Astro templates are unchanged.

## Brief for rounds 3 and 4

F (Law Journal) was the owner's favourite after round 2. Rounds 3 and 4 lean toward that print, serif, reference-work
direction, but each tries a different structural idea rather than a recolour.

## Round 3 · Taste skill (G, H, I)

The Taste style tool was run with a serif display for a public reference site; it proposed `catalogue`, `stencil`
and `track`. Fonts are embedded from the skill (Newsreader serif in all three), so these work offline.

- **G · Catalogue.** A narrow left spine carries the name, scope and, on the state page, a section index that
  highlights the section in view. Replaces the "On this page" dropdown. States on the landing page are sized by
  how far along they are (Illinois, in review, is largest). Brings back the site's deep green.
  *Worth stealing for F:* the live side index on wide screens.
- **H · Stencil.** Black map with the five states cut out to paper, outlined in vermilion. State page leads with
  the solid outline of Illinois (drawn from the same map data) next to the name. Closest to F in tone.
  *Worth stealing for F:* the solid state outline as the header image on each state page.
- **I · Track.** A large frame over a strip of buttons. Landing: choose a state and the frame and map update.
  Illinois: the reform history becomes a year strip (1970 to 2027) with Earlier / Later; it opens on 2017; each
  entry's "Read more" opens the existing pop-up. Arrow keys move along the strip.
  *Worth stealing for F:* the year strip as a compact way into the timeline.

## Round 4 · UI/UX Pro Max (J, K, L)

Design-system searches: "academic journal scholarly publishing archive", "museum archive cultural institution
exhibition" and "legal documentation knowledge base reference". Fonts load from Google Fonts (needs internet).

- **J · Scholarly Swiss.** Swiss grid, Crimson Pro + Atkinson Hyperlegible, scholarly navy and citation gold.
  The state page reads like a journal article: abstract (first At-a-glance sentence), a metadata column with the
  four facts, and a **Cite this page** box. The citation format is my proposal; check it before using it, and note
  it uses the interim github.io address.
- **K · Exhibition.** Gallery black and white, Libre Bodoni. Full-height opening, three coloured chapter bands
  explaining what every guide covers, a reading-progress line (browsers with scroll timelines only; off for reduced
  motion), and states as wall labels.
- **L · Reference Desk.** Documentation-site pattern for the primary readers (legislative staff, analysts): a
  search box first (it searches state names, the Illinois section headings and the Illinois timeline; try "edgar"),
  browse by state or topic, and a docs layout with a guide tree and breadcrumbs on the state page. Least like F,
  most practical.

## What I checked

- All twelve new pages at 1366px wide by screenshot; all twelve at 375px for horizontal overflow (none) and six by
  screenshot.
- I's year strip and L's search work in the browser.
- Not checked: a full accessibility audit (axe), contrast of every pair by tool, or print styles.

## Small wording added by the drafts (not facts)

- "Formula type not yet recorded" for states whose `formula_type` is empty (D, I, J, L).
- "A reference on the law of school funding" (F, J), taken from the project brief.
- K's chapter blurbs restate the "How to read this site" text.
- J's "Cite this page" format.

## Rebuild

`node design-mockups/build.mjs` (A–C), `build2.mjs` (D–F), `build3.mjs` (G–I), `build4.mjs` (J–L).
Re-fetch `src/home.raw.html`, `src/il.raw.html` and `src/wa.raw.html` from the dev server first if the content changed (for example `curl -sS -o src/wa.raw.html localhost:4321/school-finance-atlas/states/washington/`). Draft J also builds `washington.html`, `new-jersey.html`, `florida.html`, `texas.html` and `california.html` (from `src/wa`, `nj`, `fl`, `tx` and `ca.raw.html`) through `X.statePage()`; other drafts still render Illinois only. Draft pages load `../site.css`, so view them over a local web server (for example `python3 -m http.server` in `design-mockups/`); opened as files in some previewers, that stylesheet does not load.
