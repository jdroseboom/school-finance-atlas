# Arizona claim table

Page: `src/content/states/arizona.md` (published) · Source packet: `research/arizona/sources.md`

## Progress

- 2027-01-02: branch `arizona` created from `main` (480707f), level with `origin/main`. No other state's work was checked out.
- 2027-01-02: statute download started from www.azleg.gov with `dl/leg.sh`, one request every 120 seconds. Add lines to `dl/queue.txt` to fetch more; run only one copy.
- 2027-01-02: scope and the Chrome page list approved by the owner.
- 2027-01-02: Department of Education reports read in the owner's Chrome for five districts and one charter school. Young Elementary (42 students) chosen as the small, isolated rural district. Part D of the packet written with `mk_d.py`: 209 quotes, 0 missing.
- 2027-01-02: formula rebuilt (`rebuild.py`) for all five districts. State aid matches the December 21, 2026 reports within one cent. The charter school matches within $3.
- 2027-01-02: researchers started on part A (formula, current figures), part B (revenue, history) and part C (courts). The main session quotes the statutes that arrive after they finish.
- 2027-01-02: one report outside the approved list opened by mistake (a charter school's estimated counts, charterestimatedcounts.azed.gov). Closed unread, not used.
- 2027-01-02: parts A (127 quotes), B (144), C (116) and D (209) finished with 0 missing. Part E holds the statutes read by the main session. `dl/join.sh` joins them into `sources.md`; edit the parts, not the joined file.
- 2027-01-02: correction. The expenditure limit approval for fiscal year 2027 is S.C.R. 1042 of the 2025 session, not a 2026 act.
- 2027-01-02: page drafted, `in-review`. OpenJurist returned 403 for the 1994 opinion and was not tried again.
- 2027-01-02: checks. lay-reader, both retellings mostly correct, fixes made. link-checker, 40 links good, 25 on sites that refuse scripts or ask for slow requests not tested. Page and all 17 pop-ups viewed at desktop and phone widths; home map and page map good.
- 2027-01-02: the owner opened four documents in Chrome; the main session read them in its own tabs. Glendale final judgment (all 6 pages), Roosevelt (the 24-page lead opinion) and Shofstall (all). Packet E23.
- 2027-01-02: corrections from those originals. (1) The eight months ran from the March 2026 order unless an appellate court granted a stay; the page had said they began only if the ruling stood. (2) The judge declined three claims, not two. (3) The Roosevelt lead opinion questioned Shofstall's test and left the question open; C1 (an article) says it overturned it, and the page no longer does. (4) The Roosevelt holding concerned the funding system as the cause of building differences. (5) The 1973 legislature had already repealed the old funding law.
- 2027-01-02: Court of Appeals, Division One, active civil list and the Supreme Court's index by lower court read in Chrome. The Glendale appeal was not found by name; its status is an open question.
- 2027-01-02: correction from A.R.S. 41-5711 and 41-5741. A district qualifies for new space below 80 square feet per student through sixth grade; 90 is the amount the state pays for. The page had used 90 for both.
- 2027-01-02: the owner chose to publish without the remaining statute checks; the downloads were stopped. Not read: A.R.S. 42-5010, 42-5010.01 and 42-5029 (school sales tax), 15-482 (special program overrides), Ariz. Const. art. 9 section 18 (1 percent cap), S.C.R. 1042 (2025) and Laws 2026, ch. 135. The page relies on the court opinions, JLBC reports and other statutes it cites for those points. The part files stay on this computer; `sources.md` is the committed packet.
- 2027-01-02: signed by the owner and published.

## Owner decisions

- 2027-01-02, scope approved as proposed.
  - Year: fiscal year 2027 (2026-27). NCES shares for 2023-24.
  - Full treatment: the formula in four steps (count and weight students; base support level; add transportation and additional assistance; subtract the qualifying tax rate); budget limits, overrides, bonds and who votes; the aggregate expenditure limit and its waivers; charter schools; Empowerment Scholarship Accounts; Proposition 123 and the land trust; capital funding and the 2025 and 2026 rulings.
  - Short passages or folds: Classroom Site Fund, homeowner's rebate and 1 percent cap, desegregation levies, career technical districts, one-time supplements, online instruction, small schools, weights table.
  - Districts: Glendale Elementary (worked in full; low property wealth to be confirmed), Scottsdale Unified (no equalization aid), Mesa Unified, Tucson Unified (desegregation levy), and one small, isolated rural district to be picked from the state's reports.
  - Pop-ups, each subject to confirmation: Shofstall (1973), Roosevelt (1994), Cave Creek (2013), Fann (2021), Glendale Elementary (2025-26). Timeline only: Hull v. Albrecht (1997 and 1998).
  - What to watch: the Glendale appeal, Proposition 123 renewal, the expenditure limit after FY 2027, ESA proposals, the 2027 session; one line on Proposition 320.
- 2027-01-02, Chrome: the owner allowed reading and downloading these pages only. schoolfinancereports.azed.gov: BSA-55 and BUDG-25 for the example districts, a payment report for one charter school, State Reports (statewide equalization, aggregate expenditure limit). www.azed.gov: FY 2027 School Finance updates, budget forms and instructions, ESA program page and latest quarterly report. apps.azleg.gov, only where the public copy is missing: H.B. 4163, the general appropriations act and the expenditure limit waiver (2026), the Proposition 123 acts (2015), and any act a quoted statute depends on. www.aztreasury.gov: land trust distribution page. Other blocked pages need a new yes.
- By hand (owner): the Glendale final judgment, documentcloud.org/documents/27773142, to be saved to `dl/`.

## Cautions

- The Glendale Elementary example is the *elementary* district, also the lead plaintiff in the capital funding suit. Do not confuse the two uses.
- Do not print Young Elementary's special education counts: the district has 42 students.
- Budget limits in BUDG-25 use the count at budget time; aid in BSA-55 uses November counts. The two reports do not share one base support level.
- Additional assistance per student did not rise 2 percent for districts in FY 2027. Only the charter amount did.

## Leads found while scoping (search excerpts; read the document before using any)

- FY 2027 K-12 budget act: H.B. 4163 (2026), signed version's summary is on azleg.gov. Base level from $5,113.26 to $5,215.53.
- Qualifying tax rates, FY 2027: $3.0256 and $1.5128 (JLBC, March 2026; A.R.S. 41-1276).
- JLBC education section, FY 2027 Appropriations Report: https://www.azjlbc.gov/27ar/ade.pdf
- Scottsdale Unified's FY 2027 budget file shows $0 equalization assistance. Cave Creek Unified's shows none either.
- Proposition 320 (60 percent on direct instruction) was defeated November 3, 2026.
- Glendale Elementary v. State: legislative leaders appealed in March 2026. KJZZ reported in October 2026 that the Court of Appeals was hearing arguments. No ruling found yet.
- Department of Education district reports (BSA-55, BUDG-25): https://schoolfinancereports.azed.gov/

## Sites tested, 2027-01-02

| Site | Result |
|---|---|
| www.azleg.gov | Open, 120 seconds between requests |
| www.azjlbc.gov, www.azauditor.gov, www.azcourts.gov, apps.azcourts.gov | Open |
| www.azed.gov, schoolfinancereports.azed.gov, www.aztreasury.gov, azsos.gov | Refuse scripts (403). Listed pages read in the owner's Chrome |
| azdor.gov, www.documentcloud.org, apps.azleg.gov, static.case.law | Disallowed by robots.txt |
| law.justia.com | Refuses scripts (403) |

## Claim table

"Quoted" means the packet holds the passage. "Computed" means the Atlas calculated it from quoted figures; `rebuild.py` repeats the formula.

| Claim on the page | Packet | Status |
|---|---|---|
| **Step 1** | | |
| Average daily membership over 100 days; kindergartners and preschoolers count half | A17, E14 | Quoted |
| Grade weights, added weights, small and isolated weights | A18, A17 | Quoted |
| Glendale's count by group | D1 | Computed from quoted rows |
| Low-income weight worth about $115; grade weight about $6,040 | A17, A18 | Computed |
| **Step 2** | | |
| Base level $5,215.53; 2 percent or inflation, whichever is less | A17, A1, E15 | Quoted |
| Teacher experience index, never below 1.00 | A18, E16 | Quoted |
| Glendale's base support level, with $44,500 for the audit | D1 | Quoted; rebuilt |
| **Step 3** | | |
| Route miles, 180 days, $3.07 and $2.52 | A19, D15 | Quoted |
| Additional assistance amounts; prior-year count; textbooks | A21, A17 | Quoted |
| **Step 4** | | |
| Assessment ratios 10 and 15.5 percent | E12, A1 | Quoted |
| Qualifying tax rates; aid is the difference; none if the levy exceeds the base | A4, A22 | Quoted |
| Five districts: counts, value, base, local share, aid | D1 to D5 | Quoted; per-student amounts computed; rebuilt within 1 cent |
| Aid cannot exceed the appropriation | A22 | Quoted |
| **Budget limits** | | |
| What makes up the general budget limit | A20 | Quoted |
| Glendale's budget parts add to $76,702,444 | D6 | Quoted; sum checked |
| Transportation above the formula is a local tax | E11, E18 | Quoted |
| Override kinds, 15, 5 and 10 percent, seven years, step-down, very small districts | B35, E8 | Quoted |
| Bonds: purposes, voters, November, 20 and 10 percent | E6, E7 | Quoted |
| 90 districts, $855.0 million in overrides | A10 | Quoted |
| 29 cents and $1.92 per $100; about $1,200 per student | D1, D2, D6, D7 | Computed |
| Desegregation taxes and amounts | C21, D7 to D9, E20 | Quoted |
| Small school adjustment | D10, E19 | Quoted |
| **Aggregate expenditure limit** | | |
| How it is set; two-thirds; one year at a time; March 1; equal percentage cut | E1, E2 | Quoted |
| Fiscal year 2027 limit, amount over, Glendale's share | D11 | Quoted |
| Approvals, 2022 to 2027 | B10, B11 | Quoted |
| $796 million from the sales tax in 2022 | B8, B4 | Quoted |
| **Charter schools and accounts** | | |
| Two parts; no taxes or bonds; Legacy Traditional, Mesa | E9, D12 | Quoted; per-student amount computed |
| Account rules; 90 percent; enrollment; cost | E5, D13, D14, A1, A10 | Quoted |
| What the state pays by setting, fiscal year 2024 | E10 | Quoted |
| 60.2 percent came from public schools | A11, D13 | Quoted |
| **Buildings** | | |
| Oversight Board, guidelines, new schools, renewal grants | A12, E24 | Quoted |
| 2025 findings | C14 | Quoted |
| 2026 judgment, 90-day hold, eight months, appeal | C15, C16, C17 | Quoted from secondary sources; judgment not read |
| Whether the order is in force | C17, C18 | Not established; the page says so |
| **Money** | | |
| Formula sources and uses | A1 | Quoted; shares computed |
| Late payment of $800,727,700 | A1, D15 | Quoted |
| Primary and secondary taxes; rate falls as values rise; rebate; 1 percent cap | A5, A4, A1, E21 | Quoted |
| Proposition 123: 6.9 percent, return to 2.5 percent, $285,626,000, $75,000,000 | B15, B16, E4, A1 | Quoted |
| NCES shares | A16 | Quoted; shares computed |
| **Cases and timeline** | | |
| Shofstall, Roosevelt | E23, C2, C3 | Opinions read; the 3 to 2 vote rests on C2 |
| Glendale final judgment | E23, C-part news items | Quoted from the judgment; the early November 2026 date is computed |
| Hull 1997 and 1998; Students FIRST | C3, C4, B3 | Quoted |
| Cave Creek; 2014 reset; settlement | C6, C7, C8, B2 | Quoted |
| Fann and the 2022 ruling | C11, C12 | Quoted |
| Glendale | C14 to C19 | Quoted |
| Accounts 2011, 2013, 2018, 2022; Niehaus; Cain | B4, B22, B23, C20, A1 | Quoted |
| 2022 formula increase | B6 | Quoted |
| **What to watch** | B17 to B20, B31 to B34, C18 | Secondary sources, labeled |
