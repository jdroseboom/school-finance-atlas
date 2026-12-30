# School Finance Atlas: project brief for Claude Code

Owner: JD Roseboom (GitHub: jdroseboom)
Brief written: 2026-12-17
Repository: school-finance-atlas
Address: schoolfinanceatlas.org (GitHub Pages; the old jdroseboom.github.io/school-finance-atlas address redirects there)

Claude Code reads this file at the start of every session in this folder. It is the standing instruction set for the project. Update it when a decision changes.

## Start here

1. Open sessions in this folder (`00-inbox/school-finance-atlas`). The agents `source-researcher`, `lay-reader` and `link-checker` load by name only here.
2. Read `STATUS.md` for page status, decisions by state and the to-do list.
3. To build or revise a state page, follow `docs/state-workflow.md`.

| Where | What |
|---|---|
| `src/content/states/`, `src/content/countries/` | The pages |
| `research/<place>/sources.md` | Source packet: quoted passages with citations |
| `research/<place>/claims.md` | Owner rulings, progress and the claim table |
| `research/<place>/source-text/` | Saved source texts for quote checks (this computer only) |
| `scripts/sources/` | Packet reader, quote checks, text extraction |
| `src/content/concepts/` | The homepage's "School funding basics" sections, one file each |
| `design-mockups/` | Old design drafts (history). Draft J became the site's design on 2026-12-30; do not rebuild it |
| `notes/` | Old handoffs (this computer only; history, not instructions) |

**Read packets in parts.** A packet can run past 600,000 characters, and one read returns only the beginning. Do not read one whole or assume you have seen all of it:

- `node scripts/sources/packet.mjs list kansas` prints every section with its id.
- `node scripts/sources/packet.mjs show kansas A2 A5` prints whole sections.
- `node scripts/sources/packet.mjs find kansas "local option budget"` searches the whole packet. Do this before writing that no source says something.

**Chat replies** to the owner are short: answer first, no recap. This does not apply to page text.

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

Revised by the owner, 2026-12-29. **Write for someone who knows nothing about school finance.** Picture two people:

- a first-grade teacher who wants to understand how their school is paid for
- a reporter who needs background they can publish

Legislative analysts, school business officials, advocates, researchers and students use the site too. They set the standard for the research, not the reading level: **research it as a legislative analyst would, then explain it to the teacher.** The law and its citations stay on the page, as support for a plain explanation.

## Pilot scope

The five pilot states, all on the same template, are drafted and in review. The template is proven before expanding to 50.

| State | What it illustrates |
|---|---|
| Illinois | Evidence-based adequacy formula (EBF, SB1947 of 2017). The flagship page; the owner's dissertation subject |
| New Jersey | Long-running court-driven reform (Abbott line) |
| Texas | Recapture from property-wealthy districts |
| California | Weighted student funding (LCFF) |
| Washington | A recent adequacy lawsuit that forced new legislation (McCleary). Confirmed as the fifth pilot state 2026-12-18 (Kansas was the alternate; it was added outside the pilot later) |

Other states and countries are added on the same template; `STATUS.md` lists them.

Illinois will later link to the Illinois EBF District Explorer, a separate district-level data tool built in another session.

## Data model

Each state's content lives in one structured file, for example `src/content/states/illinois.md` (front matter plus body). The site is generated from these files. Content and design stay separate.

Required front matter fields:

```yaml
state: Illinois
abbreviation: IL
status: draft            # draft | in-review | published
as_of: 2026-12-17        # date the content was last verified
reviewed_by: ""          # the owner fills this in; required before published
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

Body sections, in this order (country pages use "How the money is allocated" for the second):

1. At a glance (3-4 sentences)
2. How the formula works
3. Where the money comes from (state and local shares, property tax role)
4. Reform history
5. Key cases
6. What to watch

Sources are not a body section; the page template generates them from front matter.

Decided 2026-12-17:

- **Diagrams are allowed** in "How the formula works" and elsewhere. The site is a broad public resource, not only for school finance researchers, so use a diagram wherever it helps a non-specialist follow the mechanism.

Decided 2026-12-17 (design pass; the look was replaced by draft J, "Scholarly Swiss", on 2026-12-30, and these structures stayed):

- **Landing page:** a real clickable US map (us-atlas + d3-geo, rendered at build time) plus an accessible state list. Every state page carries a compact clickable map in its header.
- **Reform history lives in the timeline.** Each `timeline[]` entry may carry `detail` (Markdown); events with detail open a pop-up. The body "Reform history" section is a short intro only.
- **Key cases are pop-ups, not a table.** `key_cases[]` gains `short_name` and `detail`; the body "Key cases" section is a short intro plus a generated list of case buttons.
- **Every key case must appear on the timeline** (same year). `scripts/check-content.mjs` enforces this.
- **"On this page" is a sticky dropdown**, not a sidebar.
- **Secondary sources are tagged** in the generated source list.
- **Callout boxes** (`<aside class="callout">`) are allowed for side explanations such as Illinois's PTELL box.
- **To revisit** with the design repos: the formula equation graphic.

## Sessions and branches (revised 2026-12-20)

- **One session takes a state from start to finish,** in this folder, on a branch named for the state. Subagents gather sources, so the packet does not fill the session's context.
- **No handoff files.** Progress goes in a "Progress" list at the top of `research/<place>/claims.md`. A new session resumes from that and `STATUS.md`. If a session has to be split, split it after the source packet is checked.
- **Only one session writes in this folder at a time.** Check `git status` and the branch before editing.
- **Use a worktree only when two states are being built at once:** `git worktree add ../school-finance-atlas-<state> -b <state> main`, then `npm ci`, with its own port in `.claude/launch.json`. That session edits only its own state file and `research/<state>/`. Before removing a worktree, copy its `source-text/` and PDFs here, because Git ignores them.
- **Owner approval:** commit, merge, push and worktree removal each need the owner's yes. Add files by name.

## Editorial standards

These are non-negotiable.

- **Mechanism before figures.** Explain how a piece of the formula works before citing any number from it.
- **Structure first.** Describe a structure as a structure. Never manufacture or inflate a tension for effect. Where a real tension exists, especially in tax equity, make it plain.
- **Write at the level of `massachusetts.md` (owner, 2026-12-29).** A test reader new to the subject preferred its Step 1 to a longer rewrite meant to be plainer, so the rewrite was dropped. Follow its pattern: define the term in a sentence, show the calculation, then give the rules in short points. Use section-level citations and official data as illustration. No invented districts or examples. When the lay-reader gets lost, define the term or use simpler words, without making the passage much longer or dropping a condition that changes the answer.
- **Plain declarative sentences.** No adjectives doing the work of evidence.
- **Spell out every acronym at first use (owner, 2026-12-27):** "average daily membership (ADM)", then ADM. First use means the first place a reader meets it, including diagrams, tables, the facts box and link text. Each pop-up opens on its own, so spell acronyms out again there. This covers agencies, code citations (R.C., ILCS) and bill prefixes (H.B., S.B.).
- **Source labels name the agency and date (owner, 2026-12-27):** write "ODEW, December 2026", not "payment file" or "department guide". Add a title only when two sources from one agency share a date. In the text, use the document's own name.
- **Every claim has a source.** Prefer primary sources: statutes, bills, court opinions, state agency documents. Secondary sources (ECS, Shanker, Education Law Center, academic work) are allowed for context and must be labeled as such.
- **Never invent anything.** No citation, case name, year, holding, or dollar figure may be invented. If a fact cannot be verified, leave it out and add it to the state's open-questions list.
- **Court opinions:** cite the Harvard Caselaw Access Project (HCAP) copy as an authoritative source ("via Harvard Caselaw Access Project" in the source title). Do not flag HCAP quotes for recheck against official reporters. For opinions not in HCAP, cite the court's official copy, labeled primary (owner, 2026-12-18).
- **Blocked sites:** if a site refuses automated requests, do not work around it. Use the route it offers, or list what is needed for the owner to open by hand. Report it as "blocked, check by hand," not as a dead link.
- **Revenue shares on every state page (owner, 2026-12-20):** use NCES, not Shanker. Give the state, local and federal amounts and shares for the latest year, in whole dollars, plus the per-student chart. Amounts come from the NCES "Revenues and Expenditures" report (tables 1, 2 and 4); USAFacts uses the same data and prints the shares. `kansas.md` is the model; the chart styles are `.shares` in `site.css`. Illinois and Washington also keep their state agency's own shares, labeled as a different measure. The Shanker profile stays linked in the facts box.
- **Dollar amounts (owner, 2026-12-20):** write budget figures in full ($3,917,447,814, not $3,917.4 million).
- **Cases are described, not applied.** Say what a court held and what changed in funding, in the past tense. Never say what the law requires of a reader.
- **Every page shows its date.** Each page displays its as-of date and links to its sources.
- **Site-wide disclaimer.** The site carries this notice: "For general information. Not legal advice. Laws and appropriations change; check the primary sources linked on each page."

## Production workflow

The steps are in `docs/state-workflow.md`: source packet, draft, claim table, lay-reader pass, link check, status.

Judgment stays in the main session: what counts as verified, all page text, diagrams, and design. Subagents fetch and report; they never write state files. Mechanical checks (required fields, section order, no unauthorized `published`) are code that runs on every build, not a model.

A shared glossary page will define recurring terms; state pages will link to it.

## Human review gate

Claude may draft and update state files, but only a human can approve them for publication.

- Claude may set `status: draft` or `status: in-review`.
- Claude may never set `status: published` and may never fill in `reviewed_by`.
- The site shows only published pages. Drafts are visible locally for review.

## Stack

- **Astro** static site with content collections. Schema validation enforces the required fields above.
- **Plain CSS** with an accessible, readable type scale. No heavy UI framework.
- **Home page:** a United States map or grid linking to each state, plus a short "how to read this site" section.
- **Hosting:** GitHub Pages, deployed automatically by GitHub Actions on every push to main.
- **Accessibility:** WCAG 2.1 AA. Semantic HTML, keyboard navigable, and sufficient contrast.

## Maintenance design (build after the pilot)

- **Nightly or weekly check job.** Fetch each state's source URLs, flag dead links and changed pages, and open a GitHub issue per flagged state. It never edits content by itself. Report hosts that refuse automated requests (for example leginfo.legislature.ca.gov and www.cde.ca.gov) as "blocked, check by hand," not as dead links.
- **Annual review.** Each state gets a review after its legislative session ends. The as-of date drives an "older than 12 months" warning on the page.
- **Change log page.** Generated from Git history.

## Open decisions

- **Domain:** decided 2026-12-30: schoolfinanceatlas.org.
- **Content license:** CC BY 4.0 suggested.
- **Byline:** decided 2026-12-30: "John Roseboom", set once as `AUTHOR` in `src/lib.ts`.
- **Accuracy reviewers:** whether to invite outside reviewers (e.g., Kern Alexander, Paul Bruno) once the pilot is ready.
