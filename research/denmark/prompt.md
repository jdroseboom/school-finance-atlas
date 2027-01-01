Start this session in `/Users/johnroseboom/Desktop/Claude/00-inbox/school-finance-atlas`.

Build the Denmark guide for the School Finance Atlas, start to finish, on a new branch `denmark` from an up-to-date `main`. Read `CLAUDE.md`, `STATUS.md` and `docs/state-workflow.md` first. Then read `research/denmark/claims.md` (site tests and unverified leads), `src/content/countries/sweden.md` (the closest model) and the owner decisions in `research/sweden/claims.md`. Check that Sweden is merged, because Denmark reuses its map component. If it is not, stop and tell me.

**Already decided:** Denmark is its own page; an overview of the Nordic guides waits until Sweden, Denmark and Norway are done. Reuse `src/components/CountryMap.astro` for the header map. Do not assume a "Nordic model": say Denmark and Sweden are alike only where a source for each shows it.

**What the page must explain, by law:**
- who must provide the folkeskole (the municipal school) and who pays for it
- how national money reaches municipalities: the block grant (and its conditional part), equalization, and the 2027 amounts
- how a municipality divides its budget among its own schools, and what the law requires of that division
- how private schools are funded: the state grant as a percentage of folkeskole spending, what municipalities pay toward it, and what parents may be charged. State the case for the system and the criticism without taking a side.

**Steps**
1. Test again www.dst.dk and api.statbank.dk, which timed out on 2027-01-01, and test oem.dk. One plain request each. Then scope the page and ask me for rulings: ages and school types, year of figures, example municipalities, cases, header map, revenue table.
2. Build the source packet with passages quoted in Danish and an "Atlas translation" beside each. Check every quote.
3. Get real figures for two or three municipalities that differ in size and tax base, and rebuild one published calculation.
4. Draft `src/content/countries/denmark.md` under the country headings, with "How the money is allocated" second. Open that section by saying what the steps do, and include a diagram. Name each term and define it once in connected prose. Keep it near Sweden's length, with finer rules in folds.
5. Write the claim table. Run `lay-reader` and `link-checker` and make the fixes. Ask the lay-reader to retell how money reaches one school, and what is law now versus proposed.
6. Run the full check and build. View the page and every pop-up at desktop and phone widths, and the homepage link. If shared code changes, follow "Changing shared code" in `docs/state-workflow.md` and recheck Sweden, France and the UK pages.
7. Record progress in `research/denmark/claims.md` as you go, and update `STATUS.md`.

**To settle early:** every lead in `claims.md` is unverified. The private school percentage for 2027 comes from an association of independent schools, so find the finance act or the ministry's rate table. Separate what is law in 2027 from the equalization reform expected from 2029.

**Money and sources:** Danish kroner (DKK) only, written in full, with the year on every figure. Use the original term in italics at first use, then the English one. Eurydice and OECD are for orientation only, labeled secondary. Compare with US states only where sources support it. No ranking, and no spending per pupil across countries unless the definitions match.

**Limits**
- Set the page to `in-review` only. I set `published` and `reviewed_by`.
- Ask before each commit, merge and push, and before any shared code change.
- Never invent a citation, figure or holding. If something cannot be verified, leave it out and add it to `open_questions`.
- If wording I give you is broader than the law, say so.
- Leave the untracked `research/*/dl/` folders alone.
- Do not work around a block; tell me what to open by hand.
