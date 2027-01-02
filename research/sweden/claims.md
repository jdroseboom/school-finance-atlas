# Sweden claim table

Page: `src/content/countries/sweden.md` (drafted 2027-01-01) · Branch: `sweden`

## Progress

- 2027-01-01: read the project docs and the France and United Kingdom rulings. Created this branch from an up-to-date `main` (920074b).
- 2027-01-01: tested the official sites (below). Scouted leads by search; every lead below is unverified until it is quoted in the packet.
- 2027-01-01: all seven scope questions answered (below). Core laws saved from data.riksdagen.se, consolidated through December 2026 acts.
- 2027-01-01: three source gatherers started: A formula and figures, B revenue and history, C courts and independent schools (`part-a.md`, `part-b.md`, `part-c.md`).
- 2027-01-01: header map built, uncommitted: `src/components/CountryMap.astro`, `src/data/sweden-counties.json` (made by `research/sweden/make-map.py`) and three changed lines in `src/pages/countries/[id].astro`. Snapshots of all 28 existing pages compared: only the home page differs, by its new Sweden link. Checked at 1280 and 375 pixels. `sweden.md` is a stub.
- 2027-01-01: Part C delivered (C1 to C41); quote check rerun by the main session, 101 match. Cautions: HFD 2020 ref. 8 is a preschool case and HFD 2021 ref. 69 concerns preschool class and leisure-time centers; HFD 2020 ref. 22 was decided 3 to 2 and its section (10:35) has since been amended; the Gothenburg judgment of June 2024 has no known appeal outcome; RÅ 2000 ref. 19 concerns the 1995 equalization acts only. New find for the owner: HFD 2024 ref. 46 (Täby), on distributing money by pupils' needs.
- 2027-01-01: Part B delivered (B1 to B42); quote check rerun by the main session, 130 match. Corrections to leads: the duty to distribute money by need dates from act 2014:458 (act 2018:608 only renumbered it); SOU 2026:65 covers upper secondary only, SOU 2025:72 compulsory school. Act 2026:1634's ban for new schools applies only to applications for schools starting after June 30, 2028.
- Preschool class: the saved Education Act shows chapter 9 as repealed by act 2025:729. Its transition rule (point 3) keeps the older rules for teaching before July 1, 2028, so preschool class is still a separate form of school in 2027. Checked by the main session.
- 2027-01-01: Part A delivered (A1 to A26). Parts joined in `sources.md` with D1 to D5, added by the main session; the part files are gone. All 358 quotes match.
- 2027-01-01: `rebuild.py` recalculates income equalization for Stockholm, Danderyd, Flen and Uppsala, and Flen's and Stockholm's amounts to independent schools, each within SEK 1. Cost equalization was not rebuilt.
- 2027-01-01: page drafted, with sources and open questions. Case details, and the count of paying municipalities, rechecked in the saved texts.
- 2027-01-01: lay-reader pass. It retold the path to a municipal and an independent school correctly and sorted law, passed and proposed rules correctly. Fixed: why the two Flen totals differ, the percentage rules, the tax base figures, the adjustment grant, examples of value transfers, and a fuller statement of the 2009 case for equal terms. Kept: the Texas comparison and the 2026 price list examples, which the brief asked for.
- 2027-01-01: every pop-up (17) opened at 375 and 1280 pixels without overflow. Snapshots of the existing pages are unchanged except the home page's new Sweden link.
- 2027-01-01: link check: all 56 external links answered; none dead or blocked. The Tax Agency link now points to the page's current address. Four others redirect to the same document. The court database link for RÅ 2000 ref. 19 answered but showed "not found" in a browser; replaced with the working address (the site uses the record's `gruppKorrelationsnummer`, not its `id`) and read in a browser.
- 2027-01-01: owner approved HFD 2024 ref. 46 (Täby) as the fifth key case. Written from the full opinion.

## Owner decisions

| # | Question (2027-01-01) | Decision |
|---|---|---|
| 1 | Pages | Three standalone pages: Sweden, Denmark, Norway. Any overview waits until all three are done. |
| 2 | Other Nordic countries | Plan all five. Finland and Iceland are planned guides after Norway. |
| 3 | Schools and ages | Preschool class and compulsory school in full, with independent schools in the main text. Short passages on preschool and upper secondary, including the national price list. |
| 4 | Year | 2027 for the law, grants and school amounts; 2025 for actual spending, labeled. |
| 5 | Header map | Approved, with its shared code: a reusable map component for the Nordic guides, a file of Sweden's 21 counties (Statistics Sweden, CC0) and the template lines that use it. Credit "Source: Statistics Sweden", though CC0 does not require it. Compare pages before and after. |
| 6 | Revenue | Main table: 2025 costs by type of school and who runs it (Skolverket). The payer split for 2023 goes in the text, labeled an estimate, with its assumption. |
| 7 | Key cases | Five pop-ups: HFD 2015 ref. 53, HFD 2020 ref. 8, HFD 2020 ref. 22, HFD 2021 ref. 69 and, added later the same day, HFD 2024 ref. 46. Others on the timeline only. Say what was searched. |

## Site tests (2027-01-01, one plain request each, plus robots.txt)

| Site | Result |
|---|---|
| www.riksdagen.se | Answers. robots.txt asks Claude for 1 second between requests. Carries the consolidated Education Act |
| data.riksdagen.se | Answers, but resets connections now and then, including single requests. One request at a time, a few seconds apart |
| www.regeringen.se, www.skolverket.se, www.scb.se, www.domstol.se, www.kolada.se, skr.se | Answer; robots.txt allows the pages needed |
| www.skolinspektionen.se | Answers; its robots.txt returned 401, so its rules are unknown |
| svenskforfattningssamling.se | **Refused (403).** Use the consolidated texts at riksdagen.se; the owner opens the gazette PDFs by hand if needed |

## Claim table

Each claim was checked against the quoted passage on 2027-01-01.

| Part of page | Claim | Support in the packet |
|---|---|---|
| At a glance | 290 municipalities | D2 |
| At a glance | Municipalities provide and pay for most schools; no national amount per pupil | A1, A2, B6, C23. The second half is the Atlas's reading of the laws; see open questions |
| At a glance | One pupil in six at independent schools; most run by companies | C33 |
| At a glance | No fees | B17 |
| Step 1 | Constitutional power to tax; council sets the rate in the budget | B12, B13 |
| Step 1 | Average 2027 rates 20.69 and 11.71 | B11 |
| Step 2 | Purpose; duty to contribute to others' costs | B12, D4 |
| Step 2 | 115 percent; grant below, fee above; county rates based on 2003 rates | A6, D4 |
| Step 2 | Flen: 351,018 - 251,725 = 99,293; x 19.87% = 19,729 | A9; 351,018 = 1.15 x 305,233, rebuild.py |
| Step 2 | Cost equalization: unavoidable costs, standard cost, grant and fee | A6, D4 |
| Step 2 | SEK 2,576 per resident; table of three municipalities | A6, A9, A10 |
| Step 2 | 279 receive, 11 pay; net SEK 125,763,420,996 | D5 (Atlas count), A9 |
| Step 2 | Tax Agency sets amounts by April 15 | A6 |
| Step 2 | Not set aside for schools | B18, B21 (sector grant abolished 1993), B6 |
| Step 2 | Texas recapture comparison | texas.md and its packet (Tex. Educ. Code ch. 49) |
| Step 2 fold | Parts of the standard cost; per-resident figures | A7, A8, D5 |
| Step 3 | Home municipality's duty and definition; free education, books and meals | A2, B17, C23, C24 |
| Step 3 | No minimum amount or share in the laws read | Atlas's reading of A1 to A6; open question |
| Step 4 | Distribute by need, ch. 2 s. 8 b | A1, B32 |
| Step 4 | Basic amount, seven parts, same basis | A3, C28 |
| Step 4 | Administration 3%, VAT 6% | A5 |
| Step 4 | Bettna and Sparreholm table; index; SEK 35 million, 20 million temporary | D1, A21, A22. Atlas added the parts; Flen's own total is 145,265 |
| Step 4 | Danderyd, Stockholm, Flen amounts; Stockholm's autumn condition | A19, A17, A21 |
| Step 4 fold | When set, changed, paid; premises exception; appeal | A5, C29, C32 |
| Extensive needs | Additional amount, refusal ground, home language, holiday school | A3, C28, C2, C5 |
| State grants | SEK 8,544,600,000 and 4,875,000,000; approval; index | A14, A13, A15 |
| Choosing | Municipal school wish and limits | C30 |
| Choosing | Independent schools open to all; limits; selection rules | C25, C26 |
| Choosing | Payment to another municipality | C41 |
| Who runs | Approval conditions | C18 |
| Who runs | 179,000 pupils, 795 schools, shares by type | C33 |
| Who runs | No special rules on profit; free use of grant | C20, D3 |
| Who runs | Reasons given in 2009; Audit Office 2022; government reply; 6 percent | C36, C38, C39, B38 |
| Other schools | Preschool fee 2027 | A26 |
| Other schools | Upper secondary grant and 2026 price list | A25 |
| Other schools | State special and Sami schools | A1 |
| Revenue | 2025 costs; third line by subtraction; transport | B2, B3 |
| Revenue | State share 2023, about 20 percent, and its assumption | B6 |
| Revenue | Revenue shares 2025 (secondary) | B10 |
| Revenue | Property fee 2027; SEK 24,996,987,000 and 618,653,901,000 in 2025 | B16, B9 |
| Revenue | Tax rates 2027 | A10 |
| Timeline 1989-1993 | Teacher posts, vote, 1990 grant, 1993 general grant | B18, B19, B20, B21, B26 |
| Timeline 1992-1996 | 85 percent, 75 percent, equal terms from July 1, 1997 | B22, C35, B23, B24 |
| Timeline 1996, 2005, 2020 | Equalization reforms | B27, B26, B28, B29 |
| Timeline 2000 | RÅ 2000 ref. 19 | C12 |
| Timeline 2009, 2010, 2014 | Equal terms, Education Act, need | B25, B30, B31, B32 |
| Timeline 2012, 2020 (December) | HFD 2012 ref. 46, 2020 ref. 69 with 2017 ref. 35 | C5, C7, C6 |
| Key cases | HFD 2015 ref. 53, 2020 ref. 8, 2020 ref. 22, 2021 ref. 69, 2024 ref. 46 | C1, C2, C3, C4, C8 and the saved opinions |
| Key cases | What was not found | C12 to C14, C40, and the search notes in Part C |
| What to watch | Value-transfer ban: three situations, dates, legal persons only | B36, B37, C21 |
| What to watch | Ten-year school | B40, A4 |
| What to watch | SOU 2025:72 and SOU 2026:65, proposals | B38, B39 |
