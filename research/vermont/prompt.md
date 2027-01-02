Start this session in `/Users/johnroseboom/Desktop/Claude/00-inbox/school-finance-atlas`.

Build the Vermont guide for the School Finance Atlas, start to finish, on a new branch `vermont` from an up-to-date `main`. I want it in review tonight. Vermont was tabled in `STATUS.md` (item 35); I am taking it off the table. Read `CLAUDE.md`, `STATUS.md` and `docs/state-workflow.md` first. Then read `src/content/states/massachusetts.md` (the reading level), `src/content/states/new-hampshire.md` (the newest state page, and a neighbor where towns also raise a statewide property tax) and the owner decisions in `research/new-hampshire/claims.md`. Norway is paused on the branch `norway`; leave that branch and `research/norway/` alone.

**What the page must explain, by law:**
- how a school budget gets set: who votes on it, and what the state then pays from the Education Fund
- how a district's spending per weighted pupil sets its homestead tax rate: the yields, the nonhomestead rate, the common level of appraisal and its statewide adjustment, and the income-based credit
- which pupils count for more, the excess spending rule, and the categorical grants paid outside the formula
- tuition: what a district that runs no school for some grades pays, to which schools, and what the 2025 act changed
- what is law now and what is not in effect yet. The foundation formula in Act 73 of 2025, as amended by Act 170 of 2026, starts only if set conditions are met. Explain it under "What to watch", not as the current formula.

**Leads (from search excerpts on 2027-01-01, all unverified; read the document before using any)**
- Fiscal year 2027: homestead yield $9,401, income yield $12,960, nonhomestead rate $1.643 (Act 169 of 2026, signed June 18, 2026). Town rates: Department of Taxes table, July 21, 2026.
- Fiscal year 2028 forecast: an average 7.8 percent rise in education property tax bills (Department of Taxes letter, December 1, 2026). A forecast, not law.
- Act 73: base amount $15,033 per pupil in fiscal year 2025 dollars. Act 170 moved the start to July 1, 2029 and made it depend on further action by the legislature. The Joint Fiscal Office explains both in a report of December 18, 2026, "Funding Distribution Mechanisms in the Education Transformation Acts" (ljfo.vermont.gov).
- Act 169 also changes the excess spending rule, tuition for fiscal years 2028 to 2032 and the circuit breaker, on different dates. Sort out what applies in fiscal year 2027.
- Act 127 of 2022 set the current pupil weights, used from fiscal year 2025.
- Cases to weigh: Brigham v. State (1997, 166 Vt. 246); Boyd v. State (Vermont Supreme Court, No. 2021-177, 2022), on the funding and tax system; the 2023 ruling on tuition and the Education Clause (No. 22-059); Chittenden Town School District (1999), on tuition to religious schools; Mid Vermont Christian School v. Saunders (federal district court, May 12, 2026), on Act 73's tuition limits; and Caspers v. State (superior court, No. 26-CV-1324, September 2026). Check the later history of each.

**Sites tested 2027-01-01**

| Site | Result |
|---|---|
| legislature.vermont.gov | Answers. robots.txt asks for 30 seconds between requests, so fetch whole chapters and acts, not single sections. One downloader at a time |
| ljfo.vermont.gov, www.vermontjudiciary.org | Answer |
| education.vermont.gov, tax.vermont.gov | **Refused (403).** Do not work around it |

**Steps**
1. Ask me two things at the start: whether you may read a named list of Agency of Education and Department of Taxes pages in my Chrome, as in New Hampshire, and whether your proposed scope stands. Put the whole scope in one proposal with a recommendation for each item: year of figures, full treatment or short passage for each program, example districts (include one that pays tuition and runs no high school), and which cases get pop-ups.
2. Run `source-researcher` in three parts at the same time: (A) formula, tax rates and current figures, (B) revenue and reform history, (C) courts. First save the chapters and acts all three need from legislature.vermont.gov yourself, so that the researchers read the saved copies and do not fetch from that site. Join the parts and run the quote check until nothing is missing.
3. Rebuild one town's fiscal year 2027 homestead rate from its district's spending, and check it against the published rate.
4. Draft `src/content/states/vermont.md`. Open "How the formula works" by saying what the steps do, and include a diagram. Define each term once in connected prose and put finer rules in folds. Add the NCES revenue shares with the per-student chart.
5. Write the claim table and run `check-page.py`. Run `lay-reader` and `link-checker` and make the fixes. Ask the lay-reader to retell how a school budget becomes a tax bill, and what is law now versus waiting on conditions.
6. Run the full check and build. View the page and every pop-up at desktop and phone widths, and check that Vermont's label and link work on both maps. The label position should already be in `UsMap.astro`.
7. Record progress in `research/vermont/claims.md` as you go. In `STATUS.md`, add Vermont, remove item 35, note in item 33 that Norway is paused, and correct the lines that still place Sweden on its own branch: it was merged and pushed to `main` on 2027-01-01.

**If time runs short,** finish fewer example districts and leave smaller programs as short passages. Do not skip the quote check, the lay-reader or the build.

**Limits**
- Set the page to `in-review` only. I set `published` and `reviewed_by`.
- Ask before each commit, merge and push, and before any shared code change.
- Never invent a citation, figure or holding. If something cannot be verified, leave it out and add it to `open_questions`.
- Name the fiscal year on every figure, and keep fiscal years 2027 and 2028 apart.
- If wording I give you is broader than the law, say so.
- Leave the untracked `research/*/dl/` folders alone, except `research/vermont/dl/`.
- Do not work around a block; tell me what to open by hand.
