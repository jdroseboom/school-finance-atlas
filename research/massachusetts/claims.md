# Massachusetts claim table

Page: `src/content/states/massachusetts.md` · Source packet: `research/massachusetts/sources.md` (615 quotes matched, 0 missing)

## Progress

- 2026-12-28: branch `massachusetts` created from `main` (7e502cb), in the main folder. Tree clean except the expected `dl/` folders. robots.txt read for each site and one page tested (table below).
- 2026-12-28: the Department of Elementary and Secondary Education (DESE) publishes its complete fiscal year (FY) 2027 formula spreadsheet with every district's inputs. `rebuild.py` rebuilds chapter 70 from sections 2 and 3 and the FY 2027 rates: the foundation budget matches in all 438 districts, the required local contribution in all 350 cities and towns that have a foundation budget, and aid everywhere but Devens ($308,558 in DESE's file, with no foundation budget). Limits of the rebuild: enrollment, wage factors, low-income groups, uniform percentages and the "minimum aid adjustment" are DESE's inputs, not rebuilt.
- 2026-12-28: all four scope questions answered. `source-researcher` started on three parts: A formula and separate aids; B taxes, other programs and history; C courts and constitution. Shared brief: `dl/BRIEF.md`. All downloads go through `dl/get.py`, which reads robots.txt, keeps each site's delay across all researchers, and never asks a site again after a refusal.
- 2026-12-28: part D (district data) made by the main session with `dl/make_d.py`. Atlas counts for FY 2027: 319 operating districts; 62 with foundation aid above last year's aid (DESE's count too), 19 of them topped up to $160 a student; in 257 the whole increase is minimum aid. Of 350 cities and towns: 87 cut to target, 152 with 1 percent added, 60 with 2 percent added; 193 at the 82.5 percent cap; the 175 percent rule raised 13.
- 2026-12-28: Brockton's carryover can be shown: its FY 2025 shortfall ($321,491,912 required, $307,566,022 actual) equals the amount by which its FY 2026 requirement ($358,646,736) exceeds aid plus required contribution ($344,720,845). The rule itself must come from part A.
- 2026-12-28: part A (formula and separate aids) reported and read by the main session: 201 quotes matched, 0 missing. Settled: Brockton's carryover rests on section 11 (a shortfall up to 5 percent of the requirement is carried into the next year; its FY 2025 shortfall was 4.3 percent). The circuit breaker's out-of-district transportation is 75 percent for FY 2027 "notwithstanding" the 2019 act's 100 percent. The FY 2027 percentages for regional (90) and homeless (56.1) transportation are from a Senate committee proposal: do not print them as current. **Access error:** the researcher made one WebFetch request to a guessed www.doe.mass.edu address, outside the shared script; it returned 404.
- Growth factor, settled 2026-12-28 after the owner asked: 194 of 350 factors exceed the 4.03 percent growth in aid. Each budget act from FY 2022 to FY 2027 says to calculate the factors as in the year before, a chain back to FY 2021, when the budget used the governor's factors (A44). State those facts; do not say what the clause in section 2 requires.
- 2026-12-28: part B (taxes, other programs, history) reported and read: 164 quotes matched. **Access error:** the researcher asked the State Library for an address that does not exist and got a 429; that host is now skipped. No official result for November 2026 Question 5; do not state one.
- 2026-12-28: part C (courts) reported and read: 105 quotes matched. Hancock and Doe were read in the court's slip opinions. McDuffy was read later the same day in the owner's Chrome (C21). Mussotte was filed in June 2019, not 2018.
- 2026-12-28: all four parts joined into `sources.md` by `dl/join.py` after every researcher had reported. Part files kept in `dl/parts/` (not in the repository).
- 2026-12-28: page drafted (`src/content/states/massachusetts.md`). Every page figure is a packet quotation, a rounding of one, or a calculation listed in `check_figures.py` (0 not found). Pop-ups open and fit at 1280 and 375 pixels.
- 2026-12-28: checks before in-review: quotes 606 matched, 0 missing; figures 0 not found; `npm run check` and the build pass; lay-reader notes applied; link check 73 of 73 open (H5006.pdf answers a normal request, not a header request); 19 pop-ups checked at 1280 and 375 pixels. The McDuffy web address was opened by the owner.
- 2026-12-28: the owner approved the page as `in-review`, confirmed that the McDuffy web address opens, and had two questions closed: the growth factor (A44) and Brockton's aid. Brockton's shortfalls were below 5 percent, so DESE's worksheet has no penalty, and its FY 2026 and FY 2027 aid are the full formula amounts (A45, D3, D6).
- 2026-12-30: open questions rechecked (packet Part Z). Question 5 result added from WBUR; the certified totals reported by secondary sites disagree, so none are given. The state's November 2026 partial motion to dismiss in Batchelor added.

## Current year

- FY 2027 (July 1, 2026 to June 30, 2027): chapter 137 of the Acts of 2026, signed July 9, 2026 (DESE page, updated July 28, 2026). Chapter 70 aid $7,658,399,506 (item 7061-0008), up $296,534,954 or 4.03 percent.
- Yearly settings in section 3 of that act: total state target local contribution 59 percent, effort reduction 100 percent, minimum aid $160 a student.
- Phase-in: DESE says FY 2027 rates are 6/6 of the gap, "the final target rates". Section 64 of chapter 137 rewrites section 4 of chapter 70 (review commission at least every 10 years); section 111 sets a first report by October 31, 2028. To confirm in the packet: what else the law says happens after FY 2027.

## Points to settle

- Three different counts, do not mix: DESE says 62 districts receive foundation aid (foundation aid above last year's aid); in 43, foundation aid is at least last year's aid plus $160 a student. The rest get their increase from minimum aid.
- Budget text and code differ on minimum aid: the code sets a floor of $30, the act sets $160 for FY 2027.
- Settled: FY 2025 net school spending is actual, not budgeted. The profile workbook's column heading and its source column ("FY25 Actual NSS") agree; only the field name says "bud". Data as of March 9, 2026. FY 2026 is budgeted. Weston and 14 other operating districts have no FY 2025 figure.
- The rate tables in section 3 of chapter 70 did not come through in the web page's text. Check the page itself or the 2019 act.

## Owner decisions

- 2026-12-28, scope 1 (formula): four steps in full (foundation budget, local contribution, chapter 70 aid, required net school spending), with the rate table folded. The 2019 act's phase-in gets one paragraph, a folded table by year, and what the law says comes next. Circuit breaker, charter reimbursement, rural aid and transportation in a table.
- 2026-12-28, scope 2 (other topics): all short, with folds, including Proposition 2 1/2, as on the Wisconsin page. (The recommendation was a full subsection on Proposition 2 1/2.)
- 2026-12-28, scope 3 (districts): Brockton (worked in full), Boston, Wellesley, Abington, Mohawk Trail, Hoosac Valley (Adams and Cheshire).
- 2026-12-28, scope 4 (cases): no case subsection. Pop-ups, timeline and a short table in "Key cases" of what McDuffy and Hancock each decided and ordered, separating a majority from a plurality or single justice. Key cases to be proposed after the packet is checked.
- 2026-12-28, key cases: three pop-ups: McDuffy (1993), Hancock (2005), Doe No. 1 (2018). Timeline only, from labeled secondary sources: Anderson v. Attorney General (2018) and Mussotte v. Peyser (filed 2019, dropped 2020). Batchelor (filed May 2026) under "What to watch".
- 2026-12-28: the owner allowed one page of static.case.law, the McDuffy opinion, to be read in their Chrome and its passages saved for quote checks (`source-text/c-mcduffy.txt`, packet C21). No script requests and no other pages from that site.

## Sites tested 2026-12-28

| Site | Result | Use |
|---|---|---|
| malegislature.gov | Open. robots.txt bars nothing, no delay | General Laws, session laws, budgets |
| www.doe.mass.edu | Open. **Crawl-delay 15 seconds: one request at a time.** Bars `/pdf`, `/img`, `/images`, `/mcas/search`, `/mcas/question.asp`, `/infoservices/research`, `/candi/mcu*`, `/cms/`, `?printscreen=`. Finance downloads are allowed | Chapter 70, spending, charter, circuit breaker, rural aid |
| www.mass.gov | Open. Bars `/media/*`, `/node/*`, `/taxonomy/term/*`, `/search/`, `/doc/courts-dwnld-*`, `/admin/`, `?auHash=`. Other `/doc/<name>/download` links are allowed; check each one | Department of Revenue, courts |
| www.massschoolbuildings.org | Open. Bars `/wp-admin/` only | School Building Authority |
| budget.digital.mass.gov | **Refused (403)** at robots.txt; not tried again | None. The budget is on malegislature.gov |
| static.case.law | robots.txt disallows all agents | No scripts. One page (McDuffy) read in the owner's Chrome with permission |
| nces.ed.gov, usafacts.org, www.schoolfinancedata.org, mtrs.state.ma.us, dlsgateway.dor.state.ma.us, www.ca1.uscourts.gov, www.supremecourt.gov | Open | Revenue shares, profile, pensions, override votes, federal rulings |
| archives.lib.state.ma.us | 429 after a bad address; not tried again | None |
| www.sec.state.ma.us | robots.txt answered with a script page; not used | Owner by hand: Question 5 result |

## Claim table (draft of 2026-12-28)

Status: Q = in a quoted passage; C = calculated by the Atlas (`rebuild.py`, `dl/make_d.py` or `check_figures.py`); I = inference, with its basis.

| Page part | Claims | Packet | Status |
|---|---|---|---|
| At a glance | Law, purpose, steps, minimum increase, rulings | A1, A2, A10, C9, C21, B51 | Q |
| Statewide table; six districts | Budgets, contributions, aid, shares | D1 to D3 | Q; shares C |
| Rebuild | 438 budgets, 350 contributions, aid except Devens | `rebuild.py` | C |
| Step 1 | Categories, count date, assumed special education, low-income groups, wage factor, index | A1, A3, A10, A21, A22, D1 | Q; Brockton's products C |
| Low-income group cut-offs | 12 groups | A13 (table 2) | Q |
| 2019 act by year | Fractions, inflation, minimum aid, aid enacted | A13, A15 to A21 | Q |
| "No end date" in the rates | Search of chapter 70, the 2019 act and the 2026 act | A1, A3, A12, A13 | I |
| Step 2 | Yield, 59 and 82.5 percent, path, 175 percent rule, appeals | A1, A6, A10, A22, D2 | Q; 87, 51, 152 and 60 are C |
| Growth factor clause | Text, 4.03, 5.83 and 4.73 percent, chain of budget acts | A1, A10, A21, A22, A44, D2 | Q; 194 of 350 is C; no reading of the clause is given |
| Step 3 | Greater of two amounts, base aid, minimum aid, priority | A1, A7, A10, D3, D6 | Q; guaranteed amounts, 257 and 65 percent C |
| Step 4 | Definition, exclusions, shortfall rule, consequences | A1, A8, A24 to A27, D5 | Q; percentages, 304 districts and median C |
| Brockton carried forward | FY 2024 and FY 2025 shortfalls equal the next year's extra requirement | A8, A27, D5, D6 | C |
| One more dollar of aid | Aid is not a term in the contribution; foundation aid falls as the contribution rises; no rule to add to spending above the minimum | A1, A5 | I, from the definitions and section 6 |
| Separate aids | Amounts and rules | A11, A31 to A40, B34 | Q |
| Regional districts | Division, votes, two methods | A5, A29, A30, D4 | Q; shares C |
| Charter and choice | Tuition, deduction, caps, reimbursement | A40, B9 to B14 | Q |
| Vocational, collaboratives, receivers | Rules, rates, districts | B24 to B30, B35 to B37 | Q |
| NCES shares | Tables 1, 2, 4 | A41 | Q; shares and per student C |
| Proposition 2 1/2 | Limits, votes, Abington | B4 to B7 | Q |
| State sources, buildings, pensions | Tax, grants, contributions | B15 to B22, B31, B33, C1, C5 | Q |
| Cases | Votes, holdings, orders | C6, C9, C10, C21 | Q |
| Anderson, Mussotte | Holdings and dates | C11, C12, C18 | Q, secondary |
| What to watch | Commission, study, budget date, enrollment, suit, Question 5 | A12, A21, A23, B60 to B63, C14, C15 | Q |

## Where the template fits poorly

- `enacting_statute.url`: the 1993 act is not on malegislature.gov. The link goes to the current code section.
- The formula sets one amount for a city or town (contribution) and another for a district (aid). The template speaks of "districts", so Step 2 needs its own table of cities and towns.
- `key_cases` has no field for a ruling whose reasons had no majority (Hancock). The table in "Key cases" carries it.
- The state label on the site's small map covers most of Massachusetts.
