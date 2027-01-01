# New Hampshire claim table

Page: `src/content/states/new-hampshire.md` (published) · Source packet: `research/new-hampshire/sources.md`

## Progress

- 2027-01-01: branch `new-hampshire` created from `main` (881f1df), level with `origin/main`. Tree clean except the expected `dl/` folders.
- 2027-01-01: sites tested (table below). Statutes and the 2026 state aid book downloaded from gc.nh.gov with `dl/get.py` (copied from Wyoming).
- 2027-01-01: scope proposed to the owner. Approved the same day.
- 2027-01-01: researchers started on part A (formula and other programs), part B (history and recent law) and part C (courts). Main session has part D (pages read in the owner's Chrome, town data, NCES).
- 2027-01-01: packet joined: 115 sources, 482 quotes, none missing. Parts kept in `dl/parts/`. Londonderry read in full at Harvard's copy in the owner's Chrome.
- 2027-01-01: page drafted and set `in-review`. Lay-reader compared it with Illinois; its retelling was right, and its points were fixed. Claim table below.
- 2027-01-01: checked in the built-in browser at 1280 and 375 pixels: no sideways overflow, all 16 pop-ups open and fit, NH label and links work on both maps.
- 2027-01-01: links checked: 58 addresses, none dead; 47 answered, and every statute page shows the section cited. Of the 11 that refuse scripts, 9 were opened in the owner's Chrome (ConVal, Rand and the Rand trial order at the court's own address, Londonderry, article 83, two Education and two Revenue pages). Two are left for the owner: the 2025 cooperative district sheet (revenue.nh.gov) and Sirrell (law.justia.com).
- 2027-01-01: full build passes. Owner approved the commit and the merge to `main`, as `in-review`; no push.
- 2027-01-01: rates and thresholds reread against a second posting of the department's explanation, found by the owner (`fy-2027-adequacy-grant-explained-november-2025.pdf`; the file's own title says September 2026). All match. It has no town figures, so those are still to be reread. The note under the six-town table now uses its words on corrections.
- 2027-01-01: signed by the owner and published, with the town figures, the ConVal sheet, Sirrell and the Rand docket still to be checked by hand.
- 2027-01-01, from the owner: an image of the 2025 ConVal sheet confirms Peterborough's share, aid and local tax (cleared). An image of the Rand docket ends at August 14, 2026, so it adds nothing newer. The town file supplied is the fiscal year 2028 estimate (November 15, 2026), so it does not confirm the 2026-27 figures. It shows the $3,750 limit taking $7,263,376 from Manchester and nothing from Nashua in 2027-28.
- 2027-01-01: 45 figures (six towns and the statewide totals) compared by script with the department's 2026-27 CSV in the owner's Chrome. All present (cleared). Added Manchester's 2027-28 reduction to "What to watch". Still open: Sirrell in full, and the Rand docket after August 2026.

## Leads checked at scoping depth (not yet packet quotes)

"Read" means read in the official text. "Excerpt" means seen only in a search result; open the document before using it.

- Base cost and differentiated aid, RSA 198:40-a: read. Statute prints $4,100, $2,300 (free or reduced-price meals), $800 (English learners), $2,100 (special education); RSA 198:40-d raises them 2 percent a year. FY 2027 rates $4,351, $2,441, $849, $2,229: excerpt (Department of Education, DOE).
- Two targeted grants: extraordinary need, RSA 198:40-f, and fiscal capacity disparity aid, RSA 198:40-g (new July 1, 2026). Read.
- RSA 198:41: cost minus SWEPT, plus the two grants, plus a hold harmless grant that phases out by FY 2034. From July 1, 2027, targeted aid is capped at $3,750 per pupil in municipalities of 5,000 or more pupils. Read.
- SWEPT, RSA 76:3 and 76:8: rate set to raise $363,000,000; the town assesses it and pays it over for its school district. Nothing in 76:8 sends an excess to the state. Read.
- 2026 House Bill 1815 (ch. 19, effective May 26, 2026) amended RSA 193-E:1 and 198:40-a, III: "shared responsibility", and the cost of adequacy includes all differentiated aid. Codified text read.
- Special education aid, RSA 186-C:18: above 3.5 times the state average cost; new tiers from 2.5 times on July 1, 2028. Read.
- 2026 House Bill 1300 (ch. 324), RSA 32:5-i: school tax cap question on every ballot, November 2026 and 2028, three-fifths vote. Excerpt. 93 of 179 districts adopted it, per an advocacy group's tally of Secretary of State results and recounts: secondary.
- ConVal, 2025 N.H. 29 (July 1, 2025): two different 3-2 majorities. One affirmed that the base amount is unconstitutional and that it must exceed $7,356.01; the other reversed the order to pay at once. Excerpt of the opinion.
- Rand, 2025 N.H. 27 (June 10, 2025): keeping excess SWEPT does not violate art. 5; negative local rates in some unincorporated places do. Excerpt of the opinion. Vote not confirmed.
- Rand, superior court: merits order August 18, 2025; reconsideration denied January 26, 2026; State's appeal, No. 2026-0150, asks the court to overrule Claremont. Excerpts. No decision found.

## Leads corrected

- Education Freedom Accounts are in RSA 194-F. RSA 194-E is innovation schools.
- The cap on accounts is 12,500 for 2026-27, and priority groups are exempt, so enrollment (13,177, DOE, November 2026) is above it. Excerpt.

## Cautions

- The state aid book's "Adequate Education Grants" ($1,079,599,564 in FY 2026) appear to include SWEPT, which towns raise and keep. Do not call that total state cash aid. Confirm.
- Rates in RSA 198:40-a are not the rates paid. Use DOE's yearly rates.

## Sites tested 2027-01-01

| Site | Result | Use |
|---|---|---|
| gc.nh.gov (old gencourt addresses redirect) | Open, 11-second delay | Statutes, bills, Legislative Budget Assistant, committee copies of some opinions |
| www.education.nh.gov, my.doe.nh.gov | **Refused (403)** | Owner |
| www.revenue.nh.gov | **Refused (403)** | Owner |
| www.courts.nh.gov | **Refused (403)** | Owner |
| www.nh.gov (constitution), doj, governor, sos, das, oplc | **Refused (403)** | Owner |
| law.justia.com, www.courtlistener.com | **Refused (403)** | None |
| static.case.law | **Disallowed for scripts** | Owner's Chrome only, with permission |
| newhampshirebulletin.com | **Disallows Claude** | None |
| nhfpi.org (10-second delay), www.nhpr.org, indepthnh.org, nh.scholarshipfund.org | Open | Secondary |
| nces.ed.gov, www.schoolfinancedata.org | Open | Revenue shares, profile |

## Owner decisions

- 2027-01-01, scope approved as proposed ("All six recommendations stand").
  - Year: 2026-27, with changes already in law noted.
  - Full treatment: the four steps, SWEPT, and how a town differs from its school district. Short passages: charter schools, freedom accounts, special education aid, building aid, the 2026 school tax cap law. Folds: grant formulas, hold harmless schedule, cooperative district cost sharing.
  - Pop-ups: Claremont I (1993), Claremont II (1997), Londonderry (2006), ConVal (2025), Rand (2025, with the pending appeal). Timeline only: other Claremont rulings, Sirrell (2001), ConVal (2021).
  - Towns: Manchester, Claremont, Londonderry, Moultonborough, New Castle, Peterborough.
  - Tax cap count: use only if it matches the Secretary of State's files.
  - Chrome: the owner allowed reading the listed blocked pages in their Chrome: Education (2026-27 aid by town, cooperative split file, aid explanation), Courts (2025 ConVal and Rand opinions, Rand trial orders, docket 2026-0150), Revenue (town tax rates, values per student, tax cap guidance), Secretary of State (Question 2), nh.gov (constitution), and Claremont II and Londonderry if the General Court has no copy. Other blocked pages need a new yes.

## Claim table

Written January 1, 2027 against the draft. "Quoted" means a quoted passage in the packet supports the sentence. "Atlas" means the Atlas's arithmetic, or its reading of quoted passages.

| Claim on the page | Packet | Status |
|---|---|---|
| **Step 1** | | |
| Adequate education is the school approval standards in listed subjects | A3 | Quoted |
| Amounts per student in law, up 2 percent a year; 2026-27 rates | A7, A8, D1 | Quoted |
| ADM, prior year, resident students, charter students left out | A6, D1 | Quoted |
| Claremont cost rows | D2 | Quoted, rounded; rows sum to the total |
| $815,557,326 statewide, about $5,472 per student | D2 | Quoted; Atlas division |
| $19,399.97 average spending, 2021-22 | D9 | Quoted |
| Most of the difference is paid locally | D12 | Atlas: local share is 63.3 percent |
| **Step 2** | | |
| One rate set to raise $363,000,000; utility property left out and taxed separately | A13, A15, A16 | Quoted |
| $1.03 per $1,000 | D1 | Quoted |
| Town pays it over for the school district; state subtracts it | A11, A16 | Quoted |
| No grant for the cost where the tax exceeds it | D1, A52 | Quoted from the agencies; not in RSA 198:41 |
| Excess of about $28.2 million | B21; D2 gives $28,240,545 | Quoted; Atlas check agrees |
| Excess sent to the state 1999 to 2011 | B1, B2, B3, B7 | Quoted |
| Wyoming collects revenue above the guarantee | Wyoming packet B1 | Quoted there |
| **Step 3** | | |
| Two targeted grants, thresholds and maximums | A9, A10, D1 | Quoted |
| Claremont's grants | D2 | Quoted; Atlas recalculation agrees within $20 |
| $3,750 limit; only Manchester and Nashua; $4,546 | A11, D2 | Quoted; Atlas count and division |
| Hold harmless purpose and schedule | A11 | Quoted |
| Tuition towns, payment dates, 95 percent floor | A11, A12 | Quoted |
| Six-town table | D2 | Quoted, rounded |
| **Step 4, towns and districts** | | |
| Voters approve budgets; some city systems belong to the city | A12, A23, A24 | Quoted; the city sentence is an Atlas reading of "dependent school district" |
| Local rates and ratios | D4 | Quoted |
| Rate at market value | D4 | Atlas: rate times ratio; labeled approximate |
| Each town a district unless joined; cooperative rules | A26, A29, A30, A32, A33 | Quoted |
| New Castle's older students | D19 | Quoted |
| ConVal's nine towns; half and half; Peterborough's share | D16, D18 | Quoted; confirmed by the owner's image of the sheet; arithmetic matches DRA's $10.77 rate |
| **Other programs** | | |
| Charter schools, accounts, special education, building aid | A36, A37, A40, A41, A45, A55, B26 | Quoted |
| **Revenue** | | |
| NCES amounts, per student figures | D12 | Quoted; Atlas shares |
| State counts SWEPT as state aid; NCES does not say | B21, D12 | Quoted; the second part is an Atlas reading of the report |
| $690,800,747 and $364,075,715 | D2 | Quoted |
| Trust fund sources; homeowner refund | A12, A13, A18, A19 | Quoted |
| School tax cap | A47, B17, B25 | Quoted; no count, by owner ruling |
| **Cases and timeline** | | |
| Claremont I and II | C1, C2 | Quoted |
| Londonderry | D15, C4 (2008 dismissal), B4, B5 | Quoted |
| ConVal, two majorities | D9 | Quoted |
| Rand, votes, negative rates, trial order, appeal | D8, D10, C10 | Quoted |
| 1999, 2005, 2007, 2008, 2011, 2017, 2021, 2025, 2026 acts | B1 to B17 | Quoted |
| 1999 phase-in and 2002 accountability rulings | C4 | Quoted from a state summary, labeled on the page |
| Sirrell | D17 | Quoted from excerpts, labeled on the page |
| ConVal 2021 | C5 | Quoted |
| **What to watch** | | |
| Limit lowers Manchester's 2027-28 aid by $7,263,376; Nashua not affected | D20 | Quoted; Atlas check: $48,583,426.36 less $3,750 times 11,018.68 students |
| House Bills 137 and 205; cost of adequacy requests | B29 | Quoted titles; no bill text read |

Left out because it was not verified: a count of districts with the new tax cap; Education Freedom Account enrollment above the limit; any comparison with New Jersey.
