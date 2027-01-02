# Vermont claim table

Page: `src/content/states/vermont.md` (published) · Source packet: `research/vermont/sources.md`

## Progress

- 2027-01-01: branch `vermont` created from `main` (716fae2), level with `origin/main`.
- 2027-01-01: statutes and acts downloaded from legislature.vermont.gov with `dl/leg.sh` (30-second delay). Scope proposed and approved the same day.
- 2027-01-01: researchers started on part A (formula, rates), part B (revenue, reform history) and part C (courts). Main session has part D (pages read in the owner's Chrome, district data, NCES).
- 2027-01-01: listed pages read in the owner's Chrome (part D). Not found: fiscal year 2027 categorical grant amounts by district. The independent schools page showed no list; the list of 18 came from the Education Transformation page.
- 2027-01-01: rates rebuilt (`rebuild.py`): Burlington, Winooski, Georgia and Stratton from spending, and the Mountain Views towns from the district rate. All match.
- 2027-01-01: packet joined from four parts (kept in `dl/parts/`). Quote check: 516 matched, 0 missing, 0 without a file.
- 2027-01-01: page drafted and set `in-review`. Lay-reader's retelling was right, both for the path from budget to tax bill and for what is law now. Its points were fixed.
- 2027-01-01: viewed in the built-in browser at 1280 and 375 pixels: no sideways overflow, all 19 pop-up buttons open and fit, VT label and link work on both maps. The five-step diagram wraps Step 5 to a second row, as Ohio's does.
- 2027-01-01: links checked: 32 answered, none dead. The tax letter now links to the Joint Fiscal Office's copy. The Athens opinion was downloaded the same day. Seven Department of Taxes and Agency of Education pages refuse scripts.
- 2027-01-01: owner approved the commit, merge and push. The page stays `in-review` until the owner signs it.
- 2027-01-01: signed by the owner and published, with the Chittenden opinion, the texts of Acts 60 and 68 and the two appeal dockets still to be checked by hand.

## Owner decisions

- 2027-01-01, scope approved as proposed.
  - Year: fiscal year 2027 (2026-27). Later enacted changes are labeled with their year. NCES shares for 2023-24.
  - Full treatment: budget vote and Education Fund payment; pupil weights; yields and homestead rate; common level of appraisal and statewide adjustment; nonhomestead rate; income-based credit; excess spending; tuition.
  - Short passages: special education, transportation, English learner aid, merger and small school support, prekindergarten, career and technical education, school construction. Folds: weights table, credit rules, membership averaging, excess spending schedule 2028 to 2032.
  - What to watch: the Act 73 foundation formula and its conditions, the FY 2028 forecast, the 2028 to 2032 tuition limit, pending appeals.
  - Districts: Burlington (worked in full), Winooski, Mountain Views, Georgia, Stratton.
  - Pop-ups: Brigham (1997), Chittenden (1999), Boyd (2022), the 2023 tuition ruling. Timeline and "What to watch" only: Mid Vermont, Caspers.
  - Chrome: the owner allowed reading and downloading the listed pages. Agency of Education: FY 2027 per pupil spending report, weighted membership, excess spending threshold, announced tuition, independent schools eligible for tuition, Act 73 and Education Transformation pages, FY 2027 categorical grants. Department of Taxes: FY 2027 rates (web table and PDF), rate questions page, common level of appraisal and statewide adjustment page, property tax credit page, December 1, 2026 letter. Other blocked pages need a new yes.

## Cautions

- The acts' extracted text runs struck and inserted words together. Quote current law from the codified chapters.
- Chapters 133 and 135 print two versions of many sections. Use the one marked "effective until contingency met" for current law.
- Act 169: for FY 2027 only the yields, the nonhomestead rate, the census grant and a one-year renter credit increase apply. Excess spending, circuit breaker and tuition changes start in FY 2028.
- Boyd (2022) was not about pupil weights. The opinion concerns spending, courses, taxes and the excess spending rule, and no source ties it to Act 127.
- The Athens ruling (2020) is in the 2015 timeline entry only, as added context for Act 46.

## Sites tested

| Site | Result |
|---|---|
| legislature.vermont.gov | Open, 30 seconds between requests. Act 60 (1997) and Act 68 (2003) not found at the addresses tried |
| ljfo.vermont.gov, www.vtcourts.gov, nces.ed.gov, www.govinfo.gov | Open |
| education.vermont.gov, tax.vermont.gov | Refuse scripts (403). Listed pages read in the owner's Chrome |
| libraries.vermont.gov, caselaw.findlaw.com, vermonttreasurer.gov | Refuse scripts |
| static.case.law, www.leagle.com, vermontpublic.org | Disallowed by robots.txt |

## Claim table

Written January 1, 2027 against the draft. "Quoted" means a quoted passage in the packet supports the claim. "Atlas" means the Atlas's arithmetic or its reading of quoted passages.

| Claim on the page | Packet | Status |
|---|---|---|
| **Step 1** | | |
| Board prepares the budget, voters approve it, ballot wording | A9, A13 | Quoted |
| Education spending is the budget less other revenue; the state pays it; none receives more | A1, A3 | Quoted |
| Towns pay the tax to the state; no town covers its spending from its own homesteads | A12, D2 | Quoted |
| No budget by June 30 means a temporary rate | A12 | Quoted |
| **Step 2** | | |
| Two-year average; all weights | A1, A2 | Quoted |
| Burlington, Winooski, Mountain Views, Georgia, Stratton pupils | D7 | Quoted |
| Weights do not add money | A2, A3, A34 | Atlas, from the two rules; the fiscal office calls them tax capacity weights |
| Discount: 60 percent in fiscal year 2027, ends after 2029 | A7, A8 | Quoted |
| **Step 3** | | |
| Yields $9,401 and $12,960; nonhomestead $1.643 | A17 | Quoted |
| Rate is spending divided by yield, not below $1.00 | A11, A12 | Quoted |
| Spending and district rates | D6, D1 | Quoted; rebuilt |
| Georgia about $1.67 and Stratton about $1.24 without the discount; Mountain Views $1.9206 and $2.0893 | D6 | Atlas arithmetic |
| Excess spending counted twice above $16,470 | A18, D2 | Quoted |
| Threshold schedule and bond date | A11, A17, B20, D10 | Quoted |
| Higher statewide spending needs a lower yield or higher nonhomestead rate unless other revenue grows | B23, D2 | Atlas, from quoted passages |
| **Step 4** | | |
| CLA and statewide adjustment; town rates | A12, A14, D1, D2, D3 | Quoted |
| Killington at 100 percent after reappraisal | D1, D13 | Quoted |
| Same-priced homes taxed about the same in Woodstock and Killington | D1 | Atlas: each comes to $1.4145 per $100 of market value |
| **Step 5** | | |
| Credit rules, maximums, $115,400, one-year lag | A15, A16, D2, D4 | Quoted |
| Burlington share of 2.44 percent | D6, A17 | Atlas: 2 percent x 15,787.02 / 12,960 |
| Average share 2.25 percent | A19, D5 | Quoted |
| **Tuition and other programs** | | |
| When districts pay, caps, which schools qualify, protection | A21 to A24, D9, C14 | Quoted |
| Seven and seventeen districts; 18 schools | D6, D11 | Quoted; schools counted from the list |
| Special education, transportation, English learners, merger support, prekindergarten, technical education, construction | A4, A25 to A28, D11 | Quoted |
| **Revenue** | | |
| Education Fund, fiscal year 2027 preliminary | B1 | Quoted in millions; Atlas subtracted the credit and calculated shares |
| NCES shares and per-student amounts | B6 | Quoted; Atlas shares and division |
| **History and cases** | | |
| 1988, Act 60, Act 68 | B9 | Quoted from the state's history, and the page says so |
| Act 46, Act 173, Act 11, Act 127, Act 84, Act 183, Act 73, Act 169, Act 170 | B12 to B21, D12 | Quoted; strikes in D12 and A30 checked on page images |
| Brigham, Boyd, Vitale, Athens | C1, C4, C5, C15 | Quoted |
| Chittenden | C7, C8 | Quoted from later federal opinions, and the page says so |
| Mid Vermont, Caspers, settlement | C9, C11 to C13 | Quoted; appeal status from the plaintiffs' lawyers, labeled secondary |
| **What to watch** | | |
| Base amount, conditions, one statewide rate, exemption | A30, A31, A33, D14 | Quoted |
| Study's $12,988 base | B22 | Quoted |
| March 7, 2028 votes | D14 | Quoted |
| Fiscal year 2028 forecast | A19, D5 | Quoted |
| Tuition limit, fiscal years 2028 to 2032 | A17 | Quoted |
