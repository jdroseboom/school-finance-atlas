# Michigan claim table

Page: `src/content/states/michigan.md` (in-review) · Source packet: `research/michigan/sources.md`

## Progress

- 2026-12-26: branch `michigan` created from `main` (c05c2bf), in the main folder. Official sites tested. Scope questions answered.
- 2026-12-26: source packet started, three research runs (A formula and 2026-27 figures, B revenue, side topics and legislation, C cases).
- 2026-12-26: parts A, B and C finished and read in full by the main session; part D added (Detroit state aid report, court orders, Detroit tax ruling, docket search). Joined into `sources.md`: 541 quotes checked, 0 missing. Key cases proposed; waiting for the owner.
- 2026-12-26: `docs/state-workflow.md` gained a last step (write the next state's prompt, naming the folder to start in), at the owner's request.
- 2026-12-26: `source-researcher` could not load, because the session started outside this folder. General agents on the same model followed its instruction file.
- 2026-12-26: owner approved the six key cases and saved the full state payment report. Four more districts added to the packet (D11) and rebuilt from the statute.
- 2026-12-26: page drafted. Claim table, lay-reader pass, link check and browser check done. Packet: 653 quotes matched, 0 missing. Nothing committed.
- 2026-12-26: owner approved in-review; status set. Commit, merge and push each still need the owner's yes.
- 2026-12-27: finer rules folded on branch `fold-long-pages`: about 4,400 of 7,000 words show, in 17 fold-outs; nothing cut. Lay-reader notes applied; figures checked against the packet before and after. Merged to `main` (8cf7f36) and refreshed in draft J, where every fold-out and pop-up button works at desktop and phone width.

## Owner decisions

1. **Place (2026-12-26):** Michigan is the eleventh state, outside the pilot, on the standard template and workflow.
2. **Length (2026-12-26):** do not leave out steps or exceptions to save space.
3. **Approval points (2026-12-26):** scope answers; any shared code change; key cases, after the packet is checked; the page, before in-review. Commit, merge and push each need their own yes. Never set `published` or fill in `reviewed_by`.
4. **Draft J (2026-12-26):** build once, after in-review and the merge are approved, on `main`.
5. **Formula (2026-12-26):** in full: pupil membership (how pupils are counted), the foundation allowance, the state and local split, hold harmless and out-of-formula districts, weighted pupil membership, and special education. All other categorical grants go in one table with sections and amounts.
6. **Side topics (2026-12-26):** short subsections on school employee retirement (MPSERS), intermediate districts and buildings; a Detroit box; a short passage on charter schools. "Those subsections don't need to be too extensive. Hit the big points and get out."
7. **Worked examples (2026-12-26):** Clarkston, Baldwin, Covert and Birmingham for the state and local split; Detroit for weighted pupil membership.
8. **Key cases (2026-12-26):** six pop-ups: Governor v. State Treasurer, Durant (1997), Council of Organizations v. Governor, Adair (2010), Gary B. v. Whitmer, and Detroit Public Schools Community District v. Department of Treasury. The other cases are on the timeline only.

## Site test (2026-12-26, plain requests)

| Site | Result | Use |
|---|---|---|
| www.legislature.mi.gov | Opens (owner's test); robots.txt disallows /Search/ and /Home/GetObject | Statute sections, public acts |
| www.house.mi.gov/hfa | Opens | House Fiscal Agency (HFA): School Aid and School Aid Data pages |
| sfa.senate.michigan.gov | Opens; robots.txt disallows /search | Senate Fiscal Agency (SFA): /departments/school-aid-k12/ |
| www.senate.michigan.gov, audgen.michigan.gov, data.michigan.gov | Open (data.michigan.gov asks for 60 seconds between requests) | As needed |
| www.courts.michigan.gov, www.ca6.uscourts.gov, www.supremecourt.gov, www.govinfo.gov | Open | Opinions not in HCAP |
| static.case.law (`mich`, `mich-app`) | Opens | HCAP opinions |
| nces.ed.gov, www.census.gov, usafacts.org, www.schoolfinancedata.org, www.shankerinstitute.org | Open | Revenue shares; Shanker profile |
| crcmich.org | Opens | Citizens Research Council; secondary |
| www.baldwin.k12.mi.us, www.covertps.org | Open | District documents |
| www.michigan.gov, mdoe.state.mi.us/statesaid/ | 403 (owner's test) | Blocked; not requested again |
| www.mischooldata.org | robots.txt disallows ClaudeBot (owner's test) | Treated as blocked |
| www.detroitk12.org, www.clarkston.k12.mi.us, www.birmingham.k12.mi.us, www.oakland.k12.mi.us, www.courtlistener.com, www.ecs.org | 403 | Blocked |

## Found while testing (leads for the packet, not yet quoted)

- **SFA district file for the enacted act:** "FY 2026-27: Estimated District Impacts of Major Components of Public Act 25 of 2026", updated 7/22/2026. It covers the enacted act, so it can check HFA's conference file. Its section 22b(4) column appears to be the net change from the old grants, not the whole payment (Detroit: $18,693,595).
- **HFA conference file (7/3/2026)** shows the whole section 22b(4) payment beside the old section 31a and section 41 amounts (Detroit: $115,092,644, less $89,088,279 and $6,822,257). Estimates only.
- **HFA "FY 2026-27 School District Foundation Allowances"** (9/16/2026) lists every district and marks out-of-formula districts.
- **Conflict, Covert's 2026-27 foundation allowance:** $11,341 (SFA, July 22), $11,465 (HFA, September 16), $11,390 (HFA snapshot, November 18). Resolve before using.
- **Snapshot table read by eye (2026-12-26):** foundation / local / state / hold harmless / hold harmless mills. Clarkston 10,300 / 1,321 / 8,979 / 0 / 0.0. Fairview 10,300 / 8,376 / 1,924 / 0 / 0.0. Big Bay De Noc 10,300 / 12,626 / 0 / 0 / 0.0. Baldwin 10,300 / 20,474 / 0 / 0 / 0.0. Covert 11,390 / 29,602 / 0 / 0 / 0.0. Southfield 13,102 / 8,131 / 2,169 / 2,802 / 7.3. Jefferson (Monroe) 13,311 / 3,787 / 6,513 / 0 / 0.0. Birmingham 14,055 / 5,028 / 5,272 / 3,755 / 4.6. All levy 18.0 non-homestead mills.
- **Jefferson (Monroe)** has a $13,311 allowance but levies no hold harmless mills, so its state and local amounts add to $10,300.
- **HFA special education snapshot** (11/18/2026) explains the section 51c and 51e payments with two worked pupils and says federal amounts are $100 placeholders, with actual spending expected near $500 million.

## Settled in the packet (2026-12-26)

- **Detroit payment report:** the owner opened the December 21, 2026 state aid report by hand and sent screenshots. The weighted payment is $107,284,188.18 for economically disadvantaged pupils and $7,308,734.77 for English learners.
- **HFA's district estimates** of the weighted payment are 1.2 times each district's old grants, not counts of weighted pupils (D2). The $115,092,644 figure for Detroit is not used on the page.
- **Detroit's property is counted** toward its local share in 2026-27 (D1), although the act words the change partly as intent.
- **Covert's allowance:** $11,390, from the payment report and HFA's November snapshot. $11,465 is that amount plus the $75 section 20m figure (D11).

## Claim table (2026-12-26)

Status: P = primary source quoted in the packet; S = secondary, labeled on the page; C = Atlas calculation, shown in the packet.

| Page section | Claims | Packet | Status |
|---|---|---|---|
| At a glance | Act and code; Proposal A; $10,300; 18 mills; weighted payment; special education | A4, A12, A27, A32, A34, D15 | P |
| Formula, opening | Fiscal year; "district" includes charters | A47, D12 | P |
| Step 1 | 90/10 blend; count days; 1.0 limit; three-year rule and its ordinary limits; $130,000,000 and $56,100,000; resident approval; age and other rules | A1, A2, A12, B34, D13 | P |
| Step 2 | Target; two-part test; 498 and 39 districts; highest allowance; section 20m; choice; consolidation; charters | A4, A5, B30, B31, D14, D15 | P |
| Step 3, local and state portions | Mill; 18 mills; exempt classes; certified mills; captured revenue; rollback; hold harmless mills; out-of-formula | A4, A27, A29, A32, D14, D15 | P |
| Step 3, four districts | Every figure in the table and chart | D11; 4.6 mills read by eye from HFA's snapshot image | P, C |
| Step 3, 22a and 22b | Guarantee; amounts; offset; Clarkston sums; proration and its exception; conditions; claims set-aside | A11, A12, A13, B5, D11, D19 | P, C |
| Step 4 | Weights, bands, intended weights; amounts per pupil; Detroit example; spending rules; the replaced grants | A18, A19, A21, A23-A26, B41, D1, D24 | P, C |
| Special education | 51e; percentages; Detroit example; 2022-24 change; tax cap; table; next-year correction; uncompensated cost | A34-A41, A44, D1, D24 | P, C |
| Charter schools | Counts; no tax; no debt tax; 3 percent fee; cyber schools | A4, A9, B30, B66-B68, D15 | P |
| Detroit box | 2016 division; end of special calculation; $131,223,562; ruling | A14-A16, B69-B71, D1, D3 | P |
| Detroit box | Vote; operating debt repaid; levy from July 2027; building debt | B76, B77 | S |
| Other grants | Every row | A45, D17, D24 | P, C |
| Shares | Amounts, shares, per-student amounts | B78, B79, B81, D16, D24 | P, S, C |
| School Aid Fund | Dedicated taxes; revenue; appropriations; colleges; balance | A47, B4, B5, B23, B42, D25 | P |
| Property taxes | Each tax and limit; taxable value cap; rollback | A27, A30, A31, A41, B2, B19, B26, B52, B53, B59, B62, D18 | P |
| Federal money | $100 entries; $418,269,900; 82.6 percent; about $500,000,000 | A44, A47-A49 | P |
| Retirement | 15.21 percent; three payments; 2033 | B45-B49, D1 | P, C |
| Intermediate districts, buildings | 56 districts; rates; section 81; enhancement tax; bonds; loans; 11j and 12e | B30, B53, B54, B57, B59, B63, B64 | P |
| Key cases and timeline | Each pop-up | C1-C22, C25, C27-C31, C36-C39, B27-B32, B73, D3-D7, D20-D23 | P; S where labeled |
| What to watch | Each item | A18, A42, B82-B84, C38, C41, C42, D9, D10, D25 | P; S where labeled |

**`check-page.py` items.** The figures it lists are of four kinds: amounts the source prints in thousands, millions or with ".00"; sums and products in D11 and D24; section, page and docket numbers; and parts of web addresses. The five quotations it lists are two quotes within quotes (they match C27 and C4 once the inner marks are changed), two uses of the page's own heading "Key cases", and the word "Section" in the opening.

## Lay-reader pass (2026-12-26)

- **Accepted:** which tax counts toward the local portion; why appropriations are more than revenue (a new source, D25); why old and new weights cannot be compared; order of the local portion steps; the consumer price rule; section 20m; Clarkston's sums; the proration exception; School Aid Fund, rollback, proration, injunction, escrow and vacated defined; a chart of the four districts.
- **Not accepted:** a diagram of Detroit before and after, and one of 22a and 22b. The text and tables cover both.
- **Could not be answered from the sources:** how much local revenue Detroit receives in 2026-27.
- The pass was not rerun after the revisions.

## Link check (2026-12-26)

Every link was opened with a plain request. All load except one, which is blocked and which the owner opened by hand: the payment report on www.michigan.gov. Two Bridge Michigan links redirect and load.

## Browser check (2026-12-26)

Port 4321, at 1,280 and 375 pixels. All pop-ups open, and the two 1997 entries and three 2026 entries each open the right one. No page overflow; wide tables scroll inside their own box. On the map, Michigan's two peninsulas are one link. Its "MI" label first sat on the western edge of the Lower Peninsula, partly over Lake Michigan. The owner approved moving it (2026-12-26), and it now sits inside the Lower Peninsula (`src/components/UsMap.astro`).

## Where the template fits poorly

- One case per year: two 1997 cases and three 2026 events needed their own timeline text.
- "Where the money comes from" has to hold the property tax rules, but Step 3 needs them first.
- The four-step formula covers only general operations. Special education, a separate system with its own local tax, has no slot of its own.
- Case "Effect on funding" fields do not accept links, so sources there had to move to the pop-up text.
- The map places a label at a state's center, which falls near water for Michigan.
