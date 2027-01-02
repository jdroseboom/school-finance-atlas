Start this session in `/Users/johnroseboom/Desktop/Claude/00-inbox/school-finance-atlas`.

Build the Arizona guide for the School Finance Atlas, start to finish, on a new branch `arizona` from an up-to-date `main`. I want it in review this weekend (January 2 and 3, 2027). Check `git status` first: if another state's branch is checked out or has uncommitted work, stop and tell me. Read `CLAUDE.md`, `STATUS.md` and `docs/state-workflow.md`. Then read `src/content/states/massachusetts.md` (the reading level), `src/content/states/vermont.md` (the newest page) and `research/vermont/claims.md` (how the last build was recorded). Leave the `norway` branch and `research/norway/` alone.

**What the page must explain, by law:**
- how the equalization formula works: weighted student count, base level, transportation and additional assistance, less the qualifying tax rate
- how budget limits, overrides and bonds let districts raise more, and who votes
- the aggregate expenditure limit in the state constitution, and how the legislature has waived it
- how charter schools and Empowerment Scholarship Accounts are funded
- Proposition 123 and the state land trust: what ended, and what replaced the money
- capital funding, and the 2025 and 2026 rulings against the system

**Leads (from search excerpts on 2027-01-02, all unverified; read the document before using any)**
- Fiscal year 2027 base level: $5,215.53 (Department of Education, June 12, 2026). Arizona has separate higher amounts for some districts, so read A.R.S. 15-901 and 15-943.
- The FY 2027 Appropriations Report of the Joint Legislative Budget Committee (azjlbc.gov, July 2026) covers Basic State Aid, Proposition 123 and the aggregate expenditure limit, which the legislature lifted in advance for fiscal year 2027.
- Proposition 123 was not renewed in the 2026 session (Arizona Capitol Times, July 9, 2026). A $75,000,000 supplement continues for fiscal year 2027.
- Glendale Elementary School District v. State (Maricopa County Superior Court, CV 2017-006975): decision of August 2025 and final judgment of March 2026 that the capital funding system is unconstitutional. The injunction was stayed at first. Check the appeal and any longer stay.

**Cases to weigh** (from Claude's memory unless dated 2026; confirm each name, court, year, citation and later history before using it)
- Shofstall v. Hollins (Arizona Supreme Court, 1973)
- Roosevelt Elementary School District No. 66 v. Bishop (1994) and Hull v. Albrecht (1997 and 1998), on capital funding
- Cave Creek Unified School District v. Ducey (2013), on inflation funding, and the settlement that led to Proposition 123
- Fann v. State (2021), on Proposition 208 and the expenditure limit
- Glendale Elementary School District v. State (2025 and 2026)

**Sites tested 2027-01-02**

| Site | Result |
|---|---|
| www.azleg.gov (statutes) | Answers. robots.txt asks for **120 seconds** between requests, so list the sections first and start the download before anything else. One downloader at a time |
| www.azjlbc.gov, www.azauditor.gov, www.azcourts.gov | Answer |
| www.azed.gov, azsos.gov | **Refused (403)** |
| azdor.gov, www.documentcloud.org | Disallow Claude in robots.txt |
| apps.azleg.gov (bill documents) | Disallowed in robots.txt |
| law.justia.com | Refused (403) |
| static.case.law | Disallowed in robots.txt |

**Steps**
1. Ask me two things at the start: whether you may read a named list of pages in my Chrome (fiscal year 2027 payment and budget pages at azed.gov, and any act at apps.azleg.gov that you need), and whether your proposed scope stands. Put the whole scope in one proposal with a recommendation for each item: year of figures, full treatment or short passage for each program, example districts, and which cases get pop-ups. Include a district with little property wealth per student and one that receives no equalization aid.
2. Save the statutes and acts that more than one researcher needs yourself. Then run `source-researcher` in three parts at the same time: (A) formula and current figures, (B) revenue and reform history, (C) courts. Tell each one which sites are blocked. Join the parts and run the quote check until nothing is missing.
3. Rebuild one district's fiscal year 2027 equalization base and state aid, and check them against the Department of Education's published report.
4. Draft `src/content/states/arizona.md`. Open "How the formula works" by saying what the steps do, and include a diagram with four steps if the law allows, because a fifth wraps to a second row. Define each term once in connected prose and put finer rules in folds. Add the NCES revenue shares with the per-student chart.
5. Write the claim table and run `check-page.py`. Run `lay-reader` and `link-checker` and make the fixes. Ask the lay-reader to retell how a district's budget limit is set and who pays for it, and what the capital funding ruling has and has not changed.
6. Run the full check and build. View the page and every pop-up at desktop and phone widths, and check that the state's label and link work on both maps.
7. Record progress in `research/arizona/claims.md` as you go, and add the state to `STATUS.md`. The next state's prompt may already be in `research/<state>/prompt.md`; check before writing one.

**If time or usage runs short,** finish fewer example districts and leave smaller programs as short passages. Do not skip the quote check, the lay-reader or the build. Record progress before stopping, so that a new session can resume.

**Limits**
- Set the page to `in-review` only. I set `published` and `reviewed_by`.
- Ask before each commit, merge and push, and before any shared code change.
- Never invent a citation, figure or holding. If something cannot be verified, leave it out and add it to `open_questions`.
- Name the school or fiscal year on every figure.
- If wording I give you is broader than the law, say so.
- Leave the untracked `research/*/dl/` folders alone, except `research/arizona/dl/`.
- Do not work around a block; tell me what to open by hand.
