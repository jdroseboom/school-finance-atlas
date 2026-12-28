# Adding or refreshing a page in draft J

Run from the main folder, on `main`, with the `atlas` dev server on port 4321.

1. Save the page and the home page. The state list and the big map come from the home page.

   `curl -sSf -o design-mockups/src/<abbr>.raw.html localhost:4321/school-finance-atlas/states/<state>/`

   `curl -sSf -o design-mockups/src/home.raw.html localhost:4321/school-finance-atlas/`

2. For a new state only:
   - add its abbreviation to `abbr` in `design-mockups/src/extract.mjs`
   - in `design-mockups/build4.mjs`, add `const XX = X.statePage('xx.raw.html')`, add the state to J's `pages`, and add its entry under `more`
   - save every other state page again, with the first command in step 1. Each page carries its own small map, so the new state is not a link there until that page is saved again (owner's rule, 2026-12-21)
   If `src/styles/site.css` has changed, copy it over `design-mockups/site.css`; `build4.mjs` does not.
3. Run `node design-mockups/build4.mjs`. For a new state, `git diff` on the other state pages should show only the new map link; look into anything else before going on.
4. For a new state, check that the home page and every other state page in `design-mockups/j-scholarly-swiss/` link to it: `grep -L 'href="<state>.html" class="st on"' design-mockups/j-scholarly-swiss/*.html` should list only the new page itself and the country pages.
5. Check the new page, the home page, France and the "State Guides" and "International Guides" menus in a browser.
6. Run `npm run build`. It writes the review copy to `dist/review/` and stops if a local address or note is left in.
