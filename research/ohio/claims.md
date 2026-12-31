# Ohio claim table

Page: `src/content/states/ohio.md` (not started) · Source packet: `research/ohio/sources.md`

## Progress

- 2026-12-26: branch `ohio` created from `main` (90d66f1), in the main folder. Official sites tested. Scope questions answered.
- 2026-12-26: district payment file for December 18, 2026 and the FY 2026 district profile saved to `research/ohio/dl/`; both opened with plain requests, so no reports need opening by hand.
- 2026-12-26: `source-researcher` could not load, because the session started outside this folder. General agents on the same model followed its instruction file.
- 2026-12-26: part A (formula) finished and read by the main session: 169 quotes, 0 missing. `rebuild-check.py` rebuilds the December 18, 2026 payment from the statute: 597 of 609 districts match on total formula funding within $1.
- 2026-12-26: checked the bill records for acts that changed the funding law after H.B. 96. Found H.B. 309, 434 and 479 and S.B. 19 (in force), S.B. 328 and H.B. 125 (signed, effective March 16, 2027), and H.B. 413 and S.B. 113 (sent to the governor December 21, 2026; no signature recorded). The service limited requests partway; the rest of the check runs slowly.
- 2026-12-26: part C (courts) finished and read by the main session: 138 quotes, 0 missing; DeRolph IV read again directly. The voucher appeal is Supreme Court No. 2026-1631; no ruling on jurisdiction or stay in the court's announcements through December 24, 2026. The owner is to check the docket by hand (list in part C, C17).
- 2026-12-26: part B (revenue, property tax, side topics) finished and read by the main session. Parts A to D joined into `sources.md`: 477 quotes, 0 missing. Part D holds the main session's additions and controls where parts differ.
- 2026-12-26: part B's researcher sent a county election board's site one more request, with a changed address and agent name, after it had refused the first. That breaks the blocked-site rule. It stopped there, and nothing from that site was obtained or used.
- 2026-12-26: the fiscal year 2023 phase-in for disadvantaged pupil aid was 33.33 percent, not H.B. 110's 14 percent: H.B. 45 (134th General Assembly, signed January 6, 2023) changed it.
- 2026-12-27: finer rules folded on branch `ohio-fold` (owner: "Fold Ohio next"; show before committing). About 5,000 words show, down from 8,938. Old and new text compared: no rule, figure or link dropped. The district chart now comes before its table. A shorter six-district funding table shows, with every line in a fold-out. Figure and content checks pass; a lay-reader read the page with the fold-outs closed, and the notes were applied.
- 2026-12-30: rechecked before publication. S.B. 113 was vetoed December 29, 2026 (Statehouse News Bureau, secondary); page updated. No signature found on H.B. 413. No ruling found on jurisdiction in No. 2026-1631.

## Acts that change H.B. 96's school funding law

| Act | Effective | What it changes here |
|---|---|---|
| H.B. 434 | November 25, 2025 | Section 265.215: a disadvantaged count may not exceed enrolled ADM; new definition of a newly opened community school. Section 265.10: adds $2,000,000 a year to item 200448 (Teach For America). Foundation items unchanged |
| H.B. 129, 186, 335 | March 20, 2026 | Property tax (part B) |
| H.B. 309 | March 20, 2026 | R.C. 3317.01: exception to the 20-mill condition for state aid; county budget commissions |
| S.B. 450 | June 15, 2026 | R.C. 3318.042, 3318.33, 3318.49; capital appropriations |
| H.B. 479 | September 23, 2026 | R.C. 319.301 and 5705.316 again; R.C. 3318.36: how a district's share of a building project is set |
| S.B. 19 | September 23, 2026 | R.C. 3317.25 (one more use of disadvantaged pupil aid), 3317.28 |
| H.B. 455 | October 9, 2026 | R.C. 3317.02, 3317.023, 3317.03, 3317.18, 3317.25; no amounts |
| H.B. 125, S.B. 328 | March 16, 2027 | R.C. 3310.41 and following; 3317.014 |
| H.B. 413 (pending) | Not signed as of December 26, 2026 | R.C. 319.301, 5705.316 (becomes 319.305), 3317.022; lottery item 200631 raised from $125,000,000 to $142,000,000 for FY 2027 |
| S.B. 113 (pending) | Not signed as of December 26, 2026 | R.C. 3317.0215; Section 265.210 service center earmark |

## Owner decisions

1. **Place (2026-12-26):** Ohio is the twelfth state, outside the pilot, on the standard template and workflow.
2. **Length (2026-12-26):** do not leave out steps or exceptions to save space.
3. **Approval points (2026-12-26):** scope answers; any shared code change; key cases, after the packet is checked; the page, before in-review. Commit, merge and push each need their own yes. Never set `published` or fill in `reviewed_by`.
4. **Draft J (2026-12-26):** build once, after in-review and the merge are approved, on `main`.
5. **Formula (2026-12-26):** in full: enrolled ADM (pupil counts), base cost, local capacity and state share, targeted assistance, special education, disadvantaged pupil impact aid, guarantees and supplements. In a table: English learner, gifted, career-technical, transportation and smaller grants.
6. **Side topics (2026-12-26):** full subsections on vouchers (EdChoice) and community schools; short passages on joint vocational districts, educational service centers, school district income tax and buildings.
7. **Property tax (2026-12-26):** a full subsection under "Where the money comes from": inside and outside millage, tax reduction factors, the 20-mill floor, a table of levy types, and what each 2025 act changed. It opens by saying how the formula and local taxes connect.
8. **Worked examples (2026-12-26):** six districts: Steubenville City, Olentangy Local, Vinton County Local, Lancaster City, Columbus City and Cleveland Municipal.
9. **Key cases (2026-12-26):** six pop-ups: Walter (1979), DeRolph I (1997), Simmons-Harris v. Goff (1999), DeRolph IV with Lewis in its detail (2002), Congress of Parents (2006), Columbus v. State (2026). Every other case is on the timeline only.

## Site test (2026-12-26, plain requests)

| Site | Result | Use |
|---|---|---|
| search-prod.lis.state.oh.us | Opens; robots.txt allows all (owner's test, robots.txt rechecked) | Enrolled acts, bill records |
| www.lsc.ohio.gov, education.ohio.gov | Open (owner's test); no robots.txt file | Greenbook, comparison document, bill analyses; payment report guides |
| www.supremecourt.ohio.gov | Opens; robots.txt disallows /cms/ and /Content/ODCMB/ | Opinions of all Ohio appellate courts |
| www.supremecourt.ohio.gov/clerk/ecms/ (docket) | Opens, but the page is drawn by a script, so a plain request returns no docket entries | Docket may need checking by hand |
| static.case.law (`ohio-st-3d`, `ohio-st-2d`, `ohio-app-3d`) | Opens (owner's test) | HCAP opinions |
| reports.education.ohio.gov | Opens, but script-driven; it has a "finance/foundation-payment-report" page that a plain request returns empty | Not needed: education.ohio.gov posts the same district payment data as Excel files ("Districts Payment Reports in Excel"), which open with a plain request |
| archives.obm.ohio.gov | Opens | Older budget documents |
| www.registerofohio.state.oh.us | Opens | Rules |
| www.ohiolottery.com, www.tos.ohio.gov, www.ohioattorneygeneral.gov | Open | As needed |
| www.tenthdistrictcourt.org | Opens | As needed |
| fcdcfcjs.co.franklin.oh.us (Franklin County court records) | Opens on a terms-of-use page that must be accepted first; it bars bulk collection | Not searched; check by hand |
| www.census.gov, www.supremecourt.gov | Open | As needed |
| oasbo-ohio.org | Opens | Secondary |
| codes.ohio.gov | robots.txt disallows everything (owner's test) | Treated as blocked; link only |
| www.legislature.ohio.gov, www.ohiosos.gov | 403 (owner's test) | Blocked |
| www.ohiohouse.gov, www.ohiosenate.gov | 403 | Blocked |
| tax.ohio.gov, obm.ohio.gov, ofcc.ohio.gov | 404 (owner's test) | Treated as blocked |
| budget.ohio.gov (redirects to obm.ohio.gov), governor.ohio.gov, data.ohio.gov, sboe.ohio.gov | 404 | Treated as blocked |
| ohioauditor.gov | No answer (owner's test) | Not available |
| www.osba-ohio.org | Certificate error | Not used |

## Claim table (2026-12-26)

Packet ids refer to `sources.md`. "Calc" means the Atlas computed it; the method is stated.

| Page section | Claims | Support |
|---|---|---|
| Steps 1-3 | Counts, base cost components, 2022 inputs, local capacity, 10 percent minimum | Part A (R.C. 3317.02, .03, .011, .017, .018); department guide; FY27 payment file |
| Step 3 districts | Six districts' measures; 142 at the minimum; rebuild within $1 in 597 of 609 | Payment file rows; `rebuild-check.py` |
| Step 4 | Targeted assistance, special education, DPIA, other aid | Part A; D1 (H.B. 434), D2 (S.B. 19). Calc: added cost = multiple x $8,241.61; DPIA per student = DPIA / count (Cleveland $1,319.00, Olentangy $15.52) |
| Step 5 | Phase-in by act, guarantees, supplements, totals | Part A; Part B acts; D3 (H.B. 45). Calc: statewide sums of payment file |
| Scholarships, community schools | Eligibility, amounts, FY 2026 counts | Part B; D8, D9, D16; payment file for community schools (calc: sums) |
| Joint vocational, service centers | Structure, FY 2026 totals | Part B; D17 |
| Revenue shares | NCES FY 2024 | Part B. Calc: shares; they add to 100.1 |
| State money | Five items, set-asides, lottery | Part B; D15. Calc: $11,862,022,576; $336,804,379; $155,100,000 |
| Property taxes | Limits, factors, floor, levy types, 2025-26 acts | Part B; D4-D7, D10-D11, D18-D20; District Profile Report rows |
| Cases and timeline | Holdings, votes, quotes | Part C; D12, D21-D24 |
| What to watch | Appeal, budget, H.B. 413, S.B. 113, H.B. 125, S.B. 328, petition | Part B, Part C, D26; bill records read 2026-12-26 |

## Checks (2026-12-26)

- `check-quotes.mjs`: 510 matched, 0 missing.
- `check-page.py`: 1 unmatched quote, which is the page's own gloss ("the department ... R.C."), not a source quote. 299 figures sit outside quoted lines. All trace to packet tables, the six districts' payment or profile rows, or the calculations above, by script.
- `npm run check`: passed.
- lay-reader: 20 notes, applied (defined wealth index, median income ratio, effective rate, the two totals; moved Olentangy's explanation above the chart).
- link-checker: 63 links requested, all 200, no redirects. 38 codes.ohio.gov links not requested: check by hand.
- Browser: desktop (1024) and phone (375). All 20 pop-ups open and each case year opens its case. No page overflow. Wide tables scroll inside their frame. "OH" label sits inside the state at both widths on the site's own map.
- Bill sweep of 136th G.A. records: finished 2026-12-27. 1,544 records read, 0 failed, 185 enrolled acts. No act beyond those already in the packet changes the page. H.B. 258 (sent for signature, no signature recorded) amends 5705.21 and 5705.32 for association libraries only; H.B. 176 amends 5705.29 for data centers. No page change.

## Where the template fits poorly

- One `enacting_statute` field. Ohio's formula comes from one act (H.B. 110) and its amounts from another (H.B. 96); the citation field carries both.
- One case per year on the timeline. Zelman (June 2002) and the 1997-1998 legislation use a text year.
- "How the formula works" has no place for aid outside the district formula. Vouchers, community schools, joint vocational districts and service centers sit there as subsections.
- "Where the money comes from" carries a long property tax law section with two wide tables. They scroll sideways on a phone.
- `funding_effect` takes no links, so sources sit in `detail`.

## Page status

- 2026-12-27: owner approved in-review ("Set in-review"). `reviewed_by` left empty. Commit, merge, Draft J, STATUS.md and push each still need their own yes.
- 2026-12-27: owner asked for every acronym to be spelled out at first use, project-wide. Ohio revised: step diagram, facts box, tables and pop-ups. Rule added to CLAUDE.md. Other pages scanned, not changed.
- 2026-12-27: owner asked for formal source labels (agency and date). Ohio labels changed to "ODEW, December 2026" and similar. Rule added to CLAUDE.md.
