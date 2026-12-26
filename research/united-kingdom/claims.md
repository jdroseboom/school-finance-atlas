# United Kingdom claim table

Pages (drafted): `united-kingdom.md`, `england.md`, `scotland.md`, `wales.md`, `northern-ireland.md` in `src/content/countries/` · Branch: `united-kingdom`

## Progress

- 2026-12-23: read the project docs, `france.md` and the shared country code. Read only the first part of `illinois.md` and `research/france/claims.md`; reread both before drafting.
- 2026-12-23: `git status` showed only `research/hawaii/dl/`. The landing redesign edits are committed on `main` (7f52930), so nothing there is waiting on the owner.
- 2026-12-23: created this branch from `main`. Tested the sites (below).
- 2026-12-23: scope questions 1 to 4 answered (below).
- 2026-12-23: six source gatherers started (A England formula, B England other streams and UK level, C Scotland, D Wales, E Northern Ireland, F courts and history), writing `part-a.md` to `part-f.md`. The named `source-researcher` agent did not load because the session started outside this folder, so general agents follow its instruction file.
- 2026-12-23: map data checked. ONS "Countries (December 2025) Boundaries UK BUC", Open Government Licence v3.0. Required credit (ons.gov.uk licences page): "Source: Office for National Statistics licensed under the Open Government Licence v.3.0" and "Contains OS data © Crown copyright and database right [year]".
- 2026-12-23: Part B (UK level, England other streams) delivered; quote check rerun by the main session. Legal extents and regulation numbers still to be checked before drafting.
- 2026-12-23: Part A (England core formula) delivered, 85 quotes match; `rebuild.py` rerun by the main session. Derbyshire core schools block 2026-27 rebuilds to the published £645,419,246 (150 authorities match by the same rule). Growth total not checked against a published figure, and the one-school check tests only the minimum per pupil level. Sent back for a second pass on factors, regulations, de-delegation, block totals and a stronger one-school check.
- 2026-12-23: Part E (Northern Ireland) delivered, 202 quotes match; `rebuild.py` rerun by the main session. Ballyholme Primary: £2,277,399 calculated, £2,313,989 published; the £36,590 left needs unpublished inputs (floor area, salary protection, some pupil counts). The hand-transcribed Table 1 (E28) adds to its printed total; not yet compared with the page image.
- Northern Ireland cautions: no agreed 2026-27 budget on this date; use Final Opening unit values (E13), not the scheme annexes' Interim values; the formula scheme rests on the 2003 Order.
- 2026-12-23: Part A second pass delivered (A36 to A70), 190 quotes match and `rebuild.py` passes on rerun. No full one-school rebuild is possible in England: pupil-need counts, sparsity distance and premises amounts are not published by school. No published 2026-27 total for all four DSG blocks was found.
- 2026-12-23: Part D (Wales) delivered, 211 quotes match. The 79.5 percent delegated share is the researcher's arithmetic: individual schools budget £2,885,542,040 plus devolved non-ISB funds £363,339,441, over a summed £4,086,685,204. **Confirmed the same day** by the Welsh Government release the owner saved (D39): £4,087 million, £9,241 per pupil, 79.5 percent. Cite D39.
- Wales cautions: 2026-27 runs on the 2010 Regulations; WSI 2026/111 applies only to financial years from April 1, 2027 ("What to watch"). Do not report the £40 million school repairs money as enacted. The Schools Forums and Budget Statements regulations were read as made, so check amendments first.
- Wales rebuild: not possible for one school. The Vale of Glamorgan section 52 statement gives each school's total pupils, not the year groups, floor areas or additional learning needs counts its formula uses. The formula's own summary adds to £115.777 million before the post-16 grant.
- 2026-12-23: Part F (courts and history) delivered, 83 quotes match. No ruling on a school funding formula itself was found in any nation; the search was limited (log in Part F), so the page must say what was searched. Opened in official copies: AD v Hackney (Court of Appeal, 2020), ALR (High Court, 2025) and BYL (Court of Appeal, 2026) on private school VAT. KE and Hollow are known only as quoted in Hackney; Simone not opened at all.
- Case cautions: check Hackney's first-instance citation before use ("[2019] EWHC 9430" in the extraction). History quotes are mostly as enacted, not current law. Candidates sharing a year: 2019 (Hollow, Simone), 2025 (ALR, AB v Bristol, Integrated Education Fund), 2026 (BYL, ST v Carmarthenshire).
- 2026-12-23: Part C (Scotland) delivered, 117 quotes match. Scotland's distribution method rests on a 2018 parliamentary briefing; Pupil Equity Funding rate missing.
- 2026-12-23: parts joined into `sources.md` with cautions at the top; 974 quotes match, 0 missing. Part files deleted.
- 2026-12-23: Treasury B tables added to the packet (B41a) with the section 251 funding lines (B36); 984 quotes match, 0 missing.
- 2026-12-23: page drafted from the packet. `npm run check` passes. Quotation check: 3 lines flagged, none a problem (two differ only in punctuation marks, one is a section name).
- 2026-12-23: lay-reader pass done (general agent following the project file). Fixed: an ambiguous sentence on compulsory factors, undefined terms, missing links in the funding chain, a wrong 1944 link. Not done: flow diagrams for Scotland, Wales, Northern Ireland and Barnett (owner's call).
- 2026-12-23: viewed at 1280 and 375 pixels: header, facts box, diagram, tables, timeline. All 30 pop-up buttons open the right pop-up. France viewed at 375 pixels, unchanged.
- 2026-12-23: link check done (general agent). 167 addresses: 164 answered, none dead, no title mismatches. Three not requested: gov.wales (blocked; the owner opened that page and saved it) and two education.gov.scot pages (opened earlier when the packet was built). Four StatsWales links pointed to raw data and now point to the readable pages. Paragraphs inside PDFs and spreadsheets were not part of the link check.
- 2026-12-23: owner approved in-review; status set.
- 2026-12-23: owner chose to split the page: a UK page with a clickable map, plus one page for each nation. All five are `draft`; the earlier in-review approval covered the single page only.
- 2026-12-23: split done from the checked text. No pound amount was lost or added. New: "At a glance" for each page, four-step diagrams for Scotland, Wales and Northern Ireland, and court-search wording for each nation. Every pop-up opens the right entry, and no page overflows, at 1200 and 371 pixels. The seven addresses not in the earlier link check answered.
- 2026-12-23: `UnitedKingdomMap.astro` links each nation that has a visible page.
- **Publishing order:** publish all five pages together. The UK page links to the four nation pages, and each nation page links back to the UK page.
- 2026-12-23: owner approved the nation-page edits; made and checked. `[id].astro` shows the UK map on each nation page with that nation highlighted, and the breadcrumb reads Home / United Kingdom. `site.css` has hover, keyboard-focus and current-page rules for `.frmap--uk`. Checked on all five pages and France at 1200 and 375 px. Because the links run both ways, publish the five pages together.
- 2026-12-23: owner approved in-review for all five pages; set.  Edit the pages directly from here on; the scratch script that built them would reset them to draft.
- 2026-12-23: lay-reader pass on the five split pages done (two general agents following the project file). Fixed: undefined terms (devolved, academy, voluntary, grammar, integrated, ring-fenced and others), unclear nations, the 15-factor count, the three English protections (new table), the Northern Ireland pupil unit, and the needs-based factors in the Barnett formula. The UK page had given Wales's factor as a plain 5%; it is a transitional 5%, with 15% to follow (B1). No pound amount was added or lost. New packet sections F80 to F84.
- Lay-reader questions the sources read do not answer, left as gaps: why high needs deficits arose and how the other 10% is met (England); why the £173.45 difference (England); how £15 billion of spending relates to £18.3 billion of funding (Scotland); Pupil Development Grant rates and official purpose (Wales).
- Not done from the lay-reader notes: extra diagrams for the Barnett formula, Scotland's Step 2, the Welsh schools budget and the Northern Ireland split. No spending-per-pupil comparison across nations, because the definitions differ.
- **Next:** commit, merge, Draft J (International Guides menu) and STATUS.md, then push. Each needs its own yes.

## Owner decisions (2026-12-23)

| # | Question | Decision |
|---|---|---|
| 1 | Four nations | **Replaced 2026-12-23: a UK page plus four nation pages.** First decision: one page at `/countries/united-kingdom/`. England in full; a complete but shorter subsection for each other nation under the shared headings. |
| 2 | Schools and ages | State-funded primary and secondary schools, about ages 4 or 5 to 16, in full. Academies in the main England text. A high needs or additional support subsection for each nation. Short passages on early years, post-16 and private schools: how they are funded and where the boundary lies. |
| 3 | Year | 2026-27 for every nation, with the type of year (financial or academic) stated on every figure. Label any figure available only for an earlier year. 2027-28 goes under "What to watch". |
| 5 | Key cases | All five approved: KE v Bristol, Hollow v Surrey, Simone, AD v Hackney, BYL. The first three only once their judgments are read. |
| 6 | Revenue shares | One HM Treasury table (Country and Regional Analysis 2026, table A.13), 2025-26, all education, same definition for all four nations. Say that it covers more than schools and does not show who pays. Who pays is explained in the text. No per-pupil chart. |
| 4 | Header map | Static map of the four nations, each labeled, in the style of France's map. ONS boundary files, license terms to be checked, credit kept under the map. The shared-code change still needs its own approval. |

## Owner to open by hand

**Court judgments (National Archives Find Case Law), most needed first**
1. R (KE) v Bristol City Council [2018] EWHC 2103 (Admin)
2. R (Hollow) v Surrey County Council [2019] EWHC 618 (Admin)
3. Simone v Chancellor of the Exchequer and Secretary of State for Education [2019] EWHC 2609 (Admin)
4. AB v Bristol City Council; ES and JX v Devon County Council [2025] EWHC 893 (Admin)
5. Integrated Education Fund v Department of Education (Northern Ireland, about September 2025; citation unknown)
Citations come from search leads or from Hackney and are unverified until opened. Lower priority: DAT, ST v Carmarthenshire, Humphries, Milk Alliance (Part F).

**Wales (gov.wales), most needed first**
1. ~~"Local authority budgeted expenditure on schools: April 2026 to March 2027"~~ Done 2026-12-23 (D39).
2. Local Government Finance Report or settlement 2026-27: final funding floor, how the education assessment is made, whether the money is unhypothecated.
3. Local Authority Education Grant 2026-27: total, strands, conditions.
4. Pupil Development Grant 2026-27: rates and eligibility.
5. "Review of school spending in Wales" (Sibieta, October 2020) and "Review of the school funding formula" (February 2025): main findings.
Lower priority: consultation responses on the 2026 Regulations; Draft Budget and provisional settlement 2027-28; the NAHT Cymru written statement of December 11, 2026.

**England:** DfE funding service (owner, 2026-12-23: closed for Christmas, reopens 11am on December 30, 2026; recheck then), 2026-27 Dedicated Schools Grant (Derbyshire schools block before recoupment; national totals for four blocks). bills.parliament.uk: has the Education for All Bill been introduced?

**Scotland (gov.scot), most needed first:** Pupil Equity Funding national operational guidance 2026-27; Green Book 2026-27 (education lines and floors); Finance Circular 02/2026 (teacher-number conditions); Devolved School Management guidelines (2019). Full list with addresses at the end of Part C.

**Northern Ireland (eani.org.uk):** 2026-27 school budget statement and outturn statements (Ballyholme Primary).

## Key cases (owner approved all five, 2026-12-23)

KE, Hollow and Simone go in only once their judgments are saved and read.

All are England cases; none decides a school funding formula. Pop-ups: KE v Bristol (2018), Hollow v Surrey (2019), Simone v Chancellor (2019), AD v Hackney (2020), BYL v Chancellor (2026, private school VAT). Timeline only: ALR (2025). KE, Hollow and Simone go in only if the owner saves the judgments. Two share 2019, so each 2019 timeline entry needs its own `detail`. Left out: DAT (social care), Milk Alliance (early years), Drumragh and Cunningham (not funding rulings).

## Site tests (2026-12-23, plain requests)

**Refused (403):** gov.wales, senedd.wales, research.senedd.wales, business.senedd.wales, eani.org.uk (Education Authority, Northern Ireland), cosla.gov.uk, hansard.parliament.uk, committees.parliament.uk, researchbriefings.files.parliament.uk. (commonslibrary.parliament.uk and ifs.org.uk: refused in the owner's test, not retested.)

**gov.scot:** 202 with an empty page again, and for robots.txt too. No content is available to plain requests; treat as blocked.

**Court sites, robots.txt:**
- caselaw.nationalarchives.gov.uk answers, but its robots.txt disallows ClaudeBot, anthropic-ai and Claude-Web from the whole site. Do not use it for automated reading unless the owner decides otherwise after checking its terms. Terms not read.
- bailii.org disallows every case path (/ew, /uk, /scot, /nie, /wales and others) for all robots. Do not use it for automated reading.
- supremecourt.uk, scotcourts.gov.uk (except search queries) and judiciaryni.uk allow general access; judiciaryni.uk's file was read only in part.

**Crawl delays:** legislation.gov.uk 5 seconds; education-ni.gov.uk 5 seconds for ClaudeBot. GOV.UK disallows /search/all; its /api/search.json answered.

**Answered:** legislation.gov.uk, www.gov.uk, stats.gov.wales, audit.wales, wlga.wales, parliament.scot, spice-spotlight.scot, education.gov.scot, data.gov.scot, audit.scot, nao.org.uk, ons.gov.uk, geoportal.statistics.gov.uk, education-ni.gov.uk, finance-ni.gov.uk, nisra.gov.uk, niauditoffice.gov.uk, niassembly.gov.uk.

## Documents located, not yet read

- **England:** National funding formula tables 2026-27 (gov.uk, 2025-12-17); National funding formula 2027-28 (2026-11-19) and its tables (2026-12-09); Academies general annual grant allocation guides 2026-27; Local authorities: pre-16 schools funding (collection); School funding statistics 2025-26 (2026-01-29).
- **Northern Ireland:** Common Funding Scheme 2026-27; Final Opening Common Funding Formula Budgets for Schools 2026-27. Both linked from education-ni.gov.uk/articles/common-funding.
- **Wales:** School Funding (Wales) Regulations 2010 (wsi/2010/824) opens on legislation.gov.uk; amendments not checked. stats.gov.wales has education and finance topics.
- **Scotland:** SPICe Spotlight, "Provisional allocations to local authorities following the Scottish Budget" (2026-12-16); parliament.scot budget tool 26-27.
- **UK level:** Block Grant Transparency, October 2025 (gov.uk).

## Shared code

- **Made 2026-12-23, owner approved, uncommitted:** `src/pages/countries/[id].astro` looks up each country's map in one list instead of testing for France twice; `src/styles/site.css` has two `.frmap--uk` rules. New files: `src/components/UnitedKingdomMap.astro`, `src/ukmap.ts`, `src/data/uk-nations.json`. France's markup before and after is identical apart from dev-server line numbers. UK map checked at 1280 and 375 pixels.
- **Made 2026-12-23, owner approved, uncommitted:** a country may set its own `description` (`src/content.config.ts`, `[id].astro`). Without one, the old wording is used, so France is unchanged.
- `caseIdByYear` maps a year to one case, so two key cases in one year would share a pop-up. Decide once the cases are chosen.
- `scripts/check-content.mjs` requires the same six headings, so the nations sit under them as subsections.
- **Draft J:** `design-mockups/site.css` needs the same `.frmap--uk` rules, including hover, focus and current page, after the merge.
- `src/content/countries/united-kingdom.md` is a stub (`status: draft`), not page text.
- `research/united-kingdom/dl/` is not ignored by Git. Do not commit it.

## Claim table

One row per sentence or table row. "Support" names packet sections in `sources.md`: the sentence's own citation, or the next citation in the same paragraph. The quotes behind each section pass the quote check. A dash means the sentence carries no citation: a definition, a signpost, the Atlas's own arithmetic, or a search result (explained under "Uncited sentences").

**Uncited sentences.** "At a glance" restates claims cited below: A16, A25, C12, C15, D3, D8, E1 and E9. The court-search bullets rest on the search log in Part F. The Barnett line is the B1 formula in words. The Derbyshire and Ballyholme checks are `dl/a/rebuild.py` and `dl/e/rebuild.py`.

**Figure check, 2026-12-23.** Every pound amount on the page matches a packet figure by value, except seven sums made by the Atlas: six group lines in the Derbyshire formula table (they add to the published £657,326,525.55) and the Northern Ireland earmarked funds (£20.9 million + £91.4 million).

| Section | Claim | Support |
|---|---|---|
| United Kingdom: At a glance | The United Kingdom has no single system for funding schools. | - |
| United Kingdom: At a glance | Education is a devolved responsibility: the UK Parliament has passed it to separate governments in Scotland, Wales and Northern Ireland. | - |
| United Kingdom: At a glance | Those three nations and England each fund schools under their own laws and by their own methods. | - |
| United Kingdom: At a glance | The UK government runs school funding only for England. | - |
| United Kingdom: At a glance | It pays a block grant to each of the other three governments, which decide how much goes to schools. | - |
| United Kingdom: At a glance | This page covers what the four nations share, sets their systems side by side and links to a guide for each: | - |
| United Kingdom: At a glance | England: a national formula for grants to local authorities, and 152 local formulas for schools (a local authority is the council responsible for education in its area) | - |
| United Kingdom: At a glance | Scotland: 32 councils that set school budgets from their general funding | - |
| United Kingdom: At a glance | Wales: 22 councils that each set a formula within national regulations | - |
| United Kingdom: At a glance | Northern Ireland: one common formula for nearly every state-funded school | - |
| United Kingdom: How the money is allocated | There is no United Kingdom school funding formula and no United Kingdom school budget. | - |
| United Kingdom: How the money is allocated | The table compares who decides in each nation. | - |
| United Kingdom: How the money is allocated | Each nation's page follows the money from government to a school's budget. | - |
| United Kingdom: How the money is allocated | In the table, a maintained school is a state-funded school that a council maintains, and an academy is a state-funded school in England run by a trust under an agreement with the UK government. | - |
| United Kingdom: How the money is allocated | Northern Ireland's Education Authority is a single public body for the whole nation. | - |
| United Kingdom: How the money is allocated | England / School Standards and Framework Act 1998, Part II, Chapter IV; 2026 finance regulations; Academies Act 2010 / The Department for Education sets a national formula for grants to local authorities. Each local authority sets a local formula for schools. / The local authority for maintained schools; the Department for Education, using the local formula, for academies | D1, A10, A9 |
| United Kingdom: How the money is allocated | Scotland / Education (Scotland) Act 1980; Standards in Scotland's Schools etc. Act 2000, s. 8 / Each council / The council | C1, C4 |
| United Kingdom: How the money is allocated | Wales / School Standards and Framework Act 1998, Part II, Chapter IV; School Funding (Wales) Regulations 2010 / Each council, within the regulations / The council | D1, D3 |
| United Kingdom: How the money is allocated | Northern Ireland / Education and Libraries (Northern Ireland) Order 2003, Part II / The Department of Education / The Department of Education calculates it; the Education Authority pays it | E1 |
| United Kingdom: How the money is allocated | The Atlas's guides cover state-funded schools for pupils aged about 4 or 5 to 16. | B45 |
| United Kingdom: How the money is allocated | They say "state-funded" and not "public" because the American meaning of "public school" does not carry over. | B45 |
| United Kingdom: How the money is allocated | A government manual for England and Wales notes that some independent schools, which are financed by fees, "are 'public schools'" (Valuation Office Agency). | B45 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | Each devolved government "will determine the allocation of funding" across its own responsibilities, education among them (HM Treasury, Statement of Funding Policy). | B1 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | The UK government pays each devolved government a block grant out of money voted by the UK Parliament (Scotland Act 1998, s. 64; Government of Wales Act 2006, s. 118; Northern Ireland Act 1998, s. 58). | B3, B4, B5 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | The grant is not divided by service, and no part of it is fixed for schools. | B1, B3, B4, B5 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | The Barnett formula sets how each grant changes. | B1, B3, B4, B5 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | When the UK government changes planned spending in England on a service that is devolved elsewhere, each devolved government's grant changes by: | B1, B3, B4, B5 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | *change in UK department spending × how far the service is devolved × population share* | - |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | Education counts as 100% devolved for all three nations. | B1 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | The population share compares each nation with England: Scotland's population is 9.52% of the size of England's, Wales's is 5.49% and Northern Ireland's is 3.33% (Statement of Funding Policy, Annex A). | B1, F70 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | The result is then raised for two nations by a needs-based factor. | B1, F70 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | For Wales the factor is to be 15% in the end, but it is 5% while the Welsh Government's funding remains above 115% of the equivalent funding per head in England. | B1, F70 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | For Northern Ireland it is 24% while the block grant per head is below 124% of the equivalent in England, and 5% while it is above (Statement of Funding Policy, paras. 3.19-3.23). | B1, F70 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | The Statement lists no such factor for Scotland. | B1 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | So a rise in school spending in England increases the block grants, but the devolved governments need not spend the increase on schools. | B2 |
| United Kingdom: The block grants to Scotland, Wales and Northern Ireland | They "have freedom to make their own spending decisions," and they also raise money from their own taxes, charges and borrowing (HM Treasury, 2025). | B2 |
| United Kingdom: Where the money comes from | Total education spending, one definition. HM Treasury, the UK finance ministry, reports public spending on education in each nation by the same definition. | B41 |
| United Kingdom: Where the money comes from | The figures cover all public education spending, from early years to universities and research, so they are much larger than school funding (table B). | B41a |
| United Kingdom: Where the money comes from | The table is for the 2025-26 financial year (Country and Regional Analysis 2026, table A.13): | B41 |
| United Kingdom: Where the money comes from | England / £100,093,000,000 / £6,986,000,000 / £107,079,000,000 | B41 |
| United Kingdom: Where the money comes from | Scotland / £10,633,000,000 / £1,345,000,000 / £11,978,000,000 | B41 |
| United Kingdom: Where the money comes from | Wales / £5,595,000,000 / £580,000,000 / £6,174,000,000 | B41 |
| United Kingdom: Where the money comes from | Northern Ireland / £4,124,000,000 / £436,000,000 / £4,560,000,000 | B41 |
| United Kingdom: Where the money comes from | The table does not show who paid. | B41a |
| United Kingdom: Where the money comes from | The amounts are rounded to the nearest million, so rows may not add exactly. | B41a |
| United Kingdom: Where the money comes from | The Treasury also publishes a split by level of education. | B41a |
| United Kingdom: Where the money comes from | The Atlas does not use it, because the nations report levels differently and England records all central government spending on academies, including primary academies, as secondary (table B, notes 1 and 3). | B41a |
| United Kingdom: Where the money comes from | No official table was found that shows, for all four nations, how much of school funding comes from UK, devolved and local sources. | B41a |
| United Kingdom: Where the money comes from | In outline: | B41a |
| United Kingdom: Where the money comes from | England: the UK government pays almost all of the cost, through a grant to local authorities called the Dedicated Schools Grant (Department for Education, councils' planned spending). | B36 |
| United Kingdom: Where the money comes from | Scotland: councils pay from general funding made up of Scottish Government grant, business rates (a tax on business property) and council tax (a tax on homes) (Scottish Parliament Information Centre, 2026). | C12, C38, C39 |
| United Kingdom: Where the money comes from | Wales: councils pay mainly from Welsh Government grant, redistributed business rates and council tax (Welsh Government). | D39 |
| United Kingdom: Where the money comes from | Northern Ireland: the Department of Education pays from its budget. | E41 |
| United Kingdom: Where the money comes from | A property tax called the regional rate helps pay for education and other central services (nidirect). | E41 |
| United Kingdom: Where the money comes from | Each nation's page gives the amounts. | - |
| United Kingdom: Private schools and tax | Private schools throughout the United Kingdom have had to charge value-added tax (VAT) at 20% on fees since January 1, 2025 (HM Revenue and Customs; Finance Act 2025, s. 47). | B47, B46 |
| United Kingdom: Private schools and tax | The tax goes to the UK government. | B49, B50 |
| United Kingdom: Private schools and tax | In England, private schools that are charities have also lost their reduction in business rates since April 2025 (Non-Domestic Rating (Multipliers and Private Schools) Act 2025, s. 5; UK government). | B49, B50 |
| United Kingdom: Reform history | The timeline below covers only events that applied to more than one devolved nation or to the whole United Kingdom. | - |
| United Kingdom: Reform history | Each nation's page has its own history. | - |
| United Kingdom: Reform history | Select an event to read more. | - |
| United Kingdom: Key cases | The case below was decided by the Court of Appeal of England and Wales. | - |
| United Kingdom: Key cases | It concerns a tax that applies across the United Kingdom, and it does not decide how any nation funds its state schools. | - |
| United Kingdom: Key cases | The Supreme Court has heard a further appeal. | - |
| United Kingdom: Key cases | No ruling was found, in any of the four nations, that decides whether a school funding formula is lawful. | - |
| United Kingdom: Key cases | Each nation's page says what was searched; for the UK Supreme Court, only the pages for two appeals were read. | - |
| United Kingdom: Key cases | Select the case, here or on the timeline above, to read what was decided and what changed in funding. | - |
| United Kingdom: What to watch | VAT on private school fees. The Supreme Court heard two linked appeals on December 1 and 2, 2026, and had not given judgment as of December 23, 2026 (UKSC/2026/0045; UKSC/2026/0056). | F6, F7 |
| United Kingdom: What to watch | Spending. The UK government's Budget 2026 added £600,000,000 for Scotland, £450,000,000 for Wales and £270,000,000 for Northern Ireland through the Barnett formula, for all services, over the current spending review period, the years for which the UK government has already set departments' budgets. | W1 |
| United Kingdom: What to watch | The next review of UK government spending is due in 2027 (Budget 2026). | W1 |
| United Kingdom: Timeline 1978 | United Kingdom: the Barnett formula was first used to adjust spending in Scotland, Wales and Northern Ireland when spending changed elsewhere. | B1 |
| United Kingdom: Timeline 1998 | Scotland, Wales and Northern Ireland: three devolution Acts provided for UK government payments to new devolved institutions. | F71, F40, F72 |
| United Kingdom: Timeline 2025 | United Kingdom: private school fees became subject to value-added tax (VAT) at 20%. | B47, F4, B46 |
| United Kingdom: Timeline 2026 | United Kingdom: the Court of Appeal upheld the law applying VAT to private school fees (BYL v Chancellor of the Exchequer). | F5 |
| United Kingdom: Key cases | R (BYL) v Chancellor of the Exchequer: summary, detail and effect | F5, F6, F7 |
| England: At a glance | England funds its schools through two layers of formula. | - |
| England: At a glance | A national formula, set by the UK government's Department for Education, decides most of what each local authority receives for mainstream schools (ordinary primary and secondary schools, not special schools) through the Dedicated Schools Grant. | - |
| England: At a glance | Each of the 152 local authorities then sets its own formula, within national limits, which decides what each school receives. | - |
| England: At a glance | Schools run by local authorities are paid by them. | - |
| England: At a glance | Academies, which are run by trusts outside local authority control, are paid by the Department on the basis of the same local formula. | - |
| England: At a glance | The UK government pays almost all of the cost. | - |
| England: At a glance | Support for pupils with complex special educational needs is funded separately, and some local authorities have run up large deficits on it. | - |
| England: How the money is allocated | This page covers state-funded schools in England for pupils aged about 4 or 5 to 16. | B45 |
| England: How the money is allocated | It says "state-funded" and not "public" because the American meaning of "public school" does not carry over: some private schools, which charge fees, "are 'public schools'" by name (Valuation Office Agency manual for England and Wales). | B45 |
| England: How the money is allocated | England is one of the four nations of the United Kingdom. | B45 |
| England: How the money is allocated | The others are Scotland, Wales and Northern Ireland. | B45 |
| England: How the money is allocated | Each has its own system, and the United Kingdom page compares them. | B45 |
| England: How the money is allocated | Unless a passage says otherwise, figures are for the 2026-27 financial year, which runs from April 1 to March 31. | - |
| England: How the money is allocated | An academic year runs from September to August, and the page says so where a figure uses it. | - |
| England: How the money is allocated | Amounts are written in full, and many official sources round them, so a figure ending in several zeros is usually a rounded one. | - |
| England: How the money is allocated | England has two main kinds of state-funded school. | A1 |
| England: How the money is allocated | A maintained school is maintained by a local authority, the council responsible for education in its area (School Standards and Framework Act 1998, s. 45). | A1 |
| England: How the money is allocated | An academy is run by an academy trust, an organization separate from the local authority, under an agreement with the Secretary of State for Education, the UK government minister responsible for schools in England (Academies Act 2010, s. 1). | A9, B8, D31 |
| England: How the money is allocated | Both are paid for through the same grant and the same local formula, by different routes. | A1, A9 |
| England: How the money is allocated | Diagram: England, four steps | A16, A21, A11, A12, A64 |
| England: Step 1: The national funding formula | The UK government sets each department's budget in periodic spending reviews (Statement of Funding Policy, para. 3.15). | B1 |
| England: Step 1: The national funding formula | The Department for Education announced the 2026-27 school amounts on December 17, 2025 (Department for Education). | A62 |
| England: Step 1: The national funding formula | The schools national funding formula is set by the Department for Education. | A16 |
| England: Step 1: The national funding formula | It calculates an amount for every mainstream school, but in 2026-27 that amount is not the school's budget: "responsibility for deciding local funding formulae rests with local authorities" (national funding formulae 2026 to 2027). | A16 |
| England: Step 1: The national funding formula | The national formula decides how much grant each local authority receives. | A16 |
| England: Step 1: The national funding formula | The formula adds together the factors in this table. | A17 |
| England: Step 1: The national funding formula | In England, primary education runs from Reception (age 4 to 5), the first year of school, to Year 6, and secondary education to age 16 runs from Year 7 to Year 11. | A17 |
| England: Step 1: The national funding formula | Key stage 3 is Years 7 to 9 and key stage 4 is Years 10 and 11. | A17 |
| England: Step 1: The national funding formula | Values are for the 2026-27 financial year (national funding formulae 2026 to 2027). | A17 |
| England: Step 1: The national funding formula | Basic entitlement / Every pupil / £4,064 / £5,686 (key stage 3); £6,410 (key stage 4) | A17 |
| England: Step 1: The national funding formula | Free school meals / Each pupil recorded as eligible now / £505 / £505 | A17 |
| England: Step 1: The national funding formula | Free school meals, past six years / Each pupil recorded as eligible now or at any time in the past six years / £1,210 / £1,725 | A17 |
| England: Step 1: The national funding formula | Area deprivation / Each pupil living in one of the six more deprived bands of small areas, measured by the Income Deprivation Affecting Children Index / £240 to £700 / £345 to £970 | A17 |
| England: Step 1: The national funding formula | Low prior attainment / Each pupil who did not reach the expected level in the assessment at the end of Reception (primary) or of Year 6 (secondary) / £1,200 / £1,825 | A17 |
| England: Step 1: The national funding formula | English as an additional language / Each pupil whose first language is not English and who entered state education in England in the past three years / £610 / £1,630 | A17 |
| England: Step 1: The national funding formula | Mobility / Each pupil who joined at a non-standard time in the past three years, counting only those above 6% of the school's pupils / £985 / £1,415 | A17 |
| England: Step 1: The national funding formula | Lump sum / Every school / £152,700 / £152,700 | A17 |
| England: Step 1: The national funding formula | Sparsity / Small schools far from an alternative / Up to £58,600 / Up to £85,200 | A17 |
| England: Step 1: The national funding formula | Premises / Business rates, split sites, private finance contracts and exceptional circumstances / Varies by school / Varies by school | A17 |
| England: Step 1: The national funding formula | The basic entitlement distributes 74.1% of the formula's money (national funding formulae 2026 to 2027). | A17 |
| England: Step 1: The national funding formula | Several factors have further rules: | A17 |
| England: Step 1: The national funding formula | Counting pupils with additional needs. The formula takes the proportion of a school's pupils who qualify for each factor and applies it to the school's pupil count (technical note, 2026 to 2027). | A49 |
| England: Step 1: The national funding formula | The secondary low prior attainment count is weighted by year group, because the share of pupils reaching the expected standard has changed over time (technical note). | A52 |
| England: Step 1: The national funding formula | Sparsity. A school must pass two tests: distance and size. | A50 |
| England: Step 1: The national funding formula | For distance, the formula takes the pupils who live nearest to the school and averages their road distance to the next nearest suitable school. | A50 |
| England: Step 1: The national funding formula | For size, it takes the average number of pupils in a year group. | A50 |
| England: Step 1: The national funding formula | A school at or above the main distance and at or below the main size receives the full amount. | A50 |
| England: Step 1: The national funding formula | The outer limits let in schools that narrowly miss the main ones: a school somewhat less remote, or somewhat larger. | A18, A19, A34, A49 |
| England: Step 1: The national funding formula | A school between the main and outer limits on either test receives part of the amount, and a school beyond an outer limit receives none (technical note). | A18, A19, A34, A49 |
| England: Step 1: The national funding formula | Split sites. A school receives £55,100 for each additional eligible site, for up to three sites, and up to £27,600 more for distance when the sites are over 100 meters apart (national funding formulae 2026 to 2027). | A17 |
| England: Step 1: The national funding formula | Other premises costs. Business rates (a tax on non-residential property), private finance contracts and exceptional circumstances are funded from the amounts in local authorities' 2025-26 returns. | A55 |
| England: Step 1: The national funding formula | The private finance amount is raised by an inflation index, 4.2% for 2026-27 (technical note). | A55 |
| England: Step 1: The national funding formula | Private finance contracts are long-term contracts under which a private company builds and runs school buildings for yearly payments. | A55 |
| England: Step 1: The national funding formula | Area cost adjustment. A school's pupil factors, lump sum and sparsity amount are multiplied by a figure for local pay and labour costs (technical note). | A54 |
| England: Step 1: The national funding formula | It ranges from 1.00 to 1.18 (national funding formulae 2026 to 2027). | A57 |
| England: Step 1: The national funding formula | Primary / 2 miles / 1.6 miles / 10.7 / 21.4 | A49, A52, A50, A17, A55, A54, A57 |
| England: Step 1: The national funding formula | Secondary / 3 miles / 2.4 miles / 60 / 120 | A49, A52, A50, A17, A55, A54, A57 |
| England: Step 1: The national funding formula | Middle / 2 miles / 1.6 miles / 34.6 / 69.2 | A49, A52, A50, A17, A55, A54, A57 |
| England: Step 1: The national funding formula | All-through / 2 miles / 1.6 miles / 31.25 / 62.5 | A49, A52, A50, A17, A55, A54, A57 |
| England: Step 1: The national funding formula | A middle school spans the primary and secondary years, and an all-through school covers both. | - |
| England: Step 1: The national funding formula | Two protections are then applied. | A53 |
| England: Step 1: The national funding formula | The minimum per pupil level raises any school whose amount per pupil is too low. | A53 |
| England: Step 1: The national funding formula | It is £5,115 for each primary year group, £6,388 for key stage 3 and £7,018 for key stage 4, averaged over the year groups a school has, which gives £6,640 for a school with Years 7 to 11 (technical note). | A53 |
| England: Step 1: The national funding formula | The funding floor ensures that no school attracts less pupil-led funding per pupil than in 2025-26. | A53 |
| England: Step 1: The national funding formula | Pupil-led funding is the money from the factors that count pupils. | A53 |
| England: Step 1: The national funding formula | The 2025-26 amount is adjusted to include the grants added to the formula (technical note). | A53 |
| England: Step 1: The national funding formula | Because the floor holds schools at the 2025-26 amount and adds nothing to it, the 2026-27 floor is described as 0%. | A18, A19, A34, A49 |
| England: Step 1: The national funding formula | It still costs money, because a school whose formula amount has fallen below its 2025-26 level is topped up. | A18, A19, A34, A49 |
| England: Step 1: The national funding formula | The formula's total for the 2026-27 financial year is £50,919,000,000, of which £162,000,000 is the funding floor (national funding formulae 2026 to 2027). | A17 |
| England: Step 1: The national funding formula | It includes two grants that were separate in 2025-26, one for school budget costs and one for employers' National Insurance contributions, a payroll tax (national funding formulae 2026 to 2027). | A58 |
| England: Step 1: The national funding formula | Last, the Department adds up the school amounts in each local authority, primary and secondary separately, and divides each total by the matching number of pupils. | A54 |
| England: Step 1: The national funding formula | The results are the authority's primary unit of funding and secondary unit of funding (technical note). | A54 |
| England: Step 1: The national funding formula | Premises money is left out of these rates and added in Step 2. | A54 |
| England: Step 2: The Dedicated Schools Grant | The Department pays each local authority a Dedicated Schools Grant under section 14 of the Education Act 2002 (conditions of grant, 2026 to 2027). | B21 |
| England: Step 2: The Dedicated Schools Grant | The grant is ring-fenced: it must support the authority's schools budget and "can be used for no other purpose" (conditions of grant). | A22 |
| England: Step 2: The Dedicated Schools Grant | It has four blocks (high needs operational guide): | B20 |
| England: Step 2: The Dedicated Schools Grant | Schools / Mainstream schools, for pupils up to age 16 / See Step 1 for the formula's total | B21, A22, B20 |
| England: Step 2: The Dedicated Schools Grant | Central school services / Services the local authority provides for maintained schools and academies / £437,482,671 (provisional) | B21, A22, B20 |
| England: Step 2: The Dedicated Schools Grant | High needs / Pupils with complex special educational needs, including those in special schools, and education outside mainstream and special schools (alternative provision) / £12,000,000,000 allocated to local authorities | B21, A21, A22, A23 |
| England: Step 2: The Dedicated Schools Grant | Early years / Childcare and nursery education before Reception / No single total found | B21, A22, B20 |
| England: Step 2: The Dedicated Schools Grant | Sources for the amounts: national funding formula tables and national funding formulae 2026 to 2027. | A59, A60 |
| England: Step 2: The Dedicated Schools Grant | Schools block. Each unit of funding from Step 1 is multiplied by the number of pupils in the October 2025 school census, a count taken in every school (grant technical note). | A21 |
| England: Step 2: The Dedicated Schools Grant | The Step 1 rates rest on the October 2024 census (technical note), so the rates use one year's pupils and the grant uses the next. | A49 |
| England: Step 2: The Dedicated Schools Grant | Premises funding is added. | A21, A49 |
| England: Step 2: The Dedicated Schools Grant | So is growth and falling rolls funding: | A21, A49 |
| England: Step 2: The Dedicated Schools Grant | Growth: £1,570 for each added primary pupil and £2,350 for each added secondary pupil, measured in small areas between the two censuses, and £77,225 for each new school. | A21, A49 |
| England: Step 2: The Dedicated Schools Grant | Falling rolls: £141,890 for each small area where primary or secondary pupil numbers fell by 10% or more. | A21, A49 |
| England: Step 2: The Dedicated Schools Grant | Each amount is multiplied by the area cost adjustment (technical note, Annex B). | A56 |
| England: Step 2: The Dedicated Schools Grant | Central school services block. For continuing duties, £379,000,000 is distributed in 2026-27, 90% by pupil numbers and 10% by the number of pupils eligible for free school meals in the past six years (technical note). | A59 |
| England: Step 2: The Dedicated Schools Grant | The rest of the block funds commitments made before April 2013, which were cut by 20% from 2025-26 (schools operational guide; 2026 regulations, reg. 9). | A41, A42 |
| England: Step 2: The Dedicated Schools Grant | The grant is paid in 13 instalments. | A21 |
| England: Step 2: The Dedicated Schools Grant | The Department first subtracts the money for academies, which it pays to them directly, and some of the money for high needs places (grant technical note). | A21 |
| England: Step 2: The Dedicated Schools Grant | The subtraction for academies is called recoupment (recoupment guide). | A28 |
| England: Step 2: The Dedicated Schools Grant | Worked check: Derbyshire. The Atlas recalculated the schools block of one local authority, Derbyshire County Council, for the 2026-27 financial year from the published rates and pupil numbers: | - |
| England: Step 2: The Dedicated Schools Grant | Primary / £6,132.70 × 55,553 pupils / £340,689,884 | A21, A28 |
| England: Step 2: The Dedicated Schools Grant | Secondary / £7,452.60 × 40,889 pupils / £304,729,362 | A21, A28 |
| England: Step 2: The Dedicated Schools Grant | Core amount / / £645,419,246 | A21, A28 |
| England: Step 2: The Dedicated Schools Grant | Premises / Published amount / £10,600,683 | A21, A28 |
| England: Step 2: The Dedicated Schools Grant | Growth and falling rolls / Published amount / £1,306,770 | A21, A28 |
| England: Step 2: The Dedicated Schools Grant | Schools block before subtractions / / £657,326,699 | A21, A28 |
| England: Step 2: The Dedicated Schools Grant | The core amount matches the Department's published figure exactly. | A18, A31 |
| England: Step 2: The Dedicated Schools Grant | No published figure for the last line, the whole block, could be found to check it against, because the Department's allocation service was closed when this page was written (national funding formula tables; 2027 to 2028 tables, which restate 2026-27). | A18, A31 |
| England: Step 3: The local formula | Each local authority decides the formula for the mainstream schools in its area. | A11 |
| England: Step 3: The local formula | It must consult its schools and its schools forum about changes (2026 regulations, regs. 10-11). | A11 |
| England: Step 3: The local formula | A schools forum is a local body on which school and academy members hold at least two thirds of the seats (Schools Forums Regulations 2012, reg. 4). | A14 |
| England: Step 3: The local formula | "The schools forum does not decide on the formula" (schools operational guide); the local authority does (schools operational guide). | A24, A37 |
| England: Step 3: The local formula | The forum does decide some other matters, marked below. | A11, A14, A24, A37 |
| England: Step 3: The local formula | National rules limit the local choice: | - |
| England: Step 3: The local formula | Factors. A formula may use only 15 factors. | A36 |
| England: Step 3: The local formula | Three are optional: business rates, private finance contracts and exceptional circumstances. | A36 |
| England: Step 3: The local formula | The other 12 are compulsory. | A24, A36, A37, A38 |
| England: Step 3: The local formula | They are the first nine factors in the Step 1 table, split sites, the minimum per pupil levels and, for the authorities it covers, an adjustment for the edge of London called the London fringe (schools operational guide). | A24, A36, A37, A38 |
| England: Step 3: The local formula | Values. Each local value must move at least 10% closer to the national value than it was the year before, unless it is already within 2.5% of it (2026 regulations, reg. 27). | A44 |
| England: Step 3: The local formula | Minimum per pupil. The national minimum levels are compulsory in every local formula (2026 regulations, reg. 28). | A12 |
| England: Step 3: The local formula | Loss protection. Each local authority sets a minimum funding guarantee between -0.5% and 0%. | A12, A46 |
| England: Step 3: The local formula | A school's funding per pupil, leaving out items such as the lump sum and premises, may not change by less than that percentage from the year before (2026 regulations, reg. 29 and Sch. 3). | A12, A46 |
| England: Step 3: The local formula | Limits on gains. A local authority may cap or scale back schools' gains. | A38 |
| England: Step 3: The local formula | It must do so on the same basis for all schools and may not take a school below the minimum per pupil level (schools operational guide). | A38 |
| England: Step 3: The local formula | Exceptions. On application, the Secretary of State may let a local authority depart from listed rules (2026 regulations, reg. 43). | A13 |
| England: Step 3: The local formula | Three protections with similar names therefore apply at different points: | - |
| England: Step 3: The local formula | Minimum per pupil level / National formula (Step 1) and every local formula / Raises a school to a set amount per pupil | A24, A36, A37, A38 |
| England: Step 3: The local formula | Funding floor / National formula only / Holds a school's pupil-led amount per pupil at its 2025-26 level | A24, A36, A37, A38 |
| England: Step 3: The local formula | Minimum funding guarantee / Local formula only / Limits a school's loss per pupil from one year to the next, at a rate the local authority sets | A24, A36, A37, A38 |
| England: Step 3: The local formula | For 2026-27, 132 of the 152 local authorities set every factor within 2.5% of the national value, and 20 did not (Department for Education). | A25 |
| England: Step 3: The local formula | Before the formula distributes the schools block, some money can be taken out of it: | - |
| England: Step 3: The local formula | Transfers to other blocks. Up to 0.5% may move to another block if the schools forum agrees. | A39 |
| England: Step 3: The local formula | A larger transfer, or one the forum refuses, needs the Secretary of State's approval (schools operational guide). | A39 |
| England: Step 3: The local formula | Growth and falling rolls funds. A local authority may hold back money for schools whose numbers are growing or temporarily falling. | A42 |
| England: Step 3: The local formula | The forum, or the Secretary of State, must authorize the criteria (2026 regulations, reg. 9). | A42 |
| England: Step 4: Each school's budget | The local authority must decide its formula and set the budget shares of its maintained schools by February 28, 2026, and notify their governing bodies by March 31, 2026 (2026 regulations, regs. 11-12; reg. 12(10)). | A11, A43 |
| England: Step 4: Each school's budget | It uses the number of pupils on October 2, 2025 (reg. 14). | A12 |
| England: Step 4: Each school's budget | The steps for one school are: | A11, A43, A12 |
| England: Step 4: Each school's budget | Multiply each factor's local value by the school's qualifying pupils, and add the lump sum, any sparsity amount and premises amounts. | A40 |
| England: Step 4: Each school's budget | Compare the amount per pupil with the minimum per pupil level, and add the difference if it is lower. | A40 |
| England: Step 4: Each school's budget | Compare the change per pupil with the minimum funding guarantee, and add the difference if the school would lose more. | A40 |
| England: Step 4: Each school's budget | Apply any cap on gains. | A40 |
| England: Step 4: Each school's budget | For maintained primary and secondary schools only, subtract money for shared services if the members of the schools forum who represent maintained schools of that phase (primary or secondary) have voted for it. | A24, A36, A37, A38 |
| England: Step 4: Each school's budget | This is de-delegation. | A40 |
| England: Step 4: Each school's budget | It can cover items such as insurance, museum services and a contingency fund. | A40 |
| England: Step 4: Each school's budget | Academies keep the money (schools operational guide). | A40 |
| England: Step 4: Each school's budget | The share also contains a notional budget for special educational needs. | B25, B24 |
| England: Step 4: Each school's budget | It is an identified part of the share, not extra money, and schools use it to meet the first £6,000 a year of a pupil's additional support (2026 regulations, reg. 12(3); notional budget guidance). | B25, B24 |
| England: Step 4: Each school's budget | If a maintained school permanently excludes a pupil, the local authority must reduce its share by a formula based on the weeks remaining (2026 regulations, reg. 41). | A13 |
| England: Step 4: Each school's budget | Worked check: Derbyshire. The same local authority's formula distributes the block calculated in Step 2. | A25 |
| England: Step 4: Each school's budget | Multiplying its published local values by its published pupil counts gives these totals for the 2026-27 financial year (Department for Education, local formula data): | A25 |
| England: Step 4: Each school's budget | Basic entitlement / £466,832,843.75 | A25 |
| England: Step 4: Each school's budget | Deprivation: free school meals and area deprivation / £74,144,014.25 | A25 |
| England: Step 4: Each school's budget | Low prior attainment / £38,776,145.05 | A25 |
| England: Step 4: Each school's budget | English as an additional language / £1,795,634.48 | A25 |
| England: Step 4: Each school's budget | Mobility / £364,027.35 | A25 |
| England: Step 4: Each school's budget | Lump sums (as published) / £60,436,792.25 | A25 |
| England: Step 4: Each school's budget | Sparsity (as published) / £3,004,419.50 | A25 |
| England: Step 4: Each school's budget | Premises (as published) / £10,422,163.76 | A25 |
| England: Step 4: Each school's budget | Minimum per pupil top-ups (as published) / £451,099.82 | A25 |
| England: Step 4: Each school's budget | Minimum funding guarantee (as published) / £273,505.36 | A25 |
| England: Step 4: Each school's budget | Growth and falling rolls funds (as published) / £825,880.00 | A25 |
| England: Step 4: Each school's budget | Total / £657,326,525.55 | A25 |
| England: Step 4: Each school's budget | The total matches the one Derbyshire published for its formula; the rounded lines add to 2 pence more. | A34 |
| England: Step 4: Each school's budget | It is £173.45 less than the Atlas's figure for the block in Step 2; the sources read do not explain the difference. | A18, A19, A34, A49 |
| England: Step 4: Each school's budget | The same check cannot be done for a single school, because the Department does not publish the pupil counts behind each school's amount (guidance on notional allocations). | A34 |
| England: Step 4: Each school's budget | How the money reaches the school. Maintained schools receive a delegated budget: the governing body manages the budget share and may spend it "for any purposes of the school" (1998 Act, ss. 49 and 50). | A5, A6 |
| England: Step 4: Each school's budget | The money remains the local authority's property until it is spent. | A7 |
| England: Step 4: Each school's budget | Each local authority has a scheme that sets the financial rules (s. 48). | A7 |
| England: Step 4: Each school's budget | Surpluses and deficits carry forward. | A68 |
| England: Step 4: Each school's budget | A school whose deficit rises above 5% must submit a recovery plan, the authority cannot write a deficit off, and a scheme may take back excess surpluses (guidance on schemes). | A68 |
| England: Step 4: Each school's budget | The authority may suspend a governing body's right to a delegated budget for serious or persistent failure to follow the rules, among other grounds (Sch. 15). | A69 |
| England: Step 4: Each school's budget | Academies receive a general annual grant from the Department for Education, for the academic year. | A64 |
| England: Step 4: Each school's budget | The grant "reflects the local formula" of the area (academy allocation guide). | A64 |
| England: Step 4: Each school's budget | Most differences from maintained schools follow from the funding agreement: | A64 |
| England: Step 4: Each school's budget | Pupil numbers come from the October 2025 census or, for some academies, from an agreed estimate (academy allocation guide). | A64 |
| England: Step 4: Each school's budget | The minimum funding guarantee, at the rate the local authority set, compares academic years (academy allocation guide). | A65 |
| England: Step 4: Each school's budget | The grant is paid in 12 equal instalments (Department for Education). | A35 |
| England: Step 4: Each school's budget | A trust with several academies may pool their grants and divide the money itself. | A67 |
| England: Step 4: Each school's budget | It must consider each academy's needs and offer an appeal, which can go on to the Department. | A67 |
| England: Step 4: Each school's budget | Private finance money may not be pooled (Academy Trust Handbook 2026). | A67 |
| England: Grants outside the local formula | Schools in England also receive separate grants, most of them under section 14 of the Education Act 2002: | - |
| England: Grants outside the local formula | Pupil premium, for disadvantaged pupils / £1,550 for each primary and £1,100 for each secondary pupil eligible for free school meals in the past six years; £2,690 for each child in, or adopted or otherwise leaving, local authority care; £360 for each eligible child of armed forces personnel (technical note) / Financial | B10 |
| England: Grants outside the local formula | Schools budget support grant, for 2026 pay awards / About £635,000,000 in all, of which £522,000,000 for mainstream schools (conditions) / Financial | B11 |
| England: Grants outside the local formula | Inclusive mainstream fund, for schools / £3,000 for each school, plus £16 for each primary and £14 for each secondary pupil, plus £79 or £88 for each with low prior attainment (methodology) / Financial | B16 |
| England: Grants outside the local formula | Universal infant free school meals, for Reception to Year 2 / £2.66 a meal, or £505 a pupil over 190 meals (conditions) / Academic | B13 |
| England: Grants outside the local formula | Free school meals expansion, for newly eligible pupils / £295 for each added pupil, September 2026 to March 2027 (methodology) / Part year | B17 |
| England: Grants outside the local formula | Primary PE and sport premium / £6,240 plus £10 a pupil; £390 a pupil in schools with 16 or fewer (conditions) / Academic | B15 |
| England: Grants outside the local formula | Free breakfast clubs, in participating schools / £25 a day plus £1 for each pupil attending each day (methodology) / Academic | B18 |
| England: Grants outside the local formula | The pupil premium is not part of the budget share and is left out of the minimum funding guarantee. | B9 |
| England: Grants outside the local formula | The Department pays it directly to academies, and to local authorities for maintained schools. | B9 |
| England: Grants outside the local formula | A local authority must pass it on. | B9 |
| England: Grants outside the local formula | It pays for eligible pupils, but schools need not spend it only on them (conditions of grant). | B9 |
| England: Grants outside the local formula | The money for children in local authority care goes to the local authority (conditions of grant). | B9 |
| England: High needs: special educational needs | The law places the main duty on the local authority. | B27 |
| England: High needs: special educational needs | When a child or young person has an education, health and care plan (EHC plan), the authority "must secure the specified special educational provision" (Children and Families Act 2014, s. 42). | B27 |
| England: High needs: special educational needs | Mainstream schools must use their "best endeavours" to meet pupils' special educational needs, with or without a plan (s. 66). | B27a |
| England: High needs: special educational needs | From the Department to local authorities. From 2018-19 to 2025-26 a separate national formula set each authority's high needs block. | B22 |
| England: High needs: special educational needs | It is suspended for the 2026-27 financial year. | B22 |
| England: High needs: special educational needs | Allocations instead start from each authority's 2025-26 amount and add sums equal to grants paid separately in 2025-26 for costs such as pay and employers' National Insurance contributions. | B22 |
| England: High needs: special educational needs | These include £3,048 for each place in state-funded special schools and alternative provision, multiplied by the area cost adjustment. | B22 |
| England: High needs: special educational needs | They also adjust by £6,000 a pupil for the net number of pupils who cross authority boundaries (grant technical note, s. 6). | B22 |
| England: High needs: special educational needs | From local authorities to schools. Funding combines places and pupils (high needs operational guide): | B20 |
| England: High needs: special educational needs | Special schools and special academies receive £10,000 a year for each agreed place, plus top-up funding for each pupil from the authority where the pupil lives. | B20 |
| England: High needs: special educational needs | Local authorities must apply a minimum funding guarantee of 0%. | B20 |
| England: High needs: special educational needs | Special units in mainstream schools receive £6,000 for each place filled by one of the school's own pupils and £10,000 for each other place. | B20 |
| England: High needs: special educational needs | The first amount is lower because the school also receives money for its own pupils through the local formula. | B20 |
| England: High needs: special educational needs | Pupils in ordinary mainstream classes are supported from the school's own budget up to £6,000 a year each. | B20 |
| England: High needs: special educational needs | The local authority pays top-up funding for costs above that. | B20 |
| England: High needs: special educational needs | Deficits. Some local authorities have spent more on high needs than their grant, and carry the shortfall forward as a deficit. | B30 |
| England: High needs: special educational needs | Regulations require the deficit to be kept apart from the council's other accounts until March 31, 2028 (2003 regulations, reg. 30L). | B30 |
| England: High needs: special educational needs | In 2026-27 the UK government is paying a High Needs Stability Grant covering 90% of eligible deficits built up to the end of 2025-26, once it has approved the authority's reform plan (high needs operational guide). | B20 |
| England: High needs: special educational needs | The sources read do not say how the other 10% is to be met. | B32 |
| England: High needs: special educational needs | The grant resolves about £6,000,000,000 of deficits (2027 to 2028 settlement consultation). | B32 |
| England: Early years, ages 16 to 19 and private schools | Early years. Government-funded childcare hours, from nine months to school age, have their own national formulas, which set an hourly rate for each local authority. | B33 |
| England: Early years, ages 16 to 19 and private schools | They are paid through the grant's early years block (early years operational guide). | B33 |
| England: Early years, ages 16 to 19 and private schools | Nursery classes in schools are funded this way. | B33 |
| England: Early years, ages 16 to 19 and private schools | Reception, the first year of school, is in the schools block. | B33 |
| England: Early years, ages 16 to 19 and private schools | Ages 16 to 19. School sixth forms (Years 12 and 13) and colleges are funded by a separate national formula, by academic year, that mainly follows the number of students and the size of their study programs (Department for Education). | B35 |
| England: Early years, ages 16 to 19 and private schools | Private schools. An independent school is, in outline, a school with five or more full-time pupils of compulsory school age that no local authority maintains (Education Act 1996, s. 463). | B44 |
| England: Early years, ages 16 to 19 and private schools | Independent schools are outside the national and local formulas. | B25 |
| England: Early years, ages 16 to 19 and private schools | Public money can still pay for a pupil's place: a local authority's schools budget covers children it places in independent schools (2026 regulations, reg. 7). | B25 |
| England: Where the money comes from | All public education spending. HM Treasury, the UK finance ministry, counts £107,079,000,000 of public spending on education in England in the 2025-26 financial year (Country and Regional Analysis 2026, table A.13). | B41 |
| England: Where the money comes from | That covers everything from early years to colleges, universities and research, so it is much larger than school funding, and it does not show who paid. | B41 |
| England: Where the money comes from | The United Kingdom page gives the same figure for each nation. | B41 |
| England: Where the money comes from | The UK government pays almost all of it. Councils in England plan a combined schools budget of £76,176,086,024 for the 2026-27 financial year. | B36 |
| England: Where the money comes from | It covers early years, high needs and academies as well as mainstream maintained schools (Department for Education, councils' planned spending, known as section 251 budget data): | B36 |
| England: Where the money comes from | Dedicated Schools Grant for the year / £72,626,874,545 | B36 |
| England: Where the money comes from | Grant for sixth forms in maintained schools / £422,926,809 | B36 |
| England: Where the money comes from | Councils' own additional contribution / £9,269,999 | B36 |
| England: Where the money comes from | Grant deficit brought forward from 2025-26 / -£6,136,339,108 | B36 |
| England: Where the money comes from | Grant deficit to be carried forward to 2027-28 / £9,253,353,779 | B36 |
| England: Where the money comes from | Total planned schools budget / £76,176,086,024 | B36 |
| England: Where the money comes from | The last two lines are not income. | B36 |
| England: Where the money comes from | Councils plan to end the year with a larger deficit than they began with, and the difference pays for part of the budget. | B36 |
| England: Where the money comes from | Councils' own contribution is about 0.01% of the total. | B36 |
| England: Where the money comes from | Of the grant, £33,212,352,560 is subtracted for the schools block funding of academies (section 251 budget data). | B36 |
| England: Where the money comes from | A different official total should not be compared with that one. | B40 |
| England: Where the money comes from | The Department for Education counts £65,900,000,000, or £8,580 a pupil, for pupils aged 5 to 16 in 2026-27. | B40 |
| England: Where the money comes from | That figure leaves out early years, sixth forms and building costs (school funding statistics). | B40 |
| England: Where the money comes from | Local taxes. Councils in England raise council tax, a tax on homes, for their general budgets (Local Government Finance Act 1992, s. 31A). | B38 |
| England: Where the money comes from | No separate school tax was found. | B19 |
| England: Where the money comes from | Council tax and other general funds can pay for education duties outside the schools budget. | B19 |
| England: Where the money comes from | A council that wants to add general funds to its schools budget needs the Secretary of State's approval if its grant is in deficit (schools operational guide). | B19 |
| England: Where the money comes from | Schools' own income. Maintained schools raised £1,500,000,000 themselves in the 2024-25 financial year, 5.7% of their income. | B43 |
| England: Where the money comes from | The figure leaves out academies (Department for Education). | B43 |
| England: Where the money comes from | Buildings. Capital is separate from the formula and is paid by financial year. | B39, B39a |
| England: Where the money comes from | For repairs, local authorities, larger academy trusts and larger bodies responsible for voluntary aided schools, a type of maintained school, receive School Condition Allocations by formula. | B39, B39a |
| England: Where the money comes from | Smaller trusts and bodies bid to the Condition Improvement Fund. | B39, B39a |
| England: Where the money comes from | Individual schools receive smaller amounts called devolved formula capital (Department for Education; methodology). | B39, B39a |
| England: Where the money comes from | Local authorities receive basic need funding for new school places (Department for Education). | B39b |
| England: Private schools and tax | Fees at private schools throughout the United Kingdom have carried value-added tax (VAT) at 20% since January 1, 2025 (HM Revenue and Customs). | B47 |
| England: Private schools and tax | The tax goes to the UK government. | B49, B50 |
| England: Private schools and tax | The United Kingdom page covers the court case about it: the Court of Appeal upheld the tax in 2026, and the Supreme Court has heard a further appeal. | B49, B50 |
| England: Private schools and tax | In England, private schools that are charities have also lost their reduction in business rates since April 2025 (Non-Domestic Rating (Multipliers and Private Schools) Act 2025, s. 5; UK government). | B49, B50 |
| England: Reform history | The timeline below shows two changes: the move of budgets from local authorities to schools, from 1988 onward, and the move from local toward national rules for dividing the money, from 2013 onward. | - |
| England: Reform history | Some entries cover Wales as well. | - |
| England: Reform history | Select an event to read more. | - |
| England: Key cases | No ruling was found that decides whether the national funding formula, or a local one, is lawful. | - |
| England: Key cases | That is the result of a limited search, not proof that no such ruling exists. | - |
| England: Key cases | The search covered the judiciary's website for England and Wales, all years. | - |
| England: Key cases | Its search does not reliably read the full text of judgments, so this was mainly a search of titles. | - |
| England: Key cases | Two free collections of judgments, held by the UK National Archives and the British and Irish Legal Information Institute (BAILII), do not allow automated reading and were not searched. | - |
| England: Key cases | The case below concerned a council's cut to funding for pupils with special educational needs. | - |
| England: Key cases | Select it, here or on the timeline above, to read what was decided and what changed in funding. | - |
| England: What to watch | 2027-28 formula. Provisional funding through the national formula is £50,600,000,000. | A31 |
| England: What to watch | That is not directly comparable with 2026-27, because a cut in employers' pension contributions, from 28.6% to 17.6% of pay, has been taken out. | A31 |
| England: What to watch | The funding floor rises to 1%, and local guarantees must be between 0.5% and 1%. | A31 |
| England: What to watch | Local formulas continue (national funding formulae 2027 to 2028). | A31 |
| England: What to watch | A direct national formula. The UK government has said it will move to a system in which every mainstream school's funding is set by the same national formula (schools white paper). | A32 |
| England: What to watch | It gave no date, and says the change needs new legislation to replace the 1998 Act (consultation response). | A33 |
| England: What to watch | Special educational needs. The UK government has consulted on reforms that would limit EHC plans to pupils needing specialist support and move some high needs money into school budgets from 2029-30. | B28 |
| England: What to watch | New legislation is not expected to take effect before September 2029 (consultation). | B28 |
| England: What to watch | An Education for All Bill was announced in 2026 (King's Speech briefing). | F35 |
| England: What to watch | The national high needs formula has been discontinued (national funding formulae 2027 to 2028). | A31 |
| England: What to watch | High needs deficits. A second grant is to cover 95% of deficits arising in 2026-27. | B32, B30 |
| England: What to watch | The accounting rule that keeps deficits apart ends on March 31, 2028 (settlement consultation; reg. 30L). | B32, B30 |
| England: Timeline 1944 | England and Wales: the Education Act 1944 provided for annual government grants to local education authorities (the term then used for councils responsible for education) and set who paid the costs of voluntary schools. | F20, F80 |
| England: Timeline 1988 | England and Wales: the Education Reform Act 1988 required local authorities to give schools budget shares set by a formula, and created grant-maintained schools. | F21 |
| England: Timeline 1998 | England and Wales: the School Standards and Framework Act 1998 gave every maintained school a budget share and a delegated budget. | F22 |
| England: Timeline 2002 | England and Wales: the Education Act 2002 created schools forums, local bodies of school representatives, and a general power to pay education grants. | F23 |
| England: Timeline 2006 | England: the Dedicated Schools Grant began, a grant to local authorities that must be spent on their schools budgets. | F24 |
| England: Timeline 2010 | England: the Academies Act 2010 let the UK government make funding agreements with academies. | F25 |
| England: Timeline 2011 | England: the pupil premium was introduced, giving schools additional money for disadvantaged pupils. | F26 |
| England: Timeline 2013 | England: the UK government cut the number of factors that local authorities could use in their school funding formulas. | F27 |
| England: Timeline 2018 | England: the national funding formula began to decide how much school funding each local authority receives. | F28, F29 |
| England: Timeline 2020 | England: regulations made the national minimum amounts per pupil compulsory in every local formula. | F30 |
| England: Timeline 2020 | England: the Court of Appeal upheld a council's 5% cut to top-up funding for pupils with special educational needs (AD v Hackney). | F1 |
| England: Timeline 2022 | England: the UK government dropped the Schools Bill, which it had linked to plans for a national formula setting every school's budget directly. | F31, F32 |
| England: Timeline 2026 | England: the national formula for high needs funding was suspended for 2026-27. | B22, A31 |
| England: Key cases | R (AD) v London Borough of Hackney: summary, detail and effect | F1 |
| Scotland: At a glance | Scotland's 32 councils run almost all of its state-funded schools and set their budgets. | - |
| Scotland: At a glance | The Scottish Government divides general funding among the councils by a measure of need that covers all council services, and councils add the council tax, a tax on homes, that they raise. | - |
| Scotland: At a glance | Each council decides how much to spend on schools and how to divide it, and delegates part of the budget to headteachers. | - |
| Scotland: At a glance | The sources read for this page describe no Scotland-wide formula for a school's budget. | - |
| Scotland: At a glance | Some Scottish Government money, such as the Pupil Equity Fund, goes to schools for a stated purpose. | - |
| Scotland: How the money is allocated | This page covers state-funded schools in Scotland for pupils aged about 4 or 5 to 16. | B45 |
| Scotland: How the money is allocated | It says "state-funded" and not "public" because the American meaning of "public school" does not carry over: some private schools, which charge fees, "are 'public schools'" by name (Valuation Office Agency manual for England and Wales). | B45 |
| Scotland: How the money is allocated | Scotland is one of the four nations of the United Kingdom. | B45 |
| Scotland: How the money is allocated | The others are England, Wales and Northern Ireland. | B45 |
| Scotland: How the money is allocated | Each has its own system, and the United Kingdom page compares them. | B45 |
| Scotland: How the money is allocated | Unless a passage says otherwise, figures are for the 2026-27 financial year, which runs from April 1 to March 31. | - |
| Scotland: How the money is allocated | Amounts are written in full, and many official sources round them, so a figure ending in several zeros is usually a rounded one. | - |
| Scotland: How the money is allocated | Scotland's councils are its education authorities, with a duty to secure "adequate and efficient provision of school education" (Education (Scotland) Act 1980, s. 1; s. 135). | C1, C2 |
| Scotland: How the money is allocated | The Scottish Government funds the councils for all their services together. | C1, C2 |
| Scotland: How the money is allocated | Each of the 32 councils then decides how much to spend on schools and how to divide it among them. | C1, C2 |
| Scotland: How the money is allocated | The sources read for this page describe no Scotland-wide formula for a school's budget, and no Scotland-wide rule on how much of a council's education spending must reach schools. | C1, F50, C2 |
| Scotland: How the money is allocated | Diagram: Scotland, four steps | C12, C15 |
| Scotland: Step 1: The total for councils | The annual Budget Bill, which the Scottish Parliament votes on, determines overall funding for local government (Scottish Parliament Information Centre, 2026). | C12, C38, C39 |
| Scotland: Step 2: Each council's share | The Scottish Government divides the total. | C12 |
| Scotland: Step 2: Each council's share | Its method covers about 140 council services, school teaching among them, with data for each that indicate need. | C12 |
| Scotland: Step 2: Each council's share | Many of the indicators use population or pupil numbers; others reflect deprivation or rurality (Scottish Parliament Information Centre, 2026). | C12 |
| Scotland: Step 2: Each council's share | The sequence, as a 2018 parliamentary briefing describes it (Scottish Parliament Information Centre, 2018), is: | C13 |
| Scotland: Step 2: Each council's share | Fix the total for Scotland. | - |
| Scotland: Step 2: Each council's share | Work out each council's share of assessed need, called Grant Aided Expenditure. | C12, C13 |
| Scotland: Step 2: Each council's share | The part for secondary teachers, for example, follows the number of secondary pupils. | C12, C13 |
| Scotland: Step 2: Each council's share | The part for primary teachers follows primary pupils and is adjusted for the share of pupils in small schools. | C12, C13 |
| Scotland: Step 2: Each council's share | Island councils receive a further allowance. | C12, C13 |
| Scotland: Step 2: Each council's share | Apply the main floor, which limits how far a council's funding can fall behind the average change. | C12, C13 |
| Scotland: Step 2: Each council's share | Councils whose grant change is above an agreed minimum contribute to the councils below it, so the floor adds nothing to the total. | - |
| Scotland: Step 2: Each council's share | Subtract the council tax the council is assumed to raise, its business rates (called non-domestic rates) and its ring-fenced grants, which may be spent only on a set purpose. | - |
| Scotland: Step 2: Each council's share | The remainder is its general grant. | C12, C13 |
| Scotland: Step 2: Each council's share | Check that no council receives less than 85% of the Scottish average per head. | C12, C13 |
| Scotland: Step 2: Each council's share | The education lines in this calculation are not a budget for schools. | C12 |
| Scotland: Step 2: Each council's share | Councils "do not need to reflect" them in their own decisions (Scottish Parliament Information Centre, 2026). | C12 |
| Scotland: Step 2: Each council's share | The Scottish Parliament then approves each council's amounts. | C8 |
| Scotland: Step 2: Each council's share | For 2026-27 a finance order, a legal instrument made by ministers under an Act, distributes £11,214,339,000 of revenue support grant, the general grant to councils, and £3,474,000,000 of non-domestic rates, for all council services (Local Government Finance (Scotland) Order 2026). | C8 |
| Scotland: Step 3: The council's budget | Each council adds its council tax and decides what to spend on education. | C39 |
| Scotland: Step 3: The council's budget | Councils plan net revenue spending (day-to-day spending, as distinct from capital) of about £8,500,000,000 on education in 2026-27, out of £15,000,000,000 on all services (Scottish Parliament Information Centre, 2026). | C12, C38, C39 |
| Scotland: Step 3: The council's budget | Agreements between the Scottish Government and councils narrow the choice. | C21 |
| Scotland: Step 3: The council's budget | The 2026-27 budget provides councils with £186,500,000 to protect teacher numbers (Scottish Parliament, June 24, 2026). | C21 |
| Scotland: Step 3: The council's budget | In 2023-24, similar money came on condition that councils maintain teacher numbers, and the Scottish Government reserved the right to withhold or recover it (Cabinet Secretary's letter, 2023). | C22 |
| Scotland: Step 3: The council's budget | The conditions for 2026-27 were not found. | C10 |
| Scotland: Step 3: The council's budget | Schools must also open for at least 190 days a year (1975 regulations, reg. 5). | C10 |
| Scotland: Step 4: Each school's share | Every council must have a scheme that delegates to headteachers the management of the school's share of the budget, or part of it ([Standards in Scotland's Schools etc. | C4 |
| Scotland: Step 4: Each school's share | This is called devolved school management. | C15 |
| Scotland: Step 4: Each school's share | The council writes the scheme. | C15 |
| Scotland: Step 4: Each school's share | West Lothian Council's, as one example, bases many primary school budgets on pupil numbers. | C15 |
| Scotland: Step 4: Each school's share | It sets teaching posts from the projected number of classes, and gives money for additional support by pupil numbers, area deprivation and pupils' assessed level of need. | C15 |
| Scotland: Step 4: Each school's share | It keeps some spending at council level. | C15 |
| Scotland: Step 4: Each school's share | A school may carry forward an underspend of up to 1% of its devolved budget (West Lothian Council). | C15 |
| Scotland: Step 4: Each school's share | Other councils may do this differently. | C4, C15 |
| Scotland: Money for stated purposes | The Pupil Equity Fund, about £130,000,000, is distributed to schools through councils according to the number of pupils from the first year of primary (P1) to the third year of secondary (S3) known to be eligible for free school meals. | C16, C17 |
| Scotland: Money for stated purposes | Headteachers decide how to use it, working with the council (Education Scotland; Scottish Parliament committee paper, 2026). | C16, C17 |
| Scotland: Money for stated purposes | The 32 councils also share about £43,000,000 a year of Strategic Equity Funding, which is meant to narrow the attainment gap linked to poverty and follows the number of children in low-income households (Audit Scotland, 2025; Education Scotland). | C28, F83, C16 |
| Scotland: Money for stated purposes | A grant for Gaelic education is £4,500,000 (Audit Scotland, 2026). | C14 |
| Scotland: Additional support for learning | A child has additional support needs if, for whatever reason, the child is unlikely to benefit from school education without extra support (Education (Additional Support for Learning) (Scotland) Act 2004, s. 1). | C26 |
| Scotland: Additional support for learning | The council must provide that support, but not at unreasonable public expense (s. 4). | C27 |
| Scotland: Additional support for learning | There is no separate Scotland-wide formula for it. | C28, F83 |
| Scotland: Additional support for learning | The money comes mainly from councils' general grant, and the national distribution does not reflect the 2004 Act or the growth in recorded needs (Audit Scotland, 2025). | C28 |
| Scotland: Additional support for learning | The 2026-27 budget added £28,000,000 for councils (Scottish Parliament committee report, 2026). | C30 |
| Scotland: Additional support for learning | Spending cannot be separated out exactly. | C29 |
| Scotland: Additional support for learning | Councils planned about £990,000,000 on special education in 2025-26, which is not all of it (Scottish Parliament Information Centre, 2026). | C29 |
| Scotland: Early years, older pupils and other schools | Early years. Councils must provide eligible children with 1,140 hours a year of early learning and childcare (Children and Young People (Scotland) Act 2014, s. 48). | C32 |
| Scotland: Early years, older pupils and other schools | Money for expanding this service has been part of the general grant since 2024-25 (Audit Scotland, 2026). | C14 |
| Scotland: Early years, older pupils and other schools | Ages 16 to 18. The sources read describe no separate grant for the last years of secondary school (S4 to S6), which councils provide with the rest. | C32, C14, C17, C36, C35 |
| Scotland: Early years, older pupils and other schools | Grant-aided schools. The Scottish Government pays a few schools directly. (The term is unrelated to the Grant Aided Expenditure in Step 2.) Jordanhill School in Glasgow receives £10,700,000 in 2026-27 (committee paper; Jordanhill School Grant Regulations 1988). | C17, C36 |
| Scotland: Early years, older pupils and other schools | Independent schools. These are outside council budgets. | C35 |
| Scotland: Early years, older pupils and other schools | Mainstream independent schools have also lost the reduction in non-domestic rates that charities receive (committee paper, 2025-26). | C35 |
| Scotland: Where the money comes from | All public education spending. HM Treasury, the UK finance ministry, counts £11,978,000,000 of public spending on education in Scotland in the 2025-26 financial year (Country and Regional Analysis 2026, table A.13). | B41 |
| Scotland: Where the money comes from | That covers everything from early years to colleges, universities and research, so it is much larger than school funding, and it does not show who paid. | B41 |
| Scotland: Where the money comes from | The United Kingdom page gives the same figure for each nation. | B41 |
| Scotland: Where the money comes from | The UK government's block grant. Education is devolved: it is the responsibility of the Scottish Parliament and Scottish Government, not the UK government. | B3 |
| Scotland: Where the money comes from | The UK government pays the Scottish Government a block grant from money voted by the UK Parliament (Scotland Act 1998, s. 64). | B3 |
| Scotland: Where the money comes from | The grant is not divided by service, and no part of it is fixed for schools. | B3 |
| Scotland: Where the money comes from | It changes when the UK government changes planned spending in England, by a rule called the Barnett formula, which the United Kingdom page explains. | B3 |
| Scotland: Where the money comes from | Councils' general funding. Councils pay for schools from general funding that is not divided by service. | C12 |
| Scotland: Where the money comes from | For the 2026-27 financial year that funding, for all council services, is estimated as follows (Scottish Parliament Information Centre, 2026): | C12 |
| Scotland: Where the money comes from | General revenue grant from the Scottish Government / £11,226,000,000 / 61% | C12 |
| Scotland: Where the money comes from | Non-domestic rates (tax on business property) / £3,474,000,000 / 19% | C12 |
| Scotland: Where the money comes from | Council tax (tax on homes) / £3,547,000,000 / 19% | C12 |
| Scotland: Where the money comes from | Total general funding, as published / £18,305,000,000 | C12 |
| Scotland: Where the money comes from | The three lines add to £58,000,000 less than the published total, and the source does not explain the gap. | C38 |
| Scotland: Where the money comes from | The grant line is a budget estimate, so it differs from the amount in the finance order (Step 2 above). | C38 |
| Scotland: Where the money comes from | The total is also larger than the £15,000,000,000 of net spending in Step 3. | C12, C38, C39 |
| Scotland: Where the money comes from | The two come from different tables in the same briefing, which does not reconcile them. | C12, C38, C39 |
| Scotland: Where the money comes from | The table does not show which source pays for schools in particular. | C38 |
| Scotland: Where the money comes from | Each council sets, collects and keeps its council tax. | C38 |
| Scotland: Where the money comes from | The average increase for 2026-27 was 7.7% (Scottish Parliament Information Centre, 2026). | C38 |
| Scotland: Where the money comes from | Buildings. The Scottish Government plans £100,900,000 in 2026-27 to help councils pay for schools built under two national programs, one of them a public-private partnership, for which councils pay continuing charges (committee paper, 2026). | C17 |
| Scotland: Where the money comes from | Private schools. Fees at private schools throughout the United Kingdom have carried value-added tax (VAT) at 20% since January 1, 2025 (HM Revenue and Customs). | B47 |
| Scotland: Where the money comes from | The tax goes to the UK government. | B47 |
| Scotland: Where the money comes from | The United Kingdom page covers the court case about it: the Court of Appeal upheld the tax in 2026, and the Supreme Court has heard a further appeal. | B47 |
| Scotland: Reform history | The timeline below traces the councils' duty to provide schools, the delegation of budgets to headteachers and changes in how much council funding is reserved for set purposes. | - |
| Scotland: Reform history | Select an event to read more. | - |
| Scotland: Key cases | No Scottish ruling was found on a council's school budget or on how Scotland divides school funding. | F8 |
| Scotland: Key cases | That is the result of a limited search, not proof that no such ruling exists. | F8 |
| Scotland: Key cases | The search covered the titles in the Scottish courts' published index and the website of the Judiciary of Scotland, not the full text of judgments. | F8 |
| Scotland: Key cases | Two free collections of judgments, held by the UK National Archives and the British and Irish Legal Information Institute (BAILII), do not allow automated reading and were not searched. | F8 |
| Scotland: Key cases | The one ruling found on a funding rate concerned milk for pre-school children, not schools (Judiciary of Scotland, 2022). | F8 |
| Scotland: What to watch | 2027-28 budget. Provisional council allocations were published on December 10, 2026. | C42 |
| Scotland: What to watch | The Scottish Parliament votes on final amounts in February 2027 (Scottish Parliament Information Centre). | C42 |
| Scotland: What to watch | Teaching time. An agreement would limit class contact, the time a teacher spends teaching classes, to 21 hours a week, from August 2027 in primary and special schools and August 2029 in secondary schools, with full funding from the Scottish Government (joint agreement). | C25 |
| Scotland: What to watch | A parliamentary committee reported in November 2026 that the Scottish spending review, which plans budgets several years ahead, did not mention the extra funding needed (committee report). | C24, C30 |
| Scotland: What to watch | Free school meals as a measure. As free meals become universal in primary schools, a different way to allocate the Pupil Equity Fund may be needed (committee paper). | C18 |
| Scotland: Timeline 1980 | Scotland: the Education (Scotland) Act 1980 set out education authorities' duty to secure adequate and efficient school education. | C1, C2 |
| Scotland: Timeline 1993 | Scotland: devolved school management was introduced, passing control of some spending from councils to schools. | F51 |
| Scotland: Timeline 1998 | Scotland: the Scotland Act 1998 provided for UK government payments to a new devolved government, now called the Scottish Government. | F71 |
| Scotland: Timeline 2000 | Scotland: the Standards in Scotland's Schools etc. Act 2000 required every council to have a scheme delegating school budgets to headteachers. | C4, F52 |
| Scotland: Timeline 2007 | Scotland: the Scottish Government and councils signed an agreement, the concordat, to reduce the amount of council funding reserved for set purposes. | F53 |
| Scotland: Timeline 2015 | Scotland: the Scottish Attainment Challenge began, with a fund aimed at the attainment gap linked to poverty. | F54 |
| Wales: At a glance | In Wales, each of the 22 councils sets its own schools budget and its own formula for dividing it. | - |
| Wales: At a glance | Welsh regulations set the limits: at least 70% of the money for primary and secondary schools must follow pupil numbers, and every formula must take account of deprivation. | - |
| Wales: At a glance | Councils pay for schools mainly from Welsh Government grant, redistributed business rates and council tax. | - |
| Wales: At a glance | Wales sets no national value per pupil. | - |
| Wales: At a glance | New regulations will govern budgets from the 2027-28 financial year. | - |
| Wales: How the money is allocated | This page covers state-funded schools in Wales for pupils aged about 4 or 5 to 16. | B45 |
| Wales: How the money is allocated | It says "state-funded" and not "public" because the American meaning of "public school" does not carry over: some private schools, which charge fees, "are 'public schools'" by name (Valuation Office Agency manual for England and Wales). | B45 |
| Wales: How the money is allocated | Wales is one of the four nations of the United Kingdom. | B45 |
| Wales: How the money is allocated | The others are England, Scotland and Northern Ireland. | B45 |
| Wales: How the money is allocated | Each has its own system, and the United Kingdom page compares them. | B45 |
| Wales: How the money is allocated | Unless a passage says otherwise, figures are for the 2026-27 financial year, which runs from April 1 to March 31. | - |
| Wales: How the money is allocated | Amounts are written in full, and many official sources round them, so a figure ending in several zeros is usually a rounded one. | - |
| Wales: How the money is allocated | State-funded schools in Wales are maintained schools: the council gives each one a budget and pays for it from public money. | D1, A9, B8, D31 |
| Wales: How the money is allocated | The part of the School Standards and Framework Act 1998 that governs their budgets applies in both England and Wales, but Wales has its own regulations and its own ministers. | D1, D31 |
| Wales: How the money is allocated | It has no academies, the trust-run schools found in England (1998 Act, Part II, Chapter IV; Academies Act 2010, s. 1). | D1, D31 |
| Wales: How the money is allocated | For the 2026-27 financial year the rules are the School Funding (Wales) Regulations 2010, as amended. | D1, D31 |
| Wales: How the money is allocated | New regulations apply from 2027-28 (see "What to watch"). | D1, D31 |
| Wales: How the money is allocated | Diagram: Wales, four steps | D3, D8 |
| Wales: Step 1: Funding for the 22 councils | The Welsh Government divides general funding among the councils. | D6 |
| Wales: Step 1: Funding for the 22 councils | Welsh Ministers set the amounts, and the basis for sharing them, in a report that the Senedd, the Welsh Parliament, must approve (Local Government Finance Act 1988, Part V). | D6 |
| Wales: Step 1: Funding for the 22 councils | The calculation starts from each council's Standard Spending Assessment, a central assessment of what it needs to spend on all services. | D21 |
| Wales: Step 1: Funding for the 22 councils | The assessments total £8,966,245,087. | D21 |
| Wales: Step 1: Funding for the 22 councils | The calculation also assumes how much each council will raise from council tax (Audit Wales). | D21 |
| Wales: Step 1: Funding for the 22 councils | Councils receive £5,441,639,028 of revenue support grant, £1,099,899,000 of redistributed business rates and £14,106,507 of additional top-up funding (StatsWales). | D8 |
| Wales: Step 1: Funding for the 22 councils | The assessments include £3,559,544,154 for education, but such amounts "are in no way intended as spending targets" (StatsWales). | D9 |
| Wales: Step 1: Funding for the 22 councils | In 2019 the main education indicators were pupil numbers, eligibility for free school meals and population in small settlements (Sibieta, 2019). | D13 |
| Wales: Step 2: The schools budget | The schools budget is what the council decides to spend on schools and pupils from all its funding. | D3 |
| Wales: Step 2: The schools budget | It must decide the amount and notify Welsh Ministers and its schools before February 14 (2010 regulations, reg. 5). | D3 |
| Wales: Step 2: The schools budget | If the proposed budget appears inadequate, Welsh Ministers have 14 days in which they may give notice of a minimum amount (1998 Act, s. 45B). | D1 |
| Wales: Step 2: The schools budget | The council then takes out what it will spend centrally. | D3 |
| Wales: Step 2: The schools budget | The regulations list what it may hold back, such as some provision for special educational needs, and fees at independent schools for pupils it places there. | D3 |
| Wales: Step 2: The schools budget | Everything left is the individual schools budget, and all of it must go to schools (2010 regulations, regs. 7-8 and Sch. 2). | D3 |
| Wales: Step 3: The council's formula | Each council sets its own formula. | D3, D4 |
| Wales: Step 3: The council's formula | It must consult every school and its schools forum, a local body made up mostly of school representatives, about changes (reg. 11; Schools Forums (Wales) Regulations 2003). | D3, D4 |
| Wales: Step 3: The council's formula | The forum does not set the formula. | D3, D4 |
| Wales: Step 3: The council's formula | The main rules in the 2010 regulations are: | D3, D4 |
| Wales: Step 3: The council's formula | At least 70% of the individual schools budget for primary and secondary schools must be allocated by pupil numbers. This may include weights for age and some funding for special educational needs places. / Reg. 23 | D3 |
| Wales: Step 3: The council's formula | The formula must include a factor for social deprivation. / Reg. 18(2) | D3 |
| Wales: Step 3: The council's formula | Other listed factors are optional. They include premises, salaries and protection for schools that would lose more than 5%. / Reg. 18, Sch. 3 | D3 |
| Wales: Step 3: The council's formula | Factors not on the list may distribute no more than 1% of the schools budget. / Sch. 3, para. 28 | D3 |
| Wales: Step 3: The council's formula | The formula may not make allowance for Welsh Government grants a school receives. / Reg. 10(3) | D3 |
| Wales: Step 3: The council's formula | No minimum funding guarantee for schools was found in the regulations, and Wales sets no national value per pupil. | D15 |
| Wales: Step 3: The council's formula | The Vale of Glamorgan Council shows how one council does it. | D15 |
| Wales: Step 3: The council's formula | Its 2026-27 formula gives £3,239.16 for each pupil in Years 3 to 6, the last four years of primary school, and £4,405.93 for each in Years 7 to 9, the first three of secondary school. | D15 |
| Wales: Step 3: The council's formula | It allocates 70.24% of its schools' budget, leaving out sixth forms (the classes for pupils above compulsory school age), by age-weighted pupil numbers (Vale of Glamorgan Council). | D15 |
| Wales: Step 3: The council's formula | Those values apply only in that council. | D15 |
| Wales: Step 3: The council's formula | They cannot be compared with the values in the national formula that England uses, because the two formulas cover different costs. | D15 |
| Wales: Step 4: Each school's budget | The council must tell each school its budget share before March 31, explain how it was worked out and estimate the next two years (reg. 9). | D3 |
| Wales: Step 4: Each school's budget | The governing body may spend it for any purposes of the school, and the money remains the council's until spent (1998 Act, ss. 49-50). | D1 |
| Wales: Step 4: Each school's budget | A council may direct how a school uses a surplus of £50,000 or more (primary) or £100,000 or more (secondary and special), and may recover it if the school does not comply (2010 regulations, Sch. 4). | D3 |
| Wales: Step 4: Each school's budget | Each council must publish a budget statement showing its formula and every school's share (1998 Act, s. 52; 2002 regulations). | D2, D5 |
| Wales: Step 4: Each school's budget | Councils budgeted £4,087,000,000 for schools in 2026-27. (The £3,559,544,154 in Step 1 is a different measure: part of an assessment used to share out grant, not a budget.) That is £9,241 a pupil: £7,346 delegated to schools and £1,894 kept for central services, amounts that do not add exactly because of rounding. | D39 |
| Wales: Step 4: Each school's budget | The share delegated varies from 72% to 85% among councils. | D39 |
| Wales: Step 4: Each school's budget | The figures cover nursery, primary, secondary and special schools, sixth forms and school transport, and leave out building costs. | D39 |
| Wales: Step 4: Each school's budget | They cannot be compared with the per-pupil figure on the England page, which covers different costs (Welsh Government). | D39 |
| Wales: Grants | Schools and councils also receive specific grants from the Welsh Government. | D18 |
| Wales: Grants | One is the Pupil Development Grant. | D18 |
| Wales: Grants | Schools' published statements describe using it to support disadvantaged pupils, including those eligible for free school meals, and it appears there as a separate allocation (Ysgol Penrhyn Dewi, 2026-27). | D18 |
| Wales: Grants | Its 2026-27 rates are not given here, because the Welsh Government's website could not be read for this page. | D18 |
| Wales: Additional learning needs | Wales has replaced the special educational needs system with one for additional learning needs. | D20 |
| Wales: Additional learning needs | A pupil with such needs has an individual development plan, which either the school's governing body or the council must prepare and maintain (Additional Learning Needs and Education Tribunal (Wales) Act 2018, explanatory notes). | D20 |
| Wales: Additional learning needs | The money comes from councils' general funding, and councils use different formulas for it. | D21 |
| Wales: Additional learning needs | In 2025-26, councils' budgets for these needs came to £668,000,000. | D21 |
| Wales: Additional learning needs | Of that, 40% was allocated to mainstream schools and 29% to special schools, and councils kept 31% (Audit Wales). | D21 |
| Wales: Additional learning needs | From 2026-27, £4,000,000 of the general funding recognizes the pay of the school staff who coordinate this support (Audit Wales). | D21 |
| Wales: Early years, sixth forms and private schools | Early years. Nursery classes in maintained schools can be funded through the council's formula. | D3 |
| Wales: Early years, sixth forms and private schools | Nursery education elsewhere is paid from money the council holds centrally (2010 regulations, reg. 13 and Sch. 2). | D3 |
| Wales: Early years, sixth forms and private schools | Sixth forms. A public body for Wales, Medr (the Commission for Tertiary Education and Research), makes grants to councils for school sixth forms: £121,682,128 for 2026-27 (Tertiary Education and Research (Wales) Act 2022, s. 101; Medr). | D27, D28 |
| Wales: Early years, sixth forms and private schools | The council must include an amount for sixth-form pupils in the school's budget share (2010 regulations, reg. 19). | D3 |
| Wales: Early years, sixth forms and private schools | Independent schools. An independent school is, in outline, a school with five or more full-time pupils of compulsory school age that no council maintains (Education Act 1996, s. 463). | D29 |
| Wales: Early years, sixth forms and private schools | These schools are outside the formula, though a council may pay fees for a pupil with special educational needs whom it places in one (2010 regulations, Sch. 2). | D3 |
| Wales: Where the money comes from | All public education spending. HM Treasury, the UK finance ministry, counts £6,174,000,000 of public spending on education in Wales in the 2025-26 financial year (Country and Regional Analysis 2026, table A.13). | B41 |
| Wales: Where the money comes from | That covers everything from early years to colleges, universities and research, so it is much larger than school funding, and it does not show who paid. | B41 |
| Wales: Where the money comes from | The United Kingdom page gives the same figure for each nation. | B41 |
| Wales: Where the money comes from | The UK government's block grant. Education is devolved: it is the responsibility of the Senedd and the Welsh Government, not the UK government. | B4 |
| Wales: Where the money comes from | The UK government pays the Welsh Government a block grant from money voted by the UK Parliament (Government of Wales Act 2006, s. 118). | B4 |
| Wales: Where the money comes from | The grant is not divided by service, and no part of it is fixed for schools. | B4 |
| Wales: Where the money comes from | It changes when the UK government changes planned spending in England, by a rule called the Barnett formula, which the United Kingdom page explains. | B4 |
| Wales: Where the money comes from | Councils' general funding. Council budgets for education in Wales "are funded mainly from shares of revenue support grant, council tax and redistributed non-domestic rates," with specific Welsh Government grants in addition (Welsh Government). | D39 |
| Wales: Where the money comes from | For the 2026-27 financial year, councils' budget requirement for all services is £9,003,474,218. | D10 |
| Wales: Where the money comes from | In law that is a council's planned spending less the other income it expects (Local Government Finance Act 1992, s. 32). | D7 |
| Wales: Where the money comes from | They expect to collect £2,452,504,194 of council tax (StatsWales). | D10 |
| Wales: Where the money comes from | The grant and business rate amounts are in Step 1 above. | D39, D10 |
| Wales: Where the money comes from | No official share for schools alone was found. | D39, D10 |
| Wales: Where the money comes from | Schools' combined reserves, the money they carry from year to year, were £301,435,509 at the end of 2021-22 and £14,030,449 at the end of 2025-26 (StatsWales). | D25 |
| Wales: Where the money comes from | The association that represents Welsh councils wrote in 2025 that reserves "have been largely exhausted" and that school deficits were growing (Welsh Local Government Association). | D22 |
| Wales: Where the money comes from | Buildings. The Welsh Government supports school building through a program called Sustainable Communities for Learning (Audit Wales). | D32 |
| Wales: Where the money comes from | The governing body of a voluntary aided school, a type of maintained school, pays for certain repairs and alterations, and grants may cover up to 85% (1998 Act, Sch. 3). | D30 |
| Wales: Where the money comes from | Private schools. Fees at private schools throughout the United Kingdom have carried value-added tax (VAT) at 20% since January 1, 2025 (HM Revenue and Customs). | B47 |
| Wales: Where the money comes from | The tax goes to the UK government. | B47 |
| Wales: Where the money comes from | The United Kingdom page covers the court case about it: the Court of Appeal upheld the tax in 2026, and the Supreme Court has heard a further appeal. | B47 |
| Wales: Reform history | The timeline below begins with Acts that applied to England and Wales together. | - |
| Wales: Reform history | Wales has since made its own regulations on school budgets and its own law on additional learning needs. | - |
| Wales: Reform history | Select an event to read more. | - |
| Wales: Key cases | No ruling was found on a Welsh council's school funding formula or on a school's delegated budget. | - |
| Wales: Key cases | That is the result of a limited search, not proof that no such ruling exists. | - |
| Wales: Key cases | Wales shares its courts with England. | - |
| Wales: Key cases | The search covered the judiciary's website for England and Wales, all years, mainly by title, because its search does not reliably read the full text of judgments. | - |
| Wales: Key cases | Two free collections of judgments, held by the UK National Archives and the British and Irish Legal Information Institute (BAILII), do not allow automated reading and were not searched. | - |
| Wales: What to watch | New funding regulations. Regulations that come into force on January 31, 2027, will govern budgets from the 2027-28 financial year. | D34 |
| Wales: What to watch | They keep the 70% rule. | D34 |
| Wales: What to watch | Councils must publish their formulas online and take into account whether a school's budget share would fall by more than 5% in each of two years running. | D34 |
| Wales: What to watch | The rules define how deprivation is measured, and separate the money for additional learning needs into two parts (School Funding, Budget Statements and Outturn Statements (No. 2) (Wales) Regulations 2026). | D34 |
| Wales: What to watch | 2027-28 settlement. The settlement is the yearly division of Welsh Government funding among councils. | D38 |
| Wales: What to watch | Under a deal between the Welsh Government and the Labour Group, that funding is to rise by 4.0%, with at least 3.7% for each council and £60,000,000 more for additional learning needs (Welsh Local Government Association). | D38 |
| Wales: Timeline 1944 | England and Wales: the Education Act 1944 provided for annual government grants to local education authorities (the term then used for councils responsible for education) and set who paid the costs of voluntary schools. | F20, F80 |
| Wales: Timeline 1988 | England and Wales: the Education Reform Act 1988 required local authorities to give schools budget shares set by a formula, and created grant-maintained schools. | F21 |
| Wales: Timeline 1998 | England and Wales: the School Standards and Framework Act 1998 gave every maintained school a budget share and a delegated budget. | F22 |
| Wales: Timeline 1998 | Wales: the Government of Wales Act 1998 provided for UK government payments to a new devolved assembly, now called the Senedd. | F40 |
| Wales: Timeline 2002 | England and Wales: the Education Act 2002 created schools forums, local bodies of school representatives, and a general power to pay education grants. | F23 |
| Wales: Timeline 2010 | Wales: the School Funding (Wales) Regulations 2010 set the current rules for councils' school funding formulas. | F42, D3 |
| Wales: Timeline 2018 | Wales: the Additional Learning Needs and Education Tribunal (Wales) Act 2018 set up a new system to replace special educational needs law. | F43 |
| Wales: Timeline 2026 | Wales: new school funding regulations were made, to apply from the 2027-28 financial year. | D34 |
| Northern Ireland: At a glance | Northern Ireland uses one common formula to set the budget of nearly every state-funded school. | - |
| Northern Ireland: At a glance | The Department of Education sets the total and runs the formula, and the Education Authority, a single public body, pays the schools. | - |
| Northern Ireland: At a glance | Most of the money follows pupil numbers, weighted by age. | - |
| Northern Ireland: At a glance | The rest reflects deprivation, school size, premises and other factors. | - |
| Northern Ireland: At a glance | Most money for special educational needs is held by the Education Authority, outside the formula. | - |
| Northern Ireland: At a glance | As of December 23, 2026, Northern Ireland had no agreed budget for 2026-27. | - |
| Northern Ireland: How the money is allocated | This page covers state-funded schools in Northern Ireland for pupils aged about 4 or 5 to 16. | B45 |
| Northern Ireland: How the money is allocated | It says "state-funded" and not "public" because the American meaning of "public school" does not carry over: some private schools, which charge fees, "are 'public schools'" by name (Valuation Office Agency manual for England and Wales). | B45 |
| Northern Ireland: How the money is allocated | Northern Ireland is one of the four nations of the United Kingdom. | B45 |
| Northern Ireland: How the money is allocated | The others are England, Scotland and Wales. | B45 |
| Northern Ireland: How the money is allocated | Each has its own system, and the United Kingdom page compares them. | B45 |
| Northern Ireland: How the money is allocated | Unless a passage says otherwise, figures are for the 2026-27 financial year, which runs from April 1 to March 31. | - |
| Northern Ireland: How the money is allocated | Amounts are written in full, and many official sources round them, so a figure ending in several zeros is usually a rounded one. | - |
| Northern Ireland: How the money is allocated | Northern Ireland has one formula for nearly all state-funded schools. | E5, E4, E7 |
| Northern Ireland: How the money is allocated | A state-funded school there is called grant-aided, and there are several kinds. | E5, E4, E7 |
| Northern Ireland: How the money is allocated | Controlled schools are managed by the Education Authority, a single public body for the whole of Northern Ireland. | E5, E4, E7 |
| Northern Ireland: How the money is allocated | Voluntary schools are not managed by the Authority, and there are two kinds. | E5, F82 |
| Northern Ireland: How the money is allocated | Voluntary grammar schools are secondary schools that the law classes as grammar schools, either because they charged fees, or could have, before a 1989 reform, or because the Department of Education has since designated them. | E5, F82 |
| Northern Ireland: How the money is allocated | The other voluntary schools are called maintained schools, and they include Catholic maintained schools (1986 Order, art. 2). | E5, F82 |
| Northern Ireland: How the money is allocated | Integrated schools educate together pupils of different cultures and religious beliefs and of none, including reasonable numbers of both Protestant and Roman Catholic pupils (Integrated Education Act (Northern Ireland) 2022, s. 1). | F81 |
| Northern Ireland: How the money is allocated | An integrated school is either controlled or grant-maintained integrated, a class of its own. | E5, F82, E4, E7 |
| Northern Ireland: How the money is allocated | Voluntary grammar and grant-maintained integrated schools have their own governing bodies and receive grants (1986 Order, art. 2; 1989 Order; Common Funding Scheme 2026-27). | E5, E4, E7 |
| Northern Ireland: How the money is allocated | The Department of Education must prepare a common funding scheme, the document that sets the rules for school budgets, containing a common funding formula, and the Education Authority must give effect to it (Education and Libraries (Northern Ireland) Order 2003, arts. 3-4). | E1 |
| Northern Ireland: How the money is allocated | Special schools and hospital schools are outside it. | E1 |
| Northern Ireland: How the money is allocated | Diagram: Northern Ireland, four steps | E1, E9 |
| Northern Ireland: Step 1: The Department's budget | The Northern Ireland Executive, the devolved government, proposes budgets and the Assembly legislates for them. | E20 |
| Northern Ireland: Step 1: The Department's budget | As of December 23, 2026, the Executive has not agreed a budget for 2026-27. | E20 |
| Northern Ireland: Step 1: The Department's budget | A Budget Act authorizes spending in the meantime (Budget Act (Northern Ireland) 2026). | E20 |
| Northern Ireland: Step 1: The Department's budget | On December 22, 2026, the UK government announced that all four Executive parties had accepted its offer of £1,500,000,000 over three years. | E30 |
| Northern Ireland: Step 1: The Department's budget | The offer is to the Executive, whose budget covers all its services and not only schools. | E30 |
| Northern Ireland: Step 1: The Department's budget | The Executive must still agree and legislate for a budget (Northern Ireland Office). | E30 |
| Northern Ireland: Step 2: The total for schools | The amount delegated to schools is the Aggregated Schools Budget, £1,790,999,000 (Department of Education). | E14 |
| Northern Ireland: Step 2: The total for schools | The Department allocated this amount although the Executive had not agreed a budget. | E13 |
| Northern Ireland: Step 2: The total for schools | The sources read do not explain how the total was set or how it was divided between the two streams, which have separate formulas (Final Opening values): | E13 |
| Northern Ireland: Step 2: The total for schools | Nursery and primary schools / £791,870,659 / £3,220.12 | E14, E13 |
| Northern Ireland: Step 2: The total for schools | Post-primary (secondary) schools / £999,128,341 / £3,199.00 | E14, E13 |
| Northern Ireland: Step 3: The common formula | The Department first sets aside the money for every other factor. | E10 |
| Northern Ireland: Step 3: The common formula | It then divides what is left by the total number of weighted pupils (Common Funding Scheme 2026-27, paras. 4.3 and 5.3). | E10 |
| Northern Ireland: Step 3: The common formula | The value of one weighted pupil, called the age-weighted pupil unit, is therefore a result of the budget and not a price fixed in advance. | E9 |
| Northern Ireland: Step 3: The common formula | It is an amount of money: £3,220.12 for primary and £3,199.00 for post-primary schools (Step 2). | E9 |
| Northern Ireland: Step 3: The common formula | Pupils are counted in the school census in the October before the financial year. | E9 |
| Northern Ireland: Step 3: The common formula | Pupils above a school's approved enrollment number, with exceptions, count as zero (Common Funding Scheme, Annex B). | E9 |
| Northern Ireland: Step 3: The common formula | Each pupil is multiplied by a weight. | E11, E10 |
| Northern Ireland: Step 3: The common formula | In Northern Ireland primary school is Years 1 to 7, and secondary school begins with Year 8. | E7, E10, E11, E12 |
| Northern Ireland: Step 3: The common formula | A primary pupil counts as 1.08, and so brings a school 1.08 times the unit; a pupil in Years 8 to 12 as 1.68, and a pupil in Years 13 and 14 as 2.18. | E7, E10, E11, E12 |
| Northern Ireland: Step 3: The common formula | The extra amounts in the table below that are stated as parts of a unit are parts of the same sum of money, added for each qualifying pupil. | E7, E10, E11, E12 |
| Northern Ireland: Step 3: The common formula | Full-time nursery school pupils count as 1.452. | E11, E10 |
| Northern Ireland: Step 3: The common formula | Pupils in specialist classes, which are classes in ordinary schools for pupils with special educational needs, have lower weights, such as 0.78 in primary schools, because the Education Authority pays for the staff of those classes (Annexes G and H; Scheme). | E7, E10, E11, E12 |
| Northern Ireland: Step 3: The common formula | Pupils in the preparatory (primary) departments of some grammar schools count as 0.27. | E11, E10 |
| Northern Ireland: Step 3: The common formula | The other factors are (Scheme, parts 4 and 5; values in Annexes G and H): | E10, E11 |
| Northern Ireland: Step 3: The common formula | Premises / Every school: 40% by floor area, 60% by pupils / Primary: £8.616 per square meter and £88.99 per pupil. Post-primary: £8.62 and £156.53 | E10, E11 |
| Northern Ireland: Step 3: The common formula | Social deprivation / Schools by pupils entitled to free school meals, with a higher rate where the proportion is higher / Primary: £613.60 to £1,227.20 per eligible pupil. Post-primary: £379.18 to £758.36 | E10, E11 |
| Northern Ireland: Step 3: The common formula | Additional social deprivation / A set fund of £10,000,000, of which £5,500,000 for nursery and primary schools; the post-primary part goes only to schools with the highest proportions / Varies by band; £31.73 to £147.95 in primary schools | E10, E11 |
| Northern Ireland: Step 3: The common formula | Low attainment (post-primary) / Schools by pupils' results at the end of primary school, averaged over up to three years / £1,037.99 for each unit, a count based on those results | E10, E11 |
| Northern Ireland: Step 3: The common formula | Small schools / Primary schools under 300 pupils; post-primary under 550 / Up to £66,550 primary, £226,269 post-primary, falling to zero | E10, E11 |
| Northern Ireland: Step 3: The common formula | Foundation stage (primary) / Schools with pupils in Years 1 and 2, the foundation stage / £12,000, plus £350.45 for each pupil above 10 in those years | E10, E11 |
| Northern Ireland: Step 3: The common formula | Principals' release time (primary) / Schools under 300 pupils / Up to £16,420, falling to zero | E10, E11 |
| Northern Ireland: Step 3: The common formula | Teachers' salary protection / Schools whose teacher costs are above the average / From 100% of the extra cost in the smallest schools to 10% in those with 30 or more teachers | E10, E11 |
| Northern Ireland: Step 3: The common formula | Newcomer pupils / Pupils who need to learn the language of instruction and share no language with the teacher, for a limited number of years / Half a pupil unit | E10, E11 |
| Northern Ireland: Step 3: The common formula | Pupils from Traveller communities and Roma pupils; children in the care of the authorities / Each pupil / Half a pupil unit | E7, E10, E11, E12 |
| Northern Ireland: Step 3: The common formula | Children of armed forces personnel / Each pupil / One fifth of a pupil unit | E10, E11 |
| Northern Ireland: Step 3: The common formula | Irish-medium education / Schools and units teaching in Irish / 0.055 of a pupil unit (primary) or 0.2 (post-primary), plus support for units | E10, E11 |
| Northern Ireland: Step 3: The common formula | Administration, and building maintenance of the kind the Education Authority does for other schools ("landlord maintenance") / Voluntary grammar and grant-maintained integrated schools, which pay costs the Education Authority meets for others / By pupils and floor area | E7, E10, E11, E12 |
| Northern Ireland: Step 3: The common formula | The values in this second table come from the scheme's annexes, which use an earlier version of the 2026-27 budget. | E14 |
| Northern Ireland: Step 3: The common formula | The Department then added £8,041,000 (Department of Education), and the pupil unit values above are the final ones. | E14 |
| Northern Ireland: Step 3: The common formula | The sources read do not say whether the addition changed any other value. | E14 |
| Northern Ireland: Step 4: Each school's budget share | The Department calculates the share and the Education Authority pays it (Scheme, para. 3.2). | E9 |
| Northern Ireland: Step 4: Each school's budget share | In controlled and maintained schools, the Authority puts the money at the disposal of the Board of Governors, which may spend it as it thinks fit for the purposes of the school (2003 Order, art. 7). | E1 |
| Northern Ireland: Step 4: Each school's budget share | Governors must agree a financial plan and submit it for approval (Scheme, part 7). | E12 |
| Northern Ireland: Step 4: Each school's budget share | Voluntary grammar and grant-maintained integrated schools receive their share as a maintenance grant, which pays for running the school and not for buildings (1998 Order, arts. 61 and 63). | E2 |
| Northern Ireland: Step 4: Each school's budget share | The Authority may suspend delegation when a board does not follow the rules or manages the money unsatisfactorily (1998 Order, Part VII). | E2 |
| Northern Ireland: Money held outside school budgets | The Education Authority keeps funds for costs such as rates (the tax on property), long-term staff absence, and a contingency fund. | E7, E10, E11, E12 |
| Northern Ireland: Money held outside school budgets | The contingency fund helps a school whose enrollment rises during the year by 5% or by 10 pupils, whichever is less (Scheme, part 6). | E12 |
| Northern Ireland: Money held outside school budgets | Other money is earmarked for programs such as Extended Schools, for schools in the most disadvantaged areas (Department of Education). | E32 |
| Northern Ireland: Worked check: Ballyholme Primary School | The Atlas recalculated the budget of one controlled primary school in Bangor. | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | It had 614 pupils in October 2025, of whom 170 were in Years 1 and 2 and 30 were entitled to free school meals (school census, 2025-26): | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | Weighted pupils / 614 × 1.08 × £3,220.12 / £2,135,325.97 | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | Premises, pupil part / 614 × £88.9916 / £54,640.84 | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | Social deprivation / 30 × £613.60 / £18,408.00 | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | Additional social deprivation / 30 × £31.73 / £951.90 | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | Foundation stage / £12,000 + (170 - 10) × £350.45 / £68,072.00 | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | Calculated / / £2,277,399 | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | Published / / £2,313,989 | E16 |
| Northern Ireland: Worked check: Ballyholme Primary School | The calculation comes within £36,590, or 1.6%, of the published budget (Department of Education). | E14 |
| Northern Ireland: Worked check: Ballyholme Primary School | The missing part depends on figures that are not published by school: its floor area, its teachers' salaries, and any pupils in care, from Traveller or Roma families, or from armed forces families. | E14 |
| Northern Ireland: Special educational needs | When a child's needs call for it, the Education Authority must make a statement of special educational needs and arrange the provision it sets out (Education (Northern Ireland) Order 1996, art. 16). | E22 |
| Northern Ireland: Special educational needs | Most of this money is outside the formula. | E10 |
| Northern Ireland: Special educational needs | A pupil with a statement in an ordinary class brings the school the same weighted funding as any other pupil, and the Authority pays the additional cost of the statement (Scheme). | E10 |
| Northern Ireland: Special educational needs | In 2025-26 the Authority's budget for special educational needs was £714,900,000. | E27 |
| Northern Ireland: Special educational needs | It covered special schools, specialist classes, classroom assistants for pupils with statements, and transport (Department of Education, 2026). | E27 |
| Northern Ireland: Special educational needs | A special school outside the scheme receives a sum from the Authority for the kinds of spending that the Authority specifies (1998 Order, art. 60). | E2 |
| Northern Ireland: Early years, ages 16 to 18 and private schools | Early years. Nursery schools and classes are inside the formula. | E31 |
| Northern Ireland: Early years, ages 16 to 18 and private schools | Other pre-school providers were funded separately, with about £45,000,000 in 2025-26 (Department of Education, 2026). | E31 |
| Northern Ireland: Early years, ages 16 to 18 and private schools | Ages 16 to 18. Pupils in Years 13 and 14 are inside the post-primary formula, at the higher weight if they are taking A levels (advanced school-leaving qualifications) or equivalent courses (Scheme, Annex B). | E9 |
| Northern Ireland: Early years, ages 16 to 18 and private schools | Independent schools. An independent school is one that is not grant-aided (1986 Order, art. 2), so it is outside the scheme. | E5 |
| Northern Ireland: Where the money comes from | All public education spending. HM Treasury, the UK finance ministry, counts £4,560,000,000 of public spending on education in Northern Ireland in the 2025-26 financial year (Country and Regional Analysis 2026, table A.13). | B41 |
| Northern Ireland: Where the money comes from | That covers everything from early years to colleges, universities and research, so it is much larger than school funding, and it does not show who paid. | B41 |
| Northern Ireland: Where the money comes from | The United Kingdom page gives the same figure for each nation. | B41 |
| Northern Ireland: Where the money comes from | The UK government's block grant. Education is devolved: it is the responsibility of the Northern Ireland Assembly and Executive, not the UK government. | B5 |
| Northern Ireland: Where the money comes from | The UK government pays the Executive a block grant from money voted by the UK Parliament (Northern Ireland Act 1998, s. 58). | B5 |
| Northern Ireland: Where the money comes from | The grant is not divided by service, and no part of it is fixed for schools. | B5 |
| Northern Ireland: Where the money comes from | It changes when the UK government changes planned spending in England, by a rule called the Barnett formula, which the United Kingdom page explains. | B5 |
| Northern Ireland: Where the money comes from | The Department's budget. The Department of Education pays for schools from its budget. | E28 |
| Northern Ireland: Where the money comes from | Its day-to-day budget for the 2025-26 financial year, the latest with a full breakdown, was £3,362,500,000 (Department of Education, 2026, table 1). | E28 |
| Northern Ireland: Where the money comes from | The main parts were: | E28 |
| Northern Ireland: Where the money comes from | Aggregated Schools Budget (the formula) / £1,780,000,000 | E28 |
| Northern Ireland: Where the money comes from | Education Authority: special educational needs / £714,900,000 | E28 |
| Northern Ireland: Where the money comes from | Education Authority: school meals / £89,500,000 | E28 |
| Northern Ireland: Where the money comes from | Education Authority: transport, other than for special educational needs / £66,000,000 | E28 |
| Northern Ireland: Where the money comes from | Education Authority: other / £322,300,000 | E28 |
| Northern Ireland: Where the money comes from | Earmarked funds, including maintenance / £112,300,000 | E28 |
| Northern Ireland: Where the money comes from | Early years / £44,500,000 | E28 |
| Northern Ireland: Where the money comes from | Smaller lines make up the rest. | E31 |
| Northern Ireland: Where the money comes from | By 2024-25, 60% of schools were in deficit, with a combined shortfall of £179,000,000 (Department of Education, 2026). | E31 |
| Northern Ireland: Where the money comes from | Local taxes. Northern Ireland has property rates on homes and businesses. | E41 |
| Northern Ireland: Where the money comes from | A regional rate, set by the Department of Finance and the same in every area, helps pay for education and other central services. | E41 |
| Northern Ireland: Where the money comes from | No fixed part of it goes to schools (nidirect). | E41 |
| Northern Ireland: Where the money comes from | It is forecast to raise just over £900,000,000 in 2026-27 (Department of Finance). | E42 |
| Northern Ireland: Where the money comes from | District councils set a separate rate for local services. | E41 |
| Northern Ireland: Where the money comes from | They are not education authorities, and schools are not on the official list of what that rate pays for (nidirect). | E41 |
| Northern Ireland: Where the money comes from | Buildings. The Education Authority meets approved building costs for controlled schools (Scheme, Annex A). | E12 |
| Northern Ireland: Where the money comes from | Voluntary schools receive grants of 100% or 85% of approved costs, depending on their agreement with the Department. | E2, E38, E4 |
| Northern Ireland: Where the money comes from | Some voluntary grammar schools receive no grant for buildings other than for school meals and may charge pupils a fee toward building costs (1998 Order; Department of Education; 1989 Order). | E2, E38, E4 |
| Northern Ireland: Where the money comes from | Private schools. Fees at private schools throughout the United Kingdom have carried value-added tax (VAT) at 20% since January 1, 2025 (HM Revenue and Customs). | B47 |
| Northern Ireland: Where the money comes from | The tax goes to the UK government. | B47 |
| Northern Ireland: Where the money comes from | The United Kingdom page covers the court case about it: the Court of Appeal upheld the tax in 2026, and the Supreme Court has heard a further appeal. | B47 |
| Northern Ireland: Reform history | The timeline below shows the move from separate formulas, one for each education board, to a single formula and a single authority. | - |
| Northern Ireland: Reform history | Select an event to read more. | - |
| Northern Ireland: Key cases | No ruling was found on the common funding formula. | - |
| Northern Ireland: Key cases | That is the result of a limited search, not proof that no such ruling exists. | - |
| Northern Ireland: Key cases | The search covered the judiciary's website for Northern Ireland, all years, by keyword. | - |
| Northern Ireland: Key cases | Two free collections of judgments, held by the UK National Archives and the British and Irish Legal Information Institute (BAILII), do not allow automated reading and were not searched. | - |
| Northern Ireland: Key cases | The rulings found concerned other questions, such as school closure, integrated education and school transport. | - |
| Northern Ireland: What to watch | A multi-year budget. The Executive must agree and legislate for one before the period leading up to the next election to receive the £1,500,000,000 offer (Northern Ireland Office). | E30 |
| Northern Ireland: What to watch | Special educational needs. New regulations planned for September 2026 are now expected in September 2027 (Department of Education). | E26 |
| Northern Ireland: What to watch | The Department has also proposed a budget for special educational needs paid directly to schools (written statement, February 2026). | E48 |
| Northern Ireland: What to watch | Smaller enrollment. Enrollment is projected to fall by about 15.7% over ten years. | E46 |
| Northern Ireland: What to watch | A commission on planning schools is due to report by December 2027 (Department of Education). | E46 |
| Northern Ireland: Timeline 1989 | Northern Ireland: the Education Reform (Northern Ireland) Order 1989 required each education and library board, one of several public bodies that each covered part of Northern Ireland, to fund schools through a formula. | F60 |
| Northern Ireland: Timeline 1998 | Northern Ireland: the Northern Ireland Act 1998 provided for UK government payments to a new devolved government. | F72 |
| Northern Ireland: Timeline 2003 | Northern Ireland: the Education and Libraries (Northern Ireland) Order 2003 replaced the boards' separate formulas with one common funding scheme. | F62, E8 |
| Northern Ireland: Timeline 2014 | Northern Ireland: the Education Act (Northern Ireland) 2014 created the Education Authority, which replaced five education and library boards. | E6, E3 |
| Northern Ireland: Timeline 2022 | Northern Ireland: the Integrated Education Act (Northern Ireland) 2022 required a strategy that states funding commitments for integrated schools. | F64 |
