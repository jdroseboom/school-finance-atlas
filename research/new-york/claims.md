# New York claim table

Page: `src/content/states/new-york.md` (drafted 2026-12-20) · Source packet: `research/new-york/sources.md` (complete, 2026-12-20)

## Progress

- 2026-12-20: branch `new-york` created from `main` (587eb14), in the main folder. Official sites tested. Scope questions answered.
- 2026-12-20: source packet started, three `source-researcher` runs (A formula, B revenue and legislation, C cases).
- 2026-12-20: parts A (205 quotes) and C (161 quotes) finished, 0 missing. Part B stopped at a usage limit with its source texts saved, then resumed.
- 2026-12-20: part B finished (168 quotes). Parts joined into `sources.md` and the part files deleted: 534 quotes checked, 0 missing. Key cases proposed.
- 2026-12-20: owner approved all six pop-ups and the timeline-only and left-off lists.
- 2026-12-20: page drafted from the packet (D1 added); claim table written; editorial checks pass. Next: lay-reader, link check, build and browser check.
- 2026-12-20: lay-reader pass and link check done (see below).
- 2026-12-20: content check passes; rendered HTML checked. Visual browser check waits on replacing the stale dev server.
- 2026-12-20: owner answered the open questions; stipulation added (D4, 547 quotes, 0 missing); one open question left (blocked budget document).
- 2026-12-20: owner supplied the Division of the Budget mid-year update (D5); school aid paragraph rewritten; no open questions remain.
- 2026-12-20: browser check done at desktop and phone width. Page ready for in-review, waiting on the owner.
- 2026-12-20: owner approved in-review; `status: in-review` set. Not committed. Remaining after the owner's yes: merge, `docs/draft-j.md`, `STATUS.md`; push needs a separate yes.
- 2026-12-20: committed (6229784) and merged to `main` with the owner's yes. Added to draft J (`new-york.html`), checked in a browser; `npm run build` wrote 10 review pages. `STATUS.md` updated. Not committed: the draft J and status changes. Not pushed.

## Owner decisions

1. **Aid outside Foundation Aid (2026-12-20):** Foundation Aid in full, with the diagram; short prose on building, transportation and excess cost aid; a table for the rest with trigger, calculation and subdivision.
2. **Big Five city districts (2026-12-20):** a short subsection in "Where the money comes from" on how the five raise local revenue, with New York City's rules named where the statute treats it separately. Formula differences stay in the formula section. How New York City divides money among its own schools is left out. The owner wants the same for Chicago on the Illinois page later (`STATUS.md`, to do 6).

3. **Tax cap and STAR (2026-12-20):** the property tax levy cap gets a subsection in "Where the money comes from"; STAR gets a callout box. The owner's model is the PTELL treatment in `illinois.md`.
4. **Key cases (2026-12-20):** the six proposed pop-ups approved as listed below, with the timeline-only and left-off lists.
5. **Open questions (2026-12-20):** (1) the 2007 session law is not needed: the Regents and the courts cite chapter 57 of 2007, and the page links the Regents' description. (2) The page follows the statute where the Senate's bill pages differ (1.01, 0.628). (3) The NYSER stipulation was found on the Clearinghouse and added as D4; it settles the conflict: the case was stayed, with dismissal without prejudice if the plaintiffs did not move within 60 days of the FY 2024 budget. The posted copy's "So ordered" line is blank. (4) Maisto: stated in "What to watch"; removed from open questions. (5) Blocked budget document: the owner downloaded it (D5); total school aid for 2026-27 now comes from the Division of the Budget, and the open question is closed. (6) STAR: the Governor's $2.1 billion figure stands, labeled.

## Key cases (six pop-ups approved by the owner, 2026-12-20)

Pop-ups:

| Key case | Year | Why |
|---|---|---|
| *Board of Education, Levittown v. Nyquist*, 57 N.Y.2d 27 (C4) | 1982 | Upheld the aid system; read the Education Article to mean a "sound basic education," not equal funding |
| *Campaign for Fiscal Equity v. State* (CFE I), 86 N.Y.2d 307 (C7) | 1995 | Let the claim go forward and defined a sound basic education |
| CFE II, 100 N.Y.2d 893 (C10) | 2003 | Found a violation in New York City; ordered a cost study and reform by July 30, 2004. Covers the 2001 trial and 2002 Appellate Division rulings (C8, C9) |
| CFE III, 8 N.Y.3d 14 (C14) | 2006 | Declared $1.93 billion in additional operating funds, adjusted; Foundation Aid followed in 2007. Covers the March 2006 Appellate Division ruling (C13) |
| *Aristy-Farer v. State* (with NYSER), 29 N.Y.3d 501 (C18) | 2017 | Dismissed the statewide claims; claims went on for New York City and Syracuse. Covers the 2021 settlement (C23 to C25) |
| *Maisto v. State*, 196 A.D.3d 104 (C21) | 2021 | Found a violation for at-risk students in eight small city districts. Covers the 2016, 2017 and 2023 rulings and the September 2026 argument (C19, C20, C22, C26) |

Timeline only, each with its own detail: *R.E.F.I.T. v. Cuomo*, 1995 (C5); *Hussein v. State*, 2012 (C16); the NYSER settlement, 2021 (C23 to C25).

Left off the page: *City of New York v. State*, 1995 (C6, capacity to sue); *Paynter v. State*, 2003 (C11) and *NYCLU v. State*, 2005 (C12), both dismissed at the pleading stage with no change in funding.

## Site test (2026-12-20, plain requests)

| Site | Result | Use |
|---|---|---|
| www.nysenate.gov (laws, constitution) | Opens | Statute text: Education Law 3602 and 2023-a, General Municipal Law 3-c, Const. art. XI, 1 all opened |
| legislation.nysenate.gov | Home page opens; the API needs a key | Do not use the API |
| public.leginfo.state.ny.us | Timed out twice | Not reachable; not a recorded refusal |
| assembly.state.ny.us | Opens | Bills |
| www.nysed.gov, stateaid.nysed.gov, www.regents.nysed.gov | Open | Agency documents |
| www.oms.nysed.gov/faru | 403 from a firewall; it redirects to an http address | Use https://www.nysed.gov/fiscal-analysis-research, which opens |
| www.budget.ny.gov | Connection reset twice | Treat as blocked; list documents for the owner to open by hand |
| www.osc.ny.gov, www.tax.ny.gov | Open | Tax cap, STAR |
| www.nycourts.gov (Court of Appeals, Law Reporting Bureau) | 403 | Blocked; opinions missing from HCAP must be opened by the owner |
| static.case.law (HCAP) | Opens | N.Y.2d is `ny-2d`; N.Y.3d runs through vol. 29 (2017); A.D.3d through vol. 157 (2018) |
| www.law.cornell.edu/nyctap | Home page opens | Not needed if HCAP has the opinion |
| rockinst.org, www.schools.nyc.gov, www.ibo.nyc.gov | Open | Secondary and city sources |
| nces.ed.gov, www.schoolfinancedata.org | Open | Revenue shares; Shanker profile |
| dos.ny.gov/constitution | 404 | My guess at the address, not a block |

HCAP volume lists show: Board of Education v. Nyquist (Levittown), 57 N.Y.2d 27 (1982); R.E.F.I.T. v. Cuomo, 86 N.Y.2d 279 (1995); Campaign for Fiscal Equity, 86 N.Y.2d 307 (1995), 100 N.Y.2d 893 (2003) and 8 N.Y.3d 14 (2006); Aristy-Farer v. State, 29 N.Y.3d 501 (2017). Opinions not yet read.

## Claim table (drafted 2026-12-20)

Letters and numbers refer to `research/new-york/sources.md`. "Verified" means the sentence rests on a quoted passage in the packet. All dollar figures written in full on the page come from the packet's amounts in millions (NYSED handbook) or thousands (NCES), multiplied out.

### Front matter

| Claim | Source | Status |
|---|---|---|
| Enacting act: chapter 57 of the Laws of 2007, Budget and Reform Act of 2007 | B37, C16, C22, B41 | Verified; session law not opened (open question). Link goes to the Regents' description (B37) |
| Current code: Education Law 3602 | A1-A8 | Verified |
| Shanker profile address | A25 | Verified from the site's download list |
| Six key cases: holdings, details, funding effects | C2-C4, C7-C10, C13, C14, C17-C23, C24, C25, C26, C19-C22 | Verified; see "Cases" below |
| Timeline 1894 Education Article | C1, C4 at 47-48 | Verified |
| Timeline 1925, 1962 | B29 pp. 58, 255 (secondary); C10 at 904 | Verified as secondary; labeled |
| Timeline 1997 STAR, ch. 389 | B27 | Verified |
| Timeline 2007 Foundation Aid; 30 categories; $5.5 billion over four years; 3 and 25 percent | B37, C20, B36 | Verified |
| Timeline 2009 freeze; phase-in seven or eight years; Rockefeller schedules | C19 at 298, C20 at 1251, C15 n.3, B29 p. 166 | Verified; conflict shown on the page, not resolved |
| Timeline 2010 GEA $1.4 billion; 3602(17) from 2011-12, zero from 2016-17 | C20, B34 | Verified; both attributed |
| Timeline 2011 tax cap | B6 | Verified |
| Timeline 2012 Hussein | C15, C16 | Verified |
| Timeline 2019 Part NNN | B6, B7, B8 | Verified |
| Timeline 2021 settlement | C23-C25 | Verified; conflict shown |
| Timeline 2023 full funding | B19, B29 p. 48 | Verified |
| Timeline 2024 study, its terms and recommendations | B31, B29 pp. 11-14 | Verified; report labeled secondary |
| Timeline 2025 changes | A16, A1, A3, A4 | Verified |
| Timeline 2026 changes, UPK | A17, A1, A4, A18 | Verified. A17's bill page prints 1.01; statute (A4) prints 1.02 (open question) |

### At a glance

| Claim | Source | Status |
|---|---|---|
| Foundation Aid, ch. 57 of 2007, 3602(4) | B37, A4 | Verified |
| Foundation amount $8,496 for 2026-27 | A18 App. D, A20 | Verified (handbook's year label misprinted; A-part conflicts) |
| Adjusted by regional cost and needs; local contribution subtracted | A4 | Verified |
| $27,386,000,000 estimate | A18 ($27,386.0 million) | Verified |
| Followed the CFE decisions | C19 at 296-297 | Verified |
| First fully funded 2023-24 | B19, B29 | Verified |
| 102 percent minimum in 2025-26 and 2026-27 | A4 (f), (g) | Verified |

### How the formula works

| Claim | Source | Status |
|---|---|---|
| Statutory formula, $500 minimum, citywide NYC | A4 | Verified (quoted) |
| Pupil units: ADM x enrollment index, 12 percent summer, weighted disabilities, current or two-year average | A2, A1(x) | Verified |
| Base year definition | A18 note | Verified |
| 1.41 weight and conditions; Assembly's 1.41, 0.12, 0.50 | A1(i)(4), A20 | Verified |
| Foundation amount defined by method; CPI | A4(a)(1) | Verified (quoted) |
| Foundation amount table 2024-25 to 2026-27 | A18 App. D, B19 | Verified |
| Regional cost index definition and table | A4(a)(2) | Verified (quoted) |
| Pupil need index 1 to 2; extraordinary needs percent | A4(a)(3), A1(w) | Verified |
| Poverty count 65 percent each; economically disadvantaged definition | A1(q), (q)(iv) | Verified |
| ELL 0.6 (0.50, 0.53 earlier) | A1(s) | Verified |
| Homeless and foster 0.12 each | A17 § 2-a, A18 | Verified |
| Sparsity (25 minus enrollment per square mile, / 50.9) | A1(r) | Verified |
| Expected minimum local contribution, lesser of two | A4(a)(4) | Verified |
| Local tax factor 90 percent of three-year average; 0.0134 | A4(a)(4), A18 | Verified |
| Selected actual valuation | A1(c) | Verified |
| Income wealth index; $391,500; 0.65 to 2.0 | A3(d), A4(a)(4), A18 | Verified |
| Combined wealth ratio half property, half income | A3(c) | Verified |
| State sharing ratio four values; 105 percent; 0.93 maximum | A3(g), A18 | Verified. A16 bill page prints 0.628 for tier two; statute (A3) and A18 print 0.616 (open question) |
| Lesser-of produces greater-of; "Alternate Foundation Aid" | A4(a)(4), A20 | Verified (arithmetic of the statute; A20 names it) |
| Total foundation aid; 1.02 x base for 2025-26 and 2026-27; base is prior year aid | A4(a)(5), (f), (g), A1(j)(ii) | Verified |
| No rule printed for 2027-28 | A-part note on 3602(4) | Verified by reading the current section; recheck after the 2027 budget |
| Phase-in factors until 2023-24 | A18 App. D, A19 | Verified |
| Excess cost set-aside, $3,664,800,000 | A4(c), A18 | Verified |
| Teacher support and NYC $50,500,000 set-asides | A18 | Verified |
| Contracts for Excellence trigger; 13 districts; NYC $1,357,744,006 | B40, A18 | Verified |
| Building aid: assumed amortization, ratio, 0.1, 0.98/0.95; $3,600,900,000 | A6, A3(e), A18 | Verified |
| Transportation aid; $2,770,500,000 | A7, A18 | Verified |
| Public high cost and private excess cost aid; $645,000,000; $544,500,000 | A5, A11, A18, A20 | Verified |
| Other aids table | A8-A15, A18, summary table in Part A | Verified. UPK uses the handbook section's $1,501,300,000; the handbook summary says $1.63 billion (conflict, A-part). Reorganization is operating ($4.3M) plus building ($5.6M) |

### Where the money comes from

| Claim | Source | Status |
|---|---|---|
| Education Article text; sound basic education; no particular level of funding | C1, C7 at 316, C18 at 505-506 | Verified |
| NCES amounts, shares, per pupil, prekindergarten note | B43, B45 | Verified; shares computed from B43 and match B45 |
| Per-student chart: NY $19,080 / $15,097 / $3,292; US as on the Illinois page | B43 tables 1 and 4 (computed) | Verified; sums to $37,469 |
| $39,600,000,000 and $39,100,000,000 (Assembly) | A23 | Verified; rounded, said so on the page |
| 70.2 percent | A18 | Verified |
| Comptroller $39,100,000,000 SFY | A24, B30 | Verified |
| General Fund, lottery, gaming, cannabis, STAR | A18 intro | Verified |
| Budget vote, hearing, twice, contingency budget | B1, B2 | Verified |
| Cap: ch. 97, June 24, 2011; levy not bills | B6, B10a | Verified |
| Cap calculation, growth factor, carryover, exclusions | B3 | Verified |
| 2026 factor 1.0200, inflation 2.63 percent | B9 | Verified (July 1 row; Jan. 1 row shows 2.64; both give 1.0200) |
| Overrides 60 percent; failure sequence | B3(6)-(9), B5 | Verified |
| Coverage: Education Law cap; GML 3-c; Comptroller on the four cities and NYC | B3, B4, B5, B11 | Verified |
| Original sunset; 2019 removal | B6, B7 | Verified |
| Big Five "fiscally dependent" | C10 at 928 | Verified (quoted) |
| Handbook constitutional tax limits | A18, B19 | Verified (quoted) |
| Art. VIII § 10: 2 percent of average full valuation, apart from debt service; 2.5 percent for NYC | D1, B17a | Verified; D1 added while drafting |
| Estimates in the four cities and NYC | B16 | Verified |
| Maintenance of effort; withholding; reduction for other four | B16 | Verified |
| Formula differences for the Big Five | A4, A7, A8, A6, A18 | Verified |
| STAR box | B20-B28, A18 | Verified. $2.1 billion is the Governor's figure, labeled as such |

### Cases

| Claim | Source | Status |
|---|---|---|
| Levittown parties, claims, lower courts, holding, dissent | C2, C3, C4 | Verified |
| CFE I parties, standard, essentials, causation, equal protection, remedies, dissent | C7 | Verified |
| CFE II trial, Appellate Division, holding, directive, deadline, dissent; 2004 response | C8, C9, C10, C13, C14 | Verified |
| CFE III range, weights, spending gap, holding, declaration, capital, dissent | C13, C14 | Verified |
| Aristy-Farer allegations, holdings, dissent; settlement descriptions | C18, C23-C25 | Verified |
| Maisto parties, districts, rulings 2016-2023, 2026 argument | C19-C22, C26 | Verified; C26 labeled secondary |
| R.E.F.I.T. timeline detail | C5 | Verified |

### What to watch

| Claim | Source | Status |
|---|---|---|
| 2 percent minimum only for two years; high tax and academic enhancement through 2026-27 | A4, A8, A17 | Verified |
| Regents' 2027-28 proposal | B39 | Verified |
| Maisto remedy pending | C26 | Verified; secondary |
| Full-day prekindergarten by 2028-29 | A18 | Verified |
| 2576(5) version effective June 30, 2028 | B16 | Verified (quoted text of both versions) |

## Quote and figure check (2026-12-20)

`check-quotes.mjs` on the packet: 535 matched, 0 missing (D1 added). `check-page.py`: three page quotes differ from the packet only in punctuation: the nested quotation marks in the R.E.F.I.T. quote, the space after the dash in the Rockefeller quote ("17 years— until"), and the line-break hyphen in the 2024 law ("execu- tive"). All dollar figures listed are packet amounts written in full, or NCES amounts divided by enrollment; the other numbers listed are citations, volume pages and statute numbers written in words in the source (0.1, 0.95, 0.98, 125,000).

## Not used from the packet

- City of New York v. State (C6), Paynter (C11), NYCLU (C12): left off by the owner's ruling.
- Shanker indicator scores (A25): the Atlas does not rate states; the profile is linked in the facts box.
- Total school aid increase ($1.7 billion vs. about $1.85 billion, A21, A23): bases differ; not needed.
- Preschool special education ($1265 Billion as printed, A18): misprint; not used.

## Lay-reader pass (2026-12-20)

Notes taken as requests to define terms, not to simplify. Added: average daily membership (as the statute's base count), the enrollment index, the high need list, what the state sharing ratio represents, why the lesser local amount yields the greater aid, the Big Five named at first use, BOCES (D3), the Comptroller as the speaker on tax bills, who levies the tax in the five cities, the Court of Appeals, Supreme Court (trial court) and Appellate Division, intervenors, equal protection, remittal, vacated, moot and unripe, the GCEI (D2), and the Gap Elimination Adjustment as a deduction. Not taken: a chart of the four sharing-ratio formulas, and a diagram of the phase-in history (the timeline carries it). The note on "followed the CFE decisions" is supported by C19 at 296-297. Register checked against `illinois.md`.

## Link check (2026-12-20)

64 links, run with the link-checker's command, 12 at a time. 61 open. Two Comptroller PDFs redirected and the page now uses their new addresses (legislationsummary.pdf, parta-chapter97.pdf under /files/local-government/property-tax-cap/pdf/). Blocked, check by hand: https://www.budget.ny.gov/pubs/archive/fy27/en/fy27fp-en-myu.pdf (connection reset; cited only in `open_questions`).

## Build and browser check (2026-12-20)

`npm run check` passes. The rendered HTML (fetched from the dev server with a plain request) has the seven sections in order, 4 figures (step diagram, equation, revenue chart, and the timeline), 4 tables, the STAR callout, 15 timeline pop-ups and 6 case pop-ups, and no unrendered Markdown. Not done: the visual check at desktop and phone width. The dev server on port 4321 (started December 17, not by this session) returns 404 to every browser navigation, for Kansas and Illinois as well, and Astro refuses a second dev server for the same project. Needs the owner's yes to replace it (`astro dev --force`).

## Added after the owner's answers (2026-12-20)

| Claim | Source | Status |
|---|---|---|
| NYSER stayed; terms for resuming; dismissal without prejudice; no obligation on the State; order line blank in the posted copy | D4 | Verified |
| Total school aid 2026-27 $39,635,000,000; up $1,860,000,000 (4.9 percent) from $37,775,000,000; Foundation Aid $1.0 billion of the increase | D5 pp. 86-87 | Verified |
| About 70 percent paid in the first state fiscal year | D5 p. 87 | Verified |
| Revenue sources for state school aid | D5 p. 87 | Verified |

### Browser check, completed (2026-12-20)

With the owner's yes, the old dev server was replaced (it had not actually been faulty: the site's base path is /school-finance-atlas/, which the earlier requests left out). Checked at http://localhost:4322/school-finance-atlas/states/new-york/. Desktop (1024 px): step diagram, equation, foundation amount and regional cost tables, other-aids table, revenue chart, STAR box, timeline and case pop-ups render; no horizontal overflow. Phone (375 px): no element wider than the screen; the four tables scroll inside their own boxes; the step diagram stacks vertically; all 25 pop-up buttons open their pop-ups (19 distinct) within the screen, with no unrendered Markdown.
