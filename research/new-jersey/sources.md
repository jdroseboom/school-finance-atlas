# New Jersey source packet

State: New Jersey (NJ)
Packet compiled: 2026-12-18 (all URLs accessed 2026-12-18)
Compiled by: source-researcher subagent. No page text is drafted here. Every block quote below was copied by script from a retrieved copy of the source, so wording matches that copy. Hard line breaks in the retrieved copies were joined into paragraphs. Where one block quote joins two or more separate passages, each passage is its own paragraph. Tables in PDFs and spreadsheets come out as run-on text (PDFs) or as pipe-separated cells (spreadsheets) in the order the extractor returned them.

## How these sources were retrieved (read before relying on the packet)

- No site blocked automated requests except Justia (law.justia.com), which answered a plain `curl` with HTTP 403 and a "Just a moment" challenge page. I did not work around it (no browser headers, no proxy); Justia is not used anywhere in this packet. All other fetches used plain `curl` with its default user agent and returned 200: pub.njleg.state.nj.us and pub.njleg.gov (session laws, bills), www.njleg.state.nj.us (constitution), www.nj.gov/education (NJDOE state aid, EAR, Taxpayers' Guide), pub.njleg.state.nj.us budget publications (OLS), static.case.law (Harvard Caselaw Access Project), dspace.njstatelib.org (NJ State Library), edlawcenter.org and schoolfinancedata.org.
- Statute text: the NJ Legislature publishes the session laws (chaptered bills), not a free current-code compilation I could reach. I did not obtain a current compiled text of N.J.S.A. 18A:7F-43 et seq. The statute quotes for the School Funding Reform Act are from P.L.2007, c.260 as enacted (approved January 13, 2008), then the later amending laws (P.L.2018, c.67; P.L.2010, c.44; P.L.2024, c.13; P.L.2025, c.234) and the language provisions in the FY2026 and FY2027 Appropriations Acts. The "C.18A:7F-..." codification numbers are the ones printed in the session law. Some section numbers or amounts in the 2008 text have since changed (see Conflicts C6). Recheck against the current code before publishing.
- Court opinions are the Harvard Caselaw Access Project (CAP) copies (static.case.law JSON), which are scans of the New Jersey Reports run through OCR. Some quotes carry small OCR slips (for example "Weintraeb" for Weintraub in Robinson I, "1D75" for 1975 in Robinson V, and stray hyphens). Where I saw a slip inside a quoted passage I say so in a Note. Check every case quote against the official report or the njcourts.gov copy before publication. Reporter cites and decision dates are copied from the CAP metadata or the opinion head matter in the fetched file. CAP puts footnotes at the end of the opinion text.
- PDFs were converted to text with the macOS PDFKit text layer. The 1975 session law (Laws of 1975, chapter 212) from the NJ State Library is a scanned volume whose text layer is OCR, so it carries artifacts (doubled apostrophes, split letters). Spreadsheets (.xlsx) were read directly from the cell XML; floating-point noise in stored numbers is cleaned in the quote and the raw stored value is given in a Note.
- HTML session laws (pub.njleg.state.nj.us) show amendments as the final text only; bold-bracket/underline markup is lost. In P.L.2018, c.67 the amended text of sections 6 and 7 is printed as the full new text of C.18A:7F-38 and C.18A:7F-58.
- Search-engine excerpts were used only to discover URLs. No quote below comes from a search excerpt; each was extracted from the downloaded file.
- Scratch copies are in /private/tmp/claude-501/s/690659251645/scratchpad/nj/.

---

## 1. Constitution

### 1.1 N.J. Const. art. VIII, sec. IV, para. 1 (the "thorough and efficient" clause)

- Type: constitution
- Issuing body: New Jersey Legislature (official text page)
- Date: 1947 Constitution; the page shows no amendment to Article VIII, Section IV, para. 1
- URL: https://www.njleg.state.nj.us/constitution (accessed 2026-12-18)
- Pinpoint: Article VIII, Section IV, paragraph 1 (Section IV paragraph 2 on the school fund follows on the same page)

> The Legislature shall provide for the maintenance and support of a thorough and efficient system of free public schools for the instruction of all the children in the State between the ages of five and eighteen years.

---

## 2. The funding formula in statute and in the annual budget law

Order: 2.1 the School Funding Reform Act as enacted; 2.2 to 2.4 later laws that amended it or changed related school finance rules; 2.5 and 2.6 the FY2026 and FY2027 Appropriations Acts, whose language provisions override parts of the formula for one year at a time.

### 2.1 P.L.2007, c.260, School Funding Reform Act of 2008 (SFRA), as enacted

- Type: public act (session law / chaptered bill; text as enacted, not the current compilation)
- Issuing body: New Jersey Legislature (A500 CC; Governor Corzine signed)
- Date: Approved January 13, 2008 ("This act shall take effect immediately and shall first apply to the 2008-2009 school year.")
- URL: https://pub.njleg.state.nj.us/Bills/2006/PL07/260_.HTM (accessed 2026-12-18)
- Pinpoint: Sections 1 to 18 (C.18A:7F-43 to C.18A:7F-60); the later sections amend other laws
- Note: This is the 2008 text. The 2008 dollar and rate figures (for example the $9,649 base) have since been replaced through the Educational Adequacy Reports and CPI indexing (see 6.2). Section 5 (state aid growth limit) was repealed by P.L.2018, c.67, section 8 (2.2). Section 16 (adjustment aid) was amended by P.L.2018, c.67, section 7 (2.2).

Title and approval:

> An Act providing for the maintenance and support of a thorough and efficient system of free public schools and revising parts of the statutory law.
>
> 85. This act shall take effect immediately and shall first apply to the 2008-2009 school year. Approved January 13, 2008.

Section 1, short title (C.18A:7F-43):

> 1. This act shall be known and may be cited as the “School Funding Reform Act of 2008.”

Section 2, findings (C.18A:7F-44), subsections a, d, f, g, h, i, q:

> a. The Constitution of the State of New Jersey states that the Legislature shall provide for the maintenance and support of a thorough and efficient system of free public schools for the instruction of all children in the State between the ages of five and eighteen years. (N.J. Const. art. VIII, sec. 4, par.1).
>
> d. Every child in New Jersey must have an opportunity for an education based on academic standards that satisfy constitutional requirements regardless of where the child resides, and public funds allocated to this purpose must be expended to support schools that are thorough and efficient in delivering those educational standards. In turn, school districts must be assured the financial support necessary to provide those constitutionally compelled educational standards. Any school funding formula should provide State aid for every school district based on the characteristics of the student population and up-to-date measures of the individual district’s ability to pay.
>
> f. The decisions in the Abbott cases have resulted in frequent litigation and a fragmented system of funding under which limited resources cannot be distributed equitably to all districts where at-risk children reside, instead dividing the districts sharply into Abbott and non-Abbott categories for funding purposes without regard to a district’s particular pupil characteristics and leading to needlessly adversarial relationships among school districts and between districts and the State.
>
> g. In the absence of a clear, unitary, enforceable statutory formula to govern appropriations for education, crucial funding decisions are made annually, in competition for limited State resources with other needs and requirements as part of the annual budget negotiation process, utilizing many different classes and categories of aid, leading to an uncertain, unpredictable, and untenable funding situation for the State and school districts alike.
>
> i. The formula established under this act is the product of a careful and deliberative process that first involved determining the educational inputs necessary to provide a high-quality education, including specifically addressing the supplemental needs of at-risk students and those with limited English proficiency (LEP), and a determination of the actual cost of providing those programs. The formula provides adequate funding that is realistically geared to the core curriculum content standards, thus linking those standards to the actual funding needed to deliver that content.
>
> q. The time has come for the State to resolve the question of the level of funding required to provide a thorough and efficient system of education for all New Jersey school children. The development and implementation of an equitable and adequate school funding formula will not only ensure that the State’s students have access to a constitutional education as defined by the core curriculum content standards, but also may help to reduce property taxes and assist communities in planning to meet their educational expenses. The development of a predictable, transparent school funding formula is essential for school districts to plan effectively and deliver the quality education that our citizens expect and our Constitution requires.

Section 3, definitions (C.18A:7F-45):

> “At-risk pupils” means those resident pupils from households with a household income at or below the most recent federal poverty guidelines available on October 15 of the prebudget year multiplied by 1.85;
>
> “Base per pupil amount” means the cost per elementary pupil of delivering the core curriculum content standards and extracurricular and cocurricular activities necessary for a thorough and efficient education;
>
> “Bilingual education pupil” means a resident pupil enrolled in a program of bilingual education or in an English as a second language program approved by the State Board of Education;
>
> “Combination pupil” means a resident pupil who is both an at-risk pupil and a bilingual education pupil;
>
> “District income” means the aggregate income of the residents of the taxing district or taxing districts, based upon data provided by the Division of Taxation in the New Jersey Department of the Treasury and contained on the New Jersey State Income Tax forms for the calendar year ending two years prior to the prebudget year. The commissioner may supplement data contained on the State Income Tax forms with data available from other State or federal agencies in order to better correlate the data to that collected on the federal census. With respect to regional districts and their constituent districts, however, the district income as described above shall be allocated among the regional and constituent districts in proportion to the number of pupils resident in each of them;
>
> “Equalized valuation” means the equalized valuation of the taxing district or taxing districts, as certified by the Director of the Division of Taxation on October 1, or subsequently revised by the tax court by January 15, of the prebudget year.
>
> “Geographic cost adjustment” means an adjustment that reflects county differences in the cost of providing educational services that are outside the control of the district;
>
> “Statewide equalized school tax rate” means the amount calculated by dividing the general fund tax levy for all school districts, which excludes county vocational school districts and county special services school districts as defined pursuant to this section, in the State for the prebudget year by the equalized valuations certified in the year prior to the prebudget year of all taxing districts in the State except taxing districts for which there are not school tax levies.

Section 4, Educational Adequacy Report (C.18A:7F-46), subsections a and b:

> a. The State Board of Education shall review and update the core curriculum content standards every five years. The standards shall ensure that all children are provided the educational opportunity needed to equip them for the role of citizen and labor market competitor. The Commissioner of Education shall develop and establish, through the report issued pursuant to subsection b. of this section, efficiency standards which define the types of programs, services, activities, and materials necessary to achieve a thorough and efficient education.
>
> b. By September 1 of 2010 and by September 1 every three years thereafter, the Governor, after consultation with the commissioner, shall recommend to the Legislature through the issuance of the Educational Adequacy Report for the three school years to which the report is applicable: (1) the base per pupil amount based upon the core curriculum content standards established pursuant to subsection a. of this section; (2) the per pupil amounts for full-day preschool; (3) the weights for grade level, county vocational school districts, at-risk pupils, bilingual pupils, and combination pupils; (4) the cost coefficients for security aid and transportation aid; (5) the State average classification rate for general special education services pupils and for speech-only pupils; (6) the excess cost for general special education services pupils and for speech-only pupils; and (7) the extraordinary special education aid thresholds.
>
> The base per pupil amount, the per pupil amounts for full-day preschool, the excess costs for general special education services pupils and for speech-only pupils, and the cost-coefficients for security aid and transportation aid shall be adjusted by the CPI for each of the two school years following the first school year to which the report is applicable.
>
> The amounts shall be deemed approved for the three successive fiscal years beginning from the subsequent July 1, unless between the date of transmittal and the subsequent November 30, the Legislature adopts a concurrent resolution stating that the Legislature is not in agreement with all or any specific part of the report. The concurrent resolution shall advise the Governor of the Legislature’s specific objections to the report and shall direct the commissioner to submit to the Legislature a revised report which responds to those objections by January 1.

Section 5, state aid growth limit (C.18A:7F-47), subsection a and d (repealed by P.L.2018, c.67 s.8):

> a. Notwithstanding any provision of this act to the contrary, the total stabilized aid for each district shall not be increased by more than the district’s State aid growth limit.
>
> d. For the purposes of this section, “State aid growth limit” means 10% in the case of a district spending above adequacy and 20% in the case of a district spending below adequacy.

Section 6, statewide equalization aid growth (C.18A:7F-48):

> 6. Beginning in the 2009-2010 school year and for each school year thereafter, the amount of equalization aid for the budget year shall equal the total Statewide equalization aid calculated pursuant to section 11 of this act for the prebudget year and prior to the application of section 5 of this act indexed by the sum of 1.0, the CPI, and the State average enrollment growth percentage between the prebudget year and the budget year as projected by the commissioner.

Section 7, base per pupil amount and grade weights (C.18A:7F-49):

> 7. The commissioner shall determine, based on the standards established pursuant to section 4 of this act, a base per pupil amount, and shall develop appropriate weights reflecting the differing costs of providing education at the kindergarten, elementary, middle school, and high school levels, which weights shall be applied in determining a district’s base cost as set forth in section 8 of this act. The base per pupil amount for the 2008-2009 school year shall be $9,649. The weight for kindergarten shall be 0.5 in the case of a pupil enrolled in a half-day kindergarten program and 1.0 in the case of a pupil enrolled in a full-day kindergarten program, and shall be 1.0 for the elementary (grades 1–5) level, 1.04 for the middle school (grades 6–8) level, and 1.17 for the high school (grades 9-12) level.
>
> The base per pupil amount shall be adjusted by the CPI in the 2009-2010 and 2010-2011 school years as required pursuant to subsection b. of section 4 of this act. For subsequent school years, the base per pupil amount and the grade level weights shall be established in the Educational Adequacy Report, with the base per pupil amount adjusted by the CPI for each of the two school years following the first school year to which the report is applicable.

Section 8, weighted enrollment and base cost (C.18A:7F-50):

> b. The base cost for each school district shall be calculated as follows: BC = BPA x WENR; and the base cost for each county vocational school district shall be calculated as follows: BC = BPA x WENR x 1.31 where BPA is the base per pupil amount; and WENR is the weighted enrollment of the school district or county vocational school district.

Section 9, adequacy budget (C.18A:7F-51), subsections a through e:

> 9. a. The adequacy budget for each school district and county vocational school district shall be calculated as follows: AB = (BC + AR Cost + LEP Cost + COMB Cost + SE Census) x GCA where BC is the district’s or county vocational school district’s base cost as calculated pursuant to section 8 of this act; AR Cost is the cost of providing educational and other services for at-risk pupils as calculated pursuant to subsection b. of this section; LEP Cost is the cost of providing educational and other services for bilingual education pupils as calculated pursuant to subsection c. of this section; COMB Cost is the cost of providing educational and other services for pupils who are both at-risk and bilingual as calculated pursuant to subsection d. of this section; SE Census is the cost of providing programs and services to general special education services pupils and speech-only pupils as calculated pursuant to subsection e. of this section; and GCA is geographic cost adjustment. The GCA shall be the geographic cost adjustment developed by the commissioner and revised by the commissioner every five years in accordance with receipt of census data.
>
> b. AR Cost shall be calculated as follows: AR Cost = BPA x ARWENR x AR Weight where BPA is the base per pupil amount; ARWENR is the weighted enrollment for at-risk pupils of the school district or county vocational school district, which shall not include combination pupils; and AR Weight is the at-risk weight. For the 2008-2009 through 2010-2011 school years the at-risk weight shall be as follows: for a district in which the concentration of at-risk pupils is less than 20% of resident enrollment, the at-risk weight shall equal 0.47; for a district in which the concentration of at-risk pupils is equal to 20% but less than 60% of resident enrollment, the at-risk weight shall equal the district’s ((at-risk % - 0.20) x 0.25)) + 0.47; and for a district in which the concentration of at-risk pupils is equal to or greater than 60% of resident enrollment, the at-risk weight shall equal 0.57.
>
> For subsequent school years, the AR weight shall be established in the Educational Adequacy Report.
>
> c. LEP Cost shall be calculated as follows: LEP Cost = BPA x LWENR x LEP Weight where BPA is the base per pupil amount; LWENR is the weighted enrollment for the bilingual education pupils of the school district or county vocational school district, which shall not include combination pupils; and LEP Weight is the bilingual pupil weight. For the 2008-2009 through 2010-2011 school years the LEP weight shall be 0.5.
>
> d. COMB Cost shall be calculated as follows: COMB Cost = BPA x CWENR x (AR Weight + COMB Weight) where BPA is the base per pupil amount; CWENR is the weighted enrollment for pupils who are both at-risk and bilingual; AR Weight is the at-risk weight; and COMB Weight is the combination pupil weight. For the 2008-2009 through 2010-2011 school years the COMB weight shall be 0.125.
>
> e. SE Census shall be calculated as follows: SE Census = (RE x SEACR x AEC x 2/3) + (RE x SACR x SEC) where RE is the resident enrollment of the school district or county vocational school district; SEACR is the State average classification rate for general special education services pupils; AEC is the excess cost for general special education services pupils; SACR is the State average classification rate for speech-only pupils;
>
> For the 2008-2009 through 2010-2011 school years the State average classification rate shall be 14.69% for general special education services pupils and 1.897% for speech-only pupils.

Section 10, local share (C.18A:7F-52), subsections a and c:

> 10. Each school district and county vocational school district shall receive equalization aid predicated on a local share determined by district property wealth and district income. a. Each district’s local share shall be calculated as follows: LSHARE = (EQVAL x PVR x 50%) + (INC x INR x 50%) where EQVAL is the district’s prebudget year equalized valuation; PVR is the Statewide property value rate determined pursuant to subsection c. of this section; INC is the district’s income; and INR is the Statewide income rate determined pursuant to subsection c. of this section.
>
> c. For the 2008-2009 school year, the property value rate shall be set at 0.0092690802 and the income value rate shall be set at 0.04546684. For subsequent school years the values for the property value rate and the income value rate shall be annually determined by the commissioner as follows:
>
> the property value rate shall be determined such that equalization aid equals the Statewide available equalization aid for all districts determined according to this act had each school district's local share equaled the product of the property value rate and the district's equalized valuation and each county vocational school district’s local share equaled the product of the county vocational school district’s adequacy budget and the average local share, expressed as a percent, of the school districts located in the county; and
>
> the income rate shall be determined such that equalization aid equals the Statewide available equalization aid for all districts determined according to this act had each school district's local share equaled the product of the income rate and the district's income and each county vocational school district’s local share equaled the product of the county vocational school district’s adequacy budget and the average local share, expressed as a percent, of the school districts located in the county.

Section 11, equalization aid (C.18A:7F-53):

> 11. Each school district’s and county vocational school district’s equalization aid shall be calculated as follows: EQAID = AB – LSHARE provided that EQAID shall not be less than zero; and where AB is the district’s adequacy budget calculated pursuant to section 9 of this act; and LSHARE is the district’s local share calculated pursuant to section 10 of this act.
>
> Each district’s equalization aid for general fund expenses shall be expended to provide a thorough and efficient system of education consistent with the core curriculum content standards established pursuant to section 4 of this act.

Section 12, preschool (C.18A:7F-54), subsection a, first paragraph:

> 12. a. District factor group A and B school districts, and district factor group CD school districts with a concentration of at-risk pupils equal to or greater than 40%, shall provide free access to full-day preschool for all three- and four-year old pupils. All other school districts shall provide free access to full-day preschool for at-risk pupils. Preschool education aid shall reflect the cost of the pupil’s placement in either a district program, a licensed child care provider program, or a Head Start Program.

Section 13, special education categorical aid and extraordinary aid (C.18A:7F-55), subsections a and b:

> 13. a. Special education categorical aid for each school district and county vocational school district shall be calculated as follows: SE = (RE x SEACR x AEC x 1/3) x GCA where RE is the resident enrollment of the school district or county vocational school district; SEACR is the State average classification rate for general special education services pupils; AEC is the excess cost for general special education services pupils; and GCA is the geographic cost adjustment as developed by the commissioner.
>
> b. Extraordinary special education aid for an individual classified pupil shall be available when the student is educated in a general education classroom, special education program, including but not limited to a resource program or special class program, or any combination of general education and special education programs and services, subject to the requirements and thresholds set forth in this section.
>
> (4) Extraordinary special education State aid for an individual classified pupil shall be calculated as follows: EA = ((ADC-$40,000) x .90) + (((AIC - $40,000) + (ASC - $55,000)) x .75)

Section 14, security categorical aid (C.18A:7F-56):

> 14. Security categorical aid for each school district and county vocational school district shall be calculated as follows: SA = ((RE x $70) + (ARENR x ARSA)) x GCA where RE means the school district’s or county vocational school district’s resident enrollment; ARENR means the district’s number of at-risk pupils; ARSA means the at-risk security amount; and GCA is the geographic cost adjustment as developed by the commissioner. For the 2008-2009 through 2010-2011 school years the at-risk security amount shall be calculated as follows: for a district in which the concentration of at-risk pupils is less than 40% of resident enrollment, the at-risk security amount shall equal the district’s (AR% x $10.15 x 100); and for a district in which the concentration of at-risk pupils is equal to or greater than 40%, the at-risk security amount shall equal $406.
>
> The security cost coefficients, $70, $10.15 and $406, used to determine the security amount, shall be adjusted by the CPI in the 2009-2010 and 2010-2011 school years as required pursuant to subsection b. of section 4 of this act. For subsequent school years, the cost coefficients shall be established in the Educational Adequacy Report, with adjustments by the CPI for each of the two school years following the first school year to which the report is applicable.

Section 15, transportation aid (C.18A:7F-57), subsection a (opening) and b:

> 15. a. Each school district's and county vocational school district's State aid for transportation shall consist of base aid (BA) and an incentive factor (IF) determined as follows: BA = (BA1 x IF) + BA2 where BA1=CP1 x P1+CD1 x P1 x D1; BA2=CP2 xP2 + CD2 x P2 x D2;
>
> b. For the 2008-2009 school year, the cost coefficients in subsection a. of this section shall have the following values: CP1 = $383.88; CD1 = $10.50; CP2 = $2,675.77; and CD2 = $5.10.

Section 16, adjustment aid and educational adequacy aid (C.18A:7F-58), subsection a (as enacted):

> 16. a. (1) For the 2008-2009 school year, each school district and county vocational school district shall receive adjustment aid in such amount as to ensure that the district receives the greater of the amount of State aid calculated for the district pursuant to the provisions of this act or the State aid received by the district for the 2007-2008 school year multiplied by 102%.
>
> (2) For the 2009-2010 and 2010-2011 school years a school district or county vocational school district shall receive adjustment aid in such amount as to ensure that the district receives the greater of the amount of State aid calculated for the district pursuant to the provisions of this act or the State aid, other than educational adequacy aid, received by the district for the 2008-2009 school year.
>
> (3) For the 2011-2012 school year and for each school year thereafter, a school district or county vocational school district that does not have a decline in its weighted enrollment, adjusted for bilingual education pupils and at-risk pupils, between the 2008-2009 school year and the budget year that is greater than 5% shall receive adjustment aid in such amount as to ensure that the district receives the greater of the amount of State aid calculated pursuant to the provisions of this act or the State aid, other than educational adequacy aid, received by the district for the 2008-2009 school year.
>
> For the 2011-2012 school year and for each school year thereafter, the district shall receive the amount of educational adequacy aid that the district received in the 2010-2011 school year.

Section 17, study of the tax levy limit (C.18A:7F-59), and section 18, conditions for disbursement (C.18A:7F-60):

> 17. The Commissioner of Education shall complete by the end of the 2010-2011 school year a study of the tax levy growth limitation enacted pursuant to sections 2 through 5 of P.L.2007, c.62 (C.18A:7F-37–18A:7F-40), for the purpose of analyzing any effects that the tax levy growth limitation has had on disparities in spending among the districts. The study shall include a recommendation by the commissioner on whether the tax levy growth limitation should be continued after the 2011-2012 school year, or whether the spending growth limitation under the provisions of section 5 of P.L.1996, c.138 (C.18A:7F-5) would be more effective in addressing any identified disparities in school district spending, or whether a revised growth limitation method might be warranted.
>
> 18. The Commissioner of Education shall not authorize the disbursement of funds to any district until the commissioner is satisfied that all educational expenditures in the district will be spent effectively and efficiently in order to enable students to achieve the core curriculum content standards. The commissioner shall be authorized to take any affirmative action as is necessary to ensure the effective and efficient expenditure of funds by school districts and county vocational school districts.

### 2.2 P.L.2018, c.67 (S2), amending and supplementing the School Funding Reform Act

- Type: public act (session law)
- Issuing body: New Jersey Legislature (S2 CC, corrected copy)
- Date: Approved July 24, 2018 ("This act shall take effect immediately.")
- URL: https://pub.njleg.gov/Bills/2018/PL18/67_.HTM (accessed 2026-12-18)
- Pinpoint: Sections 1 to 9 (C.18A:7F-70, 7F-5d, 7F-67, 7F-68, 7F-69, 7F-38 as amended, 7F-58 as amended)

Title:

> An Act concerning State and local financing of school districts, supplementing and amending P.L.2007, c.260, amending P.L.2007, c.62, and repealing section 5 of P.L.2007, c.260.

Section 1, spending above or below adequacy (C.18A:7F-70):

> 1. For the purpose of determining whether a school district or county vocational school district is spending above or below adequacy, the commissioner shall compare the sum from the prebudget year its equalization aid calculated pursuant to section 11 of P.L.2007, c.260 (C.18A:7F-53), special education categorical aid as calculated pursuant to section 13 of P.L.2007, c.260 (C.18A:7F-55), security categorical aid as calculated pursuant to section 14 of P.L.2007, c.260 (C.18A:7F-56), and the general fund tax levy with the district’s adequacy budget, as calculated pursuant to section 9 of P.L.2007, c.260 (C.18A:7F-51), special education categorical aid as calculated pursuant to section 13 of P.L.2007, c.260 (C.18A:7F-55), and security categorical aid as calculated pursuant to section 14 of P.L.2007, c.260 (C.18A:7F-56).

Section 2, required local share (C.18A:7F-5d):

> 2. Notwithstanding the provisions of subsection b. of section 5 of P.L.1996, c.138 (C.18A:7F-5) or any other law to the contrary, in the 2019-2020 through 2024-2025 school years, a school district’s required local share shall equal 102% of the budgeted local share for the prebudget year in any school year in which the school district experiences a reduction in State school aid pursuant to the provisions of P.L.2018, c.67 (C.18A:7F-67 et al.) and is spending below adequacy, as calculated pursuant to section 1 of P.L.2018, c.67 (C.18A:7F-70).

Section 3, definition of State aid differential (C.18A:7F-67):

> “State aid differential” means the difference between the sum of a school district’s or county vocational school district’s allocations of equalization aid, special education categorical aid, security categorical aid, transportation aid, adjustment aid, and non-SFRA aids in the prebudget year, and the sum of equalization aid, special education categorical aid, security categorical aid, and transportation aid as calculated for the budget year in each category in accordance with the provisions of sections 11, 13, 14, and 15 of P.L.2007, c.260 (C.18A:7F-53, C.18A:7F-55, C.18A:7F-56, and C.18A:7F-57), respectively.

Section 4, amount of State aid, subsections a, b and d (C.18A:7F-68):

> 4. a. Notwithstanding the provisions of P.L.2007, c.260 (C.18A:7F-43 et al.) or any other law to the contrary, in the 2019-2020 through 2024-2025 school years, a school district or county vocational school district in which the State aid differential calculated is negative shall receive State school aid in an amount equal to the sum of the district’s State aid in the prior school year plus the district’s proportionate share of the sum of any increase in State aid included in the annual appropriations act for that fiscal year and the total State aid reduction pursuant to subsection b. of this section based on the district’s State aid differential as a percent of the Statewide total State aid differential among all school districts and county vocational school districts for which the State aid differential is negative.
>
> b. Except as provided pursuant to subsection c. of this section, and notwithstanding the provisions of P.L.2007, c.260 (C.18A:7F-43 et al.) or any other law to the contrary, in the 2019-2020 through 2024-2025 school years, a school district or county vocational school district in which the State aid differential is positive shall receive State school aid in an amount equal to the district’s State aid in the prior school year minus a percent of the State aid differential according to the following schedule: (1) 13 percent in the 2019-2020 school year; (2) 23 percent in the 2020-2021 school year; (3) 37 percent in the 2021-2022 school year; (4) 55 percent in the 2022-2023 school year; (5) 76 percent in the 2023-2024 school year; and (6) 100 percent in the 2024-2025 school year.
>
> d. Any decrease in State aid pursuant to subsection b. or c. of this section shall first be deducted from a school district’s or county vocational school district’s allotment of adjustment aid. Any additional reduction shall be deducted from the school district’s or county vocational school district’s allotment of non-SFRA aids, followed by equalization aid, special education categorical aid, security aid, and transportation aid.

Section 6, school tax levy growth limit as amended (C.18A:7F-38), subsection a:

> 3. a. Notwithstanding the provisions of any other law to the contrary, a school district shall not adopt a budget pursuant to sections 5 and 6 of P.L.1996, c.138 (C.18A:7F-5 and 18A:7F-6) with an increase in its adjusted tax levy that exceeds, except as provided in subsection e. of section 4 of P.L.2007, c.62 (C.18A:7F-39), the tax levy growth limitation calculated as follows: the sum of the prebudget year adjusted tax levy and the adjustment for increases in enrollment multiplied by 2.0 percent, and adjustments for an increase in health care costs, increases in amounts for certain normal and accrued liability pension contributions set forth in sections 1 and 2 of P.L.2009, c.19 amending section 24 of P.L.1954, c.84 (C.43:15A-24) and section 15 of P.L.1944, c.255 (C.43:16A-15) for the year set forth in those sections, and, in the case of an SDA district as defined pursuant to section 3 of P.L.2000, c.72 (C.18A:7G-3), during the 2018-2019 through the 2024-2025 school years, increases to raise a general fund tax levy to an amount that does not exceed its local share.

Section 7, adjustment aid as amended (C.18A:7F-58), subsection a(3) and (4):

> (3) For the 2011-2012 school year through the 2017-2018 school year, a school district or county vocational school district that does not have a decline in its weighted enrollment, adjusted for bilingual education pupils and at-risk pupils, between the 2008-2009 school year and the budget year that is greater than 5% shall receive adjustment aid in such amount as to ensure that the district receives the greater of the amount of State aid calculated pursuant to the provisions of this act or the State aid, other than educational adequacy aid, received by the district for the 2008-2009 school year.
>
> (4) For the 2011-2012 school year through the 2017-2018 school year, a school district or county vocational school district that has a decline in its weighted enrollment, adjusted for bilingual education pupils and at-risk pupils, between the 2008-2009 school year and the budget year that is greater than 5% shall have its adjustment aid reduced in an amount equal to the district's 2008-2009 per pupil adjustment aid amount multiplied by the decline in its resident enrollment that is greater than 5%.

Section 8 and section 9:

> 8. Section 5 of P.L.2007, c.260 (C.18A:7F-47) is repealed.
>
> 9. This act shall take effect immediately. Approved July 24, 2018.

### 2.3 P.L.2024, c.13 (A4161), Stabilized School Budget Aid Grant Program and one-year levy flexibility

- Type: public act (session law)
- Issuing body: New Jersey Legislature
- Date: Approved May 14, 2024; sections 1 and 2 effective immediately, section 3 effective July 1, 2024
- URL: https://pub.njleg.state.nj.us/Bills/2024/PL24/13_.HTM (accessed 2026-12-18)
- Pinpoint: Sections 1, 2(b) and (c), 3

> An Act concerning school district finances and making an appropriation.
>
> b. There is established in the Department of Education a Stabilized School Budget Aid Grant Program. The purpose of the program shall be to provide aid grants to an eligible school district equal to 45 percent of the amount of the school district’s State school aid reduction, as calculated pursuant to section 4 of P.L.2018, c.67 (C.18A:7F-68) and proposed in the State aid notices for the 2024-2025 school year distributed to school districts in February 2024. The Commissioner of Education shall provide an aid grant to an eligible school district upon verification that the school district is subject to a State school aid reduction in the 2024-2025 school year.
>
> b. Notwithstanding the provisions of section 3 and section 4 of P.L.2007, c.62 (C.18A:7F-38 and C.18A:7F-39) or any other law or regulation to the contrary, for the 2024-2025 school year, the Commissioner of Education shall authorize a school district, which experienced a reduction in State school aid in the 2024-2025 school year compared to the 2020-2021 school year pursuant to the provisions of P.L.2018, c.67 (C.18A:7F-67 et al.), to adopt a budget that includes increases in its adjusted tax levy that exceed the tax levy growth limitation set forth in section 3 of P.L.2007, c.62 (C.18A:7F-38) without submitting to the voters or the board of school estimate, as applicable, the proposal or proposals that are required pursuant to section 4 of P.L.2007, c.62 (C.18A:7F-39). The commissioner shall approve increases requested pursuant to this section upon verification that the school district experienced a reduction in State school aid in the 2024-2025 school year compared to the 2020-2021 school year and that the increase is within the limits established pursuant to subsection c. of this section.
>
> c. An increase to the adjusted tax levy permitted pursuant to this section shall be no more than the amount of the difference between the amount of State school aid allocated to a school district in the 2020-2021 school year and the amount of State school aid allocated to the district in the 2024-2025 school year pursuant to the provisions of P.L.2018, c.67 (C.18A:7F-67 et al.), provided, however, that the school district shall not increase its adjusted tax levy by more than 9.9 percent of the prebudget year adjusted tax levy.
>
> 3. There is appropriated from the Property Tax Relief Fund to the Department of Education the sum of $44,698,846 to effectuate the provisions of section 1 of this act.

### 2.4 P.L.2025, c.234 (A2784), separate proposals for additional school district spending

- Type: public act (session law)
- Issuing body: New Jersey Legislature
- Date: Approved January 12, 2026; "shall first be applicable to the first full school year following the date of enactment"
- URL: https://pub.njleg.state.nj.us/Bills/2024/PL25/234_.HTM (accessed 2026-12-18)
- Pinpoint: Title; section 6 (C.18A:7F-39, subsections c and e); section 7
- Note: The official page for this law sits under the 2024 session folder of the site (Bills/2024/PL25). The act amends the process for asking voters to exceed the levy cap. It does not change the 2.0 percent rate in C.18A:7F-38 (see 3.2 and 2.2).

> An Act concerning the submission of separate proposals for additional school district spending and amending P.L.1996, c.138, P.L.2007, c.62, and P.L.2011, c.202.
>
> c. A school district may submit to the voters at the annual school election, or on such other date as is set by regulation of the commissioner, a proposal or proposals to increase the adjusted tax levy by more than the allowable amount authorized pursuant to section 3 of P.L.2007, c.62 (C.18A:7F-38).
>
> e. A school district that has not been granted approval to exceed the cap pursuant to subsection c. of this section may add to its adjusted tax levy in any one of the next three succeeding budget years the amount of the difference between the maximum allowable amount to be raised by taxation for the current school budget year and the actual amount to be raised by taxation for the current school budget year.
>
> 7. This act shall take effect immediately and shall first be applicable to the first full school year following the date of enactment. Approved January 12, 2026.

### 2.5 P.L.2025, c.74, FY2026 Appropriations Act, Department of Education language provisions

- Type: public act (annual appropriations act; language provisions)
- Issuing body: New Jersey Legislature (S2026, Sarlo, Pintor Marin, Park)
- Date: Approved June 30, 2025 (with line-item veto)
- URL: https://pub.njleg.state.nj.us/Bills/2024/AL25/74_.PDF (accessed 2026-12-18). Same text also at https://www.nj.gov/treasury/omb/publications/26budget/S2026.pdf (NJ Office of Management and Budget).
- Pinpoint: Section 1, Department of Education, Direct Educational Services and Assistance, State Aid; the language provisions after the line items; the "General Formula Aid" line
- Note: In the cap provision (the second quoted passage) the PDF text puts a running page header ("S2026 SARLO, PINTOR MARIN, PARK 93") in the middle of the sentence; I removed the header and joined the two halves. The final "2024- 2025" is spaced that way in the PDF text.
- Note: These provisions apply to the 2025-2026 school year only. The NJDOE December 2025 report (6.4) describes the FY2026 changes as language provisions in the appropriations act and examines how to make them permanent.

> 01-5120 General Formula Aid................................................... $11,042,744,000 (From General Fund: ................... $4,642,831,000) (From Property Tax Relief Fund: . $6,399,913,000)
>
> Notwithstanding the provisions of P.L.2007, c.260 (C.18A:7F-43 et al.) or any law or regulation to the contrary, the sum of a school district’s allocation of Equalization Aid, Special Education Categorical Aid, Security Aid, and Transportation Aid received in the 2025-2026 school year shall not be more than three percent less, or six percent greater, than the sum of Equalization Aid, Special Education Categorical Aid, Security Aid, Transportation Aid, and Adjustment Aid received in the 2024- 2025 school year.
>
> Notwithstanding the provisions of section 13 of P.L.2007, c.260 (C.18A:7F-55) or any law or regulation to the contrary, a school district’s Special Education Categorical Aid for the 2025-2026 school year shall be determined using a school district’s projected enrollment of students classified for special education and projected enrollment for students identified for speech-only services, as reflected on the October 2024 Application for State School Aid.
>
> Notwithstanding the provisions of section 10 of P.L.2007, c.260 (C.18A:7F-52) or any law or regulation to the contrary, for the purpose of calculating a school district’s local share, “INC” shall equal the average of the most recent three years of district income, and “EQVAL” shall equal the average of the most recent three years of equalized valuation for the district.
>
> Notwithstanding the provisions of section 9 of P.L.2007, c.260 (C.18A:7F-51) or any law or regulation to the contrary, a school district’s adequacy budget for the 2025- 2026 school year shall be determined using a school district’s projected enrollment of students classified for special education services and projected enrollment of students identified for speech-only services, as reflected on the October 2024 Application for State School Aid.
>
> From the amount hereinabove appropriated for Tax Levy Incentive Aid, the Commissioner of Education, based on an application process, shall provide such aid to a school district, other than a county vocational school district, that is spending below adequacy pursuant to section 1 of P.L.2018, c.67 (C.18A:7F-70) and has a prebudget year general fund tax levy below the local share as calculated pursuant to section 10 of P.L.2007, c.260 (C.18A:7F-52) and where (1) the school district has increased its general fund tax levy by more than the amount allowed pursuant to section 3 of P.L.2007, c.62 (C.18A:7F-38) and subsection e. of section 4 of P.L.2007, c.62 (C.18A:7F-39(e)), in accordance with subsection c. of section 4 of P.L.2007, c.62 (C.18A:7F-39(c)), but such increased tax levy does not exceed the local share; or (2) after application by the school district, the Commissioner of Education approved the application and determined, pursuant to section 6 of P.L.1996, c.138 (C.18A:7F-6), that additional expenditures, through a combination of an increase in the district’s general fund tax levy by more than the amount allowed pursuant to section 3 of P.L.2007, c.62 (C.18A:7F-38) and subsection e. of section 4 of P.L.2007, c.62 (C.18A:7F-39(e)) and Tax Levy Incentive Aid is necessary to ensure implementation of the required thoroughness and efficiency standards.
>
> Notwithstanding the provisions of any law or regulation to the contrary, from the amounts hereinabove appropriated from Salaries and Wages, the Department of Education shall undertake an examination of codifying school funding policies and ensuring that these policies are enacted through distinct and non-temporary legislation. The examination shall include stakeholder input and assess how to create multi-year policies for issues including but not limited to funding changes, special education, and transportation. The department shall submit a report on the findings of its examination to the State Treasurer and the Joint Budget Oversight Committee, or its successor, not later than December 1, 2025.

### 2.6 P.L.2026, c.27, FY2027 Appropriations Act, Department of Education language provisions and state aid lines

- Type: public act (annual appropriations act; language provisions)
- Issuing body: New Jersey Legislature (A5327, Pintor Marin, Park, Sarlo, Greenstein)
- Date: Approved June 30, 2026 (with line-item veto)
- URL: https://pub.njleg.state.nj.us/Bills/2026/AL26/27_.PDF (accessed 2026-12-18)
- Pinpoint: Section 1, Department of Education, Direct Educational Services and Assistance, State Aid; language provisions after the line items
- Note: The act is the current-year (2026-2027) budget law. The appropriation lines are split by fund: equalization aid is $3,617,367,000 from the General Fund plus $5,900,803,000 from the Property Tax Relief Fund (PTRF), total $9,518,170,000. NJDOE's FY27 county summary (6.3) gives equalization aid of $9,518,169,410, which matches to within rounding.
- Note: The PDF marks text changed by the Governor's line-item veto with superscript numerals (for example in the anticipated-resources table on page 2); none appears in the passages quoted here.

> 01-5120 General Formula Aid................................................... $11,509,629,000 (From General Fund: ................... $3,617,367,000) (From Property Tax Relief Fund: . $7,892,262,000)
>
> Notwithstanding the provisions of P.L.2007, c.260 (C.18A:7F-43 et al.) or any law or regulation to the contrary, the sum of a school district’s allocation of Equalization Aid, Special Education Categorical Aid, Security Aid, and Transportation Aid received in the 2026-2027 school year shall not be more than three percent less, or six percent greater, than the sum of Equalization Aid, Special Education Categorical Aid, Security Aid, and Transportation Aid received in the 2025-2026 school year.
>
> for any district receiving Equalization Aid, Security Aid, Special Education Categorical Aid, or Transportation Aid, no adjustments shall be made to State Aid amounts payable during the 2026-2027 school year based on adjustments to the 2025-2026 allocations using actual pupil counts.
>
> Notwithstanding the provisions of section 10 of P.L.2007, c.260 (C.18A:7F-52) or any law or regulation to the contrary, for the purpose of calculating a school district’s local share, “INC” shall equal the average of the most recent three years of district income, and “EQVAL” shall equal the average of the most recent three years of equalized valuation for the district.
>
> Notwithstanding the provisions of section 9 of P.L.2007, c.260 (C.18A:7F-51) or any law or regulation to the contrary, a school district’s adequacy budget for the 2026- 2027 school year shall be determined using a school district’s projected enrollment of students classified for special education services and projected enrollment of students identified for speech-only services, as reflected on the October 2025 Application for State School Aid.
>
> 01 Equalization Aid ................................. ($3,617,367,000) 01 Equalization Aid (PTRF) .................... ($5,900,803,000)
>
> 01 Security Aid (PTRF) ........................... ($424,009,000)
>
> 01 Preschool Education Aid (PTRF) ........ ($1,384,575,000)
>
> 36 Transportation Aid (PTRF) ................. ($559,554,000)

---

## 3. Property taxes: the school levy cap and local fair share

### 3.1 P.L.2007, c.62, property tax relief and the original 4 percent school levy cap (C.18A:7F-37 to -40)

- Type: public act (session law)
- Issuing body: New Jersey Legislature
- Date: Approved April 3, 2007
- URL: https://pub.njleg.state.nj.us/Bills/2006/PL07/62_.HTM (accessed 2026-12-18)
- Pinpoint: Section 3 (C.18A:7F-38), as first enacted
- Note: The quote below is section 3 subsection a as first enacted, which uses "four percent". The 2.0 percent text is in 3.2. The bracket/underline markup of the original is not shown on the page text.

> 3. a. Notwithstanding the provisions of any other law to the contrary, a school district shall not adopt a budget pursuant to sections 5 and 6 of P.L.1996, c.138 (C.18A:7F-5 and 18A:7F-6) with an increase in its adjusted tax levy that exceeds the tax levy growth limitation calculated as follows: the sum of the prebudget year adjusted tax levy and the adjustment for increases in enrollment multiplied by four percent, and adjustments for a reduction in total unrestricted State aid from the prebudget year, an increase in health care costs, and beginning in the 2008-2009 school year, amounts approved by a waiver granted by the commissioner pursuant to section 4 of P.L.2007, c.62 (C.18A:7F-39).

### 3.2 P.L.2010, c.44, local tax levy cap reduced to 2.0 percent for school districts

- Type: public act (session law)
- Issuing body: New Jersey Legislature (S29 1R)
- Date: Approved July 13, 2010
- URL: https://pub.njleg.state.nj.us/Bills/2010/PL10/44_.HTM (accessed 2026-12-18)
- Pinpoint: Title; section 4 (amending section 3 of P.L.2007, c.62, C.18A:7F-38), subsection a (the 2.0 percent limit) and the note that subsection c was deleted

> An Act concerning the calculation of the local tax levy cap and revising parts of the statutory law.
>
> a. Notwithstanding the provisions of any other law to the contrary, a school district shall not adopt a budget pursuant to sections 5 and 6 of P.L.1996, c.138 (C.18A:7F-5 and 18A:7F-6) with an increase in its adjusted tax levy that exceeds, except as provided in subsection e. of section 4 of P.L.2007, c.62 (C.18A:7F-39), the tax levy growth limitation calculated as follows: the sum of the prebudget year adjusted tax levy and the adjustment for increases in enrollment multiplied by 2.0 percent, and adjustments for an increase in health care costs, and increases in amounts for certain normal and accrued liability pension contributions set forth in sections 1 and 2 of P.L.2009, c.19 amending section 24 of P.L.1954, c.84 (C.43:15A-24) and section 15 of P.L.1944, c.255 (C.43:16A-15) for the year set forth in those sections.
>
> c. (Deleted by amendment, P.L.2010, c.44)
>
> Approved July 13, 2010.

### 3.3 Local fair share and the levy: P.L.2007, c.260 section 10 and P.L.2018, c.67 section 2 (cross-reference)

- Type: public act (quotes repeated from 2.1 and 2.2 so the levy and local share are in one place)
- Issuing body: New Jersey Legislature
- Date: See 2.1 (approved January 13, 2008) and 2.2 (approved July 24, 2018)
- URL: https://pub.njleg.state.nj.us/Bills/2006/PL07/260_.HTM and https://pub.njleg.gov/Bills/2018/PL18/67_.HTM (accessed 2026-12-18)
- Pinpoint: P.L.2007, c.260 section 10(a) (LSHARE formula); P.L.2018, c.67 section 2 (102 percent required local share) and section 6 (SDA districts may levy up to local share through 2024-2025)
- Note: The local share is a formula amount, not a tax the law directly imposes. The levy cap in 3.2 limits how fast a district's actual levy can grow. Whether a district's levy is at, above or below its local share is a separate question; the Legislature's staff describes this in 7.1.

P.L.2007, c.260 section 10(a):

> a. Each district’s local share shall be calculated as follows: LSHARE = (EQVAL x PVR x 50%) + (INC x INR x 50%) where EQVAL is the district’s prebudget year equalized valuation; PVR is the Statewide property value rate determined pursuant to subsection c. of this section; INC is the district’s income; and INR is the Statewide income rate determined pursuant to subsection c. of this section.

P.L.2018, c.67 section 2:

> 2. Notwithstanding the provisions of subsection b. of section 5 of P.L.1996, c.138 (C.18A:7F-5) or any other law to the contrary, in the 2019-2020 through 2024-2025 school years, a school district’s required local share shall equal 102% of the budgeted local share for the prebudget year in any school year in which the school district experiences a reduction in State school aid pursuant to the provisions of P.L.2018, c.67 (C.18A:7F-67 et al.) and is spending below adequacy, as calculated pursuant to section 1 of P.L.2018, c.67 (C.18A:7F-70).

---

## 4. Court cases (the six with pop-ups)

All six opinions are from the Harvard Caselaw Access Project (CAP) static archive, URL pattern https://static.case.law/nj/<volume>/cases/<page>-01.json. See the retrieval note about OCR. The official reporter cite shown is the one in the CAP metadata of the file I fetched. Parallel A.2d/A.3d cites are given only where the CAP metadata shows them.

### 4.1 Robinson v. Cahill (Robinson I), 62 N.J. 473 (1973)

- Type: court opinion
- Issuing body: Supreme Court of New Jersey (Chief Justice Weintraub for the Court)
- Date: Argued January 9, 1973; decided April 3, 1973 (head matter in the CAP copy)
- URL: https://static.case.law/nj/62/cases/0473-01.json (Harvard Caselaw Access Project, accessed 2026-12-18). Reporter cite 62 N.J. 473 is in the CAP metadata; the parallel 303 A.2d 273 is shown in Abbott V and Abbott I, not in this file.
- Pinpoint: The CAP copy has no star pages. Paragraph order below follows the opinion. The vote line reads "For affirmance and modification -- Chief Justice Weintraub, Justices Jacobs, Hall, Mountain and Sullivan, and Judges Coneokd and Lewis -- 7. For reversal -- None." (the CAP text prints "Coneokd")
- Note: OCR slips seen in this file: the author line reads "Weintraeb" (Weintraub); the paragraph beginning "In the light of the foregoing" has "distrct". Quotes below are exact copies of the CAP text, slips included.
- Note: Robinson I rested its holding on the State Constitution's education clause, not equal protection. The opinion says the trial court had found a denial of equal protection, and the Supreme Court did "not accept the constitutional thesis expounded by the trial court" (quoted below).

Opening and what the Court accepted from the trial court:

> This case involves the constitutionality of statutes providing for the financing of elementary and secondary schools. The trial court found the existing system discriminates against students in districts with low real property ratables and also discriminates among taxpayers by imposing unequal burdens. These discriminations' were held to violate the equal protection mandates of the Federal and State Constitutions. They were held also to violate other provisions of the State Constitution relating to public education and to the assessment of real property for -taxa-> tion, to which we will refer later. The conclusion was that the State must finance the system out of State revenues raised by levies imposed uniformly on taxpayers of the same class. The holding was prospective only, and judicial relief was withheld until January 1, 1974 to permit the Legislature to adopt another plan, with the proviso that if a proper plan is not enacted by January 1, 1973, certain State moneys appropriated for distribution to school districts shall he distributed in harmony with the opinion rather than according to the statute’s terms. 118 N. J. Super. 223 (Law Div. 1972).
>
> The system of meeting the current costs of our public schools is described in the trial court’s opinion, 118 N. J. Super, at 228-231, and need not be repeated other than in its broad outlines. The funds are derived from three sources: local ad valorem taxation of real property, State aid, and federal aid. The trial court found that local taxes currently yielded 67% of the statewide total of operating expenses, State aid yielded 28% and federal aid the balance of 5%. 118 N. J. Super, at 231.
>
> We accept also the trial court’s findings of fact with respect to the existing disparities in expenditures per pupil, and we agree that the present situation cannot be reconciled with relevant constitutional requirements. But we do not accept the constitutional thesis expounded by the trial court. That thesis has implications beyond the subject of public education, and bears also upon the options available to the Legislature in meeting the State’s obligation with respect to that specific subject matter.

The constitutional holding (equal educational opportunity; the State's duty):

> In the light of the foregoing, it cannot be said the 1875 amendments were intended to insure statewide equality among taxpayers. But we do not doubt that an equal educational opportunity for children was precisely in mind. The mandate that there be maintained and supported “a thorough and efficient system of free public schools for the instruction of all the children in the State between the ages of five and eighteen years” can have no other import. Whether the State acts directly or imposes the role upon local government, the end product must be what the Constitution commands. A system of instruction in any distrct of the State which is not thorough and efficient falls short of the constitutional command. Whatever the reason for the violation, the obligation is the State’s to rectify it. If local government fails, the State government must compel it to act, and if the local government cannot carry the burden, the State must itself meet its continuing obligation.
>
> Surely the existing statutory system is not visibly geared to the mandate that there be “a thorough and efficient system of free public schools for the instruction of all the children in this state between the ages of five and eighteen years.” Indeed the State has never spelled out the content of the educational opportunity the Constitution requires. Without some such prescription, it is even more difficult to understand how the tax burden can be left to local initiative with any hope that statewide equality of educational opportunity will emerge. The 1871 statute embraced a statewide tax because it was found that local taxation could not be expected to yield equal educational opportunity. Since then the State has returned the tax burden to local school districts to the point where at the time of the trial the State was meeting but 28% of the current operating expenses. There is no more evidence today than there was a hundred years ago that this approach will succeed.
>
> We repeat that if the State chooses to assign its obligation under the 1875 amendment to local government, the State must do so by a plan which will fulfill the State’s continuing obligation. To that end the State must define in some discernible way the educational obligation and must compel the local school districts to raise the money necessary to provide that opportunity. The State has never spelled out the content of the constitutionally mandated educational opportunity. Nor has the State required the school districts to raise moneys needed to achieve that unstated standard. Nor is the State aid program designed to compensate for local failures to reach that level. It must he evident that our present scheme is a patchy product reflecting provincial contests rather than a plan sensitive only to the constitutional mandate.
>
> Upon the record before us, it may be doubted that the thorough and efficient system of schools required by the 1875 amendment can realistically be met by reliance upon local taxation. The discordant correlations between the educational needs of the school districts and their respective tax bases suggest any such effort would likely fail, and this wholly apart from the issues we left unresolved in Point I.
>
> Although we have dealt with the constitutional problem in terms of dollar input per pupil, we should not be understood to mean that the State may not recognize differences in area costs, or a need for additional dollar input to equip classes of disadvantaged children for the educational opportunity. Nor do we say that if the State assumes the cost of providing the constitutionally mandated education, it may not authorize local government to go further and to tax to that further end, provided that such authorization does not become a device for diluting the State’s mandated responsibility.

Remedy:

> The present system being unconstitutional, we come to the subject of remedies. We agree with the trial court that relief must be prospective. The judiciary cannot unravel the fiscal skein. Obligations incurred must not be impaired. And since government must go on, and some period of time will be needed to establish another statutory system, obligations hereafter incurred pursuant to existing statutes will be valid in'accordance with the terms of the statutes. In other respects we desire the further views of the parties as to the content of the judgment, including argument as to whether the judiciary may, as the trial court did with respect to the “minimum support aid” and the save-harmless provision of the 1970 Act, 118 N. J. Super, at 280-281, order that moneys appropriated by the Legislature to implement the 1970 Act shall be distributed upon terms other than the legislated ones. A short date for argument will be fixed.

### 4.2 Abbott v. Burke (Abbott II), 119 N.J. 287 (1990)

- Type: court opinion
- Issuing body: Supreme Court of New Jersey (Chief Justice Wilentz for the Court)
- Date: Argued September 25, 1989; decided June 5, 1990 (head matter in the CAP copy)
- URL: https://static.case.law/nj/119/cases/0287-01.json (Harvard Caselaw Access Project, accessed 2026-12-18). Reporter cite 119 N.J. 287 and parallel 575 A.2d 359 are in the CAP metadata.
- Pinpoint: The CAP copy has no star pages. The holding is in the opening paragraphs; the remedy is in Part VI ("Remedy"); the minimum-aid holding is in the section on state aid.
- Note: Abbott II reviewed the Public School Education Act of 1975 (L.1975, c.212) "as applied" to poorer urban districts. It did not strike down the Act for the whole State.
- Note: The $440 million figure below is the Court's own estimate of the additional cost of its remedy for the 1989-90 school year. The Court left the funding mechanism to the Legislature.

Holding:

> We again face the question of the constitutionality of our school system. We are asked in this case to rule that the Public School Education Act of 1975, L. 1975, c. 212, N.J.S.A. 18A:7A-1 to -52 (the Act) violates our Constitution’s thorough and efficient clause. We find that under the present system the evidence compels but one conclusion: the poorer the district and the greater its need, the less the money available, and the worse the education. That system is neither thorough nor efficient. We hold the Act unconstitutional as applied to poorer urban school districts. Education has failed there, for both the students and the State. We hold that the Act must be amended to assure funding of education in poorer urban districts at the level of property-rich districts; that such funding cannot be allowed to depend on the ability of local school districts to tax; that such funding must be guaranteed and mandated by the State; and that the level of funding must also be adequate to provide for the special educational needs of these poorer urban districts in order to redress their extreme disadvantages.
>
> We note the convincing proofs in this record that funding alone will not achieve the constitutional mandate of an equal education in these poorer urban districts; that without educational reform, the money may accomplish nothing; and that in these districts, substantial, far-reaching change in education is absolutely essential to success. The proofs eompellingly demonstrate that the traditional and prevailing educational programs in these poorer urban schools were not designed to meet and are not sufficiently addressing the pervasive array of problems that inhibit the education of poorer urban children. Unless a new approach is taken, these schools — even if adequately funded — will not provide a thorough and efficient education.

Findings and remedy (Part VI):

> We find that in order to provide a thorough and efficient education in these poorer urban districts, the State must assure that their educational expenditures per pupil are substantially equivalent to those of the more affluent suburban districts, and that, in addition, their special disadvantages must be addressed.
>
> The Act must be amended, or new legislation passed, so as to assure that poorer urban districts’ educational funding is substantially equal to that of property-rich districts. “Assure” means that such funding cannot depend on the budgeting and taxing decisions of local school boards. Funding must be certain, every year. The level of funding must also be adequate to provide for the special educational needs of these poorer urban districts and address their extreme disadvantages.
>
> We leave it to the Legislature, the Board, and the Commissioner to determine which districts are “poorer urban districts.” It appears to us that twenty-eight of the twenty-nine school districts designated by the Commissioner as “urban districts” located in DFGs A and B should qualify. (We omit Atlantic City since its tax base for 1989-90 is far in excess of the statutory guaranteed tax base.) Perhaps more should qualify, perhaps fewer. The assured funding per pupil should be substantially equivalent to that spent in those districts providing the kind of education these students need, funding that approximates the average net current expense budget of school districts in DFGs I and J. In addition, provision will be made, presumably similar to categorical aid, for the special educational needs of these districts in order to redress their disadvantages. Such provision will necessarily depend upon the legislative judgment, informed by the Board and Commissioner.
>
> The total additional cost of such a system in the 1989-90 school year would have been approximately $440 million: this dollar figure represents the difference between the average NCEB per pupil, in 1989-90, for students in the twenty-eight poorer urban districts, and the average NCEB per pupil for students in DFGs I and J.
>
> The funding mechanism is for the Legislature to decide. However, it cannot depend on how much a poorer urban school district is willing to tax.
>
> The Legislature may devise any remedy, including one that completely revamps the present system, in terms of funding, organization, and management, so long as it achieves a thorough and efficient education as defined herein for poorer urban districts. It may phase in that new system and phase out the old. It may choose, for instance, to equalize expenditures per pupil for all districts in the state at any level that it believes will achieve a thorough and efficient education, and that level need not necessarily be today’s average of the affluent suburban districts. The most significant aspect of that average today is not its absolute level, but its disparity with the average of the twenty-eight poorer urban districts. It may determine the division between state aid and local funding and allow school districts such leeway as is consistent with the constitutional obligation, or it may mandate the local share; again, however, funding in poorer urban districts cannot depend on the budgeting and taxing decisions of local school boards. We assume the design of any new funding plan will consider the problem of municipal overburden in these poorer urban districts.
>
> Whatever the legislative remedy, however, it must assure that these poorer urban districts have a budget per pupil that is approximately equal to the average of the richer suburban districts, whatever that average may be, and be sufficient to address their special needs.
>
> The increased funding ordered here for poorer urban districts may be more than they can efficiently absorb immediately. We are also aware of the fact that the increased funding may constitute a heavy burden for the State to adjust to. We therefore rule that while the new funding mechanism must be in place legislatively so as to take effect in the school year 1991-92, it need not be fully implemented immediately, but may be phased in.

Minimum aid held unconstitutional:

> We therefore hold such minimum aid provisions of the present Act unconstitutional, effective commencing with the school year 1991-92. If, however, the Legislature enacts a new funding system and provides for a phase-in of the new system along with a phase-out of the old, the Act’s minimum aid may be eliminated in accordance with that timetable.

### 4.3 Abbott v. Burke (Abbott IV), 149 N.J. 145 (1997)

- Type: court opinion
- Issuing body: Supreme Court of New Jersey (Justice Handler for the Court; Justice Garibaldi dissenting)
- Date: Argued March 4, 1997; decided May 14, 1997 (head matter in the CAP copy)
- URL: https://static.case.law/nj/149/cases/0145-01.json (Harvard Caselaw Access Project, accessed 2026-12-18). Reporter cite 149 N.J. 145 and parallel 693 A.2d 417 are in the CAP metadata.
- Pinpoint: Majority opinion, introductory paragraphs, Part II (regular education funding) and the remedy part; the $248,152,068 figure is in the dissent
- Note: The majority opinion does not state a total dollar cost of the parity order. The dissent states $248,152,068 (quoted last). Education Law Center (secondary, 7.2) says $246 million. See Conflicts C4.

Holding:

> The Comprehensive Educational Improvement and Financing Act may someday result in the improvement of the educational opportunity available to all New Jersey public school students. We conclude, however, that the new act is incapable of assuring that opportunity for children in the special needs districts for any time in the foreseeable future. Although the educational content standards prescribed by the new act are an essential component of a thorough and efficient education, the primary infirmity of the new act inheres in its funding provisions that fail to assure expenditures sufficient to enable students in the special needs districts to meet those standards. Furthermore, the supplemental aid provided by the new act bears no demonstrable relationship to the real needs of the disadvantaged children attending school in the special needs districts. Those needs must be met to provide students in the deprived districts with the opportunity to achieve a thorough and efficient education.
>
> We hold that the Comprehensive Educational Improvement and Financing Act of 1996 is unconstitutional as applied to the special needs districts. The remedial relief that we order is directed to those constitutional deficiencies. We do not disturb the substantive and performance educational standards. In the absence of adequate funding realistically geared to such educational standards, however, we require that funding for regular education in the special needs districts be increased and that measures be taken to assure the proper and efficient use of expenditures to maximize educational resources and benefits in those districts. We further order the State to study, identify, fund, and implement the supplemental programs required to redress the disadvantages of public school children in the special needs districts.
>
> We conclude that CEIFA’s funding provisions for regular education expenditures are unconstitutional as applied to the special needs districts.

Remedy (parity for 1997-1998; interim measure):

> The finiteness of judicial power, however, does not diminish the judicial obligation to vindicate constitutional rights. Plaintiffs seek affirmation of their constitutional right to an opportunity that will enable them to achieve a thorough and efficient education, that is, a level of education that will allow them to assume a place in society as competitive and effective workers and contributors— an educational opportunity that is now to be defined and measured by the content standards of the new act. Accordingly, the interim remedy that we mandate to effectuate that right is the improvement of regular education through increased funding. The increased funding shall assure parity in per-pupil expenditures between each SND and the budgeted (as opposed to predicted) average expenditures of the DFG I & J districts by the commencement of the 1997-1998 school year. That remedy for regular education in the SNDs also shall include the implementation of administrative measures that will assure that all regular education expenditures are correctly and efficiently used and applied to maximize educational benefits. Further, we continue to insist that the State address special education needs by determining and implementing those supplemental programs essential to relieve students in the special needs districts of their unique disadvantages.
>
> The State has informed us that, in the current school year, the DFG I & J districts will spend, on average, $8,181 per pupil and that the SNDs will spend between $6,751 (Pleasantville) and $9,605 (Hoboken) per pupil. By the commencement of the 1997-1998 school year, the State must guarantee that each SND has the money required to spend at the DFG I & J average budgeted (as opposed to predicted) per-pupil expenditure. The Court recognizes the time restraints within which the Legislature must comply with this order and has considered the appropriateness of delaying remedial relief. The Legislature has known since July 1994, when we decided Abbott III, that increased funding would have to be achieved by the 1997-1998 school year. That 1994 order, in turn, was necessitated by the Legislature’s failure to comply with our 1990 order calling for remedial relief. Thus, the State has had seven years to comply with a remedy intended to address, albeit partially, a profound deprivation that has continued for at least twenty-five years. Thus, the remedy of increased funding for educational improvement in the poor urban districts should not be delayed any further. That remedy also must be made effective. In conjunction with the increased funding herein ordered, the Commissioner shall be required forthwith to develop for each SND a program for the improvement of education at the classroom level and shall monitor, supervise, and audit expenditures for regular education in the SNDs to assure maximum educational benefits.
>
> The parity remedy is one that will in all likelihood become obsolete. It can, therefore, be understood to be in the nature of provisional or interim relief. We have assumed, and anticipate, that parity will be displaced as a remedial measure in achieving a constitutional education. We acknowledged in Abbott II, supra, that the Legislature may choose “to equalize expenditures per pupil for all districts in the State at any level that it believes will achieve a thorough and efficient education, and that level need not necessarily be today's average of the affluent suburban districts.” 119 N.J. at 387, 575 A.2d 359; see supra at 156-157, 693 A.2d at 422-423. Thus, if it can be convincingly demonstrated under CEIFA or by amendatory legislation or administrative regulation that a substantive thorough and efficient education can be achieved in the SNDs by expenditures that are lower than parity with the most successful districts, that would effectively moot parity as a remedy. Moreover, if the State could, as implicitly authorized by CEIFA, specifically identify those elements of DFG I & J budgets that represent genuine inefficiencies or excesses and demonstrate that they are truly unnecessary to the achievement of a thorough and efficient education, as evidenced by student performance and achievement of the content standards, it then may consider those expenditures in the funding calculation. Further, when supplemental programs in the SNDs are established, see discussion infra at 198-201, 693 A.2d at 443A44, and expenditures for the implementation of such programs are undertaken, those programs will in large measure become more instrumental in the achievement of a thorough and efficient education; such expenditures and efforts directed to overcome the grave disadvantages of public school children in the special needs districts will lessen the significance of the level of funding now directed to regular education.

Dissent, Garibaldi, J., on the dollar amount:

> To secure parity, the majority orders the State, by June 30, 1997, to increase aid for regular education to the special needs districts for the upcoming school year by at least $248,152,068. Because the special needs and wealthy, suburban districts have yet to complete their budgets, the exact amount that will have to be allocated is currently unknown.

### 4.4 Abbott v. Burke (Abbott V), 153 N.J. 480 (1998)

- Type: court opinion
- Issuing body: Supreme Court of New Jersey (Justice Handler for the Court)
- Date: Argued March 2, 1998; decided May 21, 1998 (head matter in the CAP copy)
- URL: https://static.case.law/nj/153/cases/0480-01.json (Harvard Caselaw Access Project, accessed 2026-12-18). Reporter cite 153 N.J. 480 and parallel 710 A.2d 450 are in the CAP metadata.
- Pinpoint: Opening paragraphs; Part II (whole-school reform); the preschool discussion; Part V (facilities); Part VI (summary and directive)
- Note: Abbott V also contains a history of the litigation (Robinson I through Abbott IV) that can be used to check the timeline. It states that the 1975 Act was found "facially constitutional" and lists the Robinson cites (see 5.1).

Opening:

> Our Constitution mandates that the “Legislature shall provide for the maintenance and support of a thorough and efficient system of free public schools for the instruction of all the children in the State between the ages of five and eighteen years.” N.J. Const, art. VIII, § 4, ¶ 1. This decision explains the remedial measures that must be implemented in order to ensure that public school children from the poorest urban communities receive the educational entitlements that the Constitution guarantees them.
>
> The required remedial measures incorporate many of the recommendations made by Judge Michael Patrick King pursuant to the remand ordered by this Court in Abbott v. Burke, 149 N.J. 145, 693 A.2d 417 (1997) (Abbott IV). These measures are based on a solid evidentiary record that was fully informed by the views and recommendations of the Commissioner of the Department of Education, expert and knowledgeable witnesses offered by both parties, and the Special Master. Most important, the educational programs to be implemented through these remedial measures comport substantially with the statutory and regulatory policies that define the constitutional thorough and efficient education.
>
> Disputes inevitably will occur and judicial intervention undoubtedly will be sought in the administration of the public education that will evolve under these remedial standards. Nevertheless, because of the Commissioner’s strong proposals for educational reform and the Legislature’s clear recognition of the need for comprehensive substantive educational programs and standards, we anticipate that these reforms will be undertaken and pursued vigorously and in good faith. Given those commitments, this decision should be the last major judicial involvement in the long and tortuous history of the State’s extraordinary effort to bring a thorough and efficient education to the children in its poorest school districts.

Preschool and facilities:

> This Court is convinced that pre-school for three- and four-year olds will have a significant and substantial positive impact on academic achievement in both early and later school years. As the experts described, the long-term benefits amply justify this investment. Also, the evidence strongly supports the conclusion that, in the poor urban school districts, the earlier children start pre-school, the better prepared they are to face the challenges of kindergarten and first grade. It is this year-to-year improvement that is a critical condition for the attainment of a thorough and efficient education once a child enters regular public school.
>
> The State’s proposal is based on the premise that the State will fund 100% of “approved costs.” After oral argument the State submitted to the Court its “master funding formula” for determining which costs will be approved. We conclude that any funding formula that does not fund the complete cost of remediating the infrastructure and life cycle deficiencies that have been identified in the Abbott districts or that does not fully fund the construction of any new classrooms needed to correct capacity deficiencies will not comport with the State’s constitutional mandate to provide facilities adequate to ensure a thorough and efficient education.

Summary and funding:

> With our holding today, funding remains a critical element in the provision of public school education that will comport with the basic education goals of CEIFA and satisfy the constitutional mandate for a thorough and efficient education. However, as noted, necessary funding levels cannot now be determined. The level of funding beyond parity needed to ensure effectuation of whole-school reform, to implement supplemental programs, and to construct and renovate essential facilities will depend to a great extent on many variables. These factors include difficulties in implementing whole-school reform, the ability of individual schools to demonstrate particularized need for supplemental programs, the site-sensitive decision of whether to renovate an existing school or to construct a new one, and an assessment of the size of the pre-school population and the identification of adequate resources for pre-school programs. Standards and procedures are essential to effectuate this process. We, therefore, direct the Commissioner to promulgate regulations and guidelines that will codify the education reforms incorporated in the Court’s remedial measures. These regulations shall include the procedures and standards that will govern applications by individual schools and districts for needed programs and necessary funding.
>
> In summary, and consistent with this opinion, we determine and direct that the Commissioner implement whole-school reform; implement full-day kindergarten and a half-day pre-school program for three- and four-year olds as expeditiously as possible; implement the technology, alternative school, accountability, and school-to-work and college-transition programs; prescribe procedures and standards to enable individual schools to adopt additional or extended supplemental programs and to seek and obtain the funds necessary to implement those programs for which they have demonstrated a particularized need; implement the facilities plan and timetable he proposed; secure funds to cover the complete cost of remediating identified life-cycle and infrastructure deficiencies in Abbott school buildings as well as the cost of providing the space necessary to house Abbott students adequately; and promptly initiate effective managerial responsibility over school construction, including necessary funding measures and fiscal reforms, such as may be achieved through amendment of the Educational Facilities Act.

### 4.5 Abbott v. Burke (Abbott XX), 199 N.J. 140 (2009)

- Type: court opinion
- Issuing body: Supreme Court of New Jersey (Justice LaVecchia for the Court)
- Date: Argued September 22, 2008; remanded November 18, 2008; Master's Report filed March 26, 2009; re-argued April 28, 2009; decided May 28, 2009 (head matter in the CAP copy)
- URL: https://static.case.law/nj/199/cases/0140-01.json (Harvard Caselaw Access Project, accessed 2026-12-18). Reporter cite 199 N.J. 140 and parallel 971 A.2d 989 are in the CAP metadata.
- Pinpoint: Part I (the holding and its caveats); the opening paragraphs
- Note: Abbott XX reviewed SFRA as applied to the Abbott districts (the State asked to be released from the parity and supplemental-funding orders). The Court tied its approval to the State continuing to provide school aid "during this and the next two years at the levels required by SFRA's formula each year" and to "the mandated review of the formula's weights and other operative parts after three years of implementation." The Court itself says the decision is "the twentieth opinion or order" in the litigation.
- Note: Abbott XX does not say SFRA is constitutional "statewide" in so many words; it says SFRA "may be implemented as it was designed, as a state-wide unitary system." Abbott XXI (4.6) says the Court "cannot give an advisory opinion on SFRA's statewide constitutionality" because the litigation reached only the Abbott pupils. Education Law Center (7.2) says the Court found SFRA constitutional "for all students statewide." See Conflicts C5.

> Today’s decision marks the twentieth opinion or order issued in the course of the Abbott litigation. In the interim, much has changed. There have been significant demographic changes among school districts in terms of the distribution of at-risk pupils and changes in the level of State-provided education funding. The State now maintains that it has heeded our call to create a funding formula based on curriculum content standards and to demonstrate that the formula addresses the needs of disadvantaged students everywhere, thereby achieving constitutional compliance. Therefore, once again we assess the constitutionality of a State school funding system.
>
> This matter is before us on the State’s Motion for Review of the Constitutionality of the School Funding Reform Act of 2008 (SFRA), L. 2007 c. 260 (N.J.S.A. 18A:7F-43 to -63). The State’s motion seeks a declaration that SFRA’s funding formula satisfies the requirements of the thorough and efficient education clause of the New Jersey Constitution and that, therefore, the State is released from the Court’s prior remedial orders concerning education funding for students in Abbott districts. Specifically, the State asks for elimination of the requirements that Abbott districts be provided parity aid and supplemental funding.
>
> We have reviewed the record, the Special* Master’s findings and recommendations, and the arguments of the parties. We conclude that SFRA is constitutional, to the extent that this record permitted its review. We therefore hold that SFRA’s funding formula may be applied in Abbott districts, with the following caveats. Our finding of constitutionality is premised on the expectation that the State will continue to provide school funding aid during this and the next two years at the levels required by SFRA’s formula each year. Our holding further depends on the mandated review of the formula’s weights and other operative parts after three years of implementation. See N.J.S.A. 18A:7F-46(a), (b), -51(a), -55(f), -57(a), -59.
>
> Our approval of SFRA under the State Constitution relies, as it must, on the information currently available. But a state funding formula’s constitutionality is not an occurrence at a moment in time; it is a continuing obligation. Today’s holding issues in the good faith anticipation of a continued commitment by the Legislature and Executive to address whatever adjustments are necessary to keep SFRA operating at its optimal level. The three year look-back, and the State’s adjustments based on that review, will provide more information about the efficacy of this funding formula. There should be no doubt that we would require remediation of any deficiencies of a constitutional dimension, if such problems do emerge.
>
> With that understanding, SFRA may be implemented as it was designed, as a state-wide unitary system of education funding. The State shall not be required to continue separate funding streams mandated under past remedial orders. During the two-year period until the look-back review occurs, we cannot ignore, as a practical matter, the substantial amount of additional funds that will be available from non-SFRA sources for pupils in Abbott districts. The availability of those funds further cushions the transition to SFRA’s funding scheme. In sum, although no prediction is without some uncertainty, the record before us convincingly demonstrates that SFRA is designed to provide school districts in this state, including the Abbott school districts, with adequate resources to provide the necessary educational programs consistent with state standards.

### 4.6 Abbott v. Burke (Abbott XXI), 206 N.J. 332 (2011)

- Type: court opinion
- Issuing body: Supreme Court of New Jersey (Justice LaVecchia for the Court; Justice Albin concurring; Justices Rivera-Soto and Hoens dissenting)
- Date: Argued January 5, 2011; remanded January 13, 2011; Special Master's Report filed March 22, 2011; reargued April 20, 2011; decided May 24, 2011 (head matter in the CAP copy)
- URL: https://static.case.law/nj/206/cases/0332-01.json (Harvard Caselaw Access Project, accessed 2026-12-18). Reporter cite 206 N.J. 332 and parallel 20 A.3d 1018 are in the CAP metadata.
- Pinpoint: Opening paragraphs; Part I (FY2011 Appropriations Act); Part VIII (order); footnotes at the end of the majority text; vote line at the top of the CAP file
- Note: The vote was 3 to 2 (CAP head matter: "For grant -- Justices LaVECCHIA and ALBIN and Judge STERN (temporarily assigned) -- 3. For dissent -- Justices RIVERA-SOTO and HOENS -- 2. Not Participating -- Chief Justice RABNER and Justice LONG -- 2."). The dissents argue the relief needed four votes.
- Note: The Court granted relief only to the Abbott districts' pupils. Its order covers FY2012 funding for those districts. The Special Master's findings quoted in the CAP text appendix (statewide underfunding of $1.6 billion, 19 percent) are the Master's, reproduced in the appendix, not the Court's holding.
- Note: The $500 million figure is in a footnote printed at the end of the majority text in CAP.

Holding:

> It is now undisputed that the State has failed to fully fund SFRA in Fiscal Year (FY) 2011. The record in this matter shows generally that the cuts to school aid funding, in districts of various needs, have been instructionally consequential and significant.
>
> The exchange of remedial orders correcting constitutional deprivations for the State’s alternative—SFRA funding—did not alter the constitutional underpinnings to the replacement relief. Our grant of relief in Abbott XX was clear and it was exacting. It came with the express caveats of required full funding, and a mandatory retooling of SFRA’s formulaic parts at designated mileposts in the formula’s implementation. When we granted the State the relief it requested, we were not asked to allow, and did not authorize, the State to replace the parity remedy with some version of SFRA or an underfunded version of the formula. In respect of the failure to provide full funding under SFRA’s formula to Abbott districts, the State’s action amounts to nothing less than a reneging on the representations it made when it was allowed to exchange SFRA funding for the parity remedy. Thus, the State has breached the very premise underlying the grant of relief it secured with Abbott XX.
>
> We hold that the Appropriations Clause creates no bar to judicial enforcement when, as here, 1) the shortfall in appropriations purports to operate to suspend not a statutory right, but rather a constitutional obligation, 2) which has been the subject of more than twenty court decisions or orders defining its reach and establishing judicial remedies for these plaintiffs for its breach, 3) where the harm being visited is not some minor infringement of the constitutional right but a real, substantial, and consequential blow to the achievement of a thorough and efficient system of education to the plaintiff pupils of the Abbott districts, and 4) where the formula the State has underfunded was one created by the State itself, and made applicable to the plaintiff pupils of Abbott districts, in lieu of prior judicial remedies, by this Court on application by the State based on specific representations that the statutory scheme of SFRA would be fully funded at least as to the Abbott pupils, and fully implemented as to those districts. In those circumstances, the State, having procured judicial relief based on specific representations, will not be heard to argue that the Appropriations Clause power leaves the plaintiff children of the Abbott districts without an effective remedy.
>
> Although we are sympathetic to the difficulties that the State’s failure to abide by its statutory formula for education funding has caused to children in districts statewide, we are limited in our ability to order relief in this matter. We can grant relief in litigants’ rights only to the plaintiff class of children from Abbott districts for whom we have a historical finding of constitutional violation and for whom we had specific remedial orders in place through Abbott XX. Accordingly, for the State’s undisputed failure to adhere to the specific relief authorized in Abbott XX, our present disposition granting relief and ordering full funding of SFRA in FY 2012 can reach no broader than to the plaintiffs granted relief in the earlier proceedings in these school funding cases, namely the schoolchildren of the Abbott districts.

The FY2011 cuts, as described by the Court:

> The Legislature passed an annual appropriations bill for FY 2011 on June 29, 2010, and the Governor signed the Appropriations Act into law the same day. L. 2010, c. 35. The Appropriations Act reduced spending from FY 2010 by $2.7 billion, or 8.3%, with cuts implemented across all departments of state government. Although the FY 2011 Appropriations Act increased school aid in the aggregate, school aid for kindergarten through twelfth grade (K-12) programming was actually reduced from FY 2010 to FY 2011 by $1,081,558,312. Critically, the FY 2011 Appropriations Act modified the K-12 school aid formula, and allotted $1,601 billion less to districts than SFRA would have if optimally funded.
>
> The state aid reductions for FY 2011 resulted from a series of calculations and several modifications to the original SFRA formula. First, the Appropriations Act altered three components of SFRA’s formula: the Consumer Price Index (CPI); the State Aid Growth Limit; and allocation of Educational Adequacy Aid. Specifically, the FY 2011 Appropriations Act set the CPI to zero for all districts, although pursuant to the original SFRA formula, the CPI would have been 1.6%. See Appendix at 408, 20 A.3d at 1064. The State Aid Growth Limit was also set at zero for all districts, whereas SFRA’s original formula set the limits at 10% for districts already spending above adequacy and 20% for those districts spending below adequacy. See N.J.S.A. 18A:7F-47(d). A third factor, Educational Adequacy Aid, was held for all districts at the 2009-2010 level, despite its original purpose under the formula “to bring the Abbott districts meeting certain criteria, which were spending below adequacy, up to adequacy within three years of SFRA’s implementation through a combination of increased local levy and additional State aid.” Appendix at 408, 20 A.3d at 1064-65 (citing Abbott XX, supra, 199 N.J. at 229, 971 A.2d 989). An initial allocation figure was calculated for each district using the modified formula, and, as a result of the adjustments to SFRA’s parameters, state aid was reduced by $520,276,732.
>
> The sum of both types of reductions, namely $1,601 billion, represents the total amount by which the original SFRA formula was underfunded for FY 2011. The resulting shortfall was spread across various SFRA aid categories, including Adjustment Aid, Transportation Aid, Security Aid, Equalization Aid, Special Education Categorical Aid, Educational Adequacy Aid, and Choice Aid. In a statement issued by the Office of Legislative Services (OLS), the budget was described as one that “departs significantly from the funding provision of [SFRA].”

Order, and cost estimate in a footnote:

> We order that funding to the Abbott districts in FY 2012 must be calculated and provided in accordance with the SFRA formula. In making the calculation for FY 2012, the formula must adjust to correct the State’s failure to provide SFRA’s statutory level of formula funding to those districts during FY 2011. We further order that, whether or not the formula is fully funded on a statewide basis, the State nevertheless must undertake a look-back analysis that is meaningful and relevant for the Abbott districts so that SFRA continues to operate optimally and as intended in future years for pupils in those districts.
>
> Information publicly available through the Office of Legislative Services estimates the full cost of the remedy ordered herein to be approximately $500 million. See Office of Legislative Servs., N.J. Legislature, Analysis of the New Jersey Budget, Fiscal Year 2011-2012: Department of Education 23 (Apr.2011) (comparing school aid allocated under proposed FY 2011-2012 budget with sum required to fully fund SFRA in respect of Abbott districts).

---

## 5. Timeline-only entries (shorter quotes)

### 5.1 Public School Education Act of 1975 (L.1975, c.212) and the Robinson IV, V and VI rulings of 1975-1976, including the school-closing order

- Type: public act and court opinions
- Issuing body: New Jersey Legislature (L.1975, c.212); Supreme Court of New Jersey
- Date: L.1975, c.212: the session-law volume page gives no approval date in the extracted text; Robinson V and VI give September 29, 1975 as the date of enactment. Robinson IV decided May 23, 1975 (CAP metadata); Robinson V decided January 30, 1976; Robinson VI decided May 13, 1976.
- URL: Laws of 1975: https://dspace.njstatelib.org/server/api/core/bitstreams/7eafe85b-5ea6-4e1b-bae1-7b9b632a7297/content (NJ State Library scan of the session laws, accessed 2026-12-18). Robinson IV: https://static.case.law/nj/69/cases/0133-01.json (69 N.J. 133). Robinson V: https://static.case.law/nj/69/cases/0449-01.json (69 N.J. 449). Robinson VI: https://static.case.law/nj/70/cases/0155-01.json (70 N.J. 155). All CAP copies accessed 2026-12-18.
- Pinpoint: Laws of 1975, chapter 212, title and sections 1 and 2; Robinson IV remedy paragraph; Robinson V conclusion; Robinson VI per curiam order
- Note: The Laws of 1975 text is OCR from a scanned volume: it has artifacts (doubled apostrophes, "eonstitutional", "be,en"). The quotes below keep them.
- Note: Robinson IV (69 N.J. 133) is the republication of the opinion first printed at 67 N.J. 333; the CAP copy of 69 N.J. 133 says so. Abbott I (5.2) calls the earlier short order "Robinson III, 67 N.J. 35 (mem.)". I did not use 67 N.J. 35. I did not find a primary text for the July 1976 reopening of the schools, so the packet does not quote how the shutdown ended (see Not found).
- Note: Robinson V has an OCR slip "1D75" for "1975" in its second paragraph; I quote the clean date from Robinson VI instead.
- Note: Robinson VII (70 N.J. 464, an order of June 15, 1976) only amended the list of exceptions to the injunction (CAP file fetched; not otherwise quoted).

Chapter 212, title and short title (Laws of 1975):

> AN ACT providing for a thorough and efficient system of free public schools, a State aid program implementing such system, revising parts of the statutory law and supplementing Title 18A of the New Jersey Statutes.
>
> 1. This act shall be known and may be cited as the ''Public School Education Act of 1975."

Chapter 212 section 2a, legislative findings (OCR text):

> 2. a. The Legislature finds and declares that: (1) The New Jersey Constitution provides that the maintenance and support of a thorough and efficient system of free public schools for the instruction of all the children in the State between the ages of 5 and 18 years is a legislative responsibility; (2) It has been determined by the Supreme Court of New Jersey that the eonstitutional requirement has not be,en met and that action must be taken to correct any deficiencies;

Robinson IV (1975), the provisional order for 1976-1977:

> It is our order, consequently, that for the school year 1976-1977, in the contingency aforestated, minimum support aid and save-harmless funds shall not be disbursed as provided under the existing statutes, but shall be distributed in accordance with the incentive equalization aid formula of the 1970 Act. It is estimated these funds will approximate $300,000,000. According to calculations furnished us by the Department of Education, this should result, for the year stated, in guaranteed equalized valuations per weighted pupil of about $67,000.

Robinson V (1976), the Act held facially constitutional if fully funded:

> It is our conclusion that the Public School Education Act of 1975 is in all respects constitutional on its face, again assuming it is fully funded. The order of this Court contained in our opinion of May 23, 1975, (Robinson IV) 69 N. J. at 165, enjoining certain state officials from disbursing appropriated funds except in the manner there set forth is hereby vacated. The Act of 1975 is in full force and effect.
>
> We were also urged to postpone ruling upon the validity of this Act until it had been fully funded. This proposal is also unacceptable. We should and do proceed upon the assumption that complete funding will be forthcoming to furnish the necessary means to put the statute into full operation. The determination we reach — that the statute is facially constitutional — rests upon this assumption. Put more plainly, the 1975 Act, absent funding, could never be considered a constitutional compliance with the 1875 amendment to the New Jersey Constitution — adjuring the legislative establishment of a system of thorough and efficient education.

Robinson VI (1976), the injunction:

> On January 30, 1976, a majority of this Court sustained the facial validity of the Public School Education Act of 1975 (“the 1975 Act”), L. 1975, c. 212, N. J. S. A. 18A:7A-1 et seq. Robinson v. Cahill, 69 N. J. 449 (Robinson V). The enactment of this statute on September 29, 1975, was the culmination of several years of litigation and of activity by the other branches of government consequent upon the adjudication by this Court of the unconstitutionality of the provisions of previous statutes governing the financing of public schools. Robinson v. Cahill, 62 N. J. 473, 480 (1973) (Robinson I).
>
> The continuation of the existing unconstitutional system of financing the schools into yet another school year cannot be tolerated. It is the Legislature’s responsibility to create a constitutional system. As we stated in Robinson I, supra, 62 N. J. at 520, “The judiciary cannot unravel the fiscal skein.” The Legislature has not yet met this constitutional obligation. Accordingly, we shall enjoin the existing unconstitutional method of public school financing.
>
> On and after July 1, 1976, every public officer, state, county or municipal, is hereby enjoined from expending any funds for the support of any free public school. This injunctive order shall not apply to:
>
> This injunction will not become effective if timely legislative action is taken providing for the funding of the 1975 Act for the school year 1976-1977, effective July 1, 1976, or upon any other legislative action effective by that date providing for a system of financing the schools in compliance with the Education Clause of the Constitution.

### 5.2 Abbott v. Burke (Abbott I), 100 N.J. 269 (1985)

- Type: court opinion
- Issuing body: Supreme Court of New Jersey (Justice Handler for the Court)
- Date: Argued November 27, 1984; decided July 23, 1985 (head matter in the CAP copy)
- URL: https://static.case.law/nj/100/cases/0269-01.json (Harvard Caselaw Access Project, accessed 2026-12-18). Reporter cite 100 N.J. 269 is in the CAP metadata.
- Pinpoint: Opening paragraphs; Part I (history of Robinson); the paragraph beginning "We therefore conclude that this case can and should be considered"

> In this case, we are asked to consider constitutional challenges to the Public School Education Act of 1975; L. 1975, c. 212; N.J.S.A. 18A:7A-1 to -33 (1975 Act). Plaintiffs are children attending public schools in Camden, East Orange, Irving-ton, and Jersey City. Their consolidated action constitutes a systemic challenge to the State’s plan for funding public school education, which, as applied, allegedly violates the thorough and efficient education clause of the State Constitution, N.J. Const. (1947) Art. VIII, § 4, para. 1, and both the State and federal equal protection clauses, id., Art. I, paras. 1, 5; US. Const. Amend. XIV. These contentions are denied by defendants, the State Commissioner of Education (Commissioner), the State Board of Education (State Board), the State Treasurer, and the State Director of Budget and Accounting.
>
> Despite the reach of the pleadings, this appeal presents only one narrow issue. We must determine the tribunal that shall consider the evidence relevant to the parties’ contentions and the facts at the heart of this controversy. The ultimate merits of the constitutional claims and defenses are not before us. The merits, however, cannot be ignored, because the nature and scope of the necessary factual inquiry and legal analysis influence the procedural course that will be taken by this litigation.
>
> In 1970 children attending public schools in property-poor districts brought an action that challenged on constitutional grounds the statutory financing scheme for public elementary and secondary schools. Robinson v. Cahill, 118 N.J.Super. 223, 227-29 (Law Div.1972) (Botter, J.) (later history omitted). That scheme, initially established by the State School Aid Law, A. 1954, c. 85, was restructured by the Bateman Act, A. 1970, c. 234. Id. at 229-30. See N.J.S.A. 18A:58-1 to -5.6 (repealed). Under this legislation, the financing of local public school education depended heavily on the financial resources of each local school district, with local taxation furnishing 67% of public school costs. Id. at 231. The resulting disparity among the various school districts with respect to their ability to finance educational programs led Judge Botter to declare the statutes unconstitutionally violative of equal protection guarantees. Id. at 275.
>
> We therefore conclude that this case can and should be considered in the first instance by the appropriate administrative agency. This action is proper because the ultimate constitutional issues are especially fact-sensitive and relate primarily to areas of educational specialization. Accordingly, the matter is to be remanded and transferred to the Commissioner of Education. Under the circumstances, we do not deem it necessary to dismiss the complaint. Cf. Kaczmarek v. New Jersey Turnpike Authority, 77 N.J. 329 (1978) (complaint filed in the Superior Court could be transferred to appropriate administrative agency). This will expedite the litigation by enabling the parties to rely on their existing pleadings, as well as on other relevant matters of record that have been developed in the course of the judicial proceedings.

### 5.3 Quality Education Act of 1990 (P.L.1990, c.52): Executive Order No. 22 and the Abbott III ruling

- Type: executive order and court opinion
- Issuing body: Governor James J. Florio (Executive Order No. 22); Supreme Court of New Jersey (Abbott III, per curiam)
- Date: Executive Order No. 22 dated December 2, 1990 (it recites that the Act was signed July 3, 1990). Abbott III argued May 24, 1994, decided July 12, 1994 (CAP head matter).
- URL: Executive Order: http://www.nj.gov/infobank/circular/eof22.htm (accessed 2026-12-18). Abbott III: https://static.case.law/nj/136/cases/0444-01.json (136 N.J. 444, parallel 643 A.2d 575 per Abbott IV and Abbott V; the CAP metadata for this file lists the official cite). Accessed 2026-12-18.
- Pinpoint: Executive Order No. 22, second and third WHEREAS clauses; Abbott III first paragraphs and Part I
- Note: I did not find the text of P.L.1990, c.52 itself on a Legislature page (pub.njleg.state.nj.us returned 404 for the guessed 1990 paths). Its date and content are known here only from the executive order and from the opinions (Abbott III, IV and V). See Not found.

Executive Order No. 22:

> WHEREAS, the Supreme Court in its decision known as Abbott v. Burke on June 5, 1990, mandated the State to correct the educational disparities which exist in the delivery of educational services and programs and provide an equitable distribution of State school aid to all school districts in New Jersey; and WHEREAS, on July 3, 1990, the Quality Education Act of 1990 was signed into law as P.L.1990, c.52, to address, among other things, the disparities cited in the Abbott v. Burke decision; and

Abbott III (1994):

> We affirm the judgment of the Chancery Division declaring unconstitutional the Quality Education Act (the Act or QEA), N.J.S.A 18A:7D-1 to -37. Our decision is based on the Act’s failure to assure parity of regular education expenditures between the special needs districts and the more affluent districts. The State informs us that it does not anticipate that the Act in its present form will continue to control financing of public education.
>
> We will not intervene, except as noted below, if substantial equivalence of the special needs districts and the wealthier districts in expenditures per pupil for regular education is achieved for school year 1997-1998 along with provision for the special educational needs of students in those special needs districts. That school year is selected in view of the current statute requiring compliance by an even earlier school year, 1995-1996, and in conformance with plaintiffs’ suggested timetable calling for compliance by 1997-1998.
>
> We explain briefly why the QEA fails to assure substantial equivalence between the special needs districts and the richer districts in expenditures per pupil for regular education. Although the specific mathematical formulas involved in calculating the spending and funding provisions of the QEA are extraordinarily complex, the basic legislative design is simple and straightforward, as are the reasons why QEA failed to assure and achieve parity. The Legislature declared as its objective that the QEA formula would “provide that by the 1995-1996 school year, the per pupil expenditures in the poorer urban districts will be substantially equal to those in the wealthy suburban districts.” N.J.S.A 18A:7D-2b(5). To achieve that goal, the Legislature addressed both spending and funding for special needs districts. Although the QEA authorized, but did not compel, the special needs districts to spend enough each year to achieve parity by the 1995-1996 school year, the Act did not guarantee funding sufficient to pay for the authorized level of spending.

### 5.4 Comprehensive Educational Improvement and Financing Act of 1996 (CEIFA), P.L.1996, c.138

- Type: public act (session law)
- Issuing body: New Jersey Legislature (S40 SCS SCS)
- Date: Approved December 20, 1996; "shall first apply to the 1997-98 school year"
- URL: https://pub.njleg.gov/bills/9697/PL96/138_.htm (accessed 2026-12-18)
- Pinpoint: Title; sections 1, 2, 3 ("Abbott district"), 86

> An Act providing for the maintenance and support of a thorough and efficient system of free public schools and revising parts of the statutory law.
>
> 1. This act shall be known and may be cited as the "Comprehensive Educational Improvement and Financing Act of 1996."
>
> (3) In spite of repeated legislative efforts, the education funding system in New Jersey has permitted disparate spending levels among the many districts without establishing specific educational standards of achievement and the absence of those standards has led to ever-increasing levels of taxation and funding without measurable improvement toward the constitutionally required level of education.
>
> b. The Legislature, therefore, provides and establishes: (1) A definition of a thorough and efficient system of public education which is uniformly applicable to all districts in the State and specifies what must be learned with reference to academic standards that must be achieved by all students. (2) The types of programs and services that will accomplish these goals in a manner that is thorough and efficient. (3) A level of financial support sufficient to provide those programs and services. (4) A funding mechanism to ensure that support. (5) A system which ensures that the expenditure of public funds will be undertaken both with prudence and sound management and with accountability that includes mechanisms for enforcement in the event a district fails to meet the substantive standards established as set forth herein.
>
> "Abbott district" means one of the 28 urban districts in district factor groups A and B specifically identified in the appendix to Raymond Abbott, et al. v. Fred G. Burke, et al. decided by the New Jersey Supreme Court on June 5, 1990 (119 N.J.287, 394);
>
> 86. This act shall take effect immediately and shall first apply to the 1997-98 school year. Approved December 20, 1996.

### 5.5 Educational Facilities Construction and Financing Act, P.L.2000, c.72

- Type: public act (session law)
- Issuing body: New Jersey Legislature (S200 SCS 3R)
- Date: Approved July 18, 2000
- URL: https://pub.njleg.state.nj.us/Bills/2000/PL00/72_.HTM (accessed 2026-12-18)
- Pinpoint: Sections 1 and 2 (C.18A:7G-1, 7G-2)

> An Act concerning the construction and financing of public school facilities, revising parts of the statutory law and making an appropriation.
>
> 1. Sections 1 through 30 and 57 through 71 of this act shall be known and may be cited as the “Educational Facilities Construction and Financing Act.”
>
> c. Educational infrastructure inadequacies are greatest in the Abbott districts where maintenance has been deferred and new construction has not been initiated due to concerns about cost. To remedy the facilities inadequacies of the Abbott districts, the State must promptly engage in a facilities needs assessment and fund the entire cost of repairing, renovating, and constructing the new school facilities determined by the Commissioner of Education to be required to meet the school facilities efficiency standards in the Abbott districts.
>
> Approved July 18, 2000.

---

## 6. Agency documents (NJDOE)

### 6.1 NJDOE, "State Aid" landing page

- Type: agency document (web page)
- Issuing body: New Jersey Department of Education
- Date: Page last updated 03/06/2026 (printed on the page)
- URL: https://www.nj.gov/education/stateaid (accessed 2026-12-18)
- Pinpoint: Introductory paragraph; "State Aid Summaries" list; "School Funding Formula Information" and "Educational Adequacy Reports (EAR)" lists

> The School Funding Reform Act of 2008 (SFRA) was the first school funding formula deemed constitutional by the New Jersey Supreme Court for use by all school districts in the state. The SFRA was first funded in Fiscal Year 2009, and was later amended by P.L. 2018, c. 67 (S-2). This page provides data about the amount of state aid each district and county receives, as well as information related to the formula’s development and State aid calculations.
>
> 2026-2027 State Aid Summaries Total K–12 Aid: By County (PDF) (Excel) By District (PDF) (Excel) Preschool Education Aid by School District (PDF) (Excel)
>
> Educational Adequacy Reports (EAR) EAR FY2026 (PDF and Excel tables) EAR FY2023 (PDF and Excel tables)
>
> Page Last Updated: 03/06/2026

### 6.2 NJDOE, Educational Adequacy Report (FY2026 EAR)

- Type: agency document (the Governor's report to the Legislature under N.J.S.A. 18A:7F-46(b))
- Issuing body: New Jersey Department of Education, for the Governor
- Date: No date printed on the PDF text. The file was served with HTTP header "Last-Modified: Wed, 14 May 2025 16:03:12 GMT". It "marks the fifth cycle" of the report.
- URL: https://nj.gov/education/stateaid/docs/ear/EAR2026.pdf (accessed 2026-12-18)
- Pinpoint: Pages 1 to 13: introduction; Table 1 (base per pupil amounts); Table 2 (preschool); Tables 3A to 3E (weights); Tables 4A, 4B (security, transportation); Tables 5 and 6 (special education)
- Note: These are the Governor's recommended amounts for FY2026. Under the statute (2.1, section 4) they are deemed approved unless the Legislature objects by concurrent resolution. I did not find a resolution rejecting any part of the FY2026 EAR (see Not found). The OLS FY2027 analysis (7.1) states the FY2027 K-12 base per pupil amount as $15,508; the statute says the base is CPI-adjusted in the two years after the report's first year.
- Note: The at-risk weight recommended is unchanged from SFRA (0.47 to 0.57); the model-derived weights the Department calculated were lower (0.40 to 0.44) and are not the weights in force.

Purpose and the seven components:

> The School Funding Reform Act of 2008 (SFRA) requires that the Governor issue an Educational Adequacy Report (EAR) to the Legislature every three years, with recommendations for updating certain elements of the formula. This document marks the fifth cycle of the Governor’s recommendations according to the statutory requirement contained in N.J.S.A. 18A:7F-46(b).

Base per pupil amount:

> The historical base per pupil amounts are shown in Table 1, along with the actual base amount applied for FY2025 state aid calculations and the recommendation for FY2026 based on the latest update. The new recommendation will grow the base cost by $1,026 per student, a 7.36% increase from FY25 state aid and a 20% increase compared with the FY2023 EAR. Table 1 Base Per Pupil Amounts Fiscal Year Base Amount (Elementary) FY2009 (SFRA) $9,649 FY2014 EAR Recommendation $11,009 FY2017 EAR Recommendation $11,009 FY2020 EAR Recommendation $11,775 FY2023 EAR Recommendation $12,451 FY2025 State Aid Calculation $13,946 FY2026 EAR Recommendation $14,972

Preschool per pupil amounts:

> Table 2 Preschool Per Pupil Amounts, by Provider Fiscal Year In District Private Provider Head Start FY2009 (SFRA) $11,506 $12,934 $7,146 FY2014 EAR $12,788 $14,375 $7,943 FY2017 EAR $12,788 $14,375 $7,943 FY2020 EAR $13,209 $14,848 $8,204 FY2023 EAR $13,922 $15,648 $8,646 FY2025 State Aid $15,594 $17,527 $9,685 FY2026 EAR $16,151 $18,153 $10,031

Grade weights, at-risk weights, LEP and combination weights:

> Table 3A Grade Level Weights Fiscal Year Elementary Base Weight applied to base for Middle School students Weight applied to base for High School students FY2009 (SFRA) 1.00 1.04 1.17 FY2014 EAR 1.00 1.04 1.16 FY2017 EAR 1.00 1.04 1.16 FY2020 EAR 1.00 1.04 1.16 FY2023 EAR 1.00 1.04 1.15 FY2026 EAR 1.00 1.04 1.15
>
> As a result, the Department is recommending no change to the current at-risk weights of 0.47 to 0.57, where the lower weight (0.47) applies to districts with at-risk rates of 20% and below, and the higher weight (0.57) applies to districts with at-risk rates of 60% and above. For those districts falling between 20% and 60% at-risk concentrations, the sliding scale described in the SFRA will be applied from 0.47 to 0.57.
>
> Table 3C At-risk Weight Recommendations by Low-Income Concentration Fiscal Year At-risk weight for districts with low- income rate of 20 percent or less At-risk weight where low-income rate equals 40 percent At-risk weight for districts with low- income rate of 60 percent or more FY2009 (SFRA) 0.47 0.52 0.57 FY2014 EAR 0.42 0.46 0.46 FY2017 EAR 0.41 0.46 0.46 FY2020 EAR 0.47 0.52 0.57 FY2023 EAR 0.47 0.52 0.57 FY2026 EAR 0.47 0.52 0.57
>
> The SFRA includes an LEP weight of 0.50 for students identified as multilingual learners who are eligible for language instruction educational programs (LIEPs). Similar to the at-risk weights, the LEP weight that is calculated when updating the resources in the model district is lower than the weight used in the initial year of the SFRA. The updated model weight for FY2026 is 0.44, compared with the weight of 0.50 that has been used in the formula. The calculations are consistent with previous EAR updates. However, the Department is again proposing to maintain the higher weight of 0.50 as shown in Table 3D.
>
> the Department is recommending that the weight for combination students remain at 0.1250 (plus the district’s at-risk weight).

Security and transportation coefficients:

> Table 4A Security Per Pupil Amounts Fiscal Year Security for All students Additional Security for At-risk FY2009 (SFRA) $70 $406 FY2014 EAR $75 $428 FY2017 EAR $77 $452 FY2020 EAR $83 $495 FY2023 EAR $86 $519 FY2026 EAR $140 $411
>
> Table 4B Transportation Aid Components Fiscal Year Regular per Pupil Base Amount Regular Average per Mile Special per Pupil Base Amount Special Average per Mile FY2009 (SFRA) $383.88 $10.50 $2,675.77 $5.10 FY2014 EAR $426.65 $11.67 $2,973.90 $5.67 FY2017 EAR $442.18 $12.10 $3,082.15 $5.88 FY2020 EAR $456.74 $12.50 $3,183.58 $6.08 FY2023 EAR $481.37 $13.17 $3,355.31 $6.40 FY2026 EAR $558.39 $15.27 $3,892.18 $7.42

Special education classification rate and excess cost:

> As of October 2023, the statewide average classification rate for special education services is 16.5%, up from 15.9% in the FY2023 EAR. The classification rate for speech-only services has also increased from 1.61% to 1.68%.
>
> Inclusive of all pertinent costs, such as districtwide and mainstreaming costs in addition to costs exclusively for special education programs, the Department determined the total average expenditure for FY2026 to be $38,984 per (classified) pupil. After deducting the weighted average base cost of $15,812, the per-pupil excess cost for general special education services amounts to $23,172 for FY2026.

### 6.3 NJDOE, Fiscal Year 2027 K-12 State School Aid, County Summary (Excluding Debt Service Aid)

- Type: agency document (state aid table)
- Issuing body: New Jersey Department of Education, Office of School Finance
- Date: Table for the 2026-2027 school year; file served with "Last-Modified: Thu, 05 Mar 2026 20:55:05 GMT". The file name contains "GBM" (Governor's Budget Message); the NJDOE page lists it as "2026-2027 State Aid Summaries" (6.1).
- URL: https://nj.gov/education/stateaid/2627/FY27_GBM_County_Summary.pdf (accessed 2026-12-18)
- Pinpoint: Page 1: title, column headings, and the "State" total row
- Note: The file's Last-Modified date (March 5, 2026) is before the FY2027 act was signed on June 30, 2026. The enacted act (2.6) carries the same equalization aid total, but I did not find a later NJDOE table titled as the enacted figures. See Not found.

> Fiscal Year 2027 K–12 State School Aid, County Summary Excluding Debt Service Aid New Jersey Department Of Education, Office of School Finance
>
> County FY26 K–12 Aid Equalization Aid Educational Adequacy Aid School Choice Aid Transportation Aid Special Education Aid Security Aid Vocational Expansion Stabilization Aid Military Impact Aid FY27 K–12 Aid FY26–FY27 K–12 Aid Difference Aid Percent Difference
>
> State 12,055,398,333 9,518,169,410 82,397,277 73,261,990 522,908,751 1,783,064,974 424,008,918 13,584,227 10,130,896 12,427,526,443 372,128,110 3.09%

### 6.4 NJDOE, "Examination of School Funding Policies" (FY2026 Budget Resolution 1378 report), December 2025

- Type: agency document (report to the State Treasurer and the Joint Budget Oversight Committee)
- Issuing body: New Jersey Department of Education
- Date: December 2025 (cover); file served with "Last-Modified: Thu, 11 Dec 2025 19:20:40 GMT"
- URL: https://www.nj.gov/education/stateaid/docs/FY2026%20Resolution%201378_School%20Funding%20Report_Final_12.1.2025_AE.pdf (accessed 2026-12-18)
- Pinpoint: PDF page 2 (printed page 1): introduction; PDF page 4 (printed page 3): local resource measures; PDF page 20 (printed page 19): tax levy flexibility
- Note: The cover reads "Examination of School Funding Policies Pursuant to FY2026 Budget Resolution 1378". Footnote 1 of the report quotes the FY2026 budget language that required it (the same language is in 2.5).

Introduction:

> For the first time in history, the State Fiscal Year 2025 budget fully funded the school aid formula under the School Funding Reform Act (SFRA), completing a seven-year phase-in plan designed in partnership with the New Jersey Legislature.
>
> To address some of these concerns, and based on the Department’s winter 2024-2025 outreach efforts, the Governor’s Budget Message proposed several language provisions to modify school finance policy for FY2026. Specifically, the budget included language provisions to implement the following changes: • Incorporate multiple years of wealth data in calculating wealth-equalized State aid; • Apply districts’ actual special education enrollment when calculating special education costs rather than using the State average classification rate; • Limit increases and decreases in State aid relative to FY2025 levels; and • Allow school districts that meet specific criteria certain flexibilities to exceed the statutory school tax levy growth limit.

Local resource measures (how local share is estimated):

> Equalization aid is provided to districts based on two criteria: need, according to student demographics (e.g. the number of students at various grade levels, as well as how many students are low-income, bilingual, etc.), and the ability of the community to support the needs of those students based on local resources. The SFRA measures local resources using the most recently available year of residents’ aggregate income2 and districts’ total taxable equalized property values. 3 Both measures are used to calculate an estimated “local share” for each district, which is an estimate of the district’s ability to contribute toward the cost of education.
>
> For the first time, based on a language provision included in the FY2026 Appropriations Act, the “local share” calculation utilized a three-year average of districts’ wealth measures, rather than only the most recent year, in an effort to provide greater stability in the measure of local resources.

Tax levy flexibility:

> N.J.S.A. 18A:7F-38 limits the amount by which a school district can increase its general fund tax levy without voter approval. The method and amount of the limitations have changed over time, as have the exceptions to allow additional increases. Currently, levy increases are generally limited to two percent of districts’ prior year levy, with certain adjustments for enrollment growth, health care costs, and pension liabilities. The current limits were initially introduced to limit property tax increases, but various stakeholders have expressed concern regarding the limits they place on districts’ abilities to respond to the rising costs of education and/or changes to State school aid. Moreover, the limits have prevented districts with greater ability to contribute locally from increasing their local effort in accordance with the formula’s calculation of the local share.

### 6.5 NJDOE, 2026 Taxpayers' Guide to Education Spending (TGES): statewide revenue shares, 2024-25

- Type: agency document (annual state publication; web page, press release and data workbook)
- Issuing body: New Jersey Department of Education
- Date: Press release dated December 1, 2026 (printed on the release; file served 01 Dec 2026). Revenue data are for the 2024-25 school year. The prior edition (2025 TGES) carries 2023-24.
- URL: Page: https://www.nj.gov/education/guide/2026tges.shtml. Press release: https://www.nj.gov/education/news/2026/SherrillAdministrationAnnounces2026TaxpayersGuideToEducationSpending.pdf. Data workbook: https://www.nj.gov/education/guide/docs/2026/Vital_Statistics_TGES26.xlsx. Prior edition: https://www.nj.gov/education/guide/2025tges.shtml and https://www.nj.gov/education/guide/docs/2025/Vital_Statistics_TGES25.xlsx. All accessed 2026-12-18.
- Pinpoint: TGES page, "Vital Statistics Section" paragraph (revenue definitions); workbook sheet 1, header row and the last row "State Summary"; press release paragraph on Total Spending Per Pupil
- Note: THIS IS THE STATE AGENCY REVENUE SPLIT. Year: 2024-25 (audited district audit-summary data). Basis: all funds; "State sources include all state aid revenues in the general fund, special revenue fund, and debt service fund. Local sources ... include revenues from both the general fund and debt service fund. Federal sources include revenues in the general fund as well as special revenues." The text does not say whether state payments on behalf of districts for teacher pension, social security and retiree medical (about which the press release speaks in the Total Spending measure) are in the State share. I did not find that stated. Do not say they are or are not included.
- Note: Statewide result (2024-25): state 50.0 percent, local taxes 46.8 percent, federal 3.2 percent, tuition 0, use of fund balance 0, other 0 (the columns sum to 100.0 percent). The 2023-24 edition (workbook 2025): state 48.2, local taxes 46.1, federal 5.7. The federal share is lower in 2024-25 than in 2023-24; no source I fetched gives a reason, so do not state one.
- Note: Workbook cell values are stored as floating-point numbers. The quote below rounds them (stored: 0.5; 0.46800000000000003; 3.2E-2). The 2025 file stored 0.482, 0.461, 5.7E-2.
- Note: The TGES page says local sources are "raised through local taxes and fund balance (surplus)", but the workbook has a separate "Use of Fund Balance %" column. See Conflicts C2.

TGES 2026 page, Vital Statistics Section (definitions of the revenue sources):

> The percentage breakdown for total revenue sources is derived primarily from district reported audit summary data (2024-25), as certified by the districts’ independent auditors. Debt service revenues for Type I districts were taken from district submissions to the state’s debt service data collection. For this summary, each district’s revenues were attributed to one of five possible revenue sources: state, local, federal, tuition, use of fund balance, and other. State sources include all state aid revenues in the general fund, special revenue fund, and debt service fund. Local sources, raised through local taxes and fund balance (surplus), include revenues from both the general fund and debt service fund. Federal sources include revenues in the general fund as well as special revenues. Tuition revenues are those received from other school districts or individuals (including tuition for preschool and academic summer school programs).

Workbook, sheet 1 (Vital_Statistics_TGES26.xlsx): column headings and the statewide row. Cell values are pipe-separated:

> `Operating Type, Enrollment Group | County | District Code | District Name | 2024–25 Total Spending Per Pupil | Revenue: State % | Revenue: Local Taxes % | Revenue: Federal % | Revenue: Tuition % | Revenue: Use of Fund Balance % | Revenue: Other % | Student/ Teacher Ratio | Student/ Support Staff Ratio | Student/ Admin Ratio | Classification Rate (Special Ed)`
>
> `State Summary | N.A. | 9999 | N.A. | 30879 | 0.5 | 0.468 | 0.032 | 0 | 0 | 0 | 11.7 | 64.5 | 137.1 | 0.165`

Workbook, same row in the prior edition (Vital_Statistics_TGES25.xlsx, school year 2023-24):

> `State Summary | N.A. | 9999 | N.A. | 29978 | 0.482 | 0.461 | 0.057 | 0 | 0 | 0 | 11.7 | 65.8 | 137.8 | 0.162`

Press release, December 1, 2026:

> The latest available average Total Spending Per Pupil, which is for the previous school year (2024-2025), is $30,879, an increase of $918 (3.1 percent) from the prior year.
>
> In addition, the Taxpayers’ Guide to Education Spending provides a measure of “Total Spending Per Pupil,” which includes the Budgetary costs as well as all other district expenditures, including tuition payments for out of district students, transportation for public and nonpublic students, lunch programs covered by student fees, and pension payments made by the state on behalf of school districts.

---

## 7. Legislative staff analysis and secondary context

### 7.1 Office of Legislative Services (OLS), "FY 2027 Department of Education Budget Analysis" (Governor's Budget, FY2026-2027 brief)

- Type: agency document (legislative staff budget analysis; the assignment treats OLS analyses as secondary context)
- Issuing body: New Jersey Office of Legislative Services, Legislature
- Date: FY2027 Governor's Budget analysis (the March 2026 proposal, before the June 30, 2026 enacted budget); file title "FY 2027 Department of Education Budget Analysis"
- URL: https://pub.njleg.state.nj.us/publications/budget/governors-budget/2027/doe_analysis_2027.pdf (accessed 2026-12-18)
- Pinpoint: PDF pages 4, 7, 8, 9, 10 (Highlights and "An Overview of State School Aid"); PDF pages 63 and 64 (Background Paper: "An Overview of School District Tax Levies"). PDF page numbers are those of the PDF; the printed page numbers are two lower.
- Note: This analysis describes the Governor's proposal. The enacted FY2027 act (2.6) carries the same language provisions. Dollar totals here differ from the NJDOE table (6.3) because OLS counts "formulaic State school aid" ($12.285 billion; equalization, special education, security, transportation) while NJDOE's county table adds choice, adequacy, vocational and military-impact aid ($12.43 billion). See Conflicts C3.

Highlights (PDF page 4):

> The Governor proposes a $12.3 billion appropriation in FY 2027 for State formula aid to school districts, reflecting growth of $377.1 million (3.2 percent) over the current fiscal year. The proposal includes the continuation of several changes to the calculation of State aid that were first adopted in the FY 2026 Appropriations Act: o Capping increases in State school aid at six percent of a district’s prior-year aid and decreases at three percent of a district’s prior-year aid; o Using district-specific enrollment data rather than a statewide average in calculating each district’s adequacy budget and special education aid; and o Using three-year averages of property value and district income rather than only one year in the calculation of a district’s local share.

Overview of State school aid (PDF page 7):

> FY 2027 marks the second year following the six-year transition to bring the State school aid distribution in substantial alignment with the allocation set forth in the “School Funding Reform Act of 2008” (P.L.2007, c.260). The realignment was intended to more accurately reflect current school district needs in the determination of State aid.

Equalization aid and local share (PDF page 8):

> Under the School Funding Reform Act of 2008, equalization aid is equal to the difference between a district’s local share and its adequacy budget. A district’s adequacy budget is the amount that a district would need to spend in order to provide a thorough and efficient education – the standard mandated by the New Jersey State Constitution, as interpreted by the State Supreme Court -- to students enrolled in the district. A district’s adequacy budget is determined by multiplying the district’s projected weighted enrollment by a designated per pupil amount and then adding additional amounts per pupil for at-risk students, limited English proficiency students, and combined at risk, limited English proficiency students. Finally, the adequacy budget takes into account two-thirds of the cost of providing special education and speech services to students. These costs are described in more detail in the “Special Education Categorical Aid” section below. In FY 2026, the mental health services component of the base per pupil amount was increased.
>
> The local share, in turn, represents the estimated amount of funds that the school funding formula determines the residents of a district can afford to contribute to the district’s adequacy budget. This amount is determined by looking at the district’s equalized property value and the district’s aggregate income. These amounts are scaled by multipliers to ensure that each district’s equalization aid is equal to a proportionate share of the total amount of equalization aid available Statewide.

Special education (PDF page 9):

> To fund the one-third of special education costs not accounted for in a district’s adequacy budget calculation, districts receive special education categorical aid. This aid category is calculated by multiplying a base per pupil amount for students with disabilities by the estimated number of students receiving special education services. For the purpose of accounting for the number of students with disabilities in connection with the school funding formula, the School Funding Reform Act of 2008 adopted the census-based funding model, which is based on the assumption that a fixed percentage of a district’s total enrollment requires special education services. However, for the second consecutive year, the FY 2027 Governor’s Budget recommends basing special education costs on actual enrollment of students requiring special education services. As a result, the proposed special education aid for the 2026-2027 school year is based on each district’s classification rate, rather than the Statewide average of 17.4 percent.

Base per pupil amount for 2026-2027 (PDF page 10):

> By comparison, the base per pupil amount for students enrolled in grades kindergarten through 12 is $15,508 in the 2026-2027 school year.

Tax levy background paper (PDF pages 63 and 64):

> School districts are expected to contribute toward their operating costs by levying an annual property tax. School district tax levies are limited by statute to a two-percent increase from year to year, with certain allowable exceptions.
>
> P.L.2007, c.62 imposed a four-percent limit on annual property tax growth that in addition to school districts was also applicable to counties, municipalities, fire districts, and solid waste collection districts. The initial cap law provided more flexibility to exceed the four-percent cap than the later iteration – automatic adjustments were based on enrollment, unrestricted State aid, and health care costs. Districts could also apply to the Department of Education for additional adjustments related to special education, energy, insurance and transportation costs, tuition, capital outlay, facilities needs, and failure to meet curriculum standards. The four-percent levy cap was enacted as a five-year measure only.
>
> In the aftermath of the Great Recession and the ensuing financial pressures felt by taxpayers, P.L.2010, c.44 then lowered the property tax levy cap for all concerned local subdivisions of State government to two percent, made the cap permanent, and eliminated both the allowable adjustment for reductions in unrestricted State aid and the process for applying to the department for additional adjustments.
>
> Finally, P.L.2018, c.67 (commonly known as “S2”) added an exception to the property tax levy cap that allowed SDA districts (formerly known as Abbott districts) to increase their property tax levies up to the district’s local share.

### 7.2 Education Law Center, "The History of Abbott v. Burke"

- Type: secondary (advocacy organization; counsel for the Abbott plaintiffs)
- Issuing body: Education Law Center (Newark, New Jersey)
- Date: No date printed in the extracted page text. Not an official record.
- URL: https://edlawcenter.org/litigation/abbott-history (accessed 2026-12-18)
- Pinpoint: Sections "The Remedial Directives", "Proceedings Related to the School Funding Reform Act"
- Note: Use only to cross-check dates and the shape of the story, not for quotes about holdings. Two statements differ from the primary sources: the $246 million figure for Abbott IV and the "$1.1 billion, or almost 15 percent" figure for the FY2011 cut (see Conflicts C4 and C5). The page also gives "January 13, 2010" for the Abbott XXI remand order; the opinion says January 13, 2011.

> In 1981, the Education Law Center filed a complaint in Superior Court on behalf of 20 children attending public schools in the cities of Camden, East Orange, Irvington, and Jersey City. The lawsuit challenged New Jersey’s system of financing public education under the Public School Education Act of 1975 (Chapter 212).
>
> In 1990, in Abbott II, the NJ Supreme Court upheld the administrative law judge’s ruling, finding the State’s school funding law unconstitutional as applied to children in 28 “poorer urban” school districts. That number was later expanded to 31.
>
> First, the justices ordered parity in foundation funding for the 1997-98 school year, resulting in an immediate state aid increase of $246 million.
>
> In early 2008, the Legislature enacted the third school funding law since 1990 designed to comply with the Abbott rulings. The new formula, the School Funding Reform Act (SFRA), was developed based on several years of study, including reviews by numerous school finance experts.
>
> In 2009 (Abbott XX), the Court reviewed the trial judge’s recommendation and found the SFRA constitutional not just for students in the Abbott districts, but for all students statewide. The Court directed implementation of the new formula, but imposed two conditions on the State for “continuing constitutionality:” a) the formula must be fully funded for the first three years; and b) the formula must be thoroughly reviewed
>
> In June 2010, the NJ Legislature adopted Governor Christie’s proposed FY2011 budget, cutting over $1.1 billion, or almost 15%, in state aid from the SFRA formula.

---

## 8. School Finance Indicators Database (secondary)

### 8.1 Albert Shanker Institute, School Finance Indicators Database, New Jersey state profile (2022-23)

- Type: secondary (research organization data profile built from federal Census and NCES data)
- Issuing body: Albert Shanker Institute (with Rutgers Graduate School of Education)
- Date: File named profiles26_nj.pdf; the profile text covers school year 2022-23 and carries the footer "State School Finance Profiles 2022-23 (publ. 2026)"; PDF size 686,596 bytes, 2 pages
- URL: https://schoolfinancedata.org/sites/default/files/data/profiles26_nj.pdf (accessed 2026-12-18)
- Pinpoint: First-page state profile; "Percent revenue from state sources" line; footnote on the revenue source
- Note: Same format as the Washington profile (profiles26_wa.pdf). The profile defines the state-share figure by the Census Bureau's Annual Survey of School System Finances (FY 2023), not by NJDOE audit data. 45.1 percent here vs 50.0 percent in the NJDOE TGES (6.5): see Conflicts C2.

> Summary: This 2022-23 profile of New Jersey's public K-12 school finance system focuses on three core indicators: fiscal effort, statewide adequacy, and equal opportunity. On a weighted average of these three measures, with performance assessed relative to that of other states (see back), New Jersey scores 94 out of 100, which ranks 1st out of the 47 states with possible ratings.
>
> Percent revenue from state sources 45.1 44.7
>
> State School Finance Profiles 2022-23 (publ. 2026)
>
> 3) percent of total (FY 2023) revenue from state sources from the U.S. Census Bureau Annual Survey of School System Finances;

---

## Not found

1. A current (as-amended) compilation of N.J.S.A. 18A:7F-43 to -63 and 18A:7F-38. Tried: law.justia.com section pages (HTTP 403 and a challenge page; not worked around) and the Legislature's Statutes database gateway (lis.njleg.state.nj.us, which returned a script shell with no statute text). The packet uses the session laws as enacted plus later amending session laws. Provisions of P.L.2007, c.260 that were amended after 2008 and are not covered by 2.2 to 2.6 may differ in the current code.
2. P.L.1990, c.52 (Quality Education Act of 1990). Tried: pub.njleg.state.nj.us /Bills/1990/PL90/52_.HTM and .PDF, and pub.njleg.gov /bills/8889, 8990, 9091 and 9192 paths for PL90/52_.htm (all 404). Known only through Executive Order No. 22 and the Abbott opinions (5.3).
3. A primary-source text for how the 1976 school closure ended (what the Legislature did before or after July 1, 1976). The Robinson VI injunction (5.1) and the June 15, 1976 order (Robinson VII, 70 N.J. 464, CAP file fetched) are the only primary texts. I did not search for the 1976 session laws.
4. The approval date printed on L.1975, c.212 itself. The extracted Laws of 1975 text (a scanned volume) shows no "Approved" line for chapter 212. Robinson V and VI give the enactment date as September 29, 1975. The Robinson V text in the CAP copy has an OCR slip ("1D75") in that sentence; the clean date is in Robinson VI.
5. Any concurrent resolution of the Legislature objecting to the FY2026 Educational Adequacy Report (statute 2.1, section 4). I did not search the Legislature's resolutions list. Absence of such a resolution is inferred only from the OLS FY2027 figure of $15,508 for the base (7.1).
6. The NJDOE state aid tables for the enacted FY2027 budget. The only 2026-2027 summary on the NJDOE page (6.1) is the March 2026 file whose name contains "GBM" (6.3). The enacted act (2.6) matches it on equalization aid. I did not fetch the NJDOE per-district file (FY27_GBM_District_Details.pdf), which was downloaded but not quoted.
7. A statement of whether the NJDOE TGES revenue split counts state on-behalf payments (teacher pension, social security, retiree medical) as State revenue (see note in 6.5). The press release says Total Spending Per Pupil includes them as spending; the revenue definition text is silent.
8. The 2025-2026 per-district State aid summary (the ZIP file on the NJDOE page) and the 2025-26 K-12 statewide total as an NJDOE table. The FY2026 act line (2.5) gives General Formula Aid of $11,042,744,000; OLS (7.1) gives formulaic State school aid in FY2026 of $11,908 million. These are different measures; see Conflicts C3.
9. Abbott III (1994) was fetched from CAP only for the QEA discussion (5.3). The remaining numbered Abbott decisions (VI through XIX, XXII and later) were not fetched; the packet does not quote them. ELC's history page (7.2) lists many of them.
10. The status (enacted, pending or dead) of any bills introduced in the 2026 session to change SFRA or the levy cap permanently. Bill pages came up in search results only and were not fetched or relied on. The NJDOE report (6.4) says the FY2026 changes were made by budget language, and the FY2027 act (2.6) repeats them. I found no enacted law that codifies them.
11. The 2025-2027 enacted levy-cap change, if any. P.L.2025, c.234 (2.4) changes how voter proposals work; I found no law that changes the 2.0 percent rate after P.L.2010, c.44. OLS (7.1) states the cap is two percent as of its March 2026 analysis.

---

## Conflicts and discrepancies to resolve before drafting

C1. Dollar figures change by year. The 2008 SFRA text (2.1) shows a $9,649 base per pupil amount and an at-risk weight of 0.47 to 0.57; the NJDOE FY2026 EAR (6.2) shows a base of $14,972 recommended for FY2026 and an OLS figure of $15,508 for 2026-2027 (7.1). The weights 0.47 to 0.57 (at-risk), 0.50 (LEP) and 0.125 (combination) are unchanged in the 2026 EAR. Date every dollar figure and say which year it applies to.

C2. Revenue shares (state / local / federal). Three sources, three measures. NJDOE Taxpayers' Guide 2026 (6.5): 2024-25, state 50.0 percent, local taxes 46.8 percent, federal 3.2 percent (audit summary data; all funds). Same agency, 2025 edition: 2023-24, state 48.2, local 46.1, federal 5.7. Shanker Institute (8.1): 45.1 percent of revenue from state sources for FY 2023 under Census Bureau definitions, against 44.7 percent for the U.S. The TGES page text says local sources include "fund balance (surplus)", but the workbook has a separate fund-balance column showing zero. The owner asked for the state agency figure; use 6.5 and name the year, "2024-25", and the basis "audited district revenue, all funds". Do not mix it with the Census figure in one sentence. Robinson I (4.1) reports 67 percent local, 28 percent state, 5 percent federal for the early 1970s (trial court finding, 118 N.J. Super. at 231), useful only for the history.

C3. State aid totals for FY2026 and FY2027. FY2026 act (2.5): General Formula Aid $11,042,744,000. FY2027 act (2.6): General Formula Aid $11,509,629,000, which includes preschool education aid ($1,384,575,000) and other lines. NJDOE county table (6.3): FY27 K-12 aid $12,427,526,443 and FY26 $12,055,398,333 (excluding debt service aid). OLS (7.1): "formulaic State school aid" $12,284,798 thousand for FY2027 and $11,907,709 thousand for FY2026. These measure different bundles of aid categories. Name the measure and the year each time.

C4. Abbott IV dollar effect. ELC (7.2) says parity produced "an immediate state aid increase of $246 million". The dissent in the opinion (4.3) states the majority orders an increase "by at least $248,152,068" and that the exact amount was unknown until budgets were complete. The majority opinion states no total. Prefer the court's own text and attribute the dollar figure to the dissent, or leave it out.

C5. Abbott XX and "statewide" constitutionality; Abbott XXI cut size. Abbott XX (4.5) holds SFRA constitutional "to the extent that this record permitted its review" and says it "may be applied in Abbott districts". Abbott XXI (4.6, quoting Abbott XIX) says the Court could not give an advisory opinion on statewide constitutionality, and its relief reaches only the Abbott districts' pupils. ELC (7.2) says the Court found SFRA constitutional "not just for students in the Abbott districts, but for all students statewide". Use the opinions. On the FY2011 cut: Abbott XXI says K-12 aid fell by $1,081,558,312 from FY2010 to FY2011 and the full-funding shortfall was $1.601 billion ($1,601,835,044 in the Special Master's findings, 19 percent); ELC says "over $1.1 billion, or almost 15%". Use the opinion's numbers and say which comparison each is.

C6. Statute text versus current law. The SFRA quotes in 2.1 are the 2008 text. Known later changes in the packet: section 5 repealed (2.2); adjustment aid sunset and phase-down schedule (2.2); SDA-district levy exception through 2024-2025 (2.2); one-year changes by budget language in FY2026 and FY2027 (2.5, 2.6) that override section 9 (special education enrollment), section 10 (three-year averages of income and valuation) and the aid growth caps (3 percent down, 6 percent up). The NJDOE report (6.4) and the OLS analysis (7.1) describe these as language provisions, not permanent law. The page should say "in the budget for 2025-26 and 2026-27" and not "the formula now says".

C7. Date of the 2008 SFRA signing. The act is P.L.2007, c.260 (the session of enactment) and was approved January 13, 2008 (2.1). Abbott XX (4.5) says the law was "signed into law by the Governor in January 2008." ELC says "early 2008". These agree. The NJDOE page (6.1) calls it "SFRA of 2008". Use "2008" for the funding start (first funded FY2009 per NJDOE, 6.1).

C8. Robinson IV reporter cite. CAP has two files with the same decision date, 67 N.J. 333 and 69 N.J. 133; the 69 N.J. 133 head matter says it republishes the opinion to supply an omitted line. Abbott I calls "Robinson v. Cahill, 67 N.J. 35 (1975) (mem.)" Robinson III. Use 69 N.J. 133 for Robinson IV.

C9. Abbott districts count. Abbott II (4.2): "twenty-eight of the twenty-nine" urban districts designated by the Commissioner should qualify. CEIFA (5.4) defines Abbott district as "one of the 28 urban districts". ELC (7.2): 28, later 31. Abbott III (5.3) and Abbott IV (4.3, dissent) refer to "thirty" special needs districts; Abbott V (4.4) says "the State's twenty-eight poorest urban districts". Count by source and year; do not assert one number for all years.

C10. Levy cap rate. Original P.L.2007, c.62 (3.1) four percent; P.L.2010, c.44 (3.2) 2.0 percent; P.L.2018, c.67 (2.2) keeps 2.0 percent and adds the SDA exception for 2018-19 through 2024-25; P.L.2024, c.13 (2.3) a one-time 9.9 percent flexibility for 2024-25; the FY2026 act (2.5) created Tax Levy Incentive Aid for FY2026 (OLS 7.1 says the Governor proposed eliminating the $20.0 million appropriation for FY2027; I did not check whether the enacted FY2027 act funds it). The OLS analysis says the four percent cap was "enacted as a five-year measure only" (7.1).

---

## 9. Added 2026-12-18 after owner review (main session)

Retrieved by the main session, not the source-researcher. Scratch copies: /private/tmp/claude-501/s/690659251645/scratchpad/nj2/.

### 9.1 New Jersey Schools Development Authority, "31 SDA Districts" (map)

- Type: agency document (map). Issuing body: New Jersey Schools Development Authority (njsda.gov home page title). URL: https://www.njsda.gov/Content/FactSheets/31_SDA_Districts.pdf (accessed 2026-12-18; supplied by the owner)
- Text layer (PDFKit) lists 31 district names and the label "31 SDA Districts": East Orange, Orange, Newark, Irvington, Paterson, Passaic, Garfield, Phillipsburg, Elizabeth, Plainfield, Perth Amboy, Harrison, Hoboken, Jersey City, Union City, West New York, New Brunswick, Keansburg, Trenton, Long Branch, Asbury Park, Neptune, Burlington City, Camden, Gloucester City, Pemberton, Salem, Vineland, Pleasantville, Bridgeton, Millville.

### 9.2 Session law URL for SFRA (owner-supplied)

- https://pub.njleg.gov/bills/2006/PL07/260_.HTM (200; same text as 2.1). Owner's ruling: cite the session law ("18A:7F-43 Short title. 1. This act shall be known and may be cited as the 'School Funding Reform Act of 2008.'") as the statute source; a compiled current code is not required.

### 9.3 The 1976 shutdown (secondary; owner-supplied leads, checked)

- New York Times, July 10, 1976, Trenton dateline: https://www.nytimes.com/1976/07/10/archives/jerseys-schools-mowed-to-open.html (fetched through a search-index extract; direct curl returns 403).
> TRENTON, July 9—The shutdown of the state's 2,500 public schools ended today when the New Jersey Supreme Court dissolved its injunction halting the expenditure of state and local, money for education.
>
> The income tax is expected to raise $775 million in fiscal year 1977, which began July 1. It was passed' by the Senate last night, 22 to 18, ending decade of battle in the Legislature.
- Deborah Yaffe, "A Short(ish) History": https://www.deborahyaffe.com/a-short-ish-history
> In the summer of 1976, he succeeded, but only after the state Supreme Court, declaring that it would no longer tolerate an unconstitutional funding system, closed the public schools for eight days.
- Wichita Eagle: https://www.kansas.com/news/politics-government/article82600692.html
> New Jersey at that time had no state income tax but needed one, many lawmakers thought. And in the eight days schools were closed, the New Jersey Legislature approved its plan for a tax.
- Not confirmed by any fetched source, so left off the page: "halting summer school sessions and administrative operations," the 2% to 2.5% rate, education dedication, the Governor signing that night, and the 10:00 a.m. time. northjersey.com refused automated access.

### 9.4 Shanker profile: what it reports (secondary)

- The NJ profile (8.1) gives only the state share: "Percent revenue from state sources 45.1 44.7" (NJ, U.S.), FY 2023, Census Annual Survey of School System Finances. It gives no local or federal share.

### 9.5 Tax Levy Incentive Aid and 2026 bills

- OLS FY2027 analysis (7.1), Tax Levy Incentive Aid line: "The FY 2027 Governor's Budget does not recommend continuing the Tax Levy Incentive Aid program established through the FY 2026 Appropriations Act. ... A total of 83 participating districts increased their tax levies by a combined $247.6 million and received a combined $12.1 million in incentive aid." The enacted FY2027 act text (2.6) contains no "Tax Levy Incentive" line (text search of the full act).
- Assembly Education Committee statement to A3881, June 15, 2026 (primary): https://pub.njleg.state.nj.us/Bills/2026/A4000/3881_S1.HTM
> The Assembly Education Committee reports favorably and with committee amendments Assembly Bill No. 3881.
>
> The bill also amends provisions of law governing the Educational Adequacy Report to require that the Legislature adopt a concurrent resolution to approve the report or that advises the Governor of the Legislature's specific objections to the report, rather than deeming the report to be approved unless a concurrent resolution is adopted objecting to all or part of the report.
>
> The bill also revises the definition of equalized valuation and district income used in a school district's calculation of local share to provide that both measures are equal to the average of the district's values for the preceding three years
- New Jersey Senate Democrats press release, May 12, 2026 (secondary): http://www.njsendems.org/m/newsflash/Home/Detail/1346 (fetched through a search-index extract; direct curl returns 403)
> The bill, S-1767, would base special education for school districts on the actual number of students receiving special education services in each district, rather than using a statewide estimate generated from the census-based formula.

---

## Added 2026-12-20: revenue shares (NCES)

### NCES, Revenues and Expenditures for Public Elementary and Secondary Education: FY 2024 (NCES 2026-008)

- Type: federal agency report (primary); provisional data
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-20
- Note: Thousands of dollars. Table 1 columns: total, local, state, federal revenues; then expenditures. Small digits after a figure are footnote marks.

**Fact:** PDF p. 11, table 1 — New Jersey revenues and expenditures

> New Jersey 43,052,189 19,753,232 20,412,674 2,886,283 42,069,085 38,739,092 2,551,874 778,119

**Fact:** PDF p. 17, table 4 — New Jersey students; current spending per student

> New Jersey 1,392,567 27,818

**Fact:** PDF pp. 13-14, table 2 — Total revenue per student, FY 2024: New Jersey $30,916; United States $21,065

### USAFacts, How are public schools in New Jersey funded? (secondary)

- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/new-jersey/
- Accessed: 2026-12-20

**Fact:** Shares, 2023-24: state 47.4 percent, local 45.9 percent, federal 6.7 percent
