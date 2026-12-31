# Texas source packet

State: Texas (TX)
Packet compiled: 2026-12-18 (all URLs accessed 2026-12-18)
Compiled by: source-researcher subagent. No page text is drafted here. Every block quote below was copied by script from a downloaded copy of the source and then checked by a second script (see the Verification section at the end). Statute, constitution and bill pages were converted from HTML to text (tags removed, entities decoded, runs of spaces collapsed, blank lines collapsed). PDFs were converted with the macOS PDFKit text layer, so table rows come out as run-on text and lines wrap where the PDF wraps. Court opinions are the Harvard Caselaw Access Project (HCAP) JSON (the opinion text field), each paragraph kept whole as the file gives it. HCAP puts footnotes after the opinion text, so a footnote appears at the end of an opinion in the file.

## How these sources were retrieved (read before relying on the packet)

- Statutes and Constitution. https://statutes.capitol.texas.gov/ is a script-rendered site: a plain `curl` of /Docs/ED/htm/ED.49.htm returns a 250,874-byte application shell with no statute text (the same shell for every chapter). The site's own "Download" page lists the compiled chapter files it serves (https://statutes.capitol.texas.gov/assets/StatuteCodeDownloads.json, which points at /Zips/ED.htm.zip and so on); the files are served from the Legislature's file host https://tcss.legis.texas.gov/resources/. I downloaded the zipped chapter HTML for the Education Code (ED), Texas Constitution (CN) and Tax Code (TX) with plain `curl` (HTTP 200; no headers, proxies or tools other than curl), and a single chapter (ED.49) directly at https://tcss.legis.texas.gov/resources/ED/htm/ED.49.htm to confirm it matches. Each statute source below gives both the statutes.capitol.texas.gov page and the file I read.
- Currency of the statute text. The chapter files carry no "current through" line. The newest history lines in them are Acts 2025, 89th Leg., R.S. (chapters up to Ch. 1137, S.B. 568) and Acts 2025, 89th Leg., 2nd C.S., Ch. 6 (H.B. 8). The Constitution file's history line for art. VIII, s. 1-b ends "Subsec. (c) amended and (q), (r), and (z) added Nov. 4, 2025", so it includes the November 4, 2025 amendments. I found no history line from a 2026 session in the files I read (see Not found: anything enacted in 2026). Provisions with delayed effective dates or expirations are flagged in the notes: HB 2 (2025) special education allotments take effect September 1, 2026; the S.B. 4 / S.B. 23 transition provisions in ch. 49 expire September 1, 2026 or 2027; 48.2561(b) expires September 1, 2027; and several sections show two versions of a subsection (48.2543(b)).
- Chapter 41 and chapter 42 of the Education Code were repealed or transferred by H.B. 3 (2019), so no compiled former ch. 41 text is on the site. What this packet has of the former mechanism is the bracketed (deleted) text in the enrolled H.B. 3 (section 6), the 1993 enrolled S.B. 7 that created the equalized wealth level (section 6.3), and the court opinions that describe it.
- Bills, bill histories and fiscal notes: Texas Legislature Online (https://capitol.texas.gov/), plain `curl`, HTTP 200. Enrolled bill text is at /tlodocs/<session>/billtext/html/<BILL>F.htm; histories at /BillLookup/History.aspx?LegSess=<session>&Bill=<bill>; fiscal notes at /tlodocs/<session>/fiscalnotes/html/. The enrolled S.B. 7 (1993) and H.B. 1 (2006, 3rd C.S.) pages print a line number at the start of every line ("1-5 text"); I removed those prefixes in the text copies. Texas Legislature Online does not serve S.B. 1 (1990, 71st Leg., 6th C.S.), S.B. 351 (1991) or H.B. 72 (1984) (HTTP 404 on the paths I tried); see Not found.
- Court opinions are the HCAP copies (static.case.law). All seven candidate cases, and the Edgewood III judgment page, are in HCAP. Reporter cites and decision dates are copied from the HCAP metadata (CasesMetadata.json for each volume). HCAP does not print page breaks in the text, so pinpoints are to the opinion's own section headings or to the paragraph quoted.
- Agency and staff documents: tea.texas.gov (Texas Education Agency; plain `curl`, HTTP 200 for the Excess Local Revenue page and its PDFs), www.lbb.texas.gov (Legislative Budget Board Fiscal Size-Up), hro.house.texas.gov (House Research Organization), schoolfinancedata.org (Shanker profile). All answered plain `curl` with HTTP 200 for the files used.
- Search-engine results (the WebSearch tool) were used only to discover URLs. No quote below comes from a search excerpt.
- Sites that did not give usable text to plain requests: results.texas-election.com / the Secretary of State's November 2025 results (the SOS page that answered returned a redirect stub; I did not look further); see Not found.
- Scratch copies are in /private/tmp/claude-501/s/440401701868/scratchpad/tx/ (downloads and text copies); the scripts that built and checked this file are in /private/tmp/claude-501/s/440401701868/scratchpad/tx-scripts/.

---

## 1. Constitution

### 1.1 Tex. Const. art. VII, s. 1 (Support and maintenance of system of public free schools)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/CN/htm/CN.7.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/CN/htm/CN.7.htm (accessed 2026-12-18)
- Pinpoint: Article 7, Section 1
- Note: The sentence is the "efficient system" clause the court opinions in section 8 interpret. The file prints the date "(Feb. 15, 1876.)" after it.

**Tex. Const. art. VII, s. 1**

> Sec. 1. SUPPORT AND MAINTENANCE OF SYSTEM OF PUBLIC FREE SCHOOLS. A general diffusion of knowledge being essential to the preservation of the liberties and rights of the people, it shall be the duty of the Legislature of the State to establish and make suitable provision for the support and maintenance of an efficient system of public free schools.
>
> (Feb. 15, 1876.)
>
> (Feb. 15, 1876.)

### 1.2 Tex. Const. art. VII, s. 3 (Taxes for benefit of schools; school districts)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/CN/htm/CN.7.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/CN/htm/CN.7.htm (accessed 2026-12-18)
- Pinpoint: Article 7, Section 3, subsections (a) to (e), and the history line
- Note: Subsection (e) is the local school-district property tax authority (voter approval required) that Edgewood II and III discuss. The history line lists amendments through Nov. 2, 1999; the file lists a temporary transition provision in the Appendix, Note 1, which I did not read.

**Tex. Const. art. VII, s. 3**

> Sec. 3. TAXES FOR BENEFIT OF SCHOOLS; PROVISION OF FREE TEXT BOOKS; SCHOOL DISTRICTS. (a) One-fourth of the revenue derived from the State occupation taxes shall be set apart annually for the benefit of the public free schools.
> (b) It shall be the duty of the State Board of Education to set aside a sufficient amount of available funds to provide free text books for the use of children attending the public free schools of this State.
> (c) Should the taxation herein named be insufficient the deficit may be met by appropriation from the general funds of the State.
> (d) The Legislature may provide for the formation of school districts by general laws, and all such school districts may embrace parts of two or more counties.
> (e) The Legislature shall be authorized to pass laws for the assessment and collection of taxes in all school districts and for the management and control of the public school or schools of such districts, whether such districts are composed of territory wholly within a county or in parts of two or more counties, and the Legislature may authorize an additional ad valorem tax to be levied and collected within all school districts for the further maintenance of public free schools, and for the erection and equipment of school buildings therein; provided that a majority of the qualified voters of the district voting at an election to be held for that purpose, shall approve the tax. 
>
> (Feb. 15, 1876. Amended Aug. 14, 1883, Nov. 3, 1908, Aug. 3, 1909, Nov. 5, 1918, Nov. 2, 1920, Nov. 2, 1926, and Nov. 2, 1999.) (TEMPORARY TRANSITION PROVISIONS for Sec. 3: See Appendix, Note 1.)

### 1.3 Tex. Const. art. VIII, s. 1-e (State ad valorem taxes prohibited)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/CN/htm/CN.8.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/CN/htm/CN.8.htm (accessed 2026-12-18)
- Pinpoint: Article 8, Section 1-e
- Note: The provision the court applied in Edgewood III (1992) and West Orange-Cove II (2005). The file notes a temporary transition provision in the Appendix, Note 3, which I did not read.

**Tex. Const. art. VIII, s. 1-e**

> Sec. 1-e. STATE AD VALOREM TAXES PROHIBITED. No State ad valorem taxes shall be levied upon any property within this State. 
>
> (Added Nov. 5, 1968; amended Nov. 2, 1982, and Nov. 6, 2001.) (TEMPORARY TRANSITION PROVISION for Sec. 1-e: See Appendix, Note 3.)

### 1.4 Tex. Const. art. VIII, s. 1-b(c) and (d) (Residence homestead exemption for school district taxes; limitation on school taxes for elderly or disabled), with the history line

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/CN/htm/CN.8.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/CN/htm/CN.8.htm (accessed 2026-12-18)
- Pinpoint: Article 8, Section 1-b, subsection (c), the first sentences of (d), and the history line
- Note: Subsection (c) now prints $140,000 for all residence homesteads and up to $60,000 additional for a person who is disabled or 65 or older. The history line shows the amendment dates: Nov. 3, 2015; May 7, 2022; Nov. 7, 2023; Nov. 4, 2025. This is the official statement that the 2025 amendments took effect; I did not reach the Secretary of State's results (Not found). Subsection (c) was also quoted in the proposed amendments in 1.5.

**Tex. Const. art. VIII, s. 1-b(c)**

> (c) The amount of $140,000 of the market value of the residence homestead of a married or unmarried adult, including one living alone, is exempt from ad valorem taxation for general elementary and secondary public school purposes. The legislature by general law may provide that all or part of the exemption does not apply to a district or political subdivision that imposes ad valorem taxes for public education purposes but is not the principal school district providing general elementary and secondary public education throughout its territory. In addition to this exemption, the legislature by general law may exempt an amount not to exceed $60,000 of the market value of the residence homestead of a person who is disabled as defined in Subsection (b) of this section and of a person 65 years of age or older from ad valorem taxation for general elementary and secondary public school purposes. The legislature by general law may base the amount of and condition eligibility for the additional exemption authorized by this subsection for disabled persons and for persons 65 years of age or older on economic need. An eligible disabled person who is 65 years of age or older may not receive both exemptions from a school district but may choose either. An eligible person is entitled to receive both the exemption required by this subsection for all residence homesteads and any exemption adopted pursuant to Subsection (b) of this section, but the legislature shall provide by general law whether an eligible disabled or elderly person may receive both the additional exemption for the elderly and disabled authorized by this subsection and any exemption for the elderly or disabled adopted pursuant to Subsection (b) of this section. Where ad valorem tax has previously been pledged for the payment of debt, the taxing officers of a school district may continue to levy and collect the tax against the value of homesteads exempted under this subsection until the debt is discharged if the cessation of the levy would impair the obligation of the contract by which the debt was created. The legislature shall provide for formulas to protect school districts against all or part of the revenue loss incurred by the implementation of this subsection, Subsection (d) of this section, and Section 1-d-1 of this article. The legislature by general law may define residence homestead for purposes of this section.

**Tex. Const. art. VIII, s. 1-b(d), first two sentences**

> (d) Except as otherwise provided by this subsection, if a person receives a residence homestead exemption prescribed by Subsection (c) of this section for homesteads of persons who are 65 years of age or older or who are disabled, the total amount of ad valorem taxes imposed on that homestead for general elementary and secondary public school purposes may not be increased while it remains the residence homestead of that person or that person's spouse who receives the exemption. If a person who is 65 years of age or older or who is disabled dies in a year in which the person received the exemption, the total amount of ad valorem taxes imposed on the homestead for general elementary and secondary public school purposes may not be increased while it remains the residence homestead of that person's surviving spouse if the spouse is 55 years of age or older at the time of the person's death, subject to any exceptions provided by general law.

**Tex. Const. art. VIII, s. 1-b, history line**

> (Added Nov. 2, 1948; Subsec. (b) added Nov. 7, 1972; Subsecs. (a) and (b) amended Nov. 6, 1973; Subsec. (b) amended and (c) and (d) added Nov. 7, 1978; Subsecs. (e) and (e-1) added Nov. 3, 1981; Subsec. (e-1) expired Jan. 2, 1982; Subsec. (d) amended Nov. 3, 1987; Subsecs. (b) and (e) amended Aug. 10, 1991; Subsec. (f) added Nov. 7, 1995; Subsecs. (c) and (d) amended Aug. 9, 1997; Subsec. (g) added Nov. 4, 1997; Subsec. (b) amended Nov. 2, 1999; Subsec. (d) amended and (h) added Sept. 13, 2003; Subsec. (d-1) added May 12, 2007; Subsec. (i) added Nov. 6, 2007; Subsecs. (j) and (k) added Nov. 8, 2011; Subsecs. (j) amended and (l) (both versions) and (m) added Nov. 5, 2013; Subsecs. (c), (d), (e), and (k) amended and (j-1) added Nov. 3, 2015; Subsec. (l) as proposed by H.J.R. 24, 83R, amended, Subsec. (l) as proposed by H.J.R. 62, 83R, redesignated as Subsec. (m), Subsec. (m) redesignated as Subsec. (n) and amended, and Subsecs. (o) and (p) added Nov. 7, 2017; Subsecs. (d) and (m) amended Nov. 2, 2021; Subsec. (c) amended and (d-2) added May 7, 2022; Subsecs. (c) and (d) amended Nov. 7, 2023; Subsec. (c) amended and (q), (r), and (z) added Nov. 4, 2025.) (TEMPORARY TRANSITION PROVISIONS for Sec. 1-b: See Appendix, Notes 1, 6, 7, and 8.)

### 1.5 S.J.R. 2 and S.J.R. 85 (89th Leg., R.S., 2025), enrolled: the proposed amendments to art. VIII, s. 1-b(c)

- Type: bill (joint resolution)
- Issuing body: Texas Legislature
- Date: Filed with the Secretary of State May 22, 2025 (per the Texas Legislature Online histories)
- URL: https://capitol.texas.gov/tlodocs/89R/billtext/html/SJ00002F.htm and https://capitol.texas.gov/tlodocs/89R/billtext/html/SJ00085F.htm; histories https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=SJR2 and ...&Bill=SJR85 (accessed 2026-12-18)
- Pinpoint: Section 1 of each; the history action "Filed with the Secretary of State"
- Note: S.B. 4 and S.B. 23 (1.6 and 6.9) are contingent on these amendments. The enrolled text shows bracketed deleted text. S.J.R. 2 raises the all-homestead exemption from $100,000 to $140,000; S.J.R. 85 raises the additional exemption for a disabled or 65-or-older person (from $10,000 to $60,000). Election result: the constitution file (1.4) shows the amendments adopted Nov. 4, 2025; a news report (secondary) is in 11.2.

**S.J.R. 2, caption**

> proposing a constitutional amendment to increase the amount of the exemption of residence homesteads from ad valorem taxation by a school district.

**S.J.R. 2, enrolled text of subsection (c), first sentence**

> (c) The amount of $140,000 [$100,000] of the market value of the residence homestead of a married or unmarried adult, including one living alone, is exempt from ad valorem taxation for general elementary and secondary public school purposes.

**S.J.R. 85, caption**

> proposing a constitutional amendment authorizing the legislature to increase the amount of the exemption from ad valorem taxation by a school district of the market value of the residence homestead of a person who is elderly or disabled.

**S.J.R. 85, enrolled text of the additional exemption (second sentence of subsection (c))**

> In addition to this exemption, the legislature by general law may exempt an amount not to exceed $60,000 [$10,000] of the market value of the residence homestead of a person who is disabled as defined in Subsection (b) of this section and of a person 65 years of age or older from ad valorem taxation for general elementary and secondary public school purposes.

**S.J.R. 2 history**

> E Filed with the Secretary of State 05/22/2025 2442 H

**S.J.R. 85 history**

> E Filed with the Secretary of State 05/22/2025 2442 H


---

## 2. Recapture: Education Code ch. 49 (Options for Local Revenue Levels in Excess of Entitlement)

The compiled ch. 49 is the former ch. 41 (equalized wealth level) transferred, redesignated and amended by H.B. 3 (2019), Sec. 1.049 to 1.060, eff. September 1, 2019 (history lines below). Note for the writer: the statute never uses the word "recapture"; the LBB Fiscal Size-Up and the TEA page (sections 9 and 3.1) use it for the option the districts choose in practice (purchase of attendance credit, Subchapter D, "Option 3").

### 2.1 Education Code ch. 49, Subchapter A (general provisions): ss. 49.001 to 49.004, 49.0041, 49.0043, 49.0044, 49.006 to 49.013

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.49.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.49.htm (accessed 2026-12-18)
- Pinpoint: Sections 49.001 to 49.013 (the text of 49.0121 and 49.0122, transitional election dates for 2025-26, is not quoted)
- Note: Section 49.004 holds the July 15 review and notice, the September 1 deadlines, the bar on adopting a tax rate until the commissioner certifies compliance, and the order of consequences (detachment, then consolidation). Subsections 49.004(a-1), (a-2), (b-1), (c-1), 49.0043, 49.0044 and the 49.154 subsections (a-2) to (a-5) are transitional provisions from S.B. 4 and S.B. 23 (2025) that expire September 1, 2026 (or 2027 for 49.0043 and 49.0044): flag them as expiring.

**Tex. Educ. Code s. 49.001**

> Sec. 49.001. DEFINITIONS. In this chapter:
> (1) "Local revenue level in excess of entitlement" means local revenue levels that exceed the levels provided by Section 48.257.
> (2) "Weighted average daily attendance" has the meaning assigned by Section 48.202.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1999, 76th Leg., ch. 396, Sec. 1.01, eff. Sept. 1, 1999.
> Transferred, redesignated and amended from Education Code, Section 41.001 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.

**Tex. Educ. Code s. 49.002**

> Sec. 49.002. OPTIONS TO REDUCE LOCAL REVENUE LEVEL. A district with a local revenue level in excess of entitlement may take any combination of the following actions to reduce the district's revenue level:
> (1) consolidation with another district as provided by Subchapter B;
> (2) detachment of territory as provided by Subchapter C;
> (3) purchase of average daily attendance credit as provided by Subchapter D;
> (4) education of nonresident students as provided by Subchapter E; or
> (5) tax base consolidation with another district as provided by Subchapter F.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1999, 76th Leg., ch. 396, Sec. 1.03, eff. Sept. 1, 1999.
> Transferred, redesignated and amended from Education Code, Section 41.003 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.

**Tex. Educ. Code s. 49.003**

> Sec. 49.003. INCLUSION OF ATTENDANCE CREDIT AND NONRESIDENTS IN WEIGHTED AVERAGE DAILY ATTENDANCE. In determining whether a school district has a local revenue level in excess of entitlement, the commissioner shall use:
> (1) the district's final weighted average daily attendance; and
> (2) the amount of attendance credit a district purchases under Subchapter D or the number of nonresident students a district educates under Subchapter E for a school year.
>
> Added by Acts 1999, 76th Leg., ch. 396, Sec. 1.04, eff. Sept. 1, 1999.
> Transferred, redesignated and amended from Education Code, Section 41.0031 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.

**Tex. Educ. Code s. 49.004**

> Sec. 49.004. ANNUAL REVIEW OF LOCAL REVENUES. (a) Not later than July 15 of each year, using the estimates of enrollment and taxable property value under Section 48.269, the commissioner shall review the local revenue level of school districts in the state and shall notify:
> (1) each district with a local revenue level in excess of entitlement;
> (2) each district to which the commissioner proposes to annex property detached from a district notified under Subdivision (1), if necessary, under Subchapter G; and
> (3) each district to which the commissioner proposes to consolidate a district notified under Subdivision (1), if necessary, under Subchapter H.
> (a-1) This subsection applies only if the constitutional amendment proposed by S.J.R. 2, 89th Legislature, Regular Session, 2025, is approved by the voters in an election held for that purpose. As soon as practicable after receiving revised property values that reflect adoption of the constitutional amendment, the commissioner shall review the local revenue level of districts in the state and revise as necessary the notifications provided under Subsection (a) for the 2025-2026 school year. This subsection expires September 1, 2026.
> (a-2) This subsection applies only if the constitutional amendment proposed by S.J.R. 85, 89th Legislature, Regular Session, 2025, is approved by the voters in an election held for that purpose. As soon as practicable after receiving revised property values that reflect adoption of the constitutional amendment, the commissioner shall review the local revenue level of districts in the state and revise as necessary the notifications provided under Subsection (a) for the 2025-2026 school year. This subsection expires September 1, 2026.
> (b) If, before the dates provided by this subsection, a district notified under Subsection (a)(1) has not successfully exercised one or more options under Section 49.002 that reduce the district's local revenue level to a level equal to or less than the level established under Section 48.257, the commissioner shall order the detachment of property from that district as provided by Subchapter G. If that detachment will not reduce the district's local revenue level to a level equal to or less than the level established under Section 48.257, the commissioner may not detach property under Subchapter G but shall order the consolidation of the district with one or more other districts as provided by Subchapter H. An agreement under Section 49.002(1) or (2) must be executed not later than September 1 immediately following the notice under Subsection (a). An election for an option under Section 49.002(3), (4), or (5) must be ordered before September 1 immediately following the notice under Subsection (a).
> (b-1) This subsection applies only to a district that has not previously held an election under this chapter. Notwithstanding Subsection (b), a district that enters into an agreement to exercise an option to reduce the district's local revenue level in excess of entitlement under Section 49.002(3), (4), or (5) for the 2025-2026 school year may request and, as provided by Section 49.0043(a), receive approval from the commissioner to delay the date of the election otherwise required to be ordered before September 1. This subsection expires September 1, 2026.
> (c) A district notified under Subsection (a) may not adopt a tax rate for the tax year in which the district receives the notice until the commissioner certifies that the district has reduced the district's local revenue level in excess of entitlement to the level established under Section 48.257.
> (c-1) Notwithstanding Subsection (c), a district that receives approval from the commissioner to delay an election as provided by Subsection (b-1) may adopt a tax rate for the 2025 tax year before the commissioner certifies that the district has reduced its local revenue level to the level established by Section 48.257. This subsection expires September 1, 2026.
> (d) A detachment and annexation or consolidation under this chapter:
> (1) is effective for Foundation School Program funding purposes for the school year that begins in the calendar year in which the detachment and annexation or consolidation is agreed to or ordered; and
> (2) applies to the ad valorem taxation of property beginning with the tax year in which the agreement or order is effective.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1999, 76th Leg., ch. 396, Sec. 1.05, eff. Sept. 1, 1999.
> Amended by: 
> Acts 2015, 84th Leg., R.S., Ch. 465 (S.B. 1), Sec. 11, eff. June 15, 2015.
> Transferred, redesignated and amended from Education Code, Section 41.004 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.
> Amended by: 
> Acts 2023, 88th Leg., 2nd C.S., Ch. 1 (S.B. 2), Sec. 3.09, eff. July 22, 2023.
> Acts 2025, 89th Leg., R.S., Ch. 338 (S.B. 4), Sec. 2.04, eff. June 16, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 340 (S.B. 23), Sec. 2.02, eff. June 16, 2025.

**Tex. Educ. Code s. 49.0041**

> Sec. 49.0041. LOCAL REVENUE LEVEL IN EXCESS OF ENTITLEMENT AFTER REVIEW NOTIFICATION. If the commissioner determines that a school district has a local revenue level in excess of entitlement after the date the commissioner sends notification for the school year under Section 49.004(a), the commissioner shall include the amount of the district's local revenue level that exceeded the level established under Section 48.257 for that school year in the annual review for the following school year of the district's local revenue levels under Section 49.004(a).
>
> Added by Acts 2021, 87th Leg., R.S., Ch. 806 (H.B. 1525), Sec. 43, eff. September 1, 2021.
>
> For expiration of this section, see Subsection (d).

**Tex. Educ. Code s. 49.0043**

> Sec. 49.0043. TRANSITIONAL PROVISIONS: INCREASED HOMESTEAD EXEMPTIONS. (a) The commissioner shall approve a district's request under Section 49.004(b-1) to delay the date of an election required under this chapter if the commissioner determines that the district would not have a local revenue level in excess of entitlement if the constitutional amendment proposed by S.J.R. 2, 89th Legislature, Regular Session, 2025, were approved by the voters.
> (b) The commissioner shall set a date by which each district that receives approval under this section must order the election.
> (c) Not later than the 2026-2027 school year, the commissioner shall order detachment and annexation of property under Subchapter G or consolidation under Subchapter H as necessary to reduce the district's local revenue level to the level established by Section 48.257 for a district that receives approval under this section and subsequently:
> (1) fails to hold the election; or
> (2) does not receive voter approval at the election.
> (d) This section expires September 1, 2027.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 338 (S.B. 4), Sec. 2.05, eff. June 16, 2025.
>
> For expiration of this section, see Subsection (d).

**Tex. Educ. Code s. 49.0044**

> Sec. 49.0044. TRANSITIONAL PROVISIONS: INCREASED HOMESTEAD EXEMPTIONS FOR ELDERLY OR DISABLED PERSONS. (a) The commissioner shall approve a district's request under Section 49.004(b-1) to delay the date of an election required under this chapter if the commissioner determines that the district would not have a local revenue level in excess of entitlement if the constitutional amendment proposed by S.J.R. 85, 89th Legislature, Regular Session, 2025, were approved by the voters.
> (b) The commissioner shall set a date by which each district that receives approval under this section must order the election.
> (c) Not later than the 2026-2027 school year, the commissioner shall order detachment and annexation of property under Subchapter G or consolidation under Subchapter H as necessary to reduce the district's local revenue level to the level established by Section 48.257 for a district that receives approval under this section and subsequently:
> (1) fails to hold the election; or
> (2) does not receive voter approval at the election.
> (d) This section expires September 1, 2027.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 340 (S.B. 23), Sec. 2.03, eff. June 16, 2025.

**Tex. Educ. Code s. 49.006**

> Sec. 49.006. RULES. (a) The commissioner may adopt rules necessary for the implementation of this chapter. The rules may provide for the commissioner to make necessary adjustments to the provisions of Chapter 48, including providing for the commissioner to make an adjustment in the funding element established by Section 48.202, at the earliest date practicable, to the amount the commissioner believes, taking into consideration options exercised by school districts under this chapter and estimates of student enrollments, will match appropriation levels.
> (b) As necessary for the effective and efficient administration of this chapter, the commissioner may modify effective dates and time periods for actions described by this chapter.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1997, 75th Leg., ch. 1071, Sec. 8, eff. Sept. 1, 1997.
> Transferred, redesignated and amended from Education Code, Section 41.006 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.

**Tex. Educ. Code s. 49.007**

> Sec. 49.007. COMMISSIONER TO APPROVE SUBSEQUENT BOUNDARY CHANGES. A school district that is involved in an action under this chapter that results in boundary changes to the district or in the consolidation of tax bases is subject to consolidation, detachment, or annexation under Chapter 13 only if the commissioner certifies that the change under Chapter 13 will not result in a district with a local revenue level in excess of entitlement.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.007 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.

**Tex. Educ. Code s. 49.009**

> Sec. 49.009. TAX ABATEMENTS. (a) A tax abatement agreement executed by a school district that is involved in consolidation or in detachment and annexation of territory under this chapter is not affected and applies to the taxation of the property covered by the agreement as if executed by the district within which the property is included.
> (b) The commissioner shall determine the local revenue of a school district under this chapter as if any tax abatement agreement executed by a school district on or after May 31, 1993, had not been executed.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.009 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.

**Tex. Educ. Code s. 49.011**

> Sec. 49.011. CONTINGENCY. (a) If any of the options described by Section 49.002 as applied to a school district are held invalid by a final decision of a court of competent jurisdiction, a school district is entitled to exercise any of the remaining valid options in accordance with a schedule approved by the commissioner.
> (b) If a final order of a court of competent jurisdiction should hold each of the options provided by Section 49.002 invalid, the commissioner shall act under Subchapter G or H to reduce the local revenue level in excess of entitlement only after notice and hearing is afforded to each school district affected by the order. The commissioner shall adopt a plan that least disrupts the affected school districts. If because the exigency to adopt a plan prevents the commissioner from giving a reasonable time for notice and hearing, the commissioner shall timely give notice to and hold a hearing for the affected school districts, but in no event less than 30 days from time of notice to the date of hearing.
> (c) If a final order of a court of competent jurisdiction should hold an option provided by Section 49.002 invalid and order a refund to a district of any amounts paid by a district choosing that option, the amount shall be refunded but held in reserve and not expended by the district until released by order of the commissioner. The commissioner shall order the release immediately on the commissioner's determination that, through one of the means provided by law, the district has reduced the district's local revenue level in excess of entitlement to the level established under Section 48.257. The amount released shall be deducted from any state aid payable to the district according to a schedule adopted by the commissioner.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.011 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.

**Tex. Educ. Code s. 49.012**

> Sec. 49.012. DATE OF ELECTIONS. An election under this chapter for voter approval of an agreement entered by the board of trustees shall be held on a Tuesday or Saturday not more than 45 days after the date of the agreement. Section 41.001, Election Code, does not apply to the election.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.012 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.
>
> For expiration of this section, see Subsection (c).

**Tex. Educ. Code s. 49.013**

> Sec. 49.013. PROCEDURE. (a) Except as provided by Subchapter G, a decision of the commissioner under this chapter is appealable under Section 7.057.
> (b) Any order of the commissioner issued under this chapter shall be given immediate effect and may not be stayed or enjoined pending any appeal.
> (c) Chapter 2001, Government Code, does not apply to a decision of the commissioner under this chapter.
> (d) On the request of the commissioner, the secretary of state shall publish any rules adopted under this chapter in the Texas Register and the Texas Administrative Code.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.013 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.049, eff. September 1, 2019.

### 2.2 Education Code ch. 49, Subchapter B (consolidation by agreement) and Subchapter C (detachment and annexation by agreement): ss. 49.051, 49.054, 49.101

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.49.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.49.htm (accessed 2026-12-18)
- Pinpoint: Sections 49.051, 49.054(b), 49.101
- Note: Options 1 and 2 in 49.002. Agreement by two districts, certified by the commissioner.

**Tex. Educ. Code s. 49.051**

> Sec. 49.051. AGREEMENT. The governing boards of any two or more school districts may consolidate the districts by agreement in accordance with this subchapter to establish a consolidated district with a local revenue level equal to or less than the level established under Section 48.257. The agreement is not effective unless the commissioner certifies that the consolidated district, as a result of actions taken under this chapter, will have a local revenue level equal to or less than the level established under Section 48.257.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter B, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.050, eff. September 1, 2019.

**Tex. Educ. Code s. 49.101**

> Sec. 49.101. AGREEMENT. (a) By agreement of the governing boards of two school districts, territory may be detached from one of the districts and annexed to the other district if, after the action:
> (1) the local revenue level of the district from which territory is detached is equal to or less than the level established under Section 48.257; and
> (2) the local revenue level of the district to which territory is annexed is not greater than the dollar amount guaranteed level of funds provided under Section 48.202(a-1)(2).
> (b) The agreement is not effective unless the commissioner certifies that, after all actions taken under this chapter, the local revenue level of each district involved will be equal to or less than the applicable level permitted by Subsection (a).
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter C, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.051, eff. September 1, 2019.

### 2.3 Education Code ch. 49, Subchapter D (purchase of attendance credit): ss. 49.151 to 49.158

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.49.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.49.htm (accessed 2026-12-18)
- Pinpoint: Sections 49.151 to 49.158
- Note: The attendance-credit option ("Option 3"): 49.153 prices the credit (the maintenance and operations tax revenue above the 48.257 level, computed on final tax collections, not counting tax increment payments); 49.154 sets payment dates and 49.154(b) says where receipts go; 49.156 requires a majority vote once, after which the board has continuing authority; 49.157 credits the district's appraisal-district costs; 49.158 limits who gets the 49.154 and 49.157 provisions. Subsections 49.154(a-2) to (a-5) expire September 1, 2026.

**Tex. Educ. Code s. 49.151**

> Sec. 49.151. AGREEMENT. A school district with a local revenue level in excess of entitlement may execute an agreement with the commissioner to purchase attendance credit in an amount sufficient, in combination with any other actions taken under this chapter, to reduce the district's local revenue level to a level that is equal to or less than the level established under Section 48.257.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.091 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.053, eff. September 1, 2019.

**Tex. Educ. Code s. 49.152**

> Sec. 49.152. CREDIT. The amount of credit purchased decreases the dollar amount of a district's local revenue level for purposes of determining whether the district exceeds the level established under Section 48.257.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.092 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.053, eff. September 1, 2019.

**Tex. Educ. Code s. 49.153**

> Sec. 49.153. COST. (a) The total cost of credit is the amount of the district's maintenance and operations tax revenue that exceeds the level established under Section 48.257.
> (b) For purposes of this section, a school district's maintenance and operations tax revenue does not include any amounts paid into a tax increment fund under Chapter 311, Tax Code.
> (c) The cost of attendance credit for a school district is computed using the final tax collections of the district.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1997, 75th Leg., ch. 592, Sec. 1.02, eff. Sept. 1, 1997; Acts 1997, 75th Leg., ch. 1071, Sec. 9, eff. Sept. 1, 1997; Acts 1999, 76th Leg., ch. 396, Sec. 1.06, eff. Sept. 1, 1999.
> Amended by: 
> Acts 2006, 79th Leg., 3rd C.S., Ch. 5 (H.B. 1), Sec. 1.02, eff. May 31, 2006.
> Acts 2009, 81st Leg., R.S., Ch. 1328 (H.B. 3646), Sec. 45, eff. September 1, 2009.
> Acts 2015, 84th Leg., R.S., Ch. 448 (H.B. 7), Sec. 4, eff. September 1, 2015.
> Transferred, redesignated and amended from Education Code, Section 41.093 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.053, eff. September 1, 2019.
>
> For expiration of Subsections (a-2) and (a-3), see Subsection (a-3).
>
> For expiration of Subsections (a-4) and (a-5), see Subsection (a-5).

**Tex. Educ. Code s. 49.154**

> Sec. 49.154. PAYMENT. (a) A school district shall pay for credit purchased:
> (1) in equal monthly payments as determined by the commissioner beginning February 15 and ending August 15 of the school year for which the agreement is in effect; or
> (2) in one payment for the total amount required to be paid by the district not later than August 15 of the school year for which the agreement is in effect.
> (a-1) If a school district elects to pay for credit purchased in the manner provided by Subsection (a)(2), the district must notify the commissioner not later than February 15 of the school year for which the agreement is in effect. 
> (a-2) Notwithstanding Subsections (a) and (a-1), a district that receives approval of a request under Section 49.0043 shall pay for credit purchased:
> (1) in equal monthly payments as determined by the commissioner beginning March 15, 2026, and ending August 15, 2026; or
> (2) in the manner provided by Subsection (a)(2), provided that the district notifies the commissioner of the district's election to pay in that manner not later than March 15, 2026.
> (a-3) Subsection (a-2) and this subsection expire September 1, 2026.
> (a-4) Notwithstanding Subsections (a) and (a-1), a district that receives approval of a request under Section 49.0044 shall pay for credit purchased:
> (1) in equal monthly payments as determined by the commissioner beginning March 15, 2026, and ending August 15, 2026; or
> (2) in the manner provided by Subsection (a)(2), provided that the district notifies the commissioner of the district's election to pay in that manner not later than March 15, 2026.
> (a-5) Subsection (a-4) and this subsection expire September 1, 2026.
> (b) Receipts shall be deposited in the state treasury and may be used only for foundation school program purposes.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Amended by: 
> Acts 2015, 84th Leg., R.S., Ch. 465 (S.B. 1), Sec. 14, eff. June 15, 2015.
> Transferred, redesignated and amended from Education Code, Section 41.094 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.053, eff. September 1, 2019.
> Amended by: 
> Acts 2023, 88th Leg., 2nd C.S., Ch. 1 (S.B. 2), Sec. 3.12, eff. July 22, 2023.
> Acts 2025, 89th Leg., R.S., Ch. 338 (S.B. 4), Sec. 2.07, eff. June 16, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 340 (S.B. 23), Sec. 2.05, eff. June 16, 2025.

**Tex. Educ. Code s. 49.155**

> Sec. 49.155. DURATION. An agreement under this section is valid for one school year and, subject to Section 49.156, may be renewed annually.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.095 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.053, eff. September 1, 2019.

**Tex. Educ. Code s. 49.156**

> Sec. 49.156. VOTER APPROVAL. (a) After first executing an agreement under this section, the board of trustees shall order and conduct an election, in the manner provided by Sections 13.003(d)-(g), to obtain voter approval of the agreement.
> (b) The ballot shall be printed to permit voting for or against the proposition: "Authorizing the board of trustees of ________ School District to purchase attendance credit from the state with local tax revenues."
> (c) The proposition is approved if the proposition receives a favorable vote of a majority of the votes cast. If the proposition is approved, the agreement executed by the board is ratified, and the board has continuing authority to execute agreements under this subchapter on behalf of the district without further voter approval.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 41.096 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.053, eff. September 1, 2019.

**Tex. Educ. Code s. 49.157**

> Sec. 49.157. CREDIT FOR APPRAISAL COSTS. The total amount required under Section 49.153 for a district to purchase attendance credit under this subchapter for any school year is reduced by an amount equal to the product of the district's total costs under Section 6.06, Tax Code, for the appraisal district or districts in which it participates multiplied by a percentage that is computed by dividing the total amount required under Section 49.153 by the total amount of taxes imposed in the district for that year less any amounts paid into a tax increment fund under Chapter 311, Tax Code.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1997, 75th Leg., ch. 1071, Sec. 10, eff. Sept. 1, 1997.
> Amended by: 
> Acts 2007, 80th Leg., R.S., Ch. 648 (H.B. 1010), Sec. 3, eff. January 1, 2008.
> Transferred, redesignated and amended from Education Code, Section 41.097 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.053, eff. September 1, 2019.

**Tex. Educ. Code s. 49.158**

> Sec. 49.158. LIMITATION. (a) Sections 49.154 and 49.157 apply only to a district that:
> (1) executes an agreement to purchase attendance credit necessary to reduce the district's local revenue level to the level established under Section 48.257;
> (2) executes an agreement to purchase attendance credit and an agreement under Subchapter E to contract for the education of nonresident students who transfer to and are educated in the district but who are not charged tuition; or
> (3) executes an agreement under Subchapter E to contract for the education of nonresident students:
> (A) to an extent that does not provide more than 10 percent of the reduction in local revenue required for the district to achieve a local revenue level that is equal to or less than the level established under Section 48.257; and
> (B) under which all revenue paid by the district to other districts, in excess of the reduction in state aid that results from counting the weighted average daily attendance of the students served in the contracting district, is required to be used for funding a consortium of at least three districts in a county with a population of less than 40,000 that is formed to support a technology initiative.
> (b) A district that executes an agreement under Subsection (a)(3) must pay full market value for any good or service the district obtains through the consortium.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1997, 75th Leg., ch. 1071, Sec. 11, eff. Sept. 1, 1997.
> Transferred, redesignated and amended from Education Code, Section 41.099 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.053, eff. September 1, 2019.

### 2.4 Education Code ch. 49, Subchapter E (education of nonresident students) and Subchapter F (tax base consolidation): ss. 49.201 to 49.205, 49.251 to 49.254, 49.260

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.49.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.49.htm (accessed 2026-12-18)
- Pinpoint: Sections 49.201 to 49.205; 49.251 to 49.254; 49.260
- Note: Options 4 and 5 in 49.002.

**Tex. Educ. Code s. 49.201**

> Sec. 49.201. AGREEMENT. The board of trustees of a district with a local revenue level in excess of entitlement may execute an agreement to educate the students of another district in a number that, when the weighted average daily attendance of the students served is added to the weighted average daily attendance of the contracting district, is sufficient, in combination with any other actions taken under this chapter, to reduce the district's local revenue level to a level that is equal to or less than the level established under Section 48.257. The agreement is not effective unless the commissioner certifies that the transfer of weighted average daily attendance will not result in any of the contracting districts' local revenue level being greater than the level established under Section 48.257 and that the agreement requires an expenditure per student in weighted average daily attendance that is at least equal to the amount per student in weighted average daily attendance required under Section 49.153.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Amended by: 
> Acts 2009, 81st Leg., R.S., Ch. 1328 (H.B. 3646), Sec. 46, eff. September 1, 2009.
> Transferred, redesignated and amended from Education Code, Section 41.121 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.055, eff. September 1, 2019.

**Tex. Educ. Code s. 49.202**

> Sec. 49.202. VOTER APPROVAL. (a) After first executing an agreement under this subchapter other than an agreement under Section 49.205, the board of trustees of the district that will be educating nonresident students shall order and conduct an election, in the manner provided by Sections 13.003(d)-(g), to obtain voter approval of the agreement.
> (b) The ballot shall be printed to permit voting for or against the proposition: "Authorizing the board of trustees of ________ School District to educate students of other school districts with local tax revenues."
> (c) The proposition is approved if the proposition receives a favorable vote of a majority of the votes cast. If the proposition is approved, the agreement executed by the board is ratified, and the board has continuing authority to execute agreements under this subchapter on behalf of the district without further voter approval.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 2003, 78th Leg., ch. 61, Sec. 5, eff. Sept. 1, 2003.
> Transferred, redesignated and amended from Education Code, Section 41.122 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.055, eff. September 1, 2019.

**Tex. Educ. Code s. 49.203**

> Sec. 49.203. WADA COUNT. For purposes of Chapter 48, students served under an agreement under this subchapter are counted only in the weighted average daily attendance of the district providing the services, except that students served under an agreement authorized by Section 49.205 are counted in a manner determined by the commissioner.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 2003, 78th Leg., ch. 61, Sec. 6, eff. Sept. 1, 2003.
> Transferred, redesignated and amended from Education Code, Section 41.123 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.055, eff. September 1, 2019.

**Tex. Educ. Code s. 49.204**

> Sec. 49.204. TRANSFERS. (a) The board of trustees of a school district with a local revenue level in excess of entitlement may reduce the district's local revenue level by serving nonresident students who transfer to the district and are educated by the district but who are not charged tuition. A district that exercises the option under this subsection is not required to execute an agreement with the school district in which a transferring student resides and must certify to the commissioner that the district has not charged or received tuition for the transferring students.
> (b) A school district that receives tuition for a student from a school district with a local revenue level in excess of entitlement may not claim attendance for that student for purposes of Chapters 46 and 48 and the instructional materials and technology allotment under Section 31.0211.
>
> Reenacted, transferred, redesignated and amended by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.056, eff. September 1, 2019.

**Tex. Educ. Code s. 49.205**

> Sec. 49.205. CAREER AND TECHNOLOGY EDUCATION PROGRAMS. (a) The board of trustees of a school district with a local revenue level in excess of entitlement may reduce the district's local revenue level by executing an agreement to provide students of one or more other districts with career and technology education through a program designated as an area program for career and technology education.
> (b) The agreement is not effective unless the commissioner certifies that:
> (1) implementation of the agreement will not result in any of the affected districts' local revenue level being greater than the level established under Section 48.257; and
> (2) the agreement requires the district with a local revenue level in excess of entitlement to make expenditures benefiting students from other districts in an amount at least equal to the amount that would be required for the district to purchase attendance credit under Subchapter D necessary, in combination with any other actions taken under this chapter other than an action under this section, to reduce the district's local revenue level to a level that is equal to or less than the level established under Section 48.257.
>
> Added by Acts 2003, 78th Leg., ch. 61, Sec. 7, eff. Sept. 1, 2003.
> Transferred, redesignated and amended from Education Code, Section 41.125 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.057, eff. September 1, 2019.

**Tex. Educ. Code s. 49.251**

> Sec. 49.251. AGREEMENT. The board of trustees of two or more school districts may execute an agreement to conduct an election on the creation of a consolidated taxing district for the maintenance and operation of the component school districts. The agreement is subject to approval by the commissioner. The agreement is not effective unless the commissioner certifies that the consolidated taxing district will have a local revenue level equal to or less than the level established under Section 48.257 after all actions taken under this chapter.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter F, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.058, eff. September 1, 2019.

**Tex. Educ. Code s. 49.253**

> Sec. 49.253. PROPOSITION. (a) The ballot shall be printed to permit voting for or against the proposition: "Creation of a consolidated taxing district composed of the territory of _________________________ school districts, and authorizing the levy, assessment, and collection of annual ad valorem taxes for the maintenance of the public free schools within that taxing district at a rate not to exceed $_________ on the $100 valuation of taxable property."
> (b) The rate to be included in the proposition shall be provided by the agreement among the districts but may not exceed the maximum rate provided by law for independent school districts.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter F, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.058, eff. September 1, 2019.

**Tex. Educ. Code s. 49.254**

> Sec. 49.254. APPROVAL. The proposition is approved only if the proposition receives a favorable vote of the majority of the votes cast within each participating school district.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter F, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.058, eff. September 1, 2019.

### 2.5 Education Code ch. 49, Subchapters G and H (detachment and annexation by the commissioner; consolidation by the commissioner): ss. 49.301, 49.303, 49.305 to 49.308, 49.313, 49.351, 49.352

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.49.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.49.htm (accessed 2026-12-18)
- Pinpoint: Sections 49.301, 49.303, 49.305, 49.306(a) to (d), 49.307, 49.308, 49.313, 49.351, 49.352
- Note: What happens if a district does not act: the commissioner detaches property (only mineral property, utility real property, and industrial or commercial real property, in descending order of taxable value), annexes it to eligible districts, and, if that cannot reduce the revenue enough, consolidates districts. The order date is November 8 (49.308(a)).

**Tex. Educ. Code s. 49.303**

> Sec. 49.303. PROPERTY SUBJECT TO DETACHMENT AND ANNEXATION. (a) Only the following property may be detached and annexed under this subchapter:
> (1) a mineral property;
> (2) real property used in the operation of a public utility, including a pipeline, pipeline gathering system, or railroad or other rail system; and
> (3) real property used primarily for industrial or other commercial purposes, other than property used primarily for agriculture or for residential purposes.
> (b) If a final judgment of a court determines that a mineral interest may not be annexed and detached as provided by this subchapter without an attendant annexation and detachment of the surface estate or any other interest in the same land, the detachment and annexation of a mineral interest under this subchapter includes the surface estate and each other interest in the land covered by the mineral interest.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter G, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.059, eff. September 1, 2019.

**Tex. Educ. Code s. 49.305**

> Sec. 49.305. DETACHMENT OF PROPERTY. (a) The commissioner shall detach property under this section from each school district from which the commissioner is required under Section 49.004 to detach property under this subchapter.
> (b) The commissioner shall detach from each school district covered by Subsection (a) one or more whole parcels or items of property in descending order of the taxable value of each parcel or item, beginning with the parcel or item having the greatest taxable value, until the school district's local revenue level is equal to or less than the level established under Section 48.257, except as otherwise provided by Subsection (c).
> (c) If the detachment of whole parcels or items of property as provided by Subsection (a) would result in a district's local revenue level that is less than the level established under Section 48.257 by more than the product of $10,000 multiplied by weighted average daily attendance, the commissioner may not detach the last parcel or item of property and shall detach the next one or more parcels or items of property in descending order of taxable value that would result in the school district having a local revenue level that is equal to or less than the level established under Section 48.257 by not more than the product of $10,000 multiplied by weighted average daily attendance.
> (d) Notwithstanding Subsections (a), (b), and (c), the commissioner may detach only a portion of a parcel or item of property if:
> (1) it is not possible under this subchapter to reduce the district's local revenue level to a level that is equal to or less than the level established under Section 48.257 unless some or all of the parcel or item of property is detached and the detachment of the whole parcel or item would result in the district from which it is detached having a local revenue level that is less than the level established under Section 48.257 by more than the product of $10,000 multiplied by weighted average daily attendance; or
> (2) the commissioner determines that a partial detachment of that parcel or item of property is preferable to the detachment of one or more other parcels or items having a lower taxable value in order to minimize the number of parcels or items of property to be detached consistent with the purposes of this chapter.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter G, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.059, eff. September 1, 2019.

**Tex. Educ. Code s. 49.307**

> Sec. 49.307. LIMITATIONS ON DETACHMENT AND ANNEXATION. The commissioner may detach and annex property under this subchapter only if:
> (1) the property is not exempt from ad valorem taxation under Section 11.20 or 11.21, Tax Code; and
> (2) the property does not contain a building or structure owned by the United States, this state, or a political subdivision of this state that is exempt from ad valorem taxation under law.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter G, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.059, eff. September 1, 2019.

**Tex. Educ. Code s. 49.308**

> Sec. 49.308. ORDERS AND NOTICE. (a) The commissioner shall order any detachments and annexations of property under this subchapter not later than November 8 of each year.
> (a-1) Notwithstanding Subsection (a), for the 2025-2026 school year, the commissioner shall order any detachments and annexations of property under this subchapter as soon as practicable after the canvass of the votes on the constitutional amendment proposed by S.J.R. 2, 89th Legislature, Regular Session, 2025. This subsection expires September 1, 2026.
> (a-2) Notwithstanding Subsection (a), for the 2025-2026 school year, the commissioner shall order any detachments and annexations of property under this subchapter as soon as practicable after the canvass of the votes on the constitutional amendment proposed by S.J.R. 85, 89th Legislature, Regular Session, 2025. This subsection expires September 1, 2026.
> (b) As soon as practicable after issuing the order under Subsection (a), the commissioner shall notify each affected school district and the appraisal district in which the affected property is located of the determination.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Amended by: 
> Acts 2015, 84th Leg., R.S., Ch. 465 (S.B. 1), Sec. 16, eff. June 15, 2015.
> Transferred, redesignated and amended from Education Code, Subchapter G, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.059, eff. September 1, 2019.
> Amended by: 
> Acts 2023, 88th Leg., 2nd C.S., Ch. 1 (S.B. 2), Sec. 3.13, eff. July 22, 2023.
> Acts 2025, 89th Leg., R.S., Ch. 338 (S.B. 4), Sec. 2.08, eff. June 16, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 340 (S.B. 23), Sec. 2.06, eff. June 16, 2025.

**Tex. Educ. Code s. 49.313**

> Sec. 49.313. DETERMINATION BY COMMISSIONER FINAL. A decision or determination of the commissioner under this subchapter is final and not appealable.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter G, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.059, eff. September 1, 2019.

**Tex. Educ. Code s. 49.351**

> Sec. 49.351. COMMISSIONER ORDER. If the commissioner is required under Section 49.004 to order the consolidation of districts, the consolidation is governed by this subchapter. The commissioner's order shall be effective on a date determined by the commissioner, but not later than the earliest practicable date after November 8.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter H, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.060, eff. September 1, 2019.

**Tex. Educ. Code s. 49.352**

> Sec. 49.352. SELECTION CRITERIA. (a) In selecting the districts to be consolidated with a district that has taxable values of property in an amount that exceeds the local revenue level established under Section 48.257, the commissioner shall select one or more districts that, when consolidated, will result in a consolidated district with a local revenue level equal to or less than the level established under Section 48.257. In achieving that result, the commissioner shall give priority to school districts in the following order:
> (1) first, to the contiguous district that has the lowest local revenue level and is located in the same county;
> (2) second, to the district that has the lowest local revenue level and is located in the same county;
> (3) third, to a contiguous district with a local revenue level below the level established under Section 48.257 that has requested the commissioner that it be considered in a consolidation plan;
> (4) fourth, to include as few districts as possible that have the lowest local revenue levels below the level established under Section 48.257 within the consolidation order that have not requested the commissioner to be included;
> (5) fifth, to the district that has the lowest local revenue level and is located in the same regional education service center area; and
> (6) sixth, to a district that has a tax rate similar to that of the district that has a local revenue level greater than the level established under Section 48.257.
> (b) The commissioner may not select a district that has been created as a result of consolidation by agreement under Subchapter B to be consolidated under this subchapter with a district that has a local revenue level greater than the level established under Section 48.257.
> (c) In applying the selection criteria specified by Subsection (a), if more than two districts are to be consolidated, the commissioner shall select the third and each subsequent district to be consolidated by treating the district that has a local revenue level greater than the level established under Section 48.257 and the district or districts previously selected for consolidation as one district.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Subchapter H, Chapter 41 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.060, eff. September 1, 2019.

**Tex. Educ. Code s. 49.306(a) and (d)**

> Sec. 49.306. ANNEXATION OF PROPERTY. (a) The commissioner shall annex property detached under Section 49.305 to school districts eligible for annexation in accordance with this section. A school district is eligible for annexation of property to it under this subchapter only if, before any detachments or annexations are made in a year, the district's taxable value of property does not exceed the value necessary to generate maintenance and operations tax revenue in the amount equal to the district's entitlement under Section 48.202(a-1)(2).
>
> (d) The commissioner shall annex the parcels or items of property detached from a school district to other school districts that are eligible for annexation of property in descending order of the taxable value of each parcel or item according to the following priorities:
> (1) first, to the eligible school districts assigned to the same county as the school district from which the property is detached whose total adopted tax rate for the preceding tax year does not exceed by more than $0.15 the total tax rate adopted for that year by the school district from which the property is detached;
> (2) second, to the eligible school districts served by the same regional education service center as the district from which the property is detached whose total adopted tax rate for the preceding tax year does not exceed by more than $0.10 the total tax rate adopted for that year by the school district from which the property is detached; and
> (3) third, to other eligible school districts whose total adopted tax rate for the preceding tax year does not exceed by more than $0.05 the total tax rate adopted for that year by the school district from which the property is detached.

---

## 3. How "local revenue level in excess of entitlement" is calculated: Education Code ch. 48, Subchapter F

### 3.1 Education Code ss. 48.257, 48.256, 48.266, 48.2561 (the calculation, the local share, the distribution)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Sections 48.256, 48.257, 48.266 (a) to (d), 48.2561
- Note: Section 48.257 is the center of the mechanism: a district's tier one local share (48.256: tier one M&O tax rate times taxable value) may not exceed its tier one entitlement (48.266(a)(1)) less its available school fund distribution; and the tier two local share on the copper-penny effort may not exceed the amount in 48.202(a-1)(2). 48.257(c) lets state aid offset the reduction ("netting"). 48.257(d) lets a district keep its golden-penny (first eight cents) tier two local share. 48.257(b) and (b-1) adjust the reduction where tax collections are below entitlement. 48.2561(b), the $55 guaranteed yield increment adjustment, expires September 1, 2027.

**Tex. Educ. Code s. 48.257**

> Sec. 48.257. LOCAL REVENUE LEVEL IN EXCESS OF ENTITLEMENT. (a) Subject to Subsection (b), if a school district's tier one local share under Section 48.256 exceeds the district's entitlement under Section 48.266(a)(1) less the district's distribution from the state available school fund, the district must reduce the district's tier one revenue level in accordance with Chapter 49 to a level not to exceed the district's entitlement under Section 48.266(a)(1) less the district's distribution from the state available school fund.
> (b) This subsection applies only to a school district to which Subsection (a) applies. If a district's maintenance and operations tax collections from the tax rate described by Section 45.0032(a) for the current tax year minus the required reduction in a district's tier one revenue level under Subsection (a) results in an amount that is less than the amount of the district's entitlement under Section 48.266(a)(1) less the district's distribution from the state available school fund, the agency shall adjust the amount of the reduction required in the district's tier one revenue level under Subsection (a) up to the amount of local funds necessary for the district's entitlement under Section 48.266(a)(1) less the district's distribution from the state available school fund.
> (b-1) If for any school year a school district receives an adjustment under Subsection (b) and, after that adjustment, is no longer subject to Subsection (a), the district is entitled to additional state aid for that school year in an amount equal to the lesser of:
> (1) the difference, if the difference is greater than zero, between:
> (A) the amount to which the district is entitled under Subchapters B, C, and D less the district's distribution from the available school fund for that school year; and
> (B) the district's tier one maintenance and operations tax collections for that school year; or
> (2) the district's allotment under Section 48.158 for that school year.
> (c) For purposes of Subsection (a), state aid to which a district is entitled under this chapter that is not described by Section 48.266(a)(3) may offset the amount by which a district must reduce the district's revenue level under this section. Any amount of state aid used as an offset under this subsection shall reduce the amount of state aid to which the district is entitled.
> (d) Except as provided by Subsection (e), a school district is entitled to retain the total amount of the district's tier two local share described by Section 48.266(a)(5)(A).
> (e) In any school year for which the amount of state funds appropriated specifically excludes the amount necessary to provide the dollar amount guaranteed level of state and local funds per weighted student per cent of tax effort under Section 48.202(a-1)(1), a district may only retain the amount of the district's tier two local share described by Section 48.266(a)(5)(A) equal to the amount of revenue that would be generated based on the amount appropriated for the dollar amount guaranteed level of state and local funds.
> (f) If the amount of a school district's tier two local share described by Section 48.266(a)(5)(B) to which a district is entitled exceeds the amount described by Section 48.202(a-1)(2), the district must reduce the district's revenue in accordance with Chapter 49 to a level not to exceed the amount described by Section 48.202 (a-1)(2).
> (g) For a district to which Section 45.003(f) applies, revenue generated from any cents of maintenance and operations tax effort that exceeds the maximum rate permitted under Section 45.003(d) is subject to the revenue limit established under Subsection (f).
>
> Added by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.041, eff. September 1, 2019.
> Amended by: 
> Acts 2021, 87th Leg., R.S., Ch. 806 (H.B. 1525), Sec. 35, eff. September 1, 2021.
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 1.08, eff. September 1, 2025.

**Tex. Educ. Code s. 48.256**

> Sec. 48.256. LOCAL SHARE OF PROGRAM COST (TIER ONE). (a) Each school district's share of the Foundation School Program is determined by the following formula:
> LFA = TR X DPV
>
> where:
> "LFA" is the school district's local share;
> "TR" is the school district's adopted tier one maintenance and operations tax rate, as described by Section 45.0032(a) for each hundred dollars of valuation; and
> "DPV" is the taxable value of property in the school district for the current tax year determined under Subchapter M, Chapter 403, Government Code.
> (b) The commissioner shall adjust the values reported by the comptroller to reflect reductions in taxable value of property resulting from natural or economic disaster in the year in which the valuations are determined. The decision of the commissioner is final. An adjustment does not affect the local fund assignment of any other school district.
> (c) Appeals of district values shall be held pursuant to Section 403.303, Government Code.
> (d) This subsection applies to a school district in which the board of trustees entered into a written agreement with a property owner for the implementation of a limitation on taxable value under Subchapter T, Chapter 403, Government Code. For purposes of determining "DPV" under Subsection (a) for a school district to which this subsection applies, the commissioner shall exclude a portion of the market value of property not otherwise fully taxable by the district under Subchapter T, Chapter 403, Government Code. The comptroller shall provide information to the agency necessary for this subsection.
> (d-1) Subsection (d) applies to an agreement for the implementation of a limitation on appraised value under former Subchapter B or C, Chapter 313, Tax Code, that was in effect on January 1, 2023, in the same manner as that subsection applies to an agreement described by that subsection. If the agreement for the limitation on appraised value requires a revenue protection payment to the school district, the payment shall be based on the district's taxable value of property for the preceding tax year.
> (e) Subsection (d-1) does not apply to property that was the subject of an application under former Subchapter B or C, Chapter 313, Tax Code, made after May 1, 2009, that the comptroller recommended should be disapproved.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1997, 75th Leg., ch. 1071, Sec. 18, eff. Sept. 1, 1997; Acts 1999, 76th Leg., ch. 396, Sec. 3.01(a), eff. Sept. 1, 1999.
> Amended by: 
> Acts 2009, 81st Leg., R.S., Ch. 1328 (H.B. 3646), Sec. 59, eff. September 1, 2009.
> Acts 2015, 84th Leg., R.S., Ch. 448 (H.B. 7), Sec. 7, eff. September 1, 2015.
> Acts 2015, 84th Leg., R.S., Ch. 465 (S.B. 1), Sec. 19, eff. November 3, 2015.
> Transferred, redesignated and amended from Education Code, Section 42.252 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.040, eff. September 1, 2019.
> Amended by: 
> Acts 2023, 88th Leg., R.S., Ch. 377 (H.B. 5), Sec. 3, eff. January 1, 2024.

**Tex. Educ. Code s. 48.2561**

> Sec. 48.2561. GUARANTEED YIELD INCREMENT ADJUSTMENT. (a) Not later than October 1 of each even-numbered year, for the subsequent state fiscal biennium, the agency shall determine the amount of the guaranteed yield increment adjustment for each state fiscal year of the biennium. The amount of the guaranteed yield increment adjustment is the difference between:
> (1) the estimated cost to the state of maintaining the guaranteed level of state and local funds per weighted student per cent of tax effort under Section 48.202(a-1)(1) at the 96th percentile of wealth per weighted student for each year of the biennium; and
> (2) the state cost of maintaining the guaranteed level of state and local funds per weighted student per cent of tax effort at the amount provided by Section 48.202(a-1)(1).
> (b) Notwithstanding Subsection (a), the amount of the guaranteed yield increment adjustment for each state fiscal year of the state fiscal biennium beginning September 1, 2025, is $55. This subsection expires September 1, 2027.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.18, eff. September 1, 2025.

**Tex. Educ. Code s. 48.266(a) to (d)**

> Sec. 48.266. DISTRIBUTION OF FOUNDATION SCHOOL FUND. (a) For each school year the commissioner shall determine:
> (1) the amount of money to which a school district is entitled under Subchapters B, C, and D;
> (2) the amount of money to which a school district is entitled under Subchapter E;
> (3) the amount of money allocated to the district from the available school fund;
> (4) the amount of each district's tier one local share under Section 48.256; and
> (5) the amount of each district's tier two local share under Section 48.202 for:
> (A) the district's maintenance and operations tax effort described by Section 48.202(a-1)(1); and
> (B) the district's maintenance and operations tax effort described by Section 48.202(a-1)(2).
> (b) Except as provided by this subsection and subject to Subsection (b-1), the commissioner shall base the determinations under Subsection (a) on the estimates provided to the legislature under Section 48.269, or, if the General Appropriations Act provides estimates for that purpose, on the estimates provided under that Act, for each school district for each school year. The commissioner shall reduce the entitlement of each district that has a final taxable value of property for the second year of a state fiscal biennium that is higher than the estimate under Section 48.269 or the General Appropriations Act, as applicable. A reduction under this subsection may not reduce the district's entitlement below the amount to which it is entitled at its actual taxable value of property.
> (b-1) Periodically throughout the school year, the commissioner shall adjust the determinations made under Subsection (a) to reflect current school year estimates of a district's enrollment and average daily attendance, based on attendance reporting for each six-week interval.
> (c) Each school district is entitled to an amount equal to the difference for that district between the sum of Subsections (a)(1) and (a)(2) and the sum of Subsections (a)(3), (a)(4), and (a)(5).
> (d) The commissioner shall approve warrants to each school district equaling the amount of its entitlement except as provided by this section. Warrants for all money expended according to this chapter shall be approved and transmitted to treasurers or depositories of school districts in the same manner that warrants for state payments are transmitted. The total amount of the warrants issued under this section may not exceed the total amount appropriated for Foundation School Program purposes for that fiscal year.

### 3.2 Education Code ss. 48.201 to 48.203 (tier two: enrichment, guaranteed yield)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Sections 48.201, 48.202, 48.203
- Note: The statute does not use the terms "golden penny" or "copper penny"; it describes "the first eight cents" (a-1)(1) and the effort above that (a-1)(2). The LBB Fiscal Size-Up (9.1) uses the terms and prints the yields ($129.52 and $49.72).

**Tex. Educ. Code s. 48.201**

> Sec. 48.201. PURPOSE. The purpose of the tier two component of the Foundation School Program is to provide each school district with the opportunity to provide the basic program and to supplement that program at a level of its own choice. An allotment under this subchapter may be used for any legal purpose other than:
> (1) capital outlay or debt service; or
> (2) a purpose prohibited by Section 45.105(c-1) or another provision of this code.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1999, 76th Leg., ch. 396, Sec. 1.20, eff. Sept. 1, 1999.
> Transferred, redesignated and amended from Education Code, Section 42.301 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.038, eff. September 1, 2019.
> Amended by: 
> Acts 2021, 87th Leg., R.S., Ch. 1046 (S.B. 1365), Sec. 3.03, eff. September 1, 2021.

**Tex. Educ. Code s. 48.202**

> Sec. 48.202. TIER TWO ALLOTMENT. (a) Each school district is guaranteed a specified amount per weighted student in state and local funds for each cent of tax effort over that required for the district's local fund assignment up to the maximum level specified in this subchapter. The amount of state support, subject only to the maximum amount under Section 48.203, is determined by the formula:
> GYA = (GL X WADA X DTR X 100) - LR
>
> where:
> "GYA" is the guaranteed yield amount of state funds to be allocated to the district;
> "GL" is the dollar amount guaranteed level of state and local funds per weighted student per cent of tax effort, which is an amount described by Subsection (a-1) or a greater amount for any year provided by appropriation;
> "WADA" is the number of students in weighted average daily attendance, which is calculated by dividing the sum of the school district's allotments under Subchapters B and C by the basic allotment for the applicable year;
> "DTR" is the district enrichment tax rate of the school district, which is determined by subtracting the amounts specified by Subsection (b) from the total amount of maintenance and operations taxes collected by the school district for the applicable school year and dividing the difference by the quotient of the district's taxable value of property as determined under Subchapter M, Chapter 403, Government Code, or, if applicable, under Section 48.258 or by the quotient of the value of "DPV" as determined under Section 48.256(d) if that subsection applies to the district, divided by 100; and
> "LR" is the local revenue, which is determined by multiplying "DTR" by the quotient of the district's taxable value of property as determined under Subchapter M, Chapter 403, Government Code, or, if applicable, under Section 48.258 or by the quotient of the value of "DPV" as determined under Section 48.256(d) if that subsection applies to the district, divided by 100.
> (a-1) For purposes of Subsection (a), the dollar amount guaranteed level of state and local funds per weighted student per cent of tax effort ("GL") for a school district is:
> (1) the amount that results from multiplying the maximum amount of the basic allotment provided under Section 48.051 for the applicable school year by 0.02084, for the first eight cents by which the district's maintenance and operations tax rate exceeds the district's tier one tax rate; and
> (2) the amount that results from multiplying the maximum amount of the basic allotment provided under Section 48.051 for the applicable school year by 0.008, for the district's maintenance and operations tax effort that exceeds the amount of tax effort described by Subdivision (1).
> (a-2) The limitation on district enrichment tax rate ("DTR") under Section 48.203 does not apply to the district's maintenance and operations tax effort described by Subsection (a-1)(1).
> (b) In computing the district enrichment tax rate of a school district, the total amount of maintenance and operations taxes collected by the school district does not include the amount of:
> (1) the district's local fund assignment under Section 48.256; or
> (2) taxes paid into a tax increment fund under Chapter 311, Tax Code.
> (c) For purposes of this section, school district taxes for which credit is granted under Section 31.035, 31.036, or 31.037, Tax Code, are considered taxes collected by the school district as if the taxes were paid when the credit for the taxes was granted.
> (d) For purposes of this section, the total amount of maintenance and operations taxes collected for an applicable school year by a school district with alternate tax dates, as authorized by Section 26.135, Tax Code, is the amount of taxes collected on or after January 1 of the year in which the school year begins and not later than December 31 of the same year.
> (e) For purposes of this section, school district taxes for which credit is granted under former Subchapter D, Chapter 313, Tax Code, are considered taxes collected by the school district as if the taxes were paid when the credit for the taxes was granted.
> (e-1) For purposes of this section, the total amount of maintenance and operations taxes collected by a school district includes the amount of taxes refunded under Section 26.1115(c), Tax Code.
> (e-2) For purposes of this section, the total amount of maintenance and operations taxes collected by a school district not required to reduce its local revenue level under Section 48.257 includes the amount of tax revenue received from a county-wide equalization tax.
> (f) Repealed by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.24(2), eff. September 1, 2025.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1997, 75th Leg., ch. 1071, Sec. 21, eff. Sept. 1, 1997; Acts 1999, 76th Leg., ch. 637, Sec. 3, eff. Aug. 30, 1999; Acts 1999, 76th Leg., ch. 396, Sec. 1.20, eff. Sept. 1, 1999; Acts 2001, 77th Leg., ch. 320, Sec. 1, eff. Sept. 1, 2001; Acts 2001, 77th Leg., ch. 1187, Sec. 2.09, eff. Sept. 1, 2001; Acts 2001, 77th Leg., ch. 1187, Sec. 2.10, eff. Sept. 1, 2002; Acts 2001, 77th Leg., ch. 1505, Sec. 8, eff. Jan. 1, 2002; Acts 2003, 78th Leg., ch. 1275, Sec. 2(21), eff. Sept. 1, 2003.
> Amended by: 
> Acts 2006, 79th Leg., 3rd C.S., Ch. 5 (H.B. 1), Sec. 1.08, eff. May 31, 2006.
> Acts 2007, 80th Leg., R.S., Ch. 19 (H.B. 5), Sec. 3, eff. May 12, 2007.
> Acts 2007, 80th Leg., R.S., Ch. 1191 (H.B. 828), Sec. 2, eff. September 1, 2010.
> Acts 2009, 81st Leg., R.S., Ch. 1328 (H.B. 3646), Sec. 63, eff. September 1, 2009.
> Acts 2009, 81st Leg., R.S., Ch. 1328 (H.B. 3646), Sec. 105(c), eff. September 1, 2009.
> Acts 2011, 82nd Leg., 1st C.S., Ch. 4 (S.B. 1), Sec. 57.26, eff. September 28, 2011.
> Acts 2011, 82nd Leg., 1st C.S., Ch. 4 (S.B. 1), Sec. 61.08, eff. September 28, 2011.
> Acts 2013, 83rd Leg., R.S., Ch. 1304 (H.B. 3390), Sec. 21, eff. January 1, 2014.
> Acts 2015, 84th Leg., R.S., Ch. 448 (H.B. 7), Sec. 9, eff. September 1, 2015.
> Acts 2015, 84th Leg., R.S., Ch. 465 (S.B. 1), Sec. 20, eff. November 3, 2015.
> Transferred, redesignated and amended from Education Code, Section 42.302 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.038, eff. September 1, 2019.
> Amended by: 
> Acts 2021, 87th Leg., R.S., Ch. 884 (S.B. 1438), Sec. 2, eff. June 16, 2021.
> Acts 2021, 87th Leg., 2nd C.S., Ch. 12 (S.B. 8), Sec. 6, eff. January 1, 2022.
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.17, eff. September 1, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.24(2), eff. September 1, 2025.

**Tex. Educ. Code s. 48.203**

> Sec. 48.203. LIMITATION ON ENRICHMENT TAX RATE. The district enrichment tax rate ("DTR") under Section 48.202 may not exceed the amount per $100 of valuation by which the maximum rate permitted under Section 45.003 exceeds the rate used to determine the district's local share under Section 48.256, or a greater amount for any year provided by appropriation.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1997, 75th Leg., ch. 1071, Sec. 21, eff. Sept. 1, 1997; Acts 1999, 76th Leg., ch. 396, Sec. 1.20, eff. Sept. 1, 1999.
> Amended by: 
> Acts 2006, 79th Leg., 3rd C.S., Ch. 5 (H.B. 1), Sec. 1.09, eff. May 31, 2006.
> Acts 2009, 81st Leg., R.S., Ch. 1328 (H.B. 3646), Sec. 64, eff. September 1, 2009.
> Transferred, redesignated and amended from Education Code, Section 42.303 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.038, eff. September 1, 2019.

### 3.3 Education Code s. 48.251 (cost of the Foundation School Program and how it is financed)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Section 48.251(a) to (c)
- Note: The definition of the program's cost and the three sources that finance it.

**Tex. Educ. Code s. 48.251(a) to (c)**

> Sec. 48.251. FINANCING; GENERAL RULE. (a) The cost of the Foundation School Program for a school district is the total sum of:
> (1) the sum of the tier one allotments and other funding as follows:
> (A) the basic allotment under Subchapter B;
> (B) the student-based allotments under Subchapter C; and
> (C) the additional funding under Subchapter D; and
> (2) the tier two allotment under Subchapter E.
> (b) The sum of the Foundation School Program maintenance and operations costs for all accredited school districts in this state constitutes the total maintenance and operations cost of the Foundation School Program.
> (c) The program shall be financed by:
> (1) state available school funds distributed in accordance with the law;
> (2) ad valorem tax revenue generated by local school district effort; and
> (3) state funds appropriated for the purposes of public school education and allocated to each district in an amount sufficient to finance the cost of each district's Foundation School Program not covered by other funds specified in this subsection.

---

## 4. The Foundation School Program: policy, basic allotment and the allotments (Education Code ch. 48)

### 4.1 Education Code ss. 48.001 and 48.002 (state policy; purposes of the Foundation School Program)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Sections 48.001, 48.002
- Note: The history lines say 48.001 was "Added by Acts 1995, 74th Leg., ch. 260, Sec. 1" and transferred from Education Code s. 42.001 by H.B. 3 (2019). Ch. 260 (1995) is the act that recodified the Education Code; this is the best available enacting-law statement in the code itself. The history line for 48.002 shows a 2009 amendment (H.B. 3, 81st Leg.).

**Tex. Educ. Code s. 48.001**

> Sec. 48.001. STATE POLICY. (a) It is the policy of this state that the provision of public education is a state responsibility and that a thorough and efficient system be provided and substantially financed through state revenue sources so that each student enrolled in the public school system shall have access to programs and services that are appropriate to the student's educational needs and that are substantially equal to those available to any similar student, notwithstanding varying local economic factors.
> (b) The public school finance system of this state shall adhere to a standard of neutrality that provides for substantially equal access to similar revenue per student at similar tax effort, considering all state and local tax revenues of districts after acknowledging all legitimate student and district cost differences.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 42.001 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.013, eff. September 1, 2019.

**Tex. Educ. Code s. 48.002**

> Sec. 48.002. PURPOSES OF FOUNDATION SCHOOL PROGRAM. (a) The purposes of the Foundation School Program set forth in this chapter are to guarantee that each school district in the state has:
> (1) adequate resources to provide each eligible student a basic instructional program and facilities suitable to the student's educational needs; and
> (2) access to a substantially equalized program of financing in excess of basic costs for certain services, as provided by this chapter.
> (b) The Foundation School Program consists of:
> (1) two tiers that in combination provide for:
> (A) sufficient financing for all school districts to provide a basic program of education that is rated acceptable or higher under Section 39.054 and meets other applicable legal standards; and
> (B) substantially equal access to funds to provide an enriched program; and
> (2) a facilities component as provided by Chapter 46.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 1999, 76th Leg., ch. 396, Sec. 1.09, eff. Sept. 1, 1999.
> Amended by: 
> Acts 2009, 81st Leg., R.S., Ch. 895 (H.B. 3), Sec. 60, eff. June 19, 2009.
> Transferred, redesignated and amended from Education Code, Section 42.002 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.013, eff. September 1, 2019.

### 4.2 Education Code s. 48.051 (basic allotment) and s. 48.052 (sparsity adjustment)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Section 48.051 (all subsections and the history lines); 48.052(a)
- Note: The statutory basic allotment is $6,160 plus the guaranteed yield increment adjustment (GYIA). 48.2561(b) sets GYIA at $55 for each year of the biennium beginning September 1, 2025; the LBB Fiscal Size-Up (9.1) says the Basic Allotment is $6,215 for 2026-27. The former subsections (c) to (d), which required districts to use a share of new basic-allotment revenue for pay raises, were repealed by H.B. 2 (2025), Sec. 1.10 (history lines). The history line shows an S.B. 568 amendment effective September 1, 2026.

**Tex. Educ. Code s. 48.051**

> Sec. 48.051. BASIC ALLOTMENT. (a) For each student in average daily attendance, not including the time students spend each day in career and technology education programs or in special education programs in a setting other than a general education setting, for which an additional allotment is made under Subchapter C, a school district is entitled to an allotment equal to the lesser of the amounts that result from the following formulas:
> (1) A = $6,160 + GYIA; or
> (2) A = ($6,160 + GYIA) X TR/MCR
> where:
> "A" is the allotment to which a district is entitled;
> "GYIA" is the guaranteed yield increment adjustment determined under Section 48.2561;
> "TR" is the district's tier one maintenance and operations tax rate, as provided by Section 45.0032; and
> "MCR" is the district's maximum compressed tax rate, as determined under Section 48.2551.
> (b) A greater amount for any school year may be provided by appropriation.
> (c) Repealed by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 1.10, eff. June 20, 2025.
> (c-1) Repealed by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 1.10, eff. June 20, 2025.
> (c-2) Repealed by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 1.10, eff. June 20, 2025.
> (d) Repealed by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 1.10, eff. June 20, 2025.
>
> Transferred, redesignated and amended by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1A.005, eff. September 1, 2020.
> Amended by: 
> Acts 2021, 87th Leg., R.S., Ch. 806 (H.B. 1525), Sec. 23, eff. September 1, 2021.
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 1.10, eff. June 20, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.12, eff. September 1, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 1137 (S.B. 568), Sec. 54, eff. September 1, 2026.

**Tex. Educ. Code s. 48.052(a)**

> Sec. 48.052. SPARSITY ADJUSTMENT. (a) Notwithstanding Section 48.051, a school district that has fewer than 130 students in average daily attendance shall be provided a basic allotment on the basis of 130 students in average daily attendance if it offers a kindergarten through grade 12 program and has preceding or current year's average daily attendance of at least 90 students or is 30 miles or more by bus route from the nearest high school district. A district offering a kindergarten through grade 8 program whose preceding or current year's average daily attendance was at least 50 students or which is 30 miles or more by bus route from the nearest high school district shall be provided a basic allotment on the basis of 75 students in average daily attendance. An average daily attendance of 60 students shall be the basis of providing the basic allotment if a district offers a kindergarten through grade 6 program and has preceding or current year's average daily attendance of at least 40 students or is 30 miles or more by bus route from the nearest high school district.

### 4.3 Education Code ss. 48.101 to 48.112, 48.118, 48.122 (student-based allotments, Subchapter C)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Sections 48.101 (small and mid-sized), 48.102, 48.1021, 48.1022 (special education), 48.103 (dyslexia), 48.104 (compensatory education), 48.105 (bilingual), 48.106 (career and technology), 48.108 (early education), 48.109 (gifted and talented), 48.111 (fast growth), 48.112 (teacher incentive), 48.122 (early literacy intervention)
- Note: The special education allotment changes on September 1, 2026: 48.102 now weights by "tiers of intensity of service"; 48.1021 adds a service-group allotment; 48.1022 sets transition funding for 2026-27 (about $250 million greater than under the prior formula). These came from H.B. 2 (Secs. 4.54 to 4.56) and S.B. 568, both eff. September 1, 2026. The weights are "set by the legislature in the General Appropriations Act", so the statute prints no special education weights. 48.1022 expires September 1, 2028. Sections 48.101 and 48.112 are quoted only in part.

**Tex. Educ. Code s. 48.101**

> Sec. 48.101. SMALL AND MID-SIZED DISTRICT ALLOTMENT. (a) Small and mid-sized districts are entitled to an annual allotment in accordance with this section. In this section:
> (1) "AA" is the district's annual allotment per student in average daily attendance;
> (2) "ADA" is the number of students in average daily attendance for which the district is entitled to an allotment under Section 48.051, other than students in average daily attendance who do not reside in the district and are enrolled in a full-time virtual program; and
> (3) "BA" is the basic allotment determined under Section 48.051.
> (b) A school district that has fewer than 1,600 students in average daily attendance is entitled to an annual allotment for each student in average daily attendance based on the following formula:
> AA = ((1,600 - ADA) X .00046) X BA
>
> (c) A school district that offers a kindergarten through grade 12 program and has less than 5,000 students in average daily attendance is entitled to an annual allotment for each student in average daily attendance based on the formula, of the following formulas, that results in the greatest annual allotment:
> (1) the formula in Subsection (b), if the district is eligible for that formula; or
> (2) AA = ((5,000 - ADA) X .00003) X BA.
> (d) Instead of the allotment under Subsection (b) or (c)(1), a school district that has fewer than 300 students in average daily attendance and is the only school district located in and operating in a county is entitled to an annual allotment for each student in average daily attendance based on the following formula:
> AA = ((1,600 - ADA) X .0005) X BA
>
> Added by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.024, eff. September 1, 2019.
> Amended by: 
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.13, eff. September 1, 2025.

**Tex. Educ. Code s. 48.102**

> Sec. 48.102. SPECIAL EDUCATION. (a) For each student in average daily attendance in a special education program under Subchapter A, Chapter 29, a school district is entitled to an annual allotment equal to the basic allotment, or, if applicable, the sum of the basic allotment and the allotment under Section 48.101 to which the district is entitled, multiplied by a weight in an amount set by the legislature in the General Appropriations Act for the highest tier of intensity of service for which the student qualifies.
> (a-1) Notwithstanding Subsection (a), for the 2026-2027 school year, the amount of an allotment under this section shall be determined in accordance with Section 48.1022. This subsection expires September 1, 2027. 
> (b) The commissioner by rule shall define eight tiers of intensity of service for use in determining funding under this section. The commissioner must include one tier specifically addressing students receiving special education services in residential placement and one tier for students receiving only speech therapy.
> (c) In defining the tiers of intensity of service under Subsection (b), the commissioner shall consider:
> (1) the type, frequency, and nature of services provided to a student;
> (2) the required certifications, licensures, or other qualifications for personnel serving the student;
> (3) any identified or curriculum-required provider-to-student ratios for the student to receive the appropriate services; and
> (4) any equipment or technology required for the services.
> (d) At least 55 percent of the funds allocated under this section must be used in the special education program under Subchapter A, Chapter 29.
> (e) The agency shall ensure the placement of students in special education programs, including students in residential placement, in the least restrictive environment appropriate for their educational needs.
> (f) A school district that provides an extended year program required by federal law for special education students who may regress is entitled to receive funds in an amount equal to the basic allotment, or, if applicable, the sum of the basic allotment and the allotment under Section 48.101 to which the district is entitled for each student in average daily attendance, multiplied by the amount designated for the highest tier of intensity of service for which the student qualifies under this section, for each day the program is provided divided by the number of days in the minimum school year. A school district may use funds received under this section only in providing an extended year program.
> (g) From the total amount of funds appropriated for special education under this section, the commissioner shall withhold an amount specified in the General Appropriations Act, and distribute that amount to school districts for programs under Section 29.014. The program established under that section is required only in school districts in which the program is financed by funds distributed under this subsection and any other funds available for the program. After deducting the amount withheld under this subsection from the total amount appropriated for special education, the commissioner shall reduce each district's allotment proportionately and shall allocate funds to each district accordingly.
> (h) Not later than December 1 of each even-numbered year, the commissioner shall submit to the Legislative Budget Board, for purposes of the allotment under this section, proposed weights for the tiers of intensity of service for the next state fiscal biennium.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995. Amended by Acts 2003, 78th Leg., ch. 545, Sec. 1, eff. Sept. 1, 2003.
> Amended by: 
> Acts 2011, 82nd Leg., R.S., Ch. 494 (H.B. 1130), Sec. 1, eff. September 1, 2011.
> Transferred, redesignated and amended from Education Code, Section 42.151 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.025, eff. September 1, 2019.
> Amended by: 
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 4.54, eff. September 1, 2026.
> Acts 2025, 89th Leg., R.S., Ch. 1137 (S.B. 568), Sec. 55, eff. September 1, 2026.

**Tex. Educ. Code s. 48.1021**

> Sec. 48.1021. SPECIAL EDUCATION SERVICE GROUP ALLOTMENT. (a) For each student in a special education program under Subchapter A, Chapter 29, a school district is entitled to an allotment in an amount set by the legislature in the General Appropriations Act for the service group for which the student receives services.
> (a-1) Notwithstanding Subsection (a), for the 2026-2027 school year, the amount of an allotment under this section shall be determined in accordance with Section 48.1022. This subsection expires September 1, 2027.
> (b) The commissioner by rule shall establish at least four service groups for use in determining funding under this section. In establishing the groups, the commissioner must consider:
> (1) the type, frequency, and nature of services provided to a student;
> (2) the required certifications, licensures, or other qualifications for personnel serving the student;
> (3) any identified or curriculum-required provider-to-student ratios for the student to receive the appropriate services; and
> (4) any equipment or technology required for the services.
> (c) At least 55 percent of the funds allocated under this section must be used for a special education program under Subchapter A, Chapter 29.
> (d) Not later than December 1 of each even-numbered year, the commissioner shall submit to the Legislative Budget Board, for purposes of the allotment under this section, proposed amounts of funding for the service groups for the next state fiscal biennium.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 4.55, eff. September 1, 2026.
> Added by Acts 2025, 89th Leg., R.S., Ch. 1137 (S.B. 568), Sec. 56, eff. September 1, 2026.
>
> For expiration of this section, see Subsection (e).

**Tex. Educ. Code s. 48.1022**

> Sec. 48.1022. SPECIAL EDUCATION TRANSITION FUNDING. (a) For the 2026-2027 school year, the commissioner may adjust weights or amounts provided under Section 48.102 or 48.1021 as necessary to ensure compliance with requirements regarding maintenance of state financial support under 20 U.S.C. Section 1412(a)(18) and maintenance of local financial support under applicable federal law.
> (b) For the 2026-2027 school year, the commissioner shall determine the formulas through which school districts receive funding under Sections 48.102 and 48.1021. In determining the formulas, the commissioner shall ensure the estimated statewide amount provided by the sum of the allotments under Sections 48.102 and 48.1021 for the 2026-2027 school year is approximately $250 million greater than the amount that would have been provided under the allotment under Section 48.102, as that section existed on September 1, 2025, for that school year, calculating both amounts using the basic allotment in effect for the 2026-2027 school year.
> (c) Each school district and open-enrollment charter school shall report to the agency information necessary to implement this section.
> (d) The agency shall provide technical assistance to school districts and open-enrollment charter schools to ensure a successful transition in funding formulas for special education.
> (e) This section expires September 1, 2028.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 4.55, eff. September 1, 2026.
> Added by Acts 2025, 89th Leg., R.S., Ch. 1137 (S.B. 568), Sec. 56, eff. September 1, 2026.

**Tex. Educ. Code s. 48.103**

> Sec. 48.103. ALLOTMENT FOR STUDENT WITH DYSLEXIA OR RELATED DISORDER. (a) Subject to Subsection (b), for each student that a school district serves who has been identified as having dyslexia or a related disorder, the district is entitled to an annual allotment equal to the basic allotment multiplied by 0.1 or a greater amount provided by appropriation.
> (b) A school district is entitled to an allotment under Subsection (a) only for a student who:
> (1) is receiving:
> (A) instruction, services, or accommodations for dyslexia or a related disorder in accordance with an individualized education program developed for the student under Section 29.005; or
> (B) accommodations for dyslexia or a related disorder in accordance with a plan developed for the student under Section 504, Rehabilitation Act of 1973 (29 U.S.C. Section 794); or
> (2) is permitted, on the basis of having dyslexia or a related disorder, to use modifications in the classroom or accommodations in the administration of assessment instruments under Section 39.023 without a program or plan described by Subdivision (1).
> (c) A school district may receive funding for a student under each provision of this section, Section 48.102, and Section 48.1021 for which the student qualifies.
> (d) A school district may use the allotment provided for a qualifying student under this section to contract with a private provider to provide supplemental academic services to the student that are recommended under the student's program or plan described by Subsection (b). A student may not be excused from school to receive supplemental academic services provided under this subsection.
>
> Added by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.027, eff. September 1, 2019.
> Amended by: 
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 4.56, eff. September 1, 2026.
> Acts 2025, 89th Leg., R.S., Ch. 1137 (S.B. 568), Sec. 57, eff. September 1, 2026.

**Tex. Educ. Code s. 48.105**

> Sec. 48.105. BILINGUAL EDUCATION ALLOTMENT. (a) For each student in average daily attendance in a bilingual education or special language program under Subchapter B, Chapter 29, a district is entitled to an annual allotment equal to the basic allotment multiplied by:
> (1) for an emergent bilingual student, as defined by Section 29.052:
> (A) 0.1; or
> (B) 0.15 if the student is in a bilingual education program using a dual language immersion/one-way or two-way program model; and
> (2) for a student not described by Subdivision (1), 0.05 if the student is in a bilingual education program using a dual language immersion/two-way program model.
> (a-1) The agency shall review school districts that offer alternative language education methods approved by the agency under Section 29.054(d) and approve districts to receive the allotment under Subsection (a-2) for that biennium in a manner that provides not more than $10 million total under the allotment to school districts in each biennium. In approving school districts to receive the allotment under this subsection, the agency shall, to the extent possible, approve eligible school districts from a cross-section of this state.
> (a-2) For each student in average daily attendance in an alternative language education method approved by the agency under Section 29.054(d), and offered by a school district approved to receive the allotment under Subsection (a-1), the district is entitled to an annual allotment equal to the basic allotment multiplied by:
> (1) 0.15 for an emergent bilingual student, as defined by Section 29.052, if the student is in an alternative language education method using a dual language immersion/one-way or two-way program model; and
> (2) 0.05 for a student not described by Subdivision (1), if the student is in an alternative language education method using a dual language immersion/one-way or two-way program model.
> (b) At least 55 percent of the funds allocated under this section must be used in providing bilingual education or special language programs under Subchapter B, Chapter 29. A district's bilingual education or special language allocation may be used only for program and student evaluation, instructional materials and equipment, staff development, supplemental staff expenses, teacher salaries, incremental costs associated with providing smaller class sizes, and other supplies required for quality instruction.
> (c) The State Board of Education shall adopt rules requiring a report on the use of funds under Subsection (b) as part of the annual audit under Section 44.008 and shall develop minimum requirements for that report.
> (d) The commissioner annually shall review each report required under Subsection (c) for the preceding school year and:
> (1) identify each school district that was not in compliance with Subsection (b) during that school year; and
> (2) provide each district identified under Subdivision (1) a reasonable opportunity to comply with Subsection (b).
> (e) The commissioner, in the year following a determination under Subsection (d) that a school district was not in compliance with Subsection (b) for the 2021-2022 school year or a subsequent school year, shall withhold from the district's foundation school fund payment an amount equal to the amount of bilingual education or special language funds the commissioner determines were not used in compliance with Subsection (b). The commissioner shall release to a district funds withheld under this subsection when the district provides to the commissioner a detailed plan to spend those funds in compliance with Subsection (b). In determining whether a school district is subject to the withholding of funding required under this subsection, the commissioner may consider the district's average use of funds for the three preceding school years.
>
> Added by Acts 1995, 74th Leg., ch. 260, Sec. 1, eff. May 30, 1995.
> Transferred, redesignated and amended from Education Code, Section 42.153 by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.030, eff. September 1, 2019.
> Amended by: 
> Acts 2021, 87th Leg., R.S., Ch. 973 (S.B. 2066), Sec. 25, eff. September 1, 2021.
> Acts 2025, 89th Leg., R.S., Ch. 512 (S.B. 2185), Sec. 2, eff. September 1, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.14, eff. September 1, 2025.

**Tex. Educ. Code s. 48.109**

> Sec. 48.109. GIFTED AND TALENTED STUDENT ALLOTMENT. (a) For each identified student a school district serves in a program for gifted and talented students that the district certifies to the commissioner as complying with Subchapter D, Chapter 29, a district is entitled to an annual allotment equal to the basic allotment multiplied by 0.07 for each school year or a greater amount provided by appropriation.
> (b) Funds allocated under this section, other than the amount that represents the program's share of general administrative costs, must be used in providing programs for gifted and talented students under Subchapter D, Chapter 29, including programs sanctioned by International Baccalaureate and Advanced Placement, or in developing programs for gifted and talented students. Each district must account for the expenditure of state funds as provided by rule of the State Board of Education. If by the end of the 12th month after receiving an allotment for developing a program a district has failed to implement a program, the district must refund the amount of the allotment to the agency within 30 days.
> (c) Not more than five percent of a district's students in average daily attendance are eligible for funding under this section.
> (d) If the amount of state funds for which school districts are eligible under this section exceeds the amount of state funds appropriated in any year for the programs, the commissioner shall reduce each district's tier one allotments in the same manner described for a reduction in allotments under Section 48.266.
> (e) If the total amount of funds allotted under this section before a date set by rule of the State Board of Education is less than the total amount appropriated for a school year, the commissioner shall transfer the remainder to any program for which an allotment under Section 48.104 may be used.
> (f) After each district has received allotted funds for this program, the State Board of Education may use up to $500,000 of the funds allocated under this section for programs such as MATHCOUNTS, Future Problem Solving, Odyssey of the Mind, and Academic Decathlon, as long as these funds are used to train personnel and provide program services. To be eligible for funding under this subsection, a program must be determined by the State Board of Education to provide services that are effective and consistent with the state plan for gifted and talented education.
>
> Added by Acts 2021, 87th Leg., R.S., Ch. 806 (H.B. 1525), Sec. 27, eff. September 1, 2021.

**Tex. Educ. Code s. 48.122**

> Sec. 48.122. EARLY LITERACY INTERVENTION ALLOTMENT. (a) Except as provided by Subsections (b) and (c), for each enrolled student receiving reading interventions under Section 28.0064, a school district is entitled to an annual allotment of $250, or a greater amount provided by appropriation.
> (b) A school district may not receive funding under this section for a student for which the district receives an allotment under Section 48.103.
> (c) A school district may receive funding under this section for not more than 10 percent of students enrolled in the district in kindergarten through third grade.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 5.27, eff. September 1, 2025.

**Tex. Educ. Code s. 48.104(a) to (e-1)**

> Sec. 48.104. COMPENSATORY EDUCATION ALLOTMENT. (a) For each student who does not have a disability and resides in a residential placement facility in a district in which the student's parent or legal guardian does not reside, a district is entitled to an annual allotment equal to the basic allotment multiplied by 0.2 or, if the student is educationally disadvantaged, 0.275. For each full-time equivalent student who is in a remedial and support program under Section 29.081 because the student is pregnant, a district is entitled to an annual allotment equal to the basic allotment multiplied by 2.41.
> (b) For each student who is educationally disadvantaged and resides in an economically disadvantaged census block group as determined by the commissioner under Subsection (c), a district is entitled to an annual allotment equal to the basic allotment multiplied by the weight assigned to the student's census block group under Subsection (d).
> (c) For purposes of the allotment under Subsection (b), the commissioner shall establish an index for economically disadvantaged census block groups in the state that provides criteria for determining which census block groups are economically disadvantaged and categorizes economically disadvantaged census block groups in five tiers according to relative severity of economic disadvantage. In determining the severity of economic disadvantage in a census block group, the commissioner shall consider:
> (1) the median household income;
> (2) the average educational attainment of the population;
> (3) the percentage of single-parent households;
> (4) the rate of homeownership; and
> (5) other economic criteria the commissioner determines likely to disadvantage a student's preparedness and ability to learn.
> (d) The weights assigned to the five tiers of the index established under Subsection (c) are, from least to most severe economic disadvantage, 0.225, 0.2375, 0.25, 0.2625, and 0.275.
> (e) If insufficient data is available for any school year to evaluate the level of economic disadvantage in a census block group, a school district is entitled to an annual allotment equal to the basic allotment multiplied by 0.225 for each student who is educationally disadvantaged and resides in that census block group.
> (e-1) For each student who is a homeless child or youth as defined by 42 U.S.C. Section 11434a, a school district is entitled to an annual allotment equal to the basic allotment multiplied by the highest weight provided under Subsection (d).

**Tex. Educ. Code s. 48.106(a)**

> Sec. 48.106. CAREER AND TECHNOLOGY EDUCATION ALLOTMENT. (a) For each full-time equivalent student in average daily attendance in an approved career and technology education program in grades 7 through 12, a district is entitled to an annual allotment equal to the basic allotment, or, if applicable, the sum of the basic allotment and the allotment under Section 48.101 to which the district is entitled, multiplied by:
> (1) 1.1 for a full-time equivalent student in career and technology education courses not in an approved program of study;
> (2) 1.28 for a full-time equivalent student in levels one and two career and technology education courses in an approved program of study, as identified by the agency; and
> (3) 1.47 for a full-time equivalent student in levels three and four career and technology education courses in an approved program of study, as identified by the agency.

**Tex. Educ. Code s. 48.108(a) and (a-1)**

> Sec. 48.108. EARLY EDUCATION ALLOTMENT.
> (a) For each student in average daily attendance in kindergarten through third grade, a school district is entitled to an annual allotment equal to the basic allotment multiplied by 0.01.
> (a-1) In addition to the allotment under Subsection (a), a school district is entitled to an annual allotment equal to the basic allotment multiplied by 0.1 for each student in average daily attendance in kindergarten through third grade who is:
> (1) educationally disadvantaged; or
> (2) an emergent bilingual student, as defined by Section 29.052, and is in a bilingual education or special language program under Subchapter B, Chapter 29.

**Tex. Educ. Code s. 48.111(a) and (a-1)**

> Sec. 48.111. FAST GROWTH ALLOTMENT. (a) Except as provided by Subsection (c), a school district is entitled to an annual allotment equal to the basic allotment multiplied by the applicable weight under Subsection (a-1) for each enrolled student equal to the difference, if the difference is greater than zero, that results from subtracting 250 from the difference between the number of students enrolled in the district during the school year immediately preceding the current school year and the number of students enrolled in the district during the school year six years preceding the current school year.
> (a-1) For purposes of Subsection (a), the agency shall assign the following weights:
> (1) 0.48 for each student enrolled at a district in the top 40 percent of districts, as determined based on the number of students calculated under Subsection (a);
> (2) 0.33 for each student enrolled at a district in the middle 30 percent of districts, as determined based on the number of students calculated under Subsection (a); and
> (3) 0.18 for each student enrolled at a district in the bottom 30 percent of districts, as determined based on the number of students calculated under Subsection (a).

**Tex. Educ. Code s. 48.112(c) (teacher incentive allotment base amounts)**

> (c) For each classroom teacher with a teacher designation under Section 21.3521 employed by a school district, the school district is entitled to an allotment equal to the following applicable base amount increased by the high needs and rural factor as determined under Subsection (d):
> (1) $12,000, or an increased amount not to exceed $36,000 as determined under Subsection (d), for each master teacher;
> (2) $9,000, or an increased amount not to exceed $25,000 as determined under Subsection (d), for each exemplary teacher;
> (3) $5,000, or an increased amount not to exceed $15,000 as determined under Subsection (d), for each recognized teacher; and
> (4) $3,000, or an increased amount not to exceed $9,000 as determined under Subsection (d), for each:
> (A) acknowledged teacher; or
> (B) nationally board certified teacher.

### 4.4 Education Code ss. 48.151, 48.158, 48.160, 48.161 (transportation; teacher retention; school safety; basic costs: Subchapter D, additional funding)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Sections 48.151(a), 48.158, 48.160(a), 48.161
- Note: The teacher retention allotment (48.158), the allotment for basic costs ($106 per enrolled student, 48.161) and the increased school safety allotment ($20 per student plus $33,540 per campus, 48.160) were added or changed by H.B. 2 (2025), per the history lines. 48.158(c) applies to 2025-26; 48.158(d) applies from 2026-27. The history lines show 48.160 was transferred and amended by H.B. 2 (Sec. 7.15, eff. September 1, 2025), and 48.161 was added by H.B. 2 (Sec. 7.16, eff. September 1, 2025).

**Tex. Educ. Code s. 48.151(a)**

> Sec. 48.151. TRANSPORTATION ALLOTMENT. (a) Each district or county operating a transportation system is entitled to allotments for transportation costs as provided by this section.

**Tex. Educ. Code s. 48.158**

> Sec. 48.158. TEACHER RETENTION ALLOTMENT. (a) In this section, "classroom teacher" has the meaning assigned by Section 5.001, except that the term also includes:
> (1) a person who is not required to hold a certificate issued under Subchapter B, Chapter 21, who otherwise meets the definition of a classroom teacher under Section 5.001; and
> (2) a person, including a person described by Subdivision (1), employed by an entity with which a school district has entered into a contract who otherwise meets the definition of a classroom teacher under Section 5.001.
> (b) A school district is entitled to an annual allotment for each classroom teacher who is employed by or contracts with the district for which the allotment is provided as follows:
> (1) if the district has 5,000 or fewer students enrolled for the school year:
> (A) $4,000 for each classroom teacher who has at least three but less than five years of teaching experience; and
> (B) $8,000 for each classroom teacher who has five or more years of teaching experience; and
> (2) if the district has more than 5,000 students enrolled for the school year:
> (A) $2,500 for each classroom teacher who has at least three but less than five years of teaching experience; and
> (B) $5,000 for each classroom teacher who has five or more years of teaching experience.
> (b-1) Instead of the allotment under Subsection (b)(2), a school district described by that subdivision is entitled to funding under Subsection (b)(1) if the school district received an allotment under Subsection (b)(1) in a previous school year.
> (c) For the 2025-2026 school year, a school district shall use money received under Subsection (b) to:
> (1) increase the salary provided to each classroom teacher for which the district is entitled to funding under Subsection (b) for that year over the salary the teacher received or would have received if the teacher was employed by or contracted with the district in the 2024-2025 school year by at least the amount received per classroom teacher under Subsection (b); or
> (2) if the school district is applying to be designated as an enhanced teacher incentive allotment system, increase the salaries of classroom teachers for that year based on performance.
> (d) Except as provided by Subsection (e), for the 2026-2027 and each subsequent school year, a school district shall use money received under Subsection (b) to maintain the salary increases for classroom teachers provided under Subsection (c). Any additional funding generated for a school district under this section may only be used for the compensation of classroom teachers who are employed by or contract with the district and who have three or more years of experience.
> (e) A school district that has been designated as an enhanced teacher incentive allotment system for the applicable school year may use money received under Subsection (b) to provide salaries to classroom teachers in accordance with the district's compensation plan.
> (f) A school district that increases classroom teacher compensation in the 2025-2026 school year to comply with Subsection (c), as added by H.B. 2, 89th Legislature, Regular Session, 2025, is providing compensation for services rendered independently of an existing employment contract applicable to that school year and is not in violation of Section 53, Article III, Texas Constitution. This subsection expires September 1, 2027.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 1.07, eff. September 1, 2025.

**Tex. Educ. Code s. 48.161**

> Sec. 48.161. ALLOTMENT FOR BASIC COSTS. (a) A school district is entitled to an annual allotment of $106 for each student enrolled in the district.
> (b) Money allocated under this section may be used only to pay costs associated with:
> (1) transportation;
> (2) hiring retired teachers;
> (3) providing health insurance and employee benefits and paying for payroll taxes;
> (4) contributions and other costs under Subchapter E, Chapter 825, Government Code;
> (5) utilities; and
> (6) property and casualty insurance.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.16, eff. September 1, 2025.

**Tex. Educ. Code s. 48.160(a)**

> Sec. 48.160. SCHOOL SAFETY ALLOTMENT. (a) Except as provided by Subsection (a-1), a school district is entitled to an annual allotment equal to the sum of the following amounts or a greater amount provided by appropriation:
> (1) $20 for each student in average daily attendance, plus $1 for each student in average daily attendance per every $50 by which the district's maximum basic allotment under Section 48.051 exceeds $6,160, prorated as necessary; and
> (2) $33,540 per campus.

### 4.5 Education Code ss. 48.005 and 48.266 (average daily attendance; weighted average daily attendance)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Section 48.005(a); 48.202(a) definition of WADA (quoted in 3.2)
- Note: Average daily attendance is the base unit of the basic allotment; WADA is defined in 48.202(a) as the sum of the district's allotments under Subchapters B and C divided by the basic allotment.

**Tex. Educ. Code s. 48.005(a)**

> Sec. 48.005. AVERAGE DAILY ATTENDANCE. (a) In this chapter, average daily attendance is:
> (1) the quotient of the sum of attendance for each day of the minimum number of days of instruction as described under Section 25.081(a) divided by the minimum number of days of instruction;
> (2) for a district that operates under a flexible year program under Section 29.0821, the quotient of the sum of attendance for each actual day of instruction as permitted by Section 29.0821(b)(1) divided by the number of actual days of instruction as permitted by Section 29.0821(b)(1);

---

## 5. Property tax compression, rate limits and facilities help

### 5.1 Education Code ss. 48.255, 48.2551, 48.2552 (state compression percentage; maximum compressed rate; limit on the spread between districts)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Sections 48.255, 48.2551, 48.2552
- Note: Added by H.B. 3 (2019), Secs. 1A.006 and 1A.007, eff. September 1, 2020. 48.255(b)(1) says 93 percent "or a lower percentage set by appropriation"; the LBB Fiscal Size-Up (9.1) says the 2026-27 appropriations reduce the state compression percentage by an additional 3.31 percentage points each fiscal year. This packet has no document that prints the current state compression percentage or district maximum compressed rates as numbers (see Not found). Subsections 48.2551(d-3) to (d-6) are contingent on the 2025 homestead amendments; (d-3) and (d-5) expire September 1, 2026, (d-4) and (d-6) September 1, 2029.

**Tex. Educ. Code s. 48.255**

> Sec. 48.255. STATE COMPRESSION PERCENTAGE. (a) In this title, "state compression percentage" means the percentage of the rate of $1.00 per $100 valuation of taxable property that is used to determine a school district's maximum compressed tax rate under Section 48.2551.
> (b) The state compression percentage is the lower of:
> (1) 93 percent, or a lower percentage set by appropriation for a school year;
> (2) the percentage determined by the following formula:
> SCP = PYCP X 1.025/(1 + ECPV); or
>
> (3) the percentage determined under this section for the preceding school year.
> (c) For purposes of Subsection (b)(2):
> (1) "SCP" is the state compression percentage;
> (2) "PYCP" is the state compression percentage for the preceding school year; and
> (3) "ECPV" is the estimated percentage change in total taxable property value for the applicable tax year as determined based on the estimate submitted to the legislature under Section 48.269.
>
> Transferred, redesignated and amended by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1A.006, eff. September 1, 2020.

**Tex. Educ. Code s. 48.2551**

> Sec. 48.2551. MAXIMUM COMPRESSED TAX RATE. (a) In this section:
> (1) "DPV" is the taxable value of property in the school district, as determined by the agency by rule, using locally determined property values adjusted in accordance with Section 403.302(d), Government Code;
> (2) "E" is the expiration of the exclusion of appraised property value for the preceding tax year that is recognized as taxable property value for the current tax year, which is the sum of the following:
> (A) property value that is no longer subject to a limitation on appraised value under former Subchapter B or C, Chapter 313, Tax Code, or a limitation on taxable value under Subchapter T, Chapter 403, Government Code; and
> (B) property value under Section 311.013(n), Tax Code, that is no longer excluded from the calculation of "DPV" from the preceding year because of refinancing or renewal after September 1, 2019;
> (3) "MCR" is the district's maximum compressed rate, which is the tax rate for the current tax year per $100 of valuation of taxable property at which the district must levy a maintenance and operations tax to receive the full amount of the tier one allotment to which the district is entitled under this chapter;
> (4) "PYDPV" is the district's value of "DPV" for the preceding tax year; and
> (5) "PYMCR" is the district's value of "MCR" for the preceding tax year.
> (b) Except as provided by Subsection (c), a district's maximum compressed rate ("MCR") is the lesser of:
> (1) the rate determined by the following applicable formula:
> (A) if "DPV" exceeds "PYDPV" by an amount equal to or greater than 2.5 percent:
> MCR = (1.025((PYDPV+E) X PYMCR))/DPV; or
>
> (B) if Paragraph (A) does not apply:
> MCR = PYMCR; or
>
> (2) the product of the state compression percentage, as determined under Section 48.255, for the current tax year, multiplied by $1.00.
> (c) Notwithstanding Subsection (b), for a district to which Section 48.2552(b) applies, the district's maximum compressed rate is the value calculated in accordance with Section 48.2552(b).
> (d) The agency shall:
> (1) calculate and make available school districts' maximum compressed rates, as determined under this section; and
> (2) post the information described by Section 48.2556 on the agency's Internet website as required by that section.
> (d-1) Local appraisal districts, school districts, and the comptroller shall provide any information necessary to the agency to implement this section. 
> (d-2) A school district may appeal to the commissioner the district's taxable property value as determined by the agency under this section. A decision by the commissioner is final and may not be appealed. 
> (d-3) In calculating and making available school districts' maximum compressed rates under this section for the 2025-2026 school year, the agency shall calculate and make available the rates as if the increase in the residence homestead exemption under Section 1-b(c), Article VIII, Texas Constitution, as proposed by the 89th Legislature, Regular Session, 2025, took effect. This subsection expires September 1, 2026.
> (d-4) If the increase in the residence homestead exemption under Section 1-b(c), Article VIII, Texas Constitution, as proposed by the 89th Legislature, Regular Session, 2025, does not take effect, the commissioner may adjust school districts' maximum compressed rates under this section for the 2025-2026 school year accordingly. Before making an adjustment under this subsection, the commissioner shall notify and must receive approval from the Legislative Budget Board and the office of the governor. This subsection expires September 1, 2029.
> (d-5) In calculating and making available school districts' maximum compressed rates under this section for the 2025-2026 school year, the agency shall calculate and make available the rates as if the increase in the residence homestead exemption for a person who is elderly or disabled under Section 1-b(c), Article VIII, Texas Constitution, as proposed by the 89th Legislature, Regular Session, 2025, took effect. This subsection expires September 1, 2026.
> (d-6) If the increase in the residence homestead exemption for a person who is elderly or disabled under Section 1-b(c), Article VIII, Texas Constitution, as proposed by the 89th Legislature, Regular Session, 2025, does not take effect, the commissioner may adjust school districts' maximum compressed rates under this section for the 2025-2026 school year accordingly. Before making an adjustment under this subsection, the commissioner shall notify and must receive approval from the Legislative Budget Board and the office of the governor. This subsection expires September 1, 2029.
> (e) It is the intent of the legislature that the state continue to fund public schools at the same or similar level as the state would have if this section had not taken effect.
>
> Added by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1A.007, eff. September 1, 2020.
> Amended by: 
> Acts 2021, 87th Leg., R.S., Ch. 806 (H.B. 1525), Sec. 33, eff. September 1, 2021.
> Acts 2021, 87th Leg., 2nd C.S., Ch. 14 (S.B. 12), Sec. 3, eff. January 1, 2023.
> Acts 2023, 88th Leg., R.S., Ch. 377 (H.B. 5), Sec. 2, eff. January 1, 2024.
> Acts 2025, 89th Leg., R.S., Ch. 338 (S.B. 4), Sec. 2.02, eff. June 16, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 340 (S.B. 23), Sec. 2.01, eff. June 16, 2025.

**Tex. Educ. Code s. 48.2552**

> Sec. 48.2552. LIMITATION ON MAXIMUM COMPRESSED RATE. (a) Each year, the agency shall evaluate the difference between school districts' maximum compressed rates, as determined under Section 48.2551.
> (b) If a school district's maximum compressed rate as calculated under Section 48.2551(b) would be less than 90 percent of another school district's maximum compressed rate, the district's maximum compressed rate is the value at which the district's maximum compressed rate would be equal to 90 percent of the other district's maximum compressed rate.
> (c) The amount of revenue available to the state as a result of the differences in the amount of state aid and reduction in local revenue between calculating a district's maximum compressed rate in accordance with Subsection (b) and calculating the district's maximum compressed rate under Section 48.2551 shall be used to lower the state compression percentage under Section 48.255. The agency shall provide estimates to the legislature of the reduction of the state compression percentage based on this subsection.
>
> Added by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1A.007, eff. September 1, 2020.
> Amended by: 
> Acts 2021, 87th Leg., R.S., Ch. 806 (H.B. 1525), Sec. 34, eff. September 1, 2021.

### 5.2 Education Code ss. 45.003(d) to (f) and 45.0032 (maximum M&O tax rate; components of the M&O tax)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.45.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.45.htm (accessed 2026-12-18)
- Pinpoint: Sections 45.003(d), (e), (f); 45.0032
- Note: 45.003(d): the maintenance tax rate may not exceed $0.17 plus the district's maximum compressed rate. 45.0032: the tier one rate (up to the maximum compressed rate) and the enrichment rate (the first eight cents above it, then any further cents). 45.003(f) is the grandfathered rule for districts that levied above $1.50 in 2005.

**Tex. Educ. Code s. 45.003(d) to (f)**

> (d) A proposition submitted to authorize the levy of maintenance taxes must include the question of whether the governing board or commissioners court may levy, assess, and collect annual ad valorem taxes for the further maintenance of public schools, at a rate not to exceed the rate stated in the proposition. For any year, the maintenance tax rate per $100 of taxable value adopted by the district may not exceed the rate equal to the sum of $0.17 and the district's maximum compressed rate, as determined under Section 48.2551.
> (e) A rate that exceeds the maximum rate specified by Subsection (d) for the year in which the tax is to be imposed is void. A school district with a tax rate that is void under this subsection may, subject to requirements imposed by other law, adopt a rate for that year that does not exceed the maximum rate specified by Subsection (d) for that year.
> (f) Notwithstanding any other law, a district that levied a maintenance tax for the 2005 tax year at a rate greater than $1.50 per $100 of taxable value in the district as permitted by special law may not levy a maintenance tax at a rate that exceeds the rate per $100 of taxable value that is equal to the sum of:
> (1) $0.17; and
> (2) the product of 66.67 percent multiplied by the rate of the maintenance tax levied by the district for the 2005 tax year, minus the amount by which $1.00 exceeds the product of the state compression percentage, as determined under Section 48.255, multiplied by $1.00.

**Tex. Educ. Code s. 45.0032**

> Sec. 45.0032. COMPONENTS OF MAINTENANCE AND OPERATIONS TAX. (a) A school district's tier one maintenance and operations tax rate is the number of cents levied by the district for maintenance and operations that does not exceed the maximum compressed rate, as determined under Section 48.2551.
> (b) A district's enrichment tax rate consists of:
> (1) any cents of additional maintenance and operations tax effort, not to exceed eight cents over the maximum tax rate described by Subsection (a); and
> (2) any cents of additional maintenance and operations tax effort that exceeds the sum of the maximum tax rate described by Subsection (a) and the maximum number of cents permitted under Subdivision (1).
> (c) For a district to which Section 45.003(f) applies, any cents of maintenance and operations tax effort that exceeds the maximum rate permitted under Section 45.003(d) are not included in the district's tier one maintenance and operations tax rate under Subsection (a) or the district's enrichment tax rate under Subsection (b), and the district is not entitled to the guaranteed yield amount of state funds under Section 48.202 for those cents of tax effort.
> (d) For a district to which Section 26.042(e), Tax Code, applies, the amount by which the district's maintenance tax rate exceeds the district's voter-approval tax rate, excluding the district's current debt rate under Section 26.08(n)(3), Tax Code, for the preceding year is not considered in determining a district's tier one maintenance and operations tax rate under Subsection (a) or the district's enrichment tax rate under Subsection (b) for the current tax year.
>
> Added by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1.009, eff. September 1, 2019.
> Amended by: 
> Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1A.004(a), eff. September 1, 2020.
> Acts 2021, 87th Leg., R.S., Ch. 884 (S.B. 1438), Sec. 1, eff. June 16, 2021.
> Acts 2021, 87th Leg., R.S., Ch. 915 (H.B. 3607), Sec. 5.018, eff. September 1, 2021.

### 5.3 Tax Code s. 26.08 (automatic election to approve a school district tax rate)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/TX/htm/TX.26.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/TX/htm/TX.26.htm (accessed 2026-12-18)
- Pinpoint: Section 26.08(a) to (d) and (n)
- Note: 26.08(n) defines the voter-approval tax rate as the sum of the maximum compressed rate, the greater of the enrichment tax rate for the preceding year or $0.05, and the current debt rate. Subsection (q), added by S.B. 4 and S.B. 23 (2025), expires December 31, 2026.

**Tex. Tax Code s. 26.08(a) and (c) to (d)**

> Sec. 26.08. AUTOMATIC ELECTION TO APPROVE TAX RATE OF SCHOOL DISTRICT. (a) If the governing body of a school district adopts a tax rate that exceeds the district's voter-approval tax rate, the registered voters of the district at an election held for that purpose must determine whether to approve the adopted tax rate.
>
> (c) If a majority of the votes cast in the election favor the proposition, the tax rate for the current year is the rate that was adopted by the governing body.
>
> (d) If the proposition is not approved as provided by Subsection (c), the governing body may not adopt a tax rate for the school district for the current year that exceeds the school district's voter-approval tax rate.

**Tex. Tax Code s. 26.08(n)**

> (n) For purposes of this section, the voter-approval tax rate of a school district is the sum of the following:
> (1) the rate per $100 of taxable value that is equal to the district's maximum compressed tax rate, as determined under Section 48.2551, Education Code, for the current year;
> (2) the greater of:
> (A) the district's enrichment tax rate for the preceding tax year; or
> (B) the rate of $0.05 per $100 of taxable value; and
> (3) the district's current debt rate.

### 5.4 Education Code ch. 46 (school facilities): ss. 46.003(a) (Instructional Facilities Allotment) and 46.032(a) (Existing Debt Allotment)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.46.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.46.htm (accessed 2026-12-18)
- Pinpoint: Sections 46.003(a) and 46.032(a)
- Note: The interest-and-sinking (I&S, debt) tax is separate from the M&O tax. The LBB Fiscal Size-Up (9.1) says IFA equalizes I&S effort at $35.00 per $0.01 per student and EDA at an estimated $40.00 for fiscal year 2026, and that the Legislature appropriated no new IFA grants for 2026-27. Quoted here are the statutory formulas only.

**Tex. Educ. Code s. 46.003(a)**

> Sec. 46.003. SCHOOL FACILITIES ALLOTMENT. (a) For each year, except as provided by Sections 46.005 and 46.006, a school district is guaranteed a specified amount per student in state and local funds for each cent of tax effort, up to the maximum rate under Subsection (b), to pay the principal of and interest on eligible bonds issued to construct, acquire, renovate, or improve an instructional facility. The amount of state support is determined by the formula:
> FYA = (FYL X ADA X BTR X 100) - (BTR X (DPV/100))
>
> where:
> "FYA" is the guaranteed facilities yield amount of state funds allocated to the district for the year;
> "FYL" is the dollar amount guaranteed level of state and local funds per student per cent of tax effort, which is $35 or a greater amount for any year provided by appropriation;
> "ADA" is the greater of the number of students in average daily attendance, as determined under Section 48.005, in the district or 400;
> "BTR" is the district's bond tax rate for the current year, which is determined by dividing the amount budgeted by the district for payment of eligible bonds by the quotient of the district's taxable value of property as determined under Subchapter M, Chapter 403, Government Code, or, if applicable, Section 48.258, divided by 100; and
> "DPV" is the district's taxable value of property as determined under Subchapter M, Chapter 403, Government Code, or, if applicable, Section 48.258.

**Tex. Educ. Code s. 46.032(a)**

> Sec. 46.032. ALLOTMENT. (a) Each school district is guaranteed a specified amount per student in state and local funds for each cent of tax effort to pay the principal of and interest on eligible bonds. The amount of state support, subject only to the maximum amount under Section 46.034, is determined by the formula:
> EDA = (EDGL X ADA X EDTR X 100) - (EDTR X (DPV/100))
>
> where:
> "EDA" is the amount of state funds to be allocated to the district for assistance with existing debt;
> "EDGL" is the dollar amount guaranteed level of state and local funds per student per cent of tax effort, which is the lesser of:
> (1) $40 or a greater amount for any year provided by appropriation; or
> (2) the amount that would result in a total additional amount of state funds under this subchapter for the current year equal to $60 million in excess of the state funds to which school districts would have been entitled under this section if the guaranteed level amount were $35;
> "ADA" is the number of students in average daily attendance, as determined under Section 48.005, in the district;
> "EDTR" is the existing debt tax rate of the district, which is determined by dividing the amount budgeted by the district for payment of eligible bonds by the quotient of the district's taxable value of property as determined under Subchapter M, Chapter 403, Government Code, or, if applicable, under Section 48.258, divided by 100; and
> "DPV" is the district's taxable value of property as determined under Subchapter M, Chapter 403, Government Code, or, if applicable, under Section 48.258.

### 5.5 Education Code s. 48.2543 (additional state aid for homestead exemption increases)

- Type: statute
- Issuing body: Texas Legislature (Texas Constitution and Statutes site, statutes.capitol.texas.gov)
- Date: Current compilation (see retrieval notes: history lines run through Acts 2025, 89th Leg., 2nd C.S.)
- URL: https://statutes.capitol.texas.gov/Docs/ED/htm/ED.48.htm (the page renders by script); text read from the site's own chapter file https://tcss.legis.texas.gov/resources/ED/htm/ED.48.htm (accessed 2026-12-18)
- Pinpoint: Section 48.2543(a) to (b)
- Note: The "hold harmless" for the revenue lost to the larger homestead exemptions. Two versions of subsection (b) appear in the file because S.B. 4 and S.B. 23 (2025) each amended it; they differ only in which subsection ((a-2) or (a-3)) the 2024 tax year is tied to.

**Tex. Educ. Code s. 48.2543**

> Sec. 48.2543. ADDITIONAL STATE AID FOR HOMESTEAD EXEMPTION. (a) For the 2022-2023 school year, a school district is entitled to additional state aid to the extent that state and local revenue under this chapter and Chapter 49 is less than the state and local revenue that would have been available to the district under this chapter and Chapter 49 as those chapters existed on September 1, 2021, if any increase in the residence homestead exemption under Section 1-b(c), Article VIII, Texas Constitution, as proposed by the 87th Legislature, 3rd Called Session, 2021, had not occurred.
> (a-1) For the 2023-2024 and 2024-2025 school years, a school district is entitled to additional state aid to the extent that state and local revenue under this chapter and Chapter 49 is less than the state and local revenue that would have been available to the district under this chapter and Chapter 49 as those chapters existed on September 1, 2022, if any increase in a residence homestead exemption under Section 1-b(c), Article VIII, Texas Constitution, and any additional limitation on tax increases under Section 1-b(d) of that article as proposed by the 88th Legislature, 2nd Called Session, 2023, had not occurred.
> (a-2) Beginning with the 2025-2026 school year, a school district is entitled to additional state aid to the extent that state and local revenue under this chapter and Chapter 49 is less than the state and local revenue that would have been available to the district under this chapter and Chapter 49 as those chapters existed on September 1, 2024, if any increase in a residence homestead exemption under Section 1-b(c), Article VIII, Texas Constitution, as proposed by the 89th Legislature, Regular Session, 2025, had not occurred.
> (a-3) Beginning with the 2025-2026 school year, a school district is entitled to additional state aid to the extent that state and local revenue under this chapter and Chapter 49 is less than the state and local revenue that would have been available to the district under this chapter and Chapter 49 as those chapters existed on September 1, 2024, if any increase in a residence homestead exemption for a person who is elderly or disabled under Section 1-b(c), Article VIII, Texas Constitution, as proposed by the 89th Legislature, Regular Session, 2025, had not occurred.
>
> Text of subsection as amended by Acts 2025, 89th Leg., R.S., Ch. 338 (S.B. 4), Sec. 1.03
>
> (b) The lesser of the school district's currently adopted maintenance and operations tax rate or the adopted maintenance and operations tax rate for:
> (1) the 2021 tax year is used for the purpose of determining additional state aid under Subsection (a);
> (2) the 2022 tax year is used for the purpose of determining additional state aid under Subsection (a-1); and
> (3) the 2024 tax year is used for the purpose of determining additional state aid under Subsection (a-2).
>
> Text of subsection as amended by Acts 2025, 89th Leg., R.S., Ch. 340 (S.B. 23), Sec. 1.03
>
> (b) The lesser of the school district's currently adopted maintenance and operations tax rate or the adopted maintenance and operations tax rate for:
> (1) the 2021 tax year is used for the purpose of determining additional state aid under Subsection (a);
> (2) the 2022 tax year is used for the purpose of determining additional state aid under Subsection (a-1); and
> (3) the 2024 tax year is used for the purpose of determining additional state aid under Subsection (a-3).
>
> Amended by: 
> Acts 2023, 88th Leg., 2nd C.S., Ch. 1 (S.B. 2), Sec. 3.06, eff. November 7, 2023.
> Acts 2025, 89th Leg., R.S., Ch. 338 (S.B. 4), Sec. 1.03, eff. November 4, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 340 (S.B. 23), Sec. 1.03, eff. November 4, 2025.

### 5.6 How a lower rate or a larger exemption changes recapture: statements in agency and staff documents

- Type: legislative staff analysis; agency document
- Issuing body: House Research Organization (analysis of C.S.H.B. 3, 86th Leg.); Legislative Budget Board; Texas Education Agency
- Date: See each
- URL: See 6.1 (HRO, LBB fiscal note), 9.1 (LBB Fiscal Size-Up)
- Pinpoint: See each
- Note: The statute does not say that a lower rate reduces recapture; it follows from 48.257 (tier one local share is the tier one tax rate times taxable value). Statements by staff and agency documents that say so are quoted in 6.1 (HRO: "reduce recapture payments made by property-wealthy school districts by an estimated 38 percent"; LBB fiscal note: "reduce recapture paid by local school districts by an estimated $3.5 billion") and 9.1 (LBB: recapture "estimated to decrease by an estimated $1.6 billion compared to projections pursuant to prior law due to the combined enactment of House Bill 2 and property tax legislation"). The HRO statement is of a committee substitute, not the enrolled bill.


---

## 6. Legislation

### 6.1 H.B. 3, 86th Leg., R.S. (2019), enrolled: "relating to public school finance and public education" (Acts 2019, 86th Leg., R.S., Ch. 943)

- Type: bill (enrolled); session law
- Issuing body: Texas Legislature
- Date: Signed by the Governor June 12, 2019 (history page)
- URL: Enrolled text https://capitol.texas.gov/tlodocs/86R/billtext/html/HB00003F.htm; history https://capitol.texas.gov/BillLookup/History.aspx?LegSess=86R&Bill=HB3; LBB fiscal note https://capitol.texas.gov/tlodocs/86R/fiscalnotes/html/HB00003F.htm (accessed 2026-12-18)
- Pinpoint: Art. 1 (public school finance), Secs. 1.043 (48.278), 1.049 (transfer of ch. 41 sections to ch. 49); Art. 1A (state compression, effective September 1, 2020); history page "Remarks"
- Note: Chapter number: the enrolled bill does not print it; the code history lines in every section it created or amended read "Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3)" (quoted in 2.1 and 3.1). The effective date: "Remarks" below. The enrolled bill shows deleted text in brackets and new text in plain type; the conversion to text keeps the brackets.

**H.B. 3 history: caption**

> Caption Text: Relating to public school finance and public education; creating a criminal offense; authorizing the imposition of a fee.

**H.B. 3 history: effective date remarks**

> Remarks: This Act takes effect September 1, 2019, except Article 2 and Sections 1.026, 1.029, and 5.010 take effect immediately; Sections 1.001, 1.010, 1.065, 1A.008, 3.053, 3.057, and 3.080 take effect January 1, 2020; and Sections 1.004(b), 1.014, 1A.001-1A.007, and 2.011 take effect September 1, 2020.

**H.B. 3 history: signing**

> E Signed by the Governor 06/12/2019 6448 E

**H.B. 3 history: votes in committee**

> House Committee Vote: Ayes=13 Nays=0 Present Not Voting=0 Absent=0
>
> Senate Committee Vote: Ayes=8 Nays=0 Present Not Voting=3 Absent=0

**H.B. 3, enrolled, Sec. 1.049 (transfer of ch. 41 sections to ch. 49)**

> SECTION 1.049. Sections 41.001, 41.003, 41.0031, 41.004, 41.005, 41.006, 41.007, 41.008, 41.009, 41.010, 41.011, 41.012, and 41.013, Education Code, are transferred to Subchapter A, Chapter 49, Education Code, as added by this Act, redesignated as Sections 49.001, 49.002, 49.003, 49.004, 49.005, 49.006, 49.007, 49.008, 49.009, 49.010, 49.011, 49.012, and 49.013, Education Code, and amended to read as follows: Sec. 49.001 [41.001]. DEFINITIONS. In this chapter: (1) "Local revenue [Equalized wealth] level in excess of entitlement" means local revenue levels that exceed the levels [the wealth per student] provided by Section 48.257 [41.002]. (2) ["Wealth per student" means the taxable value of property, as determined under Subchapter M, Chapter 403, Government Code, divided by the number of students in weighted average daily attendance. [(3)] "Weighted average daily attendance" has the meaning assigned by Section 48.202 [42.302]. Sec. 49.002 [41.003]. OPTIONS TO REDUCE LOCAL REVENUE [ACHIEVE EQUALIZED WEALTH] LEVEL. A district with a local revenue level in excess of entitlement [wealth per student that exceeds the equalized wealth level] may take any combination of the following actions to reduce the district's revenue level [achieve the equalized wealth level]: (1) consolidation with another district as provided by Subchapter B; (2) detachment of territory as provided by Subchapter C; (3) purchase of average daily attendance credit as provided by Subchapter D; (4) education of nonresident students as provided by Subchapter E; or (5) tax base consolidation with another district as provided by Subchapter F. Sec. 49.003 [41.0031].

**H.B. 3, enrolled, Sec. 49.004 [41.004] as amended (annual review; bracketed text is deleted)**

> Sec. 49.004 [41.004]. ANNUAL REVIEW OF LOCAL REVENUES [PROPERTY WEALTH]. (a) Not later than July 15 of each year, using the estimates [estimate] of enrollment and taxable property value under Section 48.269 [42.254], the commissioner shall review the local revenue level [wealth per student] of school districts in the state and shall notify: (1) each district with a local revenue level in excess of entitlement [wealth per student exceeding the equalized wealth level]; (2) each district to which the commissioner proposes

**H.B. 3, enrolled, new Sec. 48.278 (equalized wealth transition grant)**

> Sec. 48.278. EQUALIZED WEALTH TRANSITION GRANT. (a) Subject to Subsection (b), a school district is entitled to receive an annual allotment in an amount equal to the amount of additional revenue a school district received for the 2018-2019 school year under former Sections 41.002(e) through (g), as those sections existed on January 1, 2019. (b) For purposes of calculating a district's allotment under Subsection (a), the commissioner shall reduce the amount to which a district is entitled under Subsection (a) by: (1) for the 2020-2021 school year, 20 percent; (2) for the 2021-2022 school year, 40 percent; (3) for the 2022-2023 school year, 60 percent; and (4) for the 2023-2024 school year, 80 percent.

**H.B. 3, enrolled, Sec. 48.051 (basic allotment: new $6,160 in plain type, former $4,765 in brackets)**

> equal to the lesser of $6,160 [$4,765] or the amount that results from the following formula: A = $6,160 [$4,765] X TR/MCR [(DCR/MCR)]

**LBB fiscal note, H.B. 3 conference committee report (May 24, 2019) (legislative staff analysis): net impact**

> Estimated Two-year Net Impact to General Revenue Related Funds for HB3, Conference Committee Report: a negative impact of ($11,600,176,814) through the biennium ending August 31, 2021.

**LBB fiscal note, H.B. 3: recapture terminology change**

> The bill would modify local revenue subject to recapture to be local revenue in excess of entitlement, and would be calculated by subtracting a district's tier one entitlement and credit for appraisal costs from its available school fund distribution and local fund assignment. The bill would reduce the benefit received by districts subject to reduced recapture based on information from the district in the 1992-93 school year by 20 percent per year.

**LBB fiscal note, H.B. 3: effect on recapture and tax rates**

> The bill would reduce recapture paid by local school districts by an estimated $3.5 billion in the upcoming biennium. The bill would have the effect of compressing local maintenance and operations property tax rates, and would reduce local property tax collections by a total of $2.7 billion in the 2020-21 biennium. This decrease in local maintenance and operations property tax collections would be partially offset by an increase in state aid related to the compression of local maintenance and operations tax rates. In subsequent years, ongoing tax compression would continue to decrease tax revenue collections.

**House Research Organization, "HB 3 (2nd reading), Huberty, et al., bill analysis 4/3/2019 (CSHB 3 by K. King)" (legislative staff analysis; analysis of the committee substitute as of April 3, 2019, not the enrolled bill)**

- Type: legislative staff analysis
- Issuing body: Texas House of Representatives, House Research Organization
- Date: April 3, 2019
- URL: https://hro.house.texas.gov/pdf/ba86r/hb0003.pdf (accessed 2026-12-18)
- Pinpoint: pages 5 to 6 and 17 to 18 of the PDF (quotes below); text converted with PDFKit
- Note: The bill later changed in conference (the HRO analysis gives golden-penny and compression figures that differ from the enrolled text; for example it says the basic allotment would go from $4,765 to $6,030, while the enrolled text (above) prints $6,160). Use the HRO text for the purpose and mechanism descriptions only.

**HRO: property wealth equalization**

> Property wealth equalization. The bill would replace Education Code references to "equalized wealth level" for purposes of state funding recapture with references to "local revenue level in excess of entitlement." Districts would have to reduce their Tier 1 local share revenue if it exceeded their Tier 1 entitlement amount minus the district's distribution from the available school fund. The bill would retain existing options for such a district to purchase attendance credits or use another specified method to reduce its revenue.

**HRO: equalized wealth transition grants**

> Equalized wealth transition grants. The bill would phase out funding provisions that allowed certain districts to receive an annual "hold harmless" allotment based on their M&O revenue for the 1992-1993 school year. It would establish a series of progressive reductions in the funding from 20 percent to 80 percent, applicable to the four school years from 2020-2021 to 2023-2024.

**HRO: golden and copper pennies**

> Copper pennies. The bill would change the guaranteed level for each additional cent of tax effort levied beyond the golden pennies up to the $1.17 cap on total M&O taxes. Instead of generating $31.95 per weighted student per cent of tax effort, these copper pennies would generate the amount that resulted from multiplying the basic allotment by 0.008. As under current law, copper pennies would be subject to recapture.

**HRO: golden pennies**

> Golden pennies. Districts would be limited to 6 cents of enrichment tax effort per $100 of property valuation for the 2019-2020 school year and 7 cents for the 2020-2021 school year. These limitations would expire September 1, 2021, after which districts would be limited to 8 cents. As under current law, golden pennies would not be subject to recapture.

**HRO: basic allotment (committee substitute)**

> Basic allotment. The bill would increase the statutory basic allotment awarded to districts from $4,765 to $6,030.

**HRO: effect on recapture and compression (supporters' description in the analysis)**

> The bill also would provide property tax relief and increase the state's share of school funding by "buying down" local school property taxes by 4 cents per $100 of property valuation for most school districts. The bill would reduce recapture payments made by property-wealthy school districts by an estimated 38 percent over the next biennium. The result of these changes would be a more equitable finance system that gave districts the ability to earn and keep more money from local property taxes.

**HRO: on "meaningful discretion"**

> The tax compression also would provide the 41 percent of districts currently taxing at the $1.17 per $100 valuation cap with "meaningful discretion" on setting future tax rates, which could prevent the school finance system from becoming an unconstitutional statewide property tax in the eyes of the Texas Supreme Court.

### 6.2 S.B. 7, 73rd Leg., R.S. (1993), enrolled: the equalized wealth level (former Education Code ch. 36, later ch. 41)

- Type: bill (enrolled); session law
- Issuing body: Texas Legislature
- Date: Signed by the Governor May 31, 1993 (history page)
- URL: https://capitol.texas.gov/tlodocs/73R/billtext/html/SB00007F.htm; history https://capitol.texas.gov/BillLookup/History.aspx?LegSess=73R&Bill=SB7 (accessed 2026-12-18)
- Pinpoint: Art. 1, Sec. 1.01 (adds ch. 36, Education Code), Secs. 36.001 to 36.004
- Note: This is the 1993 text that created the $280,000 wealth-per-student cap and the five options (the Edgewood IV opinion, 8.5, describes both). The compiled ch. 49 history lines say its sections were "Added by Acts 1995, 74th Leg., ch. 260, Sec. 1" as ch. 41 and transferred by H.B. 3 (2019); no fetched source says in so many words that ch. 36 became ch. 41, so treat that link as unconfirmed (the TEA manual, 9.2, says of the S.B. 7 system that its "recapture provisions are found in the current version of the TEC, Chapter 49"). The session-law chapter number of S.B. 7 is not printed on the pages I fetched. The enrolled text prints a line number at the start of every line; I removed those.

**S.B. 7 (1993), history: caption**

> Caption Text: Relating to public school education and finance.

**S.B. 7 (1993), history: signing**

> E Signed by the Governor 05/31/1993 3943 E

**S.B. 7 (1993), enrolled: Secs. 36.001 to 36.003**

> CHAPTER 36. EQUALIZED WEALTH LEVEL SUBCHAPTER A. GENERAL PROVISIONS Sec. 36.001. DEFINITIONS. In this chapter: (1) "Equalized wealth level" means the wealth per student provided by Section 36.002. (2) "Wealth per student" means the taxable value of property, as determined under Section 11.86, divided by the number of students in weighted average daily attendance. (3) "Weighted average daily attendance" has the meaning assigned by Section 16.302, except that weighted average daily attendance is computed using the estimate of average daily attendance under Section 16.2541, and the estimate under Section 16.2541 is modified by including a student residing in a school district but attending school in another district in the estimate for the district of the student's residence and not of the district in which the student attends school. Sec. 36.002. EQUALIZED WEALTH LEVEL. (a) Except as provided by Subsections (b) and (c), a school district may not have a wealth per student that exceeds $280,000. (b) For the 1993-1994 school year, in accordance with a determination of the commissioner of education, the wealth per student that a school district may have after exercising an option under Section 36.003(2), (3), or (4) may not be less than the amount needed to maintain the amount of state and local revenue per weighted student for maintenance and operation of the district for the 1992-1993 school year if the district imposes an effective tax rate for maintenance and operation of the district equal to the greater of the district's current tax rate or $1.375 on the $100 valuation of taxable property. (c) For the 1994-1995 and 1995-1996 school years, in accordance with a determination of the commissioner of education, the wealth per student that a school district may have after exercising an option under Section 36.003(2), (3), or (4) may not be less than the amount needed to maintain the amount of state and local revenue per weighted student for maintenance and operation of the district for the 1992-1993 school year if the district imposes an effective tax rate for maintenance and operation of the district equal to the greater of the district's current tax rate or $1.50 on the $100 valuation of taxable property. (d) For purposes of Subsections (b) and (c), a school district's effective tax rate is determined by dividing the total amount of taxes collected by the district for the applicable school year by the quotient of the district's taxable value of property, as determined under Section 11.86, divided by 100. Sec. 36.003. OPTIONS TO ACHIEVE EQUALIZED WEALTH LEVEL. A district with a wealth per student that exceeds the equalized wealth level may take any combination of the following actions to achieve the equalized wealth level: (1) consolidation with another district as provided by Subchapter B; (2) detachment of territory as provided by Subchapter C; (3) purchase of average daily attendance credit as provided by Subchapter D; (4) contracting for the education of nonresident students as provided by Subchapter E; or (5) tax base consolidation with another district as provided by Subchapter F. Sec. 36.004.

**S.B. 7 (1993), enrolled: Sec. 36.004(a) and (b)**

> Sec. 36.004. ANNUAL REVIEW OF PROPERTY WEALTH. (a) Not later than July 15 of each year, the commissioner of education shall review the wealth per student of school districts in the state and shall notify: (1) each district with wealth per student exceeding the equalized wealth level; (2) each district to which the commissioner proposes to annex property detached from a district notified under Subdivision (1), if necessary, under Subchapter G; and (3) each district to which the commissioner proposes to consolidate a district notified under Subdivision (1), if necessary, under Subchapter H. (b) If, before the dates provided by this subsection, a district notified under Subsection (a)(1) has not successfully exercised one or more options under Section 36.003 that reduce the district's wealth per student to a level equal to or less than the equalized wealth level, the commissioner shall order the detachment of property from that district as provided by Subchapter G. If that detachment will not reduce the district's wealth per student to a level equal to or less than the equalized wealth level, the commissioner may not detach property under Subchapter G but shall order the consolidation of the district

### 6.3 H.B. 1, 79th Leg., 3rd C.S. (2006): after West Orange-Cove (Acts 2006, 79th Leg., 3rd C.S., Ch. 5)

- Type: bill (enrolled); session law
- Issuing body: Texas Legislature
- Date: Signed by the Governor May 31, 2006 (history page)
- URL: https://capitol.texas.gov/tlodocs/793/billtext/html/HB00001F.htm; history https://capitol.texas.gov/BillLookup/History.aspx?LegSess=793&Bill=HB1 (accessed 2026-12-18)
- Pinpoint: Art. 1; Sec. 42.2516 (state compression percentage)
- Note: Chapter number: the code history lines read "Acts 2006, 79th Leg., 3rd C.S., Ch. 5 (H.B. 1)" (for example under Education Code s. 49.153, 2.3). The enrolled text prints line numbers; I removed them.

**H.B. 1 (2006), history: caption and effective date**

> Caption Text: Relating to public school finance, property tax relief, public school accountability and programs, and related matters; making an appropriation.
>
> Remarks: This Act takes effect immediately, except Section 1.06 takes effect August 1, 2009.

**H.B. 1 (2006), history: signing**

> E Signed by the Governor 05/31/2006 489 E

**H.B. 1 (2006), enrolled: state compression percentage**

> In this section, "state compression percentage" means the percentage, as determined by the commissioner, of a school district's adopted maintenance and operations tax rate for the 2005 tax year that serves as the basis for state funding for tax rate reduction under this section. The commissioner shall determine the state compression percentage for each school year based on the percentage by which a district is able to reduce the district's maintenance and operations tax rate for that year, as compared to the district's adopted maintenance and operations tax rate for the 2005 tax year, as a result of state funds appropriated for distribution under this section for that year from the property tax relief fund established under Section 403.109, Government Code, or from another funding source available for school district property tax relief. (a-1) Subsection (a) applies beginning with the state fiscal year ending August 31, 2009. For the state fiscal year ending August 31, 2007, the state compression percentage is 88.67 percent. For the state fiscal year ending August 31, 2008, the state compression percentage is 66.67 percent. This subsection

### 6.4 S.B. 1, 82nd Leg., 1st C.S. (2011), enrolled: the 2011 budget bill's school finance changes; 2013 restoration

- Type: bill (enrolled); session law; court opinion description
- Issuing body: Texas Legislature; Texas Supreme Court
- Date: Signed by the Governor July 19, 2011 (history page)
- URL: https://capitol.texas.gov/tlodocs/821/billtext/html/SB00001F.htm; history https://capitol.texas.gov/BillLookup/History.aspx?LegSess=821&Bill=SB1 (accessed 2026-12-18)
- Pinpoint: Art. 1 (Foundation School Program payments); Morath, 490 S.W.3d 826 (8.7), on the funding cut and the 2013 restoration
- Note: The enrolled S.B. 1 is 1.9 MB of text; I quote only the caption, the first article heading, the history and the effective-date remarks. Its effect on school funding is quoted from Morath (8.7); I did not locate a primary or staff document that prints the dollar amount of the 2011 reduction or the 2013 restoration (Not found). The 2013 restoration is described in Morath (quoted in 8.7) as "the 83rd Legislature's decision to restore most of the funding in 2013".

**S.B. 1 (2011), history: caption and effective date**

> Caption Text: Relating to certain state fiscal matters; providing penalties.
>
> Remarks: This Act takes effect September 28, 2011, except Articles 3, 4, 9, 11, 12, 14, and 64, take effect October 1, 2011; Article 22 takes effect November 1, 2011; Articles 30, 36, 45, 48, and 51, take effect January 1, 2012, excluding Section 48.02, which takes effect October 1, 2011; Article 60 takes effect September 1, 2012, excluding Section 29.2535(b), Education Code, as added by this article, which takes effect September 28, 2011; Section 58.01 takes effect September 1, 2013; Article 66A takes effect January 1, 2014; Sections 57.09, 57.11, and 57.15, take effect September 1, 2015; and Sections 57.03, 57.05, 57.18, 57.19, 57.23, 57.29, and 57.32, take effect September 1, 2017.

**S.B. 1 (2011), history: signing**

> E Signed by the Governor 07/19/2011 1573 E

**S.B. 1 (2011), enrolled: opening**

> S.B. No. 1 AN ACT relating to certain state fiscal matters; providing penalties. BE IT ENACTED BY THE LEGISLATURE OF THE STATE OF TEXAS: ARTICLE 1. FOUNDATION SCHOOL PROGRAM PAYMENTS

### 6.5 S.B. 2, 88th Leg., 2nd C.S. (2023), enrolled ("Property Tax Relief Act"), and H.J.R. 2 (88th Leg., 2nd C.S.) (Acts 2023, 88th Leg., 2nd C.S., Ch. 1)

- Type: bill (enrolled); session law; joint resolution
- Issuing body: Texas Legislature
- Date: S.B. 2 signed July 22, 2023; H.J.R. 2 filed with the Secretary of State July 14, 2023 (history pages)
- URL: https://capitol.texas.gov/tlodocs/882/billtext/html/SB00002F.htm; histories https://capitol.texas.gov/BillLookup/History.aspx?LegSess=882&Bill=SB2 and ...&Bill=HJR2 (accessed 2026-12-18)
- Pinpoint: S.B. 2, Art. 1 (short title), Art. 2 (school district tax rate compression), Art. 3 (homestead exemption); history "Remarks"
- Note: Chapter number: the code history lines read "Acts 2023, 88th Leg., 2nd C.S., Ch. 1 (S.B. 2)" (for example under s. 49.004, 2.1). The effective dates are staged (remarks below). The fiscal note for S.B. 2 (2nd C.S.) was not served at the path I tried (HTTP 404). The constitutional amendment (H.J.R. 2) was adopted Nov. 7, 2023 per the constitution's history line (1.4).

**S.B. 2 (2023, 2nd C.S.), history: caption**

> Caption Text: Relating to providing property tax relief through the public school finance system, exemptions, limitations on appraisals and taxes, and property tax administration; authorizing the imposition of a fee.

**S.B. 2 (2023, 2nd C.S.), history: effective date remarks**

> Remarks: This Act takes effect October 12, 2023, except Sections 3.09, 3.10, 3.11, 3.12, 3.13, and Article 6 take effect immediately. Articles 2 and 3 take effect on the date of official canvass showing adoption of HJR 2, and Article 4 takes effect on January 1, 2024, but only if HJR 2 is approved by the voters. Article 5 takes effect July 1, 2024, except Sections 5.04 and 5.13 take effect October 12, 2023, but only if HJR 2 is approved by the voters. Sections 3.05, 3.08, and 3.15(b) take effect January 1, 2025, and Sections 4.02, 4.05, 4.08, 4.10, and 4.12 take effect January 1, 2027.

**S.B. 2 (2023, 2nd C.S.), history: signing**

> E Signed by the Governor 07/22/2023 29 E

**S.B. 2 (2023, 2nd C.S.), enrolled: Article 1 and the 2023-24 compression**

> ARTICLE 1. SHORT TITLE SECTION 1.01. This Act may be cited as the Property Tax Relief Act. ARTICLE 2. SCHOOL DISTRICT TAX RATE COMPRESSION SECTION 2.01. Subchapter F, Chapter 48, Education Code, is amended by adding Sections 48.2555 and 48.283 to read as follows: Sec. 48.2555. MAXIMUM COMPRESSED TAX RATE FOR 2023-2024 SCHOOL YEAR. (a) Notwithstanding any other provision of this title or Chapter 26, Tax Code, for the 2023-2024 school year, the commissioner shall calculate the value of a school district's maximum compressed tax rate by determining the district's maximum compressed rate under Section 48.2551 or 48.2552(b), if applicable, and reducing the tax rate determined under the applicable section by $0.107.

**H.J.R. 2 (2023, 2nd C.S.), history: caption**

> Caption Text: Proposing a constitutional amendment to authorize the legislature to establish a temporary limit on the maximum appraised value of real property other than a residence homestead for ad valorem tax purposes; to increase the amount of the exemption from ad valorem taxation by a school district applicable to residence homesteads; to adjust the amount of the limitation on school district ad valorem taxes imposed on the residence homesteads of the elderly or disabled to reflect increases in certain exemption amounts; to except certain appropriations to pay for ad valorem tax relief from the constitutional limitation on the rate of growth of appropriations; and to authorize the legislature to provide for a four-year term of office for a member of the governing body of certain appraisal entities.

### 6.6 H.B. 2, 89th Leg., R.S. (2025), enrolled: "relating to public education and public school finance" (Acts 2025, 89th Leg., R.S., Ch. 1065)

- Type: bill (enrolled); session law; fiscal note (legislative staff analysis)
- Issuing body: Texas Legislature; Legislative Budget Board
- Date: Signed by the Governor June 20, 2025 (history page)
- URL: https://capitol.texas.gov/tlodocs/89R/billtext/html/HB00002F.htm; history https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB2; fiscal note https://capitol.texas.gov/tlodocs/89R/fiscalnotes/html/HB00002F.HTM (accessed 2026-12-18)
- Pinpoint: Art. 1 (teacher compensation), Art. 4 (special education), Art. 7 (school finance, eff. September 1, 2025); history "Remarks"
- Note: Chapter number: the code history lines read "Ch. 1065 (H.B. 2)". The fiscal note quoted is "As Passed 2nd House" dated May 24, 2025, not a note on the enrolled version; its figures are estimates. The effective-date remarks show staged dates (September 1, 2025 and September 1, 2026, and later). The compiled sections it changed are quoted in sections 3 to 5.

**H.B. 2 (2025), history: caption**

> Caption Text: Relating to public education and public school finance.

**H.B. 2 (2025), history: effective date remarks**

> Remarks: Articles 1 through 6 take effect immediately, and Article 7 takes effect September 1, 2025, except Sections 1.07, 1.08, 1.09, 4.57, 4.58, 4.59, 4.60, 4.62, 5.24, 5.25, 5.26, 5.27, 6.13, 6.14, 6.15, 6.16, 6.17, 6.18, 6.19, 6.20, and 6.21 take effect September 1, 2025; Section 48.112(c) and (d), Education Code, as amended by Article 1, and Sections 2.18, 2.19, 2.20(b), 4.53, 4.54, 4.55, 4.56, 4.61, and 5.28 take effect September 1, 2026; Section 29.1543(b), Education Code, as added by Article 5, takes effect September 1, 2027; Section 5.19 takes effect September 1, 2028; and Section 6.23 has no effect.

**H.B. 2 (2025), history: signing**

> E Signed by the Governor 06/20/2025 7951 E

**LBB fiscal note, H.B. 2 (As Passed 2nd House, May 24, 2025) (legislative staff analysis): net impact**

> Estimated Two-year Net Impact to General Revenue Related Funds for HB2, As Passed 2nd House: a negative impact of ($8,381,506,751) through the biennium ending August 31, 2027.

**LBB fiscal note, H.B. 2: teacher retention allotment**

> The bill would establish a teacher retention allotment, which would provide additional funding for classroom teacher compensation based on teaching experience and district size.

**LBB fiscal note, H.B. 2: guaranteed yield**

> The bill would set the guaranteed yield under Education Code, Section 48.202(a-1)(1) to 0.02084 multiplied by the Basic Allotment, or a greater amount provided under Education Code, Section 48.051(b).

**LBB fiscal note, H.B. 2: additional aid for districts adjusted under s. 48.257**

> The bill would provide additional state aid to certain districts receiving an adjustment under Education Code, Section 48.257.

**LBB fiscal note, H.B. 2: guaranteed yield increment adjustment**

> The bill would amend the Basic Allotment under the FSP to include the new Guaranteed Yield Increment Adjustment that would be established under this bill for each student in ADA, not including time spent in career and technology education programs or special education programs in a setting other than a general education setting.

### 6.7 S.B. 4 and S.B. 23, 89th Leg., R.S. (2025): school district homestead exemption increases and protection against local revenue loss (Acts 2025, 89th Leg., R.S., Chs. 338 and 340)

- Type: bill (enrolled); session law
- Issuing body: Texas Legislature
- Date: Both signed by the Governor June 16, 2025 (history pages)
- URL: https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00004F.htm and ...SB00023F.htm; histories https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=SB4 and ...&Bill=SB23 (accessed 2026-12-18)
- Pinpoint: Art. 1 (provisions contingent on the constitutional amendment), Art. 2 (transitional provisions: ch. 49 elections and payments for 2025-26)
- Note: S.B. 4 is tied to S.J.R. 2 ($140,000 exemption); S.B. 23 to S.J.R. 85 (additional exemption for elderly or disabled). The ch. 49 transition provisions (49.0043, 49.0044, 49.004(b-1)) are quoted in 2.1.

**S.B. 4 (2025), history: caption and effective date**

> Caption Text: Relating to an increase in the amount of the exemption of residence homesteads from ad valorem taxation by a school district and the protection of school districts against certain losses in local revenue.
>
> Remarks: This Act takes effect immediately, except Article 1 takes effect on the date of official canvass showing adoption of SJR 2, but only if SJR 2 is approved by the voters.

**S.B. 4 (2025), history: signing**

> E Signed by the Governor 06/16/2025 3878 E

**S.B. 23 (2025), history: caption and effective date**

> Caption Text: Relating to an increase in the amount of the exemption from ad valorem taxation by a school district of the appraised value of the residence homestead of a person who is elderly or disabled and the protection of school districts against certain losses in local revenue.
>
> Remarks: This Act takes effect immediately, except Article 1 takes effect on the date of official canvass showing adoption of SJR 85, but only if SJR 85 is approved by the voters.

**S.B. 23 (2025), history: signing**

> E Signed by the Governor 06/16/2025 3878 E

### 6.8 S.B. 2, 89th Leg., R.S. (2025): education savings account program (Education Code ch. 29, Subchapter J), with LBB fiscal note

- Type: bill (enrolled); statute; fiscal note (legislative staff analysis)
- Issuing body: Texas Legislature; Legislative Budget Board
- Date: Signed by the Governor May 3, 2025; effective September 1, 2025 (history page)
- URL: https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=SB2; fiscal note https://capitol.texas.gov/tlodocs/89R/fiscalnotes/html/SB00002F.htm; statute text from https://tcss.legis.texas.gov/resources/ED/htm/ED.29.htm (accessed 2026-12-18)
- Pinpoint: Education Code ss. 29.3521 and the program-fund and attendance verification provisions in Subchapter J
- Note: The program is funded by an appropriation to a program fund, separate from the Foundation School Program: the statute requires the comptroller to verify that a participating child is not counted in a district's or charter school's average daily attendance "for purposes of the allocation of state funding under the Foundation School Program". The Legislature limited spending to $1 billion for the biennium beginning September 1, 2025. Whether the first funded school year (2026-27) has begun operating and with what enrollment is not in any document I fetched (the comptroller's program pages were not looked up); status after 2025 is in Not found.

**S.B. 2 (2025), history: caption and effective**

> Caption Text: Relating to the establishment of an education savings account program.
>
> E Signed by the Governor 05/03/2025 1764 E
>
> E Effective on 9/1/25 05/03/2025 E Signed by the Governor

**LBB fiscal note, S.B. 2 (As Passed 2nd House, April 24, 2025) (legislative staff analysis)**

> Estimated Two-year Net Impact to General Revenue Related Funds for SB2, As Passed 2nd House: a negative impact of ($1,000,000,000) through the biennium ending August 31, 2027.
>
> The bill would establish an Education Savings Account (ESA) and would limit the program to funding available for this purpose. For the 2026-27 biennium, the bill would limit the amount that could be spent for purposes of the program to $1,000,000,000.

**Tex. Educ. Code s. 29.3521 (amount of appropriation; limitation on expenditures)**

> Sec. 29.3521. AMOUNT OF APPROPRIATION; LIMITATION ON EXPENDITURES. (a) In the comptroller's legislative appropriations request for each state fiscal biennium, the comptroller shall state the amount of money necessary for the biennium to provide the amount specified under Section 29.361 for each:
> (1) participating child;
> (2) child on the waiting list maintained by the comptroller under Section 29.356(f) on the January 1 preceding the biennium; and
> (3) child who is a sibling of a participating child and is eligible for the program under Section 29.355 for the first time during that biennium.
> (b) For purposes of Subsection (a), the comptroller shall specify the amount described by that subsection for the first state fiscal year of the biennium and estimate the amount required for the second state fiscal year of the biennium.
> (c) Notwithstanding the amount stated in the comptroller's legislative appropriations request under Subsection (a), the amount appropriated for purposes of the program for a state fiscal biennium must be established by the legislature by appropriation for that biennium.
> (c-1) Notwithstanding any other law, for the state fiscal biennium beginning September 1, 2025, the amount spent for purposes of the program may not exceed $1 billion. This subsection expires September 1, 2027.
> (d) Notwithstanding any other provision of this subchapter, for each school year, the total amount of money spent for purposes of participation in the program by children described by Section 29.356(b)(2)(D) may not exceed 20 percent of the amount of money appropriated from the program fund for that school year. In allocating money under the program in accordance with this subsection, the comptroller shall ensure children who were enrolled in a school district or open-enrollment charter school for at least 90 percent of the preceding school year are prioritized.
>
> Added by Acts 2025, 89th Leg., R.S., Ch. 2 (S.B. 2), Sec. 2, eff. September 1, 2025.

**Tex. Educ. Code s. 29.35x: comptroller verification that a child is not counted for Foundation School Program funding**

> (1) verify with the agency that each participating child is not enrolled in a school district or open-enrollment charter school in a manner in which the child is counted toward the district's or school's average daily attendance for purposes of the allocation of state funding under the Foundation School Program; and

### 6.9 Other 2025 acts that touch the ch. 48 compilation: S.B. 568 (Ch. 1137), H.B. 8 (2nd C.S., Ch. 6), S.B. 569 and S.B. 1490

- Type: session law (cited only through code history lines)
- Issuing body: Texas Legislature
- Date: 2025
- URL: Education Code chapter files, see 2.1
- Pinpoint: History lines of ss. 48.051, 48.102 and others
- Note: I did not read these bills. The history lines of s. 48.051 and s. 48.102 show "Acts 2025, 89th Leg., R.S., Ch. 1137 (S.B. 568), Sec. 54/55, eff. September 1, 2026"; ch. 45 shows "Acts 2025, 89th Leg., 2nd C.S., Ch. 6 (H.B. 8), Sec. 3.006, eff. December 4, 2025". H.B. 8 (2nd C.S.) is an accountability bill (its caption begins "relating to public school accountability and transparency"). The LBB Fiscal Size-Up (9.1, Figure 151 area) lists S.B. 569 and S.B. 1490 with H.B. 2 as "Legislation Relating to Public Education Funding". Whether any of these changes recapture is not established here.

**Code history lines for s. 48.051**

> Transferred, redesignated and amended by Acts 2019, 86th Leg., R.S., Ch. 943 (H.B. 3), Sec. 1A.005, eff. September 1, 2020.
> Amended by: 
> Acts 2021, 87th Leg., R.S., Ch. 806 (H.B. 1525), Sec. 23, eff. September 1, 2021.
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 1.10, eff. June 20, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 1065 (H.B. 2), Sec. 7.12, eff. September 1, 2025.
> Acts 2025, 89th Leg., R.S., Ch. 1137 (S.B. 568), Sec. 54, eff. September 1, 2026.

---

## 7. Origins of the Foundation School Program

### 7.1 Gilmer-Aikin laws (1949) and H.B. 72 (1984): as described in San Antonio ISD v. Rodriguez and Edgewood III

- Type: court opinion passages
- Issuing body: U.S. Supreme Court; Texas Supreme Court
- Date: 1973; 1992
- URL: See 8.1 (Rodriguez) and 8.4 (Edgewood III)
- Pinpoint: Rodriguez, Part I; Edgewood III, Part I (history of the system) and its footnote on H.B. 72
- Note: I did not find the 1949 session laws or H.B. 72 (1984) text on Texas Legislature Online (see Not found); the opinions are the only source in this packet for these. Rodriguez calls the 1949 program the "Texas Minimum Foundation School Program"; Edgewood III says the Legislature "renamed the Minimum Foundation Program the Foundation School Program" after Rodriguez.

**Rodriguez (1973): the Gilmer-Aikin bills**

> Recognizing the need for increased state funding to help offset disparities in local spending and to meet Texas’ changing educational requirements, the state legislature in the late 1940’s undertook a thorough evaluation of public education with an eye toward major reform. In 1947, an 18-member committee, composed of educators and legislators, was appointed to explore alternative systems in other States and to propose a funding scheme that would guarantee a minimum or basic educational offering to each child and that would help overcome interdistrict disparities in taxable resources. The Committee’s efforts led to the passage of the Gilmer-Aikin bills, named for the Committee’s co-chairmen, establishing the Texas Minimum Foundation School Program. Today, this Program accounts for approximately half of the total educational expenditures in Texas.

**Rodriguez (1973): the Local Fund Assignment**

> The Program calls for state and local contributions to a fund earmarked specifically for teacher salaries, operating expenses, and transportation costs. The State, supplying funds from its general revenues, finances approximately 80% of the Program, and the school districts are responsible — as a unit — for providing the remaining 20%. The districts’ share, known as the Local Fund Assignment, is apportioned among the school districts under a formula designed to reflect each district’s relative taxpaying ability. The Assignment is first divided among Texas’ 254 counties pursuant to a complicated economic index that takes into account the relative value of each county’s contribution to the State’s total income from manufacturing, mining, and agricultural activities. It also considers each county’s relative share of all payrolls paid within the State and, to a lesser extent, considers each county’s share of all property in the State. Each county’s assignment is then divided among its school districts on the basis of each district’s share of assessable property within the county. The district, in turn, finances its share of the Assignment out of revenues from local property taxation.

**Edgewood III (1992): 1949 overhaul**

> Public school finance was comprehensively overhauled in 1949 by the enactment of the Gilmer-Aikin Bills. These statutes created the Minimum Foundation Program as the basic vehicle for allocating school funds and envisioned a guaranteed minimum amount of resources per student, with roughly 80 percent of the funds for the program to come from the State and only 20 percent to come from local tax bases. The exact amount of funds each district would receive from the State was dependent on a formula designed to measure each county’s ability to contribute towards the share of the program for the school districts within its boundaries, or its “local fund assignment.” The local fund assignment was deducted from the guaranteed allotment, and the State made up the difference. No district was required to raise any revenue; each district would receive its share of state funds as determined by the formula, regardless of whether the district actually raised its portion of the local fund assignment. Once a district met its local fund assignment obligation, it was free to add additional funds to enrich its educational programs. Hobby & Walker, supra, 28 HARV.J.LEG. at 382. Support of schools by local taxes was thus encouraged but not mandated.

**Edgewood III (1992): after Rodriguez**

> In the wake of Rodriguez, the Legislature renamed the Minimum Foundation Program the Foundation School Program, reformed the economic index formulae, and based the local fund assignment directly on the wealth within a school district rather than the county. Act of June 1, 1975, 64th Leg., R.S., ch. 334, 1975 Tex.Gen.Laws 877-899; House Research Organization, Special Legislative Report, No. 157, An Introduction to School Finance at 4 (Feb. 23, 1990) [hereinafter Special Legislative Report]. The 1975 legislation created a second tier of financing, called State Equalization Aid, the purpose of which was to direct more state money to the poorer systems through the foundation program. 1975 Tex.Gen.Laws, supra, at 894. The stated policy was:

**Edgewood III (1992): footnote on H.B. 72**

> . Many of these adjustments were added by House Bill 72, Act of June 30, 1984, 68th Leg., 2nd C.S., ch. 28, 1984 Tex.Gen.Laws 117.

---

## 8. Court cases (all via Harvard Caselaw Access Project)

Cases are quoted by paragraph as HCAP gives them. Post-2016: I found no Texas Supreme Court school finance or recapture decision after Morath (2016). A July 2026 news report (11.1, secondary) describes a new suit by Midland ISD against the Commissioner; I did not find the petition or any court order, and nothing from the txcourts.gov docket is in this packet (see Not found).

### 8.1 San Antonio Independent School District v. Rodriguez, 411 U.S. 1 (1973), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Supreme Court of the United States
- Date: March 21, 1973 (HCAP metadata; CasesMetadata.json for us/411)
- URL: https://static.case.law/us/411/cases/0001-01.json (Harvard Caselaw Access Project, static.case.law; accessed 2026-12-18)
- Pinpoint: Part I (history of the Texas system); Part II (standard of review); Part III; conclusion "Reversed."
- Note: Federal equal protection case from the Edgewood ISD (San Antonio) plaintiffs. HCAP's vote line is quoted below; the opinion of the Court was joined by four other Justices, one Justice concurred, and three dissenting opinions were filed.

**Rodriguez: vote line (HCAP)**

> Powell, J., delivered the opinion of the Court, in which Burger, C. J., and Stewart, Blackmun, and Rehnquist, JJ., joined. Stewart, J., filed a concurring opinion, post, p. 59. Brennan, J., filed a dissenting opinion, post, p. 62. White, J., filed a dissenting opinion, in which Douglas and Brennan, JJ., joined, post, p. 63. Marshall, J., filed a dissenting opinion, in which Douglas, J., joined, post, p. 70. with whom Mr. Justice Douglas and Mr. Justice Brennan join, with whom Me. Justice Douglas concurs,

**Rodriguez: the suit and the result**

> This suit attacking the Texas system of financing public education was initiated by Mexican-American parents whose children attend the elementary and secondary schools in the Edgewood Independent School District, an urban school district in San Antonio, Texas. They brought a class action on behalf of schoolchildren throughout the State who are members of minority groups or who are poor and reside in school districts having a low property tax base. Named as defendants were the State Board of Education, the Commissioner of Education, the State Attorney General, and the Bexar County (San Antonio) Board of Trustees. The complaint was filed in the summer of 1968 and a three-judge court was impaneled in January 1969. In December 1971 the panel rendered its judgment in a per curiam opinion holding the Texas school finance system unconstitutional under the Equal Protection Clause of the Fourteenth Amendment. The State appealed, and we noted probable jurisdiction to consider the far-reaching constitutional questions presented. 406 U. S. 966 (1972). For the reasons stated in this opinion, we reverse the decision of the District Court.

**Rodriguez: standard of review**

> Texas virtually concedes that its historically rooted dual system of financing education could not withstand the strict judicial scrutiny that this Court has found appropriate in reviewing legislative judgments that interfere with fundamental constitutional rights or that involve suspect classifications. If, as previous decisions have indicated, strict scrutiny means that the State’s system is not entitled to the usual presumption of validity, that the State rather than the complainants must carry a “heavy burden of justification,” that the State must demonstrate that its educational system has been structured with “precision,” and is “tailored” narrowly to serve legitimate objectives and that it has selected the “less drastic means” for effectuating its objectives, the Texas financing system and its counterpart in virtually every other State will not pass muster. The State candidly admits that “[n]o one familiar with the Texas system would contend that it has yet achieved perfection.” Apart from its concession that educational financing in Texas has “defects” and “imperfections,” the State defends the system’s rationality with vigor and disputes the District Court’s finding that it lacks a “reasonable basis.”

**Rodriguez: not a suspect class**

> We thus conclude that the Texas system does not operate to the peculiar disadvantage of any suspect class. But in recognition of the fact that this Court has never heretofore held that wealth discrimination alone provides an adequate basis for invoking strict scrutiny, appellees have not relied solely on this contention: They also assert that the State’s system impermissibly interferes with the exercise of a “fundamental” right and that accordingly the prior decisions of this Court require the application of the strict standard of judicial review. Graham v. Richardson, 403 U. S. 365, 375-376 (1971) ; Kramer v. Union School District, 395 U. S. 621 (1969); Shapiro v. Thompson, 394 U. S. 618 (1969). It is this question — whether education is a fundamental right, in the sense that it is among the rights and liberties protected by the Constitution — which has so consumed the attention of courts and commentators in recent years.

**Rodriguez: education not a fundamental right**

> Education, of course, is not among the rights afforded explicit protection under our Federal Constitution. Nor do we find any basis for saying it is implicitly so protected. As we have said, the undisputed importance of education will not alone cause this Court to depart from the usual standard for reviewing a State’s social and economic legislation. It is appellees’ contention, however, that education is distinguishable from other services and benefits provided by the State because it bears a peculiarly close relationship to other rights and liberties accorded protection under the Constitution. Specifically, they insist that education is itself a fundamental personal right because it is essential to the effective exercise of First Amendment freedoms and to intelligent utilization of the right to vote. In asserting a nexus between speech and education, appellees urge that the right to speak is meaningless unless the speaker is capable of articulating his thoughts intelligently and persuasively. The “marketplace of ideas” is an empty forum for those lacking basic communicative tools. Likewise, they argue that the corollary right to receive information becomes little more than a hollow privilege when the recipient has not been taught to read, assimilate, and utilize available knowledge.

**Rodriguez: rational relationship**

> We need not rest our decision, however, solely on the inappropriateness of the strict-scrutiny test. A century of Supreme Court adjudication under the Equal Protection Clause affirmatively supports the application of the traditional standard of review, which requires only that the State’s system be shown to bear some rational relationship to legitimate state purposes. This case represents far more than a challenge to the manner in which Texas provides for the education of its children. We have here nothing less than a direct attack on the way in which Texas has chosen to raise and disburse state and local tax revenues. We are asked to condemn the State’s judgment in conferring on political subdivisions the power to tax local property to supply revenues for local interests. In so doing, appellees would have the Court intrude in an area in which it has traditionally deferred to state legislatures. This Court has often admonished against such interferences with the State’s fiscal policies under the Equal Protection Clause:

**Rodriguez: conclusion**

> In sum, to the extent that the Texas system of school financing results in unequal expenditures between children who happen to reside in different districts, we cannot say that such disparities are the product of a system that is so irrational as to be invidiously discriminatory. Texas has acknowledged its shortcomings and has persistently endeavored — not without some success — to ameliorate the differences in levels of expenditures without sacrificing the benefits of local participation. The Texas plan is not the result of hurried, ill-conceived legislation. It certainly is not the product of purposeful discrimination against any group or class. On the contrary, it is rooted in decades of experience in Texas and elsewhere, and in major part is the product of responsible studies by qualified people. In giving substance to the presumption of validity to which the Texas system is entitled, Lindsley v. Natural Carbonic Gas Co., 220 U. S. 61, 78 (1911), it is important to remember that at every stage of its development it has constituted a “rough accommodation” of interests in an effort to arrive at practical and workable solutions. Metropolis Theatre Co. v. City of Chicago, 228 U. S. 61, 69-70 (1913). One also must remember that the system here challenged is not peculiar to Texas or to any other State. In its essential characteristics, the Texas plan for financing public education reflects what many educators for a half century have thought was an enlightened approach to a problem for which there is no perfect solution. We are unwilling to assume for ourselves a level of wisdom superior to that of legislators, scholars, and educational authorities in 50 States, especially where the alternatives proposed are only recently conceived and nowhere yet tested. The constitutional standard under the Equal Protection Clause is whether the challenged state action rationally furthers a legitimate state purpose or interest. McGinnis v. Royster, 410 U. S. 263, 270 (1973). We hold that the Texas plan abundantly satisfies this standard.

**Rodriguez: disposition**

> Reversed.

### 8.2 Edgewood Independent School District v. Kirby ("Edgewood I"), 777 S.W.2d 391 (Tex. 1989), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Supreme Court of Texas
- Date: October 2, 1989 (HCAP metadata: decision_date 1989-10-02; head matter "Rehearing Denied Oct. 2, 1989")
- URL: https://static.case.law/sw2d/777/cases/0391-01.json (Harvard Caselaw Access Project, static.case.law; accessed 2026-12-18)
- Pinpoint: Opinion of Mauzy, J.; facts; "We hold" paragraph; relief paragraphs
- Note: HCAP prints no concurring or dissenting opinion for this case and no vote line; I do not state a vote. The opinion rests on art. VII, s. 1 and does not reach the equal-rights and due-course claims.

**Edgewood I: head matter (docket, dates)**

> EDGEWOOD INDEPENDENT SCHOOL DISTRICT et al., Petitioners, v. William KIRBY et al., Respondents.
>
> No. C-8353.
> Supreme Court of Texas.
> Oct. 2, 1989.

**Edgewood I: the issue and the procedural result**

> At issue is the constitutionality of the Texas system for financing the education of public school children. Edgewood Independent School District, sixty-seven other school districts, and numerous individual school children and parents filed suit seeking a declaration that the Texas school financing system violates the Texas Constitution. The trial court rendered judgment to that effect and declared that the system violates the Texas Constitution, article I, section 3, article I, section 19, and article VII, section 1. By a 2-1 vote, the court of appeals reversed that judgment and declared the system constitutional. 761 S.W.2d 859 (1988). We reverse the judgment of the court of appeals and, with modification, affirm that of the trial court.

**Edgewood I: share of funding**

> There are approximately three million public school children in Texas. The legislature finances the education of these children through a combination of revenues supplied by the state itself and revenues supplied by local school districts which are governmental subdivisions of the state. Of total education costs, the state provides about forty-two percent, school districts provide about fifty percent, and the remainder comes from various other sources including federal funds. School districts derive revenues from local ad valorem property taxes, and the state raises funds from a variety of sources including the sales tax and various severance and excise taxes.

**Edgewood I: disparities in wealth**

> There are glaring disparities in the abilities of the various school districts to raise revenues from property taxes because taxable property wealth varies greatly from district to district. The wealthiest district has over $14,000,000 of property wealth per student, while the poorest has approximately $20,000; this disparity reflects a 700 to 1 ratio. The 300,000 students in the lowest-wealth schools have less than 3% of the state’s property wealth to support their education while the 300,000 students in the highest-wealth schools have over 25% of the state’s property wealth; thus the 300,-000 students in the wealthiest districts have more than eight times the property value to support their education as the 300,000 students in the poorest districts. The average property wealth in the 100 wealthiest districts is more than twenty times greater than the average property wealth in the 100 poorest districts. Edge-wood I.S.D. has $38,854 in property wealth per student; Alamo Heights I.S.D., in the same county, has $570,109 in property wealth per student.

**Edgewood I: the Foundation School Program**

> The state has tried for many years to lessen the disparities through various efforts to supplement the poorer districts. Through the Foundation School Program, the state currently attempts to ensure that each district has sufficient funds to provide its students with at least a basic education. See Tex.Educ.Code § 16.002. Under this program, state aid is distributed to the various districts according to a complex formula such that property-poor districts receive more state aid than do property-rich districts. However, the Foundation School Program does not cover even the cost of meeting the state-mandated minimum requirements. Most importantly, there are no Foundation School Program allotments for school facilities or for debt service. The basic allotment and the transportation allotment understate actual costs, and the career ladder salary supplement for teachers is underfunded. For these reasons and more, almost all school district's spend additional local funds. Low-wealth districts use a significantly greater proportion of their local funds to pay the debt service on. construction bonds while High-wealth districts are able to use their funds to pay for a wide array of enrichment programs.

**Edgewood I: the constitutional text relied on**

> Article VII, section 1 of the Texas Constitution provides:

**Edgewood I: art. VII, s. 1 text as quoted**

> A general diffusion of knowledge being essential to the preservation of the liberties and rights of the people, it shall be the duty of the Legislature of the State to establish and make suitable provision for the support and maintenance of an efficient system of public free schools.

**Edgewood I: "efficient"**

> We conclude that, in mandating “efficiency,” the constitutional framers and ratifiers did not intend a system with such vast disparities as now exist. Instead, they stated clearly that the purpose of an efficient system was to provide for a “general diffusion of knowledge.” (Emphasis added.) The present system, by contrast, provides not for a diffusion that is general, but for one that is limited and unbalanced. The resultant inequalities are thus directly contrary to the constitutional vision of efficiency.

**Edgewood I: the holding**

> We hold that the state’s school financing system is neither financially efficient nor efficient in the sense of providing for a “general diffusion of knowledge” statewide, and therefore that it violates article VII, section 1 of the Texas Constitution. Efficiency does not require a per capita distribution, but it also does not allow concentrations of resources in property-rich school districts that are taxing low when property-poor districts that are taxing high cannot generate sufficient revenues to meet even minimum standards. There must be a direct and close correlation between a district’s tax effort and the educational resources available to it; in other words, districts must have substantially equal access to similar revenues per pupil at similar levels of tax effort. Children who live in poor districts and children who live in rich districts must be afforded a substantially equal opportunity to have access to educational funds. Certainly, this much is required if the state is to educate its populace efficiently and provide for a general diffusion of knowledge statewide.

**Edgewood I: legislature's role**

> Under article VII, section 1, the obligation is the legislature’s to provide for an efficient system. In setting appropriations, the legislature must establish priorities according to constitutional mandate; equalizing educational opportunity cannot be relegated to an “if funds are left over” basis. We recognize that there are and always will be strong public interests competing for available state funds. However, the legislature’s responsibility to support public education is different because it is constitutionally imposed. Whether the legislature acts directly or enlists local government to help meet its obligation, the end product must still be what the constitution commands — i.e. an efficient system of public free schools throughout the state. See Lee v. Leonard Indep. School Dist., 24 5.W.2d 449, 450 (Tex.Civ.App.—Texarkana 1930, writ ref'd). This does not mean that the state may not recognize differences in area costs or in costs associated with providing an equalized educational opportunity to atypical students or disadvantaged students. Nor does it mean that local communities would be precluded from supplementing an efficient system established by the legislature; however any local enrichment must derive solely from local tax effort.

**Edgewood I: local supplementation**

> Some have argued that reform in school finance will eliminate local control, but this argument has no merit. An efficient system does not preclude the ability of communities to exercise local control over the education of their children. It requires only that the funds available for education be distributed equitably and evenly. An efficient system will actually allow for more local control, not less. It will provide property-poor districts with economic alternatives that, are not now available to them. Only if alternatives are indeed available can a community exercise the control of making choices.

**Edgewood I: holding stated**

> Because we have decided that the school financing system violates the Texas Constitution’s “efficiency” provision, we need not consider petitioners’ other constitutional arguments. The Texas school financing system as set forth in the Texas Education Code, sections 16.001, et seq., and as implemented in conjunction with local school districts containing unequal taxable property wealth, is unconstitutional under article VII, section 1 of the Texas Constitution.

**Edgewood I: what the court did not order**

> Although we have ruled the school financing system to be unconstitutional, we do not now instruct the legislature as to the specifics of the legislation it should enact; nor do we order it to raise taxes. The legislature has primary responsibility to decide how best to achieve an efficient system. We decide only the nature of the constitutional mandate and whether that mandate has been met. Because we hold that the mandate of efficiency has not been met, we reverse the judgment of the court of appeals. The legislature is duty-bound to provide for an efficient system of education, and only if the legislature fulfills that duty can we launch this great state into a strong economic future with educational opportunity for all.

**Edgewood I: deadline**

> Because of the enormity of the task now facing the legislature and because we want to avoid any sudden disruption in the educational processes, we modify the trial court’s judgment so as to stay the effect of its injunction until May 1,1990. However, let there be no misunderstanding. A remedy is long overdue. The legislature must take immediate action. We reverse the judgment of the court of appeals and affirm the trial court’s judgment as modified.

**Edgewood I: footnote on the special session**

> . We note that the Governor has already called a special session of the legislature to begin November 14, 1989; the school finance problem could be resolved in that session.

### 8.3 Edgewood Independent School District v. Kirby ("Edgewood II"), 804 S.W.2d 491 (Tex. 1991), including the opinion on motion for rehearing, via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Supreme Court of Texas
- Date: January 22, 1991 (HCAP metadata: decision_date 1991-01-22)
- URL: https://static.case.law/sw2d/804/cases/0491-01.json (Harvard Caselaw Access Project, static.case.law; accessed 2026-12-18)
- Pinpoint: Opinion of Phillips, C.J., Parts I to IV; "Opinion on Motion for Rehearing"; footnotes
- Note: The HCAP file for 804 S.W.2d 491 holds one case with the main opinion, the rehearing opinion and three concurring opinions on rehearing (by Gonzalez, Gammage, and Doggett joined by Mauzy and Gammage, per HCAP). It does not give the date of the rehearing ruling and does not print a vote on the main opinion; I do not state either.

**Edgewood II: HCAP judges lines**

> Concurring opinions on motion for rehearing by GONZALEZ, and GAMMAGE, JJ. Concurring opinion on motion for rehearing by DOGGETT, J., joined by MAUZY and GAMMAGE, JJ.

**Edgewood II: the question and holding**

> We have previously held in this case that the state public school finance system violates article VII, section 1 of the Texas Constitution. 777 S.W.2d 391 (“Edgewood I”). Now we decide whether this violation remains following enactment of Senate Bill 1 by the 71st Legislature. We hold that it does.

**Edgewood II: history of the case**

> This action commenced in May 1984 when numerous school districts and individuals sought a judicial declaration that the state public school finance system was unconstitutional. After trial on the merits in 1987, the district court found that the system violated the Texas Constitution in several respects and enjoined the State from funding it after September 1, 1989, unless the Legislature repaired the constitutional defects by that date. The court of appeals reversed the district court’s judgment in December 1988. 761 S.W.2d 859. On October 2, 1989, this Court in Edgewood I reversed the judgment of the court of appeals and reinstated the injunction issued by the district court, but postponed its effect until May 1, 1990. On that date, state funding of public schools was to cease unless the Legislature conformed the system to the requirements of the Constitution. 777 S.W.2d 391.

**Edgewood II: Senate Bill 1 (June 7, 1990)**

> The district court extended the May 1 deadline to allow the Legislature to complete its work on what became Senate Bill 1, which the Governor signed into law June 7, 1990. Once Senate Bill 1 became law, plaintiffs returned to the district court seeking both a declaration that the system remained unconstitutional and an order enforcing the injunction affirmed by this Court in Edgewood I. After a lengthy hearing, the district court found that despite the changes in Senate Bill 1, the school finance system remained unconstitutional. Nevertheless, the district court vacated our injunction and denied any other injunctive relief or enforcement of this Court’s mandate. The district court stated in its judgment that it would not entertain requests for further relief until it became apparent that the Legislature would not adopt a constitutional school funding system to be implemented beginning September 1, 1991.

**Edgewood II: what S.B. 1 changed**

> Senate Bill 1 does make certain improvements in public school finance. It attempts to realize the long-articulated objective of assuring school districts substantially similar educational revenue for similar levels of local tax effort by providing for a wide array of biennial studies to detect deviations from fiscal neutrality and inform senior policy makers when increased state funding is required. These policy makers then recommend to the Legislature the amount of funds that should be allocated for public education for the succeeding biennium. Thus, for the first time, the system contains a mandate for biennial adjustment, based upon information from a battery of studies, with the intention of preventing the opportunity gap between poor and rich districts from re-widening each time legislative action narrows it.

**Edgewood II: what it left intact**

> However, Senate Bill 1 leaves essentially intact the same funding system with the same deficiencies we reviewed in Edge-wood I. Senate Bill 1 maintains the basic two-tiered education finance structure known as the Foundation School Program. The first tier is a basic allotment designed to enable all districts to provide a basic education to all pupils. Each district that taxes itself at or above a minimum level is guaranteed a certain base level of funding, composed of state and local revenue, per weighted student in average daily attendance. The second tier is the guaranteed yield or equalized enrichment tier, which is designed to equalize the ability of school districts to raise revenue to supplement their basic allotment. At this tier, all districts receive a guaranteed revenue per weighted student for each cent of local tax effort above the tier one minimum level. The State funds the difference between the guaranteed revenue and the amount each cent of local tax effort generates. If a district is so wealthy that each cent of tax effort generates more than the guaranteed revenue per weighted student, it receives no tier two revenue from the State. To maximize their entitlement to state funding under tiers one and two, Senate Bill 1 contains incentives for most school districts to set their effective local tax rates at or above a state-designated minimum level.

**Edgewood II: wealth gap after S.B. 1**

> 777 S.W.2d at 397. Even if the approach of Senate Bill 1 produces a more equitable utilization of state educational dollars, it does not remedy the major causes of the wide opportunity gaps between rich and poor districts. It does not change the boundaries of any of the current 1052 school districts, the wealthiest of which continues to draw funds from a tax base roughly 450 times greater per weighted pupil than the poorest district. It does not change the basic funding allocation, with approximately half of all education funds coming from local property taxes rather than state revenue. And it makes no attempt to equalize access to funds among all districts. By limiting the funding formula to districts in which 95% of the students attend school, the Legislature excluded 132 districts which educate approximately 170,-000 students and harbor about 15% of the property wealth in the state. A third of our students attend school in the poorest districts which also have about 15% of the property wealth in the state. Consequently, after Senate Bill 1, the 170,000 students in the wealthiest districts are still supported by local revenues drawn from the same tax base as the 1,000,000 students in the poorest districts.

**Edgewood II: the holding on S.B. 1**

> These factors compel the conclusion as a matter of law that the State has made an unconstitutionally inefficient use of its resources. The fundamental flaw of Senate Bill 1 lies not in any particular provisions but in its overall failure to restructure the system. Most property owners must bear a heavier tax burden to provide a less expensive education for students in their districts, while property owners in a few districts bear a much lighter burden to provide more funds for their students. Thus, Senate Bill 1 fails to provide “a direct and close correlation between a district’s tax effort and the educational resources available to it.” 777 S.W.2d at 397.

**Edgewood II: tax rates and a uniform tax base**

> To be efficient, a funding system that is so dependent on local ad valorem property taxes must draw revenue from all property at a substantially similar rate. The present system does not do so. For example, if the Glen Rose ISD in Somerville County main-tamed its 1989-90 tax rate of 25.3 cents per one hundred dollars of valuation, it would generate over $9500 this year for each of its 1170 students. If the property within Glen Rose were taxed at the same 91 cent rate that districts must impose this year under Senate Bill 1 to maximize the funding they receive from the State, that property would generate an additional $28 million. Similarly, if the property within Highland Park ISD in Dallas County were taxed at that level, it would generate an additional $18 million this year. The property within Iraan-Sheffield ISD in Pecos County would generate an extra $14 million. These examples illustrate the degree to which the current system insulates concentrated areas of property wealth from being taxed to support the public schools. The result is that substantial revenue is lost to the system. If the property in these and similar districts were taxed at substantially the same rate as the rest of the property in the state, the system could have hundreds of millions of additional dollars at its disposal. Whether this additional revenue were used to increase the attainable equalized funding level, ease the State’s burden, ór lower the tax rate each district must impose, the system would be made more efficient simply by utilizing the resources in the wealthy districts to the same extent that the remainder of the state’s resources are utilized.

**Edgewood II: consolidation and the number of districts**

> There are vast inefficiencies in the structure of the current system. With 1052 school districts, some having as few as two students, and with up to twenty districts within a single county, duplicative administrative costs are unavoidable. Consolidation of school districts is one available avenue toward greater efficiency in our school finance system.

**Edgewood II: tax base consolidation**

> Another approach to efficiency is tax base consolidation. Senate Bill 1 expressly provides that future legislatures may use other methods to achieve fiscal neutrality, including “redefining the tax base.” Tex. Educ.Code § 16.001(d). We disagree with the district court’s observation that this option “appears to run afoul of certain constitutional provisions related to taxation.” The district court was apparently concerned that consolidation of tax bases violated this Court’s opinion in Love v. City of Dallas, 120 Tex. 351, 40 S.W.2d 20 (1931). In that case, we held that the City of Dallas could not be compelled to educate high school students who resided outside of the school district, which the city then operated. The decision rested in part upon our interpretation of article VII, section 3 of the Constitution, which we said “contemplates that districts shall be organized and taxes levied for the education of scholastics within the districts.” Id. at 367, 40 S.W.2d at 27 (emphasis added). We also said that “the necessary implication from the constitutional provision is that the Legislature cannot compel one district to construct buildings and levy taxes for the education of nonresident pupils.” Id. {emphasis added).

**Edgewood II: Legislature's authority over districts**

> Article VII of the Constitution accords the Legislature broad discretion to create school districts and define their taxing authority. The Constitution does not present a barrier to the general concept of tax base consolidation, and nothing in Love prevents creation of school districts along county or other lines for the purpose of collecting tax revenue and distributing it to other school districts within their boundaries. While consolidating tax bases may not alone assure substantially equal access to similar revenues, the district court erred in concluding that it is constitutionally prohibited.

**Edgewood II: the court's role**

> We do not undertake lightly to strike down an act of the Legislature. We are mindful of the very serious practical and historical difficulties which attend the Legislature in devising an efficient system, and we recognize the efforts of the legislative and executive departments to achieve this goal. We do not prescribe the means which the Legislature must employ in fulfilling its duty. Nor do we suggest that an efficient funding system will, by itself, solve all of the many challenges facing public education in Texas today. Nevertheless, our duty is plain: we must measure the public school finance system by the standard of efficiency ordained by the people in our Constitution. The test for whether a system meets that standard is set forth in our opinion in Edgewood I. 777 S.W.2d at 397-98. Under that standard, we therefore hold as a matter of law that the public school finance system continues to violate article VII, section 1 of the Constitution.

**Edgewood II: deadline (April 1, 1991)**

> We therefore direct the district court to vacate that portion of its judgment which vacates the injunction affirmed by this Court in Edgewood I. Because the deadlines set by that injunction have passed, we must modify those deadlines. However, the need for an efficient system remains as compelling today as it was when we last visited this issue, at which time we stated: “A remedy is long overdue. The legislature must take immediate action.” 777 S.W.2d at 399. Balancing the need for immediate action against the realities of the legislative process, and desiring to avoid or minimize disruption of the educational process, we stay the effect of the injunction until April 1,1991. The district court is directed not to extend this deadline or to modify this injunction.

**Edgewood II: footnote: the S.B. 1 veto and special sessions**

> . We noted when we issued our opinion in Edgewood I that the Governor had called the Legislature into special session beginning November 14, 1989. 777 S.W.2d at 399 n. 8. The school funding system was not included in the call, however, until the third special session of the Legislature, which began February 27, 1990. That session adjourned without adopting corrective legislation, as did the fourth special session, which immediately followed and adjourned on May 1, 1990. At the fifth special session, which began May 2, 1990, a school finance bill was passed by both houses of the Legislature but was vetoed by the Governor on May 22, 1990. Tex.S.B. 1, SJ. of Tex., 71st Leg., 5th C.S. 145 (1990). Senate Bill 1 was enacted during the sixth special session.

**Edgewood II, on rehearing: the request**

> On motion for rehearing, plaintiff-intervenors request that we modify our opinion to overrule Love v. City of Dallas, 120 Tex. 351, 40 S.W.2d 20 (1931), or interpret that case “in a manner that would permit the [state-wide] recapture of local ad valorem revenues for purposes of equalization.” We believe Love is sound and decline to overrule or modify it. Moreover, the interpretation requested by plaintiff-in-tervenors would violate the Texas Constitution. Accordingly, we overrule the motion for rehearing.

**Edgewood II, on rehearing: Love v. City of Dallas**

> In Love, this Court held that the City of Dallas could not be compelled to educate students who resided outside of the city’s school district. We held that article VII, section 3 of our Constitution only “contemplates that districts shall be organized and taxes levied for the education of scholastics within the districts.” 120 Tex. at 367, 40 S.W.2d at 27. Focusing on the Legislature’s power to create school districts and define their taxing authority, we noted in this opinion that, consistent with Love and contrary to the district court’s suggestion, tax base consolidation could be achieved through the creation of new school districts. We said these school districts could be organized along county or other lines and could be given the authority to generate local property tax revenue for all of the other school districts within their boundaries.

**Edgewood II, on rehearing: statewide recapture**

> Plaintiff-intervenors now urge us to go further. They argue that all school districts are mere creatures of the state, and “in reality, all taxes raised at the local level are indeed State taxes subject to state-wide recapture for purposes of equalization.” Their position raises the question of whether the Legislature may constitutionally authorize school districts to generate and spend local taxes to enrich or supplement an efficient system. Because the Constitution does permit such enrichment, without equalization, local taxes cannot be considered “State taxes subject to state-wide recapture.”

**Edgewood II, on rehearing: state and local taxes**

> Our Constitution clearly recognizes the distinction between state and local taxes, and the latter are not mere creatures of the former. The provision that “[n]o State ad valorem taxes shall be levied upon any property in this State,” Tex. Const. ART. VIII, § 1-e, prohibits the Legislature from merely recharacterizing a local property tax as a “state tax.” Article VII, section 3, however, states that “the Legislature may authorize an additional ad valorem tax to be levied and collected within all school districts heretofore formed or hereafter formed, for the further maintenance of public free schools, and for the erection and equipment of school buildings therein.” Tex. Const, art. VII, § 3 (emphasis added). These constitutional provisions mandate that local tax revenue is not subject to state-wide recapture.

**Edgewood II, on rehearing: the primary obligation**

> This conclusion highlights the basic constitutional distinction between the State’s primary obligation and the local districts’ secondary contributions. The current system remains unconstitutional not because any unequalized local supplementation is employed, but because the State relies so heavily on unequalized local funding in attempting to discharge its duty to “make suitable provision for the support and maintenance of an efficient system of public free schools.” Tex. Const, art. VII, § l. Once the Legislature provides an efficient system in compliance with article VII, section 1, it may, so long as efficiency is maintained, authorize local school districts to supplement their educational resources if local property owners approve an additional local property tax.

**Edgewood II, on rehearing: disposition**

> Because the relief sought by plaintiff-in-tervenors would violate the Constitution, their motion for rehearing is overruled. This Court will entertain no further motions for rehearing in this cause. Tex.R. App.P. 190(d).

**Edgewood II, on rehearing: footnote on the injunction date**

> . In their response to the motion for rehearing, defendant-intervenors express concern that if the Legislature fails to enact a constitutional school finance bill by April 1, 1991, our injunction will preclude the State from honoring its obligations as the guarantor of bonds issued by local school districts. These concerns are unfounded. We adopt the language of the trial court's original order in this regard, modifying the September 1, 1990, date in that portion of the order to September 1, 1991. Our deadline of April 1, 1991, for legislative action remains unchanged.

### 8.4 Carrollton-Farmers Branch Independent School District v. Edgewood Independent School District ("Edgewood III"), 826 S.W.2d 489 (Tex. 1992), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Supreme Court of Texas
- Date: January 30, 1992 (HCAP metadata: decision_date 1992-01-30)
- URL: https://static.case.law/sw2d/826/cases/0489-01.json (opinion) and https://static.case.law/sw2d/826/cases/0488-01.json (the court's Judgment, 826 S.W.2d 488) (Harvard Caselaw Access Project, static.case.law; accessed 2026-12-18)
- Pinpoint: Opinion of Gonzalez, J. (direct appeal); Parts I to VI; the Judgment
- Note: The separate HCAP file at 826 S.W.2d 488 holds the Judgment page (quoted below). HCAP lists a concurring-in-part-and-dissenting opinion by Cornyn, one by Gammage, and a dissent by Doggett (joined by Mauzy); it does not give a count of the majority. The opinion's holding is on art. VIII, s. 1-e and art. VII, s. 3, not art. VII, s. 1.

**Edgewood III: HCAP judges lines**

> Concurring and dissenting opinions by CORNYN and GAMMAGE, JJ. Dissenting opinion by DOGGETT, J., joined by MAUZY, J. MAUZY, J., joins in this dissent.

**Edgewood III: the question**

> We are again called upon to determine whether the state public school finance system violates the Texas Constitution. Article VII, section 1 of the Texas Constitution gives the Legislature the duty “to establish and make suitable provision for the support and maintenance of an efficient system of public free schools.” We have twice recently held that the state public school system, because of the way in which it is financed, is not “efficient” as required by this provision of the Constitution. Edgewood Indep. Sch. Dist. v. Kirby, 777 S.W.2d 391, 398 (Tex.1989) [“Edgewood I”], 804 S.W.2d 491, 498 (Tex.1991) [“Edgewood II”]. To try to cure the system’s constitutional infirmity, the Seventy-Second Legislature enacted Senate Bill 351, as amended by House Bill 2885 (“Senate Bill 351”), making various changes in the school finance scheme. At issue before us now is whether the method prescribed by this statute violates other provisions of the Texas Constitution.

**Edgewood III: the challenges**

> Appellants, composed of numerous school districts and individual citizens, challenge the constitutionality of the school finance system devised by Senate Bill 351 on three grounds: (1) that it levies a state ad valorem tax in violation of article VIII, section 1-e; (2) that it levies an ad valorem tax without approval of the voters in violation of article VII, section 3; and (3) that it creates county education districts (“CEDs”) in violation of article VII, section 3 and article III, sections 56 and 64(a). Appellees include the State of Texas, certain CEDs created by Senate Bill 351, and other interested school districts and individual citizens. In this proceeding, all appellees are aligned with the State in defending Senate Bill 351 against the challenges by appellants.

**Edgewood III: history of the finance system, 1949**

> Public school finance was comprehensively overhauled in 1949 by the enactment of the Gilmer-Aikin Bills. These statutes created the Minimum Foundation Program as the basic vehicle for allocating school funds and envisioned a guaranteed minimum amount of resources per student, with roughly 80 percent of the funds for the program to come from the State and only 20 percent to come from local tax bases. The exact amount of funds each district would receive from the State was dependent on a formula designed to measure each county’s ability to contribute towards the share of the program for the school districts within its boundaries, or its “local fund assignment.” The local fund assignment was deducted from the guaranteed allotment, and the State made up the difference. No district was required to raise any revenue; each district would receive its share of state funds as determined by the formula, regardless of whether the district actually raised its portion of the local fund assignment. Once a district met its local fund assignment obligation, it was free to add additional funds to enrich its educational programs. Hobby & Walker, supra, 28 HARV.J.LEG. at 382. Support of schools by local taxes was thus encouraged but not mandated.

**Edgewood III: S.B. 351 created county education districts**

> The Legislature responded with Senate Bill 351. Senate Bill 351 retains the same historical reliance upon local ad valorem taxes to fund most of the state cost of education. To ameliorate disparities among school districts due to local property wealth, Senate Bill 351 creates 188 county education districts. Most of these CEDs consist of school districts in a single county, although some of them include school districts in more than one county. Tex. Educ.Code § 20.941. CEDs have only tax functions; they perform no educational duties. They employ no teachers, provide no classrooms, and educate no children. CEDs do not even determine their own tax rate. That rate is effectively prescribed by statute. Id. at § 16.252(a). The CEDs’ sole function is to levy, collect, and distribute property taxes as directed by the Legislature. Id. at § 20.942.

**Edgewood III: S.B. 351 summarized**

> The complex provisions of Senate Bill 351 may be summarized as follows. Senate Bill 351 still provides a two-tiered program. The first tier “guarantees sufficient financing for all school districts to provide a basic program of education that meets accreditation and other legal standards.” Tex.Educ. Code § 16.002(b). To this end, the statute entitles each district to a basic allotment for each student, which increases from $2200 for the 1991-1992 school year to $2800 for the 1994-1995 school year. Id. at § 16.101. This basic allotment, in addition, is subject to adjustment, e.g., for the district’s local “cost of education,” and supplementation by “special allotments” for matters ranging from special education to “technology funds.” Id. at §§ 16.102-104 (cost of education, small districts, and sparsity); §§ 16.151-160 (special, compensatory, vocational, and bilingual education students; gifted and talented students; transportation costs; career ladder supplements; technology funds). Each district is guaranteed these basic and special allotments.

**Edgewood III: the county education district tax**

> Senate Bill 351, however, mandates that each CED shall raise for this first tier an assigned “local share,” defined as the product of a specified tax rate and the taxable value of property within the CED. The tax rate per hundred dollars of valuation is set for each school year: $0.72 for 1991-92, $0.82 for 1992-1993, $0.92 for 1993-1994, and $1.00 thereafter. Tex.Educ.Code § 16.-252; see also Id. at § 11.86 (“Determination of School District Property Values”). Senate Bill 351 also commands that each CED “shall levy” an ad valorem tax at a rate sufficient to collect its assigned local share. Id. at § 20.945. The commissioner of education notifies each CED of the amount due each component school district under the statute and sets the schedule for distributions. Id. at § 16.501-.502.

**Edgewood III: art. VIII, s. 1-e**

> Article VIII, section 1-e of the Texas Constitution states: “No State ad valo-rem taxes shall be levied upon any property within this State.” Appellants contend that the taxes which the CEDs are required by Senate Bill 351 to levy are state ad valorem taxes prohibited by this provision. We agree.

**Edgewood III: the tax is mandated**

> Senate Bill 351 mandates the tax CEDs levy. No CED may decline to levy the tax. The tax rate for all CEDs is predetermined by Senate Bill 351. No CED can tax at a higher rate or a lower rate under any circumstances. Indeed, the very purpose of the CEDs is to levy a uniform tax statewide. The distribution of the proceeds is set by Senate Bill 351. No CED has any discretion to distribute tax proceeds in any manner except as required by statute. Every function of the CEDs is purely ministerial. See Letter from John Hannah, Jr., Texas Secretary of State, to Assistant Attorney General, United States Department of Justice, Voting Section (May 3,1991). If the State mandates that a tax be levied, sets the rate, and prescribes the distribution of the proceeds, the tax is a state tax, regardless of the instrumentality which the State may choose to use.

**Edgewood III: when a tax is a state tax**

> An ad valorem tax is a state tax when it is imposed directly by the State or when the State so completely controls the levy, assessment and disbursement of revenue, either directly or indirectly, that the authority employed is without meaningful discretion. How far the State can go toward encouraging a local taxing authority to levy an ad valorem tax before the tax becomes a state tax is difficult to delineate. Clearly, if the State merely authorized a tax but left the decision whether to levy it entirely up to local authorities, to be approved by the voters if necessary, then the tax would not be a state tax. The local authority could freely choose whether to levy the tax or not. To the other extreme, if the State mandates the levy of a tax at a set rate and prescribes the distribution of the proceeds, the tax is a state tax, irrespective of whether the State acts in its own behalf or through an intermediary. Between these two extremes lies a spectrum of other possibilities. If the State required local authorities to levy an ad valorem tax but allowed them discretion on setting the rate and disbursing the proceeds, the State’s conduct might not violate article VIII, section 1-e. It is difficult, perhaps impossible, to define for every conceivable hypothetical precisely where along this continuum such taxes become state taxes. Therefore, if the Legislature, in an effort to remedy Senate Bill 351 with as few changes as possible, chose to inject some additional element of leeway in the assessment of the CED tax, it is impossible to say in advance whether that element would remove the tax from the prohibition of article VIII, section 1-e. Each case must necessarily turn on its own particulars. Although parsing the differences may be likened to dancing on the head of a pin, it is the Legislature which has created the pin, summoned the dancers, and called the tune. The Legislature can avoid these constitutional conundra by choosing another path altogether.

**Edgewood III: conclusion on s. 1-e**

> In sum, we conclude that the tax mandated by Senate Bill 351 is a state ad valorem tax prohibited by article VIII, section 1-e of the Constitution.

**Edgewood III: voter approval (art. VII, s. 3)**

> Independently of their argument based upon article VIII, section 1-e, appellants argue that Senate Bill 351 violates article VII, section 3, because the CEDs levy a tax without first gaining the approval of the affected voters. Appellees counter that local taxes may be levied under article VII, section 3 without voter approval, or alternatively, that article VII, section 3-b excuses the voting requirement because Senate Bill 351 has “consolidated” school districts. We consider first the article VII, section 3 argument, and then the article VII, section 3-b argument.

**Edgewood III: relation to Edgewood II and statewide recapture**

> Id. By holding that the State could not reclassify a local tax to be a state tax, the court did not authorize the State to call a state tax a local tax. In disapproving statewide recapture of local taxes, we did not approve the state-mandated local taxes levied by CEDs under Senate Bill 351. The latter mechanism was not considered in Edgewood II.

**Edgewood III: the Legislature's committee statement on recapture**

> The chairman stated in an earlier proceeding: “I think almost everybody is now of a mind that it will require constitutional revision to allow recapture, redistribution, and kind of state-wide equalization plan where you take money from one district and use it in another.” Hearings of Senate Education Committee on Senate Bill 351, Tex.S.B. 351, 72nd Leg., R.S., 9 (Feb. 13, 1991). The conference committee chairman also stated: “[D]o you truly believe the Supreme Court of the State of Texas has the guts to shut the school system down? ... Well, I want to state here publicly and send them a message across there, I don’t believe they have the guts to do it.... The question is whether we have the guts to challenge the Supreme Court to shut the schools down.” Hearings of Conference Committee on Senate Bill 351, Tex.S.B. 351, 72nd Leg., R.S., 16-26 (Mar. 7, 1991) (Tr. 345-355).

**Edgewood III: the remedy and the June 1, 1993 deadline**

> Accordingly, we hold Senate Bill 351 invalid, but defer the effect of this ruling so as not to interfere with the collection of all 1991 and 1992 CED taxes. Our ruling is not to be used as a defense to the payment of any such taxes. We extend the Legislature a longer period in which to act that it may have sufficient time to consider all options fully. We do not, however, encourage it to exhaust the time we have allotted. The Governor may well consider that the best interests of the people require that the Legislature be called immediately into session to adopt a constitutional school finance plan for the coming school year. Legislators, too, may believe that the best interests of their constituents mandate immediate action. We simply urge the other two branches of government not to delay. We require only that corrective measures be adopted before the 1993-1994 school year, specifically by June 1, 1993. To assure enforcement of this deadline, we modify the injunction previously issued by the 250th District Court as set out in the footnote.

**Edgewood III: summary of holding**

> In summary, we hold that the public school finance system enacted under Senate Bill 351 levies a.state ad valorem tax in violation of article VIII, section 1-e, and levies an ad valorem tax without an election in violation of article VII, section 3 of the Texas Constitution. However, we defer the effect of our ruling as stated in part VI C of this opinion, and direct the Judge presiding in Cause No. 362,516-A, docketed in the 250th District Court, Travis County, Texas, to re-issue the injunction previously issued, (see footnote 42 of this opinion and Edgewood II, 804 S.W.2d at 498, n. 16,) as modified in this opinion. The causes are remanded to the respective courts for further proceedings consistent with this opinion.

**Edgewood III: Judgment (826 S.W.2d 488), HCAP**

> THE SUPREME COURT OF TEXAS, having heard this cause on five direct appeals which were consolidated for argument and disposition to wit: Cause No. D-1469, Carrollton-Farmers Branch Independent School District et al. v. Edge wood Independent School District et al., Cause No. D-1477, Andrews Independent School District et al. v. Edgewood Independent School District et al., and Cause No. D-1560, Highland Park Independent School District et al. v. Edgewood Independent School District et al, from the 250th District Court in Travis County, Texas; Cause No. D-1493, Dan McCarty and Charles Sanderson v. County Education District # 21, Amos G. Elder, and William H. Jones, from the 18th District Court in Somervell County, Texas; Cause No. D-1544, Eliodoro Reyes et al. v. Mitchell County Education District, Dwayne Harris, Robert Dale Finley and Warren Zant, from the 32nd District Court in Mitchell County, Texas; and the Court having considered the original record, briefs, and the argument of counsel, is of the opinion that the state public school finance system embodied in the enactment by the 72nd Legislature of Senate Bill 351, as amended by House Bill 2885, (Act of April 11,1991, 72nd Leg., R.S., ch. 20, 1991 Tex.Gen.Laws 381, amended by Act of May 27, 1991, 72nd Leg., R.S., ch. 391, 1991 Tex.Gen.Laws 1475) violates article VIII, section 1-e, and article VII, section 3, of the Texas Constitution.
>
> IT IS THEREFORE ORDERED, in accordance with the Court’s opinion, that:
>
> 2) The Judge presiding in Cause No. 362,516-A, docketed in the 250th District Court, Travis County, Texas, reissue the injunction previously issued in Edgewood I & II, as modified by this Court’s opinion;

### 8.5 Edgewood Independent School District v. Meno ("Edgewood IV"), 893 S.W.2d 450 (Tex. 1995), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Supreme Court of Texas
- Date: January 30, 1995 (HCAP metadata: decision_date 1995-01-30)
- URL: https://static.case.law/sw2d/893/cases/0450-02.json (Harvard Caselaw Access Project, static.case.law; accessed 2026-12-18)
- Pinpoint: Opinion of Cornyn, J.; Part II (S.B. 7 described); Part IV.B to IV.D (state tax; Love; lending of credit); final paragraph
- Note: HCAP's judges line: Cornyn delivered the opinion, joined by Phillips, C.J., and Gonzalez, Hightower and Gammage; Hecht, Enoch and Owen joined in Parts I, II, III, V, VI and VII (quoted below). Enoch and Hecht (joined by Owen) filed opinions concurring in part and dissenting in part; Spector dissented (author names from HCAP).

**Edgewood IV: HCAP judges lines**

> in which PHILLIPS, Chief Justice, ''and GONZALEZ, HIGHTOWER and GAMMAGE, Justices, joined. HECHT, ENOCH and OWEN, Justices, joined in Parts I, II, III, V, VI and VII.

**Edgewood IV: the history and S.B. 351**

> The Legislature then passed Senate Bill 351, which created 188 county education districts (CEDs) to carry out taxing functions. Numerous school districts and individuals challenged the constitutionality of the new finance structures. This Court sustained two of those challenges, holding that Senate Bill 351 levied a state ad valorem tax in violation of article VIII, section 1-e of the Texas Constitution, and that it levied an ad valorem tax without an election in violation of article VII, section 3 of the Texas Constitution. Carrollton-Farmers Branch Indep. Sch. Dist. v. Edgewood Indep. Sch. Dist., 826 S.W.2d 489, 524 (Tex.1992) (Edgewood III). Once again, we directed the district court to reissue its injunction, as modified to give the Legislature time to act. Id. at 523 & n. 42, 524.

**Edgewood IV: after Edgewood III**

> The Legislature’s first response to Edge-wood III was to propose a constitutional amendment that would have authorized the creation of CEDs with limited authority to levy, collect, and distribute ad valorem taxes. See Tex.S.J.Res. 7, 73rd Leg., R.S., 1993 Tex.Gen. Laws 5560. When the voters rejected that measure, the Legislature passed Senate Bill 7.

**Edgewood IV: S.B. 7, tier one**

> Like the systems reviewed in our previous opinions, Senate Bill 7 provides a two-tiered education finance structure known as the Foundation School Program. The stated purpose of Tier 1 is to guarantee “sufficient financing for all school districts to provide a basic program of education that meets accreditation and other legal standards.” Tex. Educ.Code § 16.002(b). For each student in average daily attendance, a district is entitled to a basic allotment of $2,300, which is subject to various adjustments and special allotments to reflect variations in actual cost. Tex.Educ.Code § 16.101. To be eligible for the program, a district must raise its local share of funding, defined as the amount produced when an effective tax rate of $0.86 per $100 valuation is applied to the taxable value of property in the district for the prior tax year. Tex.Educ.Code § 16.252. To the extent that an $0.86 effective tax rate fails to' produce the adjusted allotment from the district’s own tax base, the State makes up the difference. Tex.Educ.Code § 16.254.

**Edgewood IV: S.B. 7, tier two**

> Tier 2 comprises a guaranteed yield system, the stated purpose of which is “to provide each school district with the opportunity to supplement the basic program at a level of its own choice and with access to additional funds for facilities.” Tex.Educ.Code § 16.301. For every cent of additional tax effort beyond the $0.86 required for Tier 1, the State guarantees a yield of $20.55 per weighted student. Tex.Educ.Code § 16.302. To the extent that an additional cent of tax effort fails to yield that amount from the district’s own tax base, the State makes up the difference. Tex.Educ.Code § 16.254. The yield guarantee applies only to $0.64 of tax effort beyond the $0.86 required for Tier 1, so no Tier 2 funds are provided for any effective tax rates exceeding $1.50. Tex. Educ.Code § 16.303.

**Edgewood IV: the $280,000 cap and the five options**

> While this two-tiered structure is, for the most part, carried forward from prior systems, Senate Bill 7 does contain a significant new feature: it imposes a cap on a school district’s taxable property at a level of $280,-000 per student. Tex.Educ.Code § 36.002. Every year, the Commissioner of Education must review the tax base per student of every school district in the state, and any district exceeding the $280,000 cap may elect one or more of the following actions to bring its taxable property within the cap:

**Edgewood IV: the five options (listed)**

> (1) consolidation with another district;
> (2) detachment of territory;
> (3) purchase of average daily attendance credit;
> (4) contracting for the education of nonresident students; or
> (5) tax base consolidation with another district.

**Edgewood IV: voter approval and the Commissioner's duty**

> Tex.Educ.Code §§ 36.003, .004. Options 1 and 2 may be exercised by agreement between districts; options 3, 4, and 5 require voter approval. Tex.Educ.Code §§ 36.031, .061, .096, .122, .154.

**Edgewood IV: what happens if a district does not act**

> If a district fails to successfully exercise one or more of the five options by a certain deadline, the Commissioner of Education must detach property from the district and annex it to another district. Tex.Educ.Code § 36.004(b). If the detachment will not sufficiently reduce the district’s taxable property, the Commissioner must consolidate the district with one or more other districts. Id.

**Edgewood IV: phase-in**

> The $280,000 cap is not effective immediately. To mitigate the impact on the wealthiest districts, Senate Bill 7 provides for a three-year phase-in period during which districts are allowed to keep some property in excess of $280,000 per student. Tex.Educ. Code § 36.002. Specifically, the bill allows districts to retain as much property as is necessary to keep operations and maintenance revenues at the 1992-93 level at a tax rate of $1,375 in 1993-94 and $1.50 in 1994-95 and 1995-96. Id.

**Edgewood IV: the change in the wealth ratio**

> Under the system established by Senate Bill 7, this picture has changed dramatically. Instead of a 700-to-l ratio between the richest and poorest districts, there is now a 28-to-1 ratio. Furthermore, the $20.55 yield guarantee within Tier 2 effectively reduces this ratio further. The State meets its constitutional duty to provide a general diffusion of knowledge through funding provided by Tiers 1 and 2, and the disparity in access to funds within these tiers is 1.36-to-l. Children who live in property-poor districts and children who live in property-rich districts now have substantially equal access to the funds necessary for a general diffusion of knowledge. Thus, we hold that Senate Bill 7 is efficient under article VII, section 1 of the Texas Constitution.

**Edgewood IV: rate limits and a state tax**

> The property-rich districts are correct, however, that Senate Bill 7 does, to some extent, limit the districts’ discretion in choosing a tax rate by imposing minimum and maximum tax rates; however, the imposition of such limits does not render Senate Bill 7 unconstitutional. Districts are still free to set a tax rate within a range, which includes, for some districts, a maximum rate of $2.00 under article 2784g. Although financial incentives for property-poor districts and the desire to maintain previous levels of revenue in the property-rich districts may encourage districts to tax at the maximum allowable rate, the State in no way requires them to do so. Thus, the State’s imposition of such limits does not presently “so completely [control] the levy, assessment, and disbursement of revenue, either directly or indirectly, that the [district] is without meaningful discretion.” See Edgewood III, 826 S.W.2d at 502.

**Edgewood IV: not a state tax (control)**

> Taken together, these restrictions do not at this time approach the level of control exercised in Senate Bill 351, which set uniform tax rates and prescribed the distribution of all tax proceeds. We accordingly conclude that the State’s control under Senate Bill 7 is not presently so great as to fall within the prohibition of article VIII, section 1-e.

**Edgewood IV: reliance on local taxes is not a state tax**

> The Stafford appellants emphasize the Legislature’s heavy reliance on local ad valorem taxes and urge that the use of such taxes to fulfill a state obligation amounts to the imposition of a state tax. We recognized in Edgewood III that the framers and ratifiers of article VIII, section 1-e “specifically-intended to eliminate the state ad valorem tax as a source of funds for public education.” 826 S.W.2d at 502. We did not, however, hold that local taxes supporting education would automatically be considered state taxes. To the contrary, we left to the Legislature the question of what part local revenue should play in funding education, noting that the Constitution “contains no specific requirement that public education be funded completely with state revenue.” Id. at 503. Thus, we hold that the State’s reliance on local ad valorem taxes does not amount to the imposition of a state tax.

**Edgewood IV: Love v. City of Dallas**

> Senate Bill 7 does not violate the principles set forth in Love. The Bill does not compel any district to pay for the education of nonresident students. A district with wealth in excess of $280,000 per student may choose any of three options to avoid paying for the education of nonresidents: it may consolidate with another district (option 1); detach a portion of its territory (option 2); or consolidate its tax base with that of another district (option 5). Even if it fails to choose such an option, it still will not be compelled to pay for the education of nonresidents; the Commissioner of Education will either detach a portion of its property or consolidate it with another district. In any of these circumstances, no school property or funds leave the district; rather, the district is simply reconfigured by authority of the Legislature’s “free hand in establishing independent school districts,” discussed in Part IV. Love itself recognized the Legislature’s discretion to “abolish school districts or enlarge or diminish their boundaries, or increase or modify or abrogate their powers.” Love, 40 S.W.2d at 26.

**Edgewood IV: the options as choices**

> Like the High School Tuition Law, Senate Bill 7 allows taxpayers to choose, at their discretion, to pay for the education of nonresident students. Option 3 allows a district to reduce its property wealth by purchasing average daily attendance credit, while option 4 allows it to contract for the education of nonresident students. Both options require approval by the voters of the district.

**Edgewood IV: unconstitutional conditions argument**

> The property-rich districts argue that the selection of a wealth-reducing option is not a free choice at all, because the various alternatives are all undesirable. Thus, invoking the doctrine of unconstitutional conditions, the property-wealthy districts assert that Senate Bill 7 represents an unlawful attempt to force voters to surrender their constitutional rights under Love. This argument suffers from two defects. First, it finds a “constitutional right” where none exists. Article VII, section 3 does not create any “rights.” It only authorizes the Legislature to establish school districts and to empower the districts to levy taxes for specific purposes. The school districts’ rights, to the extent they exist, are derived solely from the statutes that the Legislature may enact under the authority granted in section 3.

**Edgewood IV: right to tax property over the cap**

> Second, assuming such rights did exist, the school districts do not have the right to spend tax revenue derived from property in excess of the $280,000 cap. Under Senate Bill 7, the Legislature has effectively withdrawn the school districts’ right to tax property values in excess of the cap. If the Legislature gives districts the right to tax in the first place, it is certainly within the Legislature’s power to limit such authority. There is clearly some tension between school districts’ interest in retaining locally-generated funds and the Legislature’s interest in fulfilling its constitutional duty to establish an efficient system of public schools through local taxation. That tension must be resolved, though, in a manner that allows the Legislature to fulfill its obligation:

**Edgewood IV: why the system could not be efficient without access to the wealth**

> Mumme v. Marrs, 120 Tex. 383, 40 S.W.2d 31, 36 (1931). For the reasons discussed in our prior opinions, the Texas finance system under Senate Bill 7 could not be efficient as long as it denied access to the pools of wealth concentrated in the wealthiest districts. With that fact in view, we decline to hold that the access Senate Bill 7 allows to such wealth violates Love.

**Edgewood IV: no grant of public funds**

> Chapter 36 of the Texas Education Code, as amended by Senate Bill 7, does not authorize the use of public funds for private purposes, or any gratuitous grant of public funds. When a district with wealth in excess of $280,000 per student chooses to reduce its wealth through either option 3 (purchasing of average daily attendance credits) or option 4 (contracting for the education of nonresident students), some funds must be transferred outside the district. See Tex.Eduo.Code §§ 36.094, .121. Such a transfer, however, is not for private purposes, nor is it a gratuity; rather, it is the price the voters in the school district choose to pay for the preservation of the district’s current boundaries. A transfer of funds for a public purpose, with a clear public benefit received in return, does not amount to a lending of credit or grant of public funds in violation of article III, sections 51 and 52.

**Edgewood IV: the holding**

> We conclude that Senate Bill 7 is constitutional in all respects. We also hold that the district court properly dismissed the Gutierrez group’s claims and rejected the Somerset group’s claims. Therefore, the judgment of the district court is modified to provide that the relief requested by Edge-wood Independent School District, et al., and Alvarado Independent School District, et al. is denied. The district court’s injunction of January 26, 1994, is vacated. The judgment of the district court is in all other respects affirmed.

### 8.6 West Orange-Cove Consolidated I.S.D. v. Alanis ("West Orange-Cove I"), 107 S.W.3d 558 (Tex. 2003), and Neeley v. West Orange-Cove Consolidated Independent School District ("West Orange-Cove II"), 176 S.W.3d 746 (Tex. 2005), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Supreme Court of Texas
- Date: West Orange-Cove I: May 29, 2003; West Orange-Cove II: November 22, 2005 (HCAP metadata)
- URL: https://static.case.law/sw3d/107/cases/0558-01.json (I) and https://static.case.law/sw3d/176/cases/740-746-01.json (II) (Harvard Caselaw Access Project, static.case.law; accessed 2026-12-18)
- Pinpoint: WOC I: opening paragraphs and Part on pleading; WOC II: introduction, Part on efficiency, Part IV (state property tax), Part V (relief), final paragraph
- Note: WOC II HCAP lists first page 740-746 in the metadata, with the official cite 176 S.W.3d 746. Vote lines (HCAP) are quoted below: WOC I, Hecht with six Justices joining, Enoch concurring, Smith dissenting; WOC II, Hecht with six joining, Brister dissenting, Willett not participating.

**WOC I: HCAP judges lines**

> in which Chief Justice PHILLIPS, Justice OWEN, Justice O’NEILL, Justice JEFFERSON, Justice SCHNEIDER, and Justice WAINWRIGHT joined. Justice ENOCH filed a concurring opinion. Justice SMITH filed a dissenting opinion.

**WOC I: the claim**

> The maintenance and operation of Texas public schools are funded mostly by ad valorem taxes levied by local school districts under comprehensive state regulation that, among other things, caps the rates at which districts can tax and redistributes local revenue among districts. In 1995, we held that the State’s control of this school funding system had not made local property taxes an unconstitutional state tax because school districts retained meaningful discretion in generating revenue, but we foresaw a day when increasing costs of education and evolving circumstances might force local taxation at maximum rates. At that point, we said, the conclusion that a state property tax had been levied would be “unavoidable”.

**WOC I: the four districts' claim**

> In the case before us, four plaintiff school districts allege that that day has come. Specifically, they contend that they and other districts have been forced to tax at maximum rates set by statute in order to educate their students. These taxes, they say, have become indistinguishable from a state ad valorem tax prohibited by article VIII, section 1-e.

**WOC I: the holding on the pleadings**

> The district court dismissed the case on the pleadings, holding that a constitutional violation could not be alleged because far fewer than half of Texas’ 1,035 school districts were taxing at the maximum rates allowed. The court of appeals affirmed, focusing not on how many districts were taxing at maximum rates but on whether any of them were forced to do so just to provide an accredited education as defined by statute. We disagree with both courts and therefore reverse and remand the case to the trial court for further proceedings.

**WOC I: what the State had to show**

> Thus, to obtain dismissal of the plaintiffs’ claims on the merits based solely on the pleadings, the State must establish as a matter of law that the plaintiff school districts are not forced to tax at maximum rates either to meet accreditation standards or to provide a general diffusion of knowledge. The State has done neither.

**WOC II: HCAP judges lines**

> in which Chief Justice JEFFERSON, Justice O’NEILL, Justice WAINWRIGHT, Justice MEDINA, Justice GREEN, and Justice JOHNSON joined. Justice BRISTER filed a dissenting opinion. Justice WILLETT did not participate in the decision.

**WOC II: the holding**

> We now hold, as did the district court, that local ad valorem taxes have become a state property tax in violation of article VIII, section 1-e, as we warned ten years ago they inevitably would, absent a change in course, which has not happened. Although the districts have offered evidence of deficiencies in the public school finance system, we conclude that those deficiencies do not amount to a violation of article VII, section 1. We remain convinced, however, as we were sixteen years ago, that defects in the structure of the public school finance system expose the system to constitutional challenge. Pouring more money into the system may forestall those challenges, but only for a time. They will repeat until the system is overhauled.

**WOC II: the claim and the 2001 filing**

> Four of the plaintiff school districts initiated this action in April 2001, alleging that the $1.50 maximum M & O tax rate had become in effect a state property tax prohibited by article VIII, section 1-e of the Texas Constitution, because they and other districts had lost all meaningful discretion to tax at any lower rate. Forty school districts intervened in two groups, six with Edgewood ISD and 34 with Alvarado ISD, opposing the plaintiffs’ position but asserting that the public school finance system was inefficient, inadequate, and unsuitable in violation of article VII, section 1 of the Texas Constitution, because the State does not provide sufficient funding. About three months after suit was filed, the trial court dismissed the plaintiffs’ claims on the pleadings, concluding that the plaintiffs could not prove an unconstitutional state ad valorem tax unless about half of the school districts, more or less, were taxing at maximum rates, and by the plaintiffs’ own admission, less than a fifth of the districts were at the cap at the time. The court of appeals affirmed, not because so many school districts were still taxing below maximum rates, but because it concluded that the plaintiffs had not alleged that taxing at maximum rates was necessary just to provide an accredited education, rather than being used for additional programs.

**WOC II: supplementation and statewide recapture**

> As long as efficiency is maintained, it is not unconstitutional for districts to supplement their programs with local funds, even if such funds are unmatched by state dollars and even if such funds are not subject to statewide recapture. We caution, however, that the amount of “supplementation” in the system cannot become so great that it, in effect, destroys the efficiency of the entire system. The danger is that what the Legislature today considers to be “supplementation” may tomorrow become necessary to satisfy the constitutional mandate for a general diffusion of knowledge. Supplementation must be just that: additional revenue not required for an education that is constitutionally adequate. For such supplementation we have never held that districts must have substantially equal access to funds.

**WOC II: no efficiency violation**

> Accordingly, we conclude that the public school finance system is not inefficient in violation of article VII, section 1.

**WOC II: reliance on local taxes**

> Neither the structure nor the operation of the funding system prevents it from efficiently accomplishing a general diffusion of knowledge. The State may discharge its duty to make suitable provision for free public schools through school districts by relying on local tax revenues, even as heavily as it now does. Such reliance, especially given the multitude and diversity of school districts, inevitably makes it difficult to achieve efficiency because of the vast disparities in local property wealth, but efficiency is not impossible. We have suggested that these difficulties might be avoided by fundamental changes in the structure of the system, but the possibility of improvement does not render the present system unsuitable for adequately and efficiently providing a public education. Accordingly, we conclude that the system does not violate the constitutional requirement of suitability.

**WOC II: state property tax violation**

> Accordingly, we conclude that the public school finance system violates article VIII, section 1-e of the Texas Constitution. Various legislative proposals during the past year to remedy perceived problems with the public education system and its funding would reduce the maximum ad valorem tax rate and allow it to be exceeded for certain purposes. While we express no view on the appropriateness of any of these proposals, we are constrained to caution, as we have before, that a cap to which districts are inexorably forced by educational requirements and economic necessities, as they have been under Senate Bill 7, will in short order violate the prohibition of a state property tax.

**WOC II: the cap, FSP and recapture**

> It is worth repeating that the dissent again raises an argument the State defendants have not made themselves. The dissent ignores the central role of the $1.50 cap in the public education finance system. The FSP guarantees state funding to property-poor districts only up to a maximum tax rate of $1.50. Thus, a property-poor district allowed to tax above the maximum rate would not be entitled to FSP Tier 2 guaranteed yield funding at a higher rate. Property-rich districts allowed to tax above the maximum rate would be entitled to keep all of the revenue generated. If property-poor districts needed no additional revenue to provide an adequate education, there would be no constitutional violation. But for districts that need additional revenue, the funding system would be inefficient. The equalization necessary for efficiency that the combination of the FSP, the tax rate cap, and recapture is intended to effectuate would be destroyed if the cap were removed. This would create a structural flaw in the system itself, just as if the basic allotment and guaranteed yield of the FSP were significantly reduced.

**WOC II: the cap's two roles**

> The tax rate cap that makes the public education funding system a state property tax is also intended to keep the system efficient. The two roles of the cap are inseparable. To remove the cap so as to allow districts meaningful discretion in setting tax rates at higher levels would be to increase the revenue disparity among the property-rich and the property-poor districts, creating the financial inefficiency that the cap is intended to prevent. Local ad valorem taxes, which we have determined to be a prohibited state property tax, provide more than half the revenue for the public school system. The constitutional violation cannot be corrected without raising the cap on local tax rates or changing the system.

**WOC II: relief and timing**

> The Constitution does not require a particular solution. We leave such matters to the discretion of the Legislature. To end the constitutional violation, we agree with the district court that the use of the current system must be enjoined. The district court delayed the effect of its injunction until October 1, 2005, to allow the Legislature time to respond. Since the injunction issued, the Legislature has undertaken to respond in a regular session and two special sessions. Its inability to do so appears to be due not to any lack of expertise in the issues but to the absence of agreement. At this point in time, it is unlikely that material changes could be made in the public education system that would affect the current school year. School districts will next begin to prepare budgets and set tax rates in the summer of 2006. To allow the State ample time to fully consider structural changes in the public education system, and to allow the system time to adjust to those changes, we postpone the effective date of the district court’s injunction to June 1, 2006.

**WOC II: disposition and the June 1, 2006 date**

> The judgment of the district court is reversed insofar as it declares a violation of article VII, section 1, and awards attorney fees and costs, and the issue of attorney fees and costs is remanded to the trial court. The effective date of the injunction is modified to June 1, 2006. In all other respects, the judgment is affirmed in accordance with this opinion.

### 8.7 Morath v. Texas Taxpayer & Student Fairness Coalition, 490 S.W.3d 826 (Tex. 2016), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Supreme Court of Texas
- Date: May 13, 2016 (HCAP metadata: decision_date 2016-05-13)
- URL: https://static.case.law/sw3d/490/cases/0826-01.json (Harvard Caselaw Access Project, static.case.law; accessed 2026-12-18)
- Pinpoint: Opinion of Willett, J.; introduction; Part II.D (ripeness; 2013 restoration); Part II (state property tax); Part III (Conclusion)
- Note: HCAP lists concurrences by Guzman (joined by Lehrmann) and by Boyd (joined by Lehrmann and Devine); it prints no dissent and no vote line for the main opinion, and I do not state a count. No Texas Supreme Court school finance decision after this one was found.

**Morath: HCAP judges lines**

> JUSTICE GUZMAN filed a concurring opinion, in which JUSTICE LEHRMANN joined. JUSTICE BOYD filed a concurring opinion, in which JUSTICE LEHRMANN and JUSTICE DEVINE joined.

**Morath: introduction**

> For the seventh time since the late-1980s, we are called upon to assess the constitutionality of the Texas school finance system, a recondite scheme for which the word “Byzantine” seems generous.

**Morath: scope of the challenge**

> In this round, more than half of the State’s 1,000-plus school districts have brought the most far-reaching funding-challenge in Texas history. We are presented with a court reporter’s record exceeding 200,000 pages and a trial court judgment accompanied by 1,508 findings of fact and 118 conclusions of law. Dozens of briefs, many filed by new parties raising new claims, frame the intricate arguments now before us. The depth and breadth of Texans’ attention is understandable — and also commendable: Good education is good policy.

**Morath: the holding**

> But our judicial responsibility is not to second-guess or micromanage Texas education policy or to issue edicts from on high increasing financial inputs in hopes of increasing educational outputs. There doubtless exist innovative reform measures to make Texas schools more accountable and efficient, both quantitatively and qualitatively. Judicial review, 'however, does not licence second-guessing the political branches’ policy choices, or substituting the wisdom of nine judges for that of 181 lawmakers. Our role is much more limited, as is our holding: Despite the imperfections of the current school funding regime, it meets minimum constitutional requirements.

**Morath: not a final answer**

> Imperfection, however, does not mean imperfectible. Texas’s more than five million school children deserve better than serial litigation over an increasingly Dae-dalean “system.” They deserve transformational, top-to-bottom reforms that amount to more than Band-Aid on top of Band-Aid. They deserve a revamped, nonsclerotic system fit for the 21st century.

**Morath: ripeness; the 2013 restoration**

> Finally, the State argues that the Plaintiffs’ claims, including the state property tax claims under Article VIII, section 1-e, are not ripe because school financing has changed over time. In particular, the State argues the evidence introduced in the first phase of the trial relating to the funding cut was superseded by the 83rd Legislature’s decision to restore most of the funding in 2013. We have not previously addressed a ripeness argument of the sort the State now presents, but we reject it as well. Generally, the ripeness doctrine concerns whether there is sufficient development of the facts and issues to ensure that the court’s judgment is not based on contingent or uncertain events. Some of the evidence presented to the trial court might have been mooted by subsequent events, including the restoration of some of the funding. But as the Plaintiffs correctly point out, the trial court reopened the evidence and made new findings. The State argues that the legislative changes considered when the evidence was reopened were so new that relevant data on their effectiveness was unavailable. Trial court findings based on the new evidence may not be as persuasive as the earlier ones, but the changed circumstances do not render the' entire trial court proceeding unripe.

**Morath: financial efficiency and recapture**

> Since the Edgewood II decision in 1991, we have not found a violation of the financial efficiency requirement. Since then, the system has used recapture among other mechanisms to equalize funding.

**Morath: the state property tax claim**

> In WOC II, we held that a systemic violation of article VIII, section 1-e had been established, although in the course of our analysis we noted evidence of “focus districts” struggling to meet accreditation requirements. We do not foreclose the possibility that a violation of article VIII, section 1-e can be established by a single district. But to establish such a claim, a single district would have to show that it has no meaningful discretion but to tax at or near the State-imposed cap simply to provide a general diffusion of knowledge (which, under the Legislature’s current scheme, means meeting State-imposed accreditation or other requirements). Some spending on optional enrichment programs might not necessarily defeat the claim. As we stated in WOC II, “The State cannot provide for local supplementation [by statute], pressure most of the districts by increasing accreditation standards in an environment of increasing costs to tax at maximum rates in order to afford any supplementation at all, and then argue that it is not controlling local tax rates.” We also noted a distinction between a lack of meaningful discretion and a lack of any discretion whatsoever. But we think it follows from our precedents that if a district has meaningful discretion to spend money on optional enrichment programs and is in fact exercising that discretion, that district has not made the requisite showing. In this case, the Plaintiffs point to no district or districts that both (1) are taxing at or near the cap of $1.17, and (2) established that they had been forced to forgo most or all desired enrichment expenditures and were instead compelled to spend all or nearly all their resources to meet accreditation requirements or other State-imposed mandates. A breakdown of actual total spending on required versus optional spending, showing little or none of the latter, was not provided by any district taxing at or near $1.17. We recognize that such a breakdown might be difficult and might involve subjective allocations, but it was not presented here.

**Morath: holding on the state property tax**

> Determination of this issue is difficult and does not lend itself to simple numerical solutions. But it is, ultimately, a question of law we must decide. We therefore hold the current system does not impose a statewide ad valorem tax.

**Morath: conclusion**

> Our Byzantine school funding “system” is undeniably imperfect, with immense room for improvement. But it satisfies minimum constitutional requirements. Accordingly, we decline to usurp legislative authority by issuing reform diktats from on- high, supplanting lawmakers’ policy wisdom with our own.

**Morath: disposition**

> The trial court’s judgment is affirmed in part and reversed in part. We remand the issue of attorney fees to the trial court. We render a take-nothing judgment on all of the Plaintiffs’ and Intervenors’ other claims.

---

## 9. Figures and agency documents

### 9.1 Legislative Budget Board, "Fiscal Size-up, 2026-27 Biennium" (December 2025), Texas Education Agency / Foundation School Program chapter (legislative staff analysis)

- Type: legislative staff analysis (agency budget report)
- Issuing body: Legislative Budget Board
- Date: December 2025 (page footers: "FISCAL SIZE-UP 2026-27 BIENNIUM - DECEMBER 2025")
- URL: https://www.lbb.texas.gov/Documents/Publications/Fiscal_SizeUp/9046_Fiscal_Size-up_26-27_Biennium.pdf (accessed 2026-12-18)
- Pinpoint: Summary bullet (Introduction, the Texas Education Agency key budget items); PDF pages 243 to 249 (printed pages 219 to 225): Figures 151 to 155; PDF page 255: Recapture Payments - Attendance Credits
- Note: Figures for fiscal years 2026 and 2027 are projections, and 2024 and 2025 are estimates, as the LBB notes say. PDFKit extracts some letter pairs with a space ("fi scal", "Th e", "off set"); the quotes below keep the extraction as it is. The text says the 2027 state share of M&O funding is 53.1 percent, while Figure 154 prints 53.0 percent (see Conflicts C1). Recapture totals include Tier 1 and Tier 2 recapture (Figure 155 footnote).

**LBB: FSP appropriation and the 2025 changes (summary bullet)**

> Funding of $73.2 billion in All Funds is included for state aid to school districts and charter schools through the Texas Education Agency Foundation School Program (FSP), an increase of $13.1 billion from the 2024–25 biennium. Appropriations from General Revenue Funds for the FSP total $39.6 billion, an increase of $7.1 billion from the 2024–25 biennium.

**LBB: total and local share of the entitlement**

> Th e 2026–27 biennial FSP appropriation, in combination with an estimated $63.2 billion in local property tax revenue not included in appropriations, represents the $136.7 billion total FSP entitlement for the 2026–27 biennium, as shown in Figures 153 and 154.

**LBB: state share after H.B. 2 and the 2025 property tax legislation**

> Following the enactment of House Bill 2 and property tax relief legislation by the Eighty-ninth Legislature, Regular Session, 2025, the total state share is projected to be 50.0 percent for fi scal year 2026 and 50.4 percent for fi scal year 2027, or 52.4 percent for fi scal year 2026 and 53.1 percent for fi scal year 2027 when only maintenance and operations (M&O) funding is considered, as shown in Figure 154.

**LBB: Figure 153 (combined M&O and facilities, in millions; columns Local, Recapture, State, Total, Percentage State Share)**

> FIGURE 153
> STATE AND LOCAL FOUNDATION SCHOOL PROGRAM FUNDING FOR COMBINED MAINTENANCE AND OPERATIONS
> AND FACILITIES, FISCAL YEARS 2018 TO 2027
> YEAR LOCAL RECAPTURE STATE (1) TOTAL PERCENTAGE STATE SHARE
> 2018 $26,939.2 $2,004.9 $19,100.2 $48,044.3 39.8%
> 2019 $28,780.3 $2,702.8 $18,424.4 $49,907.5 36.9%
> 2020 $29,661.9 $2,556.7 $22,345.2 $54,563.8 41.0%
> 2021 $30,339.1 $2,967.0 $22,416.6 $55,722.8 40.2%
> 2022 $30,979.2 $3,006.4 $21,080.5 $55,066.1 38.3%
> 2023 $32,962.0 $4,537.6 $18,885.3 $56,384.8 33.5%
> 2024 $29,541.8 $2,679.9 $27,980.2 $60,201.9 46.5%
> 2025 $31,144.4 $3,081.8 $27,951.7 $62,177.8 45.0%
> 2026 $31,386.2 $2,428.9 $33,840.2 $67,655.3 50.0%
> 2027 $31,797.7 $2,505.2 $34,792.5 $69,095.4 50.4%

**LBB: Figure 154 (maintenance and operations only)**

> FIGURE 154
> STATE AND LOCAL FOUNDATION SCHOOL PROGRAM SHARES FOR MAINTENANCE AND OPERATIONS
> FISCAL YEARS 2018 TO 2027
> YEAR LOCAL RECAPTURE STATE (1) TOTAL PERCENTAGE STATE SHARE
> 2018 $23,007.7 $2,004.9 $18,563.7 $43,576.3 42.6%
> 2019 $24,620.3 $2,702.8 $17,934.3 $45,257.3 39.6%
> 2020 $25,229.7 $2,556.7 $21,929.4 $49,715.7 44.1%
> 2021 $25,793.0 $2,967.0 $22,052.7 $50,812.7 43.4%
> 2022 $26,380.1 $3,006.4 $20,782.0 $50,168.4 41.4%
> 2023 $28,332.5 $4,537.6 $18,512.4 $51,382.5 36.0%
> 2024 $24,851.7 $2,679.9 $26,865.2 $54,396.8 49.4%
> 2025 $26,501.0 $3,081.8 $26,832.4 $56,415.1 47.6%
> 2026 (1) $26,657.8 $2,428.9 $32,011.7 $61,098.3 52.4%
> 2027 (1) $27,042.7 $2,505.2 $33,363.6 $62,911.5 53.0%

**LBB: Figure 155 (recapture paid, as share of M&O revenue, districts paying, share of ADA)**

> FIGURE 155
> RECAPTURE REVENUE, FISCAL YEARS 2018 TO 2027
> YEAR
> TOTAL RECAPTURE PAID
> (IN MILLIONS)
> RECAPTURE AS A PERCENTAGE
> OF TOTAL M&O REVENUE
> DISTRICTS PAYING
> RECAPTURE
> PERCENTAGE
> OF TOTAL ADA
> 2018 $2,004.9 4.6% 185 18.2%
> 2019 $2,702.8 6.0% 215 26.5%
> 2020 $2,556.7 5.1% 150 20.1%
> 2021 $2,967.0 5.8% 158 22.0%
> 2022 $3,006.4 6.0% 156 22.1%
> 2023 $4,537.6 8.8% 227 28.6%
> 2024 $2,679.9 4.9% 217 24.8%
> 2025 $3,081.8 5.5% 238 30.8%
> 2026 $2,428.9 4.0% 207 25.5%
> 2027 $2,505.2 4.0% 213 28.7%
> N :
> (1) (2) Amounts shown for fi scal year 2025 are estimated, and amounts shown for fi scal years 2026 and 2027 are projected.
> Data show Tier 1 and Tier 2 recapture. For fi scal year 2026, 91 districts are anticipated to pay recapture at the Tier 1 level, some of which
> also pay Tier 2 recapture; and 116 districts are anticipated to pay recapture only at the Tier 2 level. For fi scal year 2027, these amounts
> are projected at 93 and 120, respectively.

**LBB: what recapture is and which revenue is subject to it**

> To address inequities among school districts in terms of access to revenue for public education, the Texas Education Code, Chapter 49, requires certain school districts in which a calculation of local revenue (based on local property values) exceeds entitlement to exercise one of fi ve options to reduce property tax revenue available to the district. All school districts currently required to exercise an option choose to remit tax revenues associated with property value in excess of entitlement directly to the state through a process called recapture. Recapture revenue is used only as a method of fi nancing the state’s FSP obligations and not for any other non-FSP related appropriation. Revenues associated with Tier 1 and copper pennies are subject to recapture; revenues associated with golden pennies levied in Tier 2 are not subject to recapture, meaning that districts retain 100.0 percent of those tax revenues locally. For fi scal years 2018 to 2027, Figure 155 shows the total recapture revenue, the share of recapture as a percentage of total M&O revenue, and the total number of districts paying recapture. During this period, recapture generally has increased as a percentage of total M&O revenue due primarily to the growth of property values at a faster rate than FSP program entitlement as determined by statutory formulas. Years during which this percentage decreased are attributed to signifi cant legislation reducing property taxes and increasing FSP entitlement. For the 2026–27 biennium, recapture revenue is estimated to decrease by an estimated $1.6 billion compared to projections pursuant to prior law due to the combined enactment of House Bill 2 and property tax legislation provided by the Eighty-ninth Legislature, Regular Session, 2025.

**LBB: golden pennies and copper pennies; guaranteed yields**

> Th e fi nal major funding formula for M&O entitlement is the enrichment tier, or Tier 2, established during fi scal year 2006 to provide meaningful tax-rate discretion to school districts. Tier 2 provides a guaranteed yield per penny of property tax eff ort levied greater than the district’s Tier 1 tax rate. Th e fi rst eight pennies of tax eff ort are called golden pennies because they generate a higher yield and are not subject to recapture; a district is guaranteed $129.52 in fi scal years 2026 and 2027 per weighted student per penny of tax eff ort.

**LBB: recapture receipts in the FSP appropriation**

> Th e fi nal estimated method of fi nance supporting FSP is Recapture Payments – Attendance Credits, which consists entirely of revenue from school districts that are subject to wealth-equalization recapture. For the 2026–27 biennium, appropriated recapture receipts contribute $4.9 billion of the FSP appropriation, a $1.1 billion decrease from the 2024–25 biennium budgeted levels. Before the enactment of legislation modifying the FSP formulas and property taxes by the Eighty-ninth Legislature, Regular Session, 2025, recapture payments were estimated to increase to a total of $6.5 billion for the 2026–27 biennium. All recapture payments support the FSP; statute prohibits the use of recapture for any other purpose.

**LBB: House Bill 3 compression and the state compression percentage**

> School district M&O tax rates are made up of the district’s Tier 1 tax rates and, for most districts, an additional Tier 2 tax rate, which is an optional enrichment tax rate. Following the enactment of House Bill 3, Eighty-sixth Legislature, 2019, Tier 1 tax rates are compressed annually based on the amount that a district’s property value growth rate or the statewide average property value growth rate exceeds 2.5 percent, whichever is greater. Th e tax rate based on statewide average property value growth is known as the State Compression Percentage (SCP). For example, if the Comptroller of Public Accounts projected property values to increase by 4.0 percent statewide, the SCP would compress by 1.4 percent (divide the previous SCP by 104.0 percent and multiply by 102.5 percent). If a district’s property value growth rate exceeds the statewide average, the Tier 1 tax rate is compressed even further, but compression is limited by the minimum rate for that year, equal to 90.0 percent of the highest district’s rate. For most districts, this compression has the eff ect of limiting the growth of property tax collections to no more than 2.5 percent per year.

**LBB: further reduction of the state compression percentage in the 2026-27 appropriations**

> In addition to the statutorily required compression based on property value growth, statute requires the Legislature to reduce the SCP further in the GAA using the amount of state savings realized during the prior biennium due to the 90.0 percent limitation on Tier 1 tax rate compression. For the 2026–27 biennium, appropriations reduce the SCP by an additional 3.31 percentage points each fi scal year.

**LBB: Basic Allotment, golden penny yield and the guaranteed yield increment adjustment**

> amount that results from multiplying the maximum amount of the Basic Allotment by 0.02804. For fi scal years 2026 and 2027, this would maintain the fi scal year 2025 golden penny yield of $129.52. Using the savings attained from the calculation change, House Bill 2 instead amends the Basic Allotment to provide an additional Guaranteed Yield Increment Adjustment to the Basic Allotment every fi scal year. For the 2026–27 biennium, the Eighty-ninth Legislature, Regular Session, 2025, sets the Guaranteed Yield Increment Adjustment at $55, and sets the Basic Allotment at $6,215.

**LBB: facilities (IFA, EDA and ASAHE)**

> State funding to assist school districts with debt-service costs related to public school facilities is conducted through three programs: the Instructional Facilities Allotment (IFA), the Existing Debt Allotment (EDA), and Additional State Aid for Homestead Exemption (ASAHE). IFA and EDA provide state aid to equalize interest-and-sinking (I&S) tax eff ort. IFA equalizes I&S tax eff ort at $35.00 per $0.01 per student in ADA. EDA equalizes I&S tax eff ort at an estimated $40.00 per $0.01 per student in ADA for fi scal year 2026. Although the basic structure of IFA and EDA is similar, some key diff erences separate the two programs. IFA funding is limited to instructional facilities, whereas district debt service for any type of facility is potentially eligible for EDA support. IFA is a sum-certain appropriation, and the Legislature makes specifi c appropriation decisions regarding new grant awards. In contrast, debt service is eligible automatically for EDA funding during a biennium if the district made a payment during the previous biennium. EDA assistance is restricted to $0.29 of tax eff ort. Th e Legislature did not appropriate any funding for new grants through the IFA for the 2026–27 biennium.

**LBB: Figure 151, cost changes and the reduction in recapture**

> Reduced Recapture Revenue due to Enacted Legislation ($1,597.5)
> Total, Net Foundation School Program Cost Change (All Funds) from 2024–25 Biennial Adjusted Base $13,117.2
> General Revenue Funds Cost Changes Above Base Due to Changes in Other Funds
> Decrease Compared to 2024–25 Base in Budgeted Recapture Payments – Attendance Credits $1,127.2
> Increase in Property Tax Relief Fund, primarily due to $6.5 billion increase in transfer from General Revenue Fund
> for tax relief pursuant to the Eighty-ninth Legislature, General Appropriations Act, 2026–27 Biennium, Article III,
> Texas Education Agency, Rider 76
> ($6,489.4)
> Increase in Tax Reduction and Excellence in Education Fund ($643.5)
> Net Change to General Revenue Funds from Increases to Other Funds ($6,005.7)

### 9.2 Texas Education Agency, Excess Local Revenue page; notification letter of July 15, 2026; notification lists for 2025-26 and 2026-27; "Options and Procedures" manual (draft, 2025-26)

- Type: agency document
- Issuing body: Texas Education Agency
- Date: Page current as accessed 2026-12-18; letter July 15, 2026; list for 2026-27 "Last Updated: July 9, 2026"; manual summer 2025 (draft, 2025-26 school year)
- URL: https://tea.texas.gov/about-tea/state-funding/excess-local-revenue; https://tea.texas.gov/about-tea/state-funding/excess-local-revenue/annual-review-of-local-revenue-2026-2027.pdf; .../2026-2027-excess-local-revenue-districts.pdf; .../2025-2026-excess-local-revenue-districts.pdf; .../2025-2026-options-and-procedures-for-local-revenue-in-excess-of-entitlement-draft.pdf (accessed 2026-12-18)
- Pinpoint: Letter pp. 1 to 3; list headers; manual pp. 15 to 16 and 26 to 27
- Note: The page lists a spreadsheet "1993-1994 to 2026-2027 Recapture Paid by District (Excel, 187 KB) (October 2026)" at https://tea.texas.gov/about-tea/state-funding/state-funding-reports-and-data/recapture-paid-by-district.xlsx. I downloaded it: it has one row per district and no statewide total row, and its 2026 and 2027 columns are marked "near-final" and "preliminary". I did not add the rows. "Notified" districts are not necessarily payers: the list says "Districts appearing on this list do not necessarily owe recapture". The manual is labeled "DRAFT" on its cover. Where the manual says "In 1971, Rodriguez v. San Antonio Independent School District", the three-judge federal district court ruled in December 1971, as the Supreme Court opinion says (8.1); the Supreme Court decision is 1973.

**TEA Excess Local Revenue page: description**

> Chapter 41, Education Code, was repealed. House Bill 3 amended the Education Code to transfer certain sections from Chapter 41 to Chapter 49, and revised formulas used to determine excess local revenue under the FSP by adding Subchapter F, Chapter 48, Education Code, Section 48.257, Local Revenue in Excess of Entitlement. This section of the Texas Education Code (TEC) makes provisions for certain school districts to share their local tax revenue with other school districts. These provisions are sometimes referred to as “share the wealth” or “Robin Hood” plan because recaptured funds are redistributed by the school finance system to assist with the financing of public education for all school districts.

**TEA letter, July 15, 2026: notification and estimates**

> Pursuant to Texas Education Code (TEC),1 §§48.257 and 49.004, this letter notifies your district of the determination by the Texas Education Agency (TEA or agency) that your district’s Tier One local share under TEC, §48.256, will exceed the district’s entitlement under TEC, §48.266(a)(1), less the district’s distribution from the state available school fund, and/or the district’s Tier Two local share described by TEC, §48.266(a)(5)(B), will exceed the amount described by TEC, §48.202(a-1)(2), for school year 2026-2027. This allows your district to move forward with preparation for an election under TEC, Chapter 49, if necessary. Estimates As established in TEC, §48.269, determinations for districts subject to recapture are based on estimates of enrollment for school year 2026-2027 and estimated property values for tax year 2026. Because the agency does not yet have final state certified property values for tax year 2026, the agency is using 2025 state certified property values increased by 3.60% in accordance with the 2026-2027 General Appropriations Act.

**TEA letter: determination and the Tier Two guaranteed yield**

> Based on these estimates, your district’s estimated local yield per penny per student in weighted average daily attendance (WADA) exceeds the Tier Two (level two) guaranteed yield of $49.72. Your district will be required to reduce its excess local revenue level for the 2026-2027 school year using one or more of the statutory options available.

**TEA letter: five options and netting**

> A district with local revenue in excess of entitlement has the following five options available to reduce the district’s revenue level under TEC, Chapter 49: 1) Consolidation with another district as provided by Subchapter B; 2) Detachment of territory as provided by Subchapter C; 3) Purchase of average daily attendance credit as provided by Subchapter D (“Option 3”); 4) Education of nonresident students as provided by Subchapter E (“Option 4”); and/or 5) Tax base consolidation with another district as provided by Subchapter F. Districts have historically selected Option 3. Successful elections conducted under TEC, former Chapter 41, carry over into TEC, Chapter 49. Provisions in TEC, §48.257(c), allow districts to offset the reduction of excess local revenue against TEC, Chapter 48 funds. All districts will have the option to use state aid calculated under TEC, Chapter 48, that is not described by TEC, §48.266(a)(3) as an offset to their attendance credit for purposes of reducing their local revenue level. Districts using this option are required to submit the District Intent/Choice Selection form and complete an Option 3 netting contract, which can be found in the Options and Procedures for Local Revenue in Excess of Entitlement 2026-2027School Year and on the Excess Local Revenue webpage.

**TEA letter: action required and tax rate adoption**

> Upon receipt of this letter, your district must submit the district intent/choice selection form through the Excess Local Revenue module of the online FSP system to TEA, indicating which option the district intends to use to reduce local revenue in excess of entitlement for school year 2026-2027. According to TEC, §49.004(c), as a district that has been notified of local revenue in excess of entitlement, your district may not adopt a tax rate for tax year 2026 until the Commissioner of Education certifies that your district has reduced the district’s local revenue level in excess of entitlement to the level established under TEC, §48.257. The agency will certify your district’s compliance upon review of your district's intent/choice selection [[PAGE 3]] Notification of Revenue in Excess of Entitlement for 2026-2027 Page 3 of 3 July 15, 2026 form, and approval is contingent upon TEA’s determination of the district’s maximum

**TEA letter: final determination**

> TEA will make a final determination regarding the payment of excess local revenue using the district’s final enrollment, entitlement and local share under TEC, Chapter 48, final state certified property values for tax year 2026, adopted maintenance and operations (M&O) tax rate for tax year 2026, and M&O taxes collected by your district in 2027.

**TEA 2026-27 notification list: header (count of notified districts)**

> Excess Local Revenue Level in Excess of Entitlement School Year 2026-2027 Excess Local Revenue Status Notification List Important Notes: 1. Annually in July the TEA provides notification to districts with Tier One local share under TEC, §48.256 that will exceed the district's entitlement under TEC, §48.266(a)(1) less the district's distribution from the state available school fund, and/or the district's Tier Two local share described by TEC, §48.266(a)(5)(B) will exceed the amount described by TEC, §48.202(a-1)(2) for school year 2026-2027. 2. The following list shows all school districts that were officially notified in July (see note 1), as established in TEC, §48.269. This determination is based on estimates of enrollment for school year 2026-2027 and estimated property values for tax year 2026. Because the agency does not yet have final state certified property values for tax year 2026, the agency is using 2025 state certified property values increased by 3.60%, in accordance with the 2026-2027 General Appropriations Act, as a proxy for tax year 2026. 3. Districts appearing on this list do not necessarily owe recapture. A list of the recapture paid by districts from school year 1994–2025 is available on the Excess Local Revenue web page at https://tea.texas.gov/about-tea/state-funding/excess-local-revenue Last Updated: July 9, 2026 COUNT: 395

**TEA 2025-26 notification list: header (count of notified districts)**

> Excess Local Revenue Level in Excess of Entitlement School Year 2025-2026 Excess Local Revenue Status Notification List Important Notes: 1. Annually in July the TEA provides notification to districts with Tier One local share under TEC, §48.256 that will exceed the district's entitlement under TEC, §48.266(a)(1) less the district's distribution from the state available school fund, and/or the district's Tier Two local share described by TEC, §48.266(a)(5)(B) will exceed the amount described by TEC, §48.202(a-1)(2) for school year 2025-2026. 2. The following list shows all school districts that were officially notified in July (see note 1), as established in TEC, §48.269. This determination is based on estimates of enrollment for school year 2025-2026 and estimated property values for tax year 2025. Because the agency does not yet have final state certified property values for tax year 2025, the agency is using 2024 state certified property values increased by 5.60%, in accordance with the 2026-2027 General Appropriations Act, as a proxy for tax year 2025. The agency has incorporated additional adjustments to estimate 2025 state-certified property values changes as a result of Senate Bill (SB) 4 and SB 23, 89th Texas Legislature, 2025, Regular Session. 3. Districts appearing on this list do not necessarily owe recapture. A list of the recapture paid by districts from school year 1994–2025 is available on the Excess Local Revenue web page at https://tea.texas.gov/Finance_and_Grants/State_Funding/Excess_Local_Revenue. Last Updated: July 9, 2025 COUNT: 358

**TEA manual (draft, 2025-26): what recapture is; history**

> TEC makes provisions for certain districts with excess local revenue to pay funds into the Foundation School Program for distribution to other districts. Districts with local revenue that exceed the levels provided by Section 48.257 are subject to the provisions in TEC, Chapter 49. The funds that are distributed by districts with local revenue in excess of entitlement are “recaptured” by the school finance system to assist with the financing of public education for all school districts. History and Relevant Background Information In 1971, Rodriguez v. San Antonio Independent School District focused attention on inequalities in funding among districts. The Rodriguez case initiated a series of efforts at school finance reform that has continued to influence the development of school finance policy in Texas. During the 1980s, equity litigation was strongly pursued by a group of school districts, led by the Edgewood Independent School District, resulting in four major state supreme court decisions. The Edgewood litigation prompted a number of attempts by the state legislature to address the equity problem. These included Senate Bill 1019 in 1989, Senate Bill 1 in 1990, and Senate Bill 351 in 1991; all were overturned by the courts as unconstitutional. In 1993, the Texas Legislature passed Senate Bill 7, which was based on the premise of providing all school districts with “substantially equal access to similar revenue per student at similar tax effort.” Providing districts with this equal access was achieved through a system that provides a guaranteed yield on each penny of M&O tax effort levied by districts and recaptures revenue on the tax collections of districts whose wealth per student exceeds the equalized wealth level. This system passed constitutional muster with the Texas Supreme Court, and its recapture provisions are found in the current version of the TEC, Chapter 49.

**TEA manual: HB 3 and the calculation of recapture**

> In 2019, the 86th Legislature passed House Bill 3, amending the calculation of recapture as prescribed by TEC, §48.257 to be based on local revenue in excess of entitlement instead of equalized wealth levels and transferred the provisions for districts with excess local revenue from TEC, Chapter 41 to Chapter 49. Recapture is calculated by subtracting a district's Tier One entitlement from its available school fund (ASF) distribution and local fund assignment and then subtracting a credit for appraisal costs.

**TEA manual: if a district does not call an election**

> If by September 1, the commissioner determines that a school district will not be able to reduce the district’s local revenue level for the current year due to failing to call an election to authorize one or more options under TEC, §49.002, the commissioner will order the detachment and annexation of property under Chapter 49, Subchapter G or consolidation under Subchapter H. The commissioner will notify the affected school districts and appraisal districts of this decision as soon as practicable, but by May 31.

**TEA manual: if the voters do not approve**

> If the commissioner determines that a school district will not be able to reduce local revenue levels for the current year due to failing to call an election to authorize one or more options under Chapter 49, Education Code, or does not provide the agency with notification of its intent to reduce the district’s local revenue level, the commissioner may order the detachment and annexation of property under Education Code, Chapter 49, Subchapter G or consolidation under Subchapter H. The commissioner will notify the affected school districts and appraisal districts of this decision as soon as practicable after this date, but by May 31. See details under “What happens if the default is related to a prior school year”, First Evaluation, for possible actions regarding failure to reduce local revenue levels for a prior year. Prior School Year Near-Final Balances: Approximate date the agency notifies each district with a balance due for the prior 2024-2025 school year as the result of updates to the Cost of Recapture Report made at near-final settle-up. The balance due must be paid by October 15, 2025. The school year 2025-2026 Agreement for the Purchase of Attendance Credits (Netting Chapter 48 Funding) must be submitted via the Excess Local Revenue module of the online FSP Application accessed through TEAL or mailed and postmarked by this deadline. The school year 2025-2026 Agreement for Purchase of Attendance Credit and Netting of Chapter 48 Funding must be submitted via the Excess Local Revenue module of the online FSP Application access through TEAL or mailed and postmarked by this deadline. Prior School Year Near-Final Balances Due: Deadline to receive recapture payments owed by districts for the prior 2024-2025 school year based on updates to the Cost of Recapture Report made at near-final settle-up. See details in “What happens if the default is related to a prior school year,” First Evaluation for possible actions regarding failure to reduce local revenue levels for a prior year. Prior School Year After Review Notification: The agency provides official notification to districts with local revenue in excess of entitlement after review notification for the prior 2024-2025 school year in accordance with TEC, §49.0041. 10 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 8]] November 4, 2025 November 4 is the date of the election to obtain voter approval for Option(s) 3, 4, and/or 5 if a district opted to hold the election on the uniform election date for school year 2025-2026. Please refer to the Texas Secretary of State’s website at https://www.sos.state.tx.us/elections/voter/important-election- dates.shtml for uniform election deadlines and information. Failing to Call an Election: If the commissioner determines that a school district will not be able to reduce local revenue levels for the current 2025-2026 school year due to failing to call an election to authorize one or more options under TEC, Chapter 49, or that a district has not reduced the district’s local revenue level for a prior year, the commissioner will order the detachment of property under TEC, Chapter 49, Subchapter G, specifying the portion of the taxable value of the property to be detached or annexed or the commissioner will order consolidation under Subchapter H. The commissioner will notify the affected school districts and appraisal districts of this decision as soon as practicable after this date, but by May 31, 2026. December 1, 2025 December 1 is the deadline for reporting election results for a district with school year 2025-2026 local revenue levels in excess of entitlement that held an election during fall 2025: The district must notify the TEA State Funding Division of the option(s) selected by voters by sending a certified copy of the school board minutes showing a canvass of election results. The certified copy must be postmarked and mailed by this deadline. The commissioner will order detachment and annexation under Chapter 49, Subchapter G or consolidation Subchapter H, for a district whose election did not pass as soon as practicable after this date, but by May 31, 2026. The commissioner will begin analyses of parcel data to determine the method by which the commissioner will reduce the district’s local revenue level, specifying the portion of the taxable value of the property to be detached or annexed. January 15, 2026 January 15 is the contract deadline for all school year 2025-2026 contracts. Contracts must be submitted via the Excess Local Revenue module of the online FSP Application accessed through TEAL or mailed and postmarked by this deadline. A contract submitted or mailed after the deadline of January 15, 2026, will be considered delinquent. Texas Education Agency 11 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 9]] January 15, 2026 January 15, 2026 January 31, 2026 February 1, 2026 February 1, 2026 February 15, 2026 March 1, 2026 March 15, 2026 April 15, 2026 Supporting documentation deadline: A district with local revenue levels in excess of entitlement must submit all other school year 2025-2026 supporting documentation, including the County Appraisal District (CAD) Cost, District Partner Data & Payment Options via the Excess Local Revenue module of the online FSP Application accessed through TEAL. If a district with local revenue in excess of entitlement wants to receive a reduction in its recapture cost for CAD costs for school year 2025-2026, the district must report CAD costs. A CAD cost reduction is granted automatically as long as a district submits CAD costs by the January 15 deadline. A district must notify the commissioner if the district chooses to purchase school year 2025-2026 attendance credit in equal monthly payments beginning February 15 through August 15 or in one lump-sum payment not later than August 15. The estimated date preliminary certified property values for tax year 2025 are provided to TEA by the Texas Comptroller’s Property Tax Assistance Division (PTAD). February 1 is the approximate date for revised Cost of Recapture Reports for school year 2025-2026 to be available to districts with local revenue levels in excess of entitlement. February 1 is the approximate date for the Option 3 Payment Report for school year 2025-2026 to be available to districts with a local revenue level in excess of entitlement. For districts selecting the monthly payment option, the first payment for the 2025-2026 school year is due from districts with excess local revenue to the state (Option 3) and/or to the partner district(s) for districts exercising Option 4. A district must submit any revised CAD costs for the prior 2024-2025 school year by this date. A district that does not submit its 2024-2025 CAD costs by this date will not receive a CAD cost reduction for the 2024-2025 school year. For districts selecting the monthly payment option, the second payment for 2025-2026 school year is due from districts with excess local revenue to the state (Option 3) and/or to the partner district(s) for districts exercising Option 4. For districts selecting the monthly payment option, the third payment for 2025-2026 school year is due from districts with excess local revenue to the state (Option 3) and/or to the partner district(s) for districts exercising Option 4. Texas Education Agency 12 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 10]] April 15, 2026 April 15 is the approximate date for the prior year 2024-2025 final Summary of Finances reports to be made available through the TEA School District State Aid Reports web page at https://tealprod.tea.state.tx.us/fsp/Reports/ReportSelection.aspx. Districts with Option 4 contracts for 2024-2025 school year must submit changes to the amount of prior-year attendance credit purchased via the Excess Local Revenue moule of the online FSP Application within 30 days after the report is made available. If the report is posted on April 15, the projected due date for submitting changes is May 15, 2026. May 1, 2026 May 15, 2026 May 15, 2026 May 31, 2026 The agency notifies each district that is delinquent in recapture payments for the prior 2024-2025 school year as the result of updates to the Cost of Recapture Report made at final settle-up of the balance due. The balance due must be paid by May 31, 2026. For districts selecting the monthly payment option, the fourth payment for 2025- 2026 school year is due from districts with excess local revenue to the state (Option 3) and/or to the partner district(s) for districts exercising Option 4. The agency notifies each district with local revenue in excess of entitlement that is delinquent in recapture payments for the current 2025-2026 year as a result of data submitted through the FSP application of the balance due. The balance due must be paid by May 31, 2026. Balances are due for recapture payments owed by districts for the prior 2024-2025 school year based on the notices provided to districts on May 1. See details in Section 3: Options for Reducing Local Revenue Level in Excess of Entitlement, “What happens if the default is related to a prior school year”, Second Evaluation for possible actions regarding failure to reduce local revenue levels for a May 31, 2026 June 15, 2026 July 1, 2026 prior year. Balances are due for recapture payments owed by districts with local revenue in excess of entitlement for the current 2025-2026 year based on the notices provided to districts on May 15. See details in Section 3: Options for Reducing Local Revenue in excess of Entitlement, What happens if the default is related to a current school year for possible actions regarding failure to reduce the districts revenue level. For districts selecting this payment option, the fifth payment for 2025-2026 school year is due from districts with excess local revenue to the state (Option 3) and/or to the partner district(s) for districts exercising Option 4. July 1 is the effective date of the implementation of the commissioner’s actions under Chapter 49, Subchapter G, related to detachment and annexation. Texas Education Agency 13 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 11]] July 15, 2026 August 15, 2026 August 15, 2026 For districts selecting the monthly payment option, the sixth payment for 2025- 2026 school year is due from districts with excess local revenue to the state (Option 3) and/or to the partner district(s) for districts exercising Option 4. For districts selecting the monthly payment option, the seventh (final) payment for 2025-2026 school year is due from districts with excess local revenue to the state (Option 3) and/or to the partner district(s) for districts exercising Option 4. Payment is due from districts with excess local revenue that elected to pay for 2025- 2026 school year attendance credit purchased in one lump-sum payment to the state (Option 3) and/or to the partner districts(s) (Option 4). August 15, 2026 As soon as practicable after this date, but before August 31, the agency notifies any district with excess local revenue that is delinquent in making recapture payments for the current 2025-2026 school year of the balance due. Balances are due upon receipt of notification. At their discretion, the commissioner may modify dates in this timeline to ensure the effective and efficient administration of Chapter 49, in accordance with TEC, §49.006(b). Texas Education Agency 14 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 12]] Section 1: Background Information This section provides background information about Chapter 49 of the Texas Education Code (TEC) and how school districts are affected by this chapter. What is Excess Local Revenue (Recapture)? TEC makes provisions for certain districts with excess local revenue to pay funds into the Foundation School Program for distribution to other districts. Districts with local revenue that exceed the levels provided by Section 48.257 are subject to the provisions in TEC, Chapter 49. The funds that are distributed by districts with local revenue in excess of entitlement are “recaptured” by the school finance system to assist with the financing of public education for all school districts. History and Relevant Background Information In 1971, Rodriguez v. San Antonio Independent School District focused attention on inequalities in funding among districts. The Rodriguez case initiated a series of efforts at school finance reform that has continued to influence the development of school finance policy in Texas. During the 1980s, equity litigation was strongly pursued by a group of school districts, led by the Edgewood Independent School District, resulting in four major state supreme court decisions. The Edgewood litigation prompted a number of attempts by the state legislature to address the equity problem. These included Senate Bill 1019 in 1989, Senate Bill 1 in 1990, and Senate Bill 351 in 1991; all were overturned by the courts as unconstitutional. In 1993, the Texas Legislature passed Senate Bill 7, which was based on the premise of providing all school districts with “substantially equal access to similar revenue per student at similar tax effort.” Providing districts with this equal access was achieved through a system that provides a guaranteed yield on each penny of M&O tax effort levied by districts and recaptures revenue on the tax collections of districts whose wealth per student exceeds the equalized wealth level. This system passed constitutional muster with the Texas Supreme Court, and its recapture provisions are found in the current version of the TEC, Chapter 49. In 2019, the 86th Legislature passed House Bill 3, amending the calculation of recapture as prescribed by TEC, §48.257 to be based on local revenue in excess of entitlement instead of equalized wealth levels and transferred the provisions for districts with excess local revenue from TEC, Chapter 41 to Chapter 49. Recapture is calculated by subtracting a district's Tier One entitlement from its available school fund (ASF) distribution and local fund assignment and then subtracting a credit for appraisal costs. What is local revenue in excess of entitlement? A district with local revenue in excess of entitlement is subject to the provisions of TEC, Chapter 49. The determination that a school district is subject to these provisions is based on the provisions in TEC, §48.257. If a school district’s Tier One revenue level exceeds the district’s entitlement under TEC, §48.266(a)(1) less the district’s distribution from the state available school fund, the district is required to Texas Education Agency 15 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 13]] reduce its revenue level in accordance with TEC, Chapter 49 to a level not to exceed the district’s entitlement under TEC, §48.266(a)(1) less the district’s distribution from the state available school fund. On or before approximately July 15 of each year, the TEA officially notifies school districts that will be subject to these provisions in the upcoming school year. If is it determined that a district has a local revenue level in excess of entitlement after the date of notification for the current school year under TEC, §49.004, the amount of the district’s local revenue level that exceeds the level established under TEC, §48.257, for that school year will be included in the annual review for the following school year of the district’s local revenue levels under TEC, §49.004(a). What is weighted average daily attendance (WADA)? The term WADA refers to a specialized calculation of the number of students that is used in calculations involving the Foundation School Program (FSP). The FSP is the state program that establishes the amount of state and local funding due to school districts under Texas school finance law and that provides the state share of this funding to districts. The program is administered by the TEA. In general, the number of WADA is calculated by summing a district’s Tier One allotments under TEC, Chapter 48, Subchapters B and C, and dividing that sum by the amount of the basic allotment. This results in an attendance number that takes the special allotments into account. The calculation of WADA is described in the TEC, §48.202(a), as follows: “WADA” is the number of students in weighted average daily attendance, which is calculated by dividing the sum of the school district’s allotments under Subchapters B and C, by the Basic Allotment for the applicable school year. In the context of TEC, Chapter 49, students served under an agreement are counted only in the weighted average daily attendance of the district providing the services, except that students served under an agreement authorized by TEC, §49.205 are counted in a manner determined by the commissioner. How is a district with excess local revenue identified? Annually, on or before approximately July 15, TEA notifies school districts with local revenue estimated to exceed the Tier Two (Level Two) guaranteed yield of $49.72 for school year 2025-2026. As established in TEC §48.269, determinations of excess local revenue are based on estimates of enrollment for school year 2025-2026 and estimated property values for tax year 2025. The final determination regarding the payment of excess local revenue (recapture) is based on the district’s final enrollment, entitlement and local share under Chapter 48, final state certified property values for tax year 2025, adopted M&O tax rate for tax year 2025, and M&O tax collections for school year 2025-2026. In calculating funding under the FSP, if a district’s adopted M&O tax rate exceeds the district’s maximum allowable tax rate, state aid will be reduced or recapture adjusted in an amount equal to the amount of revenue generated by a school district’s tax effort that is in excess of the district’s max allowable tax rate under TEC, §45.003 Texas Education Agency 16 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 14]] Section 2: Administrative Procedures This section discusses administrative procedures that districts subject to the provisions of Chapter 49 must follow. Please see the calendar at the beginning of this manual for dates associated with these procedures. Unless otherwise noted, your district refers to a district with local revenue level in excess of entitlement. What actions must our district take following official notification of its Excess Local Revenue status in the summer? Once your school district is notified in the summer (on or before approximately July 15) of its status as a district subject to the provisions of Chapter 49, it must take the following actions. 1. Complete and submit the school year 2025-2026 Excess Local Revenue District Intent/Choice Selection form via the Excess Local Revenue module of the online FSP Application accessed through TEAL to inform the state: a) which option(s) the district intends to exercise to reduce the district’s local revenue level, and b) whether your district is using the offset provision or will make recapture payments to the state (please refer to the District Intent/Choice Selection form on page 41). Your district must submit this information to proceed with its tax rate adoption process (please refer to the TEC, §49.004(c), and Section 5 of this manual for further information). 2. Complete and submit the contract via the Excess Local Revenue module of the online FSP Application that informs the state which option(s) your district has chosen to reduce the district’s local revenue level in excess of entitlement or sign and mail a contract that informs the state which option your district has chosen to reduce the district’s local revenue level to a level equal to or less than the level established under TEC, §48.257 for the 2025-2026 school year. *Note: If your district chooses to submit the Option 3 Contract via the Excess Local Revenue module, the district’s board of trustees must delegate the authority to obligate the school district under chapter 49 to the superintendent each school year. The following language is required to be recorded in the board minutes, and the board minutes must be uploaded via the Excess Local Revenue module of the online FSP Application accessed through TEAL: “For the 2025-2026 school year, we delegated contractual authority to obligate the school district under Texas Education Code (TEC) §11.1511(c)(4) to the superintendent, solely for the purpose of obligating the district under TEC, §48.257 and TEC, Chapter 49, Subchapters A and D, and the rules adopted by the commissioner of education as authorized under TEC, §49.006. This included approval of the Agreement for the Purchase of Attendance Credit, the Agreement for the Purchase of Attendance Credit (Netting Chapter 48 Funding) or Agreement for Purchase of Attendance Credit and Netting of Chapter 48 Funding If your school board chooses not to delegate contractual authority to the superintendent or if Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 15]] your board has designated the Alternate Approver role in TEAL to someone other than the superintendent and your superintendent is not the district approver on behalf of your district, then your district must submit the contract in original paper form. Please note that a contract submitted or mailed after the January 15, 2026, deadline will be considered delinquent. Provisions in the TEC, §48.257(c), allow districts to offset the reduction of excess local revenue against Chapter 48 funds. All districts will have the option to use state aid calculated under Chapter 48, Education Code, that is not described by TEC, §48.266(a)(3) as an offset to their attendance credit for purposes of reducing their local revenue level. Districts using this option are required to submit the district intent/choice selection form and complete an Option 3 netting contract by September 1, 2025. If your district qualifies to offset the reduction of excess local revenue against its state aid and your district intends to exercise Option 3 to reduce the district’s local revenue level, the district must execute the Agreement for the Purchase of Attendance Credit (Netting Chapter 48 Funding) contract on page 54. If your district does not qualify for the offset provision under TEC, §48.257(c), and has not previously received voter authorization to purchase attendance credits, your district must conduct an election. See Appendix D, on election procedures, for detailed information about the election process. Your district needs to conduct this type of election only once. If your district has conducted an election in the past, it need not conduct additional elections upon subsequent notifications. If your district elects to pay its cost of attendance credit separately, your district must sign the Agreement for the Purchase of Attendance Credit contract on page 52 or the Agreement for the Education of Nonresident Students contract on page 56. 3. Complete and submit the remaining FSP System form CAD Cost, District Partner Data & Payment Options: This form is used to submit estimated values for county appraisal district (CAD) costs, district partner data, and payment options. What procedures must our district follow in selecting a particular option? Once your district is officially notified that the district is subject to the provision of Chapter 49 in the summer (on or before approximately July 15), it must abide by all fiscal, procedural, and administrative requirements adopted by the commissioner, which include taking the following steps: • Complete and submit your district’s Excess Local Revenue District Intent/Choice Selection form via the Excess Local Revenue module of the online FSP Application. This form informs the state: Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 16]] o which option the district intends to exercise to reduce the district’s local revenue level o whether your district is using the offset provision: • Choice 1—for a district that will offset the reduction of excess local revenue against Chapter 48 funds, will have its state aid reduced by the amount owed for the total cost of attendance credit and will not be responsible for making recapture payments. • Choice 2—for a district that will not use the offset provision, will receive full state funding under Chapter 48, and will be responsible for making recapture payments from February 2026 through August 2026or one lump-sum payment in August 2026. • Choice 1 and Choice 2 – for a district that will offset the reduction of excess local revenue against Chapter 48 funds and will be responsible for making recapture payments from February 2026 through August 2026 or one lump-sum payment in August 2026. • Complete and submit the Option 3 Contract via the Excess Local Revenue module of the online FSP Application or send only one original of each contract by certified mail to the address shown at the end of these requirements. Do not send your districts contract to the commissioner’s office or any other address. Do not send your contract by fax. Do not send duplicates. The commissioner or his or her designee will approve or sign only one original of each contract. The signed contract will be available via a link at the bottom of the Contracts page of the Excess Local Revenue module of the online FSP Application or the agency will return a copy of the signed contract to your district if an original paper contract was sent. • To the extent possible, submit multiple contracts (such as an Option 3 combined with the technology consortium form of Option 4) or arrangements with multiple partners at the same time as one package. *Note: The Option 4 contracts are not submitted through the Excess Local Revenue module in the online FSP application; they are mailed in original paper form. • Ensure that corresponding contracts are submitted or postmarked by the deadlines specified in the calendar for the given year (see the Excess Local Revenue Calendar for School Year 2025- 2026 at the beginning of this manual). • Submit all other data via the Excess Local Revenue module of the online FSP Application. Please be sure to edit and successfully submit the remaining required Excess Local Revenue module forms: the CAD Cost, District Partner Data & Payment Options. Contract deadlines apply regardless of actions in previous years or continuing arrangements. The TEA encourages early submissions. • Send all documents and correspondence pertaining to Local Revenue in Excess of Entitlement to the following address. Note that this address does not include the name of the commissioner or any other specific individual. Texas Education Agency Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 17]] State Funding Division ATTENTION: Excess Local Revenue Actions 1701 N. Congress Ave. Austin, TX 78701-1494 Please direct questions about Excess Local Revenue to the Excess Local Revenue (Recapture) administrator in the TEA State Funding Division by email at recapture@tea.texas.gov. When does the TEA provide estimates of the cost of recapture? The TEA typically produces five estimates of the cost of recapture in a series of Cost of Recapture Reports during the course of the school year. These reports are referred to as the preliminary, payment, revised, near-final, and final reports. The TEA provides the preliminary Cost of Recapture Report in the early fall of the applicable year. If no information is available about your district’s choice of options when this report is produced, the TEA assumes that Option 3 will be exercised. Because current-year data are not yet available, the TEA may use prior-year data or estimates of current-year data for estimating recapture costs. These data include enrollment, Chapter 48 WADA, property values, and tax collections. The TEA provides the payment Cost of Recapture Report before the first payment due date in February. This version of the report reflects your district’s choice of option(s) and updated district data for CAD costs. This version of the report will also incorporate preliminary 2025 tax year property values for school year 2025- 2026. The TEA may provide a revised Cost of Recapture Report in the spring, the summer, or both. This version of the report incorporates any corrections to district data and, if applicable, property values adjusted for declines using the preliminary values for the applicable tax year certified by the Texas Comptroller at the end of January. This version of the report incorporates current-year PEIMS data collected in the fall data submission, which are used to recompute recapture costs. The TEA provides the near-final Cost of Recapture Report in the fall of the subsequent school year. For example, the agency will generate the school year 2025-2026 near-final Cost of Recapture Report in the fall of 2026. This version of the report incorporates any other corrections or updates that are necessary, including the final Available School Fund allocation used in the calculation of the hold harmless tax base. The TEA provides the final Cost of Recapture Report in April of the subsequent school year. For example, the agency will generate the school year 2025-2026 final Cost of Recapture Report in April 2027. This version of the report incorporates any necessary corrections to other data elements and your district’s M&O tax collections from the schedule of delinquent taxes receivable. Once the report becomes final by incorporating the tax collections, changes are limited to corrections of erroneous or inaccurate data elements that affect the excess local revenue. Districts that request changes to this report must provide sufficient documentation. Requests for changes to the report affecting any fiscal year that occur more than three years after the end of the state fiscal year for which the change is requested will not be accepted. Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 18]] How does our district estimate the local revenue in excess of entitlement? Your district can determine excess local revenue using a state aid Excel template. The state aid template provided by the Region 13 Education Service Center is available at http://www5.esc13.net/finance/index.html. The TEA strongly encourages districts to compare their own estimates of recapture with those found in the Cost of Recapture Report. Your district can access the current Cost of Recapture Report on the TEA School District State Aid Reports web page at https://tealprod.tea.state.tx.us/fsp/Reports/ReportSelection.aspx. How does our district make its recapture payments if it does not qualify for the netting option and chooses to pay some or all recapture costs under Option 3? If your district is exercising Option 3 or a combination of Options 3 and 4, districts have two options for making recapture payments. Option 1 is to make seven equal monthly payments and Option 2 is one lump-sum payment. Both payment options require an Agreement for the Purchase of Attendance Credit. Beginning in February of the applicable school year, recapture payments are due by the fifteenth of each month (unless the fifteenth falls on a weekend or a banking holiday, in which case payment is due the prior business day). The last payment for school year 2025-2026 is due on August 15, 2026. Your district must make recapture payments electronically from your district’s depository to the Texas Comptroller’s Funds Transfer Division, providing the depository with the following information: Routing Number: 114900164 Fed Account Name: TX COMP AUSTIN Account Number: 463600701 Account Name: CPA / Texas Education Agency Reference: ([Name of District] ISD) Attention: TEA / Excess Local Revenue If your district is exercising Option 4, your district must begin making payments to its partner district(s) in February or in one payment for the total amount required to be paid by the district no later than August 15 of the school year for which the agreement is in effect. Your district may negotiate the payment schedule with its partner(s), as long as your district makes its last payment no later than August 15, 2026. Any differences between the estimated and actual costs of recapture will be handled in the settle-up process described in the following subsection. Reductions in state aid payments to the partner districts that sell attendance credit to your district begin in February of each year. The state aid payment reductions occur with each payment received by the partner district in accordance with the FSP payment schedule, available at https://tealprod.tea.state.tx.us/fsp/Reports/ReportSelection.aspx. Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 19]] What is settle-up? Settle-up is a process of reconciling your district’s estimated costs of recapture with its actual costs of recapture for the 2025-2026 school year. There are two rounds of settle-up, each associated with a Cost of Recapture Report (see When does the TEA provide estimates of the cost of recapture?). The first round of settle-up is associated with the near-final Cost of Recapture Report. The TEA typically generates this report in September, following the school year that has just ended. At this “near-final”stage of settle-up, all data elements except final tax collections (from the schedule of delinquent taxes receivable) are incorporated in the near-final Cost of Recapture Report. The second round of settle-up is associated with the final Cost of Recapture Report. The TEA generates this report in April of the following school year. This report incorporates the tax collections reported in the PEIMS submission that reflects data reported in the annual financial audit (as required by the TEC, §44.008, and the Financial Accountability System Resource Guide) and any other updates that are available. Settle-Up: For Districts Exercising Option 3 or Option 3 in Combination with the Technology Consortium Form of Option 4 If your district exercises Option 3 or Option 3 in combination with the technology consortium form of Option 4, each Cost of Recapture Report will show your district’s near-final or final Option 3 cost compared to the amount your district paid. If your district’s near-final or final cost is more than the total amount paid, your district must pay the additional amount owed upon receipt of the report that shows the underpayment. Your district must make any payment owed electronically from your district’s depository to the Texas Comptroller’s Funds Transfer Division according to the instructions detailed in How does our district make its recapture payments if it does not qualify for the netting option and chooses to pay some or all recapture costs under Option 3? If your district’s near-final or final cost is less than the total amount paid, the TEA arranges for the overpayment to be refunded as soon as possible. If your district still has a school year 2025-2026 balance due as a result of final settle-up as of May 1, 2027, the TEA will notify your district of the balance, which must be paid by May 31, 2027. If your district does not pay the amount owed by May 31, 2027, the TEA will not provide the approval necessary for the district to adopt a tax rate applicable to the upcoming school year and may take other actions as permitted by Chapter 49. Settle-Up: For Districts Exercising Option 4 If your district exercises Option 4, it is your district’s responsibility to settle-up with its partner(s). This settle-up process includes paying any amount due to your district’s partner(s) and arranging for the payment of any amount due to your district from its partner(s). The near-final Cost of Recapture Report will compare the near-final amount of attendance credit needed to be purchased with the amount of attendance credit purchased. The final Cost of Recapture Reports will compare the final amount of Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 20]] attendance credit needed to be purchased with the amount of attendance credit purchased. After receiving the near-final and final Cost of Recapture Reports, your district must update the information about the amount of attendance credit purchased from each partner in the Excess Local Revenue module of the online FSP Application. Submitting updated information enables the TEA to make the appropriate adjustment to each partner’s state aid. Section 3: Options for Reducing Local Revenue in Excess of Entitlement This section discusses options for districts to reduce local revenue in excess of entitlement for the 2025-2026 school year Unless otherwise noted, your district refers to a district with local revenue in excess of entitlement (excess local revenue). What options are available to Reduce Local Revenue in Excess of Entitlement? Your district has five options available to reduce the district’s local revenue level in excess of entitlement. Your district may choose to: Option 1: Consolidate with another district (TEC, §§49.051– 49.054) Option 2: Detach property (TEC, §§49.101–49.105) Option 3: Purchase attendance credits from the state (TEC, §§49.151–49.158) Option 4: Contract to educate nonresident students from a partner district (TEC, §§49.201–49.205) Option 5: Consolidate tax bases with another district (TEC, §§49.254–49.260) Districts have historically selected Option 3. A voter election is required when exercising any form of Option 3 or Option 4. Successful elections conducted under TEC former Chapter 41, carry over into TEC, Chapter 49. If your district considers any other option, consult the Excess Local Revenue program administrator in the TEA State Funding Division at recapture@tea.texas.gov. Provisions in the TEC, §48.257(c), allow districts to offset the reduction of excess local revenue against Chapter 48 funds. All districts will have the option to use state aid calculated under Chapter 48, Education Code, that is not described by TEC, §48.266(a)(3) as an offset to their attendance credit for purposes of reducing their local revenue level. If your district selects Option 3, it will pay recapture to the state each month beginning in February 2026, or in one payment for the total amount required to be paid by the district not later than August 15 of the school year for which the agreement is in effect. The TEA advises your district to check its payment ledger, available at https://tealprod.tea.state.tx.us/fsp/Reports/ReportSelection.aspx, to verify payments and adjustments to its school year 2025-2026 recapture. Option 4 requires your district to reduce its local revenue level by agreeing to educate students in one or more partner districts by sending money directly to those districts. The cost for your district is based on Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 21]] the amount of attendance credit your district pays to a partner district to educate in order to reduce the district’s local revenue level. The practice of paying for the education of students in other districts is referred to as the “purchase” of attendance credit. Partner districts that participate in these partnerships are described as “selling” attendance credit. The FSP (state aid) payments from the state to the partner districts are reduced to reflect the receipt of this revenue from your district. The local revenue in excess of entitlement for a district that is exercising Option 3 or 4 is based on the cost of an attendance credit. The cost of attendance credit is established by the TEC, §49.153(a), which states that the total cost of the credit is the amount of: 1) the district’s maintenance and operations tax revenue that exceeds the level established under TEC, §48.257 Which of these options require voter approval? Options 3, 4, and 5 require voter approval. You can find information about election procedures in Appendix D. Once authorized by voter approval, these options may be exercised at any time in the future. What special requirements apply in choosing Option 4? If your district exercises Option 4 and receives any service or product from an entity that receives a portion of the gain from the Option 4 arrangement, your district must pay the fair market value for the service or product. For the purposes of this requirement, fair market value is defined as the price that would be paid by any other party had the gain from the Option 4 arrangement not been applied to reduce the cost. If your district exercises Option 4, it must disclose to the commissioner any other contractual or financial arrangement between your district and its partner(s) or between your district and any other entity that directly benefits from the distribution of the gain (see the TEC, §49.151). Any business transaction between your district and other entities must be at a fair market price. Your district must be prepared to document that any product or service it provides as part of a financial arrangement with its partner(s) has an open marketplace that can establish a fair market price. For example, your district could document this by providing evidence of previous sales of the product or service to unrelated parties. Your district may not demand or negotiate a discounted purchase price from a partner district or other related entity for products or services provided to your district that is a lower price than would be paid by an unrelated party. Your district may not make an Option 4 partnership agreement subject to any separate financial agreement between the districts that is not contained in the Chapter 49 agreement. The TEC, §49.151, limits the amount of attendance credit a district may sell. The district must ensure that the partner or partners do not exceed their respective limits on the amount of attendance credit available for purchase. If one or more partners sell attendance credit in excess of limit, the district will not receive credit for the purchase of attendance credit. The attendance credit purchased is sufficient in combination with any other actions taken under this chapter to reduce the district’s local revenue to a level that is equal to or less than the level established under TEC, §49.153. A list of potential partner Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 22]] districts and the respective limits on the amount of credit available to purchase is available on the TEA Excess Local Revenue webpage at https://tea.texas.gov/Finance_and_Grants/State_Funding/Excess_Local_Revenue/ . The agreement is not effective unless the commissioner certifies that the transfer of attendance credit under TEC, §49.153 will not result in any of the contracting districts’ local revenue level being greater than the level established under TEC, §48.257. How does our district participate in an Option 4 technology consortium? A technology consortium must be made up of at least three partner districts. Each partner district must be located, at least in part, in a county with a population of less than 40,000. Your district may be a member of the consortium, but it must pay full market value for all services received. The gain from the sale of attendance credit (for all partners combined) must be limited to 10 percent of your district’s cost of purchasing attendance credit. What happens if our district does not make Excess Local Revenue (Recapture) payments? If a district with local revenue in excess of entitlement fails to fully comply with all the requirements to reduce the district’s local revenue in excess of entitlement in accordance with a contract submitted to and approved by the commissioner for a school year in which the district is required to reduce the district’s local revenue level is required, the commissioner is required to take steps to ensure that district’s local revenue level is reduced to a level equal to or less that the level established under TEC, §48.257. These steps are prescribed by the TEC, Chapter 49, Subchapter G or Subchapter H. They include the detachment and annexation of property and school district consolidation. According to the TEC, §49.302, the commissioner will analyze the parcel data related to taxable property in the school district to determine whether the district’s local revenue level can be reduced through the detachment of the following types of property: 1) a mineral property; 2) real property used in the operation of a public utility, including a pipeline, pipeline gathering system, or railroad or other rail system; and 3) real property used primarily for industrial or other commercial purposes, other than property used primarily for agriculture or for residential purposes. If a final judgment of a court determines that a mineral interest may not be annexed and detached without an attendant annexation and detachment of the surface estate or any other interest in the same land, the detachment and annexation of a mineral interest includes the surface estate and each other interest in the land covered by the mineral interest. Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 23]] If detachment of these categories of taxable property would not reduce the district’s local revenue level in excess of entitlement, then the commissioner must consolidate the school district with one or more school districts to reduce the district’s local revenue level in excess of entitlement. What happens if the default is related to a prior school year? The commissioner will evaluate the status of all recapture payments owed from prior school years two times annually. Districts with unpaid balances from prior school years will be considered delinquent. First Evaluation The first evaluation of the status of recapture payments owed from prior school years will occur in September of each year following near-final settle-up calculations. The commissioner will notify delinquent districts of the amounts due on approximately October 15. A district that fails to make the recapture payments identified in this notice in full by October 15, will be considered to have defaulted on its recapture payments for a prior school year. If a school district is considered to be in default on its recapture payments as of October 15, the commissioner will notify the school district that it has defaulted on its recapture payments and that the commissioner will not certify the district to adopt a tax rate until the district’s local revenue has been reduced. The commissioner will also notify the district in default of the commissioner’s authorization to reduce the district’s revenue level under the TEC, Chapter 49, Subchapter G or Subchapter H. The notice of default will be sent to each district in default as soon as practicable but before May 31 following the October 15 default. The agency also notifies the affected school districts and county appraisal districts in which the affected property is located of the determination. Analyses of parcel data for districts with delinquent balances due for recapture payments for a prior year will begin as soon as practicable following the October 15 default. The analyses will be used to determine the method by which the commissioner will reduce the district’s revenue level. The commissioner will first seek to reduce the district’s revenue level through the detachment of property from each district that is in default. Detached property will be annexed to one or more districts that before any detachments or annexations are made in a year, the district’s taxable value of property does not exceed the value necessary to generate M&O tax revenue in the amount equal to the district’s entitlement under TEC, §48.202(a-1)(2). If the district’s local revenue level cannot be reduced for a district by detaching non-residential property, then the district must be consolidated with one or more districts to reduce the district’s local revenue level. Property may not be annexed to another district if the annexation would result in local revenue levels that exceed the levels provided by TEC, §48.257. Districts that are in default for a prior school year will be notified on or before May 31 of the action(s) the commissioner will take to reduce the district’s local revenue level. The commissioner’s action(s) to reduce local revenue will become effective July 1 of the current school year. Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 24]] Second Evaluation The second evaluation of the status of recapture payments owed from prior school years will occur in April of each year following final settle-up calculations. The commissioner will notify delinquent districts of the amount’s due no later than May 1. A district that fails to make the prior year recapture payments identified in this notice in full by May 31 will be considered to have defaulted on its recapture payments for a prior school year. If a school district is considered to be in default on its recapture payments as of May 31, the commissioner will notify the school district that it has defaulted on its recapture payments and that the commissioner will not certify the district to adopt a tax rate for a subsequent school year until the district’s revenue level has been reduced. The commissioner will also notify the district in default of the commissioner’s authorization to reduce local revenue under the TEC, Chapter 49, Subchapter G or Subchapter H. The notice of default will be sent to each district in default as soon as practicable following the May 31 default. The agency also notifies the affected school districts and county appraisal districts in which the affected property is located of the determination. Analyses of parcel data for districts with delinquent balances due for recapture payments for a prior year will begin as soon as practicable following the May 31 default. The analyses will be used to determine the method by which the commissioner will reduce the districts revenue level under the TEC, Chapter 49. The commissioner will first seek to reduce local revenue in excess of entitlement through the detachment of property from each district that is in default. Detached property will be annexed to one or more districts that are not subject to Chapter 49. If local revenue cannot be reduced to the amount under TEC, §48.257 by detaching nonresidential property, then the district must be consolidated with one or more districts to reduce the districts revenue level. Property may not be annexed to another district if the annexation would result in local revenue levels that exceed the levels provided by TEC, §48.257. Districts that are in default for a prior school year will be notified on or before May 31 of the action(s) the commissioner will take to reduce the district’s local revenue level. The commissioner’s action(s) to reduce the district’s local revenue level will become effective July 1 of the current school year. What happens if the default is related to the current school year? First Evaluation During May of each year, the commissioner will evaluate the status of districts with local revenue in excess of entitlement for the current school year. School districts that have not submitted the required documentation will be considered delinquent. Districts that have not complied with the payment schedules determined by statute, under Option 3, or determined by the Agreement for the Education of Nonresident Students contract between partner districts under Option 4 will also be considered delinquent. The commissioner will notify delinquent districts of the amount due no later than May 15, each year. A district that fails to make the minimum recapture payment identified in this notice in full by May 31, will be considered to have defaulted on its recapture payments for the current year. If a school district is considered to be in default on its recapture payments as of May 31, the commissioner will notify the school district that it has defaulted on its recapture payments and that the commissioner will Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 25]] not certify the district to adopt a tax rate until the district’s local revenue level is reduced. The commissioner will also notify the district in default of the commissioner’s authorization to reduce the district’s revenue level under the TEC, Chapter 49, Subchapter G or Subchapter H. The notice of default will be sent to each district in default on or before May 31. The agency also notifies the affected school districts and county appraisal districts in which the affected property is located of the determination. Analyses of parcel data for districts with delinquent balances due for recapture for the current year will begin no later than May 31. The analysis will be used to determine the method by which the commissioner will reduce the district’s local revenue level. The commissioner will first seek to reduce the district’s local revenue level through the detachment of property from each district that is in default. Detached property will be annexed to one or more districts that are not subject to Chapter 49 provisions. If the district’s local revenue level cannot be reduced for a district to the amount under TEC, §48.257 by detaching nonresidential property, then the district must be consolidated with one or more districts in order to reduce the district’s local revenue level. Property may not be annexed to another district if the annexation would result in local revenue that exceeds the levels provided by TEC, §48.257. Districts that are in default for the current school year will be notified on or before May 31 of the action(s) the commissioner will take to reduce the district’s local revenue level. The commissioner’s action(s) to reduce the district’s local revenue level will become effective July 1 of the same school year. Second Evaluation The second evaluation of the status of recapture payments owed for the current school year will occur in August. A district that fails to make the recapture payments in full by August 15 will be considered to have defaulted on its recapture payments for the current school year. If a school district is considered to be in default on its recapture payments as of the specified August date, the commissioner will notify the school district that it has defaulted on its recapture payments and that the commissioner will not certify the district to adopt a tax rate until the district has reduced the district’s local revenue level in excess of entitlement. The commissioner will also notify the district in default of the commissioner’s authorization to reduce the district’s local revenue level under the TEC, Chapter 49, Subchapter G or Subchapter H. The notice of default will be sent to each district in default as soon as practicable but before May 31, following the August default. The agency also notifies the affected school districts and county appraisal districts in which the affected property is located of the determination. Analyses of parcel data for districts with delinquent balances due for recapture for the current school year will begin as soon as practicable following the August default. The analysis will be used to determine the method by which the commissioner will reduce the district’s local revenue level. The commissioner will first seek to reduce the district’s local revenue level through the detachment of property from each district that is in default. Detached property will be annexed to one or more districts that are not subject to Chapter 49 provisions. If the district’s local revenue level cannot be reduced for the district by detaching nonresidential property, then the district must be consolidated with one or more districts to reduce the district’s local revenue level in excess of entitlement. Property may not be Texas Education Agency 39 Options and Procedures for Districts with Local Revenue In Excess of Entitlement 2025-2026 School Year [[PAGE 26]] annexed to another district if the annexation would result in local revenue that exceeds the levels provided by TEC, §48.257. Districts that are in default for the current school year will be notified as soon as practicable after the default but before May 31, of the action(s) the commissioner will take to reduce the district’s local revenue level. The commissioner’s action(s) to reduce the district’s local revenue level will become effective July 1, of the same school year. What happens if our district does not call an election? If by September 1, the commissioner determines that a school district will not be able to reduce the district’s local revenue level for the current year due to failing to call an election to authorize one or more options under TEC, §49.002, the commissioner will order the detachment and annexation of property under Chapter 49, Subchapter G or consolidation under Subchapter H. The commissioner will notify the affected school districts and appraisal districts of this decision as soon as practicable, but by May 31. What happens if our district calls an election but the voters don’t authorize an option to reduce the districts’ local revenue level? If the commissioner determines that a school district will not be able to reduce the district’s local revenue level for the current year, because the voters did not authorize an option(s) to reduce the district’s local revenue level, the commissioner will order the detachment and annexation of property under Chapter 49, Subchapter G or consolidation under Subchapter H, specifying the portion of the taxable value of the property to be detached or annexed. The commissioner will notify the affected school districts and appraisal districts of this decision as soon as practicable after receiving the canvassed results, but by May 31.

**TEA manual: appraisal cost reduction**

> If your district exercises Option 3 or a combination of Options 3 and 4 and pays appraisal costs charged by a CAD, your district is eligible for a reduction in its recapture costs (“CAD cost reduction”), as authorized in the TEC, §49.157. The reduction applies to appraisal costs only and not to costs that may be incurred for tax collections.

**TEA manual: settle-up**

> Settle-up is a process of reconciling your district’s estimated costs of recapture with its actual costs of recapture for the 2025-2026 school year. There are two rounds of settle-up, each associated with a Cost of Recapture Report (see When does the TEA provide estimates of the cost of recapture?). The first round of settle-up is associated with the near-final Cost of Recapture Report. The TEA typically generates this report in September, following the school year that has just ended. At this “near-final”stage of settle-up, all data elements except final tax collections (from the schedule of delinquent taxes receivable) are incorporated in the near-final Cost of Recapture Report. The second round of settle-up is associated with the final Cost of Recapture Report. The TEA generates this report in April of the following school year. This report incorporates the tax collections reported in the PEIMS submission that reflects data reported in the annual financial audit

### 9.3 Shanker Institute / Rutgers, School Finance Indicators Database, Texas state profile (2022-23 school year) (secondary)

- Type: secondary
- Issuing body: Albert Shanker Institute and Rutgers University (School Finance Indicators Database)
- Date: 2022-23 school year profile (page 1 header "2022-23 SCHOOL YEAR"); the file name is profiles26_tx.pdf
- URL: https://schoolfinancedata.org/sites/default/files/data/profiles26_tx.pdf (loaded: HTTP 200, application/pdf, 679,975 bytes; accessed 2026-12-18)
- Pinpoint: Page 1, Contextual Stats table, "Percent revenue from state sources"; page 2 notes
- Note: The profile gives only the state share (28.1 percent for Texas against 44.7 for the U.S.). It does not give local or federal shares and I infer none. The data note (quoted below) says the state-revenue share is for FY 2023, from the U.S. Census Bureau Annual Survey of School System Finances, although the profile is headed "2022-23 SCHOOL YEAR". The Summary sentence quoted below carries the profile's own score and rank; the Atlas does not rate states (CLAUDE.md), so it is quoted only so the writer knows it exists and should not be used.

**Shanker profile, page 1: context table (state share)**

> 2022-23 SCHOOL YEAR TEXAS CONTEXTUAL STATS TX U.S. Summary: This 2022-23 profile of Texas's public K-12 school finance system focuses on three core indicators: fiscal effort, statewide adequacy, and equal opportunity. On a weighted average of these three measures, with performance assessed relative to that of other states (see back), Texas scores 16 out of 100, which ranks 44th out of the 47 states with possible ratings. Child (5-17yo) poverty rate (%) 17.6 15.3 Public school coverage (%) 88.5 85.1 Percent revenue from state sources 28.1 44.7

**Shanker profile, notes: data source for the state revenue share**

> § Non-SFID data sources (“Contextual Stats” table): 1) Child (5-17 year old) poverty (2023) from the U.S. Census Bureau's Small Area Income and Poverty Estimates (SAIPE) program; 2) see SID documentation for school coverage estimates; 3) percent of total (FY 2023) revenue from state sources from the U.S. Census Bureau Annual Survey of School System Finances;

**Shanker profile, page 1: summary sentence**

> Summary: This 2022-23 profile of Texas's public K-12 school finance system focuses on three core indicators: fiscal effort, statewide adequacy, and equal opportunity. On a weighted average of these three measures, with performance assessed relative to that of other states (see back), Texas scores 16 out of 100, which ranks 44th out of the 47 states with possible ratings.


---

## 10. Cross-references to documents quoted elsewhere

- Basic allotment by year: no single official table was found. The statute prints $6,160 (4.2) and, with the $55 guaranteed yield increment adjustment (3.1), the LBB says $6,215 for 2026-27 (9.1). H.B. 3 (2019) replaced $4,765 with $6,160 (6.1, enrolled text). The HRO analysis (6.1) says the basic allotment in the committee substitute was $6,030 and that the then-current figure was $5,140 in one place and $4,765 in another (the HRO text is not the enrolled bill; see Conflicts C2).
- Recapture totals by year, number of districts paying, share of M&O revenue: LBB Figure 155 (9.1).
- FSP total, state and local split 2026-27: LBB (9.1).
---

## 11. Secondary sources (all secondary)

### 11.1 Texas Standard / TPR, "Texas' school finance system is controversial. This district is suing to change it" (July 26, 2026) (secondary)

- Type: secondary (news report, radio interview transcript)
- Issuing body: Texas Public Radio / Texas Standard (Sarah Asch)
- Date: July 26, 2026
- URL: https://www.tpr.org/text/education/2026-07-26/texas-school-finance-system-is-controversial-this-district-is-suing-to-change-it (accessed 2026-12-18)
- Pinpoint: Full text
- Note: The report describes a new suit by Midland ISD against the Texas Education Agency (Commissioner Morath named as defendant). The statements are those of a reporter quoted in the piece; I did not find the petition, the court, or any ruling. No claim in this packet depends on the suit's outcome. The reporter also states that Gov. Greg Abbott has made abolishing the school tax system part of his platform; that is not a legal or enacted fact.

**TPR: the suit**

> But Midland ISD says the state has gone well beyond just sharing the wealth. The district argues now that the law effectively dictates how much local schools have to tax and how much of that money they can keep and spend. This is the subject of a new lawsuit against the Texas Education Agency.

**TPR: the claim as reported**

> “Midland is saying that the most recent overhaul to that Robin Hood system in 2019 gave the state too much discretion, and they’re arguing that that constitutes a statewide property tax which is not allowed under the state constitution,” Yu said. “They’ve also made noise about how much bigger recapture payments [are], which is the check that they send annually, along with about 200 other school districts to the state government.

**TPR: the last Supreme Court ruling and the possible outcomes**

> The lawsuit focuses less on how the funding is redistributed and more on who actually controls local taxation, Yu said. The Texas Supreme Court last weighed in on the recapture system about a decade ago.

### 11.2 Texas Standard, "Texas voters approve 17 constitutional amendments, from tax cuts to water infrastructure" (November 2025) (secondary)

- Type: secondary (news report)
- Issuing body: Texas Standard
- Date: November 2025 (the page date was not captured in my text conversion)
- URL: https://texasstandard.org/stories/texas-election-proposition-results-2025/ (accessed 2026-12-18)
- Pinpoint: Paragraph on Propositions 13 and 11
- Note: The report says "$60,0000" (typo in the source) for the Proposition 11 exemption; the amount in the constitution is $60,000 (1.4). The official canvass is not in this packet.

**Texas Standard: Propositions 13 and 11**

> Most consequential among them are ballot Proposition 13, which increases the homestead exemption for all homeowners from $100,000 to $140,000, and Proposition 11 which gives senior citizens and those with disabilities an extra $60,0000 exemption.

---

## 12. Added 2026-12-18 by the main session (gap research)

Fetched with plain `curl` (HTTP 200). Each quote below was matched by script against the downloaded text before it was written here. This section supersedes the matching items under Not found (current compression percentage; education savings account status; the Midland ISD suit).

### 12.1 Texas Education Agency, "Tax Year 2026 Maximum Compressed Tax Rates" (letter, June 18, 2026)

- Type: agency document
- Issuing body: Texas Education Agency
- URL: https://tea.texas.gov/taa-letters/tax-year-2026-maximum-compressed-tax-rates (accessed 2026-12-18)
- Note: Fills the "current state compression percentage" gap listed under Not found.

**Effect of compression on funding**

> It is important to remember that Tier One tax compression does not impact the overall level of funding to which a district is entitled. Rather, tax compression only impacts the balance of state and local share of a school district’s total Tier One entitlement.

**State rate for tax year 2026**

> TY 2026 State Compression Rate: 0.6322 × (1.025 ÷ 1.036) - 0.0000 = $0.6254

**Growth estimate**

> compares the extent to which estimated statewide property value growth (set by the General Appropriations Act at 3.60 percent for TY 2026) exceeds 2.5 percent

**Limit on local compression**

> In order to maintain tax rate equity, no district may have an MCR less than 90 percent of any other district. The limit on local compression for TY 2026 is $0.5628 ($0.6254* 0.90). This results in a range of possible TY 2026 MCRs of $0.5628 to $0.6254.

**Golden and copper pennies**

> Tier Two Copper Pennies 9 – 17 Voter Approval Required (or previously authorized in prior tax year) Tier Two Golden Pennies 6 – 8 Voter Approval Required (or previously authorized in prior tax year) Tier Two Golden Pennies 1 – 5 No Voter Approval Required

**Maximum M&O rate**

> The maximum M&O tax rate for any district in TY 2026 will be $0.7954 ($0.6254 + $0.17)1. Districts with local compression that exceeds state compression will have a lower maximum M&O tax rate.

**Footnote 1**

> 1 Except for certain Harris County districts with special authorization.

### 12.2 Texas Education Agency, "Final Maximum Compressed Tax Rates (MCR) and Adoption of Tax Rate for Tax Year 2026" (letter, August 27, 2026)

- Type: agency document
- Issuing body: Texas Education Agency
- URL: https://tea.texas.gov/taa-letters/final-maximum-compressed-tax-rates-mcr-and-adoption-tax-rate-tax-year-2026 (accessed 2026-12-18)

**State maximum confirmed**

> districts that did not submit their SY 2026-2027 LPVS will receive as their MCR the lesser of the state maximum compression rate of $0.6254 or their prior-year MCR.

### 12.3 Texas Comptroller, news release on Texas Education Freedom Accounts (August 13, 2026)

- Type: agency document (news release; advocacy statements by the Comptroller are not used)
- Issuing body: Texas Comptroller of Public Accounts
- URL: https://comptroller.texas.gov/about/media-center/news/20260813-comptroller-don-huffines-announces-100000-students-receiving-texas-education-freedom-accounts-1786645098165 (accessed 2026-12-18)

**Students funded**

> The new awards bring the number to 101,600, and that figure is expected to increase as additional awards are made.

**Waitlist**

> More than 100,000 students remain on the program waitlist for the 2026-27 school year.

### 12.4 Texas Comptroller, Texas Education Freedom Accounts site: "2027-28 Funding Will Be Decided by the Legislature" (December 8, 2026)

- Type: agency document
- Issuing body: Texas Comptroller of Public Accounts
- URL: https://educationfreedom.texas.gov/newsupdates/2027-28-funding-will-be-decided-by-the-legislature/ (accessed 2026-12-18)

**Next budget**

> Funding for the Texas Education Freedom Accounts during the 2027-28 school year will be decided by the 90th Legislature and approved by the governor.

**Session**

> Any changes to the program must be made by the Texas Legislature during its next legislative session, which begins in January.

### 12.5 Supreme Court of Texas, Orders Pronounced August 12, 2026

- Type: court order list (primary)
- Issuing body: Supreme Court of Texas
- URL: https://www.txcourts.gov/media/1463173/supreme-court-of-texas-orders-08-12-2026.pdf (accessed 2026-12-18)
- Note: The order list gives no reasons and does not describe the case. Order lists of Aug. 21 and 28, Sept. 9, Oct. 2 and 30, Nov. 6 and 20, and Dec. 4 and 11, 2026 were also searched; none has another entry for Midland ISD. Lists of other dates were not checked.

**Mandamus petition denied**

> THE FOLLOWING PETITION FOR WRIT OF MANDAMUS IS DENIED: 26-0867 IN RE MIDLAND INDEPENDENT SCHOOL DISTRICT; from Travis County motion for emergency relief denied

### 12.6 Bloomberg Tax, "Texas High Court Appoints Judges in School Funding Challenge" (August 12, 2026) (secondary)

- Type: secondary (news report; only the free opening paragraphs were served)
- URL: https://news.bloombergtax.com/daily-tax-report/texas-high-court-appoints-judges-in-school-funding-challenge (accessed 2026-12-18)

**Three-judge panel**

> A special three-judge panel will preside over a school district’s constitutional challenge to Texas’s public education funding system that redistributes property tax revenue, according to a high court order issued Wednesday.

**The claim**

> Midland Independent School District’s suit alleges aspects of the school funding system violate local government bodies’ constitutional authority to levy property taxes.

### 12.7 Morath (2016), further passages on recapture before H.B. 3, via Harvard Caselaw Access Project

- Type: court opinion
- URL: https://static.case.law/sw3d/490/cases/0826-01.json (accessed 2026-12-18)

**Recapture thresholds before 2019**

> Recapture depends on the tax rate. For M & O tax pennies up to a district’s compressed rate, the district is subject to recapture if property wealth per weighted student exceeds certain levels, $476,500 in 2012-13 and $495,000 in 2013-14. There is no recapture for golden pennies, hence one reason for their name. For copper pennies, recapture applies to districts with property wealth per weighted student greater than $319,500.

**Use of attendance credits under S.B. 7**

> The last option was the one used by almost all districts whose property wealth exceeded the cap

**Wealth ratio in 2016 and recapture**

> Suffice it to say that the ratio in today’s case remains huge. But this metric is of limited value today because of recapture, a process intended to address this particular disparity.

### 12.8 Texas Education Agency, "1993-1994 to 2026-2027 Recapture Paid by District" (Excel, October 2026)

- Type: agency data file
- URL: https://tea.texas.gov/about-tea/state-funding/state-funding-reports-and-data/recapture-paid-by-district.xlsx (accessed 2026-12-18)
- Note: The five largest values in the "2025 Total Recapture" column, read by script from the sheet "FY94-FY27", with the same districts' "2024 Total Recapture" values. Only the 2026 and 2027 columns carry near-final or preliminary footnotes. The file's 2025 rows do not sum to the LBB's 2025 estimate, so the page does not total them.

| District | 2024 | 2025 |
|---|---|---|
| AUSTIN ISD | 660,964,789 | 769,459,155 |
| PECOS-BARSTOW-TOYAH ISD | 196,989,563 | 198,126,300 |
| PLANO ISD | 134,315,153 | 136,310,329 |
| WINK-LOVING ISD | 137,907,991 | 122,639,768 |
| EANES ISD | 90,350,821 | 93,207,488 |

---

## 13. Added 2026-12-18 after owner review

Each quote below was matched by script against the downloaded text. This section supersedes the matching items under Not found.

### 13.1 Morath (2016): the 2011 cut and 2013 restoration in dollars, via Harvard Caselaw Access Project

- Type: court opinion
- URL: https://static.case.law/sw3d/490/cases/0826-01.json (accessed 2026-12-18)
- Note: The first packet wrongly listed these amounts as not found.

**Cut**

> The Legislature cut FSP funding by $4 billion for the biennium. The Legislature also cut funding for special programs and grants by $1.3 billion.

**Restoration**

> the 83rd Legislature restored some of this lost funding in 2013, adding $3.4 billion in FSP funding and another $2.2 billion to adjust for enrollment growth. It brought back $290 million in funding for special programs and grants. The FSP basic allotment was increased to $4,950 for the 2013-14 school year, and $5,040 for the 2014-15 year.

### 13.2 Legislative Budget Board, Fiscal Size-Up 2012-13 (legislative staff analysis)

- Type: legislative staff analysis
- URL: https://www.lbb.texas.gov/Documents/Publications/Fiscal_SizeUp/Fiscal_SizeUp_2012-13.pdf (accessed 2026-12-18)
- Pinpoint: printed p. 221

**Reduction**

> to reduce the projected cost of the FSP in the 2012–13 biennium by decreasing school district and charter school entitlement under the funding formulas by $4.0 billion.

**Measured against**

> total FSP funding for the 2012–13 biennium is $4.0 billion less than what school district entitlement was projected to be for the 2012–13 biennium prior to the actions of the Eighty-Second Legislature.

### 13.3 Legislative Budget Board, Fiscal Size-Up 2014-15 (legislative staff analysis)

- Type: legislative staff analysis
- URL: https://www.lbb.texas.gov/Documents/Publications/Fiscal_SizeUp/Fiscal_SizeUp_2014-15.pdf (accessed 2026-12-18)

**Increase**

> The Eighty-third Legislature authorized entitlement increases of $3.4 billion for the 2014–15 biennium primarily through two mechanisms—restoration of the funding reductions achieved during the 2012–13 biennium through the Regular Program Adjustment Factor authorized by the Eighty-second Legislature and increases to the Basic Allotment.

### 13.4 H.B. 2 (2025), enrolled, sec. 4.54: special education weights in effect before September 1, 2026 (bracketed text is deleted)

- Type: session law
- URL: https://capitol.texas.gov/tlodocs/89R/billtext/html/HB00002F.htm (accessed 2026-12-18)

**Mainstream weight**

> for the highest tier of intensity of service for which the student qualifies [1.15].

**Other arrangements**

> [Homebound 5.0 [Hospital class 3.0 [Speech therapy 5.0 [Resource room 3.0 [Self-contained, mild and moderate, regular campus 3.0 [Self-contained, severe, regular campus 3.0 [Off home campus 2.7 [Nonpublic day school 1.7 [Vocational adjustment class 2.3]

### 13.5 Texas Education Agency, Intensity of Services Special Education Funding Model Resources (FAQ, updated June 2026)

- Type: agency document
- URL: https://spedsupport.tea.texas.gov/resource-library/intensity-services-special-education-funding-model-resources (accessed 2026-12-18)

**2026-27 weights not set; floor**

> TEA will need to receive data before any estimates around weights and dollar amounts can be given. However, for the 2026-2027 school year ONLY, school systems will receive at least what they would receive under the instructional arrangement/setting system

### 13.6 Texas Education Agency, H.B. 2 implementation letter on FSP formula changes

- Type: agency document
- URL: https://tea.texas.gov/taa-letters/house-bill-2-hb-2-implementation-foundation-school-program-fsp-funding-formula-changes (accessed 2026-12-18)

**Basic allotment**

> The Basic Allotment (BA) is increased from $6,160 to $6,215 ($6,160 plus the GYIA amount of $55) per student in average daily attendance (ADA) for the 2026-2027 biennium.

**Later bienniums**

> Effectively, the legislature has adopted a policy change so that the Basic Allotment will automatically increase in future years, at a rate akin to the level of property values increases across the state.

### 13.7 Midland ISD v. Morath, Original Petition for Declaratory Judgment (Travis County), as posted by Midland ISD

- Type: court filing (plaintiff's pleading; allegations, not findings)
- URL: https://midlandisd.community.diligentoneplatform.com/document/22bce204-4065-4c81-862d-e3146070ec7f/ (accessed 2026-12-18)
- Note: The posted copy leaves the taxpayer plaintiffs' names and the court number blank, so the filed version may differ.

**Relief a**

> Declaring that the MCR levy mandate of Texas Education Code §§ 48.255, 48.2551, 48.2552, and 48.2561 and the recapture provisions of Texas Education Code Chapter 49 constitute a prohibited state ad valorem tax in violation of Article VIII, Section 1-e of the Texas Constitution, because the State mandates the levy, the Commissioner sets the rate, and the State prescribes the distribution of proceeds, leaving Midland ISD’s Board without meaningful discretion over any element of the tax;

**Relief b**

> Declaring that the Tier One MCR levy violates Article VII, Section 3 of the Texas Constitution because it has never been submitted to Midland ISD’s qualified property-taxpaying voters for approval;

**Relief e**

> Declaring that recapture proceeds under Texas Education Code Chapter 49, as currently administered, constitute a mechanism of general state finance rather than constitutionally permissible equalization, and exceed the authority Edgewood IV recognized as permissible;

### 13.8 Permian Press, three reports on the Midland suit (July 25, September 1 and October 27, 2026) (secondary)

- Type: secondary (news)
- URL: https://www.permianpress.com/misds-recapture-lawsuit-three-judges/ (September 1) (accessed 2026-12-18)
- Other URLs: https://www.permianpress.com/misd-sues-texas-over-robin-hood/ ; https://www.permianpress.com/misd-approves-59-7m-robin-hood-payment-4-6m-campus-sale/

**Cause number**

> The Permian Press paid for and reviewed the publicly available court documents in case D-1-GN-26-006002 for this article.

**Appeal**

> Once the three-judge court issues its ruling, any appeal goes directly to the Texas Supreme Court, bypassing the Austin-based Third Court of Appeals

**Status**

> As of Sept. 1, no new hearing date had been set, the state had not formally responded to MISD’s lawsuit, and no other school districts had joined the case.

---

## Not found

- Laws of Texas for S.B. 1 (1990, 71st Leg., 6th C.S.), S.B. 351 (1991, 72nd Leg., R.S.), H.B. 72 (1984, 68th Leg., 2nd C.S.) and the Gilmer-Aikin laws (1949): Texas Legislature Online returned HTTP 404 for https://capitol.texas.gov/tlodocs/72R/billtext/html/SB00351F.htm and https://capitol.texas.gov/tlodocs/716/billtext/html/SB00001F.htm; I did not look for H.B. 72 or the 1949 acts at other hosts. The opinions (Edgewood II, III, IV; Rodriguez) are the only sources here for what these laws did. TEA's draft manual (9.2) names "Senate Bill 1019 in 1989, Senate Bill 1 in 1990, and Senate Bill 351 in 1991" as overturned; no other fetched source mentions S.B. 1019.
- S.B. 7 (1993) session-law chapter number and its LBB fiscal note (the path https://capitol.texas.gov/tlodocs/73R/fiscalnotes/html/SB00007F.htm returned HTTP 404).
- Fiscal note for S.B. 2 (88th Leg., 2nd C.S., 2023): https://capitol.texas.gov/tlodocs/882/fiscalnotes/html/SB00002F.htm returned HTTP 404. No document in this packet prints the dollar cost of the 2023 compression and homestead relief.
- The 2011 reduction in school funding and the 2013 restoration, in dollars: not found in any fetched source other than the sentence in Morath (8.7). An LBB or TEA document stating the amounts was not located.
- Anything enacted or decided in 2026: the statute files carry no 2026 history lines. I did not search the 2026 legislative record or any special session of 2026. The LBB Fiscal Size-Up is dated December 2025; TEA's July 2026 documents (9.2) are the newest official documents in the packet. Pending items for the 2027 session: none found in an official source.
- The Midland ISD suit (11.1): no petition, court, cause number or ruling was found; the only source is a news report. No Texas Supreme Court school finance decision after Morath (2016) was found (I searched; HCAP covers to about 2018).
- The official Secretary of State results for the November 4, 2025 constitutional amendment election (Propositions 11 and 13, the homestead amendments S.J.R. 85 and S.J.R. 2): the SOS URLs I tried (https://www.sos.state.tx.us/elections/historical/nov2025.shtml) returned a 49,701-byte page with a canonical link to https://www.sos.texas.gov/redirect and no results; the results application is script-rendered. The constitution's history line (1.4) and a news report (11.2) are what the packet has.
- The current state compression percentage and districts' maximum compressed rates as numbers: not printed in any fetched document. The statute gives the formula and the 93 percent ceiling (5.1); the LBB gives the additional 3.31 percentage point reduction (9.1). TEA posts maximum compressed rates by district; I did not find that posting.
- A statewide total of recapture paid for each year as printed by TEA: the TEA spreadsheet has per-district rows only (9.2). The LBB (Figure 155, 9.1) is the source for annual totals and districts paying; its 2024 to 2027 figures are estimates or projections.
- The status of the education savings account program after enactment (applications, first payments, enrollment) and the comptroller's program pages: not looked up (6.8).
- The text of H.B. 3 (2019) as an annotated "bill analysis" at the enrolled stage from the House Research Organization or the Senate Research Center: the HRO analysis I obtained is of the committee substitute (April 3, 2019). The path https://capitol.texas.gov/tlodocs/86R/analysis/html/HB00003F.htm returned HTTP 404.
- A primary source for the early-agreement discount the owner asked about: I found no "early agreement" discount in ch. 49. The only credit in ch. 49 is the appraisal-cost credit in 49.157 (2.3), and 49.154 sets monthly or lump-sum payment (not a discount).
- The Foundation School Program's contracting-for-nonresident-students (Option 4) volumes and the number of districts using each option: not found in an official document.
- The text of S.B. 568, S.B. 569, S.B. 1490 (2025) and H.B. 8 (2nd C.S., 2025): not read (6.9).
- The unquoted passages of cases: the dissenting and concurring opinions in Edgewood II to IV, WOC I and II, Morath and Rodriguez were not read beyond HCAP's judges lines.

---

## Conflicts and discrepancies

- C1. LBB state share, 2027. The text says "50.4 percent for fiscal year 2027, or 52.4 percent for fiscal year 2026 and 53.1 percent for fiscal year 2027" when only M&O is counted (9.1); Figure 154 prints 53.0% for fiscal year 2027 M&O. Both are quoted. Figure 153 prints 50.4% for 2027 combined.
- C2. Basic allotment before H.B. 3. The HRO analysis (6.1) says the committee substitute would raise the basic allotment "from $4,765 to $6,030" in one place and "from $5,140" in another; the enrolled bill (6.1) prints "$6,160 [$4,765]" in s. 48.051. The enrolled text controls; the HRO text is of an earlier version.  The LBB prints both the $55 adjustment and the $6,215 basic allotment for 2026-27 (9.1).
- C3. Number of districts with recapture. LBB Figure 155: districts paying recapture 207 (2026) and 213 (2027) (projected); TEA notification lists: 358 districts notified for 2025-26 and 395 notified for 2026-27. These measure different things (paying vs. notified); TEA says districts on the list "do not necessarily owe recapture".
- C4. Recapture totals. The 2026-27 recapture appropriation is $4.9 billion (LBB, quoted in 9.1: "appropriated recapture receipts contribute $4.9 billion of the FSP appropriation"; Figure 152 prints $4,934.1 million); Figure 155 shows $2,428.9 million for 2026 and $2,505.2 million for 2027 (the sum is not printed by the LBB and I do not state it). The $4.9 billion is "budgeted" appropriation; Figure 155 is projected total recapture paid. The LBB gives two numbers for the reduction in recapture from the 2025 legislation: $1.6 billion lower than prior-law projections (Figures 151 and 155 text) and a $1.1 billion decrease from the 2024-25 budgeted level (appropriation). The packet quotes both and does not blend them.
- C5. Rodriguez date in the TEA manual. The TEA draft manual (9.2) says "In 1971, Rodriguez v. San Antonio Independent School District"; the Supreme Court decided the case on March 21, 1973 (8.1) and the three-judge court ruled in December 1971 (Rodriguez, 8.1).
- C6. Edgewood case names. The user's "Edgewood III" is Carrollton-Farmers Branch ISD v. Edgewood ISD, 826 S.W.2d 489 (Tex. 1992); the page at 826 S.W.2d 488 is the court's Judgment in the same cause (8.4). The TEA manual says all four Edgewood decisions were handed down in "the 1980s": the four opinions are 1989, 1991, 1992, 1995 (the TEA text says the litigation "was strongly pursued" in the 1980s).
- C7. Statute year. The code files carry history through the 89th Legislature (2025); H.B. 2 (2025) provisions effective September 1, 2026 are in the text now (special education allotments in 48.102, 48.1021). A reader before September 1, 2026 would have seen a different 48.102; the files I downloaded on 2026-12-18 are the post-effective text with history lines noting the dates.
- C8. Candidate names (not a conflict between sources). Candidate case names and holdings in the instruction all match HCAP: Rodriguez 411 U.S. 1 (1973); Edgewood I 777 S.W.2d 391 (1989); Edgewood II 804 S.W.2d 491 (1991); Edgewood III 826 S.W.2d 489 (1992); Edgewood IV 893 S.W.2d 450 (1995); WOC I 107 S.W.3d 558 (2003); WOC II 176 S.W.3d 746 (2005); Morath 490 S.W.3d 826 (2016). The instruction's "Neeley v. West Orange-Cove CISD" is right for WOC II; the HCAP caption for WOC I is "West Orange-Cove Consolidated I.S.D. v. Alanis". The instruction's "HB 1 (2006, 3rd called session)": confirmed (H.B. 1, 79th Leg., 3rd C.S., Ch. 5). "SB 2 (2025) ESA" is S.B. 2 (89th Leg., R.S.), not the 2023 S.B. 2.

---

## Verification

On 2026-12-18 a script re-read this file, took every block quote (each run of consecutive lines starting with ">", split at empty ">" lines), collapsed whitespace, and searched for it in the downloaded source text files (statute, bill, bill-history, PDF, HTML and HCAP text copies in the scratchpad folder). Result: 390 quote blocks checked, 0 not found. The check shows each quote occurs in a fetched file; it does not check that I chose the right passage.

---

## Added 2026-12-20: revenue shares (NCES)

### NCES, Revenues and Expenditures for Public Elementary and Secondary Education: FY 2024 (NCES 2026-008)

- Type: federal agency report (primary); provisional data
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-20
- Note: Thousands of dollars. Table 1 columns: total, local, state, federal revenues; then expenditures. Small digits after a figure are footnote marks.

**Fact:** PDF p. 12, table 1 — Texas revenues and expenditures

> Texas 89,400,375 42,600,503 34,516,726 12,283,145 94,225,062 71,352,626 17,271,509 5,600,927

**Fact:** PDF p. 18, table 4 — Texas students; current spending per student

> Texas 5,532,518 12,897

**Fact:** PDF pp. 13-14, table 2 — Total revenue per student, FY 2024: Texas $16,159; United States $21,065

### USAFacts, How are public schools in Texas funded? (secondary)

- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/texas/
- Accessed: 2026-12-20

**Fact:** Shares, 2023-24: state 38.6 percent, local 47.7 percent, federal 13.7 percent

## Added 2026-12-30 (recheck before publication)

### Supreme Court of Texas, Misc. Docket No. 26-9106 (primary)

- URL: https://www.txcourts.gov/media/1463930/269106.pdf
- Accessed: 2026-12-30

**Fact:** Justice Kevin Jewell replaced Justice Emily Miskel on the Midland ISD panel. Dated December 23, 2026.

> is appointed to replace the Hon. Emily Miskel, Fifth Court of Appeals

### TEA, Special Education Funding Updates (primary)

- URL: https://tea.texas.gov/taa-letters/special-education-funding-updates
- Accessed: 2026-12-30

**Fact:** 2026-27 weights and amounts are not final until September 2027; payments use planning estimates.

> will not be finalized until near-final settle up in September 2027

> TEA will flow funds to school systems using legislative planning estimates (LPE) during the school year
