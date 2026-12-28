# School Finance Atlas: where things stand

Update this file when a page's status, a decision or an open question changes. Rules live in `CLAUDE.md`; steps live in `docs/state-workflow.md`.

## Pages

All twenty pages are `in-review`, merged to `main` and rendered in draft J. None is published.

| Page | Content as of | Open questions | Saved source texts |
|---|---|---|---|
| Illinois | 2026-12-18 | 4 | no |
| Washington | 2026-12-18 | 0 | no |
| New Jersey | 2026-12-18 | 0 | no |
| Florida | 2026-12-18 | 0 | no |
| Texas | 2026-12-18 | 2 | no |
| California | 2026-12-18 | 0 | no |
| Kansas | 2026-12-20 | 2 | yes |
| France | 2026-12-19 | 10 | no |
| New York | 2026-12-20 | 0 | yes |
| North Carolina | 2026-12-23 | 11 | yes |
| Hawaii | 2026-12-23 | 6 | yes |
| Michigan | 2026-12-26 | 9 | yes |
| Ohio | 2026-12-26 | 7 | yes |
| Montana | 2026-12-27 | 11 | yes |
| Pennsylvania | 2026-12-27 | 5 | yes |
| United Kingdom | 2026-12-23 | 1 | yes |
| England | 2026-12-23 | 3 | yes |
| Scotland | 2026-12-23 | 3 | yes |
| Wales | 2026-12-23 | 2 | yes |
| Northern Ireland | 2026-12-23 | 3 | yes |

Open questions are in each page's `open_questions`. Owner rulings are in `research/<place>/claims.md`. "Saved source texts" means `research/<place>/source-text/` exists on this computer, so `check-quotes.mjs` can recheck the packet.

## To do

1. Decide whether to port draft J into the real Astro templates (fonts stored with the site, not Google Fonts), and revisit the Percent of Adequacy graphic.
2. Add the Illinois EBF District Explorer link when that tool exists.
3. Kansas: use the task force's own report (due January 11, 2027); check for a special education suit before publication; recheck during the 2027 session.
4. Texas: check the Midland ISD v. Morath docket; add the 2026-27 special education weights when TEA publishes them.
5. France: update "What to watch" when the 2027 finance act is promulgated.
6. Illinois: add a short subsection on how Chicago raises local school revenue, matching the New York page's Big Five subsection (owner, 2026-12-20; later date).
7. New York: check for a ruling on the Maisto remedy (argued September 15, 2026) and recheck the page after the 2027-28 budget, since the 2 percent minimum, high tax aid and academic enhancement aid are written only through 2026-27.
8. North Carolina: after January 7, 2027, check that the Briner mandate issued, and look for a rehearing petition and a reporter citation; add statewide 2026-27 allotment totals if DPI publishes them on the same basis as 2025-26.
9. Hawaii: ask the Department of Education's Office of Fiscal Services about the $22,283,773 between its formula budget line and the amount distributed, any Board vote on the 2026-27 weights, and the 70 percent requirement; check the January 2027 recount and the 2027-29 budget.
10. United Kingdom pages: publish all five together, since they link to one another. After December 30, 2026, check the Department for Education's funding service (England). The owner is to save the judgments in KE v Bristol, Hollow v Surrey and Simone v Chancellor before they get pop-ups, and to open the Welsh and Scottish Government pages listed in `research/united-kingdom/claims.md`.
11. Michigan: before publication, check the Court of Claims and Wayne County dockets for N.W. v. Whitmer; ask the Department of Education what local revenue the Detroit community district receives in 2026-27; update the School Aid Fund figures after the January 2027 revenue conference. The three-year membership rule and several large grants cover 2026-27 only, so recheck the page when the 2027-28 act is signed.
12. Ohio: check by hand the docket for the EdChoice appeal (Ohio Supreme Court No. 2026-1631) and the 38 codes.ohio.gov links; in January 2027, recheck H.B. 413, S.B. 113 and any other act signed at the end of the 136th General Assembly; recheck the formula when the 2028-29 budget is enacted, since the current sections cover only fiscal years 2026 and 2027.
13. Montana, by hand (owner): the result of the December 14, 2026 hearing on the Indian education settlement (Cascade County, DDV-21-0398); the December 1, 2026 order upholding S.B. 542 (Gallatin County) and any appeal; any decision in the education savings accounts appeal (Montana Supreme Court, DA 26-0179); any ruling in Felchle (Lewis and Clark County, DDV-2023-425).
14. Montana, after the 2027 regular session (convenes January 2027): recheck the entitlement amounts and other per-student rates, which the page gives only through FY 2027; H.B. 2 for the 2029 biennium; any change to the countywide BASE levies (H.B. 156), the 95 mills (H.B. 483), property tax rates (H.B. 231, S.B. 542) or the educator payment (H.B. 252); any bill from the School Funding Interim Commission; and the charter, choice school and education savings account laws. Move enacted bills out of "What to watch". Replace the commission's August 13, 2026 draft with its adopted report, and add the December 2026 forecast of revenue from the 95 mills when OPI posts it.
15. Michigan and North Carolina each have two key cases in one year (1997 and 2026). Both pages work now; they could use the timeline's `case` field in place of their workarounds (see `docs/state-workflow.md`).
16. Draft J: a long state name can run off a phone screen and make the page scroll sideways. The title does not shrink below 57.6 pixels (`.v-art h1` in `design-mockups/j-scholarly-swiss/variant.css`). With the site's font, "Pennsylvania" fits at 375 pixels but not below about 360; if the font does not load, "Pennsylvania" and "Washington" overflow at 375 too, which probably explains the 380-pixel Washington page noted earlier. "Massachusetts" will not fit at 375 in either case. Needs a smaller title size on phones (found 2026-12-27).
17. Pennsylvania, by hand (owner): the docket for the William Penn case (Commonwealth Court, No. 587 M.D. 2014), for any appeal or filing since 2023; the web version of the Constitution page at www.palegis.us.
18. Pennsylvania, after the 2027-28 budget (the fiscal year begins July 1, 2027): recheck the page. The adequacy, tax equity and minimum supplements are written into the School Code one year at a time, and 2026-27 is the last year named (section 2599.6). Recheck the basic education and special education amounts and the data behind their weights; the bar on property tax exceptions, now through 2027-28 (section 2599.6(a.8)); the Act 1 index; charter and cyber charter tuition rates (section 1725.1-A); the tax credit caps; and the school construction adjustment factor, now zero (section 2606-J(d)). Read the School Code act passed with the budget, not only the budget act.

## Review copy

Draft J is public at https://jdroseboom.github.io/school-finance-atlas/review/ and is out with reviewers. Every push to `main` redeploys it, so a push puts the current draft J in front of them.

## Decisions and notes by state

- **Illinois**, **Washington** and **New Jersey** are `in-review`, content as of 2026-12-18. All three are rendered in design draft J (`design-mockups/j-scholarly-swiss/`: `illinois.html`, `washington.html`, `new-jersey.html`). Only the owner sets `published` and `reviewed_by`.
- **Florida** (sixth state, outside the pilot) is `in-review`, content as of 2026-12-18, and rendered in draft J (`florida.html`). No open questions remain. 2026-27 figures are the enacted ones, from the budget act (ch. 2026-232) and the Legislature's final FEFP calculation (May 26, 2026); fldoe.org blocks automated requests and is not used.
- **Texas** is `in-review`, content as of 2026-12-18, and rendered in draft J (`texas.html`). Two open questions: the Midland ISD v. Morath docket after September 1, 2026, and the 2026-27 special education weights. Owner rulings are in `research/texas/claims.md`.
- **California** is `in-review`, content as of 2026-12-18, merged to `main` and rendered in draft J (`california.html`). No open questions remain; the owner opened the leginfo and CDE links by hand. Owner rulings are in `research/california/claims.md`.
- California decisions (2026-12-18): four case pop-ups (Serrano I, Serrano II, Butt, Campaign for Quality Education), with Williams and the 1986 Serrano ruling on the timeline only; full LCFF treatment with a short LCAP subsection; Propositions 98 and 13 in boxes under "Where the money comes from"; basic aid districts ("community-funded") under state aid.
- **California sites that block automated requests:** leginfo.legislature.ca.gov, www.cde.ca.gov and www.sco.ca.gov. Do not work around them. Read statutes and bills from the Legislature's bulk data, https://downloads.leginfo.legislature.ca.gov/, and link to the leginfo section pages.
- **Kansas** (seventh state, outside the pilot) is `in-review`, content as of 2026-12-20, merged to `main` and rendered in draft J (`kansas.html`). Two open questions: replace the news reports on the Education Funding Task Force with its own report (due January 11, 2027), and check again for a special education suit before publication. The act expires July 1, 2027 (K.S.A. 72-5176), so recheck the page during the 2027 session.
- Kansas decisions (2026-12-19 and 2026-12-20): six case pop-ups (U.S.D. No. 229; Montoy 2005; Gannon I, II, IV, VII), other rulings on the timeline only; six weightings in full and five in a table; the expiration in both "At a glance" and "What to watch"; the special education share uses the 65.3 percent approved for FY 2027. Details are in `research/kansas/claims.md`.
- **Kansas sites that block automated requests:** kscourts.gov and kslpa.gov. Do not work around them. The owner downloaded the Gannon opinions after 304 Kan. by hand; cite them to the court's case page, labeled primary. The opinion PDFs and `research/kansas/source-text/` are not in the repository.
- New Jersey decisions (2026-12-18): six case pop-ups (Robinson I; Abbott II, IV, V, XX, XXI), other rulings on the timeline only; revenue split now uses NCES (see "Revenue shares" in `CLAUDE.md`); SFRA is cited to the session law.
- **Design:** J · Scholarly Swiss leads (H close behind). J is still a static draft built by `design-mockups/build4.mjs` from dev-server snapshots (`design-mockups/src/*.raw.html`); the live Astro templates are unchanged. The J Percent of Adequacy bullet-chart graphic is to be revisited.
- **France** (first country outside the United States) is `in-review`, content as of 2026-12-19, and rendered in draft J (`france.html`). It lives in the `countries` collection at `/countries/france/`, and its second heading is "How the money is allocated". All owner decisions are in `research/france/claims.md`. legifrance.gouv.fr and education.gouv.fr refuse automated requests; use the DILA open data, https://echanges.dila.gouv.fr/OPENDATA/.
- **New York** (eighth state, outside the pilot) is `in-review`, content as of 2026-12-20, merged to `main` and rendered in draft J (`new-york.html`). No open questions remain. Decisions (2026-12-20): Foundation Aid in full with a table for the other aids; a Big Five subsection on local revenue; the levy cap in the text and STAR in a box, following Illinois's PTELL box; six case pop-ups (Levittown; CFE I, II and III; Aristy-Farer; Maisto), with R.E.F.I.T., Hussein and the 2021 NYSER stay on the timeline only. Details are in `research/new-york/claims.md`.
- **New York sites that block automated requests:** www.nycourts.gov and www.budget.ny.gov. The Third Department's own decisions host, decisions.courts.state.ny.us, answers plain requests. The owner downloaded the Division of the Budget's FY 2027 mid-year update by hand. The legislation.nysenate.gov API needs a key; use the www.nysenate.gov law and bill pages. The downloaded PDFs (`research/new-york/dl/`) and `source-text/` are not in the repository.
- **North Carolina** (ninth state, outside the pilot) is `in-review`, content as of 2026-12-23, merged to `main` and rendered in draft J (`north-carolina.html`). Decisions (2026-12-23): the standard template and the heading "How the formula works", with separate allotments stated as a fact about the structure; full length, with no steps left out; county funding and the budget dispute steps as subsections; charters in the text and Opportunity Scholarships in a box; six case pop-ups (Leandro; Hoke County 2004, 2022 and 2026; Silver; Briner); Alamance-Burlington as a worked example; no citator run. Details are in `research/north-carolina/claims.md`.
- **North Carolina sites that block automated requests:** www.nccourts.gov, www.ncseaa.edu, apps.schools.nc.gov (DPI allotment data) and digital.ncdcr.gov. Do not work around them. Read opinions at appellate.nccourts.org. The owner pasted the Alamance-Burlington allotments by hand; DPI's position amounts there include benefits, so they do not compare with the 2025-26 salary-only totals. `research/north-carolina/source-text/` is not in the repository.
- **Hawaii** (tenth state, outside the pilot) is `in-review`, content as of 2026-12-23, merged to `main` and rendered in draft J (`hawaii.html`). Decisions (2026-12-23): full treatment for the weighted student formula and principals' control, with special education in the table of money outside the formula; the spelling "Hawaii"; short passages on charter schools and buildings; four case pop-ups (Felix, City and County of Honolulu, Clarabal, McDermott), with Board of Education v. Waihee and N.D. v. Hawaii on the timeline only. On the map, the whole Hawaii inset is the link and its label sits beside the islands. Six open questions. Details are in `research/hawaii/claims.md`.
- **Hawaii sites:** www.capitol.hawaii.gov is treated as blocked (owner); do not work around it. Read statutes, session laws and bills at data.capitol.hawaii.gov, the Legislature's own data host. law.justia.com also refuses automated requests. The downloaded files (`research/hawaii/dl/`) and `source-text/` are not in the repository.
- **Michigan** (eleventh state, outside the pilot) is `in-review`, content as of 2026-12-26, merged to `main` and rendered in draft J (`michigan.html`). Decisions (2026-12-26): the foundation allowance, the state and local split, hold harmless and out-of-formula districts, the weighted payment, pupil counts and special education in full, with other grants in a table; short passages on retirement, charter schools, intermediate districts, Detroit and buildings; Clarkston, Birmingham, Baldwin, Covert and Detroit as worked examples; six case pop-ups (Governor v. State Treasurer, Durant 1997, Council of Organizations, Adair 2010, Gary B., and the 2026 Detroit tax ruling), other cases on the timeline only. On the map, the "MI" label sits on the Lower Peninsula (owner, 2026-12-26). Nine open questions. Details are in `research/michigan/claims.md`.
- **Michigan sites that block automated requests:** www.michigan.gov (including the Department of Education and Treasury) and mdoe.state.mi.us; www.mischooldata.org disallows it in robots.txt. Do not work around them. The owner saved the December 21, 2026 state aid payment report by hand. `research/michigan/dl/` and `source-text/` are not in the repository.
- **Ohio** (twelfth state, outside the pilot) is `in-review`, content as of 2026-12-26, merged to `main` and rendered in draft J (`ohio.html`). Decisions (2026-12-26): the formula in full, with smaller grants in a table; full subsections on vouchers, community schools and property tax law; short passages on joint vocational districts, service centers, school district income taxes and buildings; Steubenville, Olentangy, Vinton County, Lancaster, Columbus and Cleveland as worked examples; six case pop-ups (Walter, DeRolph I, Goff, DeRolph IV, Congress of Parents, Columbus v. State), other cases on the timeline only. Seven open questions. Details are in `research/ohio/claims.md`.
- **Ohio sites that block automated requests:** codes.ohio.gov, www.legislature.ohio.gov, www.ohiosos.gov, www.ohiohouse.gov, www.ohiosenate.gov and ohioauditor.gov; tax, obm, ofcc, budget, governor, data and sboe.ohio.gov returned 404. Do not work around them. Read statutes in the enrolled acts at search-prod.lis.state.oh.us. `research/ohio/dl/` and `source-text/` are not in the repository.
- **Montana** (thirteenth state, outside the pilot) is `in-review`, content as of 2026-12-27, merged to `main` and rendered in draft J (`montana.html`). Decisions (2026-12-27): the general fund formula in full, with three small payments in a table; subsections on retirement and property tax, with other funds in a table; short passages on charter schools, choice schools and private education; Grant, Billings (both districts), Browning (both districts), Malta and Ennis as worked examples; six case pop-ups (Helena, Columbia Falls, Montana Association of Counties, Espinoza, the education savings accounts case, Felchle), other cases on the timeline only. State money for FY 2026 and FY 2027 cannot be compared, because H.B. 156 moved guaranteed tax base aid from districts to counties. Eleven open questions. Details are in `research/montana/claims.md`.
- **Montana sites:** sosmt.gov and dojmt.gov refuse automated requests, and the Daily Montanan's robots.txt disallows Claude; do not work around them. All legmt.gov hosts ask for 10 seconds between requests. Read act texts at bearbeta.legmt.gov, but quote current law from mca.legmt.gov, because the acts' extracted text runs struck and inserted words together. `research/montana/dl/` and `source-text/` are not in the repository.
- **Pennsylvania** (fourteenth state, outside the pilot) is `in-review`, content as of 2026-12-27, merged to `main` and rendered in draft J (`pennsylvania.html`). Decisions (2026-12-27): basic education, adequacy, tax equity and special education in full, with smaller payments in a table; full subsections on Act 1 property tax limits and on charter and cyber charter tuition; short passages on tax credit scholarships, pensions, buildings, intermediate units and Philadelphia's taxes; Philadelphia, Reading, William Penn, Lower Merion, Panther Valley and Kane Area as worked examples; five case pop-ups (Danson, Marrero, William Penn 2017, William Penn 2023, property tax appeals), other cases on the timeline only. Five open questions. Details, and a list of where the template fits poorly, are in `research/pennsylvania/claims.md`.
- **Pennsylvania sites:** www.palegis.us (statutes and bills) and www.legis.state.pa.us refuse automated requests, www.pacodeandbulletin.gov disallows them, and the court docket site returned 401; do not work around them. The owner opened palegis.us in Chrome and saved three texts by hand. www.ifo.state.pa.us and jsg.legis.state.pa.us ask for 5 seconds between requests. `research/pennsylvania/dl/` and `source-text/` are not in the repository.
- **United Kingdom** (second country) is five `in-review` pages, content as of 2026-12-23, rendered in draft J: `united-kingdom.html`, `england.html`, `scotland.html`, `wales.html` and `northern-ireland.html`. Decisions (2026-12-23): a UK page with a clickable map, and one page for each nation; 2026-27 figures, in pounds only; case pop-ups for BYL (UK page) and AD v Hackney (England), with three more approved once their judgments are read. Details are in `research/united-kingdom/claims.md`.
- **United Kingdom sites that block automated requests:** gov.wales, senedd.wales, gov.scot, eani.org.uk, cosla.gov.uk, improvementservice.org.uk, ifs.org.uk and most parliament.uk hosts. The National Archives' case law service and BAILII do not allow them. Do not work around them. `research/united-kingdom/dl/` and `source-text/` are not in the repository.
- **Dev server:** the site's base path is `/school-finance-atlas/`; a page requested without it returns 404.

### States added outside the pilot

**Florida added outside the pilot (owner, 2026-12-18).** Florida is a sixth state, done before Texas and California, on the same template and production workflow. It does not replace a pilot state; California was completed after it. Florida decisions (2026-12-18): the page covers the FEFP core mechanism and each main allocation, with a diagram; the source packet proposes which cases get pop-ups; a court opinion missing from HCAP (post-2018) is cited to the Florida courts' official opinion copy, labeled primary.

**Kansas added outside the pilot (owner, 2026-12-19).** Kansas is the seventh state, on the same template and production workflow. It does not replace a pilot state.

**New York added outside the pilot (owner, 2026-12-20).** New York is the eighth state, on the same template and production workflow. It does not replace a pilot state.

**North Carolina added outside the pilot (owner, 2026-12-23).** North Carolina is the ninth state, on the same template and production workflow. It does not replace a pilot state.

**Hawaii added outside the pilot (owner, 2026-12-23).** Hawaii is the tenth state, on the same template and production workflow. It does not replace a pilot state.

**Michigan added outside the pilot (owner, 2026-12-26).** Michigan is the eleventh state, on the same template and production workflow. It does not replace a pilot state.

**Ohio added outside the pilot (owner, 2026-12-26).** Ohio is the twelfth state, on the same template and production workflow. It does not replace a pilot state.

**Montana added outside the pilot (owner, 2026-12-27).** Montana is the thirteenth state, on the same template and production workflow. It does not replace a pilot state.

**Pennsylvania added outside the pilot (owner, 2026-12-27).** Pennsylvania is the fourteenth state, on the same template and production workflow. It does not replace a pilot state.
