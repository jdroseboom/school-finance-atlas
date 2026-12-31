# Montana claim table

Page: `src/content/states/montana.md` (in-review) · Source packet: `research/montana/sources.md`

## Progress

- 2026-12-27: branch `montana` created from `main` (b7260fb), in the main folder. Official sites tested.
- 2026-12-27: saved to `research/montana/dl/`: the Office of Public Instruction (OPI) FY 2027 adopted budgets for all districts (data of October 6, 2026), the FY 2027 county mills file, the FY 2027 preliminary budget data sheets, the FY 2027 general fund worksheets (March 2026) and the FY 2026 school finance overview (December 2025). Text of the three PDFs is in `source-text/`.
- 2026-12-27: scope questions answered by the owner (decisions 6 to 9).
- 2026-12-27: act texts open through the bill site's own document service (bearbeta.legmt.gov; robots.txt allows all, with a 10-second delay). The enrolled 2025 acts are being saved to `dl/` and `source-text/`. Their extracted text runs struck and inserted words together, so quote current law from the Montana Code Annotated.
- 2026-12-27: `source-researcher` started on three parts: A formula, B revenue and legislation, C courts.
- 2026-12-27: `rebuild-check.py` rebuilds the FY 2027 adopted budgets from the statute, within $1: direct state aid in 380 of 387 districts, BASE budget in 382, maximum budget in 380. All seven example districts match to the cent. Inputs taken from the state, not rebuilt: student counts, the five payments' amounts, special education payments, and the data sheets' special education percentage and housing-cost increase.
- 2026-12-27: the countywide BASE levies match the state's county file within half a mill in 49 of 56 counties (elementary) and 48 of 56 (high school), using the final tax base ratios, 48.03 and 85.82 (OPI, April 30, 2026; packet A49). The March 2026 data sheets print preliminary ratios of 44.97 and 80.37; do not use those.
- 2026-12-27: part A (formula) finished: 182 quotes matched, 0 missing. Main session corrected one reported conflict: OPI pays data for achievement at the statutory $25.02; only the report's heading shows the old $23.58.
- 2026-12-27: part C (courts) finished and read by the main session: 107 quotes matched, 0 missing. Part D adds the courts' own orders on education savings accounts, the December 1, 2026 ruling upholding S.B. 542 (news report; order not obtained) and the status of the choice school suit.
- 2026-12-27, site-rule errors: researcher C fetched three Daily Montanan articles before checking robots.txt, which disallows Claude, then deleted them. The main session saved a Missoula Current reprint of a Daily Montanan article and deleted it too. Nothing from that outlet is used. Researcher C also sent two requests to assets.aclu.org without its 10-second delay.
- 2026-12-27: researcher C downloaded the Harvard Caselaw Access Project's volume files for 158 to 389 Montana Reports, to search them. They are outside the repository.
- 2026-12-27: part B (revenue, legislation, other funds, choice, commission) finished and read by the main session. Parts A to D joined into `sources.md`: 533 quotes matched, 0 missing. Key cases put to the owner.
- 2026-12-27: six key cases chosen (decision 10). Page drafted. Packet gained D12 to D15 (four short passages); 545 quotes matched, 0 missing. Lay-reader notes applied. Page read in a browser at desktop and phone width.
- **Check by hand (owner):** the final approval of the Indian education settlement (Cascade County, DDV-21-0398, hearing December 14, 2026); the S.B. 542 order (Gallatin County, December 1, 2026) and any appeal; any decision in DA 26-0179.
- 2026-12-27: finer rules folded on branch `fold-long-pages`: about 4,900 of 8,100 words show, in 22 fold-outs; nothing cut. Lay-reader notes applied; figures checked against the packet before and after. Merged to `main` (8cf7f36) and refreshed in draft J, where every fold-out and pop-up button works at desktop and phone width.
- 2026-12-30: open questions rechecked (packet Part Z). Final approval of the Indian education settlement, the S.B. 542 appeal (DA 26-0856) and the commission's final report added.

## Owner decisions

1. **Place (2026-12-27):** Montana is the thirteenth state, outside the pilot, on the standard template and workflow.
2. **Length (2026-12-27):** do not leave out steps or exceptions to save space.
3. **Approval points (2026-12-27):** scope answers; any shared code change; key cases, after the packet is checked; the page, before in-review. Commit, merge and push each need their own yes. Never set `published` or fill in `reviewed_by`.
4. **Draft J (2026-12-27):** build once, after in-review and the merge are approved, on `main`.
5. **Pending bills (2026-12-27):** only under "What to watch". Record which session's law each figure comes from.
6. **Formula (2026-12-27):** in full: average number belonging (ANB), basic and per-ANB entitlements, BASE and maximum budgets, quality educator payment with the 2025 teacher pay incentive, special education, direct state aid and guaranteed tax base aid, voted levies, Indian education for all and the American Indian achievement gap payment. In a table: at-risk, data for achievement, future ready.
7. **Other funds (2026-12-27):** a subsection on retirement. Transportation, buildings, debt service, technology, tuition and adult education in a table showing who pays and whether voters approve.
8. **Side topics (2026-12-27):** a full subsection on property tax (the 95 mills, the 2023 county dispute, the 2025 rate changes, the countywide BASE levy). Short passages on charter schools, community choice schools, the tax credit and education savings accounts.
9. **Worked examples (2026-12-27):** Grant Elementary; Billings Elementary and Billings High School; Browning Elementary and Browning High School; Malta K-12; Ennis K-12.
10. **Key cases (2026-12-27):** six pop-ups: Helena (1989), Columbia Falls (2005), Montana Association of Counties (2023), Espinoza (Montana 2018 and U.S. 2020 together), education savings accounts (2025, on appeal), Felchle on community choice schools (2023, pending). Every other case, including Woodahl v. Straub and the Indian education settlement, is on the timeline only.
11. **In-review (2026-12-27):** approved by the owner, who will check some of the hand-check items. Template issues to be discussed before any shared code changes. Commit and merge approved later the same day; push not yet approved.
12. **Template fixes (2026-12-27):** approved now, in the Montana text only: the state's share of each county mill, the combined elementary and high school levies, and a note on very small districts. The shared code changes (a timeline entry that names its case, an opt-in fixed first column, a county color) wait for their own branch after the Montana merge. That branch compares a build of every page before and after, and adds that check to `docs/state-workflow.md`.

13. **Shared code (2026-12-27):** the owner approved the three changes on the branch `template-fixes`. On this page, the Felchle timeline entry now opens the case itself, the seven-district table keeps its first column in view, and the county levy has its own chart color. A comparison of all 20 pages showed no change on any other page.

## Found while testing sites (to verify in the packet)

- MCA 20-9-362, enacted by Ch. 424, L. 2025, replaces the district levy that completes the BASE budget with one countywide elementary levy and one countywide high school levy. Guaranteed tax base aid now goes to the county. In OPI's FY 2027 file the district BASE levy columns are zero, and the county file shows the new mills. This is H.B. 156 (2025), effective July 1, 2026, for fiscal years from that date. The owner's lead list did not include this.
- The mills in current law are 33 (20-9-331), 22 (20-9-333) and 40 (20-9-360), which add to 95. All three sections were amended by Ch. 658, L. 2025, which is H.B. 483.
- 20-9-336 now adjusts guaranteed tax base aid, and possibly the BASE percentages, when mill revenue changes. First calculation: December 2026.
- OPI's December 2025 overview lists 2025 acts (H.B. 252, H.B. 483, H.B. 515, S.B. 181) under the heading "In the 2023 legislative session." Take session years from the acts, not from that heading.

- Guaranteed tax base aid moves from district to county revenue in FY 2027. OPI's recap therefore shows state funding of district general funds falling from $1,006,941,278.38 to $724,315,353.24. The two totals do not cover the same items; do not present this as a cut.
- Billings High School and Billings Elementary contain charter schools counted as separate budget units; some have no basic entitlement.

## Site test (2026-12-27, one plain request each, plus robots.txt)

| Site | Result | Use |
|---|---|---|
| mca.legmt.gov | Opens; no robots.txt | Montana Code Annotated 2025 |
| bills.legmt.gov | Opens; robots.txt allows all. The page is drawn by a script | Bills, session laws; test a bill's own text |
| www.legmt.gov, archive.legmt.gov | Open. robots.txt on www names AI agents, including Claude, and asks for a 10-second delay; nothing is disallowed | Committees, fiscal division. Wait 10 seconds between requests |
| docs.legmt.gov | Opens (sends the home page); 10-second delay | Documents, if a direct address is known |
| courts.mt.gov | Opens; no robots.txt | Court information |
| juddocumentservice.mt.gov | Opens; the docket search is drawn by a script | Dockets may need checking by hand; opinions not yet tested |
| static.case.law/mont/ | Opens. robots.txt disallows all agents | Harvard Caselaw Access Project opinions, under the standing rule in `CLAUDE.md` |
| opi.mt.gov, opifiles.mt.gov | Open; opi.mt.gov's robots.txt allows all | Formula guides, district data |
| revenue.mt.gov (mtrevenue.gov redirects there) | Opens | Property tax |
| budget.mt.gov, governor.mt.gov, bpe.mt.gov | Open; no robots.txt | Budget, Board of Public Education |
| rules.mt.gov | Opens; drawn by a script | Administrative rules |
| nces.ed.gov, www.supremecourt.gov, schoolfinancedata.org | Open | Revenue shares, U.S. opinions, Shanker profile |
| sosmt.gov (Secretary of State) | 403 | Blocked; do not work around |
| dojmt.gov (Attorney General) | 403; robots.txt also disallows Claude | Blocked; do not work around |

## Claim table (2026-12-27)

Every section of the page is written from the packet. "Calc" marks the Atlas's own arithmetic, stated as such on the page.

| Page section | Claims | Support |
|---|---|---|
| Types of district | 225 elementary, 97 high school, 65 K-12 operating; half have 131 ANB or fewer | A59 file. Calc: counts and median. That the same property lies in an elementary and a high school district is shown by A49 (one county value used for both levies) and by A57 (district values add to nearly twice the state's value) |
| Step 1 | Counts, days, part time, exceptions, budget units, increases | A2, A3; Babb and Loring in A61; B58 (significant increase payment) |
| Step 2 | Entitlement amounts, both years; inflation rule | A1, A15, A42. Calc: $15,627 and $7,040 for each ANB |
| Step 3 | Educator payment, starting pay goal, special education parts, Indian education, achievement gap, three small payments | A1, A5-A12, A16, A40, A45-A47, A55. Calc: 11 x $3,896 = $42,856; Billings block grants $2,542,254 |
| Step 4 | Minimum and maximum, housing increase, what may be adopted | A1, A18, A53, D11. Calc: 105 over the maximum, 27 at BASE; 0.76 and 3.49 percent housing increases |
| District tables | Seven districts; Grant line by line | A59, A61, `rebuild-check.py`. The 40 and 75 percent on Grant's cooperative grant are OPI's practice; the statute does not state them, and the totals match only with them |
| Step 5 | Direct state aid, county levy, tax base aid, FY 2027 multiplier, exceptions | A1, A20, A24, A27, A30-A34, A36, A39, A49, A57, A58, A60. Calc: $16.06; $2,121,671,937 |
| Steps 5-6, added after in-review | State share of each mill; 85.94 and 30.42 combined mills; Billings taxable values | A49, A59. Calc: aid / (aid + mill value); 62.19 + 23.75; 30.42 + 0 |
| Step 6 | Vote rule, seven districts' mills, reserves | A18-A21, A25, A59. Calc: taxable value for each ANB; 46 districts with no levy; chart |
| Schools of choice | Charters, choice schools, credits, savings accounts | A17, B47-B57, C17, C18, D1-D9, D15. Calc: 24 charter schools counted on the list |
| Revenue shares | NCES FY 2024 | B1. Calc: shares and per-student amounts |
| State money | Three sources, H.B. 2 amounts | B6, B12, B14, B15, B18, C2 |
| Property taxes | 95 mills, 2023 dispute, growth rule, rates | B3-B7, B9, B11, B16, B22-B24, B26, B27, C13 |
| Retirement, other funds | Who pays, votes, budgets | B28, B29, B31-B45, D10, D13, B20 |
| Cases and timeline | Holdings, votes, quotes, status | Part C; D1-D9 control on pending cases |
| What to watch | Bills, budget, commission | B63-B69 |

## Checks (2026-12-27)

- `check-quotes.mjs`: 545 matched, 0 missing.
- `check-page.py`: the quotes it lists are nested quotation marks, PDF line-break hyphens, chart labels and single words. Each was read against the packet. The figures it lists are rounded or calculated; every dollar figure was tested against the packet's numbers, and the rest come from `rebuild-check.py` or the divisions named above.
- `npm run check`: passes.
- `link-checker`: 116 addresses, all open; three court orders on uppersevenlaw.com redirect to that firm's file host. None blocked.
- Browser: 20 timeline buttons and 6 case buttons, all open the right pop-up; none runs off the screen at 375 or 1,024 pixels. The page does not scroll sideways. The seven-district table scrolls inside its frame.

## Where the template fits poorly

1. **Two districts, one place.** Elementary and high school districts overlap, so a "district example" needs both halves to show what a community pays.
2. **The county now levies the tax for the minimum budget.** The template speaks of state and local shares. Montana has a third layer that mixes county tax with state aid, and OPI does not split the two by district.
3. **FY 2026 and FY 2027 cannot be compared** on state money, because the aid moved from district to county accounts.
4. **Very small districts.** Per-student figures for a district of 7 need explaining each time.
5. **Two key cases in one year (2023).** The timeline links a case by year, so only one can open from the plain year. Felchle has its own dated entry and text.
6. **Seven example districts** make a table wider than the page column.
7. **The shares chart has three colors named for state, local and federal.** The seven-district chart reuses the federal color for the county levy, with its own legend.
