# Alabama claim table

Page: `src/content/states/alabama.md` · Source packet: `research/alabama/sources.md`

## Progress

- 2026-12-27: branch `alabama` created from `main` (6b094f1), in the main folder. Official sites tested. Scope questions put to the owner one at a time.
- 2026-12-27: scope questions answered (see Owner decisions). `source-researcher` started on three parts: A formula and figures, B revenue, property tax and history, C courts. Shared brief: `dl/BRIEF.md`.
- 2026-12-27: the owner gave permission to use Chrome. The main session read 45 Code sections and 12 constitutional sections on alaleg.gov there (saved by `dl/save_law.py` to `source-text/s-code.txt` and `s-constitution.txt`). Part S (the law itself) written: 34 sections, 115 quotes matched, 0 missing.
- 2026-12-27: part A finished: 195 quotes matched, 0 missing. Only its headings, cautions and conflicts read so far by the main session.
- 2026-12-27: `rebuild-check.py` rebuilds FY 2027 Foundation Program costs. In all 154 systems, the parts add to the cost and the state share is cost less 10 mills. Teacher units rebuilt from school membership match within 0.05 of a unit in 134 of 154; the large misses are charter schools, which are funded on expected enrollment.
- 2026-12-27: part C (courts) finished: 83 quotes matched, 0 missing. Read in full by the main session. Checked again in the saved opinions: the 1997 rehearing judgment, the 2002 votes and disposition, and the split result in I.L. v. Alabama.
- 2026-12-27: part B (revenue, property tax, history) finished: 147 quotes matched, 0 missing. Parts A and B read in full by the main session. Parts joined into `sources.md` by `dl/join.py`; 526 quotes matched, 0 missing. Unrelated agency pages were cut from one part A quote. Next: owner's choice of key cases, then the draft.
- 2026-12-27: the owner approved six key cases as pop-ups: Weissinger v. Boswell (1971); Alabama Coalition for Equity v. Hunt (1993); Ex parte James (1997); Ex parte James (2002); I.L. v. Alabama with Lynch (2014); Magee v. Boyd (2015). Others are covered in the text or timeline only.
- 2026-12-27: part D added: Act 2026-418, the 2004 vote, the RAISE Fund balance, and the lid. **The Legislature's web page for section 217 drops the fractions in the limits for Classes II and IV.** The ratified text (1 1/2 and 1 1/4 percent) is reprinted in Lynch.
- 2026-12-27: `page-figures.py` rebuilds the FY 2027 RAISE amounts. In all 155 rows the poverty, English learner and gifted amounts equal a whole number of students times the weight, so the floor raised no district's amount.
- 2026-12-27: page drafted. `npm run check` passes. All quotations matched. Every figure traces to the packet or a recorded calculation. Lay-reader and link-checker started.
- 2026-12-27: lay-reader notes applied (25 notes); quote, figure and content checks rerun and passing. All 26 pop-up buttons open, fit and close at 1280 and 375 pixels.
- 2026-12-27: link check: 42 links requested, none dead. The Shanker profile refused the request (403): check by hand. The RAISE guide link redirects to a file dated June 3; it is identical to the copy used and is itself dated May 28, 2026. Skipped: 31 Code and constitution pages (read by hand in the owner's browser) and 8 static.case.law links (robots.txt).
- 2026-12-27, owner on the template: keep the equity lawsuit table in "Key cases"; keep the years in the two James short names; show both statutes in the facts box; list the Code and the constitution once each in Sources, by their home pages (section links stay in the text); keep the example districts, but the newer pages are too long for the audience.
- 2026-12-27: facts box and source list done (80 sources down to 51). Uses a new optional field, `second_statute`, in shared code. Both home pages opened in the owner's browser.
- Length, body words with tables: pilot states average about 3,200; Montana, Ohio, Pennsylvania and Alabama average about 7,800 (Alabama 7,799). The example districts are about 950 of Alabama's words.
- 2026-12-27, owner on length: "Fold the detail. About 4,500 words showing; finer rules open on a click; nothing cut."
- 2026-12-27: 30 fold-outs added (`<details class="more">`, new style in `site.css`). About 4,900 words show, counting table cells and fold titles; about 8,600 with all of them open. All 30 open and close, with no overflow, at 1000 and 375 pixels. Quote, figure and content checks rerun and passing. No second lay-reader pass on the folded page.
- 2026-12-27: owner approved `in-review`; status set and STATUS.md updated. Not committed.
- 2026-12-27: committed (f89ccc0), merged to `main` on this computer (f38889b), and added to draft J with styles for the fold-outs and two statutes. In the review copy, all 26 pop-up buttons and 30 fold-outs work at 1280 and 375 pixels with the site's fonts loaded.
- 2026-12-27: draft J committed (2fcf025) and pushed; live copy matches the build, and its 26 pop-up buttons and 30 fold-outs work.
- 2026-12-27: the shared-code change was made on the `alabama` branch without the separate branch and snapshots that `docs/state-workflow.md` asks for. Checked after the push: the 14 older state pages, France and the United Kingdom page have the same HTML as before, leaving out styles, scripts and the map; pop-ups fit on all 15 state pages at 1280 and 375 pixels.
- Next: whether folding becomes the rule for other pages.
- 2026-12-30: open questions rechecked (packet Part Z). S.B. 242 of 2020 confirmed from the enrolled act and added under "Buildings".

## Court cautions (verified in the opinions)

- **1993 liability order:** declared the school system unconstitutional and enjoined state officers. It set no amount and no formula. Certified final June 9, 1993; not appealed. Dated March 31 in later opinions, "Filed April 1, 1993" on the reprinted copy.
- **Remedy order:** preliminary approval October 22, 1993; approved in modified form December 3, 1993. It called for funding by pupil with weights. Never implemented (Knight, 476 F.3d at 1225).
- **1997:** use the December 3, 1997 rehearing judgment. The liability judgment is affirmed because it was never appealed, not because the court reviewed its correctness. The remedy judgment is vacated.
- **2002:** per curiam, five of eight. Cases dismissed. The court declined to review the liability order. Do not say it reversed, vacated or upheld that order.
- **Section 256:** a 1991 circuit court order held Amendment 111 void. The published constitution still prints the amended text. State both.
- **I.L. v. Alabama (2014):** no standing on the millage caps, though the district court had found discriminatory intent; the classification claim failed. Do not say the court upheld the caps.
- **Charter suit (2025-2026):** the February 2026 report describes the same case, 03-CV-2025-901464, dismissed in mid-February 2026. Secondary source only, from an association of school boards.
- **Search limits:** no circuit, federal or Supreme Court docket was searched. Say "none found in the sources searched."
- **Excess 10-mill money:** an Attorney General opinion (2025-033) says the state may not take it back. Seen only in a secondary summary.

## Official sites (tested 2026-12-27; robots.txt read first)

| Site | Result | Use |
|---|---|---|
| www.alabamaachieves.org | Opens. robots.txt disallows only site search and `podscache` | Department of Education: allocation workbooks, tax file, membership, memos |
| alaleg.gov (alison.legislature.state.al.us and www.legislature.state.al.us redirect here) | robots.txt returns 404. Files under `/files/pdf/` open | Enrolled acts, budget comparison sheets, Budget Fact Book |
| arc-sos.state.al.us (Secretary of State act search) | robots.txt disallows all agents. A researcher requested one search page in the same command that read robots.txt; nothing from it was used and the copy was deleted | Not used |
| alaleg.gov Code and Constitution pages | The page opens but carries no section text; a script loads it from `alaleg.gov/graphql`, which refused one automated request (403). Not retried | Read in the owner's Chrome, with permission |
| admincode.legislature.state.al.us (redirects to admincode.alaleg.gov) | Opens. No robots.txt (the address returns the site's own page) | State Board rules; chapter 290-2-1 downloads as a PDF, revised November 14, 2026 |
| www.revenue.alabama.gov, governor.alabama.gov, www.sos.alabama.gov, parcalabama.org (secondary) | Open | Property tax, governor's office, acts, analysis |
| judicial.alabama.gov | Home page opens; robots.txt returns 404 | Recent appellate opinions |
| www.ca11.uscourts.gov | Opens | Eleventh Circuit opinions |
| static.case.law | robots.txt disallows all agents. Used only under the owner's standing rule in `CLAUDE.md`, as for Montana and Pennsylvania | Harvard Caselaw Access Project opinions |
| nces.ed.gov, www.schoolfinancedata.org | Open | Revenue shares; Shanker profile |
| www.census.gov | Opens; robots.txt asks for 3 seconds between requests | Context only |
| www.rsa-al.gov, law.justia.com | Refused (403) in the owner's earlier test. Not used | |
| lsa.alabama.gov, budget.alabama.gov | Did not connect in the owner's earlier test. Not used | |

## Found during setup (to verify in the packet)

- `ETF-FY27-ENACTED.pdf` is a comparison sheet for H.B. 238 (Act 2026-380), not the act. The act's own text is still needed.
- FY 2027 weights in the Department's May 28, 2026 guide and rule 290-2-1-.06 (effective November 14, 2026) agree: poverty 2.75 percent; special education 2.5, 10 and 75 percent; English learners 7 percent, or 10 percent above 9 percent of membership; charter 2 percent; gifted 4.75 percent of the base for 5 percent of membership. The rule gives a base of $7,829. Check against the act.
- The comparison sheet shows $58,000,000 for the RAISE Act Program from the Education Trust Fund. The Department's allocations total more, so find the other source of money and name each amount.
- The Code has RAISE at sections 16-13-360 to 16-13-368, per the Department.
- Rule 290-2-1-.01, though revised for FY 2027, still names FY 2026 for the grade divisors and salary schedule. The FY 2027 workbook uses the same divisors.
- The rule's FY 2025 floor for poverty, English learner and gifted money is written for FY 2026. Check whether it applies in FY 2027.
- Growth money compares the two preceding school years, so a district losing students now can still receive it (Coosa County, Mountain Brook).
- The Department's FY 2027 workbook (December 11, 2026, version 3) prints every variable and each district's units and costs, so district amounts can be rebuilt.
- In the RAISE allocation PDF, blank cells shift the English learner column in the extracted text. Match each row to its printed total before use.
- **Section 217(i), the lid:** it does not apply in Mountain Brook, Vestavia Hills or Huntsville. Mountain Brook is a worked example.
- **Section 256** as now published still says nothing in the constitution creates or recognizes "any right to education or training at public expense".
- **Principal and assistant principal factors:** section 16-13-232 sets minimums (.7, .6, .5; .3). The rule and the FY 2027 workbook use .45, .35, .31 and .10. State both as facts.
- **Charter weight:** the Code (section 16-13-364(b)(5)) requires local revenue above 10 mills in the system; the FY 2026 and FY 2027 acts use the system's report card grade.
- **Growth money:** $7,829 per added student for most growing systems; lower averages where growth is partly virtual (Limestone County, Eufaula City). Growth is 2025-26 membership less 2024-25. Start-up charter schools get none.
- **Capital purchase:** state plus local is about $344 per student in nearly every system. The local share rises with mill yield per student, to half in Gulf Shores City, the highest.
- **CHOOSE Act:** from January 1, 2027 the credit is open to any parent of an eligible student (section 16-6J-3(b)(2)). This changes days after the page's date.

## Owner decisions (2026-12-27)

1. **Formula:** the Foundation Program and the RAISE Act in full; a short passage each for transportation and capital purchase (including its local match, if confirmed); smaller lines in a table.
2. **Other topics:** one full subsection on property tax law (assessment classes, the lid, voter approval, and how they limit what a district can raise beyond 10 mills); short passages on local sales taxes, charter schools (including the local-money dispute), the CHOOSE Act with the older scholarships, buildings, and retirement.
3. **Equity litigation:** a concise subsection setting out what each ruling ordered and what became of it, plus pop-ups and timeline entries. Pop-ups to be chosen after the packet is checked.
4. **Worked examples:** Birmingham City (114), Mountain Brook City (175), Perry County (053), Russellville City (189), Choctaw County (012), Blount County (005).
- FY 2027 act (H.B. 238, Act 2026-380, enrolled text): RAISE Act Program is $58,000,000 from the Education Trust Fund plus $133,000,000 from the RAISE Fund, $191,000,000 in all. This explains the "$191 million" figure; "$81 million" is not yet traced.
- The FY 2027 act's floor pays "the same amount of funding as they did in fiscal year 2026". Rule 290-2-1-.06(1)(g) still describes the FY 2026 version, tied to FY 2025. Use the act for FY 2027.
- The act limits the 2 percent charter weight to students at charter schools located in a system graded B, C, D or F. The Department's guide and the rule leave that condition out.

## Claim table

Codes: V verified against a primary source quoted in the packet; C calculated by the Atlas (`rebuild-check.py`, `page-figures.py`, `dl/tables.py`); 2 secondary source, labeled on the page.

| Page claim | Packet | Status |
|---|---|---|
| Foundation Program, Act 95-314, response to the lawsuit | S10, A20, B36 | V |
| 67 county, 71 city, 16 charter organizations | A16 | C |
| Payment table, FY 2026 and FY 2027 | A3, A4 | V |
| Membership count, year used, divisors and 1995-96 limits | S11, A1, A3, A4 | V |
| Special education and career weights inside the divisors | A1, A20 | V |
| Units by system; students for each unit; enrollment change | A16, A17 | V, C |
| No current hold harmless; the 1995 one ended by 2002 | S16 | V |
| Salary matrix, benefit rates, classroom rates, OCE | A1, A3, A4, A14, A20 | V |
| Principal, assistant principal, counselor factors: Code against act and rule | S11, A1, A3, A16 | V |
| Growth: 32 systems, $7,829, Mountain Brook, no charters | S10, S30, A1, A16 | V, C |
| Rebuild box | A16, A17, A3 | C |
| Local share, any tax source, penalty, phase-in | S10, S12, A18 | V |
| Excess above cost stays local (Attorney General) | C20 | 2 |
| Mill values, ranks, shares; Birmingham year over year | A16 | V, C |
| RAISE formula, base, weights, ceilings, tiers, stacking | S17, S19, A1, A3, A4, A14, A15 | V, C |
| RAISE charter condition differs by source | S19, A3, A4 | V |
| RAISE floor raised no amount in FY 2027 | A3, A7 | V, C |
| RAISE student counts for six systems | A7 | C |
| RAISE Fund transfers, payments and balance | A3, A4, A9, D1, D2 | V, C |
| Transportation, capital purchase, smaller lines | S15, S16, A1, A3, A4, A14, A16, A18 | V, C |
| Charter funding; suit dismissed 2026 | S29, S30, A16, C14, C15 | V, 2 |
| CHOOSE Act, Accountability Act | S31 to S34, B26, B30, B31, A3 | V, 2 |
| Revenue shares and chart | B1 | V, C |
| Education Trust Fund, limits, proration, Rainy Day | S8, S9, S23 to S25, B2 to B4, C6 | V, 2 |
| Classes, current use, homestead, 7 percent cap | S2, S26, B10 to B13 | V |
| 10-mill minimum; voter-approved levies; section 217 steps | S2, S4 to S7, B10 | V |
| The lid by class | S2, D4, B10 | V |
| Millage by system, October 2026 | B14 | V |
| Countywide split; local sales tax; Gulf Shores | S14, S28, A19, C18 | V |
| One-time building money, 2026 | B7, D2, S25 | V, 2 |
| Equity lawsuit table and six pop-ups | C1 to C12, C21, D4 | V |
| Section 256 and Amendment 111 | S1, C1, B35, D3 | V, 2 |
| Timeline, 1901 to 2026 | B10, B26, B27, B35 to B39, C1 to C15, D3 | V, 2 |
| What to watch | S20 to S22, S31, A17, B12, B31, B40, B42, B43 | V, C, 2 |

## Where the template fits poorly

- The equity lawsuit has three key cases that only make sense in order. The page needs a table under "Key cases", a section meant to hold a short intro only.
- Two key cases share a short name and need the year in it: "James (1997)" and "James (2002)".
- The Code and the constitution link to one web page per section, so the source list is long.
- Six systems by up to 14 rows need five wide tables. On a phone only two systems show at once.
- The facts box has room for one enacting statute. Alabama has two formulas, from 1995 and 2025.

## Recheck after the next budget (spring 2027)

- Divisors, salary matrix, benefit rates, OCE for each unit, classroom rates.
- RAISE weights, base factor, floor year, charter condition, and any new transfer to the RAISE Fund.
- Allocation workbook versions: the FY 2027 district file used here is version 3, December 11, 2026.
- CHOOSE Act Fund amounts after the income limit ends.
- The 7 percent assessment cap (ends with the fiscal year beginning October 1, 2027).
