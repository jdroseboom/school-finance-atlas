# Colorado claim table

Page: `src/content/states/colorado.md` · Source packet: `research/colorado/sources.md`

## Progress

- 2026-12-27: branch `colorado` created from `main` (dcc232d), in the main folder. Tree clean except the expected `dl/` folders. robots.txt read and official sites tested (table below). Scope questions put to the owner one at a time.
- 2026-12-27: all four scope questions answered. `source-researcher` started on three parts: A formula and figures, B taxes, revenue, history and other money, C courts. Shared brief: `dl/BRIEF.md`.
- 2026-12-27: part A reported (229 quotes matched, 0 missing, by its own count; not yet read by the main session).
- 2026-12-27, **access error by the main session**: the first robots.txt check printed only site-wide rules and missed the download rules on leg.colorado.gov. Before that was found, the main session fetched five files from disallowed paths: the S.B. 26-023 session law and four versions of its fiscal note. Two were saved here (`dl/sl.pdf`, `dl/fn117385.pdf`, with their texts), and part A quotes them. The brief also pointed researchers there; it is corrected, and parts B and C were told to stop and list anything taken. Also, one part A command made two metadata requests to services3.arcgis.com after its robots.txt returned 403; no data from it was used. Awaiting the owner's decision on the two saved files.
- 2026-12-27: part B reported (58 sources); it took nothing from disallowed paths. Parts A and B rechecked by the main session (229 and 186 quotes matched, 0 missing) and read in full.
- 2026-12-27, found while reading; to be quoted in a part D:
  - **Voters passed Proposition NN and Amendment 87 in November 2026** (Legislative Council Staff forecast, December 18, 2026). NN adds a "positive factor" outside total program: $107.4 million in FY 2026-27 (2 percent of the FY 2025-26 state share of $5,368,529,930 is $107,370,599), $218.5 million in FY 2027-28. Shared by each district's part of the 2024 formula total (22-54-103.7). The payments add up year on year.
  - The guarantee clarification in S.B. 26-023 changed four districts, Aspen among them ($605,000). So Aspen's 2024 formula amount is below its 1994 amount, and it is paid the 1994 amount.
  - **1994 formula, cost of living.** 22-54-104 (5)(c)(II.7), added by S.B. 26-023, gives the 2024 formula's method ("minus one") for FY 2025-26 and FY 2026-27. Budget staff and the memo say the FY 2025-26 factors are used again. The 1994 factors run from about 1.015 to 1.652 (handbook). Not resolved: open question.
  - **Pause.** The statute triggers on a December forecast's estimate; the December 2026 forecast projects -1.6 percent for FY 2027-28 against a 1.9 percent threshold but defers to December 2027. Quote both; do not say a pause is in effect.
  - Steamboat Springs is one of three districts whose locale designation is being corrected from FY 2026-27.
- 2026-12-27: part C (courts) reported and read in full by the main session: 93 quotes matched, 0 missing; nothing taken from disallowed paths. Dwyer is 2015 CO 58, not CO 74 as in the leads.
- 2026-12-27: part D written (Proposition NN, Amendment 87, forecast, formula differences). Parts joined into `sources.md` by `dl/make_d.py`: 542 quotes matched, 0 missing. The part files stay until the owner settles the fiscal note (A17).
- 2026-12-27: the owner pasted the S.B. 26-023 bill summary (saved as `source-text/owner-sb26-023-summary.txt`, source D6). It says the FY 2025-26 cost of living factors apply again under both formulas, which supports staff's reading. It has no district figures, so the fiscal note (A17) is still needed.
- 2026-12-27: the owner supplied the S.B. 26-023 final fiscal note by hand (`dl/owner/`). It is byte-for-byte the same as the copy fetched by mistake, so the A17 quotes stand. All five files taken from disallowed paths are deleted.
- 2026-12-27: `dl/rebuild94.py` rebuilds the 1994 formula for FY 2024-25 (introduced S.B. 24-188) in 178 districts. The inputs leave out English learners, so results run low: median 2.9 percent below; Pueblo City 0.5 percent below.
- 2026-12-27: page drafted; quotes, `check-page.py` and `npm run check` pass. Lay-reader notes applied. In the browser all 35 pop-ups open and fit at 1,024 and 375 pixels; the 15 folds open; no page-wide scrolling. Words: 4,819 showing, 6,877 in all.
- 2026-12-27: link-checker run on 62 addresses. One dead link was a typing error (Chalkbeat, Amendment 73; `/colorado/` left out), now fixed and opening. Two Joint Budget Committee addresses are copies of one Appropriations Report; the page now cites one. The checker gave the wrong case number for the 2009 *Lobato* page; checked again, it is No. 08SC185, October 19, 2009.
- 2026-12-28: the owner allowed the state's simulator to be read in their own Chrome (packet D10). `check-sim.py` confirms that the parts add up and that the law's rule gives the amount paid in all six districts. Pueblo City is now worked through both formulas, and the six-district tax rates are for FY 2026-27. Center's displayed 1994 parts exceed its total by $122,084; only the total is used. `dl/rebuild94.py` is superseded and no longer used on the page.
- 2026-12-28 length: see `count-words.py`; visible text is over the 4,500 target because both formulas are worked in view.
- 2026-12-28: the owner approved `in-review`. The lay-reader did not see the district tables added that day.
- 2026-12-28: the owner approved the commit, merge and push. Merged to `main` and added to draft J. In the built review copy all 35 pop-ups open, the title fits at 375 pixels and the map label sits inside the state.
- Where the template fits poorly:
  - Two formulas apply at once. The facts box has room for two statutes but not for how they combine, so the phase-in is explained only in the body.
  - The statute's own short title, "Public School Finance Act of 2025", matches neither name in common use, so the page says "2024 formula" and "1994 formula".
  - Property tax law affects the formula, the local share and voter-approved taxes, so it is split between Step 4 and "Where the money comes from".
  - Key cases that ordered no funding leave `funding_effect` saying mostly what did not change.
- 2026-12-30: open questions rechecked (packet Part Z). Vote counts for Proposition NN and Amendment 87 confirmed from the state abstract; the Amendment 87 complaint added (its case number is blank). A posted copy of the 2018 Douglas County order returned 404.

## Current year (confirmed in the Legislative Council Staff memo of September 3, 2026)

- FY 2026-27 is current. It is year two of the seven-year phase-in of the Public School Finance Act of 2024.
- A district gets the greater of (a) its FY 2024-25 total program, or (b) the 1994 formula amount plus 30 percent of the difference between the 2024 and 1994 formulas. S.B. 26-023: if the 2024 amount is lower than the 1994 amount, it gets the greater of the 1994 amount or its FY 2024-25 amount. **The 2026 handbook predates S.B. 26-023 and is out of date on this point.**
- S.B. 26-023 delayed the new cost of living factors a year.
- Proposition NN (S.B. 26-135) went to voters in November 2026. It passed (Legislative Council Staff forecast, December 18, 2026). Vote count not checked against the official canvass.

## Owner decisions

- 2026-12-27, scope 1 (formula): in full, the 2024 formula's eight parts, the phase-in and guarantee, and the state and local split with property tax rates. Short, with a fold: the 1994 formula (one paragraph and a side-by-side table show; detailed factors fold). In a table: separate state programs, with special education tiers in a fold. Short history passage: the budget stabilization factor.
- 2026-12-27, scope 2 (other topics): property tax law in full (27-mill cap, return to earlier rates, TABOR, Gallagher and repeal, assessment rate acts, overrides and match). Short passages with folds: charter schools, buildings, pensions, BOCES. Shortest: vouchers and tax credits.
- 2026-12-27, scope 3 (districts): Pueblo City (worked in full), Denver, Center, Aspen, Platte Valley (Weld County), Steamboat Springs. To confirm: Pueblo City is paid its FY 2024-25 guarantee; Steamboat Springs voters have not acted since the handbook. Two districts are named Platte Valley (Weld and Sedgwick): always give the county.
- 2026-12-27, scope 4 (cases): no case subsection. Pop-ups and timeline, a short Lobato table in "Key cases", and the tax rulings (Mesa County; the H.B. 21-1164 decision) described briefly in the property tax section. Pop-up cases to be proposed after the packet is checked.
- 2026-12-27, key cases: six pop-ups: Lujan (1982), Owens (2004), Mesa County (2009), Lobato (2013), Dwyer (2015), the H.B. 21-1164 ruling (2021). Timeline only: Giardino, Lobato 2009 (opens the Lobato pop-up), Douglas County vouchers, Booth, Boulder Valley.

## Sites tested 2026-12-27

| Site | Result | Use |
|---|---|---|
| leg.colorado.gov | Bill pages open. **robots.txt disallows the file downloads** (`/bill_files/*/download`, `/laws/session-laws/*/download`, amendments, committee reports, journals) | Bill pages only |
| content.leg.colorado.gov | Open. robots.txt allows publications | Legislative Council Staff and Joint Budget Committee papers |
| olls.info/crs/ | Open. robots.txt bars only /crs-archive/ | **Statute copy used:** Office of Legislative Legal Services files `crs2026-title-22`, `-39`, `-00` (posted October 2, 2026) |
| advance.lexis.com | Not used. The Legislature's page links here for the public statutes | None |
| www.cde.state.co.us | robots.txt disallows all agents | None. Owner by hand |
| ed.cde.state.co.us | Refused (403) on three pages. robots.txt opened (5-second delay) | None. Owner by hand |
| treasury.colorado.gov, dpt.colorado.gov, cdola.colorado.gov | Refused (403) at robots.txt | None |
| www.sos.state.co.us | robots.txt disallows Claude agents by name | None |
| co-lcs.shinyapps.io (school finance simulator) | robots.txt disallows all agents | None. Owner by hand |
| www.coloradojudicial.gov | Open. robots.txt disallows /dockets | Opinions |
| copera.org, www.csi.state.co.us, nces.ed.gov, schoolfinancedata.org | robots.txt allows | As needed |
| static.case.law | robots.txt disallows all agents | Only under the owner's standing rule in `CLAUDE.md` |
| law.justia.com, www.courtlistener.com | Refused (403) | None |

## Claim table (draft of 2026-12-27)

Status: **Q** quoted passage in the packet; **C** calculated by the Atlas from quoted figures; **I** inference, labeled on the page.

| Page part | Claims | Packet | Status |
|---|---|---|---|
| At a glance | Law, citation, reason, steps, two rulings | A1, A2, A5, D7, C1, C5 | Q |
| Statewide table | Totals, shares, counts, average | A17, A2, A20 | Q |
| Lower December total | About $10.126 billion | A21, D3 | Q |
| Six districts | FY 2027 rows | A17 | Q |
| Six districts, why shown | Largest (D8); oil and resort counties (D5); small rural and low income: Center | D5, D8, B46, A26 | Q; Center's low-income share C, FY 2025 estimate |
| Step 1 parts and weights | Nine parts, 25 and 32 percent, locale, size, flat rates | A2, A15 | Q; dollar amounts C |
| Student count, averaging, smoothing | Rules; 19,930 students | A2, A21, D4 | Q |
| Cost of living, location and size by district | Simulator amounts divided by students | D10, A24 | Q; per student C |
| Step 2 | Rules; comparison table | A5, D4, A20 | Q |
| Pueblo City, both formulas, FY 2027 | `check-sim.py` | D10, A2, A5 | Q; steps C |
| Step 3 | Percentages, guarantees, conditions | A1, D4, A20, A21 | Q |
| Pueblo City on the guarantee; which rule set each district's amount | Law's rule applied to both formula totals | D10, A1, A17 to A19 | C |
| Aspen paid the 1994 amount | 2024 amount is lower; paid amount equals the 1994 amount | D10, A1 | C |
| Step 4 | Shares; proportional cut | A6, A17, B3 | Q; percentages C |
| "The state does not take money from them" | Levy is set at the lowest of four rates | B3 | I from the levy rule |
| Categorical programs | Amounts, rules, tiers | A7 to A10, A16, A20, A22, B1 | Q |
| Charter schools, BOCES | Payment rules, fees, limits | A11 to A13, B7, B42, D6 | Q |
| Private school choice | No state program found | C13, B50, B51 | Q; absence is a search result, not proof |
| NCES shares | Tables 1, 2, 4 | B54 | Q; shares C |
| State money, NN, Amendment 87 | Sources, rules, forecasts | A15, A20, B10, B12, B38, D1, D2 | Q; yearly split C |
| Property tax | Rates, levy rule, correction, limit, buyout | B3, B4, B15 to B17, B21, B22, B25 | Q |
| District levies | FY 2027; 14.8 mills for Steamboat Springs | D10 | Q; per student and 14.8 mills C; what Aspen's and Platte Valley's rates include is I |
| Overrides and match | Limits, amounts, no FY 2027 money | B5 to B8, B21, B45, B46 | Q |
| Buildings, pensions | Debt limit, grants, rates | B9, B14, B18 to B20, B48, B49 | Q |
| Budget stabilization factor | Yearly amounts | B31, B32, B21, C9 | Q |
| Cases and timeline | Holdings and votes | Part C; timeline laws in B22 to B37 | Q |

`check-page.py`: every quotation matches. Figures it lists are calculations above, amounts the source prints in thousands or in words, section numbers or web addresses.
