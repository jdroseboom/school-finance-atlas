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
| Washington | A recent adequacy lawsuit that forced new legislation (McCleary). Confirmed as the fifth pilot state 2026-12-18 (Kansas was the alternate; it was added outside the pilot later) |

**Florida added outside the pilot (owner, 2026-12-18).** Florida is a sixth state, done before Texas and California, on the same template and production workflow. It does not replace a pilot state; California was completed after it. Florida decisions (2026-12-18): the page covers the FEFP core mechanism and each main allocation, with a diagram; the source packet proposes which cases get pop-ups; a court opinion missing from HCAP (post-2018) is cited to the Florida courts' official opinion copy, labeled primary.

**Kansas added outside the pilot (owner, 2026-12-19).** Kansas is the seventh state, on the same template and production workflow. It does not replace a pilot state.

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

## Next session (from 2026-12-18)

State of play:
- **Illinois**, **Washington** and **New Jersey** are `in-review`, content as of 2026-12-18. All three are rendered in design draft J (`design-mockups/j-scholarly-swiss/`: `illinois.html`, `washington.html`, `new-jersey.html`). Only the owner sets `published` and `reviewed_by`.
- **Florida** (sixth state, outside the pilot) is `in-review`, content as of 2026-12-18, and rendered in draft J (`florida.html`). No open questions remain. 2026-27 figures are the enacted ones, from the budget act (ch. 2026-232) and the Legislature's final FEFP calculation (May 26, 2026); fldoe.org blocks automated requests and is not used.
- **Texas** is `in-review`, content as of 2026-12-18, and rendered in draft J (`texas.html`). Two open questions: the Midland ISD v. Morath docket after September 1, 2026, and the 2026-27 special education weights. Owner rulings are in `research/texas/claims.md`.
- **California** is `in-review`, content as of 2026-12-18, merged to `main` and rendered in draft J (`california.html`). No open questions remain; the owner opened the leginfo and CDE links by hand. Owner rulings are in `research/california/claims.md`.
- California decisions (2026-12-18): four case pop-ups (Serrano I, Serrano II, Butt, Campaign for Quality Education), with Williams and the 1986 Serrano ruling on the timeline only; full LCFF treatment with a short LCAP subsection; Propositions 98 and 13 in boxes under "Where the money comes from"; basic aid districts ("community-funded") under state aid.
- **California sites that block automated requests:** leginfo.legislature.ca.gov, www.cde.ca.gov and www.sco.ca.gov. Do not work around them. Read statutes and bills from the Legislature's bulk data, https://downloads.leginfo.legislature.ca.gov/, and link to the leginfo section pages.
- **Kansas** (seventh state, outside the pilot) is `in-review`, content as of 2026-12-20, merged to `main` and rendered in draft J (`kansas.html`). Two open questions: replace the news reports on the Education Funding Task Force with its own report (due January 11, 2027), and check again for a special education suit before publication. The act expires July 1, 2027 (K.S.A. 72-5176), so recheck the page during the 2027 session.
- Kansas decisions (2026-12-19 and 2026-12-20): six case pop-ups (U.S.D. No. 229; Montoy 2005; Gannon I, II, IV, VII), other rulings on the timeline only; six weightings in full and five in a table; the expiration in both "At a glance" and "What to watch"; the special education share uses the 65.3 percent approved for FY 2027. Details are in `research/kansas/claims.md`.
- **Kansas sites that block automated requests:** kscourts.gov and kslpa.gov. Do not work around them. The owner downloaded the Gannon opinions after 304 Kan. by hand; cite them to the court's case page, labeled primary. The opinion PDFs and `research/kansas/source-text/` are not in the repository.
- **Revenue shares on every state page (owner, 2026-12-20):** use NCES, not Shanker. Give the state, local and federal amounts and shares for the latest year, in whole dollars, plus the per-student chart. Amounts come from the NCES "Revenues and Expenditures" report (tables 1, 2 and 4); USAFacts uses the same data and prints the shares. `kansas.md` is the model; the chart styles are `.shares` in `site.css`. Illinois, Washington, New Jersey, Florida, Texas and California still need this. The Shanker profile stays linked in the facts box.
- **Dollar amounts (owner, 2026-12-20):** write budget figures in full ($3,917,447,814, not $3,917.4 million).
- New Jersey decisions (2026-12-18): six case pop-ups (Robinson I; Abbott II, IV, V, XX, XXI), other rulings on the timeline only; revenue split uses Shanker's state share (FY 2023, Census basis), which reports no local or federal share (to be replaced with NCES, above); SFRA is cited to the session law.
- **Design:** J · Scholarly Swiss leads (H close behind). J is still a static draft built by `design-mockups/build4.mjs` from dev-server snapshots (`design-mockups/src/*.raw.html`); the live Astro templates are unchanged. The J Percent of Adequacy bullet-chart graphic is to be revisited.
- **Court opinions:** cite the Harvard Caselaw Access Project (HCAP) copy as an authoritative source ("via Harvard Caselaw Access Project" in the source title). Do not flag HCAP quotes for recheck against official reporters (owner, 2026-12-18).
- Start Claude Code in this folder (not the parent `Desktop/Claude`) so the project agents `source-researcher`, `lay-reader` and `link-checker` load by name.

To do, in order:
1. ~~Fill in California and add it to draft J.~~ Done 2026-12-18. All five pilot states and Florida are now `in-review`.
2. Decide whether to port J into the real Astro templates (fonts stored with the site, not Google Fonts) and revisit the Percent of Adequacy graphic.
3. Next week: the Illinois EBF District Explorer link.
4. Remaining open questions: Illinois 4 (2017 CPS suit; PTELL county count 38 vs 39 and "non-home rule"; Chicago Urban League board approval and dismissal order; District Explorer link). California none. Washington none. Kansas 2 (task force report; special education suit). New Jersey: none (all resolved by the owner 2026-12-18; revenue split uses Shanker's state share). See `open_questions` in each state file and `research/<state>/claims.md`.

## Parallel sessions and worktrees (decided 2026-12-18)

Each new state gets its own worktree and branch, so sessions do not share files. The main folder stays on `main`.

| Folder (under `00-inbox/`) | Branch | Dev server (`.claude/launch.json`) |
|---|---|---|
| `school-finance-atlas` | `main` | `atlas`, port 4321 |
| `school-finance-atlas-california` | `california` | `atlas-california`, port 4322 |
| `school-finance-atlas-kansas` | `kansas` | `atlas-kansas`, port 4324 |

- **A state session edits only its own files:** `src/content/states/<state>.md` and `research/<state>/`.
- **Shared files are edited only in the main folder, after the state is merged:** `CLAUDE.md`, everything in `design-mockups/` (including the draft J builder and snapshots), `src/` templates and styles, `scripts/` and `.claude/`. A state session that needs a shared change notes it in `research/<state>/claims.md`.
- **Only one session merges into `main`,** and only when the owner says so. Pushing is a separate approval.
- Start each session in the worktree's own folder. Use that folder's port; port 4321 shows the main folder, not the branch.
- New worktree: `git worktree add ../school-finance-atlas-<state> -b <state> main`, then `npm ci`, with a new port added to `launch.json` in the main folder first.
- After a state is merged and added to draft J, its worktree can be removed with `git worktree remove` (owner's approval).

## Editorial standards

These are non-negotiable.

- **Mechanism before figures.** Explain how a piece of the formula works before citing any number from it.
- **Structure first.** Describe a structure as a structure. Never manufacture or inflate a tension for effect. Where a real tension exists, especially in tax equity, make it plain.
- **Write at the level of `illinois.md`.** Statutory mechanism and defined terms first, section-level citations, official data as illustration. No invented districts or examples. Lay-reader notes are requests to define terms, not to simplify (owner, 2026-12-18).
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

- **Nightly or weekly check job.** Fetch each state's source URLs, flag dead links and changed pages, and open a GitHub issue per flagged state. It never edits content by itself. Report hosts that refuse automated requests (for example leginfo.legislature.ca.gov and www.cde.ca.gov) as "blocked, check by hand," not as dead links.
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
- **Content license:** CC BY 4.0 suggested.
- **Byline:** personal name, or a practice name.
- **Accuracy reviewers:** whether to invite outside reviewers (e.g., Kern Alexander, Paul Bruno) once the pilot is ready.
