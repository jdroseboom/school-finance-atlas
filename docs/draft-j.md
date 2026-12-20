# Adding or refreshing a page in draft J

Run from the main folder, on `main`, with the `atlas` dev server on port 4321.

1. Save the page and the home page. The state list and the big map come from the home page.

   `curl -sSf -o design-mockups/src/<abbr>.raw.html localhost:4321/school-finance-atlas/states/<state>/`

   `curl -sSf -o design-mockups/src/home.raw.html localhost:4321/school-finance-atlas/`

2. For a new state only:
   - add its abbreviation to `abbr` in `design-mockups/src/extract.mjs`
   - in `design-mockups/build4.mjs`, add `const XX = X.statePage('xx.raw.html')`, add the state to J's `pages`, and add its entry under `more`
3. Run `node design-mockups/build4.mjs`.
4. Check the new page, the home page, France and the "Other Countries" menu in a browser.
5. Run `npm run build`. It writes the review copy to `dist/review/` and stops if a local address or note is left in.
