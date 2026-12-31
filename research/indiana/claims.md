# Indiana claim table

Page: `src/content/states/indiana.md` · Source packet: `research/indiana/sources.md`

## Progress

- 2026-12-29: branch `indiana` created from `main` (fb8c42f). Tree clean except the expected `dl/` folders. No other session or uncommitted edits.
- 2026-12-29: robots.txt read for each site and pages tested (table below). Downloads go through `dl/get.py` (copied from Massachusetts). `dl/pdfrows.swift` reads PDF tables by position; `dl/cands.py` and `dl/cb.py` read the state's district data.
- 2026-12-29: `rebuild.py` rebuilds the FY 2026 basic grants from the state's counts. All 376 state grants add to the printed $7,543,734,063. 372 of 375 rebuilt grants are within $2; Griffith is off by $2.05, Tipton by $2.27 and South Bend by $935.21. Indianapolis is exact.
- 2026-12-29: titles 5, 6 and 20 (sections needed) and constitution art. 8 § 1 and art. 10 § 1 read in the owner's Chrome and saved in `source-text/`.
- 2026-12-29: researchers started on part A (formula and grants), part B (taxes, history, control) and part C (courts). Join the parts only after all three report.
- 2026-12-29: `dl/cb92.sh` is downloading the 2026 tax cap report for all 92 counties. It skips files it already has, so it can be run again.
- 2026-12-29: all three researchers reported. Packet joined with `dl/join.py` (run `dl/partd.py`, `dl/addsrc.py`, then `dl/join.py`) and read by the main session. Every quote matches its saved text.
- 2026-12-29: 2026 tax cap reports read for all 92 counties and 290 districts. The operations credits add to $474,814,359, the same as the state's own report of December 1, 2026.
- 2026-12-29: news reports, not a court document, say a judge struck down the part of the 2025 property tax act that closes Union School Corporation (October 23, 2026) and that the state has appealed to the Indiana Supreme Court. Use under "What to watch", labeled secondary.
- 2026-12-29: owner asked for the page on the Illinois model (short opening, steps named for the idea, one equation, a box for the tax caps). Full draft written; earlier scope choices kept in compact form.
- 2026-12-29: lay-reader's retelling was right on all five points (formula, who pays, caps, courts, one more dollar). Notes applied: tax cap losses now shown apart from other credits, the debt rule explained, terms defined. `check_figures.py` recalculates the Atlas's own figures.
- 2026-12-29: link-checker: 35 of 35 scripted links work; 39 of 39 code section links match the saved text. Not requested by script: iga.in.gov and static.case.law (read in the owner's Chrome). Two gaps in the source list fixed.
- 2026-12-29: owner approved in-review. Next: commit, merge, push (each needs the owner's yes), then draft J.
- 2026-12-30: open questions rechecked (packet Part Z). The Supreme Court's order in No. 26S-PL-430 added: argument March 10, 2027.

## Current year (from opened sources)

- Fiscal year (FY) 2027 is July 1, 2026 to June 30, 2027. House Enrolled Act (HEA) 1001 of 2025, State Budget Agency's copy: tuition support $9,370,000,000 for FY 2026 and $9,650,000,000 for FY 2027.
- Foundation amount $6,967 (FY 2026), $7,071 (FY 2027). Complexity multiplier $4,001, then $4,015. Special education: $11,634, $2,924, $550 and $3,812 for FY 2027.
- IC 20-43-1-1, as amended by HEA 1001 section 185: "This article expires June 30, 2027." Confirmed in the code.
- The basic tuition support steps (IC 20-43-6-3) subtract no local amount. The 2008 change is still to be sourced.
- The Indiana Department of Education (IDOE) FY 2026 tuition support report has every district's student counts and five grants (appendices A and D).

## Points to settle

- The budget act's extracted text runs struck and new words together. Quote the code, not the act.
- Indianapolis Public Schools' grant includes innovation network charter schools whose students are not in its own count. Do not show a grant per student for it until that is worked out.
- Per-student wealth from the levy workbook is wrong for districts in more than one county: `cands.py` keeps one county's value.
- Tax cap reports: "total" credits include the over-65 and the supplemental homestead credits, not only the 1, 2 and 3 percent caps. Debt service is marked "Protected".

## Owner decisions

- 2026-12-29, General Assembly site: Claude may read iga.in.gov in the owner's Chrome, only the code sections and acts the page needs, one page at a time, and save their text for quote checks. If the browser is refused, stop and list it.
- 2026-12-29, scope 1 (formula): the basic grant in full. Step 1 counting students, Step 2 foundation amount, Step 3 complexity, Step 4 adding the grants. Special education explained in text; career and technical, academic performance and non-English speaking grants in a table with folded rates. A short part, "Why there is no local share", with one paragraph and a timeline entry on the 2008 change.
- 2026-12-29, scope 2 (other topics): one full subsection on local property tax (operations and debt service funds, the caps with a worked loss, referendums, the 2025 act's changes in a folded table by start date). Vouchers and scholarship accounts, and charter schools: short parts with folds. Buildings, pensions and state control: a paragraph each.
- 2026-12-29, scope 3 (districts): Hammond (worked in full), Gary, Carmel Clay, Randolph Southern, Indianapolis (with a note that its grant includes charter schools counted separately).
- 2026-12-29, scope 4 (cases): no case subsection. Pop-ups, timeline, and a sentence or two in the "Key cases" introduction. Key cases to be proposed after the packet is checked.
- 2026-12-29, court opinions: Claude may open three opinions (Bonner, Nagy, Meredith) at static.case.law in the owner's Chrome and save their text. Done.
- 2026-12-29, key cases: Bonner (2009), Nagy (2006), Meredith (2013) and Hoagland (2015) get pop-ups. Lake Central (1987) is a timeline entry only (secondary source). Union School Corporation goes under "What to watch". The $1 building suits are left out.

## Sites tested 2026-12-29

| Site | Result | Use |
|---|---|---|
| iga.in.gov (code, acts, fiscal notes) | **Refuses scripts:** the same 691-byte JavaScript page for every address, including robots.txt. Not tried again | The owner's Chrome only, with permission (opens there) |
| www.in.gov (doe, dlgf, sba, courts) | Open. robots.txt bars nothing, no delay | Budget act, tuition support reports, levies, tax cap reports, referendums, memos |
| eddata.doe.in.gov | Redirects to a sign-in page | None |
| gateway.ifionline.org | Open. No robots.txt (404) | Local budgets and levies |
| nces.ed.gov, www.schoolfinancedata.org | Open. NCES bars `/ccd/schoolsearch/` and `/ccd/districtsearch/` | Revenue shares, profile |
| law.justia.com, www.courtlistener.com | Refused (403) at robots.txt | None |
| public.courts.in.gov | Open. robots.txt bars parts of /MYCASE and /MyCase; check each link | Opinions |

## Claim table

| Claim on the page | Source | Status |
|---|---|---|
| Formula steps, foundation amounts, complexity figure, no local subtraction | A4 to A6 (code), A18 | Verified |
| Student counts and grants by district and statewide | A18, D1 | Verified; averages are the Atlas's |
| Complexity index for four districts | D1 | Worked out by the Atlas; lands on whole students |
| State took over the local part January 1, 2009 | A14, B4 | Verified |
| A voter-approved tax does not lower state money | Code, IC 20-46-1-18 (`m-ic20-2026.txt`) | Verified |
| Tax caps, protected debt, no make-up levy | B17 to B20, C23 | Verified |
| Operations losses, statewide and by district | B24, D2, D3 | Verified; caps and other credits split by the Atlas from the county reports |
| 133 of 190 operating referendums approved since November 2009 | B47 | The Atlas's count of the state's list |
| 2025 property tax act, by start date | B25 to B33 | Verified; two rows rest on agency memos |
| Vouchers, accounts, tax credits, charter grant | A19 to A26, A40 | Verified |
| Four key cases | C9, C18 to C20 | Verified; Hoagland from the court's excerpt |
| Vote on the tax caps, 72 to 28 percent | C3 | From an opinion later reversed on another point |
| Lake Central (1987) | C14 | Secondary only |
| Union School Corporation ruling and appeal | C21, C22 | News only |
