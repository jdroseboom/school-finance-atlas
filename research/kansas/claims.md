# Kansas claim table

Page: `src/content/states/kansas.md` (drafted 2026-12-20) · Source packet: `research/kansas/sources.md` (complete, 2026-12-19; Part E added 2026-12-20). A, B, C, D and E numbers below refer to its parts.

## Owner decisions

1. **Worktree (2026-12-19):** approved. Branch `kansas`, folder `school-finance-atlas-kansas`, port 4324, config `atlas-kansas`. The `launch.json` entry is in the main folder, uncommitted.
2. **Gannon opinions after 304 Kan. (2026-12-19):** the owner downloads them by hand from kscourts.gov into `research/kansas/`. Cite the court's official copy, labeled primary.
3. **Expiration of the act (K.S.A. 72-5176) (2026-12-19):** state it in both "At a glance" (one sentence) and "What to watch" (the statute and any replacement bills).
4. **Depth on weightings (2026-12-19):** full treatment of six (at-risk, high-density at-risk, bilingual, low enrollment, high enrollment, special education). A table for the other five (career technical education, transportation, school facilities, ancillary school facilities, cost of living) with trigger, calculation and code section. The list of 11 is in K.S.A. 72-5132.
5. **Key cases (2026-12-19):** six pop-ups approved: U.S.D. No. 229 (1994), Montoy (2005), Gannon I (2014), Gannon II (2016), Gannon IV (2017), Gannon VII (2019). See "Key cases" below.
6. **Task force recommendations (2026-12-19):** use them now from the news reports (A48, A49), labeled secondary. Update the page when the task force's report is out (due January 11, 2027).
7. **Possible special education suit (2026-12-19):** one sentence in "What to watch" (C21, C22), labeled secondary, saying none had been filed as of August 2026.
8. **Special education share of excess cost (2026-12-19):** use the 65.3 percent approved for FY 2027 (D1), with its date, next to the 92 percent in K.S.A. 72-3422.
9. **D4 and D5 (2026-12-20):** the owner compared both transcriptions with the PDFs and they match. Both may be used on the page, within the cautions in their packet notes.

## Court documents downloaded by the owner (2026-12-19)

All six are in `research/kansas/`, from the court's case page: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas (kscourts.gov blocks automated requests). Dates below were read from the files. The text extracts with PDFKit (`swift`); `pdftotext` is not installed.

| File | Document | Date |
|---|---|---|
| `113267_3 (1).pdf` | Gannon IV, 83 pages | March 2, 2017 |
| `113267_2.pdf` | Gannon V, 88 pages | October 2, 2017 |
| `113267_1.pdf` | Gannon VI, 39 pages | June 25, 2018 |
| `113267.pdf` | Gannon VII, 25 pages | June 14, 2019 |
| `113267_7.pdf` | Order granting the State's motion to issue the mandate; Justice Rosen dissents | February 6, 2024 |
| `113267-Mandate.pdf` | Mandate (scanned; check quotes by eye) | filed February 7, 2024 |

## Leads found during setup

- Legislative Research Department, "Briefing Book 2027: Gannon v. State Overview and Timeline," December 18, 2026 (legislative staff analysis): https://klrd.gov/2026/12/18/briefing-book-2027-gannon-v-state-overview-and-timeline/
- Same series, "Overview of Kansas School Finance System," December 18, 2026: https://klrd.gov/2026/12/18/briefing-book-2027-overview-of-kansas-school-finance-system/

## Key cases (six pop-ups approved by the owner, 2026-12-19)

Six pop-ups. Letters in parentheses are packet entries.

| Key case | Year | Why it gets a pop-up |
|---|---|---|
| *Unified School District No. 229 v. State*, 256 Kan. 232 (C4) | 1994 | Upheld the 1992 act under article 6, section 6(b) |
| *Montoy v. State*, 278 Kan. 769 and 279 Kan. 817 (C6, C7) | 2005 | Held that the legislature had failed to make suitable provision for finance (January); ordered an increase of at least $285 million for 2005-06 (June). One pop-up covers both |
| *Gannon v. State* (Gannon I), 298 Kan. 1107 (C9) | 2014 | Set the adequacy and equity tests that every later ruling applied |
| *Gannon v. State* (Gannon II), 303 Kan. 682 (C10) | 2016 | Held the inequities not cured and set the June 30, 2016 deadline. The pop-up also covers Gannon III (C11) and the June 28, 2016 order |
| *Gannon v. State* (Gannon IV), 305 Kan. 850 (C12) | 2017 | Held the block-grant act (CLASS) inadequate in structure and implementation; the 2017 act followed |
| *Gannon v. State* (Gannon VII), 309 Kan. 1185 (C15) | 2019 | Held that S.B. 16 substantially complied; jurisdiction kept |

Timeline only:

| Ruling | Year | Treatment |
|---|---|---|
| *Caldwell v. State* (C2) | 1972 | District court; known only through later opinions |
| *Knowles v. State Board of Education* (C1) | 1976 | Constitutional question not decided; remanded |
| *Mock v. State* (C3) | 1991 | District court; known only through later opinions |
| *Montoy* I (C5) | 2003 | Reversed as premature and remanded |
| *Montoy* IV (C8) | 2006 | Substantial compliance; appeal dismissed. Own `detail` suggested, because the court did not rule on whether the 2006 act was constitutional |
| *Gannon* III (C11) | 2016 | Opens the Gannon II pop-up |
| *Gannon* V (C13) | 2017 | Needs its own `detail`: it ruled on the current act and found four features inequitable. Without `detail` it would open the Gannon IV pop-up |
| *Gannon* VI (C14) | 2018 | Own `detail` suggested: equity met, adequacy not met because of inflation |
| Mandate order (C16, C17) | 2024 | Ended the court's supervision; Justice Rosen dissented |

*Petrella v. Brownback* (C19, C20), the federal suit over the local option budget cap, is left off unless the owner wants it.

**Same-year entries.** A timeline entry in a key case's year opens that case's pop-up unless it has its own `detail`. These laws need their own `detail`: 2005 legislation, 2014 HB 2506, 2016 HB 2655 and special session HB 2001, 2017 SB 19, 2019 SB 16.

## Still open for the owner

Nothing, as of 2026-12-20.

## Shared changes needed (main folder, after merge)

- `.gitignore`: add `research/**/source-text/`. Done 2026-12-20.
- `CLAUDE.md`: state of play, worktree table, Kansas decisions. Done 2026-12-20.
- Draft J: the steps in `handoff-kansas.md`, step 9. Done 2026-12-20.

# Claims on the page (2026-12-20)

Status key: **Q** = supported by a verbatim quote in the packet · **D** = definitional, arithmetic, or plain restatement of a quoted passage · **OWNER** = needs owner judgment

Caveats that apply to many rows:

- **Gannon IV to VII, the 2024 order and the mandate** are cited to the court's case page, which blocks automated requests. "Slip op. at" is the PDF page.
- **Opinions before 2017** are cited from the Harvard Caselaw Access Project. No scanning error is carried onto the page.
- **Legislative Research Department (KLRD) work** is labeled "legislative staff analysis" in the source list.
- **Caldwell and Mock** rest on later Kansas Supreme Court opinions, and their pop-ups say so.

## Front matter

| # | Claim | Packet | Status |
|---|---|---|---|
| F1 | Formula type: foundation formula with enrollment weightings | A2; A4 | D (editorial label) |
| F2 | 2017 S.B. 19, L. 2017, ch. 95, approved June 15, 2017 | B27; B31 | Q |
| F3 | K.S.A. 72-5131 through 72-5176 | A29 | Q |
| F4 | Shanker profile URL | B15 | Q (secondary) |

## At a glance

| # | Claim | Packet | Status |
|---|---|---|---|
| G1 | BASE $5,778 for 2026-27; weightings "on the basis of costs attributable to" needs and conditions; subtraction | A2; A4; A55 | Q |
| G2 | Local option budget; local tax and state aid | B5; B7; B9 | Q |
| G3 | 2017 S.B. 19; K.S.A. 72-5131 through 72-5176 | B31; A29 | Q |
| G4 | Expires July 1, 2027 | A29 | Q |

## How the formula works

| # | Claim | Packet | Status |
|---|---|---|---|
| H1 | Annual determination; 286 districts | A4; B17 | Q |
| H2 | Four-step diagram | A2; A4; B5; B7 | D (caption says the grouping is the Atlas's) |
| H3 | Enrollment count; preschool at-risk as half; part-time fractions; military and disaster rules | A2 (l), (jj); A7; A8 | Q / D. The 2024-25 averaging option has ended and is left out |
| H4 | Virtual schools, $5,600 | A2 (jj)(4); A36 | Q. "In most cases": credit-based aid for adults and dropout completion is left out |
| H5 | 11 weightings; "addend component" | A2 (a), (d) | Q |
| H6 | At-risk: 0.484, definition, exclusions, fund, approved list | A2 (c); A14; A16 | Q |
| H7 | High-density: 35 and 50 percent, 0.7, 0.105, district or school, greater of; spending rule; July 1, 2027 | A14 | Q |
| H8 | Bilingual: 0.395 or 0.185 | A13 | Q |
| H9 | Low enrollment formulas; high enrollment 0.03504 | A12 | Q / D (the statute's steps written as one expression) |
| H10 | Every district has one of the two | E3 | Q |
| H11 | Special education weighting: aid ÷ BASE; same aid is local foundation aid; purpose | A2 (t)(6), (7); A20; A46 | Q / D. That it does not raise state foundation aid follows from the two sections |
| H12 | Five other weightings | A11; A18; A19; A21; A22 | Q / D. The cost-of-living factor is the statute's 0.115, not KLRD's older 0.095 |
| H13 | No district qualified for school facilities, August 2025 | A53 | Q |
| H14 | 2023-24 weighted enrollment table | D4 | Q. "Weighted enrollment multiplied by BASE" checked by arithmetic. "Before local foundation aid is subtracted" is D |
| H15 | BASE table | A2 (e); A53; A55 | Q |
| H16 | CPI rule; 2.9 percent | A2 (e); A55 | Q |
| H17 | Proration lowers BASE | A53 | Q, attributed to KLRD. KSDE (A56) says the act contains this rule; no saved section does |
| H18 | Local foundation aid; seven items; statewide levy not among them | A2 (t); B1; B3 | Q / D |
| H19 | Local option budget: 15 percent, average, 33 percent, petition, 40 days | B5 | Q / D |
| H20 | Average of 32.05 percent for 2023-24 | E3 | Q. D5 is not cited |
| H21 | Alternative calculation; $5,857 | B6; A56 | Q. KSDE labels the column "Supp General"; matching it to 72-5144 is D |
| H22 | Supplemental state aid and equation | B7 | Q / D |
| H23 | Use of the fund; transfers | B5 (i) | Q |
| H24 | Excess cost; 92 percent; "subject to appropriation acts"; proration; $601,018,818 | A31; A33; A63 | Q |
| H25 | $617,018,818; 65.3 percent, July 2026 | E5; E9; D1 | Q. Owner decision 8. The November 2026 estimate is 64.7 percent (D1) and is not on the page |
| H26 | $528,018,516 schedule; equalization schedule | A31 | Q / D (the 80 percent items are summarized) |

## Where the money comes from

| # | Claim | Packet | Status |
|---|---|---|---|
| M1 | Article 6, section 6(b); adequacy and equity | B22; C9 | Q / D |
| M2 | 2023-24 revenue: total, state, local and federal amounts and shares | E6; E8 | Q / D. Amounts are NCES, written out from thousands. Shares are printed by USAFacts (secondary) and match the NCES amounts by arithmetic |
| M2c | Per-student revenue by source, Kansas and US (chart) | E6; E8 | Q / D. Totals are printed by NCES. Amounts by source are NCES revenue divided by students, and match the data behind the USAFacts chart |
| M2a | Property taxes within local revenue, 2022-23 | E7 | Q |
| M2b | Federal money: not local foundation aid; subtracted in excess cost; $316,754,000 in relief funds | A2 (t); A31; E6 | Q / D |
| M3 | Six areas of state aid; approved amounts, 2025-26 and 2026-27; $2,850,483,814 from the state general fund | B17; B18; E9; E10 | Q. "Most of the rest" from the statewide levy is D (M8) |
| M4 | About $97,800,000 below the approved amount | A55 | Q (estimate; KLRD prints $97.8 million) |
| M5 | 20 mills; two school years; state fund; distribution | B1; B3 | Q |
| M6 | A mill; assessed value | E1 | D for the mill (a definition; no packet source states it). Q for assessed value |
| M7 | $75,000 exemption; replacement transfer above $42,049 | B2; B3 | Q |
| M8 | $929,200,000 approved | D1 | Q (written out from thousands) |
| M9 | 20 mills since 1998-99; two-year limit; proceeds kept by districts until 2014 | E2 | Q, from KSDE |
| M10 | Four property taxes table | B1; B5; B7; B9-B12 | Q / D |
| M11 | Galena and Burlington | C9 | Q |
| M12 | Capital outlay and bond aid percentages | B10; B11; B12 | Q. KLRD lists four bond periods; the page uses the statute's three |
| M13 | Both programs are outside the expiring act | A29; B11; B12 | D |

## Cases and timeline

| # | Claim | Packet | Status |
|---|---|---|---|
| T1 | 1937 state aid; 1966 article 6 | C4; B22 | Q |
| T2 | Caldwell; 1973 act | C2; B23 | Q (through later opinions) |
| T3 | Knowles: reversal, constitutional question not decided; 1981 ruling | C1; C3 | Q. The page gives 1975 for the first ruling, since sources differ on the day |
| T4 | Mock; task force | C3 | Q (through a later opinion) |
| T5 | 1992 act | B23; C4; C13 (p. 14) | Q |
| T6 | U.S.D. No. 229 | C4 | Q |
| T7 | Montoy I | C5 | Q |
| T8 | Montoy II and III; H.B. 2247; S.B. 3 | C6; C7; C8 | Q |
| T9 | Montoy IV: substantial compliance; 2006 act's constitutionality not decided | C8 | Q |
| T10 | 2009 to 2012 reductions | C9 | Q. Uses $4,433, which four opinions print; Gannon V prints $4,443 |
| T11 | Gannon I tests and holdings | C9; C12 | Q |
| T12 | H.B. 2506 | B26; B27; C10 | Q. Approval date from the bill page; Gannon II gives May 1 as the date it became law |
| T13 | CLASS | B28; B25; C12 | Q |
| T14 | Gannon II, III and the June 28 order; H.B. 2655; H.B. 2001 | B29; B30; C10; C11; C12; C15 | Q |
| T15 | Gannon IV | C12 | Q |
| T16 | S.B. 19; $317 million | B31; C13; C15 | Q. KLRD prints $217.0 million; the page uses the court's figure and attributes it |
| T17 | Gannon V and its four features | C13; C15; E4 | Q |
| T18 | 2018 acts; Gannon VI | B27; B32; C14; C15 | Q |
| T19 | S.B. 16; Gannon VII | A2 (e); B34; C15 | Q |
| T20 | 2024 order and mandate; dissent | C16; C17 | Q |
| T21 | S.B. 387; residential exemption | A41; B2; B37 | Q |

## What to watch

| # | Claim | Packet | Status |
|---|---|---|---|
| W1 | Expiration; S.B. 342 died in committee; no replacement enacted | A29; A42; A43; D3 | Q. "No replacement" rests on the bill search described in Part A |
| W2 | Levy names no year after 2026-27 | B1 | Q |
| W3 | Task force duty and deadline; December 11 vote | A41; A48; A49 | Q (the vote is secondary) |
| W4 | Four-year plan considered, not endorsed | A48; A49 | Q (secondary) |
| W5 | Possible suit, none filed as of August 2026 | C21; C22 | Q (secondary) |
| W6 | At-risk accountability plans, 2026-27 and 2030-31 | A38 | Q / D |

## In the packet but not on the page

- **KSDE spending by source, 2024-25 (B16).** Left off: KSDE's local figure is a residual, and NCES reports revenue by source.
- **Shanker's state share, 61.4 percent for fiscal 2023 (B15).** Replaced by the NCES shares so the page gives one set of figures. The profile is still linked in the facts box.
- **S.B. 315 (2026) and its floor amendment (A44, A45).** The record does not show whether the amendment was adopted.
- **Transportation density schedule (A11).** The statute defines density as square miles divided by transported students and gives the highest allowance to the lowest density figures. The page says only that the allowance depends on area and number of transported students.
- **Petrella v. Brownback.** Left off by owner decision.

## Quote check (2026-12-20)

- Packet: 786 quotes matched, 0 missing (`check-quotes.mjs`), including the 10 added in Part E.
- Page: `research/kansas/tools/check-page.py` compared every quotation of 8 or more characters and every figure with the packet's quotes. All quotations matched except the page's own section title. The only figures not printed in that form are amounts rounded from thousands and two decimals the opinion prints without a leading zero (.145, .193).

## Lay-reader pass (2026-12-20)

- **Accepted:** "mill" defined in the 1992 pop-up; "kept jurisdiction" explained; "supplemental general state aid" tied to "supplemental state aid"; the special education weighting rewritten; the six weightings named before they are described; the averaging and ranking rules clarified; the number of districts added; a table showing where each property tax goes.
- **Not accepted:** a longer "Reform history" section (the template keeps it short), a local share of revenue (no source used prints one), a worked dollar scale for the Montoy orders, and more diagrams.
- The pass was not rerun after the revisions.

## Browser check (2026-12-20)

Port 4324, at 1,024, 1,280 and 375 pixels. All 26 pop-ups open, and each same-year entry opens the right one. The three diagrams and seven tables render. No page overflow at phone width; three wide tables scroll inside their own box.

## Link check (2026-12-20)

71 unique URLs: 53 OK, 17 redirects that load, 0 broken, 0 timeouts, 1 blocked. The four redirects from the old kslegislature.org address were changed to kslegislature.gov. The other 13 redirect within the Legislature's site and were left as they are. All 31 statute links open the section cited.

**Blocks automated requests (HTTP 403); the owner opened it by hand and it works (2026-12-20):** https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas. This one link serves Gannon IV, V, VI and VII, the 2024 order and the mandate.

## Shared change noted while drafting

- The `atlas-kansas` entry is only in the main folder's uncommitted `launch.json`, so the preview tool could not start it from this worktree. The same command was run directly on port 4324.

## Owner review (2026-12-20)

| Note | Change |
|---|---|
| The headline text does not meet the Illinois standard | "At a glance" rewritten in the Illinois order: the law, its bill and code citation, why it is built that way, then each step. This replaces the earlier decision to lead with the year alone |
| Money section incomplete; find local and federal shares | Added NCES amounts and shares for 2023-24, from the USAFacts page the owner found and the NCES report behind it. Added local and federal paragraphs. Added the state's retirement contributions, the sixth area of state aid, which the first draft omitted. This replaces the decision to use Shanker's state share |
| Amounts in truncated millions | Budget figures are now whole dollars. The table compares two approved years, because the report prints the 2024-25 actual amounts only in thousands |

**Shared change needed:** `design-mockups/src/extract.mjs` (lines 27 and 86) ends the draft J headline at the first period followed by a space, so "K.S.A." cuts it off. Split only before a capital letter. Done 2026-12-20; it also repairs New Jersey's headline.

**Second review (2026-12-20).** NCES replaces Shanker as the source of revenue shares on every state page, because it is updated more often and reports all three sources. A per-student chart was added, in whole dollars. The owner waived a lay-reader rerun.
