Start this session in `/Users/johnroseboom/Desktop/Claude/00-inbox/school-finance-atlas`.

Build the Norway guide for the School Finance Atlas, start to finish, on a new branch `norway` from an up-to-date `main`. Read `CLAUDE.md`, `STATUS.md` and `docs/state-workflow.md` first. Then read `research/norway/claims.md` (site tests and unverified leads), `src/content/countries/sweden.md` and, if it exists, `denmark.md` (the closest models), and the owner decisions in `research/sweden/claims.md`. Check that Sweden is merged, because Norway reuses its map component. If it is not, stop and tell me.

**Already decided:** Norway is its own page; an overview of the Nordic guides waits until Sweden, Denmark and Norway are done. Reuse `src/components/CountryMap.astro` for the header map. Do not assume a "Nordic model": say Norway is like Sweden or Denmark only where a source for each shows it.

**I open these by hand first.** The law and government sites cannot be read with scripts: lovdata.no's robots.txt disallows them, and www.regjeringen.no refused the request. Before you build the packet, ask me to save these to `research/norway/dl/`, and do not look for a way around either site:
1. Education Act (opplæringslova) and Private Schools Act (privatskolelova), section 6-1, from lovdata.no
2. Grønt hefte 2027 (H-2580) and circular H-3/26, from regjeringen.no
3. Constitution (Grunnloven), article 109, from lovdata.no

**What the page must explain, by law:**
- who must provide primary and lower secondary school (grunnskole) and who pays for it
- how national money reaches municipalities: the general grant, tax equalization and spending-needs equalization, and the 2027 amounts
- how a municipality divides its budget among its own schools, and what the law requires of that division
- how private schools are funded: approval, the state grant as a percentage of public school cost, what parents may be charged, and the limits on owners taking money out. State the case for the system and the criticism without taking a side.

**Steps**
1. Test www.stortinget.no with one plain request. It is said to carry the ministry's correction to the cost key. Then scope the page and ask me for rulings: ages and school types, year of figures, example municipalities, cases, header map, revenue table.
2. Build the source packet with passages quoted in Norwegian and an "Atlas translation" beside each. Check every quote.
3. Get real figures for two or three municipalities that differ in size and tax base, and rebuild one published calculation.
4. Draft `src/content/countries/norway.md` under the country headings, with "How the money is allocated" second. Open that section by saying what the steps do, and include a diagram. Name each term and define it once in connected prose. Keep it near Sweden's length, with finer rules in folds.
5. Write the claim table. Run `lay-reader` and `link-checker` and make the fixes. Ask the lay-reader to retell how money reaches one school, and what is law now versus proposed. lovdata.no and regjeringen.no links are "blocked, check by hand", not dead.
6. Run the full check and build. View the page and every pop-up at desktop and phone widths, and the homepage link. If shared code changes, follow "Changing shared code" in `docs/state-workflow.md` and recheck the other country pages.
7. Record progress in `research/norway/claims.md` as you go, and update `STATUS.md`.

**To settle early:** every lead in `claims.md` is unverified. Confirm the corrected weight for compulsory school in the 2027 cost key (22.44 percent, not the 22.39 percent said to be printed in Grønt hefte) before using either. Confirm the NOK 1 million per school in the 2027 budget, and the 85 percent private school rate with its higher rate for the first pupils.

**Money and sources:** Norwegian kroner (NOK) only, written in full, with the year on every figure. Use the original term in italics at first use, then the English one. Eurydice and OECD are for orientation only, labeled secondary. Compare with US states only where sources support it. No ranking, and no spending per pupil across countries unless the definitions match.

**Limits**
- Set the page to `in-review` only. I set `published` and `reviewed_by`.
- Ask before each commit, merge and push, and before any shared code change.
- Never invent a citation, figure or holding. If something cannot be verified, leave it out and add it to `open_questions`.
- If wording I give you is broader than the law, say so.
- Leave the untracked `research/*/dl/` folders alone.
- Do not work around a block; tell me what to open by hand.
