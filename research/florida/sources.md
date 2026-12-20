# Florida source packet

State: Florida (FL)
Packet compiled: 2026-12-18 (all URLs accessed 2026-12-18)
Compiled by: source-researcher subagent. No page text is drafted here. Every block quote below was copied by script from a downloaded copy of the source. Statute and constitution pages were converted from HTML to text; the page markup uses an em space after subsection numbers, which I converted to a single ordinary space, and I joined nothing else. Court opinions are the Harvard Caselaw Access Project JSON (the opinion text field), with each paragraph kept as the file gives it. PDFs were converted with the macOS PDFKit text layer, so table rows come out as run-on text.

## How these sources were retrieved (read before relying on the packet)

- Sites that answered plain `curl` with HTTP 200 and were used: www.leg.state.fl.us (Online Sunshine: Florida Statutes and Constitution), flsenate.gov (statutes for 1999 and 2025, bill summaries, FEFP workpapers, conference report), laws.flrules.org (Laws of Florida, ch. 2023-16), oppaga.fl.gov, static.case.law (Harvard Caselaw Access Project), schoolfinancedata.org, and fsfoa.starchapter.com (a hosting site for a Florida Department of Education slide deck).
- Blocked: www.fldoe.org (the Florida Department of Education site) answered every plain `curl`, including robots.txt, with HTTP 403 "Access Denied" from an Akamai edge. I did not work around it. No fldoe.org page or file was used. The Department's FEFP calculations and "Funding for Florida School Districts" explainer are therefore listed under Not found. The one Department document in this packet (4.3) is a slide deck the Department's Deputy Commissioner gave to the Florida School Finance Officers Association; I got it from the association's file host, not from fldoe.org.
- Search-engine results were used only to discover URLs. No quote below comes from a search excerpt.
- Statute text. The Online Sunshine pages are headed "The 2026 Florida Statutes" and carry session-law notes through ch. 2026-233 (the 2026-27 budget implementing law). That is the newest compiled text I could reach, so it is the text quoted in sections 2 and 3. I also downloaded the flsenate.gov "2025 Florida Statutes" copy of s. 1011.62 and quote it only where it differs (2.3, item 2025 text of (4)(a)1.b.). The 2026 compilation shows that paragraphs 1011.62(4)(a), (6)(b), (16)(b) and subsection (19), as amended by ch. 2026-233, expire July 1, 2027 and then revert (see the Notes quoted in 2.7).
- Court opinions are the Harvard Caselaw Access Project (CAP) copies (static.case.law). All eight cases I checked in section 5 are in CAP, including the 2017 First District and 2019 Florida Supreme Court opinions in the Citizens for Strong Schools case. Reporter cites and decision dates are copied from the CAP metadata in the fetched file. CAP puts footnotes after the opinion text, so a footnote's quoted text appears at the end of the opinion in the file. Pinpoints are to the section headings printed in the opinion, because the CAP text does not carry page breaks.
- The Laws of Florida chapter that created the FEFP (ch. 73-345) was not reachable (see Not found). What this packet has for 1973 is the history line in the 1999 Florida Statutes, the 1999 text of s. 236.012 (Legislative intent), and a 1996 legislative staff report.
- Scratch copies are in /private/tmp/claude-501/s/424919010907/scratchpad/fl/.

---

## 1. Constitution

### 1.1 Fla. Const. art. IX, s. 1 (Public education)

- Type: constitution
- Issuing body: Florida Legislature (Online Sunshine, Constitution of the State of Florida)
- Date: Current text; the history line shows the 1998 and 2002 amendments
- URL: http://www.leg.state.fl.us/statutes/index.cfm?Mode=Constitution&Submenu=3&Tab=statutes (accessed 2026-12-18)
- Pinpoint: Article IX, Section 1, paragraphs (a) to (c) and the History line
- Note: The History line is the official primary statement of the two amendment dates: the first was proposed by the Constitution Revision Commission (Revision No. 6) and adopted in 1998; the second came by initiative petitions filed April 13, 2001 and January 25, 2002 and was adopted in 2002. The prior (pre-1998) wording is quoted from court opinions in 5.1 and 5.3 (the constitution page itself does not print prior text). The section heading line "SECTION 1. Public education.—" is joined to the first paragraph in the page text.

> SECTION 1. Public education.—
>
> (a) The education of children is a fundamental value of the people of the State of Florida. It is, therefore, a paramount duty of the state to make adequate provision for the education of all children residing within its borders. Adequate provision shall be made by law for a uniform, efficient, safe, secure, and high quality system of free public schools that allows students to obtain a high quality education and for the establishment, maintenance, and operation of institutions of higher learning and other public education programs that the needs of the people may require. To assure that children attending public schools obtain a high quality education, the legislature shall make adequate provision to ensure that, by the beginning of the 2010 school year, there are a sufficient number of classrooms so that:
>
> (1) The maximum number of students who are assigned to each teacher who is teaching in public school classrooms for prekindergarten through grade 3 does not exceed 18 students;
>
> (2) The maximum number of students who are assigned to each teacher who is teaching in public school classrooms for grades 4 through 8 does not exceed 22 students; and
>
> (3) The maximum number of students who are assigned to each teacher who is teaching in public school classrooms for grades 9 through 12 does not exceed 25 students.
>
> The class size requirements of this subsection do not apply to extracurricular classes. Payment of the costs associated with reducing class size to meet these requirements is the responsibility of the state and not of local schools districts. Beginning with the 2003-2004 fiscal year, the legislature shall provide sufficient funds to reduce the average number of students in each classroom by at least two students per year until the maximum number of students per classroom does not exceed the requirements of this subsection.
>
> History.—Am. proposed by Constitution Revision Commission, Revision No. 6, 1998, filed with the Secretary of State May 5, 1998; adopted 1998; Ams. by Initiative Petitions filed with the Secretary of State April 13, 2001, and January 25, 2002; adopted 2002.


### 1.2 Fla. Const. art. IX, s. 4 (School districts; school boards)

- Type: constitution
- Issuing body: Florida Legislature (Online Sunshine)
- Date: Current text; History: Constitution Revision Commission Revision No. 11, adopted 1998
- URL: http://www.leg.state.fl.us/statutes/index.cfm?Mode=Constitution&Submenu=3&Tab=statutes (accessed 2026-12-18)
- Pinpoint: Article IX, Section 4(a) and (b)

> SECTION 4. School districts; school boards.—
>
> (a) Each county shall constitute a school district; provided, two or more contiguous counties, upon vote of the electors of each county pursuant to law, may be combined into one school district. In each school district there shall be a school board composed of five or more members chosen by vote of the electors in a nonpartisan election for appropriately staggered terms of four years, as provided by law.
>
> (b) The school board shall operate, control and supervise all free public schools within the school district and determine the rate of school district taxes within the limits prescribed herein. Two or more school districts may operate and finance joint educational programs.
>
> History.—Am. proposed by Constitution Revision Commission, Revision No. 11, 1998, filed with the Secretary of State May 5, 1998; adopted 1998.


### 1.3 Fla. Const. art. VII, s. 9 (Local taxes)

- Type: constitution
- Issuing body: Florida Legislature (Online Sunshine)
- Date: Current text; History line shows an amendment by C.S. for H.J.R. 1-F, adopted 2026
- URL: http://www.leg.state.fl.us/statutes/index.cfm?Mode=Constitution&Submenu=3&Tab=statutes (accessed 2026-12-18)
- Pinpoint: Article VII, Section 9(a)(1) and (b), and the History line
- Note: The 2026 amendment shown in the History line changed section 9 (see the new paragraph (a)(2) about county and municipal ad valorem taxes on the same page). The page does not say what the 2026 amendment does to the school millage in paragraph (b); paragraph (b) still reads "for all school purposes, ten mills". Section 9(a)(2) text is not quoted here because it concerns county and municipal taxes; a page author who wants it should read the constitution page directly.

> (a)(1) Counties, school districts, and municipalities shall, and special districts may, be authorized by law to levy ad valorem taxes and may be authorized by general law to levy other taxes, for their respective purposes, except ad valorem taxes on intangible personal property and taxes prohibited by this constitution.
>
> (b) Ad valorem taxes, exclusive of taxes levied for the payment of bonds and taxes levied for periods not longer than two years when authorized by vote of the electors who are the owners of freeholds therein not wholly exempt from taxation, shall not be levied in excess of the following millages upon the assessed value of real estate and tangible personal property: for all county purposes, ten mills; for all municipal purposes, ten mills; for all school purposes, ten mills; for water management purposes for the northwest portion of the state lying west of the line between ranges two and three east, 0.05 mill; for water management purposes for the remaining portions of the state, 1.0 mill; and for all other special districts a millage authorized by law approved by vote of the electors who are owners of freeholds therein not wholly exempt from taxation. A county furnishing municipal services may, to the extent authorized by law, levy additional taxes within the limits fixed for municipal purposes.
>
> History.—Am. S.J.R. 1061, 1975; adopted 1976; Am. C.S. for H.J.R. 1-F, 2026; adopted 2026.



---

## 2. Statutes: the Florida Education Finance Program (FEFP), required local effort, and related funding

All text in this section is from the 2026 Florida Statutes as served by Online Sunshine (see retrieval notes) unless the item says otherwise.

### 2.1 s. 1011.61, F.S. (Definitions for the FEFP)

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes; history through s. 67, ch. 2026-14
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.61.html (accessed 2026-12-18)
- Pinpoint: s. 1011.61 lead-in, (1)(a)1., (1)(c)1., (4)
- Note: Subsection (4) is the statute's own definition of what the FEFP includes: ss. 1003.03 (class size), 1011.62, 1011.68 (transportation) and 1011.685 (class size reduction categorical).

> 1011.61 Definitions.—Notwithstanding the provisions of s. 1000.21, the following terms are defined as follows for the purposes of the Florida Education Finance Program:
>
> (a) A “full-time student” is one student on the membership roll of one school program or a combination of school programs listed in s. 1011.62(1)(c) for the school year or the equivalent for:
>
> 1. Instruction in a standard school, comprising not less than 900 net hours for a student in or at the grade level of 4 through 12, or not less than 720 net hours for a student in or at the grade level of kindergarten through grade 3 or in an authorized prekindergarten exceptional program; or
>
> (4) The “Florida Education Finance Program” includes all programs and costs as provided in ss. 1003.03, 1011.62, 1011.68, and 1011.685.
>
> History.—s. 654, ch. 2002-387; s. 20, ch. 2003-391; s. 6, ch. 2008-147; s. 2, ch. 2008-174; s. 28, ch. 2009-59; s. 34, ch. 2011-63; s. 9, ch. 2011-137; s. 15, ch. 2012-133; s. 27, ch. 2012-191; s. 10, ch. 2012-192; s. 38, ch. 2013-27; s. 60, ch. 2013-35; s. 18, ch. 2013-45; s. 187, ch. 2014-17; s. 5, ch. 2016-137; s. 27, ch. 2016-237; s. 10, ch. 2021-27; s. 40, ch. 2023-245; s. 16, ch. 2025-203; s. 67, ch. 2026-14.


### 2.2 s. 1011.60, F.S. (Minimum requirements of the FEFP)

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes; history through s. 29, ch. 2026-58
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.60.html (accessed 2026-12-18)
- Pinpoint: s. 1011.60 lead-in, (2), (6)

> 1011.60 Minimum requirements of the Florida Education Finance Program.—Each district which participates in the state appropriations for the Florida Education Finance Program shall provide evidence of its effort to maintain an adequate school program throughout the district and shall meet at least the following requirements:
>
> (2) MINIMUM TERM.—Operate all schools for a term of 180 actual teaching days or the equivalent on an hourly basis as specified by rules of the State Board of Education each school year. The State Board of Education may prescribe procedures for altering, and, upon written application, may alter, this requirement during a national, state, or local emergency as it may apply to an individual school or schools in any district or districts if, in the opinion of the board, it is not feasible to make up lost days or hours, and the apportionment may, at the discretion of the Commissioner of Education and if the board determines that the reduction of school days or hours is caused by the existence of a bona fide emergency, be reduced for such district or districts in proportion to the decrease in the length of term in any such school or schools. A strike, as defined in s. 447.203, by employees of the school district may not be considered an emergency.
>
> (6) MINIMUM FINANCIAL EFFORT REQUIRED.—Make the minimum financial effort required for the support of the Florida Education Finance Program as prescribed in the current year’s General Appropriations Act.
>
> History.—s. 653, ch. 2002-387; s. 169, ch. 2004-5; s. 67, ch. 2004-41; s. 27, ch. 2009-59; s. 17, ch. 2018-5; s. 15, ch. 2020-3; s. 29, ch. 2026-58.


### 2.3 s. 1011.62, F.S. (Funds for operation of schools), 2026 text: base FEFP computation, comparable wage factor

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes; history through ss. 4, 5, ch. 2026-233
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.62.html (accessed 2026-12-18)
- Pinpoint: s. 1011.62 lead-in; (1)(a)-(d), (f), (n); (2)(a)-(b)
- Note: This is the whole statutory computation of the base FEFP: full-time equivalent (FTE) student membership by program, times the program cost factor (the factors themselves are set in the General Appropriations Act, per paragraph (1)(c)), plus the small-district-ESE weights, times the comparable wage factor, times the small district factor, times the base student allocation. The statute names it "base student allocation" and says the Legislature sets it in the General Appropriations Act. A text search of s. 1011.62 finds no "district cost differential". Subsection (2) calls the cost-of-living adjustment the "comparable wage factor" and builds it from the Florida Price Level Index (three-year average). The 1996 staff report (7.2) describes the older "District Cost Differentials" as computed by averaging three years of the Florida Price Level Index; no fetched document says in so many words that the comparable wage factor is the same item, so a page author should not equate them without a source. The statute does not print a dollar base student allocation or the cost-factor numbers; those are in the workpapers (4.1).

> 1011.62 Funds for operation of schools.—If the annual allocation from the Florida Education Finance Program to each district for operation of schools is not determined in the annual appropriations act or the substantive bill implementing the annual appropriations act, it shall be determined as follows:
>
> (1) COMPUTATION OF THE BASE FLORIDA EDUCATION FINANCE PROGRAM.—The following procedure shall be followed in determining the base Florida Education Finance Program funds for each district:
>
> 1. During the fiscal year, including scheduled intersessions of a year-round school program during the fiscal year, each district shall complete full-time equivalent surveys by aggregating the full-time equivalent student membership of each program by school. The department shall establish the number and interval of membership calculations. The district’s full-time equivalent membership shall be computed and currently maintained in accordance with regulations of the commissioner.
>
> (b) Determination of base student allocation.—The base student allocation for the Florida Education Finance Program for kindergarten through grade 12 shall be determined annually by the Legislature and shall be that amount prescribed in the current year’s General Appropriations Act.
>
> (c) Determination of programs.—Cost factors based on desired relative cost differences between the following programs shall be established in the annual General Appropriations Act. The cost factor for secondary career education programs must be greater than the cost factor for basic programs grade 9 through 12. The Commissioner of Education shall specify a matrix of services and intensity levels to be used by districts in the determination of the two weighted cost factors for exceptional students with the highest levels of need. For these students, the funding support level shall fund the exceptional students’ education program, with the exception of extended school year services for students with disabilities.
>
> 1. Basic programs.—
>
> a. Kindergarten and grades 1, 2, and 3.
>
> b. Grades 4, 5, 6, 7, and 8.
>
> c. Grades 9, 10, 11, and 12.
>
> 2. Programs for exceptional students.—
>
> a. Support Level IV.
>
> b. Support Level V.
>
> 3. Secondary career education programs.
>
> 4. English for Speakers of Other Languages.
>
> (d) Funding model for exceptional student education programs.—The funding model for exceptional student education programs shall include all of the following:
>
> 2. For students identified as exceptional in accordance with chapter 6A-6, Florida Administrative Code, who do not have a matrix of services as specified in subparagraph 1. and for students who are gifted in grades kindergarten through 8, the funding model shall include the funds generated on the basis of full-time equivalent student membership in the Florida Education Finance Program at the same funding level per student as provided for a basic student and additional funds provided by the exceptional student education guaranteed allocation established pursuant to subsection (8).
>
> (f) Small district factor.—An additional value per full-time equivalent student membership is provided to each school district with a full-time equivalent student membership of fewer than 20,000 full-time equivalent students which is in a fiscally constrained county as described in s. 218.67(1). The amount of the additional value shall be specified in the General Appropriations Act.
>
> (n) Determination of the base amount for the Florida Education Finance Program.—The base amount for the Florida Education Finance Program for kindergarten through grade 12 for each district shall be the product of the following:
>
> 1. The full-time equivalent student membership in each program, multiplied by
>
> 2. The cost factor for each program, as provided in paragraph (c), added to
>
> 3. The additional full-time equivalent membership weights provided in paragraphs (e) and (h), multiplied by
>
> 4. The comparable wage factor, if applicable, multiplied by
>
> 5. The small district factor, if applicable, and multiplied by
>
> 6. The base student allocation.
>
> (2) DETERMINATION OF COMPARABLE WAGE FACTOR.—
>
> (a) The Commissioner of Education shall annually compute for each district the current year’s comparable wage factor. The comparable wage factor shall be calculated by adding each district’s price level index as published in the Florida Price Level Index for the most recent 3 years and dividing the resulting sum by 3. The result for each district shall be multiplied by 0.008 and to the resulting product shall be added 0.200; the sum thus obtained shall be the comparable wage factor for that district for that year.
>
> (b) The comparable wage factor for each school district is used in the calculation of the base Florida Education Finance Program pursuant to subsection (1) if the comparable wage factor is greater than 1.000.


### 2.4 s. 1011.62(4)-(6), F.S.: Required Local Effort (RLE), discretionary millage compression supplement, state-funded discretionary contribution

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes; (4)(a), (6)(b) as amended by ch. 2026-233 (expire July 1, 2027; see Notes A and B in 2.7)
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.62.html (accessed 2026-12-18)
- Pinpoint: s. 1011.62(4)(a)1.a-b, (4)(b)1-4, (4)(e)1, (5), (6)(a)
- Note: How the statewide RLE amount is set: "The Legislature shall prescribe the aggregate required local effort for all school districts collectively as an item in the General Appropriations Act." How each district's millage is set: the Department of Revenue certifies taxable value; the Commissioner computes a millage that, applied to 96 percent of the estimated state total taxable value, generates the prescribed aggregate; the Commissioner certifies it to each district school board as the minimum millage. The 96 percent is the statute's collection-rate assumption (the statute does not use the words "collection rate"). Paragraph (4)(a)1.b is the cap: no district's RLE may produce more than the stated percent of its total FEFP; in the 2026 text that percent is 85. Paragraph (4)(b)3 caps total RLE millage at 10 minus the maximum nonvoted discretionary millage (exclusive of capital outlay millage). The "Prior Period Funding Adjustment Millage" is outside the RLE (the statute says the funds it raises are not part of the FEFP allocation).

> (4) COMPUTATION OF DISTRICT REQUIRED LOCAL EFFORT.—The Legislature shall prescribe the aggregate required local effort for all school districts collectively as an item in the General Appropriations Act for each fiscal year. The amount that each district shall provide annually toward the cost of the Florida Education Finance Program for kindergarten through grade 12 programs shall be calculated as follows:
>
> 1.a. Not later than 2 working days before July 19, the Department of Revenue shall certify to the Commissioner of Education its most recent estimate of the taxable value for school purposes in each school district and the total for all school districts in the state for the current calendar year based on the latest available data obtained from the local property appraisers. The value certified shall be the taxable value for school purposes for that year, and no further adjustments shall be made, except those made pursuant to paragraphs (c) and (d), or an assessment roll change required by final judicial decisions as specified in paragraph (15)(b). Not later than July 19, the Commissioner of Education shall compute a millage rate, rounded to the next highest one one-thousandth of a mill, which, when applied to 96 percent of the estimated state total taxable value for school purposes, would generate the prescribed aggregate required local effort for that year for all districts. The Commissioner of Education shall certify to each district school board the millage rate, computed as prescribed in this subparagraph, as the minimum millage rate necessary to provide the district required local effort for that year.
>
> b. The General Appropriations Act shall direct the computation of the statewide adjusted aggregate amount for required local effort for all school districts collectively from ad valorem taxes to ensure that no school district’s revenue from required local effort millage will produce more than 85 percent of the district’s total Florida Education Finance Program calculation as calculated and adopted by the Legislature, and the adjustment of the required local effort millage rate of each district that produces more than 85 percent of its total Florida Education Finance Program entitlement to a level that will produce only 85 percent of its total Florida Education Finance Program entitlement in the July calculation.
>
> (b) Equalization of required local effort.—
>
> 1. The Department of Revenue shall include with its certifications provided pursuant to paragraph (a) its most recent determination of the assessment level of the prior year’s assessment roll for each county and for the state as a whole.
>
> 2. The Commissioner of Education shall adjust the required local effort millage of each district for the current year, computed pursuant to paragraph (a), as follows:
>
> 3. Notwithstanding the limitations imposed pursuant to s. 1011.71(1), the total required local-effort millage, including additional required local effort for equalization, shall be an amount not to exceed 10 minus the maximum millage allowed as nonvoted discretionary millage, exclusive of millage authorized pursuant to s. 1011.71(2). Nothing herein shall be construed to allow a millage in excess of that authorized in s. 9, Art. VII of the State Constitution.
>
> 4. For the purposes of this chapter, the term “assessment level” means the value-weighted mean assessment ratio for the county or state as a whole, as determined pursuant to s. 195.096, or as subsequently adjusted. However, for those parcels studied pursuant to s. 195.096(3)(a)1. which are receiving the assessment limitation set forth in s. 193.155, and for which the assessed value is less than the just value, the department shall use the assessed value in the numerator and the denominator of such assessment ratio. In the event a court has adjudicated that the department failed to establish an accurate estimate of an assessment level of a county and recomputation resulting in an accurate estimate based upon the evidence before the court was not possible, that county shall be presumed to have an assessment level equal to that of the state as a whole.
>
> (e) Prior period funding adjustment millage.—
>
> 1. An additional millage to be known as the Prior Period Funding Adjustment Millage shall be levied by a school district if the prior period unrealized required local effort funds are greater than zero. The Commissioner of Education shall calculate the amount of the prior period unrealized required local effort funds as specified in subparagraph 2. and the millage required to generate that amount as specified in this subparagraph. The Prior Period Funding Adjustment Millage shall be the quotient of the prior period unrealized required local effort funds divided by the current year taxable value certified to the Commissioner of Education pursuant to sub-subparagraph (a)1.a. This levy shall be in addition to the required local effort millage certified pursuant to this subsection. Such millage shall not affect the calculation of the current year’s required local effort, and the funds generated by such levy shall not be included in the district’s Florida Education Finance Program allocation for that fiscal year. For purposes of the millage to be included on the Notice of Proposed Taxes, the Commissioner of Education shall adjust the required local effort millage computed pursuant to paragraph (a) as adjusted by paragraph (b) for the current year for any district that levies a Prior Period Funding Adjustment Millage to include all Prior Period Funding Adjustment Millage. For the purpose of this paragraph, a Prior Period Funding Adjustment Millage shall be levied for each year certified by the Department of Revenue pursuant to sub-subparagraph (a)2.a. since the previous year certification and for which the calculation in sub-subparagraph 2.b. is greater than zero.
>
> (5) DISCRETIONARY MILLAGE COMPRESSION SUPPLEMENT.—The Legislature shall prescribe in the General Appropriations Act, pursuant to s. 1011.71(1), the rate of nonvoted current operating discretionary millage that shall be used to calculate a discretionary millage compression supplement. If the prescribed millage generates an amount of funds per unweighted full-time equivalent student for the district that is less than the state average, the district shall receive an amount per full-time equivalent student that, when added to the funds per full-time equivalent student generated by the designated levy, shall equal the state average. The discretionary millage compression supplement shall be recalculated during the fiscal year based on actual full-time equivalent student membership.
>
> (6) STATE-FUNDED DISCRETIONARY CONTRIBUTION.—The state-funded discretionary contribution is created to fund the nonvoted discretionary millage for operations pursuant to s. 1011.71(1) and (3) for developmental research schools (lab schools) established in s. 1002.32, charter schools sponsored by a Florida College System institution or a state university pursuant to s. 1002.33(5), and the Florida Virtual School established in s. 1002.37.
>
> (a) To calculate the state-funded discretionary contribution for lab schools, multiply the maximum allowable nonvoted discretionary millage for operations pursuant to s. 1011.71(1) and (3) by the value of 96 percent of the current year’s taxable value for school purposes for the school district in which the lab school is located; divide the result by the total full-time equivalent membership of the school district; and multiply the result by the full-time equivalent membership of the lab school. The amount obtained shall be appropriated in the General Appropriations Act.


#### 2.4a The prior text of the RLE cap (2025 Florida Statutes, flsenate.gov)

- Type: statute
- Issuing body: Florida Senate (flsenate.gov copy of the Florida Statutes)
- Date: 2025 Florida Statutes
- URL: https://www.flsenate.gov/Laws/Statutes/2025/1011.62 (accessed 2026-12-18)
- Pinpoint: s. 1011.62(4)(a)1.b

> b. The General Appropriations Act shall direct the computation of the statewide adjusted aggregate amount for required local effort for all school districts collectively from ad valorem taxes to ensure that no school district’s revenue from required local effort millage will produce more than 90 percent of the district’s total Florida Education Finance Program calculation as calculated and adopted by the Legislature, and the adjustment of the required local effort millage rate of each district that produces more than 90 percent of its total Florida Education Finance Program entitlement to a level that will produce only 90 percent of its total Florida Education Finance Program entitlement in the July calculation.

- Note: Compare with the 2026 text in 2.4. The Department of Education slide deck (4.3) and the House conference summary (4.4) both say the 2026-27 implementing bill lowered the threshold from 90 percent to 85 percent. The percent in the 2025 text is as printed above.

### 2.5 s. 1011.62(7)-(14), (17), (18), F.S.: the allocations inside the FEFP

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.62.html (accessed 2026-12-18)
- Pinpoint: s. 1011.62(7)(a)-(b), (8), (9)(a), (10), (11), (12), (13), (14), (17), (18)(a)
- Note: Exact current names, as the statute prints them (subsection number in parentheses): (5) Discretionary millage compression supplement; (6) State-funded discretionary contribution; (7) Educational enrichment allocation; (8) Exceptional student education guaranteed allocation; (9) Supplemental allocation for juvenile justice education programs; (10) Federally connected student supplement; (11) Quality assurance guarantee ("to the extent specifically funded"); (12) Safe schools allocation; (13) Mental health assistance allocation; (14) Classroom teacher and other instructional personnel salary increase; (16) State-funded discretionary supplement; (17) Academic acceleration options supplement; (19) Educational enrollment stabilization program. Student transportation is in s. 1011.68 (2.7) and the class size reduction operating categorical fund is in s. 1011.685 (2.8). The current statute has no subsection for supplemental academic instruction, a reading allocation, an instructional materials allocation, or a funding compression/hold harmless allocation; a text search of the downloaded s. 1011.62 for "supplemental academic", "reading", "hold harmless" and "hold-harmless" finds no match, and "instructional materials" appears once, inside the dual enrollment paragraph (1)(i), not as an allocation. I did not search other statutes for those items. Paragraph (14) names the minimum base salary figure the statute prints ($47,500).

> (7) EDUCATIONAL ENRICHMENT ALLOCATION.—
>
> (a) The educational enrichment allocation is created to assist school districts in providing educational enrichment activities and services that support and increase the academic achievement of students in grades kindergarten through 12. Educational enrichment activities and services may be provided in a manner and at any time during or beyond the regular 180-day term identified by the school district as being the most effective and efficient way to best help the student progress from grade to grade and graduate from high school. Funds from the educational enrichment allocation may be used for the School Teacher Training and Mentoring Program under s. 1012.988 if funds are available. For fiscal year 2023-2024, the educational enrichment allocation shall consist of a base amount as specified in the General Appropriations Act. Beginning in fiscal year 2024-2025, the educational enrichment allocation shall consist of the base amount that includes a workload adjustment based on changes in the unweighted full-time equivalent membership. Beginning in fiscal year 2025-2026, and each year thereafter, the statewide average base amount as specified in the General Appropriations Act shall be used for any new educational entity funded in the Florida Education Finance Program.
>
> (b) For district-managed turnaround schools as identified in s. 1008.33(4)(a), schools that earn three consecutive grades below a “C,” as identified in s. 1008.33(4)(b)3., and schools that have improved to a “C” and are no longer in turnaround status, as identified in s. 1008.33(4)(c), a supplemental amount shall be added to their educational enrichment allocation for purposes of implementing the intervention and support strategies identified in the turnaround plan submitted pursuant to s. 1008.33.
>
> (8) EXCEPTIONAL STUDENT EDUCATION GUARANTEED ALLOCATION.—The exceptional student education guaranteed allocation is created to fund the additional costs of programs for exceptional students specified in subparagraph (1)(d)2. and shall be supplemental to the funds appropriated in the Florida Education Finance Program for the basic student funding level.
>
> (a) The amount of each school district’s exceptional student education guaranteed allocation shall be the greater of either the school district’s prior year exceptional student education guaranteed allocation funds per eligible full-time equivalent student or the exceptional student education guaranteed allocation factor as specified in the General Appropriations Act multiplied by the school district’s total number of eligible full-time equivalent students.
>
> (9) CALCULATION OF SUPPLEMENTAL ALLOCATION FOR JUVENILE JUSTICE EDUCATION PROGRAMS.—
>
> (a) The total kindergarten through grade 12 weighted full-time equivalent student membership in juvenile justice education programs in each school district shall be multiplied by the amount of the state average class-size-reduction factor multiplied by the comparable wage factor for the school district established in subsection (2). An amount equal to the sum of this calculation shall be allocated in the Florida Education Finance Program to each school district to supplement other sources of funding for students in juvenile justice education programs. The supplemental allocation for juvenile justice education programs shall be recalculated during the fiscal year based on actual full-time equivalent student membership.
>
> (10) FEDERALLY CONNECTED STUDENT SUPPLEMENT.—The federally connected student supplement is created to provide supplemental funding for school districts to support the education of students connected with federally owned military installations, National Aeronautics and Space Administration (NASA) real property, and Indian lands. To be eligible for this supplement, the district must be eligible for federal Impact Aid Program funds under s. 8003 of Title VIII of the Elementary and Secondary Education Act of 1965. The supplement shall be allocated annually to each eligible school district in the General Appropriations Act. The supplement shall be the sum of the student allocation and an exempt property allocation.
>
> (b) The total number of federally connected students calculated under paragraph (a) shall be multiplied by a percentage of the base student allocation as provided in the General Appropriations Act. The total of the number of students with disabilities as reported separately under subparagraphs (a)1. and 2. shall be multiplied by an additional percentage of the base student allocation as provided in the General Appropriations Act. The base amount and the amount for students with disabilities shall be summed to provide the student allocation.
>
> (c) The exempt property allocation shall be equal to the tax-exempt value of federal impact aid lands reserved as military installations, real property owned by NASA, or eligible federally owned Indian lands located in the district, multiplied by the millage authorized and levied under s. 1011.71(2).
>
> (11) QUALITY ASSURANCE GUARANTEE.—The Legislature may annually in the General Appropriations Act determine a percentage increase in funds per kindergarten through grade 12 unweighted full-time equivalent student as a minimum guarantee to each school district. The guarantee shall be calculated from prior year base funding per unweighted full-time equivalent student which shall include the adjusted full-time equivalent dollars as provided in subsection (15), quality guarantee funds, and actual nonvoted discretionary local effort from taxes. From the base funding per unweighted full-time equivalent student, the increase shall be calculated for the current year. The current year funds from which the guarantee shall be determined shall include the adjusted full-time equivalent dollars as provided in subsection (15) and potential nonvoted discretionary local effort from taxes. A comparison of current year funds per unweighted full-time equivalent student to prior year funds per unweighted full-time equivalent student shall be computed. For those school districts which have less than the legislatively assigned percentage increase, funds shall be provided to guarantee the assigned percentage increase in funds per unweighted full-time equivalent student. Should appropriated funds be less than the sum of this calculated amount for all districts, the commissioner shall prorate each district’s allocation. This provision shall be implemented to the extent specifically funded.
>
> (12) SAFE SCHOOLS ALLOCATION.—A safe schools allocation is created to provide funding to assist school districts in their compliance with ss. 1006.07-1006.12, with priority given to safe-school officers pursuant to s. 1006.12. Each school district shall receive a minimum safe schools allocation in an amount provided in the General Appropriations Act. Of the remaining balance of the safe schools allocation, one-third shall be allocated to school districts based on the most recent official Florida Crime Index provided by the Department of Law Enforcement and two-thirds shall be allocated based on each school district’s proportionate share of the state’s total unweighted full-time equivalent student enrollment. If a district school board is required by s. 1006.12 to assign a school resource officer or school safety officer to a charter school, the charter school’s share of costs for such officer may not exceed the amount of funds allocated to the charter school under this subsection. The safe schools allocation shall be recalculated during the fiscal year based on actual full-time equivalent student membership.
>
> (13) MENTAL HEALTH ASSISTANCE ALLOCATION.—The mental health assistance allocation is created to provide funding to assist school districts in implementing their school-based mental health assistance program pursuant to s. 1006.041. These funds shall be allocated annually in the General Appropriations Act or other law to each eligible school district. Each school district shall receive a minimum of $100,000, with the remaining balance allocated based on each school district’s proportionate share of the state’s total unweighted full-time equivalent student enrollment. The mental health assistance allocation shall be recalculated during the fiscal year based on actual full-time equivalent student membership.
>
> (14) CLASSROOM TEACHER AND OTHER INSTRUCTIONAL PERSONNEL SALARY INCREASE.—The Legislature shall annually apportion an amount of funds provided in the Florida Education Finance Program to assist school districts and charter schools in their compliance with the requirement that the minimum base salary for full-time classroom teachers, as defined in s. 1012.01(2)(a), and certified prekindergarten teachers funded in the Florida Education Finance Program is at least $47,500 or to provide salary increases to instructional personnel, as defined in s. 1012.01(2)(a)-(d), in a manner that best meets the needs of the school district or charter school. This subsection does not apply to substitute teachers. The amount and distribution methodology for the funding shall be specified in the General Appropriations Act.
>
> (17) ACADEMIC ACCELERATION OPTIONS SUPPLEMENT.—The academic acceleration options supplement is created to assist school districts in providing academic acceleration options, career-themed courses, and courses that lead to digital tool certificates and industry certifications for prekindergarten through grade 12 students and shall be allocated annually in the General Appropriations Act.
>
> 2. The supplement shall be allocated based on each school district’s proportionate share of the state’s total academic acceleration values.
>
> (18) CATEGORICAL FUNDS.—
>
> (a) If a district school board determines that some or all of the funds received for any of the categorical programs established in this section are needed to maintain or enhance school board-specified academic classroom instruction, maintain or expand career and technical education instruction, or improve school safety, the school district may consider and approve an amendment to the school district’s operating budget by transferring the identified amount of the categorical funds to the appropriate account for expenditure.


### 2.6 s. 1011.62(15), F.S.: total state allocation (state aid = total FEFP minus required local effort)

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.62.html (accessed 2026-12-18)
- Pinpoint: s. 1011.62(15)(a)1-4
- Note: Subparagraph (15)(a)2 is the statute's subtraction: gross state FEFP funding is the gross state and local FEFP funding minus the required local effort. The statute states it in the proration paragraph for use "when the Florida Education Finance Program allocation is recalculated." Distribution timing is s. 1011.66 and recalculation procedure is s. 1011.65 (2.9).

> (15) TOTAL ALLOCATION OF STATE FUNDS TO EACH DISTRICT.—The total annual state allocation to each district for current operation for the Florida Education Finance Program shall be distributed to districts pursuant to s. 1011.66 and based on the results of the full-time equivalent membership surveys established in paragraph (1)(a).
>
> (a) When the Florida Education Finance Program allocation is recalculated, if the gross state Florida Education Finance Program funds are not sufficient to pay the state requirement in full, the department shall prorate the available state funds to each district in the following manner:
>
> 1. To calculate the gross state and local Florida Education Finance Program funding, add the base Florida Education Finance Program and the categorical funds, except for the categorical funding provided in subsection (16) and s. 1011.685.
>
> 2. To calculate the gross state Florida Education Finance Program funding, subtract the required local effort in subsection (4) from the gross and local Florida Education Finance Program funding.
>
> 3. To determine the amount that must be prorated among all school districts, subtract the gross state Florida Education Finance Program and any prior year adjustments pursuant to paragraph (b) from the corresponding amount of state funds appropriated in the General Appropriations Act.
>
> 4. Each school district’s amount of the proration is calculated based on its proportionate share of the gross state and local Florida Education Finance Program funding.


### 2.7 s. 1011.62(16) and (19), F.S., and the 2026 session-law notes: scholarship supplement and enrollment stabilization

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes; the statute history ends "ss. 4, 5, ch. 2026-233"
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.62.html (accessed 2026-12-18)
- Pinpoint: s. 1011.62(16)(a)-(b), (19)(a)-(b), (f); History; Notes A and B
- Note: The text quoted for (16)(b) and (19) is the version in force from the 2026 budget law (ch. 2026-233) until July 1, 2027, per Note B. The "Educational enrollment stabilization program" is the statute's name; the Senate workpaper (4.1) labels the matching lines "Declining Enrollment Supplement" and "Educational Enrollment Stabilization Program" (see Conflicts C4). Paragraph (16) funds the nonvoted discretionary millage for students on Family Empowerment Scholarships out of state funds (2.11 for the scholarship statute).

> (16) STATE-FUNDED DISCRETIONARY SUPPLEMENT.—
>
> (a) The state-funded discretionary supplement is created to fund the nonvoted discretionary millage for operations pursuant to s. 1011.71(1) and (3) for students awarded a Family Empowerment Scholarship in accordance with s. 1002.394. To calculate the state-funded discretionary supplement for inclusion in the amount of the scholarship funding:
>
> 2. Beginning in fiscal year 2024-2025 and thereafter, multiply the maximum allowable nonvoted discretionary millage for operations pursuant to s. 1011.71(1) and (3) by the value of 96 percent of the current year’s taxable value for school purposes for the school district where the student is reported for purposes of the Florida Education Finance Program as appropriated in the General Appropriations Act; divide the result by the school district’s total unweighted full-time equivalent membership as appropriated in the General Appropriations Act; and multiply the result by the total unweighted full-time equivalent membership associated with the number of Family Empowerment Scholarship students. The prior year’s base amount shall be adjusted based on changes in the eligible number of unweighted full-time equivalent membership associated with the number of Family Empowerment Scholarship students.
>
> 1(b) The state-funded discretionary supplement shall be recalculated during the fiscal year based on actual full-time equivalent student membership. If the recalculated amount is greater than the amount provided in the General Appropriations Act, the allocation shall be prorated to the level provided to support the appropriation, based on each school district’s proportionate share of the total allocation.
>
> 1(19) EDUCATIONAL ENROLLMENT STABILIZATION PROGRAM.—
>
> (a) The educational enrollment stabilization program is created to provide supplemental state funds as needed, when the Florida Education Finance Program is recalculated and if any of the following occur:
>
> 1. The number of weighted full-time equivalent Family Empowerment Scholarship students included in the school district’s total weighted full-time equivalent membership is greater than the number of such students provided in the General Appropriations Act and the school district’s amount of funds per weighted full-time equivalent student is less than the amount of such funds provided in the General Appropriations Act;
>
> 2. The amount of the state-funded discretionary supplement established in subsection (16) is not sufficient to fully fund the supplement;
>
> 3. The number of school district weighted full-time equivalent students is less than the number of such students provided in the General Appropriations Act; or
>
> 4. A school district has entered a state of financial emergency and a financial emergency board has been appointed by the State Board of Education. Any funds provided pursuant to this subparagraph are supplemental and may not be added to the district’s total Florida Education Finance Program funds for any future recalculation.
>
> (b) The Legislature may annually appropriate funds in the General Appropriations Act to the Department of Education for this program in an amount necessary to ensure there is no negative fiscal impact to a school district and to fully fund the number of eligible Family Empowerment Scholarship students.
>
> (f) The funding for the educational enrollment stabilization program shall be recalculated during the fiscal year based on actual full-time equivalent student membership and the Legislature shall maintain a projected minimum balance of $250 million at the beginning of the upcoming fiscal year.
>
> History.—s. 655, ch. 2002-387; s. 124, ch. 2003-1; s. 15, ch. 2003-391; s. 68, ch. 2004-41; s. 8, ch. 2004-271; s. 10, ch. 2004-349; s. 129, ch. 2004-357; s. 10, ch. 2005-56; s. 10, ch. 2005-196; s. 6, ch. 2006-27; s. 50, ch. 2006-74; s. 177, ch. 2007-5; s. 3, ch. 2007-59; s. 5, ch. 2007-216; ss. 2, 3, ch. 2007-328; ss. 8, 9, ch. 2008-142; s. 7, ch. 2009-40; ss. 29, 41, ch. 2009-59; s. 180, ch. 2010-102; s. 25, ch. 2010-154; s. 171, ch. 2011-5; s. 17, ch. 2011-37; s. 33, ch. 2011-55; s. 33, ch. 2011-175; s. 16, ch. 2012-133; s. 28, ch. 2012-191; s. 11, ch. 2012-192; s. 39, ch. 2013-27; s. 19, ch. 2013-45; s. 8, ch. 2013-237; s. 379, ch. 2014-19; s. 87, ch. 2014-39; s. 5, ch. 2014-53; s. 27, ch. 2014-56; s. 13, ch. 2014-184; ss. 7, 9, ch. 2015-222; s. 16, ch. 2016-11; ss. 18, 19, 20, 21, 23, 35, 36, 126, ch. 2016-62; s. 14, ch. 2016-128; s. 28, ch. 2016-237; s. 4, ch. 2017-116; s. 29, ch. 2018-3; s. 29, ch. 2018-6; s. 4, ch. 2018-10; ss. 14, 15, ch. 2019-22; s. 15, ch. 2019-23; s. 6, ch. 2019-116; s. 2, ch. 2020-94; s. 4, ch. 2020-95; s. 4, ch. 2020-114; s. 18, ch. 2021-9; s. 70, ch. 2021-10; s. 11, ch. 2021-27; s. 6, ch. 2021-37; s. 3, ch. 2021-44; s. 64, ch. 2021-51; s. 1, ch. 2021-84; s. 9, ch. 2021-176; s. 86, ch. 2022-4; s. 4, ch. 2022-126; s. 6, ch. 2022-144; s. 54, ch. 2022-154; ss. 6, 99, ch. 2022-157; s. 35, ch. 2023-81; s. 17, ch. 2023-108; s. 41, ch. 2023-245; s. 90, ch. 2024-2; s. 33, ch. 2024-5; s. 23, ch. 2024-230; s. 17, ch. 2025-203; s. 7, ch. 2026-33; s. 30, ch. 2026-59; ss. 4, 5, ch. 2026-233.
>
> A. Section 4, ch. 2026-233, amended paragraphs (4)(a), (6)(b), and (16)(b) and subsection (19) “[i]n order to implement Specific Appropriations 5 and 88 of the 2026-2027 General Appropriations Act.”
>
> B. Section 5, ch. 2026-233, provides that “[t]he amendments to s. 1011.62(4)(a), (6)(b), (16)(b) and (19), Florida Statutes, made by this act expire July 1, 2027, and the text of those paragraphs and subsection, as applicable, shall revert to that in existence on June 30, 2026, except that any amendments to such text enacted other than by this act shall be preserved and continue to operate to the extent that such amendments are not dependent upon the portions of text which expire pursuant to this section.” Effective July 1, 2027, paragraphs (4)(a), (6)(b), and (16)(b) and subsection (19), as amended by s. 5, ch. 2026-233, will read:


### 2.8 s. 1011.68, F.S. (Funds for student transportation) and s. 1011.685, F.S. (Class size reduction; operating categorical fund), with s. 1003.03 (Maximum class size)

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes; 1011.68 history through s. 16, ch. 2024-159; 1011.685 history through s. 35, ch. 2011-55
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.68.html ; http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.685.html ; http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1003/Sections/1003.03.html (accessed 2026-12-18)
- Pinpoint: s. 1011.68 lead-in, (2), (3); s. 1011.685(1)-(2); s. 1003.03(1)(a)-(c)
- Note: The three sections are printed separately on Online Sunshine; they are combined here only for length. In the s. 1011.62(15) proration, the statute excludes the class size reduction funds and the state-funded discretionary supplement from the gross state and local FEFP total (see 2.6, subparagraph (15)(a)1).

> 1011.68 Funds for student transportation.—The annual allocation to each district for transportation to public school programs, including charter schools as provided in s. 1002.33(17)(b), of students in membership in kindergarten through grade 12 and in migrant and exceptional student programs below kindergarten shall be determined as follows:
>
> T = B + EX. The elements of this formula are defined as follows: T is the total dollar allocation for transportation. B is the base transportation dollar allocation prorated by an adjusted student membership count. The adjusted membership count shall be derived from a multiplicative index function in which the base student membership is adjusted by multiplying it by index numbers that individually account for the impact of the price level index, average bus occupancy, and the extent of rural population in the district. EX is the base transportation dollar allocation for disabled students prorated by an adjusted disabled student membership count. The base transportation dollar allocation for disabled students is the total state base disabled student membership count weighted for increased costs associated with transporting disabled students and multiplying it by an average per student cost for transportation as determined by the Legislature. The adjusted disabled student membership count shall be derived from a multiplicative index function in which the weighted base disabled student membership is adjusted by multiplying it by index numbers that individually account for the impact of the price level index, average bus occupancy, and the extent of rural population in the district. Each adjustment factor shall be designed to affect the base allocation by no more or less than 10 percent.
>
> (3) The total allocation to each district for transportation of students shall be the sum of the amounts determined in subsection (2). If the funds appropriated for the purpose of implementing this section are not sufficient to pay the base transportation allocation and the base transportation allocation for disabled students, the Department of Education shall prorate the available funds on a percentage basis. If the funds appropriated for the purpose of implementing this section exceed the sum of the base transportation allocation and the base transportation allocation for disabled students, the base transportation allocation for disabled students shall be limited to the amount calculated in subsection (2), and the remaining balance shall be added to the base transportation allocation.
>
> 1011.685 Class size reduction; operating categorical fund.—
>
> (1) There is created an operating categorical fund for implementing the class size reduction provisions of s. 1, Art. IX of the State Constitution. These funds shall be allocated to each school district in the amount prescribed by the Legislature in the General Appropriations Act.
>
> (2) Class size reduction operating categorical funds shall be used by school districts to reduce class size as required in s. 1003.03. A school district that meets the maximum class size requirement may use the funds for any lawful operating expenditure; however, priority shall be given to increasing salaries of classroom teachers.
>
> 1003.03 Maximum class size.—
>
> (a) The maximum number of students assigned to each teacher who is teaching core-curricula courses in public school classrooms for prekindergarten through grade 3 may not exceed 18 students.
>
> (b) The maximum number of students assigned to each teacher who is teaching core-curricula courses in public school classrooms for grades 4 through 8 may not exceed 22 students. The maximum number of students assigned to a core-curricula high school course in which a student in grades 4 through 8 is enrolled shall be governed by the requirements in paragraph (c).
>
> (c) The maximum number of students assigned to each teacher who is teaching core-curricula courses in public school classrooms for grades 9 through 12 may not exceed 25 students.


### 2.9 ss. 1011.65 and 1011.66, F.S. (Recalculation; distribution of FEFP funds)

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.65.html ; http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.66.html (accessed 2026-12-18)
- Pinpoint: s. 1011.65; s. 1011.66

> 1011.65 Recalculation of the Florida Education Finance Program.—Prior to each recalculation of the Florida Education Finance Program, the Department of Education shall provide to the Legislature and the Executive Office of the Governor all data necessary for the Legislature and the Executive Office of the Governor to replicate the department’s recalculation of the Florida Education Finance Program. The recalculated Florida Education Finance Program may not be provided to school districts until the Legislature and the Executive Office of the Governor provide written notification to the department that the recalculated Florida Education Finance Program complies with law.
>
> 1011.66 Distribution of FEFP funds.—The distribution of FEFP funds shall be made in payments on or about the 10th and 26th of each month.


### 2.10 s. 1011.71, F.S. (District school tax): required local effort levy, discretionary operating millage, capital outlay millage, voted millage

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes; history through s. 44, ch. 2025-110
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.71.html (accessed 2026-12-18)
- Pinpoint: s. 1011.71(1), (2)(a)-(c), (3), (8), (9)
- Note: The statute gives the discretionary operating millage as set "annually in the appropriations act" (subsection (1)); the amount is not in the statute. The Senate workpaper (4.1) shows it as 0.748 mill for FY2026-27; I did not find that figure in the other 2026 documents (Conflicts C5). Subsection (2) is the 1.5-mill capital outlay levy. Subsection (9) is the voted operating millage (referendum, up to 4 years, within the constitutional 10-mill limit in 1.3).

> (1) If the district school tax is not provided in the General Appropriations Act or the substantive bill implementing the General Appropriations Act, each district school board desiring to participate in the state allocation of funds for current operation as prescribed by s. 1011.62(15) shall levy on the taxable value for school purposes of the district, exclusive of millage voted under s. 9(b) or s. 12, Art. VII of the State Constitution, a millage rate not to exceed the amount certified by the commissioner as the minimum millage rate necessary to provide the district required local effort for the current year, pursuant to s. 1011.62(4)(a)1. In addition to the required local effort millage levy, each district school board may levy a nonvoted current operating discretionary millage. The Legislature shall prescribe annually in the appropriations act the maximum amount of millage a district may levy.
>
> (2) In addition to the maximum millage levy as provided in subsection (1), each school board may levy not more than 1.5 mills against the taxable value for school purposes for charter schools pursuant to s. 1013.62(1) and (3) and for district schools to fund:
>
> (a) New construction, remodeling projects, sites and site improvement or expansion to new sites, existing sites, auxiliary facilities, athletic facilities, or ancillary facilities.
>
> (b) Maintenance, renovation, and repair of existing school plants or of leased facilities to correct deficiencies pursuant to s. 1013.15(2).
>
> (c) The purchase, lease-purchase, or lease of school buses.
>
> (3) Notwithstanding subsection (2), if the revenue from 1.5 mills is insufficient to meet the payments due under a lease-purchase agreement entered into before June 30, 2009, by a district school board pursuant to paragraph (2)(e), or to meet other critical district fixed capital outlay needs, the board, in addition to the 1.5 mills, may levy up to 0.25 mills for fixed capital outlay in lieu of levying an equivalent amount of the discretionary mills for operations as provided in the General Appropriations Act. Millage levied pursuant to this subsection is subject to the provisions of s. 200.065 and, combined with the 1.5 mills authorized in subsection (2), may not exceed 1.75 mills. If the district chooses to use up to 0.25 mills for fixed capital outlay, the compression adjustment pursuant to s. 1011.62(5) shall be calculated for the standard discretionary millage that is not eligible for transfer to capital outlay.
>
> (8) Nothing in s. 1011.62(4)(a)1. shall in any way be construed to increase the maximum school millage levies as provided for in subsection (1).
>
> (9) In addition to the maximum millage levied under this section and the General Appropriations Act, a school district may levy, by local referendum or in a general election, additional millage for school operational purposes up to an amount that, when combined with nonvoted millage levied under this section, does not exceed the 10-mill limit established in s. 9(b), Art. VII of the State Constitution. Any such levy shall be for a maximum of 4 years and shall be counted as part of the 10-mill limit established in s. 9(b), Art. VII of the State Constitution. For the purpose of distributing taxes collected pursuant to this subsection, the term “school operational purposes” includes charter schools sponsored by a school district. Millage elections conducted under the authority granted pursuant to this section are subject to s. 1011.73. Funds generated by such additional millage do not become a part of the calculation of the Florida Education Finance Program total potential funds in 2001-2002 or any subsequent year and must not be incorporated in the calculation of any hold-harmless or other component of the Florida Education Finance Program formula in any year. If an increase in required local effort, when added to existing millage levied under the 10-mill limit, would result in a combined millage in excess of the 10-mill limit, any millage levied pursuant to this subsection shall be considered to be required local effort to the extent that the district millage would otherwise exceed the 10-mill limit. Funds levied under this subsection shall be shared with charter schools based on each charter school’s proportionate share of the district’s total unweighted full-time equivalent student enrollment and used in a manner consistent with the purposes of the levy. The referendum must contain an explanation of the distribution methodology consistent with the requirements of this subsection.
>
> History.—s. 28, ch. 2002-296; s. 663, ch. 2002-387; ss. 17, 18, ch. 2003-399; s. 1, ch. 2004-346; s. 7, ch. 2006-27; s. 54, ch. 2006-74; s. 9, ch. 2006-190; s. 178, ch. 2007-5; s. 4, ch. 2007-59; s. 4, ch. 2007-194; ss. 7, 33, ch. 2007-321; ss. 4, 5, ch. 2007-328; ss. 6, 7, ch. 2008-2; ss. 10, 11, ch. 2008-142; ss. 1, 2, ch. 2008-213; ss. 12, 13, ch. 2009-3; s. 33, ch. 2009-59; s. 129, ch. 2010-5; s. 30, ch. 2010-154; s. 36, ch. 2011-55; s. 98, ch. 2012-5; s. 17, ch. 2012-133; s. 88, ch. 2014-39; s. 28, ch. 2014-56; ss. 8, 9, ch. 2015-222; ss. 22, 23, 126, ch. 2016-62; s. 29, ch. 2016-237; s. 29, ch. 2017-116; s. 32, ch. 2018-6; s. 110, ch. 2018-110; s. 53, ch. 2018-118; s. 131, ch. 2019-3; s. 17, ch. 2019-4; s. 16, ch. 2019-23; s. 16, ch. 2019-42; s. 12, ch. 2021-44; s. 38, ch. 2022-97; s. 56, ch. 2022-154; s. 20, ch. 2023-16; s. 17, ch. 2024-159; s. 27, ch. 2025-109; s. 44, ch. 2025-110.


### 2.11 s. 1002.394, F.S. (The Family Empowerment Scholarship Program): how scholarships are funded through the FEFP

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1002/Sections/1002.394.html (accessed 2026-12-18)
- Pinpoint: s. 1002.394(1), (8)(a)2, (8)(a)12-13, (12)(a)1-2, (12)(b)2
- Note: The current statute has one Family Empowerment Scholarship Program with two tracks: paragraph (3)(a) (students from families with limited resources; the (12)(a) amount) and paragraph (3)(b) (students with a disability; the (12)(b) amount). The Senate workpapers (4.1) call these "FES-EO" and "FES-UA"; the statute text does not use those abbreviations (I searched the downloaded statute text for "FES-EO" and "FES-UA" and found neither). The older programs it replaced are named in the text as "former s. 1002.385" (Gardiner) and "former s. 1002.39" (McKay). Scholarship money passes through nonprofit scholarship-funding organizations, which hold it in student accounts; the department releases it "from state funds only".

> 1002.394 The Family Empowerment Scholarship Program.—
>
> (1) PURPOSE.—The Family Empowerment Scholarship Program is established to provide children of families in this state which have limited financial resources with educational options to achieve success in their education.
>
> (12) SCHOLARSHIP FUNDING AND PAYMENT.—
>
> (a)1. The calculated scholarship amount for a participating student determined eligible pursuant to paragraph (3)(a) shall be based upon the grade level and school district in which the student was assigned as 100 percent of the funds per unweighted full-time equivalent in the Florida Education Finance Program for a student in the basic program established pursuant to s. 1011.62(1)(c)1., plus a per-full-time equivalent share of funds for the categorical programs established in s. 1011.62(5), (7)(a), and (16), as funded in the General Appropriations Act.
>
> 2.a. For renewing scholarship students, the organization must verify the student’s continued eligibility to participate in the scholarship program at least 30 days before each payment. Upon receiving the verified list of eligible scholarship students, the department shall release, from state funds only, the amount calculated pursuant to subparagraph 1. to the organization for deposit into the student’s account in quarterly payments no later than August 1, November 1, February 1, and April 1 of each school year in which the scholarship is in force.
>
> 2. For a student who has a Level I to Level III matrix of services or a diagnosis by a physician or psychologist, the calculated scholarship amount for a student participating in the program must be based upon the grade level and school district in which the student would have been enrolled as the total funds per unweighted full-time equivalent in the Florida Education Finance Program for a student in the basic exceptional student education program pursuant to s. 1011.62(1)(c) and (d), plus a per full-time equivalent share of funds for the categorical programs established in s. 1011.62(5), (7)(a), (8), and (16), as funded in the General Appropriations Act. For the categorical program established in s. 1011.62(8), the funds must be allocated based on the school district’s average exceptional student education guaranteed allocation funds per exceptional student education full-time equivalent student.
>
> 2. Report, as part of the determination of full-time equivalent membership pursuant to s. 1011.62(1)(a), all scholarship students funded through the Florida Education Finance Program, and cross-check the list of scholarship students submitted by the eligible nonprofit scholarship-funding organization with the full-time equivalent student membership survey data to avoid duplication.
>
> 12. Notify eligible nonprofit scholarship-funding organizations that scholarships may not be awarded in a school district in which the award will exceed 99 percent of the school district’s share of state funding through the Florida Education Finance Program as calculated by the department.
>
> 13. Adjust payments to eligible nonprofit scholarship-funding organizations and, when the Florida Education Finance Program is recalculated, adjust the amount of state funds allocated to school districts through the Florida Education Finance Program based upon the results of the cross-check completed pursuant to subparagraph 2.


### 2.12 s. 1002.395, F.S. (Florida Tax Credit Scholarship Program): tax credit funding

- Type: statute
- Issuing body: Florida Legislature (Online Sunshine)
- Date: 2026 Florida Statutes
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1002/Sections/1002.395.html (accessed 2026-12-18)
- Pinpoint: s. 1002.395(1)(a)1-2, (5)(a)1-2
- Note: This program is funded by tax credits against state taxes, not through the FEFP. I quote only the findings and the credit cap provisions; I did not map which taxes the credits apply to. The text under (5) refers to ss. 211.0251, 212.1831, 220.1875, 561.1211 and 624.51055 (see the preservation clause in the same statute); I did not retrieve those.

> (1) FINDINGS AND PURPOSE.—
>
> (5) SCHOLARSHIP-FUNDING TAX CREDITS; LIMITATIONS.—
>
> (a)1. The tax credit cap amount is $229 million in the 2012-2013 state fiscal year.
>
> 2. In the 2013-2014 state fiscal year and each state fiscal year thereafter, the tax credit cap amount is the tax credit cap amount in the prior state fiscal year. However, in any state fiscal year when the annual tax credit amount for the prior state fiscal year is equal to or greater than 90 percent of the tax credit cap amount applicable to that state fiscal year, the tax credit cap amount shall increase by 25 percent. The Department of Education and Department of Revenue shall publish on their websites information identifying the tax credit cap amount when it is increased pursuant to this subparagraph.


### 2.13 Ch. 2023-16, Laws of Florida (CS/CS/CS/CS for House Bill 1, 2023): expansion of school choice scholarships

- Type: public act (session law)
- Issuing body: Florida Legislature (Laws of Florida, laws.flrules.org)
- Date: Approved by the Governor March 27, 2023; effective July 1, 2023 except as expressly provided
- URL: https://laws.flrules.org/2023/16 (accessed 2026-12-18)
- Pinpoint: Title paragraph; section 29 (effective date and approval); the funding calculation text for the Family Empowerment Scholarship in the bill (the page text of the scan layer drops some spaces)
- Note: The first quoted paragraph is the act's effective-date and approval text with the spaces missing as the PDF text layer returns them. The funding-calculation quote is the as-enacted 2023 wording of the amount for students under the first track: "100 percent of the funds per unweighted full-time equivalent in the Florida Education Finance Program for a student in the basic program ... plus a per-full-time equivalent share of funds for all categorical programs". The current statute text (2.11) now lists specific categorical programs instead of "all categorical programs". The 2023 act amended s. 1011.71 (adding paragraph (2)(k)) but the statute history for s. 1011.62 does not list ch. 2023-16; the history lists s. 41, ch. 2023-245 for 2023 changes to s. 1011.62 (2.3). I did not retrieve ch. 2023-245, so I cannot say what it changed; the 2026 text of (16) says "For fiscal year 2023-2024" in its first subparagraph.

> Section29. Exceptasotherwiseexpresslyprovidedinthisactandexcept forthissection,whichshalltakeeffectuponthisactbecomingalaw,thisact shall take effect July 1, 2023. Approved by the Governor March 27, 2023. Filed in Office Secretary of State March 27, 2023.
>
> 2. The scholarship amount provided to a student for any single school year shall be for tuition and fees for an eligible private school, not to exceed annual limits, which shall be determined in accordance with this subpar- agraph. The calculated scholarship amount for a participating student determined eligible pursuant to paragraph (3)(a) shall be based upon the grade level and school district in which the student was assigned as 100 percent of the funds per unweighted full-time equivalent in the Florida Education Finance Program for a student in the basic program established pursuanttos.1011.62(1)(c)1.,plusaper-full-timeequivalentshareoffunds for all categorical programs, except for the exceptional student education guaranteed allocation established pursuant to s. 1011.62(1)(e).



---

## 3. The enacting law and early statute history

### 3.1 Not reachable: Laws of Florida, ch. 73-345 (1973)

The 1999 Florida Statutes history lines name ch. 73-345 as the session law behind the FEFP sections (3.2). I could not obtain the chapter itself. See Not found.

### 3.2 s. 236.012, F.S. (1999) (Intent) and s. 236.081, F.S. (1999) (Funds for operation of schools): history lines naming ch. 73-345

- Type: statute (superseded compilation: 1999 Florida Statutes)
- Issuing body: Florida Senate (flsenate.gov copy of the 1999 Florida Statutes)
- Date: 1999 Florida Statutes; sections were renumbered to ch. 1011 in 2002 (ch. 2002-387)
- URL: https://flsenate.gov/Laws/Statutes/1999/236.012 ; https://flsenate.gov/Laws/Statutes/1999/236.081 (accessed 2026-12-18)
- Pinpoint: s. 236.012(1) and History; s. 236.081 lead-in and History (first citation)
- Note: The 1999 text uses "--" where the current text uses an em dash. Only the first words of the s. 236.081 history are quoted. These two history lines support that ch. 73-345 created ss. 236.012 and 236.081 (the 1999 numbering of today's s. 1011.62 lead-in). The 1999 sections do not carry the words "Florida Education Finance Program Act" or a short title in the text I retrieved; I found no short title for the 1973 act in any fetched source (see Not found). The section numbers above are the 1999 numbers; the 2026 s. 1011.62 history line starts at "s. 655, ch. 2002-387" (the 2002 recodification), so it does not itself name ch. 73-345.

> 236.012 Intent.--The intent of the Legislature is:
>
> (1) To guarantee to each student in the Florida public educational system the availability of programs and services appropriate to his or her educational needs which are substantially equal to those available to any similar student notwithstanding geographic differences and varying local economic factors.
>
> History.--s. 2, ch. 73-345; s. 23, ch. 77-458; s. 1303, ch. 95-147.
>
> 236.081 Funds for operation of schools.--If the annual allocation from the Florida Education Finance Program to each district for operation of schools is not determined in the annual appropriations act or the substantive bill implementing the annual appropriations act, it shall be determined as follows:
>
> History.--s. 4, ch. 73-345; s. 1, ch. 74-14; s. 3, ch. 74-227;



---

## 4. Agency and legislative staff documents for 2026-27 (and the 2025-26 comparison year)

Source of the current numbers: the Department of Education\'s own FEFP calculations (fldoe.org) were blocked (see retrieval notes), so the figures below come from Senate staff workpapers, the Senate Appropriations Committee bill summary, a Department slide deck hosted by a third party, and a House conference summary. None is the Department\'s official second calculation. The workpapers in 4.1 are the "as introduced" version of the Senate bill (May 7, 2026), not the enacted calculation.

### 4.1 Senate Committee on Appropriations, "Public School Funding: The Florida Education Finance Program (FEFP), Fiscal Year 2026-2027, SB 2500-E as Introduced, May 7, 2026" (workpapers)

- Type: legislative staff document (state staff workpapers incorporated by reference into the budget bill; not the enacted calculation)
- Issuing body: Florida Senate, Committee on Appropriations
- Date: May 7, 2026
- URL: https://flsenate.gov/PublishedContent/Session/2026E/Conference/11/RelatedDocument/Florida%20Education%20Finance%20Program%20(FEFP)%20-%205_1590.pdf (accessed 2026-12-18)
- Pinpoint: PDF pp. 2-4 (memorandum, contents, "Public Schools Funding Summary, Comparison with 2025-2026 Third Calculation"); p. 36 (RLE equalization, Required Average Mills); p. 37 (RLE 90% adjustment)
- Note: These are the "as introduced" numbers (SB 2500-E, May 7, 2026): base student allocation 5,422.60, required local effort millage 3.092, discretionary millage 0.748, total funding 29,986,262,623, state 53.15 percent, local 46.85 percent (the "Percent State Funds" lines are inside the quoted block). The enacted figures are lower RLE millage (3.057) and a larger base student allocation increase ($85), per 4.2 and 4.3; I did not find a document that prints the enacted base student allocation dollar figure (see Not found and Conflicts C3). The statute's allocation names appear in the workpaper in this form: "Classroom Teacher and Other Instructional Personnel Salary Increase", "DJJ Supplemental Allocation", "Educational Enrichment Allocation", "ESE Guaranteed Allocation", "Mental Health Assistance Allocation", "Safe Schools Allocation", "Student Transportation Allocation", "Federally-Connected Student Supplement", "Academic Acceleration Options Supplement", "Declining Enrollment Supplement", ".748 Mill Discretionary Compression", "State-Funded Discretionary Contribution", then "Class Size Reduction Allocation", "State-Funded Discretionary Supplement" and "Scholarship Funding Allocation" under "State Categorical Programs". The district tables (from PDF p. 5 on) list districts by number; I quote no district rows. The text quoted from the table is the run-on text the PDF text layer returns.

> The purpose of the document is to display the calculations used by the Legislature, consistent with the requirements of Florida Statutes, in making appropriations for the Florida Education Finance Program.
>
> Table of Contents
>
> Pg.#
>
> SUMMARY
>
> Total Funds Summary and District Comparisons 1
>
> School District Funding Allocations Summary 3
>
> Family Empowerment Scholarships 6
>
> MAJOR COMPONENTS
>
> Unweighted FTE 8
>
> Program Cost Factors (Weights) 14
>
> Weighted FTE 15
>
> Comparable Wage Factor (CWF) Calculation 18
>
> Small District Factor (SDF) Calculation 19
>
> FEFP DETAIL
>
> Base FEFP Funding Calculation 20
>
> Classroom Teacher and Other Instructional Personnel Salary Increase 21
>
> DJJ Supplemental Allocation 22
>
> Educational Enrichment Allocation 23
>
> ESE Guaranteed Allocation 24
>
> Mental Health Assistance Allocation 25
>
> Safe Schools Allocation 26
>
> Student Transportation Allocation 27
>
> Federally Connected Student Supplement 28
>
> Academic Acceleration Options Supplement 29
>
> Declining Enrollment Supplement 30
>
> .748 Mill Discretionary Local Effort, Compression Supplement 31
>
> State-Funded Discretionary Contribution 32
>
> LOCAL EFFORT
>
> Required Local Effort 33
>
> Millage Rates & Local Effort Taxes 35
>
> STATE CATEGORICAL PROGRAMS
>
> Class Size Reduction Allocation 36
>
> Unweighted Total FTE 3,188,446.61 3,211,090.32 22,643.71 0.71%
>
> Unweighted District FTE 2,755,865.61 2,722,240.57 (33,625.04) -1.22%
>
> Unweighted Scholarship FTE 432,581.00 488,849.75 56,268.75 13.01%
>
> Weighted Total FTE 3,415,442.46 3,430,665.77 15,223.31 0.45%
>
> Weighted District FTE 2,946,925.25 2,900,809.23 (46,116.02) -1.56%
>
> Weighted Scholarship FTE 468,517.21 529,856.54 61,339.33 13.09%
>
> School Taxable Value (Tax Roll) 3,827,738,074,700 3,971,866,011,512 144,127,936,812 3.77%
>
> Required Local Effort Millage 3.092 3.092 0.000 0.00%
>
> Discretionary Millage Total Millage 0.748 0.748 0.000 0.00%
>
> 3.840 3.840 0.000 0.00%
>
> Base Student Allocation 5,372.60 5,422.60 50.00 0.93%
>
> FEFP Detail
>
> WFTE x BSA + CWF + SDF (Base FEFP) 18,585,125,437 15,927,751,411 (2,657,374,026) -14.30%
>
> Classroom Teacher and Other Instructional
>
> Personnel Salary Increase 1,356,579,107 1,457,389,257* 100,810,150 7.43%
>
> DJJ Supplemental Allocation 2,590,153 2,511,508 (78,645) -3.04%
>
> Educational Enrichment Allocation 837,369,104 713,455,952 (123,913,152) -14.80%
>
> ESE Guaranteed Allocation 1,399,805,712 1,124,983,978 (274,821,734) -19.63%
>
> Mental Health Assistance Allocation 180,000,000 180,000,000 0 0.00%
>
> Safe Schools Allocation 290,000,000 290,000,000 0 0.00%
>
> Student Transportation Allocation 565,994,313 565,994,313 0 0.00%
>
> Federally-Connected Student Supplement 17,173,097 17,239,891 66,794 0.39%
>
> Academic Acceleration Options Supplement 596,771,896 596,771,896 0 0.00%
>
> Declining Enrollment Supplement 25,017,321 25,017,321
>
> .748 Mill Discretionary Compression 468,729,396 495,996,272 27,266,876 5.82%
>
> State-Funded Discretionary Contribution 49,430,597 59,296,480 9,865,883 19.96%
>
> Total FEFP 22,992,989,705 19,999,019,022 (2,993,970,683) -13.02%
>
> Less: Required Local Effort 10,909,379,489 11,195,422,835 286,043,346 2.62%
>
> Gross State FEFP Funds 12,083,610,216 8,803,596,187 (3,280,014,029) -27.14%
>
> Proration to Appropriation 0 0 0
>
> Educational Enrollment Stabilization Program 6,809,059 0 (6,809,059) -100.00%
>
> Net State FEFP Funds 12,090,419,275 8,803,596,187 (3,286,823,088) -27.19%
>
> State Categorical Programs
>
> Class Size Reduction Allocation 2,685,156,882 2,652,535,410 (32,621,472) -1.21%
>
> State-Funded Discretionary Supplement 859,833,303 0 (859,833,303) -100.00%
>
> Scholarship Funding Allocation 4,482,590,649 4,482,590,649
>
> Total State Categorical Funding 3,544,990,185 7,135,126,059 3,590,135,874 101.27%
>
> Total State Funding 15,635,409,460 15,938,722,246 303,312,786 1.94%
>
> Local Funding
>
> Required Local Effort 10,909,379,489 11,195,422,835 286,043,346 2.62%
>
> .748 Mill Discretionary Local Effort 2,748,622,155 2,852,117,542 103,495,387 3.77%
>
> Total Local Funding 13,658,001,644 14,047,540,377 389,538,733 2.85%
>
> Totals
>
> Total Funding 29,293,411,104 29,986,262,623 692,851,519 2.37%
>
> Total Funds per FTE 9,187.36 9,338.34 150.98 1.64%
>
> Percent State Funds 53.38% 53.15%
>
> Percent Local Funds 46.62% 46.85%
>
> * The Classroom Teacher and Other Instructional Personnel Salary Increase Allocation funding is included in the Base FEFP Total.
>
> Required Local Effort, Equalization to Prior Year Assessment Levels
>
> Required Average Mills = 3.092
>
> 2026-2027 2026-2027
>
> 2025 2025 2025-2026 Millage Equalized
>
> 2025 Assessment Equalization Unequalized Equalization 2026 Rate RLE
>
> Tax Roll Levels Factors RLE Amount Tax Roll Adjustment Mills
>
> Required Local Effort, 90% Adjustment, Millage, and Total
>
> 2026-2027
>
> Net FES & Gross State RLE Amount Adjusted 2025-2026
>
> Equalized Gross State & Local Above Less: Required Equalized
>
> 2026 Required & Local FEFP 90% Equalized Millage Local Effort RLE
>
> Tax Roll Local Effort FEFP 90% FEFP Millage to 90% Millage Millage


### 4.2 Senate Committee on Appropriations, summary of HB 5001-E (General Appropriations Act, 2026 Special Session E): K-12 FEFP highlights

- Type: legislative staff analysis (secondary)
- Issuing body: Florida Senate, Appropriations Committee (bill summary)
- Date: 2026 Special Session E (budget); the page is undated in the text
- URL: https://flsenate.gov/Committees/BillSummaries/2026E/html/5001 (accessed 2026-12-18)
- Pinpoint: Section "Public Schools/K12 FEFP"
- Note: The summary says "This summary is provided for information only and does not represent the opinion of any Senator, Senate Officer, or Senate Office." The page prints no date in the text I extracted. It states the enacted 2026-27 conference figures in summary form: total funding $30 billion ($16 billion state, $14 billion local), RLE millage 3.057 (down from 3.092), base student allocation up $85 or 1.58 percent. It does not print the base student allocation dollar figure.

> Public Schools/K12 FEFP
>
> Total Funding: $30 billion [$16 billion state funds; $14 billion local funds]
>
> • FEFP Total Funds increase is $735.9 million or 2.51 percent
>
> • FEFP increase in Total Funds per Student served by a district is $150.31, a 1.64 percent increase (from $9,187.36 to $9,337.67)
>
> • Base Student Allocation (BSA) increase of $85 or 1.58 percent
>
> • Required Local Effort (RLE) increase of $321.9 million; RLE millage level of 3.057 mills (a decrease from 3.092 in prior year)
>
> • A total of $1.56 billion of the base funds is set aside for teacher salary increases, which includes $200 million for teachers with at least 10 years of teaching experience in a Florida public school


### 4.3 Florida Department of Education, "2026-27 Policy and Budget Update," slide deck presented to the Florida School Finance Officers Association, June 16, 2026

- Type: agency document (slide deck; copy hosted by the Florida School Finance Officers Association, not fldoe.org)
- Issuing body: Florida Department of Education, Division of Finance and Operations (Suzanne Pridgeon, Deputy Commissioner)
- Date: June 16, 2026
- URL: https://fsfoa.starchapter.com/images/DOE_Update_-_6-16-2026.pdf (accessed 2026-12-18)
- Pinpoint: Slides 2, 4, 6, 7, 20 (PDF pages 2, 4, 6, 7, 20)
- Note: This is the Department's own presentation, but the copy was fetched from the association's file host. The slide figures are "2026-27 Appropriation" (conference report before vetoes in other slides). The deck prints state and local funds of $30,029,304,567 for 3,215,929.85 unweighted FTE students; the per-student change is $145.18 against the 2025-26 fourth calculation ($9,192.49) whereas the Senate summary (4.2) gives $150.31 against $9,187.36; see Conflicts C2. The table cells in slide 4 come out of the PDF text layer out of order.

> 2026 Legislative Session Overview
>
> • Regular Session:
>
> • January 13, 2026, through March 13, 2026
>
> • 1,896 bills were filed
>
> • 1,691 bills had the potential to affect public education, local educators, students and/or parents
>
> • 192 general bills passed both chambers
>
> • 23 education-related bills passed both chambers
>
> • Special Session D (Congressional Redistricting)
>
> • April 28, 2026, through May 1, 2026
>
> • Special Session E (Budget)
>
> • May 12, 2026, through May 29, 2026.
>
> • Special Session F (Property Tax Relief)
>
> K-12 Public Schools
>
> 2026-27 Florida Education Finance Program
>
> (FEFP)
>
> 2025-26
>
> FEFP Fourth
>
> Calculation
>
> 2026-27
>
> Appropriation Increase
>
> %
>
> Increase
>
> Unweighted FTE (UFTE) Students 3,183,801.77 3,215,929.85 32,128.08 1.01%
>
> State and Local Funds 29,267,080,497
>
> $ 30,029,304,567
>
> $ 762,224,070
>
> $ 2.60%
>
> Funds Per UFTE Student 9,192.49
>
> $ 9,337.67
>
> $ 145.18
>
> $ 1.58%
>
> K-12 Public Schools 2026-27 Highlights for FEFP
>
> • Per student funding of $9,337.67, an increase of $145.18 per FTE.
>
> • $85 increase in the Base Student Allocation.
>
> • $736 million increase in total FEFP funds.
>
> • Lowers the Required Local Effort millage rate to 3.057, a decrease of 0.035 mills.
>
> • Revisions to the Education Enrollment Stabilization Program.
>
> Classroom Teacher and Other Instructional Personnel Salary Increase
>
> • $1.56 billion, an increase of $201.3 million, for the Classroom Teacher and Other Instructional Personnel Salary Increase Allocation.
>
> • These funds were previously rolled into the Base Funding Allocation in 2023-24.
>
> • 7.14 percent of Base Funding to maintain increases given in previous years.
>
> • 1.06 percent to raise the minimum base salary for full-time classroom teachers.
>
> • Must be used to provide salary increases of up to $3,000 for teachers with 10 years of teaching experience in a Florida public school.
>
> • Remainder may be used for instructional salary increases or increased personnel compensation costs.
>
> HB 5003E – General Appropriations Implementing Bill - Education
>
> • Implements the 2026-27 General Appropriations Act, HB 5001E, and makes the following provisions for the 2026-27 fiscal year:
>
> • Incorporates the Florida Education Finance Program (FEFP) work papers by reference for the purpose of displaying the calculations used by the Legislature in making appropriations.
>
> • Revises the FEFP to lower the threshold for required local effort from 90 percent to 85 percent.
>
> • Adjusts the Educational Enrollment Stabilization Program calculations.


### 4.4 House of Representatives / Senate Conference Committee report on HB 5003E (implementing the 2026-2027 General Appropriations Act), May 26, 2026

- Type: legislative document (conference committee report on a bill; includes a staff summary line)
- Issuing body: Florida Legislature (Conference Committee on HB 5003E; hosted by flsenate.gov)
- Date: May 26, 2026
- URL: https://flsenate.gov/Session/Bill/2026E/5003E/Analyses/H5003_ConferenceReport.PDF (accessed 2026-12-18)
- Pinpoint: PDF p. 1 (conference letter) and the summary line about the FEFP required local effort calculation
- Note: The first quote shows the document is a conference committee report dated May 26, 2026. The second quote is the staff-summary line saying the bill changes the RLE calculation from no more than 90 percent to no more than 85 percent of a district's total FEFP. The line is cut at "revises the state-funded" at the page break in the PDF text layer; the rest of the sentence is on the next line of the PDF. Ch. 2026-233 is the chapter number shown in the s. 1011.62 history notes for the 2026-27 amendments (2.7); this packet does not establish by a document that HB 5003E is ch. 2026-233 (I did not fetch that chapter). Treat the link as unconfirmed.

> Your Conference Committee on the disagreeing votes of the two houses on HB 5003E, same being: An act relating to implementing the 2026-2027 General Appropriations Act. having met, and after full and free conference, do recommend to their respective houses as
>
> • Modifies the FEFP to revise the required local effort calculation from no more than 90 percent of the district’s total FEFP to no more than 85 percent and revises the state-funded



---

## 5. Court cases

Ranked shortlist (for pop-ups, by funding effect). Detail and quotes for each follow in 5.1 to 5.8. All eight cases I checked are in the Harvard Caselaw Access Project, so each is titled "via Harvard Caselaw Access Project".

1. Coalition for Adequacy and Fairness in School Funding v. Chiles, 680 So. 2d 400 (Fla. 1996). Held an adequacy challenge to the whole funding system was not justiciable; the Court affirmed dismissal. Sets the rule that the Legislature has "enormous discretion" over funding. The 1998 constitutional amendment responded to it (per the 2019 opinion).
2. Citizens for Strong Schools v. Florida State Board of Education, 262 So. 3d 127 (Fla. 2019) (with the First DCA decision below, 232 So. 3d 1163 (2017)). Tested the 1998 amendment. The Court approved the result that left the funding system as it was. The opinion describes the FEFP and its trial-court findings.
3. Bush v. Holmes, 919 So. 2d 392 (Fla. 2006). Struck the Opportunity Scholarship Program (state-funded vouchers) under art. IX, s. 1(a); effect: public money could not follow the student to private school under that program. Relevant to the 2023 scholarship expansion (section 2.13) only as history; the opinion does not address the later programs.
4. Florida Department of Education v. Glasser, 622 So. 2d 944 (Fla. 1993). Held school boards need legislative authority to levy the nonvoted discretionary millage; the Legislature sets the annual maximum in the appropriations act. Direct support for the discretionary millage mechanism.
5. St. Johns County v. Northeast Florida Builders Ass'n, 583 So. 2d 635 (Fla. 1991). Upheld a county school impact fee; stated that the Constitution does not require equal funding among districts. Local-revenue effect (capital).
6. Gindl v. Department of Education, 396 So. 2d 1105 (Fla. 1979; corrected on rehearing 1981). Equal protection challenge to the "leeway" (discretionary) millage and the district cost differential; the trial court's rejection was affirmed on those points, but item 349 of the 1977 appropriations act was vacated as an unauthorized change to the formula statute. Found in a 1996 legislative staff report (7.2), not in your candidate list.
7. School Board of Escambia County v. State, 353 So. 2d 834 (Fla. 1977): checked and not recommended. The opinion concerns a special act on school board size, pay and superintendent selection, not funding (5.8).

### 5.1 Coalition for Adequacy and Fairness in School Funding, Inc. v. Chiles, 680 So. 2d 400 (Fla. 1996), via Harvard Caselaw Access Project

- Type: court opinion (primary)
- Issuing body: Supreme Court of Florida (No. 85375)
- Date: Decided June 27, 1996; rehearing denied Oct. 2, 1996
- URL: https://static.case.law/so2d/680/cases/0400-01.json (accessed 2026-12-18)
- Pinpoint: Majority opinion (per curiam): opening, EDUCATION ARTICLE, SEPARATION OF POWERS, CONCLUSION; CAP metadata: citation 680 So. 2d 400, decision_date 1996-06-27
- Note: Holding statement for a pop-up: the Court affirmed dismissal of a complaint asking for a declaration that the State failed to provide an adequate education ("by failing to allocate adequate resources"). Effect on funding: the funding system was left as the Legislature set it; no order to change appropriations. The opinion also prints the pre-1998 wording of art. IX, s. 1 ("Adequate provision shall be made by law for a uniform system of free public schools ...") and the 1868 "paramount duty" wording, which the 2019 opinion (5.3) confirms was added back in 1998. Four paragraphs are joined in the quote because the opinion's two quoted constitutional passages are set as block quotes; each block is its own paragraph here. The opinion prints "Emphasis added" because the Court emphasized "adequacy"; the emphasis does not survive in the CAP text.

> In a one-count complaint, appellants sought declaratory relief against the appel-lees and asked the trial court to declare that an adequate education is a fundamental right under the Florida Constitution, and that the State has failed to provide its students that fundamental right by failing to allocate adequate resources for a uniform system of free public schools as provided for in the Florida Constitution. In support of their action, appellants alleged: (1) Certain students are not receiving adequate programs to permit them to gain proficiency in the English language; (2) Economically deprived students are not receiving adequate education for their greater educational needs; (3) Gifted, disabled, and mentally handicapped children are not receiving adequate special programs; (4) Students in property-poor counties are not receiving an adequate education; (5) Education capital outlay needs are not adequately provided for; and (6) School districts are unable to perform their constitutional duties because of the legislative imposition of noneducational and quasi-educational burdens.
>
> The trial court dismissed the complaint with prejudice. Upon appeal, all parties filed a joint suggestion that the First District certify this case to be one of great public importance requiring immediate resolution by this Court. The First District certified this case to this Court and we granted jurisdiction pursuant to the provisions of article V, section 3(b)(5) of the Florida Constitution. While not agreeing with all of the reasons advanced by the trial court, we affirm the order of dismissal.
>
> Article IX, section 1 of the Florida Constitution provides:
>
> Adequate provision shall be made by law for a uniform system of free public schools and for the establishment, maintenance and operation of institutions of higher learning and other public education programs that the needs of the people may require.
>
> (Emphasis added). We must analyze the plain meaning of the term “adequacy”
>
> In 1868, the constitution was amended to provide in article VIII, sections 1 and 2:
>
> It is the paramount duty of the State to make ample provision for the education of all the children residing within its borders, without distinction or preference.
>
> The Legislature shall provide a uniform system of Common schools, and a University, and shall provide for the liberal maintenance of the same. Instruction in them shall be free.
>
> (Emphasis added.) By this change, education became the “paramount duty of the State” and required the State to make “ample provision for the education of all the children.” In 1885, the phrase “paramount duty” was deleted from the education article. Subsequently, in 1968, the education article underwent another revision.
>
> Still unanswered is the level of duty the present education clause places upon the legislature to ensure a certain quality of education in Florida. As the trial court correctly noted, “[t]here is no textually demonstrable guidance in Article IX, section 1, by which the courts may decide, a priori, whether a given overall level of state funds is ‘adequate,’ in the abstract.” Although the term “adequate provision” has not been defined, several Florida eases have attempted to define the second phrase in this clause, “uniform system of free public education.”
>
> We conclude that here, especially in view of our obligation to respect the separation of powers doctrine, an insufficient showing has been made to justify judicial intrusion.
>
> We hold that the legislature has been vested with enormous discretion by the Florida Constitution to determine what provision to make for an adequate and uniform system of free public schools. Appellants have failed to demonstrate in their allegations a violation of the legislature’s duties under the Florida Constitution.
>
> For all of the foregoing reasons, we affirm the trial court’s order of dismissal.


### 5.2 Citizens for Strong Schools, Inc. v. Florida State Board of Education, 232 So. 3d 1163 (Fla. 1st DCA 2017), via Harvard Caselaw Access Project

- Type: court opinion (primary)
- Issuing body: Florida First District Court of Appeal (Case No. 1D16-2862)
- Date: Decided December 13, 2017
- URL: https://static.case.law/so3d/232/cases/1163-01.json (accessed 2026-12-18)
- Pinpoint: Majority opinion by B.L. Thomas, C.J., opening paragraphs; end of file (AFFIRMED); CAP metadata: citation 232 So. 3d 1163, decision_date 2017-12-13
- Note: The quotes carry OCR slips from the scan (for example "á", "school' system" with a stray mark, and doubled commas). CAP stores the concurrence (Wolf, J.) as a second opinion; its last paragraph says a litigant "may have a cause of action to require the Legislature to implement article IX, section 1 through the adoption of reasonable measurable standards to gauge compliance" and that the plaintiffs did not pursue that remedy; I did not quote it in full.

> Eight years ago, Appellants initiated á legal challenge to Florida’s public: school system, asserting that the State’s entire K-12 public education system — -which includes 67 school districts, approximately 2.7 million students, 170,000 teachers, 150,-000 staff members, and 4,000 schools — is in violation of the Florida Constitution. Appellants sued the Florida State Board of Education, the President of the Florida Senate, the Speaker of the Florida House of Representatives and the Florida Commissioner of Education seeking a declaration that the State violated its “paramount duty” to provide a “uniform, efficient .. and high quality system of free public schools' that allows students to obtain a high quality education,” as required by Article IX; section 1(a) of the Florida Constitution. Appellants sought declaratory and supplemental relief below, including: a demand’ that the State submit a remedial plan for the alleged constitutional deficiencies; a demand that relevant'studies be conducted for necessary actions; and that the trial court retain jurisdiction to provide any further appropriate legal relief.
>
> We affirm the trial court’s ruling denying relief on the basis that Appellants’ arguments regarding the' State’s duty to make adequate provision for an efficient and high quality education raise political questions .not subject to judicial review, because the relevant constitutional text does not contain judicially discoverable standards by which a court can decide whether the State has complied- with organic law. Furthermore, the strict separation of powers embedded in Florida’s organic law requires judicial deference to the legislative and executive branches to adopt and execute educational policies those branches deem necessary and appropriate to enable students to obtain a “high quality” education, as directed by the Florida Constitution. There is no language or authority in Article IX, section 1(a) that would empower judges to order the enactment of educational policies regarding teaching methods and accountability, the appropriate funding of public schools, the proper allowance of charter schools and school choice, the best methods of student accountability and school accountability, and related funding priorities.
>
> Thus, we affirm the trial court’s ruling that Appellants’ claims must be rejected, as those claims either raise political questions not subject to judicial review or were correctly rejected on the merits.
>
> AFFIRMED.


### 5.3 Citizens for Strong Schools, Inc. v. Florida State Board of Education, 262 So. 3d 127 (Fla. 2019), via Harvard Caselaw Access Project

- Type: court opinion (primary)
- Issuing body: Supreme Court of Florida (No. SC18-67)
- Date: Decided January 4, 2019
- URL: https://static.case.law/so3d/262/cases/0127-01.json (accessed 2026-12-18)
- Pinpoint: Majority opinion (per curiam): opening paragraphs; I. BACKGROUND (trial-court findings paragraph on the FEFP); III. CONCLUSION; the vote lines; footnote text at the end of the file; CAP metadata: citation 262 So. 3d 127, decision_date 2019-01-04
- Note: For a pop-up: the Court (three justices joining the per curiam opinion, one concurring in result only, three dissenting, one recused, per the vote lines quoted) approved the First District's result: the challenge to the adequacy of "the funding of the entire K-12 education system" failed for lack of a manageable standard. The opinion places the 1998 amendment ("added in 1998 ... approved by the voters") and quotes the pre-1998 wording of art. IX, s. 1. The paragraph quoting the trial court describes the FEFP as "generally recognized as one of the most equalizing school funding formulas in the nation" and says the districts "have excess capacity for generating revenue through local property taxes or sales surtaxes"; these are the trial court's findings as recited by the Supreme Court, not the Supreme Court's own findings. The opinion's own text calls itself a "PER CURIAM" opinion; secondary sources call the decision a plurality or a 4-3 ruling, but the vote lines above are the only vote information I quote. The footnote text for the 2002 class size amendment and for the McKay and FTC arguments sits at the end of the CAP file as unnumbered lines; the footnote numbers are not in the CAP text I extracted. Two quotes are shortened at the point shown; each is a contiguous passage from the file.

> This case involves a nearly ten-year attempt by Petitioners to have the State of Florida's K-12 public education system declared unconstitutional due to the State's alleged failure to comply with article IX, section 1(a) of the Florida Constitution, which provides in relevant part as follows:
>
> (a) The education of children is a fundamental value of the people of the State of Florida. It is, therefore, a paramount duty of the state to make adequate provision for the education of all children residing within its borders. Adequate provision shall be made by law for a uniform, efficient, safe, secure, and high quality system of free public schools that allows students to obtain a high quality education ....
>
> Art. IX, § 1(a), Fla. Const. Specifically, Petitioners seek a declaration that the State is breaching its "paramount duty to make adequate provision for a uniform, efficient, safe, secure, and high quality system of free public schools that allows students to obtain a high quality education." And Petitioners request the courts to order the State "to establish a remedial plan that ... includes necessary studies to determine what resources and standards are necessary to provide a high quality education to Florida students."
>
> The language in article IX, section 1(a) regarding "fundamental value," "paramount duty of the state," and "efficient, safe, secure, and high quality system of free public schools that allows students to obtain a high quality education" was added in 1998, after the changes were proposed by the Constitution Revision Commission (CRC) and approved by the voters. Prior to 1998, article IX, section 1 provided in relevant part as follows:
>
> Adequate provision shall be made by law for a uniform system of free public schools ....
>
> The 1998 amendments were in part in response to Coalition for Adequacy & Fairness in School Funding, Inc. v. Chiles (Coalition ), 680 So.2d 400 (Fla. 1996), in which this Court upheld the trial court's dismissal with prejudice of a complaint that "asked the trial court to declare that an adequate education is a fundamental right ... and that the State has failed to provide its students that fundamental right by failing to allocate adequate resources for a uniform system of free public schools." Id. at 402. The allegations in Coalition -made in the context of "a blanket assertion that the entire system is constitutionally inadequate," id. at 406 -focused on purported inadequacies in funding and disparities relating to certain subgroups of students, including "[e]conomically deprived students," disabled students, and "[s]tudents in property-poor counties." Id. at 402. This Court upheld the dismissal with prejudice because the appellants made "an insufficient showing" "to justify" "judicial intrusion" into the Legislature's powers and responsibilities. Id. at 407 ; see id. at 408 (Overton, J., concurring).
>
> Here, Petitioners' blanket challenge bears a striking resemblance to that in Coalition , namely in its focus on purportedly inadequate funding and on disparities relating to certain subgroups of students. The trial court, relying on Coalition and dismissing the relevance of the 1998 amendments, rejected Petitioners' challenge. The First District Court of Appeal affirmed.
>
> We have for review Citizens for Strong Schools, Inc. v. Florida State Board of Education (Citizens ), 232 So.3d 1163 (Fla. 1st DCA 2017), in which the First District concluded that the 1998 amendments-namely, the words "efficient" and "high quality"-do not provide sufficiently manageable standards to overcome the political question and separation of powers concerns that were determinative in Coalition . We have jurisdiction. See art. V, § 3(b)(3), Fla. Const.
>
> We conclude that Coalition defeats Petitioners' claim because Petitioners-like the appellants in Coalition -fail to present any manageable standard by which to avoid judicial intrusion into the powers of the other branches of government. Accordingly, we approve the result reached by the First District. Before explaining our decision, we review the lengthy procedural history of this case.
>
> Since the 1997-98 school year, education funding has outpaced inflation. The State has made efforts to equalize its funding and considers education costs for different student programs and cost-of-living differences across the state. It also is significant that the State has provided sufficient funding for schools to meet the class size requirements set forth in Article IX.
>
> The trial court also found that the State's "complex funding formula"-the Florida Education Finance Program-"is generally recognized as one of the most equalizing school funding formulas in the nation." The trial court also determined that "all of the school districts in Florida have excess capacity for generating revenue through local property taxes or sales surtaxes" and that "many" of the district witnesses cited "political" reasons for not doing so.
>
> Given the blanket nature of Petitioners' challenge, the trial court's extensive and detailed findings after Petitioners were permitted to establish a factual record, and the failure of Petitioners to provide any manageable standard to support their challenge to the adequacy of the funding of the entire K-12 education system, we approve the result reached by the First District in affirming the trial court's rejection of Petitioners' challenge.
>
> It is so ordered.
>
> CANADY, C.J., and LAWSON, J., and EDWARD C. LaROSE, Associate Justice, concur.
>
> CANADY, C.J., concurs with an opinion, in which LAWSON, J., and EDWARD C. LaROSE, Associate Justice, concur.
>
> LABARGA, J., concurs in result only.
>
> PARIENTE, J., dissents with an opinion, in which LEWIS and QUINCE, JJ., concur.
>
> LEWIS, J., dissents with an opinion, in which PARIENTE and QUINCE, JJ., concur.
>
> POLSTON, J., recused.
>
> As discussed below, article IX, section 1(a) was amended in 2002 to impose certain class size requirements and to require the Legislature to fund the costs associated with meeting those requirements.
>
> Petitioners also present arguments regarding the McKay and FTC programs. These arguments were not adequately preserved.


### 5.4 Bush v. Holmes, 919 So. 2d 392 (Fla. 2006), via Harvard Caselaw Access Project

- Type: court opinion (primary)
- Issuing body: Supreme Court of Florida (Nos. SC04-2323 to SC04-2325)
- Date: Decided January 5, 2006
- URL: https://static.case.law/so2d/919/cases/0392-01.json (accessed 2026-12-18)
- Pinpoint: Majority opinion by Pariente, C.J., opening and CONCLUSION; CAP metadata: citation 919 So. 2d 392, decision_date 2006-01-05
- Note: The CAP caption is "Bush v. Holmes"; the case concerned the Opportunity Scholarship Program in former s. 1002.38. The last quote is from the 2019 opinion (5.3), not from Bush. I did not read the whole opinion; the quotes are the opening, the conclusion, and the passage on diversion of funds.

> The issue we decide is whether the State of Florida is prohibited by the Florida Constitution from expending public funds to allow students to obtain a private school education in kindergarten through grade twelve, as an alternative to a public school education. The law in question, now codified at section 1002.38, Florida Statutes (2005), authorizes a system of school vouchers and is known as the Opportunity Scholarship Program (OSP).
>
> Under the OSP, a student from a public school that fails to meet certain minimum state standards has two options. The first is to move to another public school with a satisfactory record under the state standards. The second option is to receive funds from the public treasury, which would otherwise have gone to the student’s school district, to pay the student’s tuition at a private school.
>
> This diversion not only reduces money available to the free schools, but also funds private schools that are not “uniform” when compared with each other or the public system. Many standards imposed by law on the public schools are inapplicable to the private schools receiving public monies. In sum, through the OSP the state is fostering plural, nonuniform systems of education in direct violation of the constitutional mandate for a uniform system of free public schools.
>
> In sum, article IX, section 1(a) provides for the manner in which the state is to fulfill its mandate to make adequate provision for the education of Florida’s children — through a system of public education. The OSP contravenes this constitutional provision because it allows some children to receive a publicly funded education through an alternative system of private schools that are not subject to the uniformity requirements of the public school system. The diversion of money not only reduces public funds for a public education but also uses public funds to provide an alternative education in private schools that are not subject to the “uniformity” requirements for public schools. Thus, in two significant respects, the OSP violates the mandate set forth in article IX, section 1(a).
>
> Because we conclude that section 1002.38 violates article IX, section 1(a) of the Florida Constitution, we disapprove the First District’s decision in Holmes I. We affirm the First District’s decision finding section 1002.38 unconstitutional in Holmes II, but neither approve nor disapprove the First District’s determination that the OSP violates the “no aid” provision in article I, section 3 of the Florida Constitution, an issue we decline to reach. In order not to disrupt the education of students who are receiving vouchers for the current school year, our decision shall have prospective application to commence at the conclusion of the current school year.
>
> WELLS, ANSTEAD, LEWIS, and QUINCE, concur.
>
> BELL, J., dissents with an opinion, in which CANTERO, J., concurs.
>
> (From the 2019 opinion, 5.3, footnote text:) We disagree with the dissent's suggestion that the reasoning of Holmes was intended to and should apply to the type of blanket challenge brought in this case. Dissenting op. at 150 (Pariente, J.). Not only did Holmes expressly note the "narrow" scope of the issue presented in that case, Holmes , 919 So.2d at 397, but Holmes turned on language in article IX that long predated the 1998 amendments.


### 5.5 Florida Department of Education v. Glasser, 622 So. 2d 944 (Fla. 1993), via Harvard Caselaw Access Project

- Type: court opinion (primary)
- Issuing body: Supreme Court of Florida (No. 80286)
- Date: Decided May 20, 1993
- URL: https://static.case.law/so2d/622/cases/0944-01.json (accessed 2026-12-18)
- Pinpoint: Majority opinion by Shaw, J., opening, discussion of art. VII, s. 9 and art. IX, s. 4(b), and the last paragraph; CAP metadata: citation 622 So. 2d 944, decision_date 1993-05-20
- Note: CAP spells the caption "Glasser"; the opinion text itself prints "Glosser" in the Chiles quotation (5.1), but the CAP caption and the opinion's own heading use "Glasser". Funding effect: the school board argued it could levy the nonvoted discretionary millage on its own; the Court held the Legislature must authorize and set it. The statute number in the opinion is former s. 236.25, now part of s. 1011.71 (2.10).

> The issue presented here is whether a school district has constitutional authority to levy such taxes in the absence of enabling legislation. We answer this query in the negative for the reasons hereinafter expressed.
>
> We attribute to the words “shall ... be authorized by law” their plain meaning: legislative authorization is required to trigger this provision; it is not self-executing.
>
> Section 236.25 was amended by chapter 88-557, section 19, Laws of Florida to provide in relevant part that: “The Legislature shall prescribe annually in the appropriations act the maximum amount of millage a district may levy.”
>
> The right to education is basic in a democracy. Without it, neither the student nor the state has a future. Our legislature annually implements a complicated formula to fund this basic right. We find that the legislation at issue here, which is part of the overall funding formula, is in harmony with the Florida Constitution. Accordingly, we reverse the district court and remand for proceedings consistent with this opinion.


### 5.6 St. Johns County v. Northeast Florida Builders Association, Inc., 583 So. 2d 635 (Fla. 1991), via Harvard Caselaw Access Project

- Type: court opinion (primary)
- Issuing body: Supreme Court of Florida (No. 75986)
- Date: Decided April 18, 1991
- URL: https://static.case.law/so2d/583/cases/0635-01.json (accessed 2026-12-18)
- Pinpoint: Majority opinion by Grimes, J., opening, the "uniform system" discussion, and the order paragraphs; CAP metadata: citation 583 So. 2d 635, decision_date 1991-04-18
- Note: Funding effect: counties could finance school facilities with an impact fee on new residential construction, and the Court rejected the argument that art. IX requires uniform funding sources or equal funding among districts. The quotes carry the Court's own words about "varying revenues because of higher or lower property values or differences in millage assessments".

> We review St. Johns County v. Northeast Florida Builders Association, 559 So.2d 363 (Fla. 5th DCA 1990), in which the district court of appeal certified as a question of great public importance the question of whether St. Johns County could impose an impact fee on new residential construction to be used for new school facilities. We have jurisdiction under article V, section 3(b)(4) of the Florida Constitution.
>
> The builders further contend that the ordinance conflicts with the requirement of a “uniform system” of public schools contained in article IX, section 1 of the Florida Constitution. In School Board v. State, 353 So.2d 834 (Fla.1977), this Court rejected the thought that the constitutional provision required uniformity in physical plant or curriculum from county to county. To the contrary, the Court said:
>
> By definition, then, a uniform system results when the constituent parts ... operate subject to a common plan or serve a common purpose.
>
> Id. at 838. We see nothing in this section of the constitution that mandates uniform sources of school funding among the several counties.
>
> In School Board v. State, 353 So.2d 834 (Fla.1977), this Court rejected the thought that the constitutional provision required uniformity in physical plant or curriculum from county to county. To the contrary, the Court said:
>
> By definition, then, a uniform system results when the constituent parts ... operate subject to a common plan or serve a common purpose.
>
> Id. at 838.
>
> The Florida Constitution only requires that a system be provided that gives every student an equal chance to achieve basic educational goals prescribed by the legislature. The constitutional mandate is not that every school district in the state must receive equal funding nor that each educational program must be equivalent.
>
> Inherent inequities, such as varying revenues because of higher or lower property values or differences in millage assessments, will always favor or disfavor some districts. We hold that the ordinance does not violate the requirement of a uniform system of public schools.
>
> We quash the decision below and uphold the validity of the ordinance upon the severance of section 7(B) therefrom. However, no impact fee may be collected under the ordinance until the second prong of the dual rational nexus test has been met.


### 5.7 Gindl v. Department of Education, 396 So. 2d 1105 (Fla. 1979), via Harvard Caselaw Access Project

- Type: court opinion (primary)
- Issuing body: Supreme Court of Florida (No. 54665)
- Date: Decided May 17, 1979; as corrected on rehearing February 26, 1981
- URL: https://static.case.law/so2d/396/cases/1105-01.json (accessed 2026-12-18)
- Pinpoint: Majority opinion (per curiam), paragraphs on the trial court judgment; the opinion on rehearing (England, J.); CAP metadata: citation 396 So. 2d 1105, decision_date 1979-05-17
- Note: This case is in the 1996 legislative staff report (7.2) as the source for the statement that the Court upheld the discretionary "leeway" millage. The original 1979 opinion affirmed the trial court on all issues; the 1981 opinion on rehearing vacated the part that upheld item 349 of the 1977 appropriations act (district cost differentials) because that item changed the formula statute, and left the rest of the judgment affirmed (so the equal protection ruling on leeway millage stands). The 1981 opinion says no further action was needed because the funds "having already been disbursed". Effect on funding: none after the fact; the Court held the appropriations item exceeded the Legislature's authority.

> They further alleged that school districts are authorized to levy additional millage above the required local effort millage of 6.4 mills set forth in chapter 77-465, but not to exceed a cap of eight mills as provided in section 236.25, Florida Statutes (1975), and that utilization of this “leeway” millage in the Florida Education Finance Program as well as the manner of computing district required local effort constitute a violation of the equal protection clause of the federal and Florida constitutions. They alleged that wide disparities in funds available throughout the state because of disparities in property wealth between districts cause substantial disparities in quality and extent of availability of educational opportunities.
>
> The trial court entered final judgment in favor of appellees and found that appellants had standing; that item 349, chapter 77-465, is not unconstitutionally violative of article III, sections 6 and 12, Florida Constitution, since the one subject embraced by item 349 is appropriations; that, when read in conjunction with section 236.081(3), item 349 is neither vague nor indefinite; that by utilizing common sense and interpreting the plain meaning of these statutes, the administrators arrived at a formula which constitutes the most reasonable interpretation of these provisions; that the Florida Price Level Index, which is a study conducted by the Department of Administration and funded by the legislature, is not void because it does not have to be authorized by statute; that the legislature committed no impropriety when it appropriated funds according to this index, which was the result of a completed study and which was arrived at in a reasonable manner; that, although it did not understand why the legislature chose to use such a complex formula, the district cost differential is not arbitrary, capricious, or unreasonable and unrelated to the goal of providing substantially equal educational opportunities; and that the Florida education funding formula, in allowing leeway millage, does not violate the equal protection clause, and substantial equality of education is not prevented by the use of leeway millage.
>
> We find that the trial court reached the correct result on each issue presented in this case, and the final judgment of the trial court is hereby affirmed.
>
> Accordingly, we now vacate our earlier opinion and hold that the adoption of item 349 in the 1977 Appropriations Act was in excess of legislative authority.
>
> To the extent that the validity of item 349 of the 1977 Appropriations Act was upheld by the trial court, the court’s final judgment is vacated. In all other respects that judgment is affirmed.


### 5.8 School Board of Escambia County v. State, 353 So. 2d 834 (Fla. 1977), via Harvard Caselaw Access Project (checked; not a funding case)

- Type: court opinion (primary)
- Issuing body: Supreme Court of Florida (No. 50648)
- Date: Decided December 8, 1977
- URL: https://static.case.law/so2d/353/cases/0834-01.json (accessed 2026-12-18)
- Pinpoint: Majority opinion by Sundberg, J., opening paragraph; CAP metadata: citation 353 So. 2d 834, decision_date 1977-12-08
- Note: This opinion concerns how a county school board is selected, paid and sized. It is relevant to funding only because St. Johns County (5.6) quotes it for the definition of a "uniform system" (the passage is quoted in 5.6). Not recommended for a pop-up.

> This appeal challenges the constitutionality of Ch. 76-356, Laws of Florida (the Act), a special Act passed by the 1976 Florida Legislature pertaining to certain aspects of the administration of schools in Escambia County, Florida. Specifically, the Act provides for: (i) employment by the School Board of the Escambia County School District of the Superintendent of Schools, as opposed to his election; (ii) increase in the membership of the School Board of the Escambia County School District from five members to seven members, the two additional members to be elected at large; (iii) establishment of a monthly salary not to exceed $200 and per diem and mileage for members of the School Board of the Escam-bia County School District, with a savings clause for members serving on the effective date of this provision; (iv) election of members of the School Board of the Escambia County School District by nonpartisan election; and (v) provision for a referendum as to each of the above-stated provisions by the electors of the Escambia County School District, to be called and held by the School Board of the Escambia County School District at a special election prior to July 6, 1976.



---

## 6. Timeline: dated passages

Each dated entry points to the quote above that supports it (all in this packet). I did not find a primary source for any date not listed.

- 1868: the constitution then in force said "It is the paramount duty of the State to make ample provision for the education of all the children residing within its borders" (quoted in 5.1). 1885: "the phrase 'paramount duty' was deleted from the education article" (5.1). 1968: "the education article underwent another revision" (5.1).
- 1973: FEFP created. Supports: ch. 73-345 history lines (3.2); the 1996 staff report says "The FEFP was created by the Legislature in 1973" (7.2). The 1999 statute text says ch. 73-345 is "s. 2" (Intent) and "s. 4" (Funds for operation) (3.2).
- 1979 and 1981: Gindl (5.7).
- 1991: St. Johns County (5.6). 1993: Glasser (5.5).
- 1996: Chiles (5.1). 
- 1998: art. IX, s. 1 amended (proposed by the Constitution Revision Commission, adopted 1998) (1.1, 5.3).
- 2002: class size amendment adopted (1.1; the 2019 opinion says art. IX, s. 1(a) "was amended in 2002 to impose certain class size requirements", 5.3). The section 1011.685 history line cites ch. 2003-391, s. 3 (2.8); the constitution text says funding to start "Beginning with the 2003-2004 fiscal year" (1.1).
- 2002: statute recodified from ch. 236 to ch. 1011 (history "s. 655, ch. 2002-387", 2.7). I read this as the recodification because the 1999 statute number is 236.081; the packet has no document that says "recodification".
- 2006: Bush v. Holmes (5.4).
- 2017 and 2019: Citizens for Strong Schools (5.2, 5.3).
- 2023: ch. 2023-16 (HB 1) approved March 27, 2023, effective July 1, 2023 (2.13); the 2026 text of s. 1011.62(7)(a) says "For fiscal year 2023-2024, the educational enrichment allocation shall consist of a base amount" and (14) names the salary increase allocation; the Department deck says the salary funds "were previously rolled into the Base Funding Allocation in 2023-24" (4.3).
- 2026: ch. 2026-233 amended s. 1011.62(4)(a), (6)(b), (16)(b), (19), effective for 2026-27 and expiring July 1, 2027 (2.7). The RLE cap changed from 90 percent to 85 percent (4.3, 4.4). The 2026 amendment to art. VII, s. 9 (1.3). The Department deck lists the 2026 sessions, including "Special Session F (Property Tax Relief)" (4.3).

---

## 7. Secondary and other context

### 7.1 Albert Shanker Institute, School Finance Indicators Database, Florida state profile (2022-23) (secondary)

- Type: secondary (Shanker Institute / Rutgers Graduate School of Education; research profile)
- Issuing body: Albert Shanker Institute, Rutgers Graduate School of Education (School Finance Indicators Database)
- Date: 2022-23 school year profile
- URL: https://schoolfinancedata.org/sites/default/files/data/profiles26_fl.pdf (accessed 2026-12-18)
- Pinpoint: page 1, "Contextual Stats" table; page 2 notes on data sources

> 2022-23 SCHOOL YEAR
>
> FLORIDA
>
> CONTEXTUAL STATS FL U.S.
>
> Summary: This 2022-23 profile of Florida's public K-12 school finance system focuses on three core
>
> indicators: fiscal effort, statewide adequacy, and equal opportunity.
>
> CONTEXTUAL STATS FL U.S.
>
> Summary: This 2022-23 profile of Florida's public K-12 school finance system focuses on three core
>
> indicators: fiscal effort, statewide adequacy, and equal opportunity. On a weighted average of these
>
> three measures, with performance assessed relative to that of other states (see back), Florida
>
> scores 12 out of 100, which ranks 45th out of the 47 states with possible ratings.
>
> Child (5-17yo) poverty rate (%) 15.3 15.3
>
> Public school coverage (%) 81.3 85.1
>
> Percent revenue from state sources 31.2 44.7
>
> Non-SFID data sources (“Contextual Stats” table): 1) Child (5-17 year old) poverty (2023) from the U.S. Census Bureau's Small Area Income and Poverty Estimates (SAIPE) program; 2)
>
> see SID documentation for school coverage estimates; 3) percent of total (FY 2023) revenue from state sources from the U.S. Census Bureau Annual Survey of School System Finances;

- Note: The state share is the figure "Percent revenue from state sources 31.2 44.7" (Florida, U.S.). The notes under "Non-SFID data sources" give its basis: "percent of total (FY 2023) revenue from state sources from the U.S. Census Bureau Annual Survey of School System Finances". The profile gives only the state share. I did not look for local or federal shares. This 31.2 percent is a share of all school revenue (FY 2023, Census); the FEFP state share in the 2026-27 workpapers (4.1: "Percent State Funds 53.15%") is a share of FEFP and class size funds, a different base and year (Conflicts C6).

### 7.2 Florida Legislature, OPPAGA, "Florida's Education Funding System," Report No. 95-50 (April 8, 1996) (legislative staff analysis)

- Type: legislative staff analysis (secondary)
- Issuing body: Office of Program Policy Analysis and Government Accountability (OPPAGA), Florida Legislature
- Date: April 8, 1996
- URL: https://oppaga.fl.gov/Documents/Reports/95-50.pdf (accessed 2026-12-18)
- Pinpoint: PDF pp. 6-8 (Background; Legal Requirements; Major Components of FEFP)

> The FEFP was created by the Legislature in 1973 "To guarantee each student in the Florida public educational system the availability of programs and services appropriate to his or her educational needs which are substantially equal to those available to any similar student notwithstanding geographic differences and varying local economic factors." With the FEFP, the Legislature significantly changed the method for funding public schools by basing financial support on the individual student participating in a particular educational program, rather than on the number of teachers or classrooms.
>
> In 1994-95, the FEFP amounted to $8.1 billion, consisting of $4.8 billion in state FEFP funds and $3.3 billion in required local effort (see figure 2).
>
> The FEFP funding formula was incorporated into the law in 1973. Although various formula supplements and adjustments have been added, changed, or deleted over the years, the core calculation in the formula (full-time equivalent student membership times program cost factors times base student allocation) remains essentially the same as it was in 1973.
>
> The court has upheld the Discretionary Local Effort (referred to as leeway millage) and found "the Florida education funding formula, in allowing leeway millage, does not violate the equal protection clause, and substantial equality of education is not prevented by the use of leeway millage." 2 The court did not require equal funding but allowed some differences among districts in per student funding.
>
> District Cost Differentials (DCDs). DCDs are used to adjust district funding for the relative cost of living in each county. DCDs have been in the formula since 1973. Currently, the Department of Education computes DCDs by averaging the most recent three years of the Florida Price Level Index,
>
> which is a market basket survey of prices in all 67 counties. 3 DCDs are applied to the product of each county’s WFTE and BSA to determine base FEFP funding. In 1994-95, the DCD ranged from a low of 1.0 in Suwannee County to a high of 1.2293 in Monroe County. The DCD resulted in an adjustment of a low of $0 per WFTE to a high of $587 per WFTE in 1994-95. WFTE x BSA x DCD = Base FEFP Additional FEFP Components. In addition to the Base Student Allocation, the FEFP provides districts with a number of supplements and adjustments, such as Declining Enrollment, Sparsity, Safe Schools, and Hold Harmless. Declining Enrollment Supplement. This component is provided to districts that experience a decline in enrollment from the previous year. School districts may have fixed costs that continue even though they are serving fewer students. In 1994-95, this supplement was allocated to four districts and totaled $74,000. The amount provided per WFTE ranged from $1.49 to $8.33. Sparsity Supplement. Sparsity is designed to compensate small, geographically dispersed districts for the extra costs they face in providing the same educational services as a larger, more concentrated district. For example, small districts typically do not have enough exceptional students to generate funds for additional teachers but are required by federal and state laws to serve such students. The Sparsity Supplement of $20 million is small compared to the entire FEFP distribution. However, sparsity often makes a significant difference in per student funding to the districts that receive it. For example, Lafayette county received the highest supplement at $220 per WFTE in 1994-95 as a result of the Sparsity Supplement. A total of 36 districts received the supplement in 1994-95, which ranged from $0.56 to $219.68 per WFTE. 3 Georgia. The survey is conducted by Elrick and Lavidge, a consulting firm from Atlanta, - 5 - [[PAGE 11]] Safe Schools Allocation. These funds are provided to districts to provide after school programs for at-risk students, security programs, and alternative school programs. In 1994-95, $60.4 million in safe school funds was distributed to all 67 districts based on WFTEs. Each district received $21 per WFTE. Beginning in 1995-96, the allocation of these funds was adjusted using a Florida Department of Law Enforcement crime index. Hold Harmless Adjustment. An adjustment is made to district funding to ensure that they do not receive less funding per WFTE than the previous year. In 1994-95, this adjustment was required for 57 districts and ranged from $0.03 to $184.46 per WFTE. The Legislature implemented this adjustment in 1994-95 by guaranteeing that each district received at least a 2.55 percent increase in per WFTE funding regardless of enrollment growth or decline. A total of $70.1 million was allocated for this adjustment in 1994-95. Base FEFP Funding + Additional Components = Total FEFP Required Local Effort (RLE). Each district is required to raise revenue through the ad valorem tax to participate in the FEFP. A total amount of RLE statewide is set by the Legislature. The Commissioner of Education is responsible for setting district millage rates to provide this amount of funding. The Commissioner receives a certified property tax roll from the Department of Revenue for all 67 counties.
>
> Gindl v. Department of Education, 396 So. 2d 1105 (Fla. 1979).

- Note: A 1996 document; it describes the formula as of 1994-95 and is quoted only for the 1973 origin, the 1973 statutory purpose, and the statement that the core calculation (FTE times program cost factors times base student allocation) is "essentially the same as it was in 1973." The report footnotes cite Gindl for the leeway millage ruling (5.7).

---

## Not found

- Laws of Florida, ch. 73-345 (the 1973 act): tried https://laws.flrules.org/1973/345 (HTTP 404; the laws.flrules.org site serves Laws of Florida for recent years, ch. 2023-16 loaded there) and https://laws.flrules.org/files/Ch_1973-345.pdf (404). I did not find a primary copy of the 1973 act. The act's name and short title are not shown in any fetched source (the 1999 s. 236.012 is headed "Intent" and has no short title; a text search of the 2026 ch. 1011 and the other statutes I downloaded for "Education Finance Program Act" and "Education Finance Act" found nothing).
- Florida Department of Education documents: "Funding for Florida School Districts" (the FEFP explainer), the 2025-26 and 2026-27 FEFP calculations (second calculation, conference report, and so on), and the Commissioner's certification of required local effort millage. fldoe.org returned HTTP 403 to every plain request (including /robots.txt) and I did not work around it. A search result listed a file at https://www.fldoe.org/file/7507/2627FEFP2ndCalc.pdf; a plain request to it returned 403. As a result there is no document in this packet that prints the enacted 2026-27 base student allocation in dollars, the enacted statewide RLE dollar total, or the 67-district count in the Department\'s own words. The Senate workpapers (4.1) show the as-introduced version.
- A primary text of the Florida Tax Credit Scholarship credits against specific taxes (ss. 211.0251, 212.1831, 220.1875, 561.1211, 624.51055): not retrieved.
- Ch. 2023-245 and ch. 2026-233 themselves (the session laws behind the 2023 and 2026 amendments to s. 1011.62): not retrieved; their effect is taken from the Online Sunshine history lines and Notes (2.7).
- The program cost factors and the base student allocation dollar figure: the statute leaves them to the General Appropriations Act (2.3). The Senate workpapers (4.1) hold the cost factors on page 14 ("Program Cost Factors (Weights)"); I did not extract that page into this packet.
- Dade County Classroom Teachers Ass'n v. Legislature, 269 So. 2d 684 (Fla. 1972), cited in the Chiles and 2019 opinions on appropriations and separation of powers: seen only as a citation, not fetched. Also seen only as citations, not fetched: other Florida Supreme Court cases the 2019 opinion cites.
- The text of the 2002 class size initiative petitions and ballot summaries: not retrieved (the constitution\'s History line is the only primary statement of the date).
- Any local or federal revenue share for Florida: not looked up, per instruction.
- Florida Senate/House bill analyses of HB 1 (2023): a request to https://www.flsenate.gov/Session/Bill/2023/1/Analyses/h0001z.EDR.PDF returned an HTML page of 34,392 bytes that I did not read; not used.

---

## Conflicts and discrepancies

- C1. Citizens for Strong Schools (2019), vote. The opinion\'s vote lines read: "CANADY, C.J., and LAWSON, J., and EDWARD C. LaROSE, Associate Justice, concur." and "LABARGA, J., concurs in result only." and "POLSTON, J., recused." (quoted in 5.3). Secondary descriptions found by search call it a 4-3 decision or a plurality opinion. The packet quotes only the vote lines.
- C2. Per-student increase, 2026-27. The Senate Appropriations summary (4.2): "FEFP increase in Total Funds per Student served by a district is $150.31, a 1.64 percent increase (from $9,187.36 to $9,337.67)". The Department deck (4.3): "Per student funding of $9,337.67, an increase of $145.18 per FTE" against a 2025-26 fourth calculation of $9,192.49. The 2026-27 figure agrees ($9,337.67); the comparison base differs (a different calculation of 2025-26). The as-introduced Senate workpaper (4.1) gives $9,338.34 against $9,187.36.
- C3. Base student allocation and RLE millage, 2026-27. The as-introduced Senate workpaper (4.1) prints 5,422.60 and 3.092. The enacted figures (4.2, 4.3) are "$85" more than the prior year and 3.057. The packet has no document that prints the enacted dollar base student allocation (the prior-year figure in 4.1 is 5,372.60, so $85 more would be 5,457.60, but I derived that and no fetched document states it; do not use it without confirming).
- C4. Names. The statute (2.7) calls subsection (19) the "educational enrollment stabilization program". The Senate workpaper (4.1) prints "Declining Enrollment Supplement" and, in a later line of the prior-year column, "Educational Enrollment Stabilization Program"; the Department deck says "Revisions to the Education Enrollment Stabilization Program". The workpaper also has a "Scholarship Funding Allocation" line that has no matching subsection in the 2026 s. 1011.62 text.
- C5. Discretionary millage. The statute does not state it (2.10). The Senate workpaper (4.1) shows 0.748 ("Discretionary Millage Total Millage 0.748"). A text search of the Department deck (4.3), the Senate summary (4.2) and the conference report (4.4) finds no "0.748", so the only fetched source for that figure is the as-introduced workpaper.
- C6. State share. Shanker (7.1): 31.2 percent of all school revenue from state sources (FY 2023, Census basis). Workpaper (4.1): "Percent State Funds 53.15%" of FEFP plus class size funds (2026-27 as introduced). Different bases and years; both are quoted so the page does not blend them.
- C7. Statute year. The user asked for the 2025 statutes or the newest. Online Sunshine serves the 2026 compilation, which shows amendments (ch. 2026-233) that expire July 1, 2027. The 2025 flsenate.gov copy differs in at least paragraph (4)(a)1.b (the RLE cap percent; 2.4a). Which year to cite is a page decision.
- C8. Candidate case Escambia (1977) is not a funding case (5.8), and the candidate "Glasser" is spelled "Glosser" in the Chiles text (5.1) and "Glasser" in the CAP caption.
- C9. HB 1 funding formula wording. Ch. 2023-16 (2.13) as enacted says the scholarship equals the basic-program FEFP funds plus "a per-full-time equivalent share of funds for all categorical programs, except ... exceptional student education guaranteed allocation." The 2026 text of s. 1002.394(12)(a)1 (2.11) says "plus a per-full-time equivalent share of funds for the categorical programs established in s. 1011.62(5), (7)(a), and (16)". The statute was amended after 2023 (the history for s. 1002.394 was not quoted); the later changes are not identified here.
- C10. The 1996 staff report (7.2) and the 1999 statute (3.2) describe a "Discretionary Local Effort" ("leeway millage") and "District Cost Differentials"; the 2026 statute uses "nonvoted current operating discretionary millage" (2.10) and "comparable wage factor" (2.3). The packet does not contain a source saying the old and new names are the same items.

---

## 8. Added 2026-12-18 after owner review (follow-up research)

Compiled: 2026-12-18 (all URLs accessed 2026-12-18). Method as in the retrieval note at the top of this packet: every block quote below was copied by script from a downloaded copy of the source. Three further handling notes for this section:

- Online Sunshine and flsenate.gov pages were converted from HTML to text; a label such as "(a)(1)a." that the page puts on its own line is joined to the paragraph that follows it. Nothing else is changed.
- PDFs (enrolled joint resolution, staff analyses, conference report, REC document) were read with the macOS PDFKit text layer. Hard line breaks inside a paragraph are replaced by one space (so a word hyphenated at a line end, such as "non-" "homestead", prints with a space after the hyphen), and page headers, footers and the margin line numbers are dropped. The text layer of a Laws of Florida chapter PDF (ch. 2023-245, ch. 2026-233) also drops many spaces between words (it prints "HouseBillNo.5003-E"); those quotes are given exactly as extracted, so run-together words are the PDF text layer's, not mine.
- A bill PDF prints deletions as strike-through and additions as underline, and the text layer cannot show which is which. Where a quote shows old and new words side by side (for example "85 90 percent"), it is because of that. In those places I name which one the other sources show as current.
- Sites that blocked plain requests were not worked around: dos.elections.myflorida.com, results.elections.myflorida.com, dos.fl.gov and floridaelectionwatch.gov (Florida Department of State and Division of Elections) all answered with an HTTP 403 "Just a moment..." bot check, and floridaphoenix.com answered 403. None of them is used. See 8.Z.

### Question 8: the 2026 amendment to Fla. Const. art. VII (C.S. for H.J.R. 1-F, 2026 Special Session F)

Summary of what the primary sources below establish (no page text; for the page author's orientation only): the joint resolution amends art. VII, ss. 4, 6 and 9 and adds a new Article XII section; it was passed by both houses on June 2, 2026, filed with the Secretary of State on June 16, 2026, and placed on the November 3, 2026 general election ballot; the Constitution page shows it as "adopted 2026" and effective January 1, 2027. On school taxes the text of the amendment itself is explicit: the $25,000 homestead exemption for school district levies is kept, the new larger exemptions and the 5 percent assessment-growth cap are written for "all levies other than school district levies", and s. 9(b) (the ten-mill school limit) is not changed. No document I found contains a hold-harmless or replacement payment for school districts, and none says required local effort or the FEFP is changed by it. The vote count and certification are NOT in a fetched primary source (8.Z).

#### 8.1 Fla. Const. art. VII, ss. 4, 6, 9 and art. XII, s. 43, current text with 2026 amendment

- Type: constitution
- Issuing body: Florida Legislature (Online Sunshine)
- Date: Current text as displayed 2026-12-18 (page header shows "December 18, 2026"); History lines show "Am. C.S. for H.J.R. 1-F, 2026; adopted 2026"
- URL: http://www.leg.state.fl.us/statutes/index.cfm?Mode=Constitution&Submenu=3&Tab=statutes (accessed 2026-12-18; the page redirects with HTTP 302 and `curl -L` was needed)
- Pinpoint: art. VII, s. 9(a)(1), (a)(2), (b) and History; art. VII, s. 6(a)(1)a., (a)(1)b., (a)(4)a.1.-2.; art. VII, s. 4(g) and (h); art. XII, s. 43 and History
- Note: This is the same page as packet 1.3, which left (a)(2) unquoted. The amendment concerns ss. 4, 6 and 9 of art. VII. Only s. 9 is the "local taxes" section; ss. 4 (assessments) and 6 (homestead exemptions) are quoted because they are where the school-levy carve-outs are written. Section 9(b) (the ten-mill school limit) is quoted in full and its text is unchanged from packet 1.3.

**Art. VII, s. 9(a)(1), (a)(2), (b), and History**

> (a)(1) Counties, school districts, and municipalities shall, and special districts may, be authorized by law to levy ad valorem taxes and may be authorized by general law to levy other taxes, for their respective purposes, except ad valorem taxes on intangible personal property and taxes prohibited by this constitution.
>
> (2) Ad valorem taxes levied by counties and municipalities shall be used only to:
>
> a. Provide for public safety, including law enforcement, fire service, and emergency medical service;
>
> b. Provide funding for education and public schools;
>
> c. Finance or refinance infrastructure, including expenditures on road and bridge construction and maintenance and stormwater control;
>
> d. Finance or refinance natural resource projects, including flood control measures;
>
> e. Issue local bonds for uses consistent with this paragraph and to make debt service payments for existing obligations;
>
> f. Meet obligations for retirement benefits of local government employees; or
>
> g. Fund the operations and administration of county officers and commissioners established under Article VIII and municipalities, and the expenditures approved by such county officers or county or municipal governing bodies, except those expenditures prohibited by general law.
>
> (b) Ad valorem taxes, exclusive of taxes levied for the payment of bonds and taxes levied for periods not longer than two years when authorized by vote of the electors who are the owners of freeholds therein not wholly exempt from taxation, shall not be levied in excess of the following millages upon the assessed value of real estate and tangible personal property: for all county purposes, ten mills; for all municipal purposes, ten mills; for all school purposes, ten mills; for water management purposes for the northwest portion of the state lying west of the line between ranges two and three east, 0.05 mill; for water management purposes for the remaining portions of the state, 1.0 mill; and for all other special districts a millage authorized by law approved by vote of the electors who are owners of freeholds therein not wholly exempt from taxation. A county furnishing municipal services may, to the extent authorized by law, levy additional taxes within the limits fixed for municipal purposes.
>
> History.—Am. S.J.R. 1061, 1975; adopted 1976; Am. C.S. for H.J.R. 1-F, 2026; adopted 2026.

**Art. VII, s. 6(a)(1)a. (school and non-school homestead exemption), (a)(1)b. (school levy part), (a)(4)a.**

> (a)(1)a. Every person who has the legal or equitable title to real estate and maintains thereon the permanent residence of the owner, or another legally or naturally dependent upon the owner, shall be exempt from taxation thereon, except assessments for special benefits, as follows:
>
> 1. For school district levies, up to the assessed valuation of twenty-five thousand dollars; and
>
> 2. For all levies other than school district levies,
>
> I. Beginning on January 1, 2027, up to the assessed valuation of one hundred and fifty thousand dollars.
>
> II. Beginning on January 1, 2028, up to the assessed valuation of two hundred and fifty thousand dollars.

> b. Every person who, on or after January 1, 2027, has the legal or equitable title to real estate and maintains thereon the permanent residence of the owner, or another legally or naturally dependent upon the owner, who had not maintained a permanent residence in this state as of December 31, 2026, shall be exempt from taxation thereon, except assessments for special benefits, as follows:
>
> 1. For school district levies, up to the assessed valuation of twenty-five thousand dollars; and
>
> 2. For all levies other than school district levies, up to the assessed valuation of fifty thousand dollars. Unless otherwise revised under sub-subparagraph (4)a.2., beginning with the fifth year of exemption under this subparagraph, such person shall be exempt up to the amount of assessed valuation provided by sub-sub-subparagraph a.2.II., as adjusted pursuant to subparagraph (2)a. The legislature shall, by general law, prescribe uniform procedures to administer this subparagraph.

> (4)a.1. The legislature shall, by general law, prescribe a uniform procedure for counties and municipalities, for their respective levies, to increase the amount of assessed valuation exempt from taxation under paragraph (1), up to all remaining assessed valuation.
>
> 2. Beginning on or after January 1, 2030, a county or municipality, by two-thirds vote of the membership of the governing body, may determine that a reduction of the five-year requirement provided under sub-subparagraph (1)b.2. is warranted for a critical local need.

**Art. VII, s. 4(g) and (h) (assessment-growth limits for non-homestead real property; opening words and (1))**

> (g) For all levies other than school district levies, assessments of residential real property, as defined by general law, which contains nine units or fewer and which is not subject to the assessment limitations set forth in subsections (a) through (d) shall change only as provided in this subsection.
>
> (1) Assessments subject to this subsection shall be changed annually on the date of assessment provided by law; but those changes in assessments shall not exceed the following percentages of the assessment for the prior year:
>
> a. Before January 1, 2027, ten percent (10%).
>
> b. Beginning January 1, 2027, five percent (5%).

> (h) For all levies other than school district levies, assessments of real property that is not subject to the assessment limitations set forth in subsections (a) through (d) and (g) shall change only as provided in this subsection.
>
> (1) Assessments subject to this subsection shall be changed annually on the date of assessment provided by law; but those changes in assessments shall not exceed the following percentages of the assessment for the prior year:
>
> a. Before January 1, 2027, ten percent (10%).
>
> b. Beginning January 1, 2027, five percent (5%).

**Art. XII, s. 43 (new section), with History**

> Limitation on the assessment of real property, homestead property exemptions, and local government revenue.
>
> This section and the amendments to Sections 4 and 6 of Article VII, relating to a limitation on the assessed value of real property, an increase to the homestead property tax exemption, and the creation of a new homestead exemption beginning January 1, 2027, and the amendment to Section 9 of Article VII, relating to the uses of certain revenues by counties and municipalities, shall take effect January 1, 2027.
>
> Added, C.S. for H.J.R. 1-F, 2026; adopted 2026.

#### 8.2 Enrolled C.S. for H.J.R. 1-F (2026 Special Session F), "Save our Homes from Excessive Property Taxes": title, resolving clause, Article XII schedule, ballot statement as passed by the Legislature

- Type: bill (joint resolution), enrolled version
- Issuing body: Florida House of Representatives (hosted on flsenate.gov)
- Date: Passed House June 2, 2026 (75-26) and Senate June 2, 2026 (30-9); signed by officers and filed with the Secretary of State June 16, 2026 (bill history, 8.3)
- URL: https://www.flsenate.gov/Session/Bill/2026F/1F/BillText/er/PDF (accessed 2026-12-18; 20 pages)
- Pinpoint: title page; resolving clause (p. 1); Article XII schedule and ballot statement (pp. 19-20); s. 9 (p. 17-18)
- Note: The ballot statement quoted below is what the Legislature wrote. Reporting (8.8, secondary) says a Leon County circuit judge held the title and summary defective in early August 2026 (WTXL: "late Monday"; a CBS12 page I fetched but did not quote puts the order 10 days before August 13) and that the Attorney General then redrafted them; the packet has no primary document for the redraft, so the text that voters actually saw is not established here. The joint resolution is not subject to the Governor's veto (House analysis, 8.4). The text of ss. 4 and 6 in this PDF is not quoted because the text layer merges struck and added words; use 8.1 for the current text of those sections. Section 9(a)(2) as printed in the PDF matches 8.1.

**Title (p. 1)**

> A joint resolution proposing amendments to Sections 4, 6, and 9 of Article VII and the creation of a new section in Article XII of the State Constitution to revise the limitation on annual assessment increases for specified real property, to increase the homestead exemption, to provide a limitation on the use of ad valorem taxes levied by counties and municipalities, and to provide an effective date.

**Resolving clause (p. 1)**

> That the following amendments to Sections 4, 6, and 9 of Article VII of the State Constitution and the creation of a new section in Article XII are agreed to and shall be submitted to the electors of this state for approval or rejection at the next general election or at an earlier special election specifically authorized by law for that purpose:

**Article XII schedule and ballot statement (pp. 19-20)**

> Limitation on the assessment of real property, homestead property exemptions, and local government revenue.—This section and the amendments to Sections 4 and 6 of Article VII, relating to a limitation on the assessed value of real property, an increase to the homestead property tax exemption, and the creation of a new homestead exemption beginning January 1, 2027, and the amendment to Section 9 of Article VII, relating to the uses of certain revenues by counties and municipalities, shall take effect January 1, 2027.
>
> BE IT FURTHER RESOLVED that the following statement be placed on the ballot: CONSTITUTIONAL AMENDMENT ARTICLE VII, SECTIONS 4, 6, AND 9 ARTICLE XII SAVE OUR HOMES FROM EXCESSIVE PROPERTY TAXES.-This amendment benefits Florida taxpayers by: Exempting homestead properties from taxation. Exempts the first $250,000 of a homestead's value from taxation for all levies other than school district levies and requires, through general law, a schedule for full elimination. Ensuring funding for core services. Requires local governments to use remaining property taxes solely for core public needs including public safety, education and schools, infrastructure, and natural resources. Protecting small businesses. Limits future property tax assessments on businesses. Ensuring fairness for Florida residents. Requires any person who establishes Florida residency after January 1, 2027, to maintain Florida residency for five years prior to receiving the increased homestead exemption. If approved, the amendment would take effect on January 1, 2027.

#### 8.3 flsenate.gov bill page, CS/HJR 1-F (2026F): history, votes, linked bills

- Type: bill (legislative bill page)
- Issuing body: Florida Senate (Online bill information system)
- Date: page as of 2026-12-18; Last Action 6/16/2026
- URL: https://www.flsenate.gov/Session/Bill/2026F/1F (accessed 2026-12-18)
- Pinpoint: bill summary line; Bill History; Related Bills
- Note: The Senate's own CS/SJR 2-F was substituted by the House joint resolution and laid on the table. The page says the amendment "would take effect on January 1, 2027" "If approved". The bill page itself does not carry the election result.

> CS/HJR 1-F: Save our Homes from Excessive Property Taxes
>
> Proposes amendments to State Constitution to revise limitation on annual assessment increases for specified real property, to increase homestead exemption, to provide limitation on use of ad valorem taxes levied by counties & municipalities, & to provide an effective date.
>
> Effective Date: If approved, the amendment would take effect on January 1, 2027.
>
> Last Action: 6/16/2026 - Signed by Officers and filed with Secretary of State

Floor votes on 6/2/2026 (House, then Senate), as the bill history prints them:

> • CS passed; YEAS 75, NAYS 26
>
> • CS passed; YEAS 30 NAYS 9 -SJ 15

Related bills table, row for the Senate companion:

> S 2F (c1) Save our Homes from Excessive Property Taxes Avila Identical

Senate Appropriations Committee bill summary of CS/HJR 1-F (Senate staff; the page says it "does not represent the opinion of any Senator, Senate Officer, or Senate Office"), URL https://www.flsenate.gov/Committees/BillSummaries/2026F/html/1 (accessed 2026-12-18):

> CS/HJR 1-F provides property tax relief to owners of real property in Florida and prescribes the uses of ad valorem tax revenues levied by counties and municipalities.
>
> The joint resolution will be considered by the electorate at the 2026 general election and, if approved by 60 percent of the electors voting on the measure, the joint resolution will take effect on January 1, 2027.
>
> Vote: Senate 30-9; House 75-26

#### 8.4 House of Representatives Final Bill Analysis, CS/HJR 1F (legislative staff analysis)

- Type: legislative staff analysis (House Ways & Means / State Affairs staff; file name h0001z.SAC)
- Issuing body: Florida House of Representatives, nonpartisan committee staff ("does not constitute an official statement of legislative intent")
- Date: 6/16/2026
- URL: https://www.flsenate.gov/Session/Bill/2026F/1F/Analyses/h0001z.SAC.PDF (accessed 2026-12-18)
- Pinpoint: p. 1 (Summary, Fiscal impact), p. 2 (Effect of the Bill, continued), p. 3 (Homestead Exemptions), p. 5 (non-homestead assessments)
- Note: This is the only staff analysis of the enrolled joint resolution. Two internal inconsistencies with the enrolled text (8.2) are flagged in 8.Y (C8-1, C8-2). Its fiscal figures are for "non-school" revenue only; it gives no school-revenue estimate.

> The joint resolution proposes amendments to the Florida Constitution to:  Provide a new homestead exemption for non-school taxes only for the first $150,000 of assessed value of homestead properties in 2027, and the first $250,000 of assessed value in 2028 and thereafter.  Create a five-year homestead exemption on the first $50,000 of assessed value of homestead properties ($25,000 for school levies, $50,000 for non-school levies) for owners who are not permanent Florida residents as of December 31, 2026, and allow such property owners to receive the same homestead exemption as permanent Florida residents after five years.  Require the Legislature to prescribe a uniform procedure for certain local governments to increase the amount of assessed value exempt from taxes.  Reduce the non-homestead property assessment increase limitation from 10 percent to 5 percent per year.  Limit the use of ad valorem revenue by counties and municipalities to specific purposes. Subject to voter approval, the proposed amendments will take effect on January 1, 2027.

> If the constitutional amendment proposed by the joint resolution is approved by the voters, it is estimated that the cash impacts on local non-school property tax revenues would be -$4.95 billion in Fiscal Year (FY) 2027-28 (with the $150,000 exemption in place) and -$8.78 billion in FY 2028-29 (with the $250,000 exemption in place). The recurring impact in all years is estimated to be -$11.86 billion on local non-school property tax revenues, which represents the cash impact in FY 3031-32.

Second set of bullets in the analysis ("EFFECT OF THE BILL"), the two bullets referred to in C8-1 and C8-2:

>  Create a five-year homestead exemption on the first $50,000 of assessed value of homestead properties for property owners who are not permanent residents of Florida as of December 31, 2026. The first $25,000 of the exemption applies to non-school levies, and full $50,000 exemption applies to non-school levies. The non-school exemption is indexed to inflation beginning in 2028. After five years of Florida residency, the homestead owner would receive the full homestead exemption available to Florida residents.
>
>  Require the Legislature, by general law, to prescribe a uniform procedure for counties, municipalities, and school districts to increase the amount of assessed value exempt from taxes.

>  Lower the existing limitation on the annual increase in assessments of 10 percent each year for non- homestead property (non-homestead residential and nonresidential) to 5 percent. These changes apply to ad valorem taxes levied by counties, municipalities, and special districts, but do not apply to school districts.
>
> Subject to approval by 60 percent of the voters during the 2026 general election, the amendments proposed in the joint resolution will take effect on January 1, 2027. The joint resolution is not subject to the Governor’s veto powers.
>
> Every person having legal and equitable title to real estate and who maintains a permanent residence on the real estate (homestead property) is eligible for an exemption on the first $25,000 of assessed value of the property that is applicable to all ad valorem tax levies, including levies by school districts.11 An additional $25,000 exemption applies to the assessed value of homestead property between $50,000 and $75,000.12 This exemption is adjusted annually for inflation13 and does not apply to ad valorem taxes levied by school districts.
>
> For non-homestead property, for purposes of all levies other than school district levies, the property is reassessed each January 1, but cannot increase by more than 10 percent over the prior year’s assessed value.27 Property is generally reassessed at just value on January 1 following a change of ownership,28 and changes, additions, or improvements are also generally assessed at just value on January 1 following the change.29 The assessed value of non-homestead property is not limited by the 10 percent cap for purposes of school levies.

#### 8.5 Senate Appropriations Committee Bill Analysis and Fiscal Impact Statement, CS/SJR 2-F (legislative staff analysis; companion joint resolution, not the enrolled version)

- Type: legislative staff analysis (Senate professional staff, Committee on Appropriations)
- Issuing body: Florida Senate
- Date: June 1, 2026
- URL: https://www.flsenate.gov/Session/Bill/2026F/2F/Analyses/2026s00002F.ap.PDF (accessed 2026-12-18)
- Pinpoint: Section I (Summary); Section V (Fiscal Impact Statement); Section IX.A (Statement of Changes)
- Note: This analysis is of the Senate companion as it stood on June 1, 2026, not of the joint resolution that passed. The Senate substituted the House version (8.3). One difference matters to schools: this version let a "school district" shorten the five-year new-resident requirement, which the enrolled text (8.1, art. VII s. 6(a)(4)a.2.) gives only to a "county or municipality" (C8-1). The sentences about school levies are consistent with the enrolled text.

> Levies for school districts will remain subject to the current $25,000 exemption.
>
> Beginning on or after January 1, 2030, the bill allows a county, municipality, or school district to determine, by a two-thirds vote of the membership of the governing body, if a reduction to the five-year requirement is warranted for a critical local need.
>
> If passed, the proposed amendment is expected to significantly reduce local government revenues for non-school levies.
>
> The committee substitute removes provisions related to a requirement on the Legislature to create a trust fund for the purpose of providing grants to assist in the implementation of the amendment. The committee substitute also restores the $25,000 current law exemption for school levies; the provisions of the joint resolution for increased homestead exemption apply only to non-school levies. Finally, the committee substitute

#### 8.6 Revenue Estimating Conference (Office of Economic and Demographic Research), "Homestead Exemption Increases; Assessment Increase Limitation 10% to 5%," CS/HJR 1F, results of July 10, 2026

- Type: agency document (legislative revenue estimating conference results; the Conference is staffed by the Legislature's Office of Economic and Demographic Research)
- Issuing body: Revenue Estimating Conference, Florida Legislature
- Date: Conference reviewed June 12, 2026 and July 10, 2026; the July 10 estimate supersedes the June 12 one
- URL: http://edr.state.fl.us/Content/conferences/revenueimpact/archives/2026F/_pdf/impact0710.pdf (accessed 2026-12-18); the superseded 6/12 estimate is at .../2026F/_pdf/impact0612.pdf; the index is http://edr.state.fl.us/Content/conferences/revenueimpact/index.cfm
- Pinpoint: Section 1 (Narrative a. and b.); the "School / Non-School / Total Local/Other" statewide table (document page 685)
- Note: This is the closest thing in the packet to an official statement on revenue effects for school districts: the statewide table has a "School" column and it is 0.0 in every year shown. The July table's text layer does not print its unit; the superseded June 12 estimate prints the same kind of table with the unit "M" ($(11,861.2 M)), and the House analysis (8.4) gives "-$11.86 billion", so the July figures read as millions of dollars (my reading; C8-3). The Conference also notes that the joint resolution's exemption and assessment provisions are "self-executing".

**Narrative (Section 1)**

> b. Proposed Change: Section 4 of Article VII of the Florida Constitution is amended to provide a 5 percent maximum growth rate on non-school assessed value for non-homestead, non-agricultural parcels, a reduction from the current 10 percent maximum.
>
> Section 6 of Article VII of the Florida Constitution is amended to apply the first homestead exemption only to school assessed value, to remove the existing second homestead exemption, and to replace the second homestead exemption with the following:
>
> • For individuals who maintained a permanent residence in Florida as of December 31, 2026, the second homestead exemption (applicable only to non-school taxes) becomes $150,000 in 2027 and $250,000 in 2028. Beginning in 2029, the $250,000 is adjusted annually by CPI. • For individuals who did not maintain a permanent residence in Florida as of December 31, 2026, the second homestead exemption (applicable only to non-school taxes) becomes $50,000 in 2027. Beginning in 2028, the $50,000 is adjusted annually by CPI. These individuals receive the adjusted $50,000 exemption for four years, and in the fifth year, receive the larger adjusted $250,000 exemption.
>
> The amendment to this section further requires the Legislature to prescribe a uniform procedure for counties and municipalities to increase the second homestead exemption amount such that all homesteads are fully exempt from county and municipal levies. No timeline or limit is provided. Counties and municipalities are also allowed, by a two-thirds vote of the governing body, to shorten the five-year requirement for individuals who did not maintain a permanent residence in Florida as of December 31, 2026, if the reduction in county or municipality revenue resulting from the higher exemption is “warranted for a critical local need.” Special districts are permitted, by voter referendum, to adjust the second homestead exemption to be larger, up to all remaining homestead value.

**Statewide table (document page 685; header row and the five fiscal-year rows as extracted)**

> School Non-School Total Local/Other
> Cash Recurring Cash Recurring Cash Recurring
> 2026-27 0.0 0.0 0.0 (11,834.7) 0.0 (11,834.7)
> 2027-28 0.0 0.0 (4,929.5) (11,834.7) (4,929.5) (11,834.7)
> 2028-29 0.0 0.0 (8,714.5) (11,834.7) (8,714.5) (11,834.7)
> 2029-30 0.0 0.0 (9,647.9) (11,834.7) (9,647.9) (11,834.7)
> 2030-31 0.0 0.0 (10,710.2) (11,834.7) (10,710.2) (11,834.7)

Conference wording in the same document (Section 5 and the Note under the table):

> Section 5: Consensus Estimate (07/10/2026) The Conference adopted a zero/negative indeterminate impact since this is a joint resolution proposing an amendment to be submitted to the voters.
>
> Note: If the constitutional amendment does not pass, the impact is zero. If approved, because the provisions of the amendment related to the new homestead exemption and non-homestead assessment increase limitation are self-executing, the Conference adopted the following impact (with the 6th year cash impact being the recurring impact):

The superseded June 12, 2026 estimate (https://edr.state.fl.us/Content/conferences/revenueimpact/archives/2026F/_pdf/impact0612.pdf; accessed 2026-12-18; marked "SUPERSEDED ON 7/10/2026" in the Conference results table, http://edr.state.fl.us/Content/conferences/revenueimpact/archives/2026F/2026FSession%20Conference%20Table.pdf) does print a unit, which is how I read the July table as millions:

> Cash Recurring Cash Recurring Cash Recurring
> 2026-27 $0 $(11,861.2 M)
> 2027-28 $(4,957.0 M) $(11,861.2 M)
> 2028-29 $(8,775.8 M) $(11,861.2 M)
> 2029-30 $(9,700.2 M) $(11,861.2 M)
> 2030-31 $(10,751.5 M) $(11,861.2 M)

#### 8.7 Implementing general law from Special Session F: CS/SB 4-F, ch. 2026-240, Laws of Florida ("Property Tax Administration")

- Type: public act (session law) and bill
- Issuing body: Florida Legislature (Laws of Florida; flsenate.gov bill page and enrolled text)
- Date: Passed Senate 6/2/2026 (30-8) and House 6/2/2026 (75-27); approved by the Governor June 24, 2026; chapter number assigned 7/1/2026
- URL: https://laws.flrules.org/2026/240 (PDF, accessed 2026-12-18); https://www.flsenate.gov/Session/Bill/2026F/4F (bill page) and https://www.flsenate.gov/Session/Bill/2026F/4F/BillText/er/PDF (enrolled text), accessed 2026-12-18
- Pinpoint: title; s. 2 (amending s. 200.065(5)(a)); s. 7 (ballot summary word limit, election date); s. 9 (effective date)
- Note: This is the only general law enacted in Special Session F that the bill pages relate to the amendment (House companion CS/HB 3-F was "Substituted CS/SB 4-F"; the Senate SJR 2-F and the House HB 3-F bill pages are the two linked bills). Its text amends ss. 200.001, 200.065 and 200.068 and reenacts ss. 218.12, 218.125 and 218.136, which are millage and fiscally-constrained-county offset provisions for counties, municipalities and special districts. A text search of the enrolled act for "school", "education" and "1011" finds nothing, so it does not touch school district levies, required local effort or the FEFP. Section 7 fixes the election date as November 3, 2026. No implementing law prescribing the uniform procedure that art. VII s. 6(a)(4)a.1. requires was found in Special Session F. The only Special Session F bills I found are CS/HJR 1-F, CS/SJR 2-F, CS/HB 3-F and CS/SB 4-F (flsenate.gov 2026F bill list and the Related Bills tables).

> An act relating to property tax administration; amending s. 200.001, F.S.; revising the definitions of the terms “maximum total county ad valorem taxes levied” and “maximum total municipal ad valorem taxes levied” to conform to changes made by the act; amending s. 200.065, F.S.; revising limitations on the maximum millage rate that may be levied by certain units of government; amending s. 200.068, F.S.; conforming a provision to changes made by the act; reenacting ss. 218.12(2), 218.125(2), and 218.136(2), F.S., relating to appropriations to offset reductions in ad valorem tax revenue in fiscally constrained counties, offsets for tax loss associated with certain constitutional amendments affecting fiscally constrained counties, and offsets for ad valorem revenue loss affecting fiscally constrained counties, respectively, to incorporate the amendments made to s. 200.065, F.S., in references thereto; authorizing the ballot summary of a specified proposed amendment or revision of the State Constitution to exceed a specified word limit; providing for construction of the act in pari materia with laws enacted during the 2026 Regular Session and 2026 Special Session E of the Legislature; providing an effective date.

> Section 7. Notwithstanding s. 101.161(3)(a), Florida Statutes, a ballot summary may exceed 75 words for a joint resolution proposing an amendment or a revision to ss. 4, 6, and 9, Article VII of the State Constitution which is to be submitted to the electors at the general election to be held on November 3, 2026.
>
> Section 9. This act shall take effect upon becoming a law.

Bill page header (Effective Date and Last Action):

> Effective Date: 6/24/2026
>
> Last Action: 7/1/2026 - Chapter No. 2026-240

House Final Bill Analysis of the companion CS/HB 3F:

> The bill was approved by the Governor on June 24, 2026, ch. 2026-240, L.O.F., and became effective on that date. (Section 9)

(The last quote is from the House Final Bill Analysis of the companion CS/HB 3F, dated 7/14/2026, https://www.flsenate.gov/Session/Bill/2026F/3F/Analyses/h0003z1.SAC.PDF, legislative staff analysis, accessed 2026-12-18. The Senate staff analysis of CS/SB 4-F, dated June 1, 2026, https://www.flsenate.gov/Session/Bill/2026F/4F/Analyses/2026s00004F.ap.PDF, mentions school districts only in background text on the constitutional ten-mill school limit.)

#### 8.8 Secondary sources: court ruling on the ballot title, the redrafted ballot title, and the reported result (all secondary; the primary documents for each could not be reached)

- Type: secondary (news and law-firm/accounting-firm/trade-group web pages). None of these is an official source. Each is cited only for what it reports; none of its statements should be written as fact on the page without a primary source.
- Not fetched: the circuit court order itself (reported as Save Our Voters from Misleading Ballot Language et al. v. Cord Byrd et al., No. 2026 CA 1254, per one search summary I did not open) and the Attorney General's redrafted title and summary. I did not find either on a site that answered plain requests.
- Accessed 2026-12-18.

**WTXL (ABC 27, Tallahassee), "Amendment 3 survives court fight but its ballot pitch does not" (news; Scripps),** https://www.wtxl.com/news/capitol-news/floridas-property-tax-amendment-pitch-must-be-rewritten-judge-rules

> Leon County Circuit Judge David Frank ruled late Monday that Amendment 3’s title and summary are biased, misleading and, in several places, factually inaccurate. He blocked the current wording and ordered Attorney General James Uthmeier to rewrite it.
>
> The ruling does not remove Amendment 3 from the ballot or decide whether the proposed property-tax changes are good policy. It changes what voters will read before making that decision.

**News Service of Florida via WGCU, "Uthmeier rewrites ballot summary of property tax cut amendment," Aug. 14, 2026 (news),** https://www.wgcu.org/government-politics/2026-08-14/uthmeier-rewrites-property-tax-cut-ballot-summary-amendment-3

> For example, the initial title was “Save Our Homes From Excessive Property Taxes,” and the new version is “Increased Homestead Exemption, Lower Cap on Increases in Non-Homestead Property Assessments.”
>
> The measure would increase the $50,000 property tax exemption for homestead properties to $150,000 in 2027 and to $250,000 in 2028, but the portion of the property bill that goes to K-12 public schools would be exempt from the exemption.

**Kaufman Rossin (accounting firm blog), "Florida voters approved Amendment 3: What happens next for property owners" (secondary; reports unofficial results),** https://kaufmanrossin.com/blog/florida-amendment-3/

> Based on unofficial results, Florida voters approved Amendment 3 tonight with about 62% of the vote, above the 60% required. The amendment takes effect January 1, 2027.
>
> No. The homestead exemption for school taxes stays at $25,000. Non-homestead property would continue to pay school taxes on full market value, because the assessment cap does not apply to school levies.
>
> Amendment 3 is a proposed change to the Florida Constitution that would alter how residential and commercial property is taxed. The Florida Legislature passed it as CS/HJR 1F during a June 2026 special session and it will appear on the November 3, 2026 general election ballot under the title “Increased Homestead Exemption; Lower Cap on Increases in Non-Homestead Property Assessments.” Like any amendment to the Florida Constitution, it needs approval from at least 60% of voters. If approved, it will take effect January 1, 2027.

**Florida Chamber of Commerce amendment page (advocacy/trade group; secondary),** https://www.flchamber.com/amendment3

> Florida voters approved Amendment 3 in the November 3 General Election with approximately 62 percent of the vote, according to unofficial results. That exceeds the 60 percent required to amend the Florida Constitution. The amendment takes effect January 1, 2027.
>
> Does the amendment affect school taxes? No. The increased exemption applies to non-school taxes. A $25,000 homestead exemption continues to apply to school taxes.

Note on the Chamber page: it also says "The Legislature must also prescribe a schedule to eliminate remaining non-school homestead property taxes." The enrolled text (8.1) says only that the Legislature shall prescribe "a uniform procedure for counties and municipalities, for their respective levies, to increase the amount of assessed valuation exempt from taxation ... up to all remaining assessed valuation." The two do not match (C8-4); use the constitutional text.

**Troutman Pepper Locke (law-firm client alert; secondary),** https://www.troutman.com/insights/floridas-amendment-3-passes-what-it-means-for-local-governments-bond-issuers-and-investors/

> On November 3, 2026, Florida voters approved Amendment 3, which increases the homestead exemption for non-school levies from up to $50,000 (as adjusted for inflation) to up to $150,000 in 2027 and up to $250,000 in 2028, with inflation adjustments beginning in 2029.
>
> Amendment 3 increases the homestead exemption for non-school levies from up to $50,000 (as adjusted for inflation) to up to $150,000 in 2027 and up to $250,000 in 2028, with inflation adjustments beginning in 2029. Because the increase applies only to non-school levies, the school district exemption (up to $25,000) does not change. Local governments also have the option to increase the amount of assessed valuation exempt from taxation beyond these statewide levels. To implement this option, Amendment 3 requires the Legislature to prescribe, by general law, a uniform procedure for local governments to increase the exemption amounts up to all remaining assessed valuation. Special districts may do the same for their respective levies upon approval by referendum by the electors of the district.


### Question 6: is the "comparable wage factor" the renamed "district cost differential"?

Short answer from the sources below: yes, in so many words. The title of ch. 2023-245, Laws of Florida (House Bill 5101, 2023) says it is "renaming the 'district cost differential' as the 'comparable wage factor'", and the House and Senate staff analyses and the conference report each say the bill renames or replaces one with the other. The formula in s. 1011.62(2) (three-year Florida Price Level Index average, times 0.008, plus 0.200) is word for word the same in the 2022 and 2023 statute texts apart from the name. The bill also changed how the factor is applied (it is used only when greater than 1.000, and the same limit extends to categorical funds that use it). The 2023 act did not change the stated formula arithmetic.

#### 8.9 Ch. 2023-245, Laws of Florida (HB 5101, 2023, "Education"): title, enacted s. 1011.62(1)(s) and (2), approval

- Type: public act (session law)
- Issuing body: Florida Legislature (Laws of Florida, via laws.flrules.org)
- Date: Approved by the Governor and filed with the Secretary of State June 15, 2023; effective July 1, 2023 (s. 54)
- URL: https://laws.flrules.org/2023/245 (PDF, accessed 2026-12-18)
- Pinpoint: title (p. 3); s. 1011.62(1)(s) and (2) as amended (pp. 43-44); approval line (p. 71)
- Note: Text layer drops spaces (see handling notes above). The PDF prints deleted words and added words together, so in the (2) heading "COMPARABLEWAGEFACTORDISTRICT COSTDIFFERENTIALS" the words "DISTRICT COSTDIFFERENTIALS" are the struck-through old heading and "COMPARABLE WAGE FACTOR" is the underlined new one; in the formula "comparablewagefactordistrictcostdifferential" is the same pair run together. That reading is confirmed by the 2023 statute compilation (8.10), which prints only the new words. The title statement is the act's own, in the Legislature's words.

> CHAPTER2023-245 HouseBillNo.5101
>
> allocation; renaming the “district cost differential” as the “comparable wagefactor”;revisingthecalculationofsuchfactor;creatingthestate-

> 3. Thecomparablewagefactordistrictcostdifferential,multipliedby

> (2) DETERMINATIONOFCOMPARABLEWAGEFACTORDISTRICT COSTDIFFERENTIALS.— (a) The Commissioner of Education shall annually compute for each districtthecurrentyear’scomparablewagefactordistrictcostdifferential. Thecomparablewagefactordistrictcostdifferentialshallbecalculatedby addingeachdistrict’spricelevelindexaspublishedintheFloridaPrice LevelIndexforthemostrecent3yearsanddividingtheresultingsumby3. Theresultforeachdistrictshallbemultipliedby0.008andtotheresulting productshallbeadded0.200;thesumthusobtainedshallbethecomparable wagefactorcostdifferentialforthatdistrictforthatyear. (b) Thecomparablewagefactorforeachschooldistrictisusedinthe calculationofthebasicamountforcurrentoperationpursuanttosubsection (1)ifthecomparablewagefactorisgreaterthan1.000. (c) Thelimitationauthorizedinparagraph(b)appliestoanycategorical funding provided in the Florida Education Finance Program that has a calculationmethodologythatincludesthecomparablewagefactor.

> ApprovedbytheGovernorJune15,2023. FiledinOfficeSecretaryofStateJune15,2023.

Bill page, https://www.flsenate.gov/Session/Bill/2023/5101 (accessed 2026-12-18), linking the bill to the chapter:

> HB 5101: Education
>
> Last Action: 6/16/2023 - Chapter No. 2023-245 ; companion bill(s) passed, see CS/CS/CS/CS/HB 1 (Ch. 2023-16 ), CS/CS/HB 633 (Ch. 2023-104 ), CS/HB 1035 (Ch. 2023-38 ), CS/CS/SB 240 (Ch. 2023-81 )

#### 8.10 s. 1011.62, F.S., 2022 and 2023 compilations (flsenate.gov): the old and new text of subsection (2) side by side

- Type: statute (official code compilations hosted by the Florida Senate)
- Issuing body: Florida Legislature (flsenate.gov)
- Date: 2022 Florida Statutes and 2023 Florida Statutes
- URL: https://www.flsenate.gov/Laws/Statutes/2022/1011.62 and https://www.flsenate.gov/Laws/Statutes/2023/1011.62 (both accessed 2026-12-18)
- Pinpoint: s. 1011.62(1)(s) (basic amount for current operation), (2)(a)-(c), History
- Note: I fetched the s. 1011.62 page for 2002, 2003-2010, 2012, 2014, 2016, 2018, 2020, 2022, 2023, 2024 and 2025 from flsenate.gov and searched each for the two phrases. Every year from 2002 through 2022 contains "district cost differential" (6 to 10 hits) and none contains "comparable wage"; 2023, 2024 and 2025 contain "comparable wage" (9 hits) and none contains "cost differential". The 1999 text of the predecessor s. 236.081 is in packet 3.2. The 2023 History line ends "s. 41, ch. 2023-245", the act in 8.9.

**2022 Florida Statutes**

> The basic amount for current operation to be included in the Florida Education Finance Program for kindergarten through grade 12 for each district shall be the product of the following:
>
> 1. The full-time equivalent student membership in each program, multiplied by 2. The cost factor for each program, adjusted for the maximum as provided by paragraph (c), multiplied by 3. The district cost differential, multiplied by 4. The base student allocation.

> (2) DETERMINATION OF DISTRICT COST DIFFERENTIALS.
>
> The Commissioner of Education shall annually compute for each district the current year’s district cost differential. The district cost differential shall be calculated by adding each district’s price level index as published in the Florida Price Level Index for the most recent 3 years and dividing the resulting sum by 3. The result for each district shall be multiplied by 0.008 and to the resulting product shall be added 0.200; the sum thus obtained shall be the cost differential for that district for that year.

**2023 Florida Statutes**

> 1. The full-time equivalent student membership in each program, multiplied by 2. The cost factor for each program, adjusted for the maximum as provided by paragraph (c), multiplied by 3. The comparable wage factor, multiplied by 4. The small district factor, and multiplied by 5. The base student allocation.

> (2) DETERMINATION OF COMPARABLE WAGE FACTOR.
>
> (a) The Commissioner of Education shall annually compute for each district the current year’s comparable wage factor. The comparable wage factor shall be calculated by adding each district’s price level index as published in the Florida Price Level Index for the most recent 3 years and dividing the resulting sum by 3. The result for each district shall be multiplied by 0.008 and to the resulting product shall be added 0.200; the sum thus obtained shall be the comparable wage factor for that district for that year.
>
> (b) The comparable wage factor for each school district is used in the calculation of the basic amount for current operation pursuant to subsection (1) if the comparable wage factor is greater than 1.000.
>
> (c) The limitation authorized in paragraph (b) applies to any categorical funding provided in the Florida Education Finance Program that has a calculation methodology that includes the comparable wage factor.

#### 8.11 Staff analyses and conference report on HB 5101 (2023) that say the factor was renamed (legislative staff documents)

- Type: legislative staff analyses (House Staff Final Bill Analysis; Senate Appropriations Committee staff analysis) and a conference committee report
- Issuing body: Florida House of Representatives (PreK-12 Appropriations Subcommittee staff); Florida Senate (Appropriations Committee professional staff); Conference Committee on HB 5101
- Date: House final analysis 6/16/2023; Senate analysis April 24, 2023 (revised 4/27/23); conference report May 02, 2023
- URL: https://www.flsenate.gov/Session/Bill/2023/5101/Analyses/h5101z1.PKA.PDF ; https://www.flsenate.gov/Session/Bill/2023/5101/Analyses/2023h05101.ap.PDF ; https://www.flsenate.gov/Session/Bill/2023/5101/Analyses/H5101%20Conference%20Report%2069.PDF (all accessed 2026-12-18)
- Pinpoint: House analysis p. 1 (Summary Analysis) and Effect of the Bill; Senate analysis summary and Effect of the Bill; conference report summary of Section 15 and p. 11 summary
- Note: These say what the bill does, not what the Legislature intended (the House analysis says so on its face for its own kind). They are consistent with the act's title (8.9).

**House Staff Final Bill Analysis, HB 5101 (6/16/2023)**

>  Renames the district cost differential (DCD) the comparable wage factor (CWF) and authorizes its application in calculating the base FEFP funding only when a school district’s CWF is greater than 1.000.
>
> The commissioner is required to annually compute the DCD for each school district.16 The DCD is used to increase or decrease each school district’s base FEFP funding to reflect the relative cost of hiring comparably qualified school personnel across Florida’s school districts. To calculate the DCD, the Florida Price Level Index is used which is a comparable wage index. The calculation is based on wage data for hundreds of occupations across Florida’s 67 counties collected by the Florida Department of Economic Opportunity’s Bureau of Labor Market Statistics as part of the U.S. Bureau of Labor Statistics’ Occupational Employment Statistics survey.17
>
> The bill modernizes the FEFP and aligns it with the state’s school choice policy. Specifically, the bill renames the DCD as the comparable wage factor (CWF) and modifies its application by authorizing the use of the CWF in the calculation of the base FEFP funding only when a school district’s CWF is greater than 1.000. The bill also authorizes the application of the modified adjustment to any categorical provided in the FEFP that has a calculation methodology that includes the CWF.

**Senate Appropriations analysis, HB 5101 (April 24, 2023; revised 4/27/23)**

>  Renames the district cost differential (DCD) to the comparable wage factor (CWF) and modifies its application by authorizing the use of the CWF in the calculation of the base FEFP funding only when a school district’s CWF is greater than 1.000.
>
> The bill renames the DCD as the comparable wage factor (CWF) and modifies its application by authorizing the use of the CWF in the calculation of the base FEFP funding only when a school district’s CWF is greater than 1.000. The bill also authorizes the application of the modified adjustment to any categorical provided in the FEFP that has a calculation methodology that includes the CWF.

**Conference Committee report, HB 5101 (May 02, 2023)**

> Section 15 amends s. 1002.37, F.S., to include conforming provisions to changes made by the act that replaces the district cost differential with the comparable wage factor, and changes the funding formula for the Florida Virtual School based on modifications made to s. 1011.62, F.S.
>
>  Rename the district cost differential as the comparable wage factor (CWF) and modifies its application by authorizing the use of the CWF in the calculation of the base FEFP funding only when a school district’s CWF is greater than 1.000. The act also authorizes the application of the modified adjustment to any categorical provided in the FEFP that has a calculation methodology that includes the CWF.


### Question 9: is HB 5003E (2026 Special Session E) ch. 2026-233, Laws of Florida, and did it amend s. 1011.62(4)(a) to 85 percent?

Short answer: yes to both, from primary sources. The chapter PDF itself is headed "CHAPTER 2026-233, House Bill No. 5003-E, An act implementing the 2026-2027 General Appropriations Act"; the Laws of Florida index and the flsenate.gov bill page each tie HB 5003-E to ch. 2026-233; and s. 4 of ch. 2026-233 amends s. 1011.62(4)(a), with the "85" replacing "90" in the required-local-effort cap, until July 1, 2027 (s. 5).

#### 8.12 Ch. 2026-233, Laws of Florida (House Bill No. 5003-E): heading, title, s. 4 (amends s. 1011.62(4)(a)), s. 5 (expiration), approval

- Type: public act (session law)
- Issuing body: Florida Legislature (Laws of Florida, via laws.flrules.org)
- Date: Approved by the Governor and filed with the Secretary of State June 29, 2026; effective July 1, 2026 (s. 159)
- URL: https://laws.flrules.org/2026/233 (PDF, accessed 2026-12-18; 102 pages)
- Pinpoint: p. 1 (heading and title); p. 10-11 s. 4, s. 1011.62(4)(a)1.b.; p. 14 s. 5; p. 102 s. 159 and approval line
- Note: Text layer drops spaces (see handling notes). In s. 1011.62(4)(a)1.b. the PDF prints "85 90" because "85" is the underlined addition and "90" the struck-through deletion; the 2026 compilation (8.15) shows 85 and the 2025 compilation shows 90, which confirms the direction. Section 5 says the (4)(a) change expires July 1, 2027 and the text reverts to the text in existence on June 30, 2026.

> CHAPTER2026-233 HouseBillNo.5003-E
>
> Anactimplementingthe2026-2027GeneralAppropriationsAct;providing
>
> amending s. 1011.62, F.S.; revising specified FloridaEducationFinanceProgramcalculations;revisingthepurposeof theEducationalEnrollmentStabilizationProgram;providingcalculations

> Section4. InordertoimplementSpecificAppropriations5and88ofthe 2026-2027 General Appropriations Act, paragraph (a) of subsection (4), paragraph (b) of subsection (6), paragraph (b) of subsection (16), and subsection(19)ofsection1011.62,FloridaStatutes,areamendedtoread:
>
> (4) COMPUTATION OF DISTRICT REQUIRED LOCAL EFFORT.—
>
> b. TheGeneralAppropriationsActshalldirectthecomputationofthe statewideadjustedaggregateamountforrequiredlocaleffortforallschool districtscollectivelyfromadvaloremtaxestoensurethatnoschooldistrict’s revenue from required local effort millage will produce more than 85 90 percentofthedistrict’stotalFloridaEducationFinanceProgramcalculation as calculated and adopted by the Legislature, and the adjustment of the requiredlocaleffortmillagerateofeachdistrictthatproducesmorethan85 90percentofitstotalFloridaEducationFinanceProgramentitlementtoa level that will produce only 85 90 percent of its total Florida Education FinanceProgramentitlementintheJulycalculation.

> Section5. Theamendmentstos.1011.62(4)(a),(6)(b),(16)(b)and(19), FloridaStatutes,madebythisactexpireJuly1,2027,andthetextofthose paragraphsandsubsection,asapplicable,shallreverttothatinexistenceon June30,2026,exceptthatanyamendmentstosuchtextenactedotherthan bythisactshallbepreservedandcontinuetooperatetotheextentthatsuch amendments are not dependent upon the portions of text which expire pursuanttothissection.

> Section 159. Except as otherwise expressly provided in this act and exceptforthissection,whichshalltakeeffectuponthisactbecomingalaw, thisactshalltakeeffectJuly1,2026,or,ifthisactfailstobecomealawuntil afterthatdate,itshalltakeeffectuponbecomingalawandshalloperate retroactivelytoJuly1,2026.
>
> ApprovedbytheGovernorJune29,2026. FiledinOfficeSecretaryofStateJune29,2026.

#### 8.13 Laws of Florida, 2026 index (laws.flrules.org): the row that ties ch. 2026-233 to H 5003-E

- Type: public act index (official publication of Laws of Florida)
- Issuing body: Florida Legislature / Florida Senate (laws.flrules.org)
- Date: page as of 2026-12-18
- URL: https://laws.flrules.org/2026 (accessed 2026-12-18)
- Pinpoint: table rows for Ch_2026-232.pdf and Ch_2026-233.pdf; the table's columns are file name, file size, title, bill number
- Note: The table's cell order in the page source is file, size, title, bill number; the quote below lists the cells in that order.

> Ch_2026-232.pdf | 2 MB | General Appropriations Act | H 5001-E
>
> Ch_2026-233.pdf | 494 KB | Implementing the 2026-2027 General Appropriations Act | H 5003-E

#### 8.14 flsenate.gov bill page, HB 5003-E (2026E): chapter number

- Type: bill (legislative bill page)
- Issuing body: Florida Senate (online bill information system)
- Date: page as of 2026-12-18
- URL: https://www.flsenate.gov/Session/Bill/2026E/5003E (accessed 2026-12-18)
- Pinpoint: header summary; Bill History
- Note: The same page also records HB 5001E as ch. 2026-232 (the General Appropriations Act itself). The conference report in packet 4.4 is on this bill.

> HB 5003-E: Implementing the 2026-2027 General Appropriations Act
>
> Last Action: 7/1/2026 - Chapter No. 2026-233 ; Companion bill(s) passed, see HB 5001 E (Ch. 2026-232 )

Bill History rows for the approval and chapter number:

> 6/29/2026 • Approved by Governor
>
> 7/1/2026 • Chapter No. 2026-233 ; Companion bill(s) passed, see HB 5001 E (Ch. 2026-232 )

#### 8.15 s. 1011.62(4)(a)1.b., F.S., in the 2025 and 2026 compilations: 90 percent then 85 percent, with the History line and Notes

- Type: statute (official code compilations)
- Issuing body: Florida Legislature (Online Sunshine for 2026; flsenate.gov for 2025)
- Date: 2026 Florida Statutes; 2025 Florida Statutes
- URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1011/Sections/1011.62.html (2026) ; https://www.flsenate.gov/Laws/Statutes/2025/1011.62 (2025) (both accessed 2026-12-18)
- Pinpoint: s. 1011.62(4)(a)1.b.; 2026 History line (end) and Notes A-B
- Note: Repeats the parts of packet 2.4, 2.4a and 2.7 needed for this question, so the link from the chapter to the statute text is in one place. The 2026 Notes quote ch. 2026-233 s. 4 and s. 5 in the Legislature's words.

2026 Florida Statutes (Online Sunshine):

> The General Appropriations Act shall direct the computation of the statewide adjusted aggregate amount for required local effort for all school districts collectively from ad valorem taxes to ensure that no school district’s revenue from required local effort millage will produce more than 85 percent of the district’s total Florida Education Finance Program calculation as calculated and adopted by the Legislature, and the adjustment of the required local effort millage rate of each district that produces more than 85 percent of its total Florida Education Finance Program entitlement to a level that will produce only 85 percent of its total Florida Education Finance Program entitlement in the July calculation.

2025 Florida Statutes (flsenate.gov):

> The General Appropriations Act shall direct the computation of the statewide adjusted aggregate amount for required local effort for all school districts collectively from ad valorem taxes to ensure that no school district’s revenue from required local effort millage will produce more than 90 percent of the district’s total Florida Education Finance Program calculation as calculated and adopted by the Legislature, and the adjustment of the required local effort millage rate of each district that produces more than 90 percent of its total Florida Education Finance Program entitlement to a level that will produce only 90 percent of its total Florida Education Finance Program entitlement in the July calculation.

> A. Section 4, ch. 2026-233, amended paragraphs (4)(a), (6)(b), and (16)(b) and subsection (19) “[i]n order to implement Specific Appropriations 5 and 88 of the 2026-2027 General Appropriations Act.”
>
> B. Section 5, ch. 2026-233, provides that “[t]he amendments to s. 1011.62(4)(a), (6)(b), (16)(b) and (19), Florida Statutes, made by this act expire July 1, 2027, and the text of those paragraphs and subsection, as applicable, shall revert to that in existence on June 30, 2026, except that any amendments to such text enacted other than by this act shall be preserved and continue to operate to the extent that such amendments are not dependent upon the portions of text which expire pursuant to this section.” Effective July 1, 2027, paragraphs (4)(a), (6)(b), and (16)(b) and subsection (19), as amended by s. 5, ch. 2026-233, will read:


#### 8.Y Conflicts and discrepancies found in section 8

- C8-1. Who may shorten the five-year new-resident wait, and who gets a uniform procedure. The Senate Appropriations analysis of CS/SJR 2-F (8.5) says "the bill allows a county, municipality, or school district to determine, by a two-thirds vote". The enrolled joint resolution (8.1, art. VII s. 6(a)(4)a.2.) says "a county or municipality". The House final analysis (8.4) says in its Effect of the Bill bullets that the Legislature must prescribe a uniform procedure "for counties, municipalities, and school districts"; the enrolled text (8.1, s. 6(a)(4)a.1.) says "for counties and municipalities". Use the enrolled text: school districts are not given either power.
- C8-2. The House final analysis (8.4), Effect of the Bill, reads "The first $25,000 of the exemption applies to non-school levies, and full $50,000 exemption applies to non-school levies." The enrolled text (8.1, s. 6(a)(1)b.1.-2.) gives school levies $25,000 and non-school levies $50,000 for those who were not Florida permanent residents on December 31, 2026. The analysis sentence is garbled; the enrolled text controls.
- C8-3. Recurring revenue effect. House analysis (8.4): "-$11.86 billion" (matches the June 12 REC estimate, $(11,861.2 M), which was superseded July 10). REC July 10, 2026 (8.6): recurring (11,834.7) in a table whose text layer does not print the unit (millions, by comparison with the June 12 document); secondary sources (Troutman, 8.8) say "approximately $11.83 billion". The 6/12 estimate is marked SUPERSEDED on the REC conference table. Both are "non-school" figures.
- C8-4. Elimination schedule. The Legislature's ballot statement (8.2) says the amendment "requires, through general law, a schedule for full elimination." The enrolled text (8.1, s. 6(a)(4)a.1.) says only "a uniform procedure for counties and municipalities, for their respective levies, to increase the amount of assessed valuation exempt ... up to all remaining assessed valuation." The Florida Chamber page (8.8) repeats the schedule wording. The news reports on the circuit court ruling (8.8) say the judge found the "full elimination" wording inaccurate. The ballot summary the voters saw was reportedly redrafted (8.8); the redraft is not in the packet.
- C8-5. Election result. The Constitution page (8.1) shows "adopted 2026". Kaufman Rossin and the Florida Chamber (8.8, both secondary) report "about 62%" / "approximately 62 percent" "based on unofficial results" for the November 3, 2026 election. An earlier search summary also mentioned "certified November 17" and figures of "61.98" and "61.99" percent; I did not open the pages those came from, and the Division of Elections pages that would settle it are blocked, so no vote figure other than "about 62 percent, unofficial, secondary" can be quoted. The page should not give a vote count.
- C8-6. Name of the measure. The joint resolution is titled "Save our Homes from Excessive Property Taxes" (8.2, 8.3). Secondary sources (8.8) call it "Amendment 3", and say the Attorney General's redraft is titled "Increased Homestead Exemption; Lower Cap on Increases in Non-Homestead Property Assessments". The Constitution page (8.1) identifies it only by "C.S. for H.J.R. 1-F, 2026". No primary source in the packet gives the amendment number.
- C8-7. HB 5101 bill page date. The flsenate.gov HB 5101 page says "Last Action: 6/16/2023 - Chapter No. 2023-245" (8.9); the chapter itself says approved and filed June 15, 2023. This is the date the chapter number was recorded versus the date of approval, not a substantive conflict.
- C8-8. 90 percent / 85 percent. Packet 2.4a (flsenate 2025 text) and 8.15 show 90 percent in s. 1011.62(4)(a)1.b.; the 2026 compilation and ch. 2026-233 s. 4 show 85 percent until July 1, 2027, when the text reverts to the June 30, 2026 text (8.12, s. 5), i.e. 90 percent. Which year's statute the page cites decides which number it prints (see C7).

#### 8.Z Not found in section 8

- Official vote totals and certification for the November 3, 2026 amendment vote, and the Division of Elections ballot title, summary and amendment number: dos.elections.myflorida.com, results.elections.myflorida.com, dos.fl.gov and floridaelectionwatch.gov all returned a bot-check page (HTTP 403, "Just a moment...") to plain requests; I did not work around it. No Division of Elections page is used.
- The August 3, 2026 circuit court order on the ballot title and summary, and the Attorney General's redrafted title and summary: not found on a site that answered plain requests (floridaphoenix.com returned 403; the other coverage is secondary, 8.8). Whether the redraft was approved by the court and used on the ballot is therefore reported only by secondary sources.
- Any statute or session law that replaces school revenue lost through the amendment, or any hold-harmless for school districts: none found in the joint resolution (8.2), the only implementing act (8.7), the staff analyses (8.4, 8.5) or the REC document (8.6). The REC School column is 0.0, which says the amendment has no estimated school revenue effect; it is not a statement that a hold-harmless exists.
- A statute or Department of Revenue rule applying the amendment (the uniform procedure under art. VII s. 6(a)(4)a.1.): none found in Special Session F. Not searched for in later sessions. floridarevenue.com returned no page on this amendment in a search; I did not find one to fetch.
- The chapter 2026-233 and 2023-245 PDFs have a space-dropping text layer; I did not try another extraction method to recover the spaces. The quotes are exact to the extracted text.
- Q6: no Laws of Florida text for the earlier years of the "district cost differential" beyond the compilations (8.10) and the 1999 predecessor (packet 3.2). The Online Sunshine History for s. 1011.62 does not by itself say which act introduced the new name; the act is identified from the 2023 statute compilation History ("s. 41, ch. 2023-245") and the act's own title (8.9).

#### 8.U Notes in earlier sections that this section updates (earlier text left unchanged)

- 1.3 Note ("The page does not say what the 2026 amendment does to the school millage"): 8.1-8.7 now do. Paragraph (b) is unchanged; the amendment's new text is explicit about school levies.
- 2.3 Note and C10 (no fetched document says the comparable wage factor is the same item as the district cost differential): resolved by 8.9 to 8.11.
- 4.4 Note (does not establish that HB 5003E is ch. 2026-233): resolved by 8.12 to 8.14.
- Not in the questions asked: the "Discretionary Local Effort"/"leeway millage" name in C10 versus "nonvoted current operating discretionary millage" remains unresolved.


## 9. Added 2026-12-18: enacted 2026-27 figures and the 1973 intent section (main session)

Quotes below were copied by script from the downloaded files (PDFKit text layer, line breaks as extracted). These sources replace the as-introduced workpapers (4.1) for every figure on the page.

### 9.1 Ch. 2026-232, Laws of Florida (HB 5001-E), General Appropriations Act for 2026-27

- Type: public act (session law; primary)
- Date: Approved by the Governor June 29, 2026
- URL: https://laws.flrules.org/2026/232 (accessed 2026-12-18)
- Pinpoint: Specific Appropriations 5, 88 and 89; PDF pp. 3, 25-26
- Note: vetoed language is printed struck through. The rendered images of PDF pp. 25-26 were viewed, and no FEFP line is struck. The act has no "Scholarship Funding Allocation".

> Funds in Specific Appropriations 5 and 88 shall be allocated using a
> base student allocation of $5,457.60 for the FEFP.
> From the funds in Specific Appropriations 5 and 88, $201,388,752 is
> provided for school districts and charter schools to provide salary
> increases to full-time classroom teachers and certified prekindergarten
> teachers funded in the Florida Education Finance Program with at least
> ten years of full-time teaching experience in a Florida public school.
> The amount of such an increase may not exceed $3,000. If a school
> district has any funds remaining after providing the salary increases,
> the school district must use these funds to provide salary increases to
> instructional personnel or for increased costs related to personnel
> compensation and provide a report to the department by January 1, 2027,
> on the expenditure of such funds. Each school district and charter
> school shall use 1.06 percent of its base FEFP funding amount as
> provided in HB 5001E.
> From the funds in Specific Appropriations 5 and 88, 7.14 percent, or
> $1,356,524,235, of the base Florida Education Finance Program funding is
> provided to maintain prior year salary increases provided to classroom
> teachers and other instructional personnel through the Classroom Teacher
> and Other Instructional Personnel Salary Increase pursuant to section
> 1011.62, Florida Statutes.
> Funds in Specific Appropriations 5 and 88 are provided for the
> supplemental allocation for juvenile justice education programs
> allocated pursuant to section 1011.62, Florida Statutes. The allocation
> factor shall be $919.69.
> The comparable wage factor (CWF) for each school district shall be
> calculated and applied to the Florida Education Finance Program pursuant
> to section 1011.62, Florida Statutes.
> The additional value of the full-time equivalent (FTE) student
> membership for the small district factor pursuant to section 1011.62,
> Florida Statutes, is 1.0373.
> Total Required Local Effort for Fiscal Year 2026-2027 shall be
> $11,127,838,800. The total amount shall include adjustments made for the
> calculation pursuant to section 1011.62, Florida Statutes.
> The maximum nonvoted discretionary millage which may be levied pursuant
> to the provisions of section 1011.71(1), Florida Statutes, by district
> school boards in Fiscal Year 2026-2027 shall be 0.748 mills. This
> millage shall be used to calculate the discretionary millage compression
> supplement pursuant to section 1011.62, Florida Statutes. To be eligible
> for the supplement, a district must levy the maximum.
> Funds in Specific Appropriations 5 and 88 are provided for the
> State-Funded Discretionary Contribution pursuant to section 1011.62,
> Florida Statutes.
> Funds in Specific Appropriations 5 and 88 are based upon program
> cost factors for Fiscal Year 2026-2027 as follows:
> 1. Basic Programs
> A. K-3 Basic................................................1.107
> B. 4-8 Basic................................................1.000
> C. 9-12 Basic...............................................0.965
> 2. Programs for Exceptional Students
> 24
> CODING: Language stricken has been vetoed by the Governor
> [[PAGE 26]]
> Ch. 2026-232 LAWS OF FLORIDA Ch. 2026-232
> SECTION 2 - EDUCATION (ALL OTHER FUNDS)
> A. Support Level 4..........................................3.515
> B. Support Level 5..........................................5.906
> 3. English for Speakers of Other Languages ....................1.161
> 4. Programs for Grades 9-12 Career Education...................1.090
> Funds in Specific Appropriations 5 and 88 are provided for the
> Exceptional Student Education (ESE) Guaranteed Allocation pursuant to
> section 1011.62, Florida Statutes. The ESE Guaranteed Allocation funds
> are provided in addition to the funds for each eligible exceptional
> student in the per full-time equivalent (FTE) student calculation.
> School districts that provided educational services in Fiscal Year
> 2025-2026 for exceptional students who are residents of other school
> districts shall not discontinue providing such services without the
> prior approval of the Department of Education. The ESE Guaranteed
> Allocation factor is $2,164.20.
> The additional value of the full-time equivalent (FTE) student
> membership for small school district exceptional student education
> pursuant to section 1011.62, Florida Statutes, is 43.35 per weighted
> FTE.
> Funds in Specific Appropriations 5 and 88, $290,000,000 is provided
> for Safe Schools activities and shall be allocated as follows: $250,000
> shall be distributed to each district, and the remaining balance shall
> be allocated pursuant to section 1011.62, Florida Statutes.
> Funds in Specific Appropriations 5 and 88 are provided for the
> Educational Enrichment Allocation pursuant to section 1011.62, Florida
> Statutes.
> From the funds in Specific Appropriations 5 and 88, $570,872,976 is
> provided for Student Transportation pursuant to section 1011.68, Florida
> Statutes.

### 9.2 Florida Legislature, "Public School Funding: The Florida Education Finance Program (FEFP), Fiscal Year 2026-2027, Conference Report for House Bill 5001E," May 26, 2026

- Type: legislative document (primary); incorporated by reference by ch. 2026-233, s. 2, which names the document and its May 26, 2026 date
- URL: https://flsenate.gov/PublishedContent/Session/2026E/Conference/11/RelatedDocument/Florida%20Education%20Finance%20Program%20(FEFP)%205-26-26_1749.pdf (accessed 2026-12-18)
- Pinpoint: document pp. 1 and 15 (PDF pp. 4 and 18)
- Note: the eleven "FEFP DETAIL" lines, excluding the salary line that is "Included in Base FEFP Funding", sum to the printed total of 23,526,279,601.

> FLORIDA EDUCATION FINANCE PROGRAM
> 2026-27 FEFP HB 5001E CALCULATION
> STATEWIDE SUMMARY
> COMPARISON TO 2025-26 THIRD CALCULATION
> 2025-26 2026-27
> FEFP FEFP
> Third HB 5001E Percentage
> Calculation Calculation Difference Difference
> MAJOR FEFP FORMULA COMPONENTS
> Unweighted FTE 3,188,446.61 3,215,929.85 27,483.24 0.86%
> District Unweighted FTE 2,755,865.61 2,722,530.60 (33,335.01) -1.21%
> Family Empowerment Scholarship Unweighted FTE 432,581.00 493,399.25 60,818.25 14.06%
> Weighted FTE 3,415,442.46 3,437,143.92 21,701.46 0.64%
> District Weighted FTE 2,946,925.25 2,902,052.59 (44,872.66) -1.52%
> Family Empowerment Scholarship Weighted FTE 468,517.21 535,091.33 66,574.12 14.21%
> School Taxable Value 3,827,738,074,700 3,971,866,011,512 144,127,936,812 3.77%
> Required Local Effort Millage 3.092 3.057 (0.035) -1.13%
> Discretionary Millage 0.748 0.748 0.000 0.00%
> Total Millage 3.840 3.805 (0.035) -0.91%
> Base Student Allocation 5,372.60 5,457.60 85.00 1.58%
> FEFP DETAIL
> WFTE x BSA x CWF x Small District Factor (Base FEFP Funding) 18,585,125,437 18,998,938,797 413,813,360 2.23%
> Classroom Teacher and Other Instructional Personnel Salary Increase
> (Included in Base FEFP Funding) 1,356,579,107 1,557,912,987 201,333,880 14.84%
> 0.748 Mills Discretionary Compression 468,729,396 478,852,598 10,123,202 2.16%
> Academic Acceleration Options Supplement 596,771,896 596,771,896 0 0.00%
> DJJ Supplemental Allocation 2,590,153 2,510,360 (79,793) -3.08%
> Educational Enrichment Allocation 837,369,104 844,407,663 7,038,559 0.84%
> ESE Guaranteed Allocation 1,399,805,712 1,494,121,811 94,316,099 6.74%
> Federally Connected Student Supplement 17,173,097 17,277,641 104,544 0.61%
> Mental Health Assistance Allocation 180,000,000 180,000,000 0 0.00%
> Safe Schools Allocation 290,000,000 290,000,000 0 0.00%
> State-Funded Discretionary Contribution 49,430,597 52,525,859 3,095,262 6.26%
> Student Transportation 565,994,313 570,872,976 4,878,663 0.86%
> TOTAL FEFP 22,992,989,705 23,526,279,601 533,289,896 2.32%
> Less: Required Local Effort 10,909,379,489 11,127,838,800 218,459,311 2.00%
> GROSS STATE FEFP 12,083,610,216 12,398,440,801 314,830,585 2.61%
> Proration to Appropriation 0 0 0 0.00%
> Educational Enrollment Stabilization Program 6,809,059 0 (6,809,059) -100.00%
> NET STATE FEFP 12,090,419,275 12,398,440,801 308,021,526 2.55%
> STATE CATEGORICAL PROGRAMS
> Class Size Reduction Allocation 2,685,156,882 2,650,121,971 (35,034,911) -1.30%
> State-Funded Discretionary Supplement 859,833,303 1,000,785,453 140,952,150 16.39%
> TOTAL STATE CATEGORICAL FUNDING 3,544,990,185 3,650,907,424 105,917,239 2.99%
> TOTAL STATE FUNDING 15,635,409,460 16,049,348,225 413,938,765 2.65%
> LOCAL FUNDING
> Total Required Local Effort 10,909,379,489 11,127,838,800 218,459,311 2.00%
> Total Discretionary Taxes from 0.748 Mills 2,748,622,155 2,852,117,542 103,495,387 3.77%
> TOTAL LOCAL FUNDING 13,658,001,644 13,979,956,342 321,954,698 2.36%
> TOTAL FUNDING 29,293,411,104 30,029,304,567 735,893,463 2.51%
> State Funds per UFTE 4,903.77 4,990.58 86.81 1.77%
> Local Funds per UFTE 4,283.59 4,347.10 63.51 1.48%
> Total Funds per UFTE 9,187.36 9,337.67 150.31 1.64%
> State Funds as a Percent of Total 53.38% 53.45% 0.07% 0.13%
> Local Funds as a Percent of Total 46.62% 46.55% -0.07% -0.15%

Program cost factors (document p. 15):

> 1 Basic Programs
> Basic Education Grades K-3 101 1.107
> Basic Education Grades 4-8 102 1.000
> Basic Education Grades 9-12 103 0.965
> 2 Special Programs for At-Risk Students
> ESOL/Intensive English Grades K-12 130 1.161
> 3 Special Programs for Exceptional Students
> ESE Support Level IV 254 3.515
> ESE Support Level V 255 5.906
> 4 Special Programs for Career Education (9-12)
> Career Education Grades 9-12 300 1.090

### 9.3 Ch. 2002-387, Laws of Florida, s. 1058: repeal of former chapter 236

- Type: public act (primary)
- URL: https://laws.flrules.org/2002/387 (accessed 2026-12-18)

> Section 1058. Part I of chapter 243 and chapters 228, 229, 230, 231, 232,
> 233, 234, 235, 236, 237, 239, 240, 241, 242, 244, and 246, Florida Statutes
> (2001), are repealed, except that any exemption from public records or public
> meetings laws contained in such part or chapters that has been continued
> in effect by this act shall be considered to have been transferred effective
> January 7, 2003, rather than repealed.

- Note: s. 236.012 was in the repealed chapter. The flsenate.gov copies for 1999, 2000 and 2001 contain the "substantially equal" wording. A text search of the 2026 Online Sunshine chapters 1000 to 1013 (all fourteen, markup removed) finds no "substantially equal", "varying local economic" or "geographic differences".

### 9.4 What this resolves

- C3 (enacted base student allocation): $5,457.60 (9.1, 9.2). C5 (discretionary millage): 0.748 mill enacted (9.1, 9.2).
- "Scholarship Funding Allocation": in the as-introduced Senate workpapers only. The final calculation (9.2) has no such line; scholarship students stay in the base FEFP count (535,091.33 weighted FTE) and the State-Funded Discretionary Supplement is funded at 1,000,785,453.
- fldoe.org: not used. A search result showed an extract of the Department's Second Calculation (July 16, 2026) from a host that the project treats as blocked; it was not fetched, and nothing on the page relies on it.

---

## Added 2026-12-20: revenue shares (NCES)

### NCES, Revenues and Expenditures for Public Elementary and Secondary Education: FY 2024 (NCES 2026-008)

- Type: federal agency report (primary); provisional data
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-20
- Note: Thousands of dollars. Table 1 columns: total, local, state, federal revenues; then expenditures. Small digits after a figure are footnote marks.

**Fact:** PDF p. 11, table 1 — Florida revenues and expenditures

> Florida 47,832,386 24,493,313 16,459,364 6,879,709 46,810,336 39,411,002 5,655,348 1,743,986

**Fact:** PDF p. 17, table 4 — Florida students; current spending per student

> Florida 2,872,335 13,721

**Fact:** PDF pp. 13-14, table 2 — Total revenue per student, FY 2024: Florida $16,653; United States $21,065

### USAFacts, How are public schools in Florida funded? (secondary)

- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/florida/
- Accessed: 2026-12-20

**Fact:** Shares, 2023-24: state 34.4 percent, local 51.2 percent, federal 14.4 percent
