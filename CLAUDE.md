# School Finance Atlas: project brief for Claude Code

Owner: JD Roseboom (GitHub: jdroseboom)
Brief written: 2026-12-17
Repository: school-finance-atlas
Interim address: jdroseboom.github.io/school-finance-atlas (until a domain is bought)

Claude Code reads this file at the start of every session in this folder. It is the standing instruction set for the project. Update it when a decision changes.

## What the site is

School Finance Atlas is a public, 50-state reference on how each state funds its public schools by law. Each state page explains:

- how the funding formula works, in plain language
- the statute that enacts it, with a link to the bill or code section
- a short history of school finance reform in that state
- the key court cases and what each one changed about funding

Primary purpose: a lasting public resource that stays current. Secondary purpose: a portfolio piece showing the owner's expertise in state school finance.

## The site's lane

The Albert Shanker Institute and Rutgers (Bruce Baker, Mark Weber) publish the School Finance Indicators Database and 51 one-page state finance profiles. Those profiles cover the numbers: adequacy, fairness, and effort. The Atlas covers the law behind the numbers: the statute, the mechanism, the reform history, and the cases.

- Do not rebuild Shanker's indicators. Link each state page to its Shanker profile.
- Do not rate or grade states.

## Who reads it

In order of priority:

1. Legislative staff and agency analysts
2. School business officials and superintendents
3. Journalists
4. Advocates and researchers
5. Graduate students

Write for a smart reader who is new to that state.

## Pilot scope

Build five states first, all on the same template. The template is proven before expanding to 50.

| State | What it illustrates |
|---|---|
| Illinois | Evidence-based adequacy formula (EBF, SB1947 of 2017). The flagship page; the owner's dissertation subject |
| New Jersey | Long-running court-driven reform (Abbott line) |
| Texas | Recapture from property-wealthy districts |
| California | Weighted student funding (LCFF) |
| Washington | A recent adequacy lawsuit that forced new legislation (McCleary). Kansas (Gannon) is the alternate |

Illinois will later link to the Illinois EBF District Explorer, a separate district-level data tool built in another session.

## Data model

Each state's content lives in one structured file, for example `src/content/states/illinois.md` (front matter plus body). The site is generated from these files. Content and design stay separate.

Required front matter fields:

```yaml
state: Illinois
abbreviation: IL
status: draft            # draft | in-review | published
as_of: 2026-12-17        # date the content was last verified
reviewed_by: JD Roseboom # human reviewer; required before published
formula_type: ""         # e.g., evidence-based adequacy, foundation, weighted student funding
enacting_statute:
  name: ""
  citation: ""
  url: ""
current_code_citation: ""
shanker_profile_url: ""
key_cases:
  - name: ""
    court: ""
    year: 0
    holding_summary: ""  # what the court held, past tense, 1-2 sentences
    funding_effect: ""   # what changed in funding as a result
    url: ""
timeline:
  - year: 0
    event: ""
    source_url: ""
sources:
  - title: ""
    url: ""
    accessed: 2026-12-17
```

Body sections, in this order:

1. At a glance (3-4 sentences)
2. How the formula works
3. Where the money comes from (state and local shares, property tax role)
4. Reform history
5. Key cases
6. What to watch
7. Sources

Decided 2026-12-17:

- **Diagrams are allowed** in "How the formula works" and elsewhere. The site is a broad public resource, not only for school finance researchers, so use a diagram wherever it helps a non-specialist follow the mechanism.
- ~~Each key case gets a short paragraph and a case-table row.~~ Superseded below.

Decided 2026-12-17 (design pass, direction B "Field guide"):

- **Landing page:** a real clickable US map (us-atlas + d3-geo, rendered at build time) plus an accessible state list. Every state page carries a compact clickable map in its header.
- **Reform history lives in the timeline.** Each `timeline[]` entry may carry `detail` (Markdown); events with detail open a pop-up. The body "Reform history" section is a short intro only.
- **Key cases are pop-ups, not a table.** `key_cases[]` gains `short_name` and `detail`; the body "Key cases" section is a short intro plus a generated list of case buttons.
- **Every key case must appear on the timeline** (same year). `scripts/check-content.mjs` enforces this.
- **"On this page" is a sticky dropdown**, not a sidebar.
- **Sources are generated** from front matter. State files have no "## Sources" body section; secondary sources are tagged.
- **Callout boxes** (`<aside class="callout">`) are allowed for side explanations such as Illinois's PTELL box.
- **To revisit** with the design repos: the formula equation graphic.

## Next session (from 2026-12-17)

1. Install the design repos, then continue the design pass on the Illinois page.
2. Fill in the remaining four states (NJ, TX, CA, WA) on that design, following the production workflow.
3. Illinois open items: Tier 1 target ratios by year (ISBE yearly EBF files at isbe.net/ebfdist, or a later dissertation chapter); a primary source for the 90% Local Capacity Percentage cap; whether to cite JD's dissertation publicly; the rest of `open_questions` in `illinois.md`.

## Editorial standards

These are non-negotiable.

- **Mechanism before figures.** Explain how a piece of the formula works before citing any number from it.
- **Structure first.** Describe a structure as a structure. Never manufacture or inflate a tension for effect. Where a real tension exists, especially in tax equity, make it plain.
- **Plain declarative sentences.** No adjectives doing the work of evidence.
- **Every claim has a source.** Prefer primary sources: statutes, bills, court opinions, state agency documents. Secondary sources (ECS, Shanker, Education Law Center, academic work) are allowed for context and must be labeled as such.
- **Never invent anything.** No citation, case name, year, holding, or dollar figure may be invented. If a fact cannot be verified, leave it out and add it to the state's open-questions list.
- **Cases are described, not applied.** Say what a court held and what changed in funding, in the past tense. Never say what the law requires of a reader.
- **Every page shows its date.** Each page displays its as-of date and links to its sources.
- **Site-wide disclaimer.** The site carries this notice: "For general information. Not legal advice. Laws and appropriations change; check the primary sources linked on each page."

## Production workflow (decided 2026-12-17)

Order: Illinois first, end to end; then the design pass against the real Illinois content; then the other four states on that design.

For each state:

1. **Source packet.** The `source-researcher` subagent (Sonnet) gathers primary sources and writes `research/<state>/sources.md`: exact quoted passages, pinpoint citations, URLs, and access dates. It does not draft page text.
2. **Draft.** The main session (Opus) writes the page only from the source packet. Anything not supported by a quoted passage goes to `open_questions`, not the page.
3. **Claim table.** The main session writes `research/<state>/claims.md`: each factual sentence on the page, the source passage that supports it, and the verification status. This is what the human reviewer checks.
4. **Lay-reader pass.** The `lay-reader` subagent (Sonnet) reads the draft as a smart non-specialist and flags jargon, undefined terms, and places it got lost. The main session revises.
5. **Link check.** The `link-checker` subagent (Haiku) checks every URL in the state file.
6. **Status.** Set `status: in-review`. Only the owner sets `published` and `reviewed_by`.

Judgment stays in the main session: what counts as verified, all page text, diagrams, and design. Subagents fetch and report; they never write state files.

Mechanical checks (required fields, section order, no unauthorized `published`) are code that runs on every build, not a model.

A shared glossary page defines recurring terms; state pages link to it.

## Human review gate

Claude may draft and update state files, but only a human can approve them for publication.

- Claude may set `status: draft` or `status: in-review`.
- Claude may never set `status: published` and may never fill in `reviewed_by`.
- The site shows only published pages. Drafts are visible locally for review.

## Recommended stack

Confirm these with the owner at the first session before scaffolding.

- **Astro** static site with content collections. Schema validation enforces the required fields above.
- **Plain CSS** with an accessible, readable type scale. No heavy UI framework.
- **Home page:** a United States map or grid linking to each state, plus a short "how to read this site" section.
- **Hosting:** GitHub Pages, deployed automatically by GitHub Actions on every push to main.
- **Accessibility:** WCAG 2.1 AA. Semantic HTML, keyboard navigable, and sufficient contrast.

## Maintenance design (build after the pilot)

- **Nightly or weekly check job.** Fetch each state's source URLs, flag dead links and changed pages, and open a GitHub issue per flagged state. It never edits content by itself.
- **Annual review.** Each state gets a review after its legislative session ends. The as-of date drives an "older than 12 months" warning on the page.
- **Change log page.** Generated from Git history.

## First session in Claude Code

1. Confirm the stack and repository name with the owner.
2. Create the GitHub repository `jdroseboom/school-finance-atlas` and connect it to this folder.
3. Scaffold the Astro site, the content schema, the state page template, and the home page.
4. Create the five pilot state files with `status: draft`. Fill the front matter only from verified primary sources and leave unknown fields empty.
5. Run the site locally and show the owner the Illinois page.
6. Deploy to GitHub Pages and confirm the interim address works.

## Open decisions

- **Domain:** check schoolfinanceatlas.org and schoolfinanceatlas.com.
- **Fifth pilot state:** Washington or Kansas.
- **Content license:** CC BY 4.0 suggested.
- **Byline:** personal name, or a practice name.
- **Accuracy reviewers:** whether to invite outside reviewers (e.g., Kern Alexander, Paul Bruno) once the pilot is ready.
