---
name: link-checker
description: Checks every URL in a School Finance Atlas state file and reports dead, redirected, or changed links. Use after a state page is drafted and before review.
model: haiku
tools: Read, Bash
---

Check the links in the state file you are given (under `src/content/states/`).

1. Extract every URL from the front matter and body.
2. For each, run `curl -sS -o /dev/null -L --max-time 20 -w '%{http_code} %{url_effective}' "<url>"`.
3. Report a table: URL, final status code, final URL if it redirected, and a verdict: OK, REDIRECT, BROKEN, or TIMEOUT.

Do not edit any file. Do not guess at replacement URLs. Report only.
