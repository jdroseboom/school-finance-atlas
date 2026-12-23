# Hawaii claim table

Page: `src/content/states/hawaii.md` (draft) · Source packet: `research/hawaii/sources.md` (complete, 2026-12-23)

## Progress

- 2026-12-23: branch `hawaii` created from `main` (a4d8759), in the main folder. Official sites tested; statute access settled. Scope questions answered.
- 2026-12-23: source packet started, three research runs (A formula and 2026-27 figures, B revenue, governance and legislation, C cases).
- 2026-12-23: parts A (76 quotes), B (133) and C (69) finished; part D added by the main session. Joined into `sources.md` and the part files deleted: 280 quotes checked, 0 missing. Key cases proposed.
- 2026-12-23: owner approved all four pop-ups and the timeline-only, text-only and left-off lists. Drafting started.
- 2026-12-23: owner approved the merge, Draft J and the push ("Yes to merge, then Draft J and push").
- 2026-12-23: owner approved in-review ("Set in-review"); status set.
- 2026-12-23: the nine open questions searched again (sources.md, Part E). Settled: English learner levels, impact fees, the 1965 law. Narrowed: charters, Clarabal, court search. Still open: the $22,283,773, the Board vote, the 70 percent share. Corrected: Act 268 is no longer due for repeal in 2029.
- 2026-12-23: page checked in the browser at desktop and phone width: 18 pop-up buttons, 5 tables, diagrams, chart, and the Hawaii map link on the home page and all ten state pages.
- 2026-12-23: lay-reader review done and its points fixed. Shared map changed (`UsMap.astro`, `site.css`): the whole Hawaii inset is now the link, and the HI label sits beside the islands. Draft J needs its own `.usmap text.off` color when it is rebuilt.
- 2026-12-23: page drafted from the packet; packet extended (D3 to D14, 300 quotes, 0 missing); claim table below; all 77 links returned 200.

## Owner decisions

1. **Template (2026-12-23):** keep the standard template and headings. If the sources confirm one statewide district, no local school property tax, and money sent to schools and not districts, say so plainly at the start of "How the formula works", then explain the mechanism. State it as a fact about the structure, not as a strength or weakness. List poor fits in the report.
2. **Leads (2026-12-23):** the owner's leads come from general knowledge. Use one only if an opened source supports it.
3. **Length (2026-12-23):** do not leave out steps or exceptions to save space.
4. **Approval points (2026-12-23):** the key cases, after the packet is checked; and the page, before in-review. No commit, merge or push without the owner's word.

5. **Formula (2026-12-23):** full treatment for the weighted student formula (every step, weight, base amount, recount, supplement and the reserve fund) and principals' control. Everything outside it goes in a table, special education included.
6. **Name (2026-12-23):** "Hawaii" for the state. Names and quotations keep the ʻokina where the source uses it.
7. **Charters (2026-12-23):** a short passage: a separate per-student amount, with a link to the statute.
8. **School buildings (2026-12-23):** a short passage: who pays, the 2026-27 amounts, links; one sentence each on the School Facilities Authority and impact fees.

9. **Key cases (2026-12-23):** all four proposed pop-ups approved, with the other lists as proposed.

## Site test (2026-12-23, plain requests)

| Site | Result | Use |
|---|---|---|
| www.capitol.hawaii.gov | 403 (owner's test) | Blocked; not requested again |
| data.capitol.hawaii.gov | Opens; robots.txt allows it | The Legislature's own data host: current HRS sections and chapter indexes, session laws (Act 51 of 2004, Act 250 of 2025, Act 175 of 2026), 2026 bills and governor's messages |
| lrb.hawaii.gov/constitution | Opens | Legislative Reference Bureau; state constitution |
| hawaiipublicschools.org | Opens | Weighted Student Formula page, 2026-27 weights, school allocations and demographics, Committee on Weights reports |
| boe.hawaii.gov, budget.hawaii.gov, www.chartercommission.hawaii.gov | Open | Board memos; executive budget; charter funding |
| www.courts.state.hi.us | Opens (home and opinions page) | Opinions not in HCAP |
| static.case.law (`haw`, `haw-app`) | Opens | `haw` runs through volume 140 (published 2018), `haw-app` through volume 10 (1995). Later opinions, probably including the 2018 ballot ruling and Clarabal, come from the courts' site |
| ag., auditor., tax., governor.hawaii.gov; www.hisfa.org (School Facilities Authority) | Open | As needed |
| nces.ed.gov, www.schoolfinancedata.org | Open | Revenue shares; Shanker profile |
| law.justia.com | 403 | Blocked; not needed |

## Found while testing (leads for the packet, not yet quoted)

- **2026-27 budget law:** Act 175, SLH 2026 (H.B. 1800, C.D. 1), the Supplemental Appropriations Act of 2026, signed June 26, 2026. It amends Act 250, SLH 2025, the biennium budget. Use Act 175 for 2026-27.
- **2026-27 formula:** the final version is the official-enrollment calculation dated September 8, 2026 ($6,008.81 per student; $1,122,475,344 in all). An earlier tentative version ($5,963.09) uses projected enrollment. An October 16, 2026 update adds $2,918,845. Never mix the three stages.
- **Formula total and budget line differ:** Act 175 gives EDN100 $1,322,980,068 in general funds, against $1,122,475,344 in the formula. The packet must show what makes up the difference.
- **Worked example, solved (our calculation, 2026-12-23):** each school's published weighted enrollment counts every English learner at one statewide average weight (5,332.41 / 20,402 = about 0.261), but the dollars follow the student's level: $452.46 (FEP), $1,356.79 (LEP) or $2,713.58 (NEP). So weighted enrollment x $6,008.81 + base funding misses the published allocation, by up to $113,940. Replacing the average with the level amounts, and using $150 per middle school student as published, rebuilds all 255 schools to within $2,040. The published English learner counts are rounded, which can account for up to $2,261. Part A reached the same result separately and found no document that states the step, so the page must label it as a calculation (D2).
- **Worked example, candidate:** Elsie H. Wilcox Elementary (school 463, Kapaa-Kauai-Waimea): 753 students, all three English learner levels, every elementary weight and the neighbor island weight. The method above gives its published official allocation, $5,672,146, to within $1.
- **Supplements:** the Committee on Weights XIV report describes $250,000 each for eight remote and six small schools, and a reserve fund with applications.
- **Charters:** HRS 302D-28 sets an equal per-pupil general fund amount; 302D-29 lets charters elect the weighted formula by more than two-thirds vote.

## Name and map link (2026-12-23)

- The map data spells the name `Hawaii`. Links match on the file name, `hawaii.md`, not on the displayed name, so either spelling works in the title.
- The map's screen-reader label will say "Hawaii" either way. Draft J's abbreviation list must use the same spelling as the page title.
- Still to check once the page exists: that the Hawaii link can be seen and selected on the home page and every state page, desktop and phone.

## Key cases (approved by the owner, 2026-12-23)

Pop-ups:

| Key case | Year | Why |
|---|---|---|
| *Felix v. Waihee* (D. Haw.) (C8 to C11) | 1994 | Special education consent decree; contempt in 2000, receivership threatened in 2001, final judgment in 2005. Large documented spending growth, from state reports and not court documents |
| *City and County of Honolulu v. State*, 431 P.3d 1228 (C6, C7) | 2018 | Struck the ballot question on a property surcharge for education as unclear; votes were not counted |
| *Clarabal v. Department of Education*, 446 P.3d 986 (C1 to C5) | 2019 | State must make all reasonable efforts to provide access to Hawaiian immersion; ordered no program and no appropriation |
| *McDermott v. Haruki*, No. CAAP-17-0000079 (C14) | 2024 | Unpublished. School budget and appropriation decisions left to the other branches; the only adequacy-type ruling found under article X |

Timeline only: *Board of Education v. Waihee* (1989, C13); *N.D. v. Hawaii* (2010, C17).

Text only, inside the Clarabal pop-up: *OHA v. Department of Education* (1996, C12).

Leave off: *Spears* (C15), *Spellman* (C16), *N.D.* 2012 memorandum (C18), *HGEA v. Lingle* (C19), *HSTA v. Abercrombie* (C20), *Garner* and *Kawashima* (C21, C22), *Waters of Life* (C23), the 2025 immersion suits (news only).

No two proposed pop-ups share a year.

## Claims

| Claim | Source | Status |
|---|---|---|
| Facts box: formula type, statute, code, Shanker link | A1, A2, B31, B44 | Verified |
| One district; one Board; administrative districts levy no tax and receive no formula money | B1, B2, B5, B6, B8, A7 | Verified; "do not levy" follows from art. VIII, sec. 3 (B4) |
| No local base measured; formula divides an appropriation and does not set it | A20, A26, B4 | Verified; reading of the calculation sheet |
| Committee, Board, "may adopt" | A1, A2, B34, B35 | Verified |
| No vote found on Committee XIV; last vote September 2023 | A8, A9 | Verified; the Department's web page wording conflicts |
| EDN100 $1,322,980,068; formula line $1,144,759,117; other groups $178,220,951 | A24, A25 | Verified; the last figure is computed |
| $22,283,773 difference; $6 million of it documented | A20, A25, D3 | Computed; the rest is an open question |
| Who is counted; prekindergarten exclusion | A2, A20 | Verified |
| Tentative and official counts; enrollment reserve | A7, A19, A21, A22 | Verified; meaning of the reserve inferred from the file |
| Base funding table and purpose; average salaries | A11, A20, D5, D8 | Verified; D5 is a recommendation |
| $6,008.81; weights; amounts; counts | A20 | Verified; division repeated |
| How each group is counted | A7, A10, A11, A13, A14, A21, D1, D4, D8 | Verified; the low-income definition is from 2013 and secondary |
| Hanalei example | A20, A21, A22 | Computed line by line; $1,611,006.69 against $1,611,007 |
| All 255 schools within $2,040; largest shortcut gap $113,940; average English learner weight | D2, A20 to A22 | Computed; labeled on the page as inferred |
| Recounts, 75 and 50 percent; Waiahole and Hanalei | A12, A15, A16, A23, D6, D15 | Verified; 50 percent rate is from 2017 slides |
| Supplements and reserve fund | A7, D3 | Verified |
| 70 percent and 6.5 percent rules; plans; councils; appeals; average salaries; carryover | A3, A4, A6, A12, A16, A17, D7, D14 | Verified; no compliance report found |
| Table of money outside the formula; 47.4 percent | A16, A24, A25, A7, D9, D17 | Verified; $219,515,078 is EDN150 less the per-pupil allocation |
| Benefits and debt service in another agency | A24 | Verified |
| Charter schools | A28, A29, A30 | Verified |
| NCES amounts, shares, chart; what local revenue is | B13, B14 | Verified; shares and per-student figures computed. Detail on local revenue is 2022-23 |
| General excise and use tax; 49.9 percent; no set-aside in 237-31 | B17, B18, D11 | Verified; share computed and limited to tax revenue |
| No property tax for schools | B4, B9, B14 | Verified; no current statute says it directly, and the page says so |
| Budget cycle; Act 175; spending restriction | A24, C13, D10 | Verified |
| Federal money; Impact Aid | B20, B21, B22 | Verified; the audit's higher Impact Aid spending figure is left off |
| School buildings | B24, B25, B28 | Verified |
| Timeline, 1840 to 2026 | B2 to B4, B9 to B11, B26, B27, B31, B32, B34, B37, B38, B41, C13, C17, C18, D1, D13 | Verified; 1965 change is secondary |
| Felix | C8 to C11, D16 | Verified; spending figures attributed to the State |
| City and County of Honolulu | C6, C7 | Verified |
| Clarabal; OHA | C1 to C4, C12, B3 | Verified; settlement is news only and labeled |
| McDermott | C14, D12 | Verified; unpublished, and labeled |
| Search coverage under "Key cases" | Part C coverage note | Verified; volume 140 ends October 11, 2017 |
| What to watch | B30, B42, B43, A1, A23 | Verified |
