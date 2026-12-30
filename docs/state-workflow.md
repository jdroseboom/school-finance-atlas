# Building a state page

One session does all of this, in the main folder, on a branch named for the state. Record each finished step under "Progress" at the top of `research/<state>/claims.md`.

## 1. Set up

- Check `git status` and that no other session is working in this folder. Create the branch from `main`.
- Ask the owner any scope questions one at a time, each with a recommendation. Record the answers in `claims.md`.
- Test the official sites with one plain request each. Note which ones refuse.

## 2. Source packet

- Run `source-researcher` in parts, at the same time: (A) formula and current figures, (B) revenue and reform legislation, (C) court cases. Give each the list of blocked sites and its own output file, `research/<state>/part-a.md` and so on.
- Join the parts into `research/<state>/sources.md`, with the retrieval notes, cautions and verification at the top. Delete the part files. `research/kansas/sources.md` is the model for layout.
- Run `node scripts/sources/check-quotes.mjs research/<state>/sources.md`. Fix every MISSING or NO FILE line.
- Propose which cases get pop-ups and which go on the timeline only. The owner chooses.

## 3. Draft

- Read "Who reads it" in `CLAUDE.md`, then `src/content/states/massachusetts.md` in full. It is the model for reading level (owner, 2026-12-29).
- Write `src/content/states/<state>.md` only from the packet, with `packet.mjs list`, `show` and `find`. Anything not supported by a quoted passage goes to `open_questions`.
- Include a diagram of the mechanism, and the NCES revenue shares with the per-student chart (`kansas.md` is the model).

Optional page features:

- **Two key cases in one year, or a dated label:** give the timeline entry `case: "<short_name>"` and no `detail`. It opens that case's pop-up whatever the year says. An entry without it opens its own `detail`, or the case decided that year.
- **A table wider than the page:** put `<div class="fixed-first">` and `</div>` around the Markdown table, with a blank line inside each. The first column stays in view while the rest scrolls.
- **Finer rules that would slow a reader down:** fold them with `<details class="more">` and `<summary>Title</summary>`, with a blank line around the Markdown inside. State the main point in the text above, and define acronyms where they show, not only inside a fold. `alabama.md` is the model.
- **Two main formulas:** add `second_statute` (name, citation, url) to the front matter.
- **County money in a chart:** use `shares__seg--county` and `shares__sw--county`. Do not reuse the federal color.

## 4. Claim table

Write `research/<state>/claims.md`: each factual sentence, the packet section that supports it, and its status. Then run:

`python3 -I scripts/sources/check-page.py src/content/states/<state>.md research/<state>/sources.md`

It lists quotations and figures on the page that are not in the packet's quotes. Explain or fix each one.

## 5. Reviews

- `lay-reader` on the draft. Where it got lost, define the term or use simpler words, without making the passage much longer or dropping a condition that changes the answer. Its retelling of the page must be right; if it is wrong, fix the page and run it again with a new reader.
- `link-checker` on the draft. List blocked links for the owner to open by hand.
- `npm run check`, then the page in a browser at desktop and phone width: diagram, tables, timeline and every pop-up.

## 6. Finish

- Ask the owner about open questions one at a time. Set `status: in-review`.
- After the owner approves the merge: merge and update `STATUS.md`. The new state joins the maps and menus on every page by itself.
- Ask before pushing. A push updates the public review copy.
- Write the prompt for the next state's session (owner, 2026-12-26). Its first line tells the owner where to start the session: "Start this session in `/Users/johnroseboom/Desktop/Claude/00-inbox/school-finance-atlas`." The project's agents (`source-researcher`, `lay-reader`, `link-checker`) load only when a session starts in that folder.

## Changing shared code

Shared code is anything in `src/` outside `src/content/`, plus `scripts/check-content.mjs`. A change there can reach every page, so it needs the owner's approval and its own branch (owner, 2026-12-27).

1. Before the change, with the dev server on port 4321: `node scripts/snapshot-pages.mjs <folder>/before`.
2. Make new features opt-in, so that existing pages keep their output.
3. After the change: `node scripts/snapshot-pages.mjs <folder>/after`, then `diff -r <folder>/before <folder>/after`. Only the pages meant to change should differ. The snapshots leave out styles, so read any stylesheet change line by line.
4. Run `npm run build`. It builds the public site (published pages only) and the review copy (`dist/review/`, drafts shown), then checks both.
5. In a browser, check every pop-up on every page, and tables and charts on a few older pages including France and Michigan, at desktop and phone width.
