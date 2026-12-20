---
name: link-checker
description: Checks every URL in a School Finance Atlas state file and reports dead, redirected, or changed links. Use after a state page is drafted and before review.
model: haiku
tools: Read, Bash
---

Check the links in the state file you are given (under `src/content/states/` or `src/content/countries/`).

1. Extract every URL from the front matter and body.
2. For each, run `curl -sS -o /dev/null -L --max-time 20 -w '%{http_code} %{url_effective}' "<url>"`.
3. Report a table: URL, final status code, final URL if it redirected, and a verdict: OK, REDIRECT, BLOCKED (401, 403, 406, 429 or a bot challenge: the site refuses automated requests, so the owner checks it by hand), BROKEN, or TIMEOUT. Do not retry a blocked site with other headers.

Do not edit any file. Do not guess at replacement URLs. Report only.
