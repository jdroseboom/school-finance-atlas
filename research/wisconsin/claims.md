# Wisconsin claim table

Page: `src/content/states/wisconsin.md` (in-review) · Source packet: `research/wisconsin/sources.md`

## Progress

- 2026-12-28: branch `wisconsin` created from `main` (0586c77), in the main folder. Tree clean except the expected `dl/` folders. robots.txt read in full for each site, and official sites tested (table below).
- 2026-12-28: the Department of Public Instruction (DPI) publishes both of its worksheets with every district's inputs as open files. `rebuild.py` rebuilds 2026-27 equalization aid from sections 121.07 and 121.08 and matches DPI's October 15, 2026 amount in all 421 districts (within $1, once each tax rate is rounded to 8 decimals as DPI does). `check_rl.py` rebuilds the revenue limit: the maximum per member matches in all 421; the limit before exemptions matches in 410. In the other 11 the 2026 student count differs between DPI's worksheet (November 25) and its survey (November 16).
- 2026-12-28: all four scope questions answered. `source-researcher` started on three parts: A formula, revenue limit and separate aids; B taxes, choice, charter, history and other money; C courts. Shared brief: `dl/BRIEF.md`. Part D (district data) is made by the main session.
- 2026-12-28: part D (district data) written by `dl/make_d.py` as `part-d.md`: 92 quotes matched, 0 missing. To settle from the other parts: Milwaukee's membership uses the highest of the September, January and May counts (section 121.05 (2)); its September 2026 count in DPI's worksheet is 58,314, 9.8 percent below 2025 (64,654), against a 2.8 percent fall statewide. Do not state a cause without a source.
- Statewide from the same files (2026-27; sums by the Atlas): 54 of 421 districts get no equalization aid; in 128, negative tertiary aid cuts positive secondary aid, and 15 of those are at the primary floor; 90 qualify for special adjustment aid (98 for that or integration aid); 179 have nonrecurring and 18 recurring referendum amounts.
- 2026-12-28: part C (courts) reported and read in full by the main session: 95 quotes matched, 0 missing. Points to keep: *Vincent*'s standard and its result had different four-vote majorities, with only Crooks in both; *Kukor*'s lead opinion was a plurality, and local control did not have a majority; *Buse* struck only negative aid. **Beloit is a plaintiff** in the pending funding suit (*Wisconsin PTA v. Wisconsin State Assembly*, Eau Claire County, 2026CV000103): say so on the page. A November 2026 amendment bars partial vetoes that create or increase a tax or fee; no source says it changes the $325.
- 2026-12-28: part A (formula, limits, separate aids) reported and read in full by the main session: 180 quotes matched, 0 missing. Settled: sparsity 2026-27 is $29,730,000 (statute and DPI's October 2026 eligibility file agree; DPI's web page is out of date). DPI's revenue limit page still says the yearly increase is $0; the statute controls. Special education rates are actual or interim (38.39 percent final for 2025-26, 39.00 percent interim for 2026-27), below the budget's estimates of 42 and 45. Do not state a dollar figure for the ceiling after a failed referendum: statute and Legislative Fiscal Bureau (LFB) wording differ.
- 2026-12-28: part B (taxes, choice, charter, history) reported and read in full by the main session: 178 quotes matched, 0 missing. **Access error:** one batched script asked www.madison.k12.wi.us and www.waterforduhs.k12.wi.us a second time after a 403; nothing was obtained. Do not request them again.
- 2026-12-28: all four parts joined into `sources.md` after every researcher had reported: 566 matched, 0 missing. Part files kept in `dl/parts/` (not in the repository).
- Points settled: do not say the Milwaukee voucher reduction was repealed. Section 121.08 (4)(b) 2. still takes 6.6 percent ($23,201,817), and the City of Milwaukee pays the same amount to the district, so the net is zero (D1).
- Not confirmed: the election dates and results behind Butternut's $500,000 and Waterford Graded's $3,000,000. State the amounts only, unless the owner opens the Department of Public Instruction's referendum report: https://sfs.dpi.wi.gov/wisfpr/SchoolDistrictReferendaReport?moduleId=11
- Owner by hand (WCCA, the circuit court docket site): the order on dismissal in 2026CV000103; the Stueland v. Cullen order; the official vote on the November 2026 amendment (elections.wi.gov answered 403).

- 2026-12-28: the Department of Public Instruction's referendum report (sfs.dpi.wi.gov) also refused the owner's own browser ("access forbidden"). Not to be tried another way. The dates and results stay in the page's open questions.
- 2026-12-28: part E (extra passages) added to the packet by `dl/add_e.py`. Page drafted. `check_figures.py` traces every page figure that is not quoted word for word to a rounding or a listed calculation.
- **Draft J, note from the owner (Colorado session):** `main` has a newer Colorado paragraph (3618ace). Save the state pages for draft J only after Wisconsin is merged into `main`, as `docs/draft-j.md` says. Saving them earlier, from this branch, would put the old Colorado paragraph back in the review copy.

- 2026-12-28: lay-reader notes applied: Beloit now carries from aid to limit to tax in shown sums; a paragraph says what one more dollar of general aid does; fold titles and table headings reworded. Quote and figure checks rerun after the edits.

- 2026-12-28: link-checker: 86 of 86 requested links answered 200; the five Harvard Caselaw Access Project links were not requested (standing rule). Its one flag, a wrong title in the metadata of LFB Paper 30's file, was checked against the saved text: it is Paper 30.
- 2026-12-28: the owner approved in-review. Committed and merged into `main` with the owner's yes. Draft J built from `main` after the merge, with every state page saved again; Colorado's new paragraph is in it. The push needs its own yes.
- 2026-12-30: open questions rechecked (packet Part Z). The elections commission's canvass confirms the partial veto amendment; it gives no vote totals. elections.wi.gov answered this time. **Access error:** the main session asked www.madison.k12.wi.us once, against the note above, and www.waterford.k12.wi.us once; both answered 403 and nothing was obtained.

## Current year

- 2026-27 is year two of the 2025-27 budget. Aid: October 15, 2026 certification. Revenue limits: worksheet data as of November 25, 2026. To confirm in the packet: 2025 Wisconsin Act 15, later 2025 acts (the statutes run through Act 247), and a May 2026 special session bill (Assembly Bill 1) listed by the Legislative Fiscal Bureau.
- Statutes: chapter 121 as updated through 2025 Act 247, published December 4, 2026. The $325 yearly increase is printed as "2023-2425" (partial veto text).

## Owner decisions

- 2026-12-28, scope 1 (formula): equalization aid first, then the revenue limit, then how the two combine to set the tax, all three in full. Per pupil aid, special education, sparsity and other separate aids in a table with folds. (The recommendation was to start with the revenue limit; the owner chose aid first. So "At a glance" must say early that more aid can lower the tax and not raise spending.)
- 2026-12-28, scope 2 (other topics): all short, with folds: school property tax and the two state credits, choice programs, charter schools, referendums and debt, retirement, CESAs. Each passage states the effect on aid and levy.
- 2026-12-28, scope 3 (districts): Beloit (worked in full), Milwaukee, Madison Metropolitan, Gibraltar Area, Butternut, Waterford UHS and Waterford Graded J1.
- 2026-12-28, scope 4 (cases): no case subsection. Pop-ups, timeline and a short table in "Key cases" of what each school finance ruling decided. The $325 veto case in a sentence or two at the revenue limit. A 2026 funding suit, if found, under "What to watch".
- 2026-12-28, key cases: five pop-ups: Buse (1976), Kukor (1989), Jackson (1998), Vincent (2000), LeMieux (2025). Davis (1992) on the timeline only. Left off: the 2025 literacy veto case, Underwood v. Vos, Stueland v. Cullen. The pending Wisconsin PTA suit under "What to watch".
- 2026-12-28: the owner will open the Department of Public Instruction's referendum report by hand (not read in Chrome). Until then the page gives referendum amounts, not dates.

## Sites tested 2026-12-28

| Site | Result | Use |
|---|---|---|
| docs.legis.wisconsin.gov | Open. robots.txt bars `/frame`, `/scroll/`, `/feed/`, `/doc/feed/`, `/breadcrumbs/`, `/preferences`, `/search` and one Legislative Reference Bureau file. No delay | Statutes, acts, Legislative Fiscal Bureau papers |
| legis.wisconsin.gov | No robots.txt (404) | As needed |
| dpi.wi.gov | Open. robots.txt bars `/search`, `/admin/`, `/user/...`, `/media/oembed`, `/core/`, `/profiles/`. Data files at `/media/<number>/download` are allowed. No delay | Aid, revenue limits, choice, categorical aid |
| sfs.dpi.wi.gov, apps2.dpi.wi.gov, apps4.dpi.wi.gov | **Refused (403)** at robots.txt; not tried again. Hold the referendum report, tax levy and mill rate reports, and student count reports | None. Owner by hand if needed |
| www.wicourts.gov | Open. No robots.txt (404) | Opinions |
| www.revenue.wi.gov | Open. robots.txt bars `/_layouts/`, `/_vti_bin/`, `/_catalogs/` | Property values, tax credits |
| doa.wi.gov | Open. Same three paths barred | Budget |
| etf.wi.gov | robots.txt disallows Claude and other AI agents by name | None. Use section 40.05 and Legislative Fiscal Bureau paper 87 for the retirement system |
| elections.wi.gov, bcpl.wisconsin.gov, www.swib.state.wi.us, nces.ed.gov, www.schoolfinancedata.org | robots.txt allows ordinary pages | As needed |
| doj.state.wi.us | Certificate error; not used | None |
| static.case.law | Only under the owner's standing rule in `CLAUDE.md` | Older opinions |

## Claim table (draft of 2026-12-28)

Status: Q = quoted in the packet. C = calculated by the Atlas from quoted numbers (`check_figures.py`, `rebuild.py`). I = inference, stated as such or reworded.

| Page part | Claims | Packet | Status |
|---|---|---|---|
| At a glance | Law, principle, limit, rulings | A3, A6, A12, B53, B57, B60, C1 to C3 | Q |
| Statewide table | Appropriation; limits, aid and tax | A5, D10 | Q; sums C |
| Seven districts | Students, value and cost for each student | D1 | C; Gibraltar's value is the highest of 368 all-grade districts, C |
| Step 1 rules | Three levels, guarantees, negative aid, primary floor, special adjustment | A1 to A8, E1, E8 | Q |
| Beloit, Step 1 | Every line | D1 | Q; percentages C |
| 128, 54 | Districts with secondary aid reduced; no equalization aid | D1, `rebuild.py` | C |
| Guarantees by year | Six years | D4 | Q |
| Step 2 rules | Limit, $325, low revenue ceiling, referendums, exemptions, penalty | A11 to A20, B36, E1, E5 | Q |
| Beloit, Step 2 | Worksheet and survey lines | D2, D3 | Q |
| $11,361.57 to $41,023.50; none under $11,000 | Range of limits before exemptions | D3, `rebuild.py list` | C |
| Referendum amounts and counts | By year; 179 and 18 districts | D10, B39, B40 | Q; counts C |
| Step 3 and Step 4 | Changes, shares, rates | D2, D3 | C |
| What ends with the budget | Almost none; mental health money | A5, A12, A26, A37 | Q; "almost none" is the result of the search in the packet's part A |
| Separate aids | Amounts, rules, rates | A25 to A37, D9 | Q |
| Choice, charter, open enrollment | Payments, who pays, counts, deductions | B18 to B35, D6 to D8, E2, E3, E6, E7 | Q; Beloit's remainder C |
| Buildings, retirement, CESAs | Debt limit, half shares, no state aid | B37, B45 to B52, E4 | Q; "no separate allowance" I, from the list of exemptions in s. 121.91 (4) |
| NCES shares | Tables 1, 2, 4 | B68 | Q; shares and per student C |
| State support measure | 66.43 and 64.5 percent | A10, A24, B14, E4 | Q |
| Credits | Amounts, how divided | B11 to B13 | Q |
| Cases | Holdings, votes, orders | C1 to C6 | Q; vote counts from the opinions' join statements |
| What to watch | Suit, 2027-29 request, amendment, falling enrollment | A39 to A44, C8, C13 to C16, D10 | Q; the ruling is from secondary sources |

## Where the template fits poorly

- "How the formula works" has to hold two laws: the aid formula and the revenue limit. Neither alone sets a district's money.
- The template has no place for "what a change in aid does to the tax", which is the main point in Wisconsin. It is in "At a glance" and Step 3.
- Private school payments taken from a district's aid belong to the formula, not to a side topic, because they change both the aid and the tax.
- The facts box has one "formula type" and calls both laws enacting statutes.
