# Montana source packet

State: Montana (MT)
Packet compiled: 2026-12-27 (all sources accessed that day)
Compiled by: three research runs (Part A, formula and current figures; Part B, revenue, property tax, legislation, other funds, school choice; Part C, constitution and courts) and additions by the main session (Part D). No page text is drafted here.

## How these sources were retrieved

- Plain requests only. Sites that refuse them are listed in `claims.md`; none is quoted here.
- **Statutes:** Montana Code Annotated (MCA) 2025, the Legislature's own copy. It includes the 2025 session's acts.
- **Acts:** enrolled text from the bill site's document service. Extracted text runs struck and inserted words together, so acts are quoted only for new sections, titles and dates.
- **Court opinions:** Harvard Caselaw Access Project (HCAP), or the court's copy where a case is not in it. Some trial court orders come from a party's or its counsel's site.
- `File:` names the text in `research/montana/source-text/` that each quote was checked against.

## Cautions for drafting

- **Part D controls over part C on pending cases** (education savings accounts, S.B. 542, choice schools).
- **FY 2026 and FY 2027 do not compare on state money.** Guaranteed tax base aid is district revenue in FY 2026 and county revenue in FY 2027 (H.B. 156). Do not call the difference a cut.
- **Tax base ratios:** use the final 48.03 and 85.82 (A49). The March 2026 data sheets print preliminary figures.
- **The commission's posted final report is a review draft** (August 13, 2026). It still lists two recommendations whose motions failed (B65). Its adequacy finding and "shortfall" are the commission's words, carried 12-8.
- **H.B. 2's printed BASE aid line is before coordination adjustments** (B15). Do not compare it with later totals.
- **Data for achievement** is paid at $25.02 in FY 2027; one report's heading prints an older rate (A44).
- **Property tax rates differ between tax years 2025 and 2026** (B22 to B24).
- **HCAP and scanned text** has scanning errors. Never carry one onto the page.
- **Not in force or not begun:** the future ready payment starts in FY 2028; choice school provisions are enjoined; the savings account program is enjoined.
- Each part ends with "Not found" and "Conflicts". Read them before drafting.

## Verification

- **Quotes:** `node scripts/sources/check-quotes.mjs research/montana/sources.md`, 2026-12-27: 545 matched, 0 missing, 0 without a file.
- **Budgets:** `python3 -I research/montana/rebuild-check.py` (results in D11).


---

# Montana source packet, part A: general fund formula and current figures (fiscal years 2026 and 2027)

Gathered 2026-12-27. Saved texts are in `source-text/`. "MCA" is Montana Code Annotated; "OPI" is the Office of Public Instruction.

## Notes for the main session (read first)

**Act to chapter map** (inferred by matching MCA history notes to each act's section numbers; the enrolled PDFs saved here do not print chapter numbers): H.B. 15 (2025) = Ch. 38; H.B. 156 (2025) = Ch. 424; H.B. 252 (2025) = Ch. 482; H.B. 483 (2025) = Ch. 658 (confirmed, not inferred: dl/b-ch0658-2025.pdf is headed HB 483); S.B. 181 (2025) appears to be Ch. 557; the 2023 charter act = Ch. 510, L. 2023.

**Why the March 2026 data sheets show 44.97 / 80.37 and the final figures are 48.03 / 85.82** (A49, A50, A51, A52):
- OPI's county guaranteed tax base subsidy sheet, dated 4/30/2026, prints statewide ratios 48.03 (elementary) and 85.82 (high school) with "Co GF Multiplier 2.99 20-9-365, MCA".
- 20-9-369(1)(a) sets preliminary ratios by March 1 and final ratios by May 1. The data sheets are dated March 2026.
- The multiplier is first set under H.B. 156 section 25(2) and then adjusted under 20-9-365 (H.B. 483 section 19, as replaced by its section 23).
- Researcher arithmetic, not in any source: 4,672,982,353 / 290,931,236 x 2.99 = 48.03 and / 162,809,181 x 2.99 = 85.82. The same quotients x 2.80 give 44.97 and 80.37, so the preliminary figures appear to use a multiplier of 2.80. No source opened states "280%".
- No source opened states the split of the 2.99 between the section 25 percentage and the 20-9-365 adjustment.

**Conflicts and traps**
- OPI's quality educator reports say the payment "is $3,896 - effective July 1, 2024" (FY 2027) and "$3,783 - effective July 1, 2024" (FY 2026). 20-9-306(18)(a) makes $3,783 the FY 2026 figure and $3,896 the FY 2027 figure.
- Data for achievement is $25.02 per ANB for FY 2027 (20-9-306(14)), and OPI pays that rate: Grant Elementary, 7 ANB, $175.14. The heading of OPI's FY 2027 report still prints the FY 2025 rate, $23.58; the amounts beneath it do not use it. Not a conflict (main session, 2026-12-27). See A44.
- 20-9-336(3)(c)(ii)(A) refers to percentages "in 20-9-306(3)(a)" not to exceed "45.3% and 90%"; 20-9-306(3)(a) states one pair of 80% figures, and 44.7% is direct state aid in (2)(a) and (8). Quoted in A37.
- OPI's STARS guidance calls future ready "enacted for FY2028"; 20-9-381(1) agrees. It does not appear in FY 2027 figures. 20-9-306(2)(g) and (3)(b)(vi) already list it.
- OPI's December 2025 overview lists 2025 acts under "2023 legislative session" (see claims.md); not quoted for session years here.
- 20-9-302(1) requires an isolation application below 10 ANB (elementary) or 25 ANB (high school); 20-9-303(1) applies its half-funding rule at "nine or fewer".
- The FY 2027 budget file's statewide recap shows guaranteed tax base aid of 0 in districts' budgets because it is now county revenue (A57).

## Statutes

### A1. 20-9-306, MCA (Montana Code Annotated 2025): Definitions

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0060/0200-0090-0030-0060.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-306.txt
- Note: Carries FY 2026 and FY 2027 amounts for every payment rate. "For each succeeding fiscal year" means the FY 2027 figure stays until amended.

**Fact:** Whole section: BASE aid (2), BASE budget (3), BASE funding program (4), BASE funding revenue requirement (5), basic entitlement (6), budget unit (7), direct state aid 44.7% (8), maximum general fund budget incl. special education ratio and housing-cost increase (9), over-BASE levy (10), state's share (11), achievement gap rate (12), at-risk (13), data-for-achievement rate (14), future ready (15), Indian education for all rate (16), per-ANB entitlement and decrement (17), quality educator payment (18), special education allocation (19)

> 20-9-306. Definitions, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-306 Definitions
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Definitions
> 20-9-306. Definitions. As used in this title, unless the context clearly indicates otherwise, the following definitions apply:
> (1) "BASE" means base amount for school equity.
> (2) "BASE aid" means:
> (a) direct state aid for 44.7% of the basic entitlement and 44.7% of the total per-ANB entitlement for the general fund budget of a district;
> (b) the total quality educator and qualified staff payment;
> (c) the total at-risk student payment;
> (d) the total Indian education for all payment;
> (e) the total American Indian achievement gap payment;
> (f) the total data-for-achievement payment;
> (g) the total future ready payment; and
> (h) the special education allowable cost payment.
> (3) "BASE budget" means the minimum general fund budget of a district, which includes:
> (a) subject to adjustment under 20-9-336, 80% of the basic entitlement and 80% of the total per-ANB entitlement;
> (b) 100% of the following payments:
> (i) the total quality educator and qualified staff payment;
> (ii) the total at-risk student payment;
> (iii) the total Indian education for all payment;
> (iv) the total American Indian achievement gap payment;
> (v) the total data-for-achievement payment; and
> (vi) the total future ready payment; and
> (c) 140% of the special education allowable cost payment.
> (4) "BASE funding program" means the state program for the equitable distribution of the state's share of the cost of Montana's basic system of public elementary schools and high schools, through county equalization aid as provided in 20-9-331 and 20-9-333 and state equalization aid as provided in 20-9-343, in support of the general fund BASE budgets of districts and special education allowable cost payments as provided in 20-9-321.
> (5) "BASE funding revenue requirement" means the amount calculated in support of the BASE budget of a district, which is funded by the countywide levy for BASE funding support under 20-9-362 and may be supplemented by guaranteed tax base aid if the county is eligible under the provisions of 20-9-366 through 20-9-369.
> (6) "Basic entitlement" means:
> (a) for each high school district:
> (i) $364,401 for fiscal year 2026 and $375,333 for each succeeding fiscal year for school districts with an ANB of 800 or fewer; and
> (ii) $364,401 for fiscal year 2026 and $375,333 for each succeeding fiscal year for school districts with an ANB of more than 800, plus $18,221 for fiscal year 2026 and $18,768 for each succeeding fiscal year for each additional 80 ANB over 800;
> (b) for each elementary school district or K-12 district elementary program without an approved and accredited junior high school, 7th and 8th grade program, or middle school:
> (i) $60,732 for fiscal year 2026 and $62,554 for each succeeding fiscal year for school districts or K-12 district elementary programs with an ANB of 250 or fewer; and
> (ii) $60,732 for fiscal year 2026 and $62,554 for each succeeding fiscal year for school districts or K-12 district elementary programs with an ANB of more than 250, plus $3,037 for fiscal year 2026 and $3,128 for each succeeding fiscal year for each additional 25 ANB over 250;
> (c) for each elementary school district or K-12 district elementary program with an approved and accredited junior high school, 7th and 8th grade program, or middle school:
> (i) for the district's kindergarten through grade 6 elementary program:
> (A) $60,732 for fiscal year 2026 and $62,554 for each succeeding fiscal year for school districts or K-12 district elementary programs with an ANB of 250 or fewer; and
> (B) $60,732 for fiscal year 2026 and $62,554 for each succeeding fiscal year for school districts or K-12 district elementary programs with an ANB of more than 250, plus $3,037 for fiscal year 2026 and $3,128 for each succeeding fiscal year for each additional 25 ANB over 250; and
> (ii) for the district's approved and accredited junior high school, 7th and 8th grade programs, or middle school:
> (A) $121,466 for fiscal year 2026 and $125,110 for each succeeding fiscal year for school districts or K-12 district elementary programs with combined grades 7 and 8 with an ANB of 450 or fewer; and
> (B) $121,466 for fiscal year 2026 and $125,110 for each succeeding fiscal year for school districts or K-12 district elementary programs with combined grades 7 and 8 with an ANB of more than 450, plus $6,073 for fiscal year 2026 and $6,255 for each succeeding fiscal year for each additional 45 ANB over 450.
> (7) "Budget unit" means the unit for which the ANB of a district is calculated separately pursuant to 20-9-311.
> (8) "Direct state aid" means 44.7% of the basic entitlement and 44.7% of the total per-ANB entitlement for the general fund budget of a district and funded with state and county equalization aid.
> (9) (a) "Maximum general fund budget" means, except as provided in subsection (9)(b), a district's general fund budget amount calculated from the basic entitlement for the district, the total per-ANB entitlement for the district, the total quality educator and qualified staff payment, the total at-risk student payment, the total Indian education for all payment, the total American Indian achievement gap payment, the total data-for-achievement payment, the total future ready payment, and the greater of the district's special education allowable cost payment multiplied by:
> (i) 175%; or
> (ii) the ratio, expressed as a percentage, of the district's special education allowable cost expenditures to the district's special education allowable cost payment for the fiscal year that is 2 years previous, with a maximum allowable ratio of 200%.
> (b) (i) For a district that meets the legislative goal for base teacher pay under 20-9-324 and has territory within a county in which the median market value for residential properties is greater than 105% of the median county market value for residential properties in the state, the maximum general fund budget is calculated by multiplying the amount calculated in subsection (9)(a) by the percentage by which the county median market value exceeds the median county market value for residential properties in the state divided by 60 and rounded to the nearest hundredth of a percent.
> (ii) The department of revenue shall calculate the median market values in subsection (9)(b)(i), excluding properties with a market value of $50,000 or less, in odd-numbered calendar years and report this information to the office of public instruction no later than December 1. The values reported must apply to the calculations in subsection (9)(b)(i) and the maximum general fund budgets of districts calculated under this subsection (9) in the 2 school fiscal years beginning the following July 1.
> (iii) A district adopting a higher general fund budget under this subsection (9)(b) shall expend the additional budget authority under this subsection (9)(b) on:
> (A) housing stipends for employees;
> (B) construction or purchase of district-owned housing provided for employees;
> (C) rental assistance, including subsidies or discounts on rents on housing for employees;
> (D) down-payment assistance, including district provided funds to assist employees with the initial down payment on a primary residence;
> (E) shared ownership of housing by the district and employee with an option for the employee to buy out the district's interest over time;
> (F) district guaranteed or subsidized housing loans, including payment of discount points on housing loans secured by an employee;
> (G) relocation assistance; or
> (H) any other financial assistance to employees authorized by the Internal Revenue Code, the purpose of which is to improve employee access to affordable housing.
> (10) "Over-BASE budget levy" means the district levy in support of any general fund amount budgeted that is above the BASE budget and within the general fund budget limits established in 20-9-308 and calculated as provided in 20-9-141.
> (11) "State's share" means the state funding distributed to school districts in an equitable manner by the state to support the basic elementary and secondary school system as provided in Article X, section 1(3), of the Montana constitution, including:
> (a) BASE aid for the school district general fund;
> (b) retirement guaranteed tax base aid to the counties to support the countywide school retirement funds that is then distributed to school districts to support employer contributions to the retirement systems;
> (c) major maintenance aid for the school district building reserve fund;
> (d) transportation reimbursements for the school district transportation fund;
> (e) debt service assistance for the school district debt service fund;
> (f) technology funding for the school district technology acquisition and depreciation fund;
> (g) career and technical education funding for the school district miscellaneous programs fund;
> (h) advanced opportunity aid for the school district flexibility fund to help develop the full educational potential of each student;
> (i) gifted and talented funding for the school district miscellaneous programs fund; and
> (j) any other state funding provided by the legislature to support the basic elementary and secondary school system.
> (12) "Total American Indian achievement gap payment" means the payment resulting from multiplying $249 for fiscal year 2026 and $256 for each succeeding fiscal year times the number of American Indian students enrolled in the district as provided in 20-9-330.
> (13) "Total at-risk student payment" means the payment resulting from the distribution of any funds appropriated for the purposes of 20-9-328.
> (14) "Total data-for-achievement payment" means the payment provided in 20-9-325 resulting from multiplying $24.29 for fiscal year 2026 and $25.02 for each succeeding fiscal year by the district's ANB calculated in accordance with 20-9-311.
> (15) "Total future ready payment" means the payment provided in 20-9-381 resulting from adding:
> (a) (i) for a high school district or K-12 school district, the product of 10% of the high school maximum per-ANB payment under this section for every graduate of the district in the school year 2 years prior who achieved the future ready level 1 goal as provided in 20-9-381; and
> (ii) for an elementary school district or K-12 school district, the product of 10% of the elementary school maximum per-ANB payment under this section for every graduate counted under subsection (15)(a)(i) who was included in the district's spring enrollment count in the graduate's 8th grade year.
> (b) (i) for a high school district or K-12 school district, the product of 20% of the high school maximum per-ANB payment under this section for every graduate of the district in the school year 2 years prior who achieved the future ready level 2 goal as provided in 20-9-381; and
> (ii) for an elementary school district or K-12 school district, the product of 20% of the elementary school maximum per-ANB payment under this section for every graduate counted under subsection (15)(b)(i) who was included in the district's spring enrollment count in the graduate's 8th grade year.
> (c) (i) for a high school district or K-12 school district, the product of 30% of the high school maximum per-ANB payment under this section for every graduate of the district in the school year 2 years prior who achieved the future ready level 3 goal as provided in 20-9-381; and
> (ii) for an elementary school district or K-12 school district, the product of 30% of the elementary school maximum per-ANB payment under this section for every graduate counted under subsection (15)(c)(i) who was included in the district's spring enrollment count in the graduate's 8th grade year.
> (16) "Total Indian education for all payment" means the payment resulting from multiplying $25.37 for fiscal year 2026 and $26.13 for each succeeding fiscal year times the ANB of the district or $100 for each district, whichever is greater, as provided for in 20-9-329.
> (17) "Total per-ANB entitlement" means the district entitlement resulting from the following calculations and using either the current year ANB or the 3-year ANB provided for in 20-9-311:
> (a) for a high school district or a K-12 district high school program, a maximum rate of $8,317 for fiscal year 2026 and $8,567 for each succeeding fiscal year for the first ANB, decreased at the rate of 50 cents per ANB for each additional ANB of the district up through 800 ANB, with each ANB in excess of 800 receiving the same amount of entitlement as the 800th ANB;
> (b) for an elementary school district or a K-12 district elementary program without an approved and accredited junior high school, 7th and 8th grade program, or middle school, a maximum rate of $6,496 for fiscal year 2026 and $6,691 for each succeeding fiscal year for the first ANB, decreased at the rate of 20 cents per ANB for each additional ANB of the district up through 1,000 ANB, with each ANB in excess of 1,000 receiving the same amount of entitlement as the 1,000th ANB; and
> (c) for an elementary school district or a K-12 district elementary program with an approved and accredited junior high school, 7th and 8th grade program, or middle school, the sum of:
> (i) a maximum rate of $6,496 for fiscal year 2026 and $6,691 for each succeeding fiscal year for the first ANB for kindergarten through grade 6, decreased at the rate of 20 cents per ANB for each additional ANB up through 1,000 ANB, with each ANB in excess of 1,000 receiving the same amount of entitlement as the 1,000th ANB; and
> (ii) a maximum rate of $8,317 for fiscal year 2026 and $8,567 for each succeeding fiscal year for the first ANB for grades 7 and 8, decreased at the rate of 50 cents per ANB for each additional ANB for grades 7 and 8 up through 800 ANB, with each ANB in excess of 800 receiving the same amount of entitlement as the 800th ANB.
> (18) (a) "Total quality educator and qualified staff payment" means the payment resulting from multiplying $3,783 for fiscal year 2026 and $3,896 for each succeeding fiscal year by the number of full-time equivalent quality educators and qualified staff as provided in 20-9-327, or as provided in 20-9-324, for an educational entity meeting the legislative goal for competitive base pay of teachers, by two times the number of full-time equivalent quality educators and qualified staff as provided in 20-9-327.
> (b) If an educational entity qualifies for enhanced quality educator and qualified staff payments under 20-9-324 in a fiscal year, the entity retains that qualification in subsequent years unless the district fails to qualify for 2 consecutive years. After 2 consecutive years of failure to qualify, an educational entity must reestablish eligibility before the enhanced quality educator and qualified staff payments under 20-9-324 resume for the educational entity.
> (c) For a school district qualifying for the shared resource incentive under 20-9-383, the district must receive additions to the total quality educator and qualified staff payment as described in 20-9-383.
> (d) The total quality educator and qualified staff payment for a district meeting the legislative goal for countywide resource sharing under 20-3-363 must have its total quality educator and qualified staff payment under subsection (18)(a) of this section increased by 50% as described in 20-3-363.
> (19) "Total special education allocation" means the state payment distributed pursuant to 20-9-321 that is the greater of the amount resulting from multiplying $311.63 for fiscal year 2026 and $320.98 for each succeeding fiscal year by the statewide current year ANB or the amount of the previous year's total special education allocation.

**Fact:** Enactment and amendment history of 20-9-306

> History: En. Sec. 1, Ch. 633, L. 1993; amd. Sec. 1, Ch. 38, Sp. L. November 1993; amd. Secs. 1, 2, Ch. 437, L. 1997; amd. Sec. 1, Ch. 211, L. 1999; amd. Sec. 8, Ch. 11, Sp. L. May 2000; amd. Secs. 1, 2, Ch. 231, L. 2001; amd. Secs. 1, 2, Ch. 556, L. 2001; amd. Secs. 2, 3, Ch. 550, L. 2003; amd. Secs. 10, 11, Ch. 462, L. 2005; amd. Sec. 7, Ch. 4, Sp. L. December 2005; amd. Sec. 12, Ch. 1, Sp. L. May 2007; amd. Sec. 14, Ch. 486, L. 2009; amd. Sec. 26, Ch. 418, L. 2011; amd. Sec. 6, Ch. 400, L. 2013; amd. Sec. 1, Ch. 8, L. 2015; amd. Sec. 1, Ch. 60, L. 2015; amd. Sec. 1, Ch. 47, L. 2017; amd. Sec. 12, Ch. 275, L. 2017; amd. Sec. 5, Ch. 336, L. 2017; amd. Sec. 1, Ch. 24, L. 2019; amd. Sec. 1, Ch. 23, L. 2021; amd. Sec. 2, Ch. 60, L. 2021; amd. Sec. 1, Ch. 470, L. 2021; amd. Sec. 1, Ch. 31, L. 2023; amd. Sec. 6, Ch. 640, L. 2023; amd. Sec. 1, Ch. 38, L. 2025; amd. Sec. 27, Ch. 424, L. 2025; amd. Sec. 9, Ch. 482, L. 2025; amd. Sec. 2, Ch. 492, L. 2025; amd. Sec. 2, Ch. 658, L. 2025; amd. Sec. 8, Ch. 739, L. 2025.

### A2. 20-9-311, MCA (Montana Code Annotated 2025): Calculation of ANB and 3-year averaging

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0110/0200-0090-0030-0110.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-311.txt

**Fact:** Whole section: counts and days multiplier (1)-(2), quarter/half/three-quarter/full time (4)(a), under 180 hours and proficiency (4)(b)-(d), concurrent enrollment and jumpstart (4)(e), absences (5), preschool and age 19 (6), separate budget units (7), remote and resident pupils (9)-(10), youth challenge (11), extracurricular (12), greater of current-year or 3-year ANB (13)-(14)

> 20-9-311. Calculation of ANB -- 3-year averaging, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-311 Calculation of ANB -- 3-year averaging
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Calculation Of Anb -- 3-Year Averaging
> 20-9-311. Calculation of ANB -- 3-year averaging. (1) Average number belonging must be computed for each budget unit as follows:
> (a) compute an average enrollment by adding a count of regularly enrolled pupils who were enrolled as of the first Monday in October of the prior school fiscal year to a count of regularly enrolled pupils on the first Monday in February of the prior school fiscal year or the next school day if those dates do not fall on a school day, and divide the sum by two; and
> (b) multiply the average enrollment calculated in subsection (1)(a) by the sum of 180 and the approved pupil-instruction-related days for the current school fiscal year and divide by 180.
> (2) For the purpose of calculating ANB under subsection (1), up to 7 approved pupil-instruction-related days may be included in the calculation.
> (3) When a school district has approval to operate less than the minimum aggregate hours under 20-9-806, the total ANB must be calculated in accordance with the provisions of 20-9-805.
> (4) (a) Except as provided in subsection (4)(d), for the purpose of calculating ANB, enrollment in an education program:
> (i) from 180 to 359 aggregate hours of pupil instruction per school year is counted as one-quarter-time enrollment;
> (ii) from 360 to 539 aggregate hours of pupil instruction per school year is counted as half-time enrollment;
> (iii) from 540 to 719 aggregate hours of pupil instruction per school year is counted as three-quarter-time enrollment; and
> (iv) 720 or more aggregate hours of pupil instruction per school year is counted as full-time enrollment.
> (b) Except as provided in subsection (4)(d), enrollment in a program intended to provide fewer than 180 aggregate hours of pupil instruction per school year may not be included for purposes of ANB.
> (c) Enrollment in a self-paced program or course may be converted to an hourly equivalent based on the hours necessary and appropriate to provide the course within a regular classroom schedule.
> (d) A school district may include in its calculation of ANB a pupil who is enrolled in a program providing fewer than the required aggregate hours of pupil instruction required under subsection (4)(a) or (4)(b) if the pupil has demonstrated proficiency in the content ordinarily covered by the instruction as determined by the school board using district assessments. The ANB of a pupil under this subsection (4)(d) must be converted to an hourly equivalent based on the hours of instruction ordinarily provided for the content over which the student has demonstrated proficiency.
> (e) (i) Except as provided in subsection (4)(e)(ii), a pupil who is concurrently enrolled in more than one public school, program, or district may not be counted as more than one full-time pupil for ANB purposes. When a pupil is concurrently enrolled in more than one district, any fractional enrollment under subsection (4)(a) must be attributed first to a pupil's nonresident district.
> (ii) A pupil who participates in a jumpstart program under Title 20, chapter 7, part 18, may be counted as up to 1 1/4 enrollment for ANB purposes. A district providing a jumpstart program shall add one-quarter enrollment for a pupil who participated in the district's jumpstart program to the pupil's regular enrollment count under this subsection (4) in both the October and February enrollment counts following the student's participation in the jumpstart program.
> (5) When a pupil has been absent, with or without excuse, for more than 10 consecutive school days, the pupil may not be included in the enrollment count used in the calculation of the ANB unless the pupil resumes attendance prior to the day of the enrollment count.
> (6) (a) (i) The enrollment of preschool pupils in preschool programs created at the discretion of trustees as provided in 20-7-117 may not be included in the ANB calculations.
> (ii) Preschool children with disabilities receiving special education services as required under 20-7-411(3) may be included in ANB calculations based on the aggregate hours of pupil instruction as provided in subsection (4) of this section.
> (b) Except as provided in subsection (6)(c), a pupil who has reached 19 years of age by September 10 of the school year may not be included in the ANB calculations.
> (c) A pupil with disabilities who is over 19 years of age and has not yet reached 21 years of age by September 10 of the school year and who is receiving special education services from a school district pursuant to 20-7-411(4)(a) may be included in the ANB calculations if:
> (i) the student has not graduated;
> (ii) the student is eligible for special education services and is likely to be eligible for adult services for individuals with developmental disabilities due to the significance of the student's disability; and
> (iii) the student's individualized education program has identified transition goals that focus on preparation for living and working in the community following high school graduation since age 16 or the student's disability has increased in significance after age 16.
> (d) A school district providing special education services pursuant to subsection (6)(c) is encouraged to collaborate with agencies and programs that serve adults with developmental disabilities in meeting the goals of a student's transition plan.
> (7) The ANB of the regularly enrolled pupils for the public schools of a district must be based on the aggregate of all the regularly enrolled pupils attending the schools of the district, except that:
> (a) the ANB is calculated as a separate budget unit when:
> (i) a school of the district is located more than 20 miles beyond the incorporated limits of a city or town located in the district and at least 20 miles from any other school of the district, the number of regularly enrolled pupils of the school must be calculated as a separate budget unit for ANB purposes and the district must receive a basic entitlement for the school calculated separately from the other schools of the district;
> (ii) a school of the district is located more than 20 miles from any other school of the district and incorporated territory is not involved in the district, the number of regularly enrolled pupils of the school must be calculated separately for ANB purposes and the district must receive a basic entitlement for the school calculated separately from the other schools of the district;
> (iii) the superintendent of public instruction approves an application not to aggregate when geographic barriers exist affecting transportation, such as poor roads, mountains, rivers, or other obstacles to travel, that would result in an unusual hardship to the pupils of the school if they were transported to another school, the number of regularly enrolled pupils of the school must be calculated separately for ANB purposes and the district must receive a basic entitlement for the school calculated separately from the other schools of the district; or
> (iv) two or more districts reorganize or annex under the provisions of 20-6-422 or 20-6-423, the ANB and the basic entitlements of the component districts must be calculated separately for a period of 3 years following the reorganization or annexation. Each district shall retain a percentage of its basic entitlement for 3 additional years as follows:
> (A) 75% of the basic entitlement for the fourth year;
> (B) 50% of the basic entitlement for the fifth year; and
> (C) 25% of the basic entitlement for the sixth year.
> (b) when a junior high school has been approved and accredited as a junior high school, all of the regularly enrolled pupils of the junior high school must be considered as high school district pupils for ANB purposes;
> (c) when a middle school has been approved and accredited, all pupils below the 7th grade must be considered elementary school pupils for ANB purposes and the 7th and 8th grade pupils must be considered high school pupils for ANB purposes; or
> (d) when a school has been designated as nonaccredited by the board of public education because of failure to meet the board of public education's assurance and performance standards, the regularly enrolled pupils attending the nonaccredited school are not eligible for ANB calculation purposes, nor will an ANB for the nonaccredited school be used in determining the BASE funding program for the district.
> (8) The district shall provide the superintendent of public instruction with semiannual reports of school attendance, absence, and enrollment for regularly enrolled students, using a format determined by the superintendent.
> (9) (a) Except as provided in subsections (9)(b) and (9)(c), enrollment in a basic education program provided by the district through any combination of in-person or remote instruction may be included for ANB purposes only if the pupil is offered access to the complete range of educational services for the basic education program required by the accreditation standards adopted by the board of public education.
> (b) Access to school programs and services for a student placed by the trustees in a private program for special education may be limited to the programs and services specified in an approved individual education plan supervised by the district.
> (c) Access to school programs and services for a student who is incarcerated in a facility, other than a youth detention center, may be limited to the programs and services provided by the district at district expense under an agreement with the incarcerating facility.
> (d) This subsection (9) may not be construed to require a school district to offer access to activities governed by an organization having jurisdiction over interscholastic activities, contests, and tournaments to a pupil who is not otherwise eligible under the rules of the organization.
> (10) A district may include only, for ANB purposes, an enrolled pupil who is otherwise eligible under this title and who is:
> (a) a resident of the district or a nonresident student admitted by trustees under a student attendance agreement and who is attending a school or an offsite instructional setting of the district;
> (b) unable to attend school due to a medical reason certified by a medical doctor and receiving individualized educational services supervised by the district, at district expense, at a home or facility that does not offer an educational program;
> (c) unable to attend school due to the student's incarceration in a facility, other than a youth detention center, and who is receiving individualized educational services supervised by the district, at district expense, at a home or facility that does not offer an educational program;
> (d) receiving special education and related services, other than day treatment, under a placement by the trustees at a private nonsectarian school or private program if the pupil's services are provided at the district's expense under an approved individual education plan supervised by the district;
> (e) participating in the running start program at district expense under 20-9-706;
> (f) receiving educational services, provided by the district, using appropriately licensed district staff at a private residential program or private residential facility licensed by the department of public health and human services;
> (g) enrolled in an educational program or course provided at district expense using remote delivery methods, including but not limited to tutoring, distance learning programs, online programs, and technology delivered learning programs. The pupil:
> (i) must meet the residency requirements for that district as provided in 1-1-215;
> (ii) shall live in the district and must be eligible for educational services under the Individuals With Disabilities Education Act or under 29 U.S.C. 794; or
> (iii) must be enrolled in the educational program or course under a mandatory attendance agreement as provided in 20-5-321; or
> (iv) must be receiving remote instruction under 20-7-118(1)(c).
> (h) a resident of the district attending the Montana youth challenge program or a Montana job corps program under an interlocal agreement with the district under 20-9-707.
> (11) A district shall, for ANB purposes, calculate the enrollment of an eligible Montana youth challenge program participant as half-time enrollment.
> (12) (a) A district may, for ANB purposes, include in the October and February enrollment counts an individual who is otherwise eligible under this title and who during the prior school year:
> (i) resided in the district;
> (ii) was not enrolled in the district or was not enrolled full time; and
> (iii) completed an extracurricular activity with a duration of at least 6 weeks.
> (b) (i) Except as provided in subsection (12)(b)(ii), each completed extracurricular activity under subsection (12)(a) may be counted as one-sixteenth enrollment for the individual, but under this subsection (12) the individual may not be counted as more than one full-time enrollment for ANB purposes.
> (ii) Each completed extracurricular activity lasting longer than 18 weeks may be counted as one-eighth enrollment.
> (c) For the purposes of this section, "extracurricular activity" means:
> (i) a sport or activity sanctioned by an organization having jurisdiction over interscholastic activities, contests, and tournaments;
> (ii) an approved career and technical student organization, pursuant to 20-7-306; or
> (iii) a school theater production.
> (13) (a) For an elementary or high school district that has been in existence for 3 years or more, the district's maximum general fund budget and BASE budget for the ensuing school fiscal year must be calculated using the current year ANB for all budget units or the 3-year average ANB for all budget units, whichever generates the greatest maximum general fund budget.
> (b) For a K-12 district that has been in existence for 3 years or more, the district's maximum general fund budget and BASE budget for the ensuing school fiscal year must be calculated separately for the elementary and high school programs pursuant to subsection (13)(a) and then combined.
> (14) The term "3-year ANB" means an average ANB over the most recent 3-year period, calculated by:
> (a) adding the ANB for the budget unit for the ensuing school fiscal year to the ANB for each of the previous 2 school fiscal years; and
> (b) dividing the sum calculated under subsection (14)(a) by three.

**Fact:** Enactment and amendment history of 20-9-311

> History: En. 75-6902 by Sec. 252, Ch. 5, L. 1971; amd. Sec. 1, Ch. 345, L. 1973; amd. Sec. 1, Ch. 343, L. 1974; amd. Sec. 3, Ch. 352, L. 1974; amd. Sec. 1, Ch. 373, L. 1974; amd. Sec. 1, Ch. 132, L. 1975; R.C.M. 1947, 75-6902(part); amd. Sec. 8, Ch. 288, L. 1979; amd. Sec. 1, Ch. 498, L. 1987; amd. Sec. 6, Ch. 337, L. 1989; amd. Sec. 27, Ch. 11, Sp. L. June 1989; amd. Sec. 1, Ch. 250, L. 1991; amd. Secs. 20, 33, Ch. 633, L. 1993; amd. Sec. 1, Ch. 212, L. 1997; amd. Sec. 7, Ch. 430, L. 1997; amd. Sec. 10, Ch. 343, L. 1999; amd. Sec. 1, Ch. 252, L. 2001; amd. Sec. 11, Ch. 138, L. 2005; amd. Sec. 3, Ch. 215, L. 2005; amd. Sec. 13, Ch. 462, L. 2005; amd. Sec. 11, Ch. 510, L. 2005; amd. Sec. 8, Ch. 4, Sp. L. December 2005; amd. Sec. 13, Ch. 1, Sp. L. May 2007; amd. Sec. 2, Ch. 137, L. 2009; amd. Sec. 10, Ch. 400, L. 2013; amd. Sec. 1, Ch. 157, L. 2015; amd. Sec. 2, Ch. 18, L. 2021; amd. Sec. 1, Ch. 269, L. 2021; amd. Sec. 2, Ch. 406, L. 2021; amd. Sec. 5, Ch. 580, L. 2023; amd. Sec. 7, Ch. 608, L. 2023; amd. Sec. 5, Ch. 96, L. 2025; amd. Sec. 2, Ch. 162, L. 2025; amd. Sec. 8, Ch. 439, L. 2025; amd. Sec. 14, Ch. 466, L. 2025; amd. Sec. 2, Ch. 672, L. 2025.

### A3. 20-9-313, MCA (Montana Code Annotated 2025): Circumstances under which regular ANB may be increased

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0130/0200-0090-0030-0130.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-313.txt

**Fact:** Whole section: new or reopened schools, closures, early graduation

> 20-9-313. Circumstances under which regular ANB may be increased, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-313 Circumstances under which regular ANB may be increased
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Circumstances Under Which Regular Anb May Be Increased
> 20-9-313. Circumstances under which regular ANB may be increased. The average number belonging of a budget unit of a school district, calculated in accordance with the ANB formula prescribed in 20-9-311, may be increased when:
> (1) the opening of a new elementary school or the reopening of an elementary school has been approved in accordance with 20-6-502. An increase in the average number belonging for the appropriate budget unit resulting from the opening or reopening of the school must be established by the county superintendent and approved, disapproved, or adjusted by the superintendent of public instruction.
> (2) the opening or reopening of a high school or a branch of the county high school has been approved in accordance with 20-6-503, 20-6-504, or 20-6-505. An increase in the average number belonging for the appropriate budget unit must be established by the county superintendent's estimate, after an investigation of the probable number of pupils that will attend the high school.
> (3) a district anticipates an increase in the average number belonging due to the closing of a private or public school in the district or a neighboring district. The estimated increase in average number belonging for the appropriate budget unit must be established by the trustees and the county superintendent and approved, disapproved, or adjusted by the superintendent of public instruction no later than the fourth Monday in June.
> (4) a high school district provides early graduation for a student who completes graduation requirements in less than eight semesters or the equivalent amount of secondary school enrollment. The increase must be established by the trustees as though the student had attended to the end of the school fiscal year and must be approved, disapproved, or adjusted by the superintendent of public instruction.

**Fact:** Enactment and amendment history of 20-9-313

> History: En. 75-6903 by Sec. 253, Ch. 5, L. 1971; amd. Sec. 4, Ch. 345, L. 1973; amd. Sec. 2, Ch. 343, L. 1974; amd. Sec. 1, Ch. 141, L. 1975; R.C.M. 1947, 75-6903; amd. Sec. 4, Ch. 334, L. 1979; amd. Sec. 2, Ch. 148, L. 1981; amd. Sec. 7, Ch. 337, L. 1989; amd. Sec. 6, Ch. 466, L. 1993; amd. Sec. 11, Ch. 343, L. 1999; amd. Sec. 14, Ch. 1, Sp. L. May 2007; amd. Sec. 6, Ch. 240, L. 2023; amd. Sec. 6, Ch. 96, L. 2025.

### A4. 20-9-314, MCA (Montana Code Annotated 2025): Repealed

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0140/0200-0090-0030-0140.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-314.txt

**Fact:** Whole section: repealed by Ch. 240, L. 2023

> 20-9-314. Repealed, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-314 Repealed
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Repealed
> 20-9-314. Repealed. Sec. 8, Ch. 240, L. 2023.

**Fact:** Enactment and amendment history of 20-9-314

> History: En. 75-6904 by Sec. 254, Ch. 5, L. 1971; amd. Sec. 1, Ch. 113, L. 1973; R.C.M. 1947, 75-6904; amd. Sec. 1, Ch. 484, L. 1979; amd. Sec. 1, Ch. 203, L. 1981; amd. Sec. 8, Ch. 337, L. 1989; amd. Sec. 10, Ch. 555, L. 1991; amd. Sec. 21, Ch. 633, L. 1993; amd. Sec. 37, Ch. 18, L. 1995; amd. Sec. 19, Ch. 22, L. 1997; amd. Sec. 16, Ch. 237, L. 2001; amd. Sec. 14, Ch. 462, L. 2005; amd. Sec. 15, Ch. 1, Sp. L. May 2007; amd. Sec. 11, Ch. 400, L. 2013; amd. Sec. 1, Ch. 259, L. 2017; amd. Sec. 3, Ch. 128, L. 2019; amd. Sec. 1, Ch. 107, L. 2021; amd. Sec. 4, Ch. 551, L. 2021.

### A5. 20-9-327, MCA (Montana Code Annotated 2025): Quality educator and qualified staff payment

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0270/0200-0090-0030-0270.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-327.txt

**Fact:** Whole section: eligible entities (1), distribution (2), who counts as quality educator (3)(a) and qualified staff (3)(b)

> 20-9-327. Quality educator and qualified staff payment, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-327 Quality educator and qualified staff payment
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Quality Educator And Qualified Staff Payment
> 20-9-327. Quality educator and qualified staff payment. (1) (a) The state shall provide a quality educator and qualified staff payment as calculated in 20-9-306 to the following educational entities:
> (i) public school districts, as defined in 20-6-101 and 20-6-701;
> (ii) special education cooperatives, as described in 20-7-451;
> (iii) the Montana school for the deaf and blind, as described in 20-8-101;
> (iv) correctional facilities, as defined in 41-5-103; and
> (v) the Montana youth challenge program.
> (b) A special education cooperative that has not met the requirements of 20-7-454 may not be funded under the provisions of this section except by approval of the superintendent of public instruction.
> (2) (a) The quality educator and qualified staff payment for special education cooperatives must be distributed directly to special education cooperatives by the superintendent of public instruction.
> (b) The quality educator and qualified staff payment for the Montana school for the deaf and blind must be distributed to the Montana school for the deaf and blind.
> (c) The quality educator and qualified staff payment for Pine Hills correctional facility and the facility under contract with the department of corrections for female, as defined in 1-1-209, youth must be distributed to those facilities by the department of corrections.
> (d) The quality educator and qualified staff payment for the Montana youth challenge program must be distributed to that program by the department of military affairs.
> (3) (a) The number of quality educators is the number of full-time equivalent educators, as reported to the superintendent of public instruction for accreditation purposes in the previous school year, each of whom:
> (i) holds a valid certificate under the provisions of 20-4-106 and is employed by an educational entity listed in subsection (1) in a position that requires an educator license in accordance with the administrative rules adopted by the board of public education; or
> (ii) holds an American Indian language and culture specialist license and is employed by an entity listed in subsection (1) to provide instruction in American Indian language and culture.
> (b) The number of qualified staff is the number of full-time equivalent staff, each of whom is employed by:
> (i) an educational entity listed in subsection (1) to provide services to students as a licensed professional under 37-8-405, 37-8-415, 37-11-301, 37-15-301, 37-17-302, 37-24-301, 37-25-309, 37-39-308, 37-39-309, or 37-39-311;
> (ii) an educational entity listed in subsection (1) and has been issued an emergency authorization of employment under 20-4-111 for that entity for no more than 3 school years;
> (iii) a public school district, as defined in 20-6-101 and 20-6-701, as clerk of the district and performs the functions described in 20-3-325(3);
> (iv) an educational entity listed in subsection (1) as an advanced opportunity facilitator; or
> (v) an educational entity listed in subsection (1) to provide educational sign language interpreting for deaf and hard-of-hearing students and meets the qualifications for educational sign language interpreting established by the board of public education.

**Fact:** Enactment and amendment history of 20-9-327

> History: En. Sec. 1, Ch. 4, Sp. L. December 2005; amd. Sec. 8, Ch. 94, L. 2007; amd. Sec. 1, Ch. 354, L. 2007; amd. Sec. 16, Ch. 1, Sp. L. May 2007; amd. Sec. 5, Ch. 442, L. 2015; amd. Sec. 3, Ch. 344, L. 2019; amd. Sec. 4, Ch. 339, L. 2021; amd. Sec. 9, Ch. 685, L. 2023; amd. Sec. 16, Ch. 713, L. 2023; amd. Sec. 11, Ch. 482, L. 2025; amd. Sec. 3, Ch. 536, L. 2025; amd. Sec. 4, Ch. 594, L. 2025; amd. Sec. 7, Ch. 671, L. 2025; amd. Sec. 16, Ch. 778, L. 2025.

### A6. 20-9-324, MCA (Montana Code Annotated 2025): Teacher base pay incentive

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0240/0200-0090-0030-0240.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-324.txt

**Fact:** Whole section: enhanced payment (1), goal of 11 times the payment and 62/64/66/68/70% of average pay (2), December 1 data (3), definitions (4)

> 20-9-324. Incentives for educational entities meeting legislative goal for competitive base pay of teachers -- definitions, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-324 Incentives for educational entities meeting legislative goal for competitive base pay of teachers -- definitions
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Incentives For Educational Entities Meeting Legislative Goal For Competitive Base Pay Of Teachers -- Definitions
> 20-9-324. Incentives for educational entities meeting legislative goal for competitive base pay of teachers -- definitions. (1) An educational entity eligible for a quality educator and qualified staff payment under 20-9-327 must receive an enhanced quality educator and qualified staff payment for all quality educators and qualified staff, calculated as provided in 20-9-306, if it meets the legislative goal for competitive base pay of teachers in subsection (2).
> (2) The legislative goal for competitive base pay of teachers is a teacher base pay in an educational entity that in the applicable year:
> (a) is equal to at least 11 times the quality educator and qualified staff payment amount provided in 20-9-306; and
> (b) is not less than the following percentages of the teacher average pay in the prior fiscal year in the educational entity:
> (i) in fiscal year 2026, not less than 62%;
> (ii) in fiscal year 2027, not less than 64%;
> (iii) in fiscal year 2028, not less than 66%;
> (iv) in fiscal year 2029, not less than 68%; and
> (v) in fiscal year 2030 and succeeding fiscal years, not less than 70%.
> (3) An educational entity seeking an incentive for the subsequent school fiscal year under this section shall, by December 1, provide the data necessary, as determined by the superintendent of public instruction, to verify
> that the educational entity has met the legislative goal established in subsection (2) for the current year.
> (4) For the purposes of this section, the following definitions apply:
> (a) "Educational entity" means:
> (i) public school districts, as defined in 20-6-101 and 20-6-701;
> (ii) special education cooperatives, as described in 20-7-451;
> (iii) the Montana school for the deaf and blind, as described in 20-8-101;
> (iv) correctional facilities, as defined in 41-5-103; and
> (v) the Montana youth challenge program.
> (b) "Full-time equivalent teacher" means a teacher who is contracted for employment for the entire academic year, fulfilling professional responsibilities throughout all periods of the day when the educational entity offers instruction. This includes time spent preparing for classes, delivering instruction, mentoring others, and performing other duties set forth in the teacher's job description or individual contract or in the collective bargaining agreement governing the teacher's employment.
> (c) "Teacher" means an individual who:
> (i) holds a current class 1, 2, 4, 5, 6, or 7 license issued by the office of public instruction under rules adopted by the board of public education pursuant to 20-4-102; and
> (ii) is employed by an educational entity in an instructional position requiring teacher licensure.
> (d) "Teacher average pay" means the total compensation paid by an educational entity to all of its teachers, not including bonuses, stipends, or extended duty contracts, divided by the total full-time equivalent teachers employed by the entity.
> (e) "Teacher base pay" means the lowest salary for a full-time equivalent beginning teacher for the current year as incorporated in the educational entity's collective bargaining agreement or a memorandum of understanding executed between the entity and the applicable union if the teachers' employment is covered by a collective bargaining agreement pursuant to Title 39, chapter 31, or incorporated in the entity's policy if the teachers' employment is not covered by a collective bargaining agreement, not including bonuses, stipends, or extended duty contracts.

**Fact:** Enactment and amendment history of 20-9-324

> History: En. Sec. 1, Ch. 60, L. 2021; amd. Sec. 1, Ch. 515, L. 2023; amd. Sec. 10, Ch. 482, L. 2025.

### A7. 20-9-383, MCA (Montana Code Annotated 2025): Resource sharing incentive

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0830/0200-0090-0030-0830.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-383.txt

**Fact:** Whole section: begins FY 2027; 0.33 FTE shared staff count as 1.0 in each district

> 20-9-383. Incentives for school districts based on sharing resources, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-383 Incentives for school districts based on sharing resources
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Incentives For School Districts Based On Sharing Resources
> 20-9-383. Incentives for school districts based on sharing resources. (1) Beginning in school fiscal year 2027, a school district must receive an enhanced quality educator and qualified staff payment, calculated as provided in 20-9-306 and this section, if it meets the legislative goals for resource sharing as described in this section.
> (2) If two or more school districts, or three or more school districts when one district is either an elementary or high school district of a unified school system, cooperate to jointly employ an individual who qualifies as a quality educator or qualified staff under 20-9-327, with each district employing the individual as no less than a 0.33 full-time equivalent employee, that employee must be counted as a 1.0 full-time equivalent employee for the purposes of calculating the total quality educator and qualified staff payment provided in 20-9-306 for each district participating in the joint employment of the individual.
> (3) Joint employment for school districts [is met] if the districts employ the individual directly or through the terms of a multidistrict agreement as provided in 20-3-363.

**Fact:** Enactment and amendment history of 20-9-383

> History: En. Sec. 16, Ch. 482, L. 2025.

### A8. 20-9-328, MCA (Montana Code Annotated 2025): At-risk student payment

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0280/0200-0090-0030-0280.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-328.txt

**Fact:** Whole section: distributed like federal Title I, prorated to appropriation

> 20-9-328. At-risk student payment, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-328 At-risk student payment
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> At-Risk Student Payment
> 20-9-328. At-risk student payment. (1) The state shall provide an at-risk student payment to public school districts, as defined in 20-6-101 and 20-6-701, for at-risk students, as defined in 20-1-101 and referred to in 20-9-309.
> (2) The at-risk student payment must be distributed to public school districts by the office of public instruction in the same manner that the office of public instruction allocates the funds received under 20 U.S.C. 6332, et seq. The office of public instruction shall prorate payments to districts based upon the available appropriation.
> (3) The office of public instruction shall report to the governor and the legislature in accordance with 5-11-210 on the change in status of standardized test scores, graduation rates, and drop-out rates of at-risk students.

**Fact:** Enactment and amendment history of 20-9-328

> History: En. Sec. 2, Ch. 4, Sp. L. December 2005; amd. Sec. 2, Ch. 118, L. 2013; amd. Sec. 54, Ch. 261, L. 2021.

### A9. 20-9-329, MCA (Montana Code Annotated 2025): Indian education for all payment

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0290/0200-0090-0030-0290.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-329.txt

**Fact:** Whole section: purpose and deposit (1)-(3), restricted use and annual report (4), reduction for failure to report or misspending (5), public list (6)

> 20-9-329. Indian education for all payment, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-329 Indian education for all payment
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Indian Education For All Payment
> 20-9-329. Indian education for all payment. (1) Except as provided in subsection (5), the state shall provide an Indian education for all payment to public school districts, as defined in 20-6-101 and 20-6-701, to implement the provisions of Article X, section 1(2), of the Montana constitution and Title 20, chapter 1, part 5.
> (2) The Indian education for all payment is calculated as provided in 20-9-306 and is a component of the BASE budget of the district.
> (3) The district shall deposit the payment in the general fund of the district.
> (4) (a) A public school district that receives an Indian education for all payment may not divert the funds to any purpose other than curriculum development of an American Indian studies program, providing curriculum and materials to students for the program, and providing training to teachers about the program's curriculum and materials.
> (b) A public school district shall file an annual report with the office of public instruction, in a form and by a date prescribed by the superintendent of public instruction, that specifies how the Indian education for all funds were expended in the prior school fiscal year in sufficient detail to ensure that all the funds were properly spent for the purposes under subsection (4)(a) In addition to the expenditure reporting, the report must include detailed descriptions of:
> (i) the instruction provided to certified personnel and students as required under 20-1-503; and
> (ii) how this instruction was developed cooperatively with the advice and assistance of Montana tribes pursuant to Title 20, chapter 1, part 5.
> (5) (a) If a school district fails to file the annual report required under subsection (4), the office of public instruction shall reduce the school district's BASE and maximum budget limits and BASE aid funding by the full amount of the Indian education for all payment for subsequent school fiscal years until the report is filed.
> (b) If a school district files a report failing to show that all funds received under this section were spent for the purposes of subsection (4)(a), the office of public instruction shall reduce the school district's BASE and maximum budget limits and BASE aid funding under this section for the subsequent fiscal year by the amount of funding received that was not spent for the purposes of subsection (4)(a).
> (6) (a) The office of public instruction shall publish an annual report on the office's website listing any school districts that fail to report or satisfactorily report under subsection (4) of this section.
> (b) When a school district fails to report or satisfactorily report under subsection (4) of this section, this failure must be noted in the school accreditation status reports established by the board of public education pursuant to 20-7-102.

**Fact:** Enactment and amendment history of 20-9-329

> History: En. Sec. 3, Ch. 4, Sp. L. December 2005; amd. Sec. 17, Ch. 1, Sp. L. May 2007; amd. Sec. 4, Ch. 718, L. 2023; amd. Sec. 5, Ch. 557, L. 2025.

### A10. 20-9-330, MCA (Montana Code Annotated 2025): American Indian achievement gap payment

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0300/0200-0090-0030-0300.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-330.txt

**Fact:** Whole section

> 20-9-330. American Indian achievement gap payment, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-330 American Indian achievement gap payment
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> American Indian Achievement Gap Payment
> 20-9-330. American Indian achievement gap payment. (1) The state shall provide an American Indian achievement gap payment to public school districts, as defined in 20-6-101 and 20-6-701, for the purpose of closing the educational achievement gap that exists between American Indian students and non-Indian students.
> (2) (a) The American Indian achievement gap payment is calculated as provided in 20-9-306, using the number of American Indian students enrolled in the district based on the count of regularly enrolled students on the first Monday in October of the prior school year as reported to the office of public instruction.
> (b) A school district may not require a student to disclose the student's race.
> (3) The district shall deposit the payment in the general fund of the district.
> (4) The office of public instruction shall report to the governor and the legislature in accordance with 5-11-210 on the change in status of standardized test scores, graduation rates, and drop-out rates of American Indian students.

**Fact:** Enactment and amendment history of 20-9-330

> History: En. Sec. 4, Ch. 4, Sp. L. December 2005; amd. Sec. 18, Ch. 1, Sp. L. May 2007; amd. Sec. 3, Ch. 118, L. 2013; amd. Sec. 55, Ch. 261, L. 2021.

### A11. 20-9-325, MCA (Montana Code Annotated 2025): Data-for-achievement payment

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0250/0200-0090-0030-0250.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-325.txt

**Fact:** Whole section

> 20-9-325. Data-for-achievement payment, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-325 Data-for-achievement payment
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Data-For-Achievement Payment
> 20-9-325. Data-for-achievement payment. (1) The state shall provide a data-for-achievement payment to public school districts as defined in 20-6-101 and 20-6-701. The data-for-achievement payment is calculated as provided in 20-9-306.
> (2) Funds received for the data-for-achievement payment must be used by a school district to pay for access fees or other costs associated with use of or participation in the statewide data system administered by the office of public instruction or a comparable data system provided by a private vendor, including data entry and staff training on use of the systems.
> (3) Unless funds are otherwise appropriated at higher amounts by the legislature, the office of public instruction may spend no more than $500,000 per biennium for the purposes of mediating with vendors, developing a plan, preparing a request for proposal solicitation package, managing the vendor contract, and implementing a plan with school districts for the statewide data system. This limitation does not apply if the office of public instruction develops and administers the statewide data system without a vendor.

**Fact:** Enactment and amendment history of 20-9-325

> History: En. Sec. 2, Ch. 400, L. 2013; amd. Sec. 2, Ch. 60, L. 2015.

### A12. 20-9-381, MCA (Montana Code Annotated 2025): Future ready payment

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0810/0200-0090-0030-0810.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-381.txt

**Fact:** Whole section: begins FY 2028; goal levels 1-3; definitions

> 20-9-381. Future ready payment -- purpose -- calculation -- definitions, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-381 Future ready payment -- purpose -- calculation -- definitions
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Future Ready Payment -- Purpose -- Calculation -- Definitions
> 20-9-381. Future ready payment -- purpose -- calculation -- definitions. (1) Beginning in fiscal year 2028, the state shall provide a future ready payment to school districts. The payment is composed of incentive amounts as described in 20-9-306 and this section. The purpose of the payment is to:
> (a) expand personalized career and technical education opportunities for middle school and high school pupils;
> (b) reduce out-of-pocket costs for pupils and families in support of a pupil's postsecondary success;
> (c) empower pupils to actively engage in forming their postsecondary success path; and
> (d) provide expanded flexibility to districts to support the alignment of each pupil's postsecondary success path with each pupil's individual interests, passions, strengths, needs, and culture.
> (2) The incentive amount of the future ready payment is based on three goal levels:
> (a) goal level 1, high school graduates who while in high school earned 15 or more postsecondary or CTE-equivalent credits;
> (b) goal level 2, high school graduates who while in high school earned 30 or more postsecondary or CTE-equivalent credits; and
> (c) goal level 3, high school graduates who while in high school earned an associate-level degree.
> (3) (a) A high school graduate may reach goal levels 1 and 2 using any combination of postsecondary and CTE-equivalent credits.
> (b) A high school graduate who achieves a higher future ready goal level does not generate a lower goal level payment.
> (4) For the purposes of 20-9-382 and this section, the following definitions apply:
> (a) "CTE-equivalent credit" means the career and technical education (CTE) credit value ascribed by the department of labor and industry as set forth in 20-9-382.
> (b) (i) "Postsecondary credit" means the successful completion of a course of study by a student enrolled in a high school district or K-12 school district that results in the student's eligibility for transcripted credit within the Montana university system.
> (ii) No later than December 1, the commissioner of higher education shall provide to the office of public instruction an annually updated list of the criteria of courses of study, including any completion or examination requirements, that a high school student may take that result in eligibility for transcripted credit at any unit of the Montana university system based on the adopted policies of the board of regents of higher education. If the number of credits differs based on examination results, the list must include these differentiated credit values. The list submitted applies to the achievements of high school graduates from the prior school year.

**Fact:** Enactment and amendment history of 20-9-381

> History: En. Sec. 14, Ch. 482, L. 2025.

### A13. 20-9-376, MCA (Montana Code Annotated 2025): Purpose of increased funding beyond inflation

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0760/0200-0090-0030-0760.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-376.txt

**Fact:** Whole section

> 20-9-376. Purpose of increased funding beyond inflation, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-376 Purpose of increased funding beyond inflation
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Purpose Of Increased Funding Beyond Inflation
> 20-9-376. Purpose of increased funding beyond inflation. The increases in state funding of BASE aid, as defined in 20-9-306, that a school district uses to increase its previous year's adopted general fund budget by an amount in excess of the inflation calculated in compliance with 20-9-326 are for the purpose of assisting school districts in meeting costs of implementing the changes to the Administrative Rules of Montana adopted by the Montana board of public education during fiscal years 2012 and 2013 and to continue to enhance efforts at improving academic achievement for students enrolled in Montana's public schools.

**Fact:** Enactment and amendment history of 20-9-376

> History: En. Sec. 33, Ch. 400, L. 2013.

### A14. 20-9-384, MCA (Montana Code Annotated 2025): School funding data dashboard

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0840/0200-0090-0030-0840.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-384.txt

**Fact:** Whole section

> 20-9-384. School funding data dashboard, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-384 School funding data dashboard
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> School Funding Data Dashboard
> 20-9-384. School funding data dashboard. (1) The legislative fiscal analyst shall develop publicly available and interactive data tools related to school funding. The purpose of these tools is to help Montanans better understand school funding and to assist policymakers in monitoring the status of school funding.
> (2) The data tools must:
> (a) be based on the most accurate and current financial data available;
> (b) allow for longitudinal analysis and disaggregation based on district type, size, and location; and
> (c) include data measures related to but not limited to:
> (i) the percent of total K-12 revenues provided by the state's share as defined in 20-9-306;
> (ii) the percent of total K-12 revenues made up of property tax revenue;
> (iii) the equitable distribution of the state's share and the equity of the funding formula;
> (iv) base, average, and top teacher and administrator salaries compared regionally, nationally, and by state rankings; and
> (v) other data measures as determined by the legislative fiscal analyst or as directed by the legislative finance committee.
> (3) In developing the data tools, the legislative fiscal analyst shall collaborate with:
> (a) the board of public education;
> (b) the office of public instruction;
> (c) the governor's office of budget and program planning;
> (d) the legislative services division; and
> (e) other organizations or entities as determined by the legislative fiscal analyst or as directed by the legislative finance committee.

**Fact:** Enactment and amendment history of 20-9-384

> History: En. Sec. 17, Ch. 482, L. 2025.

### A15. 20-9-326, MCA (Montana Code Annotated 2025): Inflation adjustments

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0260/0200-0090-0030-0260.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-326.txt

**Fact:** Whole section: inflation factor (1), present law base capped at 3% (2)(a), legislature not bound (2)(b), reporting (3), consumer price index (4)

> 20-9-326. Annual inflation-related adjustments to basic entitlements and per-ANB entitlements -- reporting, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-326 Annual inflation-related adjustments to basic entitlements and per-ANB entitlements -- reporting
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Annual Inflation-Related Adjustments To Basic Entitlements And Per-Anb Entitlements -- Reporting
> 20-9-326. Annual inflation-related adjustments to basic entitlements and per-ANB entitlements -- reporting. (1) In preparing and submitting an agency budget pursuant to 17-7-111 and 17-7-112, the superintendent of public instruction shall determine the inflation factor for the basic and per-ANB entitlements, the data-for-achievement payment, the per-ANB amount used to calculate the total special education allocation in 20-9-306, and the general fund payments in 20-9-327 through 20-9-330 in each fiscal year of the ensuing biennium. The inflation factor is calculated as follows:
> (a) for the first year of the biennium, divide the consumer price index for July 1 of the prior calendar year by the consumer price index for July 1 of the calendar year 3 years prior to the prior calendar year and raise the resulting ratio to the power of one-third; and
> (b) for the second year of the biennium, divide the consumer price index for July 1 of the current calendar year by the consumer price index for July 1 of the calendar year 3 years prior to the current calendar year and raise the resulting ratio to the power of one-third.
> (2) (a) The present law base for the entitlements referenced in subsection (1) of this section, calculated under Title 17, chapter 7, part 1, must consist of any enrollment increases or decreases plus the inflation factor calculated pursuant to this section, not to exceed 3% in each year, applied to both years of the biennium.
> (b) This subsection (2) does not limit the superintendent or the governor from recommending, or limit the legislature from adopting, inflationary adjustments other than those calculated in this section.
> (3) Beginning in fiscal year 2026 and then every even-numbered fiscal year thereafter, the superintendent of public instruction shall provide a report no later than September 1 to the education interim budget committee and the education interim committee and no later than December 31 to the legislative finance committee, in accordance with 5-11-210, regarding the educational relevance in the implementation of this section. The report must include:
> (a) the increase in funding over the prior year on a per-ANB basis for the BASE aid elements represented in [20-9-306(2)(a) through (2)(f) and (2)(h)] budgeted to be provided to school districts in the current fiscal year and provided to school districts in the preceding 5 fiscal years, which must be reported in both dollar and percentage amounts, with the six percentages rounded to the nearest one hundredth;
> (b) the percentage change from July of the preceding year to July of the applicable year in the consumer price index for the current year and the preceding 5 years, with the six percentages rounded to the nearest one hundredth; and
> (c) a cumulative numerical comparison of the difference between the percentages reported in subsections (3)(a) and (3)(b), rounded to the nearest one hundredth.
> (4) For the purposes of this section, "consumer price index" means the consumer price index, U.S. city average, all urban consumers, for all items, using the 1982-84 base of 100, as published by the bureau of labor statistics of the U.S. department of labor.

**Fact:** Enactment and amendment history of 20-9-326

> History: En. Sec. 1, Ch. 550, L. 2003; amd. Sec. 13, Ch. 400, L. 2013; amd. Sec. 2, Ch. 470, L. 2021; amd. Sec. 1, Ch. 244, L. 2025.

### A16. 20-9-321, MCA (Montana Code Annotated 2025): Allowable cost payment for special education

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0210/0200-0090-0030-0210.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-321.txt

**Fact:** Whole section: factors (3), 52.5/17.5/25/5% split (4)(a), block grants, cooperatives, disproportionate cost reimbursement of at least 40% (4)(b), 25% local match and reversion (6)-(7), advance (8)

> 20-9-321. Allowable cost payment for special education, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-321 Allowable cost payment for special education
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Allowable Cost Payment For Special Education
> 20-9-321. Allowable cost payment for special education. (1) As used in this section, "ANB" means the current year ANB.
> (2) The 3-year average ANB provided for in 20-9-311 does not apply to the calculation and distribution of state special education allowable cost payments provided for in this section.
> (3) For the purpose of establishing the allowable cost payment for a current year special education program for a school district, the superintendent of public instruction shall determine the total special education payment to a school district or special education cooperative using the following factors:
> (a) the district ANB student count as established pursuant to 20-9-311 and 20-9-313;
> (b) a per-ANB amount for the special education instructional block grant;
> (c) a per-ANB amount for the special education-related services block grant;
> (d) an amount for cooperatives meeting the requirements of 20-7-457, to compensate for the additional costs of operations and maintenance, travel, supportive services, recruitment, and administration; and
> (e) any other data required by the superintendent of public instruction to administer the provisions of this section.
> (4) (a) The total special education allocation must be distributed according to the following formula:
> (i) 52.5% through instructional block grants;
> (ii) 17.5% through related services block grants;
> (iii) 25% to reimbursement of local districts; and
> (iv) 5% to special education cooperatives for administration and travel.
> (b) Special education allowable cost payments outlined in subsection (4)(a) must be granted to each school district and cooperative with a special education program as follows:
> (i) The instructional block grant limit prescribed in subsection (4)(a)(i) must be awarded to each school district, based on the district ANB and the per-ANB special education instructional amount.
> (ii) The special education-related services block grant limit prescribed in subsection (4)(a)(ii) must be awarded to each school district that is not a cooperative member, based on the district ANB and the per-ANB special education-related services amount, or to a cooperative that meets the requirements of 20-7-457. The special education-related services block grant amount for districts that are members of approved cooperatives must be awarded to the cooperatives.
> (iii) If a district's allowable costs of special education exceed the total of the special education instructional and special education-related services block grant plus the required district match required by subsection (6), the district is eligible to receive at least a 40% reimbursement of the additional costs. To ensure that the total of reimbursements to all districts does not exceed 25% of the total special education allocation limit established in subsection (4)(a)(iii), reimbursement must be made to districts for amounts that exceed a threshold level calculated annually by the office of public instruction. The threshold level is calculated as a percentage amount above the sum of the district's block grants plus the required district match.
> (iv) Of the amount distributed under subsection (4)(a)(iv), three-fifths must be distributed based on the ANB count of the school districts that are members of the special education cooperative and two-fifths must be distributed based on distances, population density, and the number of itinerant personnel under rules adopted by the superintendent of public instruction.
> (5) The superintendent of public instruction shall adopt rules necessary to implement this section.
> (6) A district shall provide a 25% local contribution for special education, matching every $3 of state special education instructional and special education-related services block grants with at least one local dollar. A district that is a cooperative member is required to provide the 25% match of the special education-related services grant amount to the special education cooperative.
> (7) The superintendent of public instruction shall determine the actual district match based on the trustees' reports. Any unmatched portion reverts to the state and must be subtracted from the district's ensuing year's special education allowable cost payment.
> (8) A district that demonstrates severe economic hardship because of exceptional special education costs may apply to the superintendent of public instruction for an advance on the reimbursement for the year in which the actual costs will be incurred.

**Fact:** Enactment and amendment history of 20-9-321

> History: En. 75-6905 by Sec. 255, Ch. 5, L. 1971; amd. Sec. 1, Ch. 404, L. 1971; amd. Sec. 1, Ch. 400, L. 1973; amd. Sec. 1, Ch. 345, L. 1974; amd. Sec. 1, Ch. 347, L. 1974; amd. Sec. 1, Ch. 518, L. 1975; amd. Sec. 1, Ch. 505, L. 1977; R.C.M. 1947, 75-6905(20) thru (22); amd. Sec. 1, Ch. 315, L. 1983; amd. Sec. 33, Ch. 11, Sp. L. June 1989; amd. Sec. 8, Ch. 249, L. 1991; amd. Sec. 27, Ch. 767, L. 1991; amd. Secs. 22, 23, Ch. 633, L. 1993; amd. Sec. 2, Ch. 145, L. 2001; amd. Sec. 15, Ch. 462, L. 2005; amd. Sec. 9, Ch. 4, Sp. L. December 2005; amd. Sec. 4, Ch. 9, L. 2019.

### A17. 20-6-812, MCA (Montana Code Annotated 2025): Funding for public charter schools (basic entitlement rule)

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0060/part_0080/section_0120/0200-0060-0080-0120.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-6-812.txt
- Note: The act is Ch. 510, L. 2023. OPI identifies H.B. 549 as the public charter schools act (A62). This explains the $0 and $375,333 entries on the Billings data sheets: researcher observation, the $0 charter units there (ANB 3, 8) are below the thresholds. Charter part 8 sections 20-6-803, -808, -811, -814 are also saved.

**Fact:** Whole section: charter school run by a school board is a separate budget unit and gets a basic entitlement only above 70 (elementary), 20 (middle) or 40 (high school) ANB (2)(b); first-year and second/third-year rules (2)(c)-(d); charter school districts funded at BASE level (3)

> 20-6-812. Funding for public charter schools, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 6
> Part 8
> 20-6-812 Funding for public charter schools
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 6. SCHOOL DISTRICTS
> Part 8. Public Charter Schools
> Funding For Public Charter Schools
> 20-6-812. Funding for public charter schools. (1) It is the intent of the legislature that a public charter school receive operational funding on a per-pupil basis that is equitable with the per-pupil funding of the located school district.
> (2) (a) This subsection (2) applies to the budgeting and funding of a public charter school operated by a local school board.
> (b) A public charter school must be considered a separate budget unit of the located school district and must have its ANB calculated separately from other budget units of the district. Except as provided in subsection (2)(c), a public charter school must receive a basic entitlement calculated separately from other budget units of the district when its ANB is greater than:
> (i) 70 for an elementary school or program;
> (ii) 20 for a middle school or program; or
> (iii) 40 for a high school or program.
> (c) For the first operating year of a public charter school:
> (i) the public charter school is not eligible for the per-ANB entitlement, and the public charter school's eligibility for a separate basic entitlement under subsection (2)(a) must be based on the planned enrollment provided in the public charter school's application as required in 20-6-805(3) and converted to ANB; and
> (ii) if, after the October enrollment count, the public charter school's actual enrollment converted to ANB does not meet the eligibility requirements for a separate basic entitlement under subsection (2)(b), the basic entitlement of the public charter school is subject to the return of overpayment provisions under 20-9-344.
> (d) For the second and third operating years of a public charter school, a public charter school's 3-year-average ANB is equal to its current year ANB.
> (3) (a) This subsection (3) applies to the budgeting and funding of a public charter school district.
> (b) The funding of the public charter school district must be distributed as BASE aid, except as provided in this subsection (3)(b), at 80% of the basic entitlement, 80% of the total per-ANB entitlement, 100% of the total quality educator and qualified staff payment, 100% of the total at-risk student payment, 100% of the total Indian education for all payment, 100% of the total American Indian achievement gap payment, 100% of the total data-for-achievement payment, and 140% of the special education allowable cost payment. The total amount of funding received by a public charter school district under this subsection (3)(b) is both the minimum amount and the maximum amount of state funding for the public charter school district unless otherwise appropriated by the legislature.
> (c) Except as provided in subsection (3)(d), a public charter school district is not eligible for a basic entitlement unless its ANB is greater than:
> (i) 70 for an elementary school or program;
> (ii) 20 for a middle school or program; or
> (iii) 40 for a high school or program.
> (d) For the first operating year of a public charter school district:
> (i) the public charter school district's per-ANB entitlement, Indian education for all payment, data-for-achievement payment, special education allowable cost payment, and eligibility for a basic entitlement must be based on the planned enrollment provided in the public charter school district's application as required in 20-6-805(3) and converted to ANB; and
> (ii) if, after the October enrollment count, the public charter school district's actual enrollment converted to ANB is less than its planned enrollment converted to ANB or does not meet the eligibility requirements for a basic entitlement pursuant to subsection (3)(c), the public charter school district is subject to the return of overpayment provisions under 20-9-344.
> (4) Students attending a public charter school governed by a local school board who are not residents of the located school district generate funding in the same manner as other nonresident students attending a school of the located district under an out-of-district attendance agreement pursuant to Title 20, chapter 5, part 3.
> (5) (a) Except as provided in subsection (5)(b), a public charter school district is prohibited from charging tuition and fees, and the provisions for out-of-district attendance under Title 20, chapter 5, part 3, do not apply to a public charter school district.
> (b) The provisions for out-of-district attendance for a child with a disability under Title 20, chapter 5, part 3, apply to a public charter school district, including the resident school district's obligation to support a portion of the costs of the child's education.
> (6) For a public charter school that is not governed by the local school board, the county treasurer of the county in which a public charter school is located shall establish funds for the public charter school separate from the funds of the located school district.
> (7) The governing board of a public charter school shall report annually on the financial activities of the public charter school in the manner prescribed in 20-9-213(6).
> (8) A public charter school district may obligate the public charter school district to indebtedness and is solely responsible for those debts. A public charter school district is not responsible for any debt service obligations that exist in the located school district.
> (9) (a) Nothing in this part may be construed to prohibit any person or organization from providing funding or other assistance for the establishment or operation of a public charter school. The governing board of a public charter school is authorized to accept gifts or donations of any kind made to the public charter school and to expend or use the gifts or donations in accordance with the conditions prescribed by the donor. A gift or donation may not be accepted if the gift or donation is subject to a condition that is contrary to any provision of law or term of the charter contract.
> (b) A public charter school district may receive donations for innovative educational programs as provided for in 15-30-2334, 15-30-3110, and 15-31-158.
> (10) Money received by a public charter school from any source and remaining in the public charter school's accounts at the end of a budget year must remain in the public charter school's accounts for use by the public charter school in subsequent years.

**Fact:** Enactment and amendment history of 20-6-812

> History: En. Sec. 12, Ch. 510, L. 2023; amd. Sec. 5, Ch. 97, L. 2025; amd. Sec. 4, Ch. 243, L. 2025; amd. Sec. 3, Ch. 482, L. 2025.

### A18. 20-9-308, MCA (Montana Code Annotated 2025): BASE budgets and general fund budget limits

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0080/0200-0090-0030-0080.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-308.txt

**Fact:** Whole section: at least BASE, up to the greater of the maximum or prior budget plus increases (1); vote requirement and levy swap (2); BASE financing sources (3); over-BASE levy (4)

> 20-9-308. BASE budgets and general fund budget limits, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-308 BASE budgets and general fund budget limits
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Base Budgets And General Fund Budget Limits
> 20-9-308. BASE budgets and general fund budget limits. (1) The trustees of a district shall adopt a general fund budget that is at least equal to the BASE budget established for the district. The trustees of a district may adopt a general fund budget up to the greater of:
> (a) the current year maximum general fund budget; or
> (b) the previous year's general fund budget plus any increase in direct state aid for the basic and per-ANB entitlements and any increases in state funding of the data-for-achievement payment under 20-9-325 and in the general fund payments in 20-9-327 through 20-9-330.
> (2) (a) Except as provided in subsection (2)(b), whenever the trustees of a district propose to adopt a general fund budget that exceeds the BASE budget for the district and propose to increase the over-BASE budget levy over the highest revenue previously authorized by the electors of the district or imposed by the district in any of the previous 5 years to support the general fund budget, the trustees shall submit a proposition to the electors of the district, as provided in 20-9-353.
> (b) The intent of this section is to increase the flexibility and efficiency of elected school boards without increasing school district property taxes. In furtherance of this intent and provided that budget limitations otherwise specified in law are not exceeded, the trustees of a district may increase the district's over-BASE budget levy without a vote if the board of trustees reduces nonvoted property tax levies authorized by law to be imposed by action of the trustees of the district by at least as much as the amount by which the over-BASE budget levy is increased. The ongoing authority for any nonvoted increase in the over-BASE budget levy imposed under this subsection (2)(b) must be decreased in future years to the extent that the trustees of the district impose any increase in other nonvoted property tax levies.
> (3) The BASE budget for the district must be financed by the following sources of revenue:
> (a) state equalization aid, as provided in 20-9-343;
> (b) county equalization aid, as provided in 20-9-331 and 20-9-333;
> (c) a district levy for support of a school not approved as an isolated school under the provisions of 20-9-302;
> (d) payments in support of special education programs under the provisions of 20-9-321;
> (e) nonlevy revenue, as provided in 20-9-141; and
> (f) the countywide levy for BASE funding support under 20-9-362.
> (4) The over-BASE budget amount of a district must be financed by a levy on the taxable value of all property within the district or other revenue available to the district, as provided in 20-9-141.

**Fact:** Enactment and amendment history of 20-9-308

> History: En. Sec. 3, Ch. 633, L. 1993; amd. Sec. 2, Ch. 38, Sp. L. November 1993; amd. Secs. 6, 10(2), Ch. 514, L. 1999; amd. Sec. 1, Ch. 146, L. 2001; amd. Sec. 15, Ch. 237, L. 2001; amd. Sec. 1, Ch. 190, L. 2005; amd. Sec. 12, Ch. 462, L. 2005; amd. Sec. 2, Ch. 173, L. 2007; amd. Sec. 16, Ch. 418, L. 2011; amd. Sec. 7, Ch. 400, L. 2013; amd. Sec. 2, Ch. 128, L. 2019; amd. Sec. 4, Ch. 240, L. 2023; amd. Sec. 15, Ch. 424, L. 2025.

### A19. 20-9-353, MCA (Montana Code Annotated 2025): Over-BASE budget levy election

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0530/0200-0090-0030-0530.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-353.txt

**Fact:** Whole section

> 20-9-353. Over-BASE budget levy -- election for authorization to impose, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-353 Over-BASE budget levy -- election for authorization to impose
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Over-Base Budget Levy -- Election For Authorization To Impose
> 20-9-353. Over-BASE budget levy -- election for authorization to impose. (1) The trustees of a district may propose to adopt an over-BASE budget amount for the district general fund that does not exceed the general fund budget limitations, as provided in 20-9-308. If the trustees of a district are required to submit to the electors of the district a proposition to finance an increase in the over-BASE budget amount pursuant to 20-9-308, the trustees shall comply with the provisions of subsections (2) through (4) of this section.
> (2) When the trustees of the district propose to adopt an over-BASE budget under subsection (1), any increase in local property taxes authorized by 20-9-308(4) over revenue previously authorized by the electors of the district or imposed by the district in any of the previous 5 years must be submitted to a vote of the qualified electors of the district, as provided in 15-10-425. The trustees are not required to submit to the qualified electors any increase in state funding of the basic or per-ANB entitlements or of the general fund payments established in 20-9-327 through 20-9-330 approved by the legislature. When the trustees of a district determine that a voted amount of financing is required for the general fund budget, the trustees shall submit the proposition to finance the voted amount to the electors who are qualified under 20-20-301 to vote upon the proposition. The election must be called and conducted in the manner prescribed by this title for school elections and must conform to the requirements of 15-10-425. The ballot for the election must conform to the requirements of 15-10-425.
> (3) If the proposition for an increase in the over-BASE budget levy for the general fund is approved by a majority vote of the electors voting at the election, the proposition carries and the trustees may use any portion or all of the authorized amount in adopting the final general fund budget. The trustees shall certify any over-BASE budget levy amount authorized by the election on the budget form that is submitted to the county superintendent, and the county commissioners shall levy the authorized number of mills on the taxable value of all taxable property within the district, as prescribed in 20-9-141.
> (4) All levies adopted under this section must be authorized by the election conducted before August 1 of the school fiscal year for which it is effective.

**Fact:** Enactment and amendment history of 20-9-353

> History: En. 75-6923 by Sec. 273, Ch. 5, L. 1971; amd. Sec. 7, Ch. 83, L. 1971; amd. Sec. 6, Ch. 355, L. 1973; amd. Sec. 2, Ch. 214, L. 1974; amd. Sec. 1, Ch. 230, L. 1974; amd. Sec. 1, Ch. 346, L. 1974; amd. Sec. 1, Ch. 454, L. 1975; R.C.M. 1947, 75-6923; amd. Sec. 2, Ch. 72, L. 1979; amd. Sec. 5, Ch. 75, L. 1981; amd. Sec. 2, Ch. 110, L. 1985; amd. Sec. 1, Ch. 338, L. 1987; amd. Sec. 42, Ch. 11, Sp. L. June 1989; amd. Sec. 29, Ch. 767, L. 1991; amd. Sec. 29, Ch. 633, L. 1993; amd. Sec. 1, Ch. 266, L. 1995; amd. Sec. 8, Ch. 211, L. 1997; amd. Secs. 7, 10(2), Ch. 514, L. 1999; amd. Sec. 27, Ch. 495, L. 2001; amd. Sec. 16, Ch. 462, L. 2005; amd. Sec. 3, Ch. 173, L. 2007; amd. Sec. 17, Ch. 418, L. 2011; amd. Sec. 7, Ch. 640, L. 2023.

### A20. 20-9-141, MCA (Montana Code Annotated 2025): General fund revenue and levy requirements

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0010/section_0410/0200-0090-0010-0410.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-141.txt

**Fact:** Whole section: BASE funding revenue requirement (2), over-BASE levy (3), county duties (4), excess (5), coal gross proceeds (6)

> 20-9-141. Computation of general fund revenue and levy requirements by county superintendent -- BASE funding revenue requirement -- over-BASE levy requirement, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 1
> 20-9-141 Computation of general fund revenue and levy requirements by county superintendent -- BASE funding revenue requirement -- over-BASE levy requirement
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 1. School Budgets
> Computation Of General Fund Revenue And Levy Requirements By County Superintendent -- Base Funding Revenue Requirement -- Over-Base Levy Requirement
> 20-9-141. Computation of general fund revenue and levy requirements by county superintendent -- BASE funding revenue requirement -- over-BASE levy requirement. (1) The county superintendent shall compute the revenue and levy requirements for each district's general fund as described in this section.
> (2) For a district's BASE funding revenue requirement:
> (a) Determine the funding required for the BASE area of the district's final general fund budget less the sum of:
> (i) the district's BASE aid; and
> (ii) if applicable, the district's nonisolated school BASE budget requirement to be met by a district levy as provided in 20-9-303.
> (b) Determine the money available for the reduction of the BASE funding revenue requirement by totaling:
> (i) the general fund balance reappropriated, as established under the provisions of 20-9-104;
> (ii) amounts received in the last fiscal year for which revenue reporting was required for each of the following:
> (A) interest earned by the investment of general fund cash in accordance with the provisions of 20-9-213(4); and
> (B) any other revenue received during the school fiscal year that may be used to finance the general fund;
> (iii) anticipated oil and natural gas production taxes allocated to the BASE portion of the general fund budget at the discretion of school district trustees pursuant to 20-9-310; and
> (iv) pursuant to subsection (6), anticipated revenue from coal gross proceeds under 15-23-703.
> (c) Subtract the money available to reduce the BASE funding revenue requirement that has been determined in subsection (2)(b) from the amount determined in subsection (2)(a). This is the district's BASE funding revenue requirement. If the amount determined in subsection (2)(b) exceeds the amount determined in subsection (2)(a), the district's BASE funding revenue requirement is $0 and the excess amount from subsection (2)(b) must be applied to reducing the over-BASE levy under subsection (3).
> (3) For the district's over-BASE budget levy:
> (a) Determine the sum of:
> (i) any excess amount remaining after the determination in subsection (2)(c);
> (ii) any portion of the increment remitted to a school district under 7-15-4286(3) or 7-15-4291 used to reduce the over-BASE budget levy;
> (iii) anticipated oil and natural gas production taxes allocated to the over-BASE portion of the general fund budget at the discretion of school district trustees pursuant to 20-9-310;
> (iv) if applicable, a coal-fired generating unit closure mitigation block grant as provided in 20-9-638; and
> (v) any tuition payments for out-of-district pupils to be received under the provisions of 20-5-320 through 20-5-324, except the amount of tuition received for a pupil who is a child with a disability in excess of the amount received for a pupil without disabilities, as calculated under 20-5-323(2).
> (b) Subtract the amount determined in subsection (3)(a) from the district's over-BASE budget. This is this the district's over-BASE budget levy.
> (4) The county superintendent shall:
> (a) utilize a district's BASE funding revenue requirement calculated under subsection (2) to determine the countywide levy for BASE funding support as described in 20-9-362; and
> (b) report a district's over-BASE budget levy amount to the county commissioners by the later of the first Tuesday in September or within 30 calendar days after receiving certified taxable values, and a levy must be set by the county commissioners in accordance with 20-9-142.
> (5) If a district has an amount of revenue directed to funding the district's general fund under this section that results in an excess of revenue required to fund the district's over-BASE levy as calculated in subsection (3), the trustees of the district shall allocate that excess to another budgeted fund of the district to reduce local property taxes by the amount of the excess.
> (6) For each school district, the department of revenue shall calculate and report to the county superintendent the amount of revenue anticipated for the ensuing fiscal year from revenue from coal gross proceeds under 15-23-703.

**Fact:** Enactment and amendment history of 20-9-141

> History: En. 75-6926 by Sec. 276, Ch. 5, L. 1971; R.C.M. 1947, 75-6926; amd. Sec. 1, Ch. 699, L. 1983; amd. Sec. 1, Ch. 110, L. 1985; amd. Sec. 1, Ch. 265, L. 1985; amd. Sec. 12, Ch. 695, L. 1985; amd. Sec. 15, Ch. 611, L. 1987; amd. Sec. 19, Ch. 655, L. 1987; amd. Sec. 5, Ch. 35, L. 1989; amd. Secs. 21, 83, Ch. 11, Sp. L. June 1989; amd. Sec. 8, Ch. 267, L. 1991; amd. Sec. 8, Ch. 767, L. 1991; amd. Sec. 6, Ch. 133, L. 1993; amd. Sec. 2, Ch. 325, L. 1993; amd. Sec. 14, Ch. 563, L. 1993; amd. Sec. 13, Ch. 633, L. 1993; amd. Sec. 16, Ch. 9, Sp. L. November 1993; amd. Sec. 2, Ch. 35, Sp. L. November 1993; amd. Sec. 39, Ch. 451, L. 1995; amd. Sec. 2, Ch. 580, L. 1995; amd. Sec. 2, Ch. 389, L. 1997; amd. Sec. 9, Ch. 496, L. 1997; amd. Sec. 99(4), Ch. 51, L. 1999; amd. Sec. 1, Ch. 180, L. 1999; amd. Sec. 14, Ch. 515, L. 1999; amd. Secs. 106, 170(3), Ch. 584, L. 1999; amd. Sec. 7, Ch. 11, Sp. L. May 2000; amd. Sec. 5, Ch. 191, L. 2001; amd. Sec. 5, Ch. 464, L. 2001; amd. Sec. 117, Ch. 574, L. 2001; amd. Sec. 27, Ch. 130, L. 2005; amd. Sec. 1, Ch. 173, L. 2007; amd. Sec. 10, Ch. 152, L. 2011; amd. Sec. 5, Ch. 400, L. 2013; amd. Sec. 3, Ch. 405, L. 2015; amd. Sec. 4, Ch. 336, L. 2017; amd. Sec. 3, Ch. 2, Sp. L. November 2017; amd. Sec. 1, Ch. 128, L. 2019; amd. Sec. 4, Ch. 270, L. 2019; amd. Sec. 2, Ch. 240, L. 2023; amd. Sec. 6, Ch. 368, L. 2023; amd. Sec. 5, Ch. 640, L. 2023; amd. Sec. 11, Ch. 424, L. 2025.

### A21. 20-9-104, MCA (Montana Code Annotated 2025): General fund operating reserve

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0010/section_0040/0200-0090-0010-0040.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-104.txt

**Fact:** Whole section: 10% reserve (1), reappropriation up to 15% of maximum budget (4), remittance above 15% split 70/30 (5), exceptions (6)-(7), tax increment (9)

> 20-9-104. General fund operating reserve, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 1
> 20-9-104 General fund operating reserve
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 1. School Budgets
> General Fund Operating Reserve
> 20-9-104. General fund operating reserve. (1) At the end of each school fiscal year, the trustees of each district shall designate the portion of the general fund end-of-the-year fund balance that is to be earmarked as operating reserve for the purpose of paying general fund warrants issued by the district from July 1 to November 30 of the ensuing school fiscal year. Except as provided in subsections (6) and (7), the amount of the general fund balance that is earmarked as operating reserve may not exceed 10% of the final general fund budget for the ensuing school fiscal year.
> (2) The amount held as operating reserve may not be used for property tax reduction in the manner permitted by 20-9-141 for other receipts.
> (3) Excess reserves as provided in subsection (6) may be appropriated to reduce the over-BASE budget levy.
> (4) Except as provided in subsection (9), any portion of the general fund end-of-the-year fund balance, including any portion attributable to a tax increment remitted under 7-15-4286(3) or 7-15-4291, that is not reserved under subsection (2) or reappropriated under subsection (3) is fund balance reappropriated and must be used for property tax reduction as provided in 20-9-141 up to an amount not exceeding 15% of a school district's maximum general fund budget.
> (5) Except as provided in subsection (9), any unreserved fund balance in excess of 15% of a school district's maximum general fund budget must be remitted to the state and allocated as follows:
> (a) 70% of the excess amount must be remitted to the state to be deposited in the guarantee account provided for in 20-9-622; and
> (b) 30% of the excess amount must be remitted to the school facility and technology account.
> (6) The limitation of subsection (1) does not apply when the amount in excess of the limitation is equal to or less than the unused balance of any amount:
> (a) received in settlement of tax payments protested in a prior school fiscal year;
> (b) received in taxes from a prior school fiscal year as a result of a tax audit by the department of revenue or its agents; or
> (c) received in delinquent taxes from a prior school fiscal year.
> (7) The limitation of subsection (1) does not apply when the amount earmarked as operating reserve is $10,000 or less.
> (8) Any amounts remitted to the state under subsection (5) are not considered expenditures to be applied against budget authority.
> (9) Any portion of a tax increment remitted under 7-15-4286(3) or 7-15-4291 and deposited in the district's general fund is not subject to the:
> (a) 15% fund balance limit provided for in subsection (4); or
> (b) provisions of subsection (5).

**Fact:** Enactment and amendment history of 20-9-104

> History: En. 75-6924 by Sec. 274, Ch. 5, L. 1971; R.C.M. 1947, 75-6924; amd. Sec. 20, Ch. 11, Sp. L. June 1989; amd. Sec. 7, Ch. 767, L. 1991; amd. Secs. 2, 12, Ch. 6, Sp. L. July 1992; amd. Sec. 11, Ch. 633, L. 1993; amd. Sec. 1, Ch. 35, Sp. L. November 1993; amd. Sec. 4, Ch. 36, Sp. L. November 1993; amd. Sec. 35, Ch. 18, L. 1995; amd. Sec. 38, Ch. 451, L. 1995; amd. Sec. 1, Ch. 506, L. 1995; amd. Sec. 9, Ch. 554, L. 1999; amd. Sec. 11, Ch. 237, L. 2001; amd. Sec. 7, Ch. 418, L. 2011; amd. Sec. 2, Ch. 329, L. 2013; amd. Sec. 2, Ch. 405, L. 2015; amd. Sec. 3, Ch. 270, L. 2019; amd. Sec. 4, Ch. 640, L. 2023; amd. Sec. 9, Ch. 424, L. 2025.

### A22. 20-9-131, MCA (Montana Code Annotated 2025): Final budget meeting

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0010/section_0310/0200-0090-0010-0310.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-131.txt

**Fact:** Whole section

> 20-9-131. Final budget meeting, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 1
> 20-9-131 Final budget meeting
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 1. School Budgets
> Final Budget Meeting
> 20-9-131. Final budget meeting. (1) On or before August 20, on the date and at the time and place stated in the notice published pursuant to 20-9-115, the trustees of each district shall meet to consider all budget information and any attachments required by law.
> (2) The trustees may continue the meeting from day to day but shall adopt the final budget for the district and determine the amounts to be raised by tax levies for the district not later than August 25 and before the computation of the levy requirements by the county superintendent and the fixing of the tax levies for each district and the county. Any taxpayer in the district may attend any portion of the trustees' meeting and be heard on the budget of the district or on any item or amount contained in the budget.
> (3) Upon final approval, the trustees shall deliver the adopted budget, including the amounts to be raised by tax levies, to the county superintendent of schools within 3 days.

**Fact:** Enactment and amendment history of 20-9-131

> History: En. 75-6713 by Sec. 219, Ch. 5, L. 1971; amd. Sec. 6, Ch. 277, L. 1977; R.C.M. 1947, 75-6713; amd. Sec. 2, Ch. 131, L. 1979; amd. Sec. 1, Ch. 133, L. 1993; amd. Sec. 5, Ch. 211, L. 1997; amd. Sec. 105, Ch. 584, L. 1999; amd. Sec. 2, Ch. 376, L. 2001; amd. Sec. 6, Ch. 462, L. 2005; amd. Sec. 8, Ch. 152, L. 2011; amd. Sec. 10, Ch. 424, L. 2025.

### A23. 20-9-302, MCA (Montana Code Annotated 2025): School isolation

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0020/0200-0090-0030-0020.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-302.txt

**Fact:** Whole section

> 20-9-302. School isolation, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-302 School isolation
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> School Isolation
> 20-9-302. School isolation. (1) Except as provided in 20-6-502(4)(b), the trustees of any district operating an elementary school of less than 10 ANB or a high school of less than 25 ANB for 2 consecutive years shall apply to have the school classified as an isolated school. The application must be submitted by the trustees to the county superintendent by May 1 of the second consecutive year that enrollment falls below the amount specified in this subsection. The application must include:
> (a) the name of each pupil who will attend the school during the ensuing school fiscal year with the distance the pupil resides from the nearest county road or highway;
> (b) a description of conditions affecting transportation such as poor roads, mountains, rivers, or other obstacles to travel, the distance the school is from the nearest open school having room and facilities for the pupils of the school, or any other condition that would result in an unusual hardship to the pupils of the school if they were transported to another school; and
> (c) any other information prescribed by the superintendent of public instruction.
> (2) The county superintendent shall submit the applications to the board of county commissioners for their consideration on or before May 15. The board shall approve or disapprove the application on the basis of the criteria established by the superintendent of public instruction. The board may approve an application because of the existence of other conditions which would result in an unusual hardship to the pupils of the school if they were transported to another school.
> (3) When an application is approved, the county superintendent shall submit the application to the superintendent of public instruction before June 1. The superintendent of public instruction shall approve or disapprove the application for isolated classification by the fourth Monday of June on the basis of the information supplied by the application or objective information the superintendent of public instruction may collect on the superintendent's own initiative. An elementary or high school may not be considered an isolated school until the approval of the superintendent of public instruction has been received.

**Fact:** Enactment and amendment history of 20-9-302

> History: En. 75-6608 by Sec. 206, Ch. 5, L. 1971; amd. Sec. 1, Ch. 212, L. 1973; R.C.M. 1947, 75-6608; amd. Sec. 1, Ch. 347, L. 1981; amd. Sec. 2, Ch. 105, L. 2001.

### A24. 20-9-303, MCA (Montana Code Annotated 2025): Nonisolated school BASE budget funding

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0030/0200-0090-0030-0030.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-303.txt

**Fact:** Whole section

> 20-9-303. Nonisolated school BASE budget funding -- special education funds, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-303 Nonisolated school BASE budget funding -- special education funds
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Nonisolated School Base Budget Funding -- Special Education Funds
> 20-9-303. Nonisolated school BASE budget funding -- special education funds. (1) An elementary school that has an ANB of nine or fewer pupils for 2 consecutive years and that is not approved as an isolated school under the provisions of 20-9-302 may budget and spend the BASE budget amount, but the county and state shall provide one-half of the direct state aid, and the district shall finance the remaining one-half of the direct state aid by a tax levied on the property of the district. When a school of nine or fewer pupils is approved as isolated under the provisions of 20-9-302, the county and state shall participate in the financing of the total amount of the direct state aid.
> (2) Funds provided to support the special education program may be expended only for special education purposes as approved by the superintendent of public instruction in accordance with the special education budgeting provisions of this title. Expenditures for special education must be accounted for separately from and in addition to the balance of the school district general fund budgeting requirements provided in 20-9-308. The amount of the special education allowable cost payments that is not matched with district funds, as required in 20-9-321, will reduce by a like amount the district's ensuing year's allowable cost payment for special education.

**Fact:** Enactment and amendment history of 20-9-303

> History: En. 75-6906 by Sec. 256, Ch. 5, L. 1971; amd. Sec. 8, Ch. 137, L. 1973; amd. Sec. 2, Ch. 345, L. 1974; R.C.M. 1947, 75-6906; amd. Sec. 1, Ch. 317, L. 1981; amd. Sec. 2, Ch. 347, L. 1981; amd. Sec. 26, Ch. 11, Sp. L. June 1989; amd. Sec. 18, Ch. 633, L. 1993; amd. Sec. 5, Ch. 208, L. 2005.

### A25. 20-9-310, MCA (Montana Code Annotated 2025): Oil and natural gas production taxes

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0100/0200-0090-0030-0100.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-310.txt

**Fact:** Whole section: 130% of maximum budget cap, excess to guarantee account

> 20-9-310. Oil and natural gas production taxes for school districts -- allocation and limits, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-310 Oil and natural gas production taxes for school districts -- allocation and limits
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Oil And Natural Gas Production Taxes For School Districts -- Allocation And Limits
> 20-9-310. Oil and natural gas production taxes for school districts -- allocation and limits. (1) Except as provided in subsection (5), the maximum amount of oil and natural gas production taxes that a school district may retain is 130% of the school district's maximum budget, determined in accordance with 20-9-308.
> (2) Upon receipt of school district budget reports required under 20-9-134, the superintendent of public instruction shall provide the department of revenue with a list reporting the maximum general fund budget for each school district.
> (3) Except as provided by 15-36-332(9), the department of revenue shall make the full quarterly distribution of oil and natural gas production taxes as required under 15-36-332(6) until the amount distributed reaches the limitation in subsection (1) of this section. The department of revenue shall deposit any amount exceeding the limitation in subsection (1) in the guarantee account provided for in 20-9-622.
> (4) Subject to the limitation in subsection (1), the trustees shall budget and allocate the oil and natural gas production taxes anticipated by the district in any budgeted fund at the discretion of the trustees. Oil and natural gas production taxes allocated to the district general fund may be applied to the BASE or over-BASE portions of the general fund budget at the discretion of the trustees.
> (5) (a) The limit on oil and natural gas production taxes that a school district may retain under subsection (1) must be increased for any school district that was eligible for a significant enrollment increase payment pursuant to 20-9-166. The increase in the limit on oil and natural gas production taxes that a school district may retain under subsection (1) applies in the fiscal year immediately following the fiscal year in which the district was eligible and must be calculated by multiplying $45,000 times each additional ANB used to calculate the significant enrollment increase payment pursuant to 20-9-166, including the absorption factor reduction.
> (b) For a district in nonoperating status under 20-9-505, the maximum amount of oil and natural gas production taxes that a school district may retain is 130% of the school district's maximum budget in the district's most recent operating year, determined in accordance with 20-9-308.
> (6) In any year in which the actual oil and natural gas production taxes received by a school district are less than 50% of the total oil and natural gas production taxes received by the district in the prior year, the district may transfer money from any budgeted fund to its general fund in an amount not to exceed the amount of the shortfall.

**Fact:** Enactment and amendment history of 20-9-310

> History: En. Sec. 8, Ch. 418, L. 2011; amd. Secs. 8, 9, Ch. 400, L. 2013; amd. Sec. 2, Ch. 432, L. 2015; amd. Sec. 2, Ch. 433, L. 2015; amd. Sec. 9, Ch. 173, L. 2017; amd. Sec. 6, Ch. 336, L. 2017; amd. Sec. 1, Ch. 27, L. 2021; amd. Sec. 5, Ch. 240, L. 2023; amd. Sec. 16, Ch. 424, L. 2025.

### A26. 20-9-343, MCA (Montana Code Annotated 2025): State equalization aid

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0430/0200-0090-0030-0430.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: b-mca-20-9-343.txt

**Fact:** Whole section

> 20-9-343. Definition of and revenue for state equalization aid, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-343 Definition of and revenue for state equalization aid
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Definition Of And Revenue For State Equalization Aid
> 20-9-343. Definition of and revenue for state equalization aid. (1) As used in this title, the term "state equalization aid" means revenue as required in this section for distribution to the public schools for guaranteed tax base aid, BASE aid, and state debt service assistance.
> (2) The superintendent of public instruction may spend throughout the biennium funds appropriated for the purposes of guaranteed tax base aid, BASE aid for the BASE funding program, and state debt service assistance.
> (3) The following money must be paid into the guarantee account provided for in 20-9-622 for the public schools of the state as indicated:
> (a) subject to 20-9-516(2)(a), interest and income money described in 20-9-341 and 20-9-342; and
> (b) investment income earned by investing interest and income money described in 20-9-341 and 20-9-342.

**Fact:** Enactment and amendment history of 20-9-343

> History: En. 75-6916 by Sec. 266, Ch. 5, L. 1971; amd. Sec. 12, Ch. 137, L. 1973; amd. Sec. 3, Ch. 355, L. 1973; amd. Sec. 12, Ch. 502, L. 1975; amd. Sec. 1, Ch. 356, L. 1977; R.C.M. 1947, 75-6916; amd. Sec. 15, Ch. 634, L. 1979; amd. Sec. 2, Ch. 317, L. 1981; amd. Sec. 1, Ch. 277, L. 1983; amd. Sec. 2, Ch. 20, Sp. L. June 1986; amd. Sec. 70, Ch. 370, L. 1987; amd. Sec. 3, Ch. 662, L. 1987; amd. Sec. 5, Ch. 666, L. 1987; amd. Sec. 37, Ch. 11, Sp. L. June 1989; amd. Sec. 5, Ch. 622, L. 1991; amd. Secs. 1, 3, Ch. 729, L. 1991; amd. Sec. 18, Ch. 787, L. 1991; amd. Sec. 6, Ch. 375, L. 1993; amd. Sec. 8, Ch. 593, L. 1993; amd. Sec. 24, Ch. 633, L. 1993; amd. Sec. 36, Ch. 509, L. 1995; amd. Sec. 4, Ch. 517, L. 1995; amd. Sec. 17, Ch. 237, L. 2001; amd. Sec. 5, Ch. 554, L. 2001; amd. Secs. 3, 5, Ch. 10, Sp. L. August 2002; amd. Sec. 13, Ch. 377, L. 2009; amd. Sec. 4, Ch. 404, L. 2017; amd. Sec. 6, Ch. 371, L. 2021.

### A27. 20-9-344, MCA (Montana Code Annotated 2025): Distribution of BASE aid

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0440/0200-0090-0030-0440.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-344.txt

**Fact:** Whole section: withholding (2); monthly payment schedule (5)

> 20-9-344. Duties of board of public education for distribution of BASE aid, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-344 Duties of board of public education for distribution of BASE aid
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Duties Of Board Of Public Education For Distribution Of Base Aid
> 20-9-344. Duties of board of public education for distribution of BASE aid. (1) The board of public education shall administer and distribute the BASE aid and state advances for county equalization in the manner and with the powers and duties provided by law. The board of public education:
> (a) shall adopt policies for regulating the distribution of BASE aid and state advances for county equalization in accordance with the provisions of law;
> (b) may require reports from the county superintendents, county treasurers, and trustees that it considers necessary; and
> (c) shall order the superintendent of public instruction to distribute the BASE aid on the basis of each district's annual entitlement to the aid as established by the superintendent of public instruction. In ordering the distribution of BASE aid, the board of public education may not increase or decrease the BASE aid distribution to any district on account of any difference that may occur during the school fiscal year between budgeted and actual receipts from any other source of school revenue.
> (2) The board of public education may order the superintendent of public instruction to withhold distribution of BASE aid from a district when the district fails to:
> (a) submit reports or budgets as required by law or rules adopted by the board of public education; or
> (b) maintain accredited status because of failure to meet the board of public education's assurance and performance standards.
> (3) Prior to any proposed order by the board of public education to withhold distribution of BASE aid or county equalization money, the district is entitled to a contested case hearing before the board of public education, as provided under the Montana Administrative Procedure Act.
> (4) If a district or county receives more BASE aid than it is entitled to, the county treasurer shall return the overpayment to the state upon the request of the superintendent of public instruction in the manner prescribed by the superintendent of public instruction.
> (5) Except as provided in 20-9-347(2), the BASE aid payment must be distributed according to the following schedule:
> (a) from August to November of the school fiscal year, to each district 10% of:
> (i) direct state aid;
> (ii) the total quality educator and qualified staff payment;
> (iii) the total at-risk student payment;
> (iv) the total Indian education for all payment;
> (v) the total American Indian achievement gap payment; and
> (vi) the total data-for-achievement payment;
> (b) from January to April of the school fiscal year, to each district 10% of:
> (i) direct state aid;
> (ii) the total quality educator and qualified staff payment;
> (iii) the total at-risk student payment;
> (iv) the total Indian education for all payment;
> (v) the total American Indian achievement gap payment; and
> (vi) the total data-for-achievement payment;
> (c) in December of the school fiscal year, one-half of the guaranteed tax base aid payment to each district or county that has submitted a final budget to the superintendent of public instruction in accordance with the provisions of 20-9-134;
> (d) in May of the school fiscal year, the remainder of the guaranteed tax base aid payment to each district or county; and
> (e) in June of the school fiscal year, the remaining payment to each district of direct state aid, the total quality educator and qualified staff payment, the total at-risk student payment, the total Indian education for all payment, the total American Indian achievement gap payment, and the total data-for-achievement payment.
> (6) The distribution provided for in subsection (5) must occur by the last working day of each month.

**Fact:** Enactment and amendment history of 20-9-344

> History: En. 75-6917 by Sec. 267, Ch. 5, L. 1971; amd. Sec. 1, Ch. 166, L. 1973; amd. Sec. 2, Ch. 345, L. 1973; amd. Sec. 1, Ch. 346, L. 1973; amd. Sec. 1, Ch. 55, L. 1974; amd. Sec. 41, Ch. 213, L. 1975; R.C.M. 1947, 75-6917; amd. Sec. 7, Ch. 274, L. 1981; amd. Sec. 6, Ch. 317, L. 1981; amd. Secs. 1, 3, Ch. 236, L. 1983; amd. Sec. 1, Ch. 287, L. 1983; amd. Sec. 1, Ch. 18, Sp. L. June 1986; amd. Sec. 4, Ch. 1, Sp. L. June 1989; amd. Sec. 38, Ch. 11, Sp. L. June 1989; amd. Sec. 6, Ch. 622, L. 1991; amd. Sec. 28, Ch. 767, L. 1991; amd. Sec. 1, Ch. 1, Sp. L. July 1992; amd. Sec. 8, Ch. 6, Sp. L. July 1992; amd. Sec. 25, Ch. 633, L. 1993; amd. Sec. 1, Ch. 308, L. 1999; amd. Sec. 62, Ch. 114, L. 2003; amd. Sec. 10, Ch. 4, Sp. L. December 2005; amd. Sec. 15, Ch. 400, L. 2013; amd. Sec. 8, Ch. 336, L. 2017; amd. Sec. 1, Ch. 66, L. 2019; amd. Sec. 12, Ch. 482, L. 2025.

### A28. 20-9-346, MCA (Montana Code Annotated 2025): Superintendent duties for aid distribution

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0460/0200-0090-0030-0460.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-346.txt

**Fact:** Whole section

> 20-9-346. Duties of superintendent of public instruction for state and county equalization aid distribution, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-346 Duties of superintendent of public instruction for state and county equalization aid distribution
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Duties Of Superintendent Of Public Instruction For State And County Equalization Aid Distribution
> 20-9-346. Duties of superintendent of public instruction for state and county equalization aid distribution. The superintendent of public instruction shall administer the distribution of the state and county equalization aid by:
> (1) establishing the annual entitlement of each district and county to state and county equalization aid, based on the data reported in the retirement, general fund, and debt service fund budgets for each district that have been adopted for the current school fiscal year and verified by the superintendent of public instruction;
> (2) for the purposes of state advances and reimbursements for school facilities, limiting the distribution to no more than the amount appropriated for the school fiscal year to the districts that are eligible under the provisions of 20-9-366 through 20-9-371 by:
> (a) determining the debt service payment obligation in each district for debt service on bonds that were sold as provided in 20-9-370(3) that qualify for a state advance or reimbursement for school facilities under the provisions of 20-9-366 through 20-9-369 and 20-9-370;
> (b) based on the limitation of state equalization aid appropriated for debt service purposes, determining the state advance for school facilities and the proportionate share of state reimbursement for school facilities that each eligible district must receive for the school fiscal year; and
> (c) distributing that amount by May 31 of each school fiscal year to each eligible district for reducing the property tax for the debt service fund for the ensuing school fiscal year;
> (3) distributing by electronic transfer the BASE aid and state advances for county equalization, for each district or county entitled to the aid, to the county treasurer of the respective county for county equalization or to the county treasurer of the county where the district is located or to the investment account identified by the applicable district for BASE aid, in accordance with the distribution ordered by the board of public education;
> (4) keeping a record of the full and complete data concerning money available for state equalization aid, state advances for county equalization, and the entitlements for BASE aid of the districts of the state;
> (5) reporting to the board of public education the estimated amount that will be available for state equalization aid; and
> (6) reporting to the office of budget and program planning, as provided in 17-7-111:
> (a) the figures and data available concerning distributions of state and county equalization aid during the preceding 2 school fiscal years;
> (b) the amount of state equalization aid then available;
> (c) the apportionment made of the available money but not yet distributed;
> (d) the latest estimate of accruals of money available for state equalization aid; and
> (e) the amount of state advances and repayment for county equalization.

**Fact:** Enactment and amendment history of 20-9-346

> History: En. 75-6918 by Sec. 268, Ch. 5, L. 1971; amd. Sec. 2, Ch. 166, L. 1973; R.C.M. 1947, 75-6918; amd. Sec. 39, Ch. 11, Sp. L. June 1989; amd. Sec. 26, Ch. 112, L. 1991; amd. Sec. 9, Ch. 6, Sp. L. July 1992; amd. Sec. 26, Ch. 349, L. 1993; amd. Sec. 26, Ch. 633, L. 1993; amd. Sec. 37, Ch. 509, L. 1995; amd. Sec. 1, Ch. 586, L. 1995; amd. Sec. 3, Ch. 205, L. 2001.

### A29. 20-9-347, MCA (Montana Code Annotated 2025): Distribution exceptions

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0470/0200-0090-0030-0470.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-347.txt

**Fact:** Whole section

> 20-9-347. Distribution of BASE aid and special education allowable cost payments in support of BASE funding program -- exceptions, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-347 Distribution of BASE aid and special education allowable cost payments in support of BASE funding program -- exceptions
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Distribution Of Base Aid And Special Education Allowable Cost Payments In Support Of Base Funding Program -- Exceptions
> 20-9-347. Distribution of BASE aid and special education allowable cost payments in support of BASE funding program -- exceptions. (1) The superintendent of public instruction shall:
> (a) supply the county treasurer and the county superintendent with a monthly report of the payment of BASE aid in support of the BASE funding program of each district of the county;
> (b) in the manner described in 20-9-344, provide for a state advance to each county in an amount that is no less than the amount anticipated to be raised for the elementary and high school county equalization funds as provided in 20-9-331 and 20-9-333; and
> (c) adopt rules to implement the provisions of subsection (1)(b).
> (2) (a) The superintendent of public instruction is authorized to adjust the schedule prescribed in 20-9-344 for distribution of the BASE aid payments if the distribution will cause a district to register warrants under the provisions of 20-9-212(8).
> (b) To qualify for an adjustment in the payment schedule, a district shall demonstrate to the superintendent of public instruction, in the manner required by the office, that the payment schedule prescribed in 20-9-344 will result in insufficient money available in all funds of the district to make payment of the district's warrants. The county treasurer shall confirm the anticipated deficit. This section may not be construed to authorize the superintendent of public instruction to exceed a district's annual payment for BASE aid.
> (3) The superintendent of public instruction shall:
> (a) distribute special education allowable cost payments to districts; and
> (b) supply the county treasurer and the county superintendent of schools with a report of payments for special education allowable costs to districts of the county.

**Fact:** Enactment and amendment history of 20-9-347

> History: En. 75-6919 by Sec. 269, Ch. 5, L. 1971; R.C.M. 1947, 75-6919; amd. Sec. 40, Ch. 11, Sp. L. June 1989; amd. Sec. 10, Ch. 6, Sp. L. July 1992; amd. Sec. 27, Ch. 633, L. 1993; amd. Sec. 25, Ch. 22, L. 1997; amd. Sec. 114, Ch. 42, L. 1997.

### A30. 20-9-351, MCA (Montana Code Annotated 2025): Funding of deficiency in BASE aid

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0510/0200-0090-0030-0510.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-351.txt

**Fact:** Whole section: supplemental appropriation request

> 20-9-351. Funding of deficiency in BASE aid, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-351 Funding of deficiency in BASE aid
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Funding Of Deficiency In Base Aid
> 20-9-351. Funding of deficiency in BASE aid. If the money available for BASE aid is not the result of a reduction in spending under 17-7-140 and is not sufficient to provide the guaranteed tax base aid required under 20-9-366 through 20-9-369 and BASE aid support determined under 20-9-347, the superintendent of public instruction shall request the budget director to submit a request for a supplemental appropriation in the second year of the biennium that is sufficient to complete the funding of BASE aid for the elementary and high school districts for the current biennium.

**Fact:** Enactment and amendment history of 20-9-351

> History: En. 75-6921 by Sec. 271, Ch. 5, L. 1971; amd. Sec. 4, Ch. 355, L. 1973; R.C.M. 1947, 75-6921; amd. Sec. 3, Ch. 317, L. 1981; amd. Sec. 2, Ch. 540, L. 1981; amd. Sec. 4, Ch. 15, L. 1985; amd. Sec. 6, Ch. 299, L. 1985; amd. Sec. 41, Ch. 11, Sp. L. June 1989; amd. Sec. 3, Ch. 5, Sp. L. July 1992; amd. Sec. 28, Ch. 633, L. 1993.

### A31. 20-9-362, MCA (Montana Code Annotated 2025): Countywide levies to support BASE budgets

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0620/0200-0090-0030-0620.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-362.txt

**Fact:** Whole section (enacted as H.B. 156 section 23)

> 20-9-362. Countywide levies to support BASE budgets, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-362 Countywide levies to support BASE budgets
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Countywide Levies To Support Base Budgets
> 20-9-362. Countywide levies to support BASE budgets. (1) Pursuant to 20-9-141, the portion of a district's BASE budget not funded by BASE aid, fund balance reappropriated, nonlevy revenue, and, if applicable, a district levy for support of a school not approved as an isolated school under the provisions of 20-9-302 is the district's BASE funding revenue requirement and must be funded through an elementary or high school countywide levy as described in this section.
> (2) When the final school district general fund budgets of all school districts in the county have been adopted, the county superintendent shall separately total the BASE funding revenue requirements for the elementary and high school districts of the county, including any prorated levy requirements pursuant to subsection (3).
> (3) The BASE funding revenue requirement for a joint school district must be prorated to each county in which a part of the district is located in the same proportion as the district ANB of the joint district is distributed by pupil residence in each county. The county superintendents of the counties affected shall jointly determine the BASE funding revenue requirement for each county as provided in 20-9-151.
> (4) The county superintendent shall apply any fund balance remaining from the prior fiscal year in the county elementary or high school BASE support fund to reduce the amount of revenue to be raised by the corresponding countywide levy.
> (5) The county superintendent shall:
> (a) calculate the number of mills to be levied on the taxable property in the county to finance the BASE funding levy requirement by subtracting from the amount determined in subsection (2) any fund balance determined under subsection (4) and then dividing the remaining total by the sum of:
> (i) the amount of guaranteed tax base aid that the county will receive for each mill levied, as certified by the superintendent of public instruction; and
> (ii) the taxable valuation of the district divided by 1,000; and
> (b) report the number of mills required to fund the BASE funding levy requirement to the county commissioners by the later of the first Tuesday in September or within 30 calendar days after receiving certified taxable values.
> (6) The county commissioners shall fix and set the countywide BASE funding levies in accordance with 20-9-142.
> (7) The county superintendent of each county shall submit a report of the revenue amounts used to establish the BASE funding levy requirements to the superintendent of public instruction on or before September 15. The report must be completed on forms supplied by the superintendent of public instruction.

**Fact:** Enactment and amendment history of 20-9-362

> History: En. Sec. 23, Ch. 424, L. 2025.

### A32. 20-9-366, MCA (Montana Code Annotated 2025): Guaranteed tax base definitions

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0660/0200-0090-0030-0660.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-366.txt

**Fact:** Whole section: county ratios (1), mill values (2)-(3), GTBA budget area (4), statewide ratios (5)

> 20-9-366. Definitions, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-366 Definitions
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Definitions
> 20-9-366. Definitions. Subject to adjustments pursuant to 20-9-336, as used in 20-9-366 through 20-9-371 the following definitions apply:
> (1) (a) "County elementary guaranteed tax base ratio" or "county high school guaranteed tax base ratio" for guaranteed tax base funding for the countywide levy for BASE funding support of an eligible county means the taxable valuation in the previous year of all property in the county, divided by the sum of the prior year GTBA budget areas of the elementary school districts or the high school districts in the county. The GTBA budget areas for joint districts must be prorated to each county in which a part of the district is located in the same proportion as the district ANB of the joint district is distributed by pupil residence in each county.
> (b) "District mill value per ANB", for school facility entitlement purposes, means the taxable valuation in the previous year of all property in the district, except for property subject to the creation of a new school district under 20-6-326, divided by 1,000, with the quotient divided by the ANB count of the district used to calculate the district's prior year total per-ANB entitlement amount.
> (2) "County retirement mill value per elementary ANB" or "county retirement mill value per high school ANB" means the sum of the taxable valuation in the previous year of all property in the county divided by 1,000, with the quotient divided by the total county elementary ANB count or the total county high school ANB count used to calculate the elementary school districts' and high school districts' prior year total per-ANB entitlement amounts.
> (3) "Facility guaranteed mill value per ANB", for school facility entitlement guaranteed tax base purposes, means the sum of the taxable valuation in the previous year of all property in the state, multiplied by 140% and divided by 1,000, with the quotient divided by the total state elementary ANB count or the total state high school ANB count used to calculate the elementary school districts' and high school districts' prior year total per-ANB entitlement amounts.
> (4) "Guaranteed tax base aid budget area" or "GTBA budget area" means the portion of a district's BASE budget after BASE aid is subtracted.
> (5) (a) "Statewide elementary guaranteed tax base ratio" or "statewide high school guaranteed tax base ratio", for guaranteed tax base funding for the countywide levy for BASE funding support, means, subject to adjustment under 20-9-336 and 20-9-365, the sum of the taxable valuation in the previous year of all property in the state, multiplied by the percentage determined under section 25, Chapter 424, Laws of 2025, for fiscal year 2027 and each succeeding fiscal year and divided by the prior year statewide GTBA budget area for the state elementary school districts or the state high school districts.
> (b) "Statewide mill value per elementary ANB" or "statewide mill value per high school ANB", for school retirement guaranteed tax base purposes, means, subject to adjustment under 20-9-336 and 20-9-365, the sum of the taxable valuation in the previous year of all property in the state, multiplied by 189% and divided by 1,000, with the quotient divided by the total state elementary ANB count or the total state high school ANB amount used to calculate the elementary school districts' and high school districts' prior year total per-ANB entitlement amounts.

**Fact:** Enactment and amendment history of 20-9-366

> History: En. Sec. 60, Ch. 11, Sp. L. June 1989; amd. Sec. 4, Ch. 3, Sp. L. May 1990; amd. Sec. 7, Ch. 711, L. 1991; amd. Sec. 1, Ch. 790, L. 1991; amd. Sec. 30, Ch. 633, L. 1993; amd. Sec. 3, Ch. 211, L. 1999; amd. Sec. 4, Ch. 550, L. 2003; amd. Sec. 17, Ch. 462, L. 2005; amd. Sec. 3, Ch. 194, L. 2007; amd. Sec. 19, Ch. 1, Sp. L. May 2007; amd. Sec. 3, Ch. 261, L. 2011; amd. Sec. 2, Ch. 8, L. 2015; amd. Sec. 9, Ch. 336, L. 2017; amd. Sec. 3, Ch. 560, L. 2021; amd. Sec. 9, Ch. 745, L. 2023; amd. Sec. 30, Ch. 424, L. 2025; amd. Sec. 13, Ch. 482, L. 2025; amd. Sec. 7, Ch. 658, L. 2025.

### A33. 20-9-367, MCA (Montana Code Annotated 2025): Eligibility for guaranteed tax base aid

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0670/0200-0090-0030-0670.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-367.txt

**Fact:** Whole section

> 20-9-367. Eligibility to receive guaranteed tax base aid or state debt service assistance for school facilities, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-367 Eligibility to receive guaranteed tax base aid or state debt service assistance for school facilities
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Eligibility To Receive Guaranteed Tax Base Aid Or State Debt Service Assistance For School Facilities
> 20-9-367. Eligibility to receive guaranteed tax base aid or state debt service assistance for school facilities. (1) If the county elementary or high school guaranteed tax base ratio is less than the corresponding statewide elementary or high school guaranteed tax base ratio, the county may receive guaranteed tax base aid based on the number of mills levied for the countywide levy for BASE funding support.
> (2) If the county retirement mill value per elementary ANB or the county retirement mill value per high school ANB is less than the corresponding statewide mill value per elementary ANB or high school ANB, the county may receive guaranteed tax base aid based on the number of mills levied in the county in support of the retirement fund budgets of the respective elementary or high school districts in the county.
> (3) For the purposes of 20-9-370 and 20-9-371, if the district mill value per elementary ANB or the district mill value per high school ANB is less than the corresponding statewide mill value per elementary ANB or statewide mill value per high school ANB, the district may receive debt service assistance in the form of a state advance or reimbursement for school facilities in support of the debt service fund.

**Fact:** Enactment and amendment history of 20-9-367

> History: En. Sec. 61, Ch. 11, Sp. L. June 1989; amd. Sec. 8, Ch. 711, L. 1991; amd. Sec. 32, Ch. 767, L. 1991; amd. Sec. 31, Ch. 633, L. 1993; amd. Sec. 2, Ch. 586, L. 1995; amd. Secs. 4, 5, Ch. 211, L. 1999; amd. Sec. 9, Ch. 11, Sp. L. May 2000; amd. Sec. 5, Ch. 404, L. 2017; amd. Sec. 19, Ch. 424, L. 2025; amd. Sec. 8, Ch. 658, L. 2025.

### A34. 20-9-368, MCA (Montana Code Annotated 2025): Amount of guaranteed tax base aid

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0680/0200-0090-0030-0680.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-368.txt

**Fact:** Whole section: per-mill subsidy for countywide BASE levy (3)

> 20-9-368. Amount of guaranteed tax base aid, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-368 Amount of guaranteed tax base aid
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Amount Of Guaranteed Tax Base Aid
> 20-9-368. Amount of guaranteed tax base aid. (1) The amount of guaranteed tax base aid per ANB that a county may receive in support of the retirement fund budgets of the elementary school districts in the county is the difference between the county mill value per elementary ANB and the statewide mill value per elementary ANB, multiplied by the number of mills levied in support of the retirement fund budgets for the elementary districts in the county.
> (2) The amount of guaranteed tax base aid per ANB that a county may receive in support of the retirement fund budgets of the high school districts in the county is the difference between the county mill value per high school ANB and the statewide mill value per high school ANB, multiplied by the number of mills levied in support of the retirement fund budgets for the high school districts in the county.
> (3) The amount of guaranteed tax base aid for each mill levied that a county may receive for the elementary or high school countywide levy for BASE funding support is calculated in the following manner:
> (a) multiply the countywide elementary or high school prior year GTBA budget area by the corresponding statewide guaranteed tax base ratio;
> (b) subtract the prior year taxable valuation of the county from the product obtained in subsection (3)(a); and
> (c) divide the remainder by 1,000.
> (4) Guaranteed tax base aid provided to any county under this section is earmarked to finance the fund or portion of the fund for which it is provided. If a county receives more guaranteed tax base aid than it is entitled to, the excess must be returned to the state as required by 20-9-344.

**Fact:** Enactment and amendment history of 20-9-368

> History: En. Sec. 62, Ch. 11, Sp. L. June 1989; amd. Sec. 9, Ch. 711, L. 1991; amd. Sec. 33, Ch. 767, L. 1991; amd. Sec. 32, Ch. 633, L. 1993; amd. Secs. 6, 7, Ch. 211, L. 1999; amd. Sec. 10, Ch. 11, Sp. L. May 2000; amd. Sec. 3, Ch. 8, L. 2015; amd. Sec. 20, Ch. 424, L. 2025; amd. Sec. 9, Ch. 658, L. 2025.

### A35. 20-9-369, MCA (Montana Code Annotated 2025): Duties of superintendent and Department of Revenue

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0690/0200-0090-0030-0690.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-369.txt

**Fact:** Whole section: preliminary ratios March 1, final May 1

> 20-9-369. Duties of superintendent of public instruction and department of revenue, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-369 Duties of superintendent of public instruction and department of revenue
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Duties Of Superintendent Of Public Instruction And Department Of Revenue
> 20-9-369. Duties of superintendent of public instruction and department of revenue. (1) The superintendent of public instruction shall administer the distribution of guaranteed tax base aid by:
> (a) providing each school district and county superintendent, by March 1 of each year, with the preliminary statewide and county guaranteed tax base ratios and, by May 1 of each year, with the final statewide and county guaranteed tax base ratios, for use in calculating the guaranteed tax base aid available for the ensuing school fiscal year;
> (b) providing each school district and county superintendent, by March 1 of each year, with the preliminary statewide, county, and district mill values per ANB and, by May 1 of each year, with the final statewide, county, and district mill values per ANB, for use in calculating the guaranteed tax base aid and state advance and reimbursement for school facilities available to counties and districts for the ensuing school fiscal year;
> (c) requiring each county and district that qualifies and applies for guaranteed tax base aid to report to the county superintendent all budget and accounting information required to administer the guaranteed tax base aid;
> (d) keeping a record of the complete data concerning appropriations available for guaranteed tax base aid and the entitlements for the aid of the counties and districts that qualify;
> (e) distributing the guaranteed tax base aid entitlement to each qualified county or district from the appropriations for that purpose.
> (2) The superintendent shall adopt rules necessary to implement 20-9-366 through 20-9-369.
> (3) The department of revenue shall provide the superintendent of public instruction by December 1 of each year a final determination of the taxable value of property within each school district and county of the state reported to the department of revenue based on information delivered to the county clerk and recorder as required in 15-10-305.

**Fact:** Enactment and amendment history of 20-9-369

> History: En. Sec. 63, Ch. 11, Sp. L. June 1989; amd. Sec. 2, Ch. 790, L. 1991; amd. Sec. 34, Ch. 633, L. 1993; amd. Sec. 3, Ch. 586, L. 1995; amd. Sec. 21, Ch. 424, L. 2025.

### A36. 20-9-365, MCA (Montana Code Annotated 2025): Guaranteed tax base adjustment for reappraisal

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0650/0200-0090-0030-0650.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: MCA_20-9-365.txt

**Fact:** Whole section (H.B. 483 section 19 as replaced by section 23)

> 20-9-365. Adjustments to guaranteed tax base multipliers and calculations to mitigate impacts of reappraisal on property tax relief, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-365 Adjustments to guaranteed tax base multipliers and calculations to mitigate impacts of reappraisal on property tax relief
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> Adjustments To Guaranteed Tax Base Multipliers And Calculations To Mitigate Impacts Of Reappraisal On Property Tax Relief
> 20-9-365. Adjustments to guaranteed tax base multipliers and calculations to mitigate impacts of reappraisal on property tax relief. (1) The department of revenue and the office of public instruction shall annually collaborate and jointly assess how reappraisal affects, on a statewide basis, the portions of funding between guaranteed tax base aid and local property tax responsibilities for the general fund BASE budgets of school districts and the countywide school retirement funds budgets of counties.
> (2) After completing the analysis under subsection (1) and by the May 1 deadline for finalizing guaranteed tax base aid ratios under 20-9-369, the office of public instruction shall annually adjust the guaranteed tax base multipliers and calculations outlined in 20-9-366 through 20-9-368 to prevent any statewide increase in property taxes due to the combined effects of reappraisal and the standard guaranteed tax base aid formulas supporting the countywide levy for BASE budget funding support and the countywide school retirement funds budgets of counties.

**Fact:** Enactment and amendment history of 20-9-365

> History: En. Sec. 19, Ch. 658, L. 2025; amd. Sec. 23, Ch. 658, L. 2025.

### A37. 20-9-336, MCA (Montana Code Annotated 2025): School equalization and property tax reduction account

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0360/0200-0090-0030-0360.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: b-mca-20-9-336.txt

**Fact:** Whole section: sources (1)-(2), December forecast and multiplier adjustments (3)-(4)

> 20-9-336. School equalization and property tax reduction account -- uses, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 3
> 20-9-336 School equalization and property tax reduction account -- uses
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 3. Funding of Basic System of Quality Public Schools
> School Equalization And Property Tax Reduction Account -- Uses
> 20-9-336. School equalization and property tax reduction account -- uses. (1) There is a school equalization and property tax reduction account in the state special revenue fund. Contingent on appropriation by the legislature, money in the account is for distribution to school districts as the second source of funding for state equalization aid as provided in 20-9-343. At fiscal yearend, any fund balance in the account exceeding what was appropriated must be transferred to the guarantee account established in 20-9-622.
> (2) The account receives revenue as described in 20-9-331, 20-9-333, and 20-9-360.
> (3) (a) Beginning in fiscal year 2027, each December the superintendent of public instruction shall forecast the amount of revenue the account will receive in that fiscal year by dividing the sum of the taxable value of all property in the state reported by the department of revenue pursuant to 20-9-369 by 1,000 to determine a statewide value mill and then multiplying that amount by the total number of mills specified in 20-9-331, 20-9-333, and 20-9-360.
> (b) If the forecasted amount in subsection (3)(a) differs from the amount determined through the same calculation in the prior fiscal year and is less by an amount greater than $2 million, then the superintendent shall:
> (i) decrease the multiplier used to calculate the statewide guaranteed tax base ratio for the countywide levy for BASE funding support under 20-9-366 to the nearest whole number determined by the superintendent to result in a decrease in the amount of guaranteed tax base aid distributed to eligible counties equal to 85% of the decrease in the calculated amount between the 2 years; and
> (ii) decrease the multiplier used to calculate the statewide elementary and high school mill value per ANB for school retirement guaranteed tax base purposes under 20-9-366 to the nearest whole number determined by the superintendent to result in a decrease in the amount of retirement guaranteed tax base aid distributed to eligible counties equal to 15% of the decrease in the calculated amount between the 2 years.
> (c) If the forecasted amount in subsection (3)(a) is greater than the amount determined through the same calculation in the prior fiscal year, the superintendent, using an amount equal to 50% of the forecasted revenue growth up to revenue growth of 105% of the prior fiscal year revenue plus all forecasted revenue growth above 105% of the prior fiscal year revenue, shall:
> (i) first increase the multiplier used to calculate statewide mill value per elementary and high school ANB for retirement purposes under 20-9-366, not to exceed 305%, to the nearest whole number determined by the superintendent to result in an increase in the amount of guaranteed tax base aid distributed to eligible counties as close as mathematically possible to the excess amount determined in subsection (3)(c); and
> (ii) if there is an excess amount remaining after the 305% cap is hit under subsection (3)(c)(i), then:
> (A) the superintendent shall increase the percentages of the basic and per-ANB entitlements in 20-9-306 (3)(a) by whole numbers not to exceed 45.3% and 90% respectively, then the multiplier used to calculate the statewide elementary and high school guaranteed tax base ratios used for guaranteed tax base funding for the countywide levy for BASE funding support under 20-9-366 by whole numbers in a manner determined by the superintendent to result in an increase in the amount of guaranteed tax base aid distributed to eligible counties as close as mathematically possible to the excess amount remaining without an increase in the amount of countywide BASE funding levies on a statewide basis; and
> (B) in making the calculations under subsection (3)(c)(ii)(A) and in calculating the guaranteed tax base aid ratios under 20-9-366 for the ensuing school fiscal year, the superintendent shall utilize a GTBA budget area for the prior year based on the adjusted percentages of the basic and per-ANB entitlements.
> (4) (a) The adjustments to the multipliers and percentages under subsection (3) are applicable to state equalization aid distributions in the fiscal year following the adjustment.
> (b) Adjustments to the multipliers and percentages made under subsection (3) remain in effect in subsequent years unless further changed under 20-9-366 or subsection (3) of this section or as otherwise provided by law.

**Fact:** Enactment and amendment history of 20-9-336

> History: En. Sec. 1, Ch. 772, L. 2023; amd. Sec. 28, Ch. 424, L. 2025; amd. Sec. 5, Ch. 658, L. 2025.

### A38. 20-9-622, MCA (Montana Code Annotated 2025): Guarantee account

- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0060/section_0220/0200-0090-0060-0220.html
- Accessed: 2026-12-27
- Pinpoint: whole section
- File: b-mca-20-9-622.txt

**Fact:** Whole section

> 20-9-622. Guarantee account, MCA
> Toggle navigation
> MCA Contents
> Search
> Help
> Part Contents
> Previous Section
> Next Section
> MCA Contents
> TITLE 20
> CHAPTER 9
> Part 6
> 20-9-622 Guarantee account
> Montana Code Annotated 2025
> TITLE 20. EDUCATION
> CHAPTER 9. FINANCE
> Part 6. Public School Fund and Grants to Schools
> Guarantee Account
> 20-9-622. Guarantee account. (1) There is a guarantee account in the state special revenue fund. The guarantee account is intended to:
> (a) stabilize the long-term growth of the permanent fund; and
> (b) maintain a constant and increasing distributable revenue stream. All realized capital gains and all distributable revenue must be deposited in the guarantee account. The guarantee account is statutorily appropriated, as provided in 17-7-502, for distribution to school districts as the first source of funding for state equalization aid as provided in 20-9-343.
> (2) Any excess interest and income revenue, as defined in 20-9-342, that is deposited in the guarantee account for distribution under this section must be transferred to the school facility and technology account provided for in 20-9-516.

**Fact:** Enactment and amendment history of 20-9-622

> History: En. Sec. 3, Ch. 418, L. 2001; amd. Sec. 9(2), Ch. 554, L. 2001; amd. Sec. 4, Ch. 10, Sp. L. August 2002; amd. Sec. 1, Ch. 291, L. 2003; amd. Sec. 20, Ch. 1, Sp. L. May 2007; amd. Sec. 17, Ch. 377, L. 2009; amd. Sec. 6, Ch. 17, L. 2013; amd. Sec. 32, Ch. 400, L. 2013; amd. Secs. 13, 23, Ch. 336, L. 2017; amd. Sec. 7, Ch. 772, L. 2023; amd. Sec. 9, Ch. 687, L. 2025.

## Session laws (effective dates, transition, coordination)

### A39. H.B. 156 (2025), Ch. 424: countywide BASE levy

- Type: public act (enrolled bill PDF)
- Issuing body: Montana Legislature, 69th Legislature (2025)
- Date: 2025
- URL: https://bills.legmt.gov/ (enrolled PDF saved by the main session; the main session holds the per-bill address)
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: HB0156-2025.txt
- Note: PDF text runs struck and inserted words together; current law is quoted from the MCA above.

**Fact:** Section 25(1): fully operational in fiscal year 2027

> Section 25. Transition. (1) The legislature intends this act to be fully operational in fiscal year 2027
> with the first countywide levies to support BASE budgets levied in fiscal year 2027. The office of public
> instruction shall prepare for this implementation and support counties and school districts with this transition,
> including any necessary rulemaking, in a timely manner.

**Fact:** Section 25(2): FY 2027 multiplier set so countywide guaranteed tax base funding equals FY 2026 distribution multiplied by 1.03, and stays in effect

> (2) (a) The superintendent of public instruction shall determine the multiplier used to calculate
> guaranteed tax base funding for the countywide levy for BASE funding support in 20-9-366(5)(a) for fiscal year
> 2027 to result in a statewide distribution of guaranteed tax base funding for the countywide levy for BASE
> funding support equal to the statewide distribution of guaranteed tax base funding for the BASE budgets of
> school districts in fiscal year 2026 multiplied by 1.03.
> (b) The adjustment to the multiplier under subsection (2)(a) must remain in effect for subsequent
> fiscal years unless otherwise provided by law.

**Fact:** Section 29: effective date July 1, 2026

> Section 29. Effective date. [This act] is effective July 1, 2026.

**Fact:** Section 30(1): coordination with H.B. 483; the H.B. 483 version of 20-9-366 terminates June 30, 2026

> Section 30. approved, then:
> (1) (2) "20-9-366. Coordination instruction. If both House Bill No. 483 and [this act] are passed and
> the section amending 20-9-366 in House Bill No. 483 terminates June 30, 2026; and
> [section 18 of this act], amending 20-9-366, is void and 20-9-366 must be amended as follows:

**Fact:** Section 31: applies to fiscal years beginning on or after July 1, 2026

> Section 31. Applicability. [This act] applies to fiscal years beginning on or after July 1, 2026.

### A40. H.B. 252 (2025), Ch. 482: STARS Act

- Type: public act (enrolled bill PDF)
- Issuing body: Montana Legislature, 69th Legislature (2025)
- Date: 2025
- URL: https://bills.legmt.gov/ (enrolled PDF saved by the main session; the main session holds the per-bill address)
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: HB0252-2025.txt

**Fact:** Section 18(1)(a): incentive applies for FY 2026

> Section 18. Transition. (1) (a) The legislature intends that the enhanced incentive and flexibility in
> meeting the legislative goals for competitive teacher base pay under [this act] apply for and are to be distributed
> in fiscal year 2026 and that the superintendent of public instruction robustly support educational entities in
> fulfilling the data submission requirements to meet the legislative goals.
> (b) For school fiscal year 2026 only:

**Fact:** Section 18(1)(b): FY 2026-only rules (one extra FTE, written commitment)

> (i) prior to enhancements under subsection (1)(b)(ii) and applicable for the fiscal year 2026
> budget, each school district must have the number of full-time equivalent quality educators and qualified staff
> increased by 1.
> (ii) an educational entity must receive the enhanced incentives based on the entity's commitment,
> in a format prescribed by the superintendent of public instruction, to meet the revised legislative goals for fiscal
> year 2026 established in [this act]:
> (A) a teacher base salary in fiscal year 2026 that is at least 11 times the fiscal year 2026 quality
> educator and qualified staff payment amount provided in 20-9-306, as amended in House Bill No. 15; and
> (B) a teacher base salary in fiscal year 2026 that is at least 62% of the teacher average salary in
> fiscal year 2025; and
> (iii) the superintendent of public instruction shall allow an educational entity the opportunity to
> provide this commitment until [the effective date of this act] or May 15, 2025, whichever is later, and adjust the
> entity's general fund BASE and maximum general fund budget limits and quality educator and qualified staff
> payment for fiscal year 2026 accordingly and as applicable.

**Fact:** Section 18(2)-(3): emergency authorized teachers, district clerks from FY 2027, housing-cost limit for FY 2026

> (2) (a) The legislature intends that emergency authorized teachers are included with the quality
> educator and qualified staff payments distributed beginning in fiscal year 2026.
> (b) The legislature intends that eligible district clerks are included with the quality educator and
> qualified staff payments distributed beginning in fiscal year 2027.
> (3) The legislature intends that the increases in maximum general fund budget limits related to
> housing costs under [this act] apply for fiscal year 2026 and that the department of revenue and the
> superintendent of public instruction collaborate to meet this intention. As applies to school fiscal year 2026:
> (a) the department of revenue shall provide the housing cost data as described in [this act] that it
> would have provided in December 2023, had [this act] been effective then, to OPI within 10 days of [the
> effective date of this act]; and
> (b) the superintendent of public instruction shall inform a school district of any increase to the
> district's maximum general fund budget limit for fiscal year 2026 by June 1, 2025.

**Fact:** Section 18(5)-(6): future ready first distributed FY 2028; resource sharing FY 2027

> (5) The legislature intends that the future ready payment component provided for in [section 14] be
> fully operational for and result in initial distribution of funding by the office of public instruction during fiscal year
> 2028, based on the achievements of high school graduates of school year 2026 during their high school
> careers.
> (6) The legislature intends that the incentive for resource sharing under [section 16] be fully
> operational for and result in distribution of funding by the office of public instruction during fiscal year 2027.

**Fact:** Sections 21-22: effective on passage; applies to school years beginning on or after July 1, 2025

> Section 21. Effective date. [This act] is effective on passage and approval.
> Section 22. Applicability. [This act] applies to school years beginning on or after July 1, 2025.

### A41. H.B. 483 (2025), Ch. 658: school funding and property taxes

- Type: public act (enrolled bill PDF)
- Issuing body: Montana Legislature, 69th Legislature (2025)
- Date: 2025
- URL: https://bills.legmt.gov/ (enrolled PDF saved by the main session; the main session holds the per-bill address)
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: HB0483-2025.txt

**Fact:** Section 23: coordination with H.B. 156; sections 8 and 9 terminate June 30, 2026; replacement text of 20-9-365(2) effective July 1, 2026

> Section 23. Coordination instruction. If both House Bill No. 156 and [this act] are passed and
> approved, then:
> (1) [sections 8 and 9 of this act], amending 20-9-367 and 20-9-368, terminate June 30, 2026; and
> (2) effective July 1, 2026, [section 19(2) of this act] must be replaced with:
> "(2) After completing the analysis under subsection (1) and by the May 1 deadline for finalizing
> guaranteed tax base aid ratios under 20-9-369, the office of public instruction shall annually adjust the
> guaranteed tax base multipliers and calculations outlined in sections 20-9-366 through 20-9-368 to prevent any
> statewide increase in property taxes due to the combined effects of reappraisal and the standard guaranteed
> tax base aid formulas supporting the countywide levy for BASE budget funding support and the countywide
> school retirement funds budgets of counties."

**Fact:** Sections 24-25: effective on passage; applies to budgeting for school fiscal years beginning on or after July 1, 2025

> Section 24. Effective date. [This act] is effective on passage and approval.
> Section 25. school fiscal years beginning on or after July 1, 2025.
> Applicability. [This act] applies to school district budgeting and funding distributions for

### A42. H.B. 15 (2025), Ch. 38: inflation adjustments for FY 2026 and FY 2027

- Type: public act (enrolled bill PDF)
- Issuing body: Montana Legislature, 69th Legislature (2025)
- Date: 2025
- URL: https://bills.legmt.gov/ (enrolled PDF saved by the main session; the main session holds the per-bill address)
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: HB0015-2025.txt

**Fact:** Sections 2-3: effective and applicable July 1, 2025

> Section 2. Effective date. [This act] is effective July 1, 2025.
> Section 3. Applicability. [This act] applies to school fiscal years beginning on or after July 1, 2025.

## OPI documents

### A43. OPI, Indian Education for All entitlements, FY 2027

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY report, see page footer
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Entitlements/Indian%20Education%20for%20All/FY2027%20Indian%20Education%20for%20All.pdf
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: OPI_FY2027_Indian_Education_for_All.txt

**Fact:** Rate $26.13 or $100 floor; statewide total

> Pursuant to 20-9-329, MCA (SB 01, 2005)
> Fund & Revenue Code: 01-3113
> The Indian education for all payment is a component of the General Fund BASE budget for the district.
> The payment is calculated by multiplying $26.13 by the Budget limit ANB of the district or $100 for each
> district, whichever is greater.
> Statewide Entitlement Total $3,899,506.97

### A44. OPI, Data for Achievement entitlements, FY 2027

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY report, see page footer
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Entitlements/Data%20for%20Achievement/FY2027%20Data%20for%20Achievement.pdf
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: OPI_FY2027_Data_for_Achievement.txt

**Fact:** Statewide total. The heading's $23.58 is the FY 2025 rate, left in the text; the amounts paid use $25.02 (see the Grant row)

> 0003 Grant Elem 7 0 $175.14

**Fact:** Report heading

> Pursuant to 20-9-325, MCA (HB 191, 2015)
> Fund & Revenue Code: 01-3116
> The data for achievement payment is a component of the General Fund BASE budget of the district. The
> payment is calculated by multiplying $23.58 by the district’s budget limit ANB. Funds received must be
> used to pay for costs associated with a statewide data system.
> Statewide Entitlement Total $3,827,109.24

**Fact:** Statewide totals row

> Statewide Totals 106,678 46,297 $3,827,109.24

### A45. OPI, At-Risk Student entitlements, FY 2027

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY report, see page footer
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Entitlements/At%20Risk/FY2027%20At%20Risk.pdf
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: OPI_FY2027_At_Risk.txt

**Fact:** Distribution method and statewide total

> Pursuant to 20-9-328, MCA
> Fund & Revenue Code: 01-3112
> The at-risk student payment is a component of the General Fund BASE budget of the district. The payment
> must be distributed to public school districts by the office of public instruction in the same manner that the
> office of public instruction allocates the funds received under 20 U.S.C. 6332, et seq. The office of public
> instruction shall prorate payments to districts based upon the available appropriation.
> The available appropriation is distributed in the same manner as Federal Title I monies.

**Fact:** Statewide totals row

> Statewide Totals $52,216,035.00 $6,591,732.00

### A46. OPI, American Indian Achievement Gap entitlements, FY 2027

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY report, see page footer
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Entitlements/Student%20Achievement%20GAP/FY2027%20Student%20Achievement%20Gap.pdf
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: OPI_FY2027_Student_Achievement_Gap.txt

**Fact:** $256 per American Indian student; statewide total

> Pursuant to 20-9-330, MCA – (2005 Leg. Special Session, eff. 07/01/2006)
> Fund & Revenue Code: 01-3114
> The American Indian achievement gap payment is a component of the General Fund BASE budget of the
> district. The payment is calculated by multiplying $256 by the number of self-identified American Indian
> students enrolled in the district based on the count of regularly enrolled students on the first Monday in October
> of the prior school years as reported to the office of public instruction.
> Statewide Entitlement Total $5,104,384.00

**Fact:** Statewide totals row

> Statewide Totals 19,939 $5,104,384.00 $5,104,384.00

### A47. OPI, Quality Educator entitlements, FY 2027 (also the list of who met the teacher pay goal: the "TIP FTE" column is nonzero)

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY report, see page footer
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Entitlements/Quality%20Educator/FY2027%20Quality%20Educator%20Component.pdf
- Accessed: 2026-12-27
- Pinpoint: as labelled
- File: OPI_FY2027_Quality_Educator_Component.txt

**Fact:** Stated payment amount and statewide total

> The payment is $3,896 - effective July 1, 2024, per full-time equivalent educators, as reported for accreditation purposes in the
> previous school year per established criteria.
> Statewide Entitlement Total $101,176,182.43

**Fact:** Column headings

> Extract
> FTE + FTE
> Adj + TIP
> FTE + FTK
> FTE
> = Total
> FTE Entitlement

**Fact:** Statewide totals row

> Statewide Totals 12,971.203 40.500 12957.543 0.000 25,969.246 $101,176,182.43

**Fact:** District row 0003

> 0003 Grant Elem 1.000 0.000 1.000 0.000 2.000 $7,792.00

**Fact:** District row 0965

> 0965 Billings Elem 851.985 * 13.000 864.985 0.000 1729.970 $6,739,963.12

**Fact:** District row 0966

> 0966 Billings H S 407.211 * 8.100 415.311 0.000 830.622 $3,236,103.31

**Fact:** District row 0400

> 0400 Browning Elem 129.782 0.000 129.782 0.000 259.564 $1,011,261.34

**Fact:** District row 0401

> 0401 Browning H S 50.113 0.000 50.113 0.000 100.226 $390,480.50

**Fact:** District row 0659

> 0659 Malta K-12 Schools 46.250 0.000 46.250 0.000 92.500 $360,380.00

**Fact:** District row 0546

> 0546 Ennis K-12 Schools 41.410 0.000 41.410 0.000 82.820 $322,666.72

**Fact:** District row 0010 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0010 Wisdom Elem 1.330 0.000 0.000 0.000 1.330 $5,181.68

**Fact:** District row 0012 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0012 Polaris Elem 1.330 0.000 0.000 0.000 1.330 $5,181.68

**Fact:** District row 0161 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0161 Knees Elem 2.500 0.000 0.000 0.000 2.500 $9,740.00

**Fact:** District row 0385 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0385 Pine Grove Elem 1.300 0.000 0.000 0.000 1.300 $5,064.80

**Fact:** District row 0386 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0386 Kester Elem 1.300 0.000 0.000 0.000 1.300 $5,064.80

**Fact:** District row 0394 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0394 Ross Elem 1.300 0.000 0.000 0.000 1.300 $5,064.80

**Fact:** District row 0529 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0529 Fortine Elem 8.000 0.000 0.000 0.000 8.000 $31,168.00

**Fact:** District row 0705 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0705 Broadus Elem 15.055 0.000 0.000 0.000 15.055 $58,654.28

**Fact:** District row 0706 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0706 Powder River Co Dist H S 9.845 0.000 0.000 0.000 9.845 $38,356.12

**Fact:** District row 0718 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0718 Garrison Elem 2.500 * 0.500 0.000 0.000 3.000 $11,688.00

**Fact:** District row 0719 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0719 Elliston Elem 3.700 * 0.500 0.000 0.000 4.200 $16,363.20

**Fact:** District row 0720 (no incentive FTE: the 12 districts paid $3,896 per educator)

> 0720 Avon Elem 3.500 * 0.500 0.000 0.000 4.000 $15,584.00

### A48. OPI, FY 2027 BASE aid payment schedule

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: updated 06/2026
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Fiscal%20Payment%20Schedule/FY2027%20Payments%20Schedule.pdf
- Accessed: 2026-12-27
- Pinpoint: whole document
- File: OPI_FY2027_Payments_Schedule.txt

**Fact:** Schedule

> FINAL - PAYMENT SCHEDULE - FISCAL YEAR 2027
> The following distribution dates for FY2027 BASE aid payments to K-12 schools are proposed to the
> Montana Board of Public Education and scheduled according to 20-9-344, MCA.
> August 27 Direct State Aid, Quality Educator Component, At Risk Component, Indian Education
> for All, Student Achievement Gap, Data for Achievement, Special Education, Technology, and
> Transportation Prepayment
> September 24 Direct State Aid, Quality Educator Component, At Risk Component, Indian
> Education for All, Student Achievement Gap, Data for Achievement, and Special Education
> October 27 Direct State Aid, Quality Educator Component, At Risk Component, Indian Education
> for All, Student Achievement Gap, Data for Achievement, and Special Education
> November 19 Direct State Aid, Quality Educator Component, At Risk Component, Indian
> Education for All, Student Achievement Gap, Data for Achievement, and Special Education
> December 17 County Guaranteed Tax Base Aid for General Fund, State Coal Mitigation Block
> Grant, and County Retirement
> January 28 Direct State Aid, Significant Enrollment Increase, Quality Educator Component, At
> Risk Component, Indian Education for All, Student Achievement Gap, Data for Achievement,
> Special Education, and Indian Language Immersion Payment
> February 25 Direct State Aid, Significant Enrollment Increase, Quality Educator Component, At
> Risk Component, Indian Education for All, Student Achievement Gap, Data for Achievement, and
> Special Education
> March 25 Direct State Aid, Significant Enrollment Increase, Quality Educator Component, At Risk
> Component, Indian Education for All, Student Achievement Gap, Data for Achievement, Special
> Education, and Transportation
> April 27 Direct State Aid, Significant Enrollment Increase, Quality Educator Component, At Risk
> Component, Indian Education for All, Student Achievement Gap, Data for Achievement, and Special
> Education
> May 27 County Guaranteed Tax Base Aid for General Fund, State Coal Mitigation Block Grant,
> State Major Maintenance Aid, Debt Service Assistance and County Retirement
> June 24 Direct State Aid, Significant Enrollment Increase, Quality Educator Component, At Risk
> Component, Indian Education for All, Student Achievement Gap, Data for Achievement, Special
> Education, and Transportation
> updated 06/2026

### A49. OPI, General Fund GTB Subsidy Per Mill FY2027 (final ratios)

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: 4/30/2026
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/04.County/Information/General%20Fund%20Guaranteed%20Tax%20Base%20Subsidy/FY2027%20General%20Fund%20Guaranteed%20Tax%20Base%20Subsidy.pdf
- Accessed: 2026-12-27
- Pinpoint: header and county rows 01, 18, 28, 36, 56
- File: OPI_FY2027_General_Fund_Guaranteed_Tax_Base_Subsidy.txt

**Fact:** Multiplier 2.99 and statewide ratios 48.03 / 85.82, with column headings

> General Fund GTB Subsidy Per Mill FY2027
> 4/30/2026
> Co GF Multiplier 2.99 20-9-365, MCA
> County General Fund GTB Mill Value Ratio
> 290,931,236 162,809,181 4,672,982,353 4,672,982,353 48.03 85.82
> Co Co Name
> ELEM BASE Levy
> Area FY26
> HS BASE Levy
> Area FY26
> ELEM County TV
> FY26 for Subsidy
> HS County TV
> FY26 for Subsidy
> EL County BASE GTB
> Ratio (using FY26) for
> FY27
> HS County BASE GTB
> Ratio (using FY26) for
> FY27
> El GTB Subsidy
> per mill for FY27
> HS GTB Subsidy
> per mill for FY27

**Fact:** County row 01

> 01 Beaverhead 2,494,248 1,358,685 31,210,421 31,210,421 12.51 22.97 88,588 85,392

**Fact:** County row 18

> 18 Glacier 5,283,653 2,784,328 36,558,927 36,558,927 6.92 13.13 217,215 202,392

**Fact:** County row 28

> 28 Madison 2,263,684 1,403,723 639,465,933 639,465,933 282.49 455.55 - -

**Fact:** County row 36

> 36 Phillips 1,543,894 1,092,755 14,456,321 14,456,321 9.36 13.23 59,697 79,324

**Fact:** County row 56

> 56 Yellowstone 44,173,890 23,092,886 420,942,495 420,942,495 9.53 18.23 1,700,729 1,560,889

### A50. OPI, FY 2027 preliminary budget data sheets: statewide ratios used in March 2026

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: March 2026
- URL: https://opi.mt.gov/_docs/folder/folder3/FY2027_PreliminaryBudgetDataSheets.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF page 3
- File: FY2027_PreliminaryBudgetDataSheets.txt

**Fact:** Preliminary statewide general fund BASE ratios 44.97 (elementary) and 80.37 (high school)

> k. Statewide General Fund BASE Value 44.97 80.37

### A51. OPI, Understanding Montana School Finance, FY 2026: guaranteed tax base ratio method

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: December 2025
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/00.School%20Finance%20Home%20Page/School%20Finance%20Information/Understanding%20Montana%20School%20Finance%20FY2026.pdf
- Accessed: 2026-12-27
- Pinpoint: GTB questions and answers
- File: Understanding_Montana_School_Finance_FY2026.txt

**Fact:** FY 2026 multiplier was 262%; ratio = statewide taxable value x multiplier / locally funded share of BASE budgets (FY 2026 method)

> A: The statewide taxable valuation is multiplied by 262% for FY 2026. This is then divided by the locally funded portion
> of BASE budgets, which includes 35.3% of the basic and per-ANB entitlements and 40% of the total special education
> allowable cost payments for all schools statewide.
> The State GTB Ratio is calculated as follows:
> Statewide Taxable Valuation x 262% Divided by (35.3% of Basic Entitlement + 35.3% of per-ANB Entitlement + 40%
> Special Education)
> This process is done for elementary and high schools separately. A similar process is applied to individual districts and if
> the district falls below the statewide ratio, the district will qualify to receive GTB.

### A52. OPI, County Equalization Report, 2025-26 (county equalization and state share of direct state aid)

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: generated 12/14/2026
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/04.County/Equalization%20Payments/FY%202026%20Equalization%20Report.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1
- File: OPI_FY_2026_Equalization_Report.txt

**Fact:** Latest county equalization report posted is 2025-26; example of direct state aid split between county equalization and state share (Beaverhead elementary)

> County Equalization Report
> 2025-26 School Year
> 01 Beaverhead
> Direct State Aid: 2,856,452.97 ELEMENTARY
> Total Payments to State: 1,260,591.30 County Equalization Ratio: 0.44131351
> District Joint ANB Direct State Aid County Equalization State Share
> 0003 Grant Elem 6 44,568.14 19,668.52 24,899.62
> 0005 Dillon Elem 799 2,545,502.06 1,123,364.46 1,422,137.60
> 0007 Wise River Elem Located 6 44,568.14 19,668.52 24,899.62
> 0010 Wisdom Elem Located 10 56,180.30 24,793.13 31,387.17
> 0012 Polaris Elem 7 47,471.31 20,949.73 26,521.58
> 0014 Jackson Elem 5 41,664.87 18,387.27 23,277.60
> 0015 Reichle Elem 17 76,498.15 33,759.67 42,738.48
> 01 Beaverhead County Totals 850 2,856,452.97 1,260,591.30 1,595,861.67

### A53. OPI, STARS Act guidance

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: May 2025
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/01.Accounting/Guidance%20and%20Manuals/Program%20Guidance/STARS%20Act%20Guidance.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 1-7
- File: OPI_STARS_Act_Guidance.txt

**Fact:** Overview of changes (page 1)

> The Student and Teacher Advancement for Results and Success (STARS) Act was established
> with HB 252 of the 2025 legislative session. It amends the district general fund school funding
> formula by including the district clerk in the quality education component payment, replaces a
> limited incentive for increasing beginning teacher salaries under the TEACH act with an
> expanded incentive that doubles a district’s quality educator payment, creates a new incentive
> for resource sharing among districts, restores full funding to the Advanced Opportunities
> program, renames and redefines the quality educator payment, establishes a new funding
> component related to post-graduation preparation termed the future ready payment, amends
> the maximum budget limitation calculation for districts with elevated housing costs, and
> requires the creation of a school funding data dashboard.

**Fact:** Incentive retention rule and resource sharing from FY 2027 (page 2)

> Instead of the former limited incentive payment for teachers in the first three years of their
> career, the STARS Act provides a double QEC payment for all quality educators employed by the
> district if it meets the legislative goals for teacher base pay.
> • After first meeting the legislative goal for teacher base pay, a district will continue to
> receive the incentive unless it fails to meet eligibility for two consecutive years. After
> two consecutive years of failing to meet the legislative goal for teacher base pay, the
> district must comply in the third year to avoid a loss of funding.
> • Additional increases are provided to school districts qualifying for the shared resource
> incentive described in New Section 16 of HB 252 beginning in FY2027. That incentive
> applies to districts that share staff across multiple districts. Provided that each district
> sharing staff employ the individual at least 0.33 FTE, each district sharing a QEC qualified
> staff member (including district clerk) will each be allowed to receive a quality educator

**Fact:** Housing-cost maximum budget example (page 3)

> • A district who meets the legislative goal for base teacher pay under 20-9-324, MCA,
> (Qualifies for Teacher Incentive) AND.
> • Any territory in the county in which the median market value for residential properties
> is greater than 105% of the median county market value for residential properties in the
> state will have an adjustment to its maximum budget limit. It will be required that these
> districts will have the maximum general fund budget calculated by multiplying the
> amount calculated as maximum budget limit by the percentage by which the county
> median market value exceeds the median county market value for residential properties
> in the state divided by 60. For example, the maximum budget of a district in a county
> with a median market value that is 300% higher than the statewide average will have its
> maximum budget expanded by 5% (e.g. 300% divided by 60 = 5%).

**Fact:** Future ready payment first paid in FY 2028 (page 7)

> o The future ready payment is set to begin in Fiscal Year 2028 based on the
> achievements of high school graduates from the 2025-2026 school year during
> their high school careers. This is clarified in the transition section of HB 252.

### A54. OPI, HB 252 Teacher Incentive Guidance

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: September 2025 (page footers say May 2025)
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/01.Accounting/Guidance%20and%20Manuals/Program%20Guidance/Teacher%20Incentive%20Guidance.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 3-4
- File: OPI_Teacher_Incentive_Guidance.txt

**Fact:** The law before the STARS Act (2021 TEACH Act)

> During the 2021 Legislative Session, HB 143 An Act incentivizing increases in base pay for teachers,
> established the TEACH Act (20-9-324, MCA). The TEACH Act provided additional quality educator
> component payments to school districts employing teachers that were within their first three years of
> their licensed teaching career if they met the qualifications of having a base pay that was equivalent to at
> least 10 times the quality educator payment. An additional requirement for class 1 districts was that they
> had to have a base teacher pay that was not less than 70% of the teacher average pay.

**Fact:** Additional payment is two times the FTE (page 3)

> The additional quality educator and qualified staff payment for an educational entity that meets the
> legislative goal for competitive base pay of teachers will include two times the number of full-time
> equivalent quality educators and qualified staff as provided in 20-9-327, MCA.

### A55. OPI, Special Education Summary, FY 2027 (final)

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: 9/2/2026
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Entitlements/Special%20Education/FY2027%20Special%20Education%20Summary.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1; district rows
- File: OPI_FY2027_Special_Education_Summary.txt

**Fact:** FY 2027 block grant rates, disproportionate threshold rate and reimbursement rate

> Instructional block Grant: $168.51
> Related Services Block Grant: $56.17
> Threshold Rate: 3.4579513500 Disproportionate Reimbursement Rate: 0.40

**Fact:** District row 0003 (columns: instructional block grant, related services block grant, expenditures, disproportionate reimbursement, travel, administrative, match, total state payment)

> 0003 Grant Elem 1,179.57 0.00 828.86 0.00 0.00 0.00 519.01 1,179.57

**Fact:** District row 0965 (columns: instructional block grant, related services block grant, expenditures, disproportionate reimbursement, travel, administrative, match, total state payment)

> 0965 Billings Elem 1,906,690.65 635,563.55 14,364,007.52 1,311,420.86 0.00 0.00 838,943.88 3,853,675.06

**Fact:** District row 0966 (columns: instructional block grant, related services block grant, expenditures, disproportionate reimbursement, travel, administrative, match, total state payment)

> 0966 Billings H S 937,421.13 312,473.71 4,376,283.67 0.00 0.00 0.00 412,465.29 1,249,894.84

**Fact:** District row 0400 (columns: instructional block grant, related services block grant, expenditures, disproportionate reimbursement, travel, administrative, match, total state payment)

> 0400 Browning Elem 223,275.75 74,425.25 2,076,464.49 303,875.71 0.00 0.00 98,241.33 601,576.71

**Fact:** District row 0401 (columns: instructional block grant, related services block grant, expenditures, disproportionate reimbursement, travel, administrative, match, total state payment)

> 0401 Browning H S 118,462.53 39,487.51 475,414.14 0.00 0.00 0.00 52,123.51 157,950.04

**Fact:** District row 0659 (columns: instructional block grant, related services block grant, expenditures, disproportionate reimbursement, travel, administrative, match, total state payment)

> 0659 Malta K-12 Schools 85,097.55 28,365.85 386,389.60 0.00 0.00 0.00 37,442.93 113,463.40

**Fact:** District row 0546 (columns: instructional block grant, related services block grant, expenditures, disproportionate reimbursement, travel, administrative, match, total state payment)

> 0546 Ennis K-12 Schools 78,357.15 0.00 349,548.62 0.00 0.00 0.00 34,477.15 78,357.15

### A56. OPI, Special Education Cooperative Allowable Cost Funding, FY 2027 (final)

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY 2027
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Entitlements/Special%20Education%20Cooperatives/FY2027%20Special%20Education%20Allowable%20Funding%20Coop.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1
- File: OPI_FY2027_Special_Education_Allowable_Funding_Coop.txt
- Note: FY 2026 rates for comparison are in OPI_FY2026_Special_Education_Summary.txt ($163.60 and $54.53).

**Fact:** Cooperative funding components (first cooperative)

> 9689 Bear Paw Cooperative
> Instructional Block Grant (IBG) Rate 168.51
> Related Services Block Grant (RSBG) Rate 56.17
> Travel Entitlement 75,882.14
> Administrative/Operations and Maintenance Entitlement 97,754.04
> Total Travel and Administrative Entitlements 173,636.18

### A56a. OPI, Special Education Summary, FY 2026 (final): prior-year rates

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY 2026
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/11.State%20School%20Payments/Entitlements/Special%20Education/FY2026%20Special%20Education%20Summary.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1
- File: OPI_FY2026_Special_Education_Summary.txt

**Fact:** FY 2026 rates

> Instructional block Grant: $163.60
> Related Services Block Grant: $54.53
> Threshold Rate: 3.1549533600 Disproportionate Reimbursement Rate: 0.40

## Statewide and district budget figures

### A57. OPI, FY 2027 adopted budgets: statewide comparison FY 2026 to FY 2027

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: data of Oct 6, 2026
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/07.OPI%20Financial%20Data%20Files/School%20Budget%20and%20Expenditure%20Data/Budget/FY%202027%20Budget.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet Compare26to27, rows by column code
- File: FY2027_Budget_Compare26to27.csv

**Fact:** Statewide rows: ANB, payments, BASE, maximum, adopted budget, direct state aid, special education, guaranteed tax base aid, BASE and over-BASE levies (columns: FY 2026, FY 2027, difference, ratio)

> "Statewide Totals of Adopted Budgets for FY27 compared to FY26  - Data Oct 6, 2026"
> Column,Description ,FY 2026,FY 2027,Diff,%
> ANB_EL,EL ANB use to determine GF Budget,108306,106664,-1642,-1.5160748250327776E-2
> ANB_HS,HS ANB used to determine GF Budget,46778,46297,-481,-1.0282611484030955E-2
> ,Total ANB,155084,152961,-2123,-1.3689355446080834E-2
> AI Achieve,American Indian Achievement Gap Payment,5014362,5104384,90022,1.7952832284545871E-2
> FTE,Quality Educator FTE,13039.851000000008,12833.210000000008,-206.64099999999962,-1.5846883526506515E-2
> QEPymt,Quality Educator Payment,98385131.74000001,99789260.980000079,1404129.2400000691,1.4271762563785829E-2
> AtRiskPymt,At-Risk Student Payment,6395447.6700000027,6590027.7700000005,194580.09999999776,3.0424781819846817E-2
> IEFAPymt,Indian Education for All Payment,3779713.1200000015,3898801.4600000004,119088.33999999892,3.1507243068224944E-2
> DataForAchievement,DataForAchievement,3766990.3599999985,3826758.9599999976,59768.599999999162,1.5866406411509687E-2
> GF_BASE,BASE Budget or Permissive Budget,1165083419.23,1186606539.6000006,21523120.370000601,1.8473458650905154E-2
> GF_MAX,Maximum General Fund Budget,1455585865.9999995,1483859709.4899988,28273843.489999294,1.9424373477668341E-2
> GF_BDGT,Adopted General Fund Budget,1385171630.9800017,1421725687.5399992,36554056.559997559,2.6389550393936204E-2
> PERCENTOFMAX,Percent of Bdgt to Max,372.82260000000025,374.2675000000001,,
> GF_AWOV,Allowable General Fund Budget w/o a vote,1379927254.9900012,1417497765.6299989,37570510.639997721,2.7226442918739185E-2
> GF_AMV,Allowable General Fund Budget w/ a vote,1465120819.1400006,1494431072.3499982,29310253.209997654,2.0005348928972454E-2
> DSA_FDTN,Direct State Aid or Foundation Payment,551847636.45000041,562229979.02000034,10382342.569999933,1.8813784610529204E-2
> DSA_NISO,District Share of Direct State Aid,94942.46,47400.47,-47541.990000000005,-0.50074529351777908
> SPEDDIST,Special Education Payment to District,42058779.049999982,42876141.04999999,817362.00000000745,1.9433802370447267E-2
> SPEDCOOP,Special Education Payment to Cooperative,2606970.2399999993,2644315.0900000008,37344.85000000149,1.4325000503266773E-2
> GF_RES_OP,General Fund Operating Reserve,121570280.98999995,126405876.79000005,4835595.8000001013,3.9776134106310611E-2
> GF_RES_EXC,General Fund Excess Reserves,5620185.0700000003,5039881.4099999992,-580303.66000000108,-0.10325347880403538
> NLREV_GF*,General Fund Non-Levy Revenue,28116870.750000011,28845954.909999978,729084.15999996662,2.5930487303604591E-2
> GTBA,Guaranteed Tax Base Aid,295693217.98999983,0,-295693217.98999983,-1
> LEV_B_EL,Elementary BASE Levy Revenue,81120457.651499972,0,-81120457.651499972,-1
> LEV_B_HS,High School BASE Levy Revenue,50115154.878500007,0,-50115154.878500007,-1
> RATIO_EL,District's Elem BASE Ratio,,,,
> RATIO_HS,District's HS BASE Ratio,,,,
> LEV_OB,Over BASE Levy,214753097.13999993,216289385.36000001,1536288.2200000882,7.1537418573226208E-3
> NLR_OB,Non-Levy Revenue Used in the Over Base Area,642367.49,14791490.490000004,14149123.000000004,22.026524100713758
> TAX_VAL,Taxable Valuation,8201391437,9230208992,1028817555,0.12544426917102897
> GTBM_EL,GTB Aid per Elem Mill,7857247,0,-7857247,-1
> GTBM_HS,GTB Aid per HS Mill,7775235,0,-7775235,-1
> NONISOMILLS,Non-Isolated Mills Levied - General Fund,209.10999999999999,159.84,-49.269999999999982,-0.23561761752187838
> EL_BASE_MILLS,Elementary BASE Mills Levied - General F,5307.5999999999995,0,-5307.5999999999995,-1
> HS_BASE_MILLS,High School BASE Mills Levied- General F,1825.8300000000004,0,-1825.8300000000004,-1
> OVERBASEMILLS,Over Base Mills Levied - General Fund,12875.570000000003,10882.339999999991,-1993.2300000000123,-0.15480712698544699
> MILLV,District Mill Value,8201383,9230213,,

### A58. OPI, FY 2027 adopted budgets: general fund revenue recap

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: data of Oct 6, 2026
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/07.OPI%20Financial%20Data%20Files/School%20Budget%20and%20Expenditure%20Data/Budget/FY%202027%20Budget.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet GeneralFundRecap, whole
- File: FY2027_Budget_GeneralFundRecap.csv

**Fact:** General fund recap, FY 2026 and FY 2027; note that guaranteed tax base aid is county revenue from FY 2027

> Montana Office of Public Instruction,,,,,,,,,,
> Recap of All School District General Fund Budgets,,,,,,,,,,
> ,,,,,2026,,2027,,$ change,% change
> Total General Fund Budget Expenditures,,,,,1385171630.98,,1421725687.5399992,,36554056.559999228,2.6389550393937443E-2
> State Funding,,,,,,,,,,
> DSA,,,,,551847636.45000041,,562229979.02000034,,10382342.569999933,1.8813784610529204E-2
> Sp Ed,,,,,42058779.049999982,,42876141.04999999,,817362.00000000745,1.9433802370447267E-2
> GTB*,,,,,295693217.98999983,,0,,-295693217.98999983,-1
> AI Achieve,,,,,5014362,,5104384,,90022,1.7952832284545871E-2
> QEPymt,,,,,98385131.74000001,,99789260.980000079,,1404129.2400000691,1.4271762563785829E-2
> AtRiskPymt,,,,,6395447.6700000027,,6590027.7700000005,,194580.09999999776,3.0424781819846817E-2
> IEFAPymt,,,,,3779713.1200000015,,3898801.4600000004,,119088.33999999892,3.1507243068224944E-2
> DataForAchievement,,,,,3766990.3599999985,,3826758.9599999976,,59768.599999999162,1.5866406411509687E-2
> Total State,,,,,1006941278.3800002,,724315353.24000049,,-282625925.13999975,-0.28067766334368327
> Non-Levy,,,,,28116870.750000011,,28845954.909999978,,729084.15999996662,2.5930487303604591E-2
> Property Tax,,,,,346083652.13,,216384247.97,,-129699404.16,-0.37476316307272667
> Reappropriation,,,,,4054499.0799999996,,5102626.7700000051,,1048127.6900000055,0.25850978612134884
> Total Revenues,,,,,1385196300.3400002,,974648182.89000046,,-410548117.44999969,-0.29638262631024176
> Excess Revenues over Budget Exp,,,,,24669.360000133514,,-447077504.64999878,,-447102174.00999892,-18123.784889740924
> "*Note that general fund GTB, as of FY2027, is now considered a county revenue and will be distributed to school districts along with county levy, FBR & NLR to support the school district's BASE requirement area. "

### A59. OPI, FY 2027 adopted budgets: seven example districts

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: data of Oct 6, 2026
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/07.OPI%20Financial%20Data%20Files/School%20Budget%20and%20Expenditure%20Data/Budget/FY%202027%20Budget.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet OPIBUD27, header row and rows for LE 0003, 0965, 0966, 0400, 0401, 0659, 0546
- File: FY2027_Budget_OPIBUD27.csv

**Fact:** Column header row

> State FY,CO,CONAME,LE,LE NAME,Level,ANBE1,ANBE2,ANBE3,ANBE4,ANBH1,ANBH2,ANBH3,ANBM1,ANBM2,ANBM3,ANB EL,ANB HS,ANB Total,Ai Achieve,FTE,QEPymt,At Risk Pymt,IEFor All Pymt,Data For Achievement,GF BASE,GF MAX,GF BDGT,PERCENTOFMAX,GF AWOV,GF AMV,DSA FDTN,DSA NISO,SPEDDIST,SPEDCOOP,GF RES OP,GF RES EXC,NLREV GF,GTBA,LEV B EL,LEV B HS,RATIO EL,RATIO HS,LEV OB,NLR OB,TAX VAL,GTBM EL,GTBM HS,NONISOMILLS,EL BASE MILLS,HS BASE MILLS,OVERBASEMILLS,MILLV,MILLS GF,MILLS TR,MILLS BD,MILLS TU,MILLS RT,MILLS AE,MILLS NO,MILLS TE,MILLS FL,MILLS DS,MILLS BR,TR BDGT,BD BDGT,TU BDGT,RT BDGT,AE BDGT,NO BDGT,TE BDGT,FL BDGT,DS BDGT,BR BDGT,FBR GF,FBR TR,FBR BD,FBR TU,FBR RT,FBR AE,FBR NO,FBR TE,FBR FL,FBR DS,FBR BR,NLREV TR,NLREV BD,NLREV TU,NLREV RT,NLREV AE,NLREV NO,NLREV TE,NLREV FL,NLREV DS,NLREV BR,PROPTAX GF,PROPTAX TR,PROPTAX BD,PROPTAX TU,PROPTAX AE,PROPTAX NO,PROPTAX TE,PROPTAX FL,PROPTAX DS,PROPTAX BR,RES TR,RES RT,RES AE,RES DS,COREV GF,COREV TR,COREV RT,COREV NO,FEDREV GF,FEDREV TR,FEDREV BD,FEDREV TU,FEDREV RT,FEDREV AE,FEDREV TE,FEDREV FL,FEDREV DS,STREV GF,STREV TR,STREV TE,STREV FL,STREV NO,STREV BR,ONLREV GF,EXCREV GF,BDGTEQUITY,EQUITYDESC,EquityStatus

**Fact:** Budget file row, district 0003

> 2027,01,Beaverhead,0003,Grant Elem,EL,7,0,0,0,0,0,0,0,0,0,7,0,7,0,1,7792,316.49,0,175.14,97601.74,120941.79,105601.74,0.87319999999999998,105601.74,120941.79,48895.9,0,1179.57,393.19,10560.17,5097.46,598.69000000000005,0,0,0,1,0,8000,0,1903554,0,0,0,0,0,4.2,1904,4.2,2.08,0,0,0,0,0,0,0,0,0,5953.5,124492.94,0,14895,0,0,209.32,0,0,0.72,393.42,1306.76,124492.94,0,1197.6099999999999,0,0,127.04,0,0,0.72,0,0,0,0,0,0,0,0,0,0,8000,3951.39,0,0,0,0,0,0,0,0,1190.7,2979,0,0,38250.53,173.83,13697.39,0,0,0,0,0,0,0,0,0,0,58359.1,521.52,82.28,0,0,0,0,0,EQ,Equalized,80-89.9%,,

**Fact:** Budget file row, district 0965

> 2027,56,Yellowstone,0965,Billings Elem,EL,8732,3,0,0,0,0,0,2639,8,0,11382,0,11382,410112,864.98500000000001,6739963.1200000001,533492.89,297411.65999999997,284777.64,77766327.430000007,96960222.239999995,94832458.260000005,0.97809999999999997,94832458.260000005,96960222.239999995,35818906.240000002,0,3853675.06,0,9254304.5999999996,0,676919.63,0,0,0,1,0,16726971.51,339159.32,268954047,0,0,0,0,0,62.19,268954,62.19,21.91,0,30.24,0,2.4500000000000002,0,4.46,0,28.11,1.29,7552552,0,8290000,15332050,741345,0,2258651.88,1091357.0900000001,10299589.439999999,5106791.21,0,64026.66,0,155621.98000000001,42310.67,76805.350000000006,0,993104.94,944322.4,2738063.54,3750616.21,0,0,0,0,5000,0,0,0,0,0,16726971.51,5893525.3399999999,0,8134378.0199999996,659539.65,0,1200000,0,7561525.9000000004,347662.6,1510510.4,3066410,259470.75,1105266,29490228.510000002,398750,15289739.33,0,0,0,0,0,0,0,0,0,0,47938338.609999999,1196250,65546.94,147034.69,0,1008512.4,0,0,EQ,Equalized,97%-MAX

**Fact:** Budget file row, district 0966

> 2027,56,Yellowstone,0966,Billings H S,HS,0,0,0,0,5473,11,55,0,0,0,0,5641,5641,145408,415.31099999999998,3236103.31,137381.39000000001,147399.32999999999,141137.82,44366067.43,55306082.509999998,52691392.5,0.95269999999999999,52691392.5,55306082.509999998,21684408.510000002,0,1249894.8400000001,0,5269139.25,60970.82,297835.7,0,0,0,0,1,8243496.0599999996,81829.009999999995,347088570,0,0,0,0,0,23.75,347089,23.75,7.97,0,8.19,0,5.45,0,3.17,0,1.75,0.7,3599812,0,3300000,8600000,2127911,0,1824885.31,1382003.06,821242.43,1666829.15,0,73680.41,0,456045.54,0,84860.06,0,688031.46,924529.41,163492.78,971559.15,0,0,0,0,150000,0,0,0,0,0,8243516.0599999996,2767131.59,0,2843954.46,1893050.94,0,1099459,0,657749.65,241942.7,719962.4,1429821.92,744768.85,457077.5,17408327.539999999,189750,8600000,0,0,0,0,0,0,0,0,0,0,26741733.199999999,569250,37394.85,457473.65,0,453327.3,0,0,EQ,Equalized,90-96.9%

**Fact:** Budget file row, district 0400

> 2027,18,Glacier,0400,Browning Elem,EL,1049,21,0,0,0,0,0,265,0,0,1335,0,1335,302848,129.78200000000001,1011261.34,148907.20000000001,34883.550000000003,33401.699999999997,10093180.220000001,12384044.01,10441734.890000001,0.84319999999999995,10441734.890000001,12384044.01,4313366.2,0,601576.71,0,773628.21,0,0,0,0,0,1,0,348554.66,0.01,11458344,0,0,0,0,0,30.42,11458,30.42,74.86,35.35,8.36,0,0.17,0,0,0,29.17,10,1393594.32,1916583.19,121786.24000000001,2756918,35297.019999999997,0,11554.29,232092.38,750790,994655.77,0,0,1511533.67,25982.39,74139.09,33337.97,0,3047.05,232092.38,20120.64,801820.77,0,0,0,0,0,0,0,0,397375,0,348554.66,857734.88,405049.52,95803.85,1959.05,0,0,0,334294.36,114583.44,232762.01,551383.6,12353.96,0,3646935.53,133964.85999999999,2682778.91,0,0,0,0,0,0,0,0,0,0,6446244.7000000002,401894.58,8507.24,0,0,78251.56,0,0,EQ,Equalized,80-89.9%

**Fact:** Budget file row, district 0401

> 2027,18,Glacier,0401,Browning H S,HS,0,0,0,0,703,0,0,0,0,0,0,703,703,170752,50.113,390480.5,57435.62,18369.39,17589.060000000001,5895402.6299999999,7245084.1500000004,5895402.6299999999,0.81369999999999998,5895402.6299999999,7245084.1500000004,2804727.2,0,157950.04,0,589540.26,1253.72,0,0,0,0,0,1,0,0,14249993,0,0,0,0,0,0,14250,0,21.8,12.54,3.33,0,0,0,0,0,0,1.97,581399,636312,57858.7,1371578.4,3397.44,0,6049.11,0,243656,469689.48,0,61365.78,457576.96000000002,10443.92,0,5226.83,0,1080.05,0,702567.92,356563.84,0,0,0,0,0,0,0,0,0,0,0,310602.83,178735.04,47414.78,0,0,0,0,0,28004.18,116279.8,236349.11,0,0,2278098.8199999998,52357.59,1371578.4,0,0,0,0,0,0,0,0,0,0,3617303.81,157072.79999999999,4969.0600000000004,0,0,85121.46,0,0,EQ,Equalized,At Base

**Fact:** Budget file row, district 0659

> 2027,36,Phillips,0659,Malta K-12 Schools,K12,278,0,8,0,150,0,0,79,0,0,365,150,515,23040,46.25,360380,19981.080000000002,13456.95,12885.3,4180043.13,5145983.93,5145983.93,1,5104706.04,5145983.93,2006723.27,0,113463.4,0,514598.39,26164.25,0,0,0,0,0.63,0.37,965940.8,0,7872899,0,0,0,0,0,122.69,7873,122.69,32.82,26.27,1.76,0,0,0,7.56,0,0,16.22,710000,419443.4,150000,650000,22994.75,0,103447.76,116821.29,0,430513.04,0,264792.40999999997,212629.69,136160.72,47769.04,22994.75,0,40374.53,86093.87,0,191978.04,0,0,0,0,0,0,0,0,0,0,965940.8,258422.35,206813.71,13839.28,0,0,59550,0,0,127707,142000,130000,0,0,1630113.13,46696.31,602230.96,0,0,0,0,0,0,0,0,0,0,2549930,140088.93,3523.23,30727.42,0,110828,0,0,EQ,Equalized,97%-MAX

**Fact:** Budget file row, district 0546

> 2027,28,Madison,0546,Ennis K-12 Schools,K12,246,0,0,0,134,0,0,85,0,0,331,134,465,2560,41.41,322666.71999999997,5707.67,12150.45,11634.3,3733177.57,4771345.38,4771345.38,1,4640275.1399999997,4771345.38,1820581.16,0,78357.149999999994,26119.05,477134.53,0,87810.22,0,0,0,0.63,0.37,975836.07,62331.74,593161114,0,0,0,0,0,1.65,593161,1.65,0.77,0.38,1.19,0,0.4,0,0.5,0,0,6.09,632000,576506.36,710000,746516,312000,0,819973.35,240563.31,0,5811809.2599999998,0,44079.45,336369,89.52,113421.46,62983.41,0,496826.76,205322.76,0,2148679.2599999998,5000,12000,2000,2000,9000,0,25000,5000,0,30000,975836.07,454080.44,228137.36,707910.48,240016.59,0,295000,0,0,3612822.03,126400,149303.20000000001,0,0,1454041.6400000001,32210.02,631094.54,0,0,0,0,0,0,0,0,0,0,2253657.4500000002,96630.09,3146.59,30240.55,0,20307.97,0,0,EQ,Equalized,97%-MAX

### A60. OPI, FY 2027 county mills (FP9)

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY 2027
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/07.OPI%20Financial%20Data%20Files/County%20and%20Statewide%20Data/County%20FP%209/FY2027%20FP9.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet PivotCountyMills, header and counties 01, 18, 28, 36, 56
- File: FY2027_FP9_PivotCountyMills.csv

**Fact:** Column headings

> ,,,,StateFY,2027
> ,,,,,,,Values
> ,,,,Co,Name,FP9Accepted,Sum of StateMills,Sum of ElementaryCountyMills,Sum of HighSchoolCountyMills,Sum of CountyTransportationMills,Sum of ElementaryRetirementMills,Sum of HighSchoolRetirementMills,Sum of ElGeneralBaseMills,Sum of HsGeneralBaseMills
> ,,,,01,Beaverhead,TRUE,40,33,22,2.86,11.38,7.63,19.27,10.88

**Fact:** Beaverhead county mills

> ,,,,01,Beaverhead,TRUE,40,33,22,2.86,11.38,7.63,19.27,10.88

**Fact:** Glacier county mills

> ,,,,18,Glacier,TRUE,40,33,22,4.12,20.95,10,20.420000000000002,12.16

**Fact:** Madison county mills

> ,,,,28,Madison,TRUE,40,33,22,0.15,0.6,2.25,4.25,3

**Fact:** Phillips county mills

> ,,,,36,Phillips,TRUE,40,33,22,5.19,4.93,10.73,20.39,11.53

**Fact:** Yellowstone county mills

> ,,,,56,Yellowstone,TRUE,40,33,22,1.95,14.33,7.72,20.350000000000001,11.4

### A61. OPI, FY 2027 preliminary budget data sheets: seven example districts (complete district blocks, PDF text order)

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: March 2026
- URL: https://opi.mt.gov/_docs/folder/folder3/FY2027_PreliminaryBudgetDataSheets.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pages listed on each Fact line
- File: FY2027_PreliminaryBudgetDataSheets.txt
- Note: Preliminary: uses the March ratios (A50), not the final ones (A49). The PDF text order separates labels from values; open the PDF to read the layout.

**Fact:** 0003 Grant Elem, PDF page 1

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County: 01 Beaverhead
> District: 0003 Grant Elem
> NOTE: Information shown on the asterisked lines below (*) is subject to change if your district's certified ANB is changed; any
> changes will be reflected on the FY2027 final budget form. (+) This symbol indicates whether the current ANB or 3 year average
> ANB (whichever is greater) is used to determine budget funding. Information shown on the asterisked line below (**) means that if a
> District qualifies for the Teacher Incentive Program, payment is doubled.
> 1. Certified ANB FY 2027 3 Year Avg ANB
> *Budget Unit ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement
> E1 GRANT K-8 7 62,554.00 46,832.80 + 7 62,554.00 46,832.80
> * Data For Achievement 175.14
> Threshold to Determine Disproportionate Costs 2.
> 3.
> 5.
> 7.
> * Direct State Aid 48,895.90
> ** Quality Educator 7,792.00
> 4. At Risk Student 316.49
> * Indian Education For All 6. American Indian Achievement Gap 0.00
> 0.00
> 8. Special Education Funding (FY 2027):
> NOTE: Block Grant Eligiblity Status = "Yes" means OPI records indicate you are qualified and will receive
> the funding listed. Block Grant Eligiblity Status = "No" means you have NOT yet qualified.
> Special Education Block Grant Eligibility Status Special Education Block Grant Rates Per Current ANB
> Instructional Block Grant Rate [IBG] Related Services Block Grant Rate [RSBG] Special Education Allowable Cost Payments
> * a. Instructional Block Grant Entitlement [IBG rate X Current Year ANB] * b. Related Services Block Grant Entitlement [RSBG rate X Current Year ANB] c. Reimbursement for Disproportionate Costs - See Page 2. * d. Total Special Education Allowable Cost Payment (District) [8a + 8b + 8c] Prorated Cooperative Cost Payments (Members of Cooperatives Only)
> * e. Related Services Block Grant Entitlement (Paid Directly to Coop) Required Local Match
> * f(i). District's Required Match for IBG [8a X 0.33] f(ii). District's Required Match for RSBG [8b X 0.33] * f(iii). District's RSBG Match to be Paid by District to Cooperative [8e X 0.33] * f(iv). Total Required Local Match to Avoid Reversions [8f(i) + 8f(ii) + 8f(iii)] Minimum Special Education Budget to Avoid Reversions
> * g. Minimum Special Education Budget to Avoid Reversions [8a + 8b + 8f(iv)] Yes
> 168.51
> 56.17
> 3.45795135
> 1,179.57
> N/A
> 0.00
> 1,179.57
> 393.19
> 389.26
> N/A
> 129.75
> 519.01
> 1,698.58
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 10:49:05 AM PRD rptPreliminaryBudgetDataSheet Page 1 of 27

**Fact:** 0003 Grant Elem, PDF page 2

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County:
> District:
> 01 Beaverhead
> 0003 Grant Elem
> Reimbursement For Disproportionate Costs
> EL HS K12
> a. FY 2025 Allowable Cost Expenditures
> Total K-12 Expenditures Prorated by FY 2025 ANB
> 828.86 0.00 0.00
> b. FY 2025 Amount to Avoid Reversion 1,601.00 0.00 0.00
> c. Reimbursement for Disproportionate Costs
> If (a-b) > 0 and a > (b * 3.45795135) then
> [a - (b * 3.45795135)] * 0.4
> 0.00 0.00 0.00
> 9. FY 2027 Budget Limits:
> * a. Required % of Special Ed Funding in Maximum [20-9-306(9), MCA] * b. BASE Budget 97,601.74
> c. Maximum Budget Limit 120,941.79
> d. Maximum Budget Limit Increase Amount 75%
> 912.22
> * e. Highest Budget Without A Vote (excluding tuition, excess reserves, flexible non-voted levy
> authority and other Over-BASE revenues) * f. Highest Budget With A Vote * g. Highest Voted Amount (9e-9d) 105,601.74
> 120,941.79
> 15,340.05
> 10. Prior Year Information for Budgeting:
> a. FY 2026 BASE Budget b. FY 2026 Maximum Budget c. FY 2026 Budget Limit ANB 6
> d. FY 2026 Adopted General Fund Budget e. Highest Levy Over-BASE Authorized or Imposed Between FY 2022 FY 2026 89,367.46
> 110,098.61
> 97,367.46
> 8,000.00
> 11. Debt Service Fund and County Retirement GTB:
> Elementary High School
> County
> a. Tax Year 2025 County Taxable Value 31,210,421 31,210,421
> b. FY 2026 County ANB 886 368
> c. County Retirement Mill Value per ANB 35.23 84.81
> d. County General Fund BASE GTBA Area 2,494,247.94 1,358,685.11
> 12.51 22.97
> e. County TV per General Fund BASE Area District
> h. District Debt Service Mill Value per ANB f. Tax Year 2025 District Taxable Value 1,681,541 N/A
> g. FY 2026 District Budget Limit ANB 6 N/A
> 280.26 N/A
> Statewide
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 10:49:05 AM PRD rptPreliminaryBudgetDataSheet Page 2 of 27

**Fact:** 0003 Grant Elem, PDF page 3

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> i. Statewide Retirement Mill Value per ANB 81.55 188.81
> j. Debt Service Assistance Mill Value per ANB 60.40 139.86
> k. Statewide General Fund BASE Value 44.97 80.37
> 12. Building Reserve Permissive Sub-Fund School Major Maintenance Aid Subsidy
> Elementary High School K-12
> a. b. District State Major Maintenance Aid (SMMA) Allowable
> Amount
> Calculated Amount of State School Major Maintenance Aid Per
> Dollar of Local Effort****
> 40,690.00
> 4.00
> **** State major maintenance aid per dollar of local effort calculated as per 20-9-525, MCA assumes full state funding for this program. Proration may
> apply due to limitations in state appropriation and/or available state revenue for funding.
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 10:49:05 AM PRD rptPreliminaryBudgetDataSheet Page 3 of 27

**Fact:** 0965 Billings Elem, PDF page 1114

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County: 56 Yellowstone
> District: 0965 Billings Elem
> NOTE: Information shown on the asterisked lines below (*) is subject to change if your district's certified ANB is changed; any
> changes will be reflected on the FY2027 final budget form. (+) This symbol indicates whether the current ANB or 3 year average
> ANB (whichever is greater) is used to determine budget funding. Information shown on the asterisked line below (**) means that if a
> District qualifies for the Teacher Incentive Program, payment is doubled.
> 1. Certified ANB FY 2027 3 Year Avg ANB
> *Budget Unit ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement
> E1 BILLINGS K-6 8,640 1,110,434.00 56,183,868.00 8,732 1,122,946.00 56,781,058.40 +
> E2 MA CHARTER 6-8 3 0.00 20,072.40 3 0.00 20,072.40 +
> M1 BILLINGS 7-8 2,664 431,605.00 21,918,020.00 2,639 425,350.00 21,713,832.50 +
> M2 MA CHARTER 6-8 8 0.00 68,522.00 8 0.00 68,522.00 +
> * Data For Achievement 284,777.64
> Threshold to Determine Disproportionate Costs 2.
> 3.
> 5.
> 7.
> * Direct State Aid 35,818,906.24
> ** Quality Educator 6,739,963.12
> 4. At Risk Student 533,492.89
> * Indian Education For All 297,411.66
> 6. American Indian Achievement Gap 410,112.00
> 8. Special Education Funding (FY 2027):
> NOTE: Block Grant Eligiblity Status = "Yes" means OPI records indicate you are qualified and will receive
> the funding listed. Block Grant Eligiblity Status = "No" means you have NOT yet qualified.
> Special Education Block Grant Eligibility Status Special Education Block Grant Rates Per Current ANB
> Instructional Block Grant Rate [IBG] Related Services Block Grant Rate [RSBG] Special Education Allowable Cost Payments
> * a. Instructional Block Grant Entitlement [IBG rate X Current Year ANB] * b. Related Services Block Grant Entitlement [RSBG rate X Current Year ANB] c. Reimbursement for Disproportionate Costs - See Page 2. * d. Total Special Education Allowable Cost Payment (District) [8a + 8b + 8c] Prorated Cooperative Cost Payments (Members of Cooperatives Only)
> * e. Related Services Block Grant Entitlement (Paid Directly to Coop) Required Local Match
> * f(i). District's Required Match for IBG [8a X 0.33] f(ii). District's Required Match for RSBG [8b X 0.33] * f(iii). District's RSBG Match to be Paid by District to Cooperative [8e X 0.33] * f(iv). Total Required Local Match to Avoid Reversions [8f(i) + 8f(ii) + 8f(iii)] Minimum Special Education Budget to Avoid Reversions
> * g. Minimum Special Education Budget to Avoid Reversions [8a + 8b + 8f(iv)] Montana Automated Education Financial and Information Reporting System
> 3/10/2026 3:24:41 PM PRD rptPreliminaryBudgetDataSheet Yes
> 168.51
> 56.17
> 3.45795135
> 1,906,690.65
> 635,563.55
> 1,311,420.86
> 3,853,675.06
> N/A
> 629,207.91
> 209,735.97
> N/A
> 838,943.88
> 3,381,198.08
> Page 1 of 54

**Fact:** 0965 Billings Elem, PDF page 1115

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County:
> District:
> 56 Yellowstone
> 0965 Billings Elem
> Reimbursement For Disproportionate Costs
> EL HS K12
> a. FY 2025 Allowable Cost Expenditures
> Total K-12 Expenditures Prorated by FY 2025 ANB
> 14,364,007.52 0.00 0.00
> b. FY 2025 Amount to Avoid Reversion 3,205,786.97 0.00 0.00
> c. Reimbursement for Disproportionate Costs
> If (a-b) > 0 and a > (b * 3.45795135) then
> [a - (b * 3.45795135)] * 0.4
> 1,311,420.86 0.00 0.00
> 9. FY 2027 Budget Limits:
> * a. Required % of Special Ed Funding in Maximum [20-9-306(9), MCA] 100%
> * b. BASE Budget 77,766,327.43
> c. Maximum Budget Limit 96,960,222.24
> d. Maximum Budget Limit Increase Amount 855,333.51
> * e. Highest Budget Without A Vote (excluding tuition, excess reserves, flexible non-voted levy
> authority and other Over-BASE revenues) * f. Highest Budget With A Vote * g. Highest Voted Amount (9e-9d) 94,493,298.94
> 96,960,222.24
> 2,466,923.30
> 10. Prior Year Information for Budgeting:
> a. FY 2026 BASE Budget b. FY 2026 Maximum Budget c. FY 2026 Budget Limit ANB d. FY 2026 Adopted General Fund Budget e. Highest Levy Over-BASE Authorized or Imposed Between FY 2022 FY 2026 75,579,681.02
> 94,195,746.54
> 11,445
> 92,306,652.53
> 16,726,971.51
> 11. Debt Service Fund and County Retirement GTB:
> Elementary High School
> County
> a. Tax Year 2025 County Taxable Value 420,942,495 420,942,495
> b. FY 2026 County ANB 17,166 7,438
> c. County Retirement Mill Value per ANB 24.52 56.59
> d. County General Fund BASE GTBA Area 44,173,889.77 23,092,886.22
> 9.53 18.23
> e. County TV per General Fund BASE Area District
> h. District Debt Service Mill Value per ANB f. Tax Year 2025 District Taxable Value 238,985,273 N/A
> g. FY 2026 District Budget Limit ANB 11,445 N/A
> 20.88 N/A
> Statewide
> Montana Automated Education Financial and Information Reporting System
> 3/10/2026 3:24:41 PM PRD rptPreliminaryBudgetDataSheet Page 2 of 54

**Fact:** 0965 Billings Elem, PDF page 1116

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> i. Statewide Retirement Mill Value per ANB 81.55 188.81
> j. Debt Service Assistance Mill Value per ANB 60.40 139.86
> k. Statewide General Fund BASE Value 44.97 80.37
> 12. Building Reserve Permissive Sub-Fund School Major Maintenance Aid Subsidy
> Elementary High School K-12
> a. b. District State Major Maintenance Aid (SMMA) Allowable
> Amount
> Calculated Amount of State School Major Maintenance Aid Per
> Dollar of Local Effort****
> 1,356,175.00
> 2.90
> **** State major maintenance aid per dollar of local effort calculated as per 20-9-525, MCA assumes full state funding for this program. Proration may
> apply due to limitations in state appropriation and/or available state revenue for funding.
> Montana Automated Education Financial and Information Reporting System
> 3/10/2026 3:24:41 PM PRD rptPreliminaryBudgetDataSheet Page 3 of 54

**Fact:** 0966 Billings H S, PDF page 1117

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County: 56 Yellowstone
> District: 0966 Billings H S
> NOTE: Information shown on the asterisked lines below (*) is subject to change if your district's certified ANB is changed; any
> changes will be reflected on the FY2027 final budget form. (+) This symbol indicates whether the current ANB or 3 year average
> ANB (whichever is greater) is used to determine budget funding. Information shown on the asterisked line below (**) means that if a
> District qualifies for the Teacher Incentive Program, payment is doubled.
> 1. Certified ANB FY 2027 3 Year Avg ANB
> *Budget Unit ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement
> H1 BILLINGS HS 9-12 5,395 1,445,109.00 44,223,462.50 5,473 1,463,877.00 44,860,527.50 +
> H2 MA CHARTER 9-12 11 0.00 94,209.50 11 0.00 94,209.50 +
> H3 ECS CHARTER 9-12 55 375,333.00 470,442.50 55 375,333.00 470,442.50 +
> H4 OS CHARTER 9-12 102 375,333.00 871,258.50 102 375,333.00 871,258.50 +
> * Data For Achievement 141,137.82
> Threshold to Determine Disproportionate Costs 2.
> 3.
> 5.
> 7.
> * Direct State Aid 21,684,408.51
> ** Quality Educator 3,236,103.31
> 4. At Risk Student 137,381.39
> * Indian Education For All 147,399.33
> 6. American Indian Achievement Gap 145,408.00
> 8. Special Education Funding (FY 2027):
> NOTE: Block Grant Eligiblity Status = "Yes" means OPI records indicate you are qualified and will receive
> the funding listed. Block Grant Eligiblity Status = "No" means you have NOT yet qualified.
> Special Education Block Grant Eligibility Status Special Education Block Grant Rates Per Current ANB
> Instructional Block Grant Rate [IBG] Related Services Block Grant Rate [RSBG] Special Education Allowable Cost Payments
> * a. Instructional Block Grant Entitlement [IBG rate X Current Year ANB] * b. Related Services Block Grant Entitlement [RSBG rate X Current Year ANB] c. Reimbursement for Disproportionate Costs - See Page 2. * d. Total Special Education Allowable Cost Payment (District) [8a + 8b + 8c] Prorated Cooperative Cost Payments (Members of Cooperatives Only)
> * e. Related Services Block Grant Entitlement (Paid Directly to Coop) Required Local Match
> * f(i). District's Required Match for IBG [8a X 0.33] f(ii). District's Required Match for RSBG [8b X 0.33] * f(iii). District's RSBG Match to be Paid by District to Cooperative [8e X 0.33] * f(iv). Total Required Local Match to Avoid Reversions [8f(i) + 8f(ii) + 8f(iii)] Minimum Special Education Budget to Avoid Reversions
> * g. Minimum Special Education Budget to Avoid Reversions [8a + 8b + 8f(iv)] Montana Automated Education Financial and Information Reporting System
> 3/10/2026 3:24:41 PM PRD rptPreliminaryBudgetDataSheet Yes
> 168.51
> 56.17
> 3.45795135
> 937,421.13
> 312,473.71
> 0.00
> 1,249,894.84
> N/A
> 309,348.97
> 103,116.32
> N/A
> 412,465.29
> 1,662,360.13
> Page 4 of 54

**Fact:** 0966 Billings H S, PDF page 1118

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County:
> District:
> 56 Yellowstone
> 0966 Billings H S
> Reimbursement For Disproportionate Costs
> EL HS K12
> a. FY 2025 Allowable Cost Expenditures
> Total K-12 Expenditures Prorated by FY 2025 ANB
> 0.00 4,376,283.67 0.00
> b. FY 2025 Amount to Avoid Reversion 0.00 1,573,319.81 0.00
> c. Reimbursement for Disproportionate Costs
> If (a-b) > 0 and a > (b * 3.45795135) then
> [a - (b * 3.45795135)] * 0.4
> 0.00 0.00 0.00
> 9. FY 2027 Budget Limits:
> * a. Required % of Special Ed Funding in Maximum [20-9-306(9), MCA] 100%
> * b. BASE Budget 44,366,067.43
> c. Maximum Budget Limit 55,306,082.51
> d. Maximum Budget Limit Increase Amount 487,881.98
> * e. Highest Budget Without A Vote (excluding tuition, excess reserves, flexible non-voted levy
> authority and other Over-BASE revenues) * f. Highest Budget With A Vote * g. Highest Voted Amount (9e-9d) 52,609,563.49
> 55,306,082.51
> 2,696,519.02
> 10. Prior Year Information for Budgeting:
> a. FY 2026 BASE Budget b. FY 2026 Maximum Budget c. FY 2026 Budget Limit ANB d. FY 2026 Adopted General Fund Budget e. Highest Levy Over-BASE Authorized or Imposed Between FY 2022 FY 2026 43,031,747.41
> 53,652,591.16
> 5,698
> 51,275,243.47
> 8,243,496.06
> 11. Debt Service Fund and County Retirement GTB:
> Elementary High School
> County
> a. Tax Year 2025 County Taxable Value 420,942,495 420,942,495
> b. FY 2026 County ANB 17,166 7,438
> c. County Retirement Mill Value per ANB 24.52 56.59
> d. County General Fund BASE GTBA Area 44,173,889.77 23,092,886.22
> 9.53 18.23
> e. County TV per General Fund BASE Area District
> h. District Debt Service Mill Value per ANB f. Tax Year 2025 District Taxable Value N/A 309,015,236
> g. FY 2026 District Budget Limit ANB N/A 5,698
> N/A 54.23
> Statewide
> Montana Automated Education Financial and Information Reporting System
> 3/10/2026 3:24:41 PM PRD rptPreliminaryBudgetDataSheet Page 5 of 54

**Fact:** 0966 Billings H S, PDF page 1119

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> i. Statewide Retirement Mill Value per ANB 81.55 188.81
> j. Debt Service Assistance Mill Value per ANB 60.40 139.86
> k. Statewide General Fund BASE Value 44.97 80.37
> 12. Building Reserve Permissive Sub-Fund School Major Maintenance Aid Subsidy
> Elementary High School K-12
> a. b. District State Major Maintenance Aid (SMMA) Allowable
> Amount
> Calculated Amount of State School Major Maintenance Aid Per
> Dollar of Local Effort****
> 695,270.00
> 1.87
> **** State major maintenance aid per dollar of local effort calculated as per 20-9-525, MCA assumes full state funding for this program. Proration may
> apply due to limitations in state appropriation and/or available state revenue for funding.
> Montana Automated Education Financial and Information Reporting System
> 3/10/2026 3:24:41 PM PRD rptPreliminaryBudgetDataSheet Page 6 of 54

**Fact:** 0400 Browning Elem, PDF page 430

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County: 18 Glacier
> District: 0400 Browning Elem
> NOTE: Information shown on the asterisked lines below (*) is subject to change if your district's certified ANB is changed; any
> changes will be reflected on the FY2027 final budget form. (+) This symbol indicates whether the current ANB or 3 year average
> ANB (whichever is greater) is used to determine budget funding. Information shown on the asterisked line below (**) means that if a
> District qualifies for the Teacher Incentive Program, payment is doubled.
> 1. Certified ANB FY 2027 3 Year Avg ANB
> *Budget Unit ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement
> E1 BROWNING K-6 1,044 159,522.00 6,876,712.80 1,049 159,522.00 6,909,168.80 +
> E2 BABB K-8 M1 BROWNING 7-8 23 62,554.00 153,842.40 21 62,554.00 140,469.00 +
> 258 125,110.00 2,193,709.50 265 125,110.00 2,252,765.00 +
> * Data For Achievement 33,401.70
> Threshold to Determine Disproportionate Costs 2.
> 3.
> 5.
> 7.
> * Direct State Aid 4,313,366.20
> ** Quality Educator 1,011,261.34
> 4. At Risk Student 148,907.20
> * Indian Education For All 34,883.55
> 6. American Indian Achievement Gap 302,848.00
> 8. Special Education Funding (FY 2027):
> NOTE: Block Grant Eligiblity Status = "Yes" means OPI records indicate you are qualified and will receive
> the funding listed. Block Grant Eligiblity Status = "No" means you have NOT yet qualified.
> Special Education Block Grant Eligibility Status Special Education Block Grant Rates Per Current ANB
> Instructional Block Grant Rate [IBG] Related Services Block Grant Rate [RSBG] Special Education Allowable Cost Payments
> * a. Instructional Block Grant Entitlement [IBG rate X Current Year ANB] * b. Related Services Block Grant Entitlement [RSBG rate X Current Year ANB] c. Reimbursement for Disproportionate Costs - See Page 2. * d. Total Special Education Allowable Cost Payment (District) [8a + 8b + 8c] Prorated Cooperative Cost Payments (Members of Cooperatives Only)
> * e. Related Services Block Grant Entitlement (Paid Directly to Coop) Required Local Match
> * f(i). District's Required Match for IBG [8a X 0.33] f(ii). District's Required Match for RSBG [8b X 0.33] * f(iii). District's RSBG Match to be Paid by District to Cooperative [8e X 0.33] * f(iv). Total Required Local Match to Avoid Reversions [8f(i) + 8f(ii) + 8f(iii)] Minimum Special Education Budget to Avoid Reversions
> * g. Minimum Special Education Budget to Avoid Reversions [8a + 8b + 8f(iv)] Yes
> 168.51
> 56.17
> 3.45795135
> 223,275.75
> 74,425.25
> 303,875.71
> 601,576.71
> N/A
> 73,681.00
> 24,560.33
> N/A
> 98,241.33
> 395,942.33
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 12:44:00 PM PRD rptPreliminaryBudgetDataSheet Page 1 of 18

**Fact:** 0400 Browning Elem, PDF page 431

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County:
> District:
> 18 Glacier
> 0400 Browning Elem
> Reimbursement For Disproportionate Costs
> EL HS K12
> a. FY 2025 Allowable Cost Expenditures
> Total K-12 Expenditures Prorated by FY 2025 ANB
> 2,076,464.49 0.00 0.00
> b. FY 2025 Amount to Avoid Reversion 380,796.34 0.00 0.00
> c. Reimbursement for Disproportionate Costs
> If (a-b) > 0 and a > (b * 3.45795135) then
> [a - (b * 3.45795135)] * 0.4
> 303,875.71 0.00 0.00
> 9. FY 2027 Budget Limits:
> * a. Required % of Special Ed Funding in Maximum [20-9-306(9), MCA] * b. BASE Budget 10,093,180.22
> c. Maximum Budget Limit 12,384,044.01
> d. Maximum Budget Limit Increase Amount 100%
> 0.00
> * e. Highest Budget Without A Vote (excluding tuition, excess reserves, flexible non-voted levy
> authority and other Over-BASE revenues) * f. Highest Budget With A Vote * g. Highest Voted Amount (9e-9d) 10,441,734.88
> 12,384,044.01
> 1,942,309.13
> 10. Prior Year Information for Budgeting:
> a. FY 2026 BASE Budget b. FY 2026 Maximum Budget c. FY 2026 Budget Limit ANB d. FY 2026 Adopted General Fund Budget e. Highest Levy Over-BASE Authorized or Imposed Between FY 2022 FY 2026 9,904,096.28
> 12,159,133.27
> 1,329
> 10,252,650.94
> 348,554.66
> 11. Debt Service Fund and County Retirement GTB:
> Elementary High School
> County
> a. Tax Year 2025 County Taxable Value 36,558,927 36,558,927
> b. FY 2026 County ANB 1,952 843
> c. County Retirement Mill Value per ANB 18.73 43.37
> d. County General Fund BASE GTBA Area 5,283,653.25 2,784,328.27
> 6.92 13.13
> e. County TV per General Fund BASE Area District
> h. District Debt Service Mill Value per ANB f. Tax Year 2025 District Taxable Value 9,673,384 N/A
> g. FY 2026 District Budget Limit ANB 1,329 N/A
> 7.28 N/A
> Statewide
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 12:44:00 PM PRD rptPreliminaryBudgetDataSheet Page 2 of 18

**Fact:** 0400 Browning Elem, PDF page 432

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> i. Statewide Retirement Mill Value per ANB 81.55 188.81
> j. Debt Service Assistance Mill Value per ANB 60.40 139.86
> k. Statewide General Fund BASE Value 44.97 80.37
> 12. Building Reserve Permissive Sub-Fund School Major Maintenance Aid Subsidy
> Elementary High School K-12
> a. b. District State Major Maintenance Aid (SMMA) Allowable
> Amount
> Calculated Amount of State School Major Maintenance Aid Per
> Dollar of Local Effort****
> 192,835.00
> 3.58
> **** State major maintenance aid per dollar of local effort calculated as per 20-9-525, MCA assumes full state funding for this program. Proration may
> apply due to limitations in state appropriation and/or available state revenue for funding.
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 12:44:00 PM PRD rptPreliminaryBudgetDataSheet Page 3 of 18

**Fact:** 0401 Browning H S, PDF page 433

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County: 18 Glacier
> District: 0401 Browning H S
> NOTE: Information shown on the asterisked lines below (*) is subject to change if your district's certified ANB is changed; any
> changes will be reflected on the FY2027 final budget form. (+) This symbol indicates whether the current ANB or 3 year average
> ANB (whichever is greater) is used to determine budget funding. Information shown on the asterisked line below (**) means that if a
> District qualifies for the Teacher Incentive Program, payment is doubled.
> 1. Certified ANB FY 2027 3 Year Avg ANB
> *Budget Unit ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement
> H1 BROWNING HS 9-12 703 375,333.00 5,899,224.50 + 651 375,333.00 5,471,329.50
> * Data For Achievement 17,589.06
> Threshold to Determine Disproportionate Costs 2.
> 3.
> 5.
> 7.
> * Direct State Aid 2,804,727.20
> ** Quality Educator 390,480.50
> 4. At Risk Student 57,435.62
> * Indian Education For All 18,369.39
> 6. American Indian Achievement Gap 170,752.00
> 8. Special Education Funding (FY 2027):
> NOTE: Block Grant Eligiblity Status = "Yes" means OPI records indicate you are qualified and will receive
> the funding listed. Block Grant Eligiblity Status = "No" means you have NOT yet qualified.
> Special Education Block Grant Eligibility Status Special Education Block Grant Rates Per Current ANB
> Instructional Block Grant Rate [IBG] Related Services Block Grant Rate [RSBG] Special Education Allowable Cost Payments
> * a. Instructional Block Grant Entitlement [IBG rate X Current Year ANB] * b. Related Services Block Grant Entitlement [RSBG rate X Current Year ANB] c. Reimbursement for Disproportionate Costs - See Page 2. * d. Total Special Education Allowable Cost Payment (District) [8a + 8b + 8c] Prorated Cooperative Cost Payments (Members of Cooperatives Only)
> * e. Related Services Block Grant Entitlement (Paid Directly to Coop) Required Local Match
> * f(i). District's Required Match for IBG [8a X 0.33] f(ii). District's Required Match for RSBG [8b X 0.33] * f(iii). District's RSBG Match to be Paid by District to Cooperative [8e X 0.33] * f(iv). Total Required Local Match to Avoid Reversions [8f(i) + 8f(ii) + 8f(iii)] Minimum Special Education Budget to Avoid Reversions
> * g. Minimum Special Education Budget to Avoid Reversions [8a + 8b + 8f(iv)] Yes
> 168.51
> 56.17
> 3.45795135
> 118,462.53
> 39,487.51
> 0.00
> 157,950.04
> N/A
> 39,092.63
> 13,030.88
> N/A
> 52,123.51
> 210,073.55
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 12:44:00 PM PRD rptPreliminaryBudgetDataSheet Page 4 of 18

**Fact:** 0401 Browning H S, PDF page 434

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County:
> District:
> 18 Glacier
> 0401 Browning H S
> Reimbursement For Disproportionate Costs
> EL HS K12
> a. FY 2025 Allowable Cost Expenditures
> Total K-12 Expenditures Prorated by FY 2025 ANB
> 0.00 475,414.14 0.00
> b. FY 2025 Amount to Avoid Reversion 0.00 172,653.96 0.00
> c. Reimbursement for Disproportionate Costs
> If (a-b) > 0 and a > (b * 3.45795135) then
> [a - (b * 3.45795135)] * 0.4
> 0.00 0.00 0.00
> 9. FY 2027 Budget Limits:
> * a. Required % of Special Ed Funding in Maximum [20-9-306(9), MCA] * b. BASE Budget 5,895,402.63
> c. Maximum Budget Limit 7,245,084.15
> d. Maximum Budget Limit Increase Amount 100%
> 0.00
> * e. Highest Budget Without A Vote (excluding tuition, excess reserves, flexible non-voted levy
> authority and other Over-BASE revenues) * f. Highest Budget With A Vote * g. Highest Voted Amount (9e-9d) 5,895,402.63
> 7,245,084.15
> 1,349,681.52
> 10. Prior Year Information for Budgeting:
> a. FY 2026 BASE Budget b. FY 2026 Maximum Budget c. FY 2026 Budget Limit ANB d. FY 2026 Adopted General Fund Budget e. Highest Levy Over-BASE Authorized or Imposed Between FY 2022 FY 2026 5,297,351.44
> 6,512,067.09
> 636
> 5,297,351.44
> 0.00
> 11. Debt Service Fund and County Retirement GTB:
> Elementary High School
> County
> a. Tax Year 2025 County Taxable Value 36,558,927 36,558,927
> b. FY 2026 County ANB 1,952 843
> c. County Retirement Mill Value per ANB 18.73 43.37
> d. County General Fund BASE GTBA Area 5,283,653.25 2,784,328.27
> 6.92 13.13
> e. County TV per General Fund BASE Area District
> h. District Debt Service Mill Value per ANB f. Tax Year 2025 District Taxable Value N/A 11,870,613
> g. FY 2026 District Budget Limit ANB N/A 636
> N/A 18.66
> Statewide
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 12:44:00 PM PRD rptPreliminaryBudgetDataSheet Page 5 of 18

**Fact:** 0401 Browning H S, PDF page 435

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> i. Statewide Retirement Mill Value per ANB 81.55 188.81
> j. Debt Service Assistance Mill Value per ANB 60.40 139.86
> k. Statewide General Fund BASE Value 44.97 80.37
> 12. Building Reserve Permissive Sub-Fund School Major Maintenance Aid Subsidy
> Elementary High School K-12
> a. b. District State Major Maintenance Aid (SMMA) Allowable
> Amount
> Calculated Amount of State School Major Maintenance Aid Per
> Dollar of Local Effort****
> 113,140.00
> 3.04
> **** State major maintenance aid per dollar of local effort calculated as per 20-9-525, MCA assumes full state funding for this program. Proration may
> apply due to limitations in state appropriation and/or available state revenue for funding.
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 12:44:00 PM PRD rptPreliminaryBudgetDataSheet Page 6 of 18

**Fact:** 0659 Malta K-12, PDF page 757

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County: 36 Phillips
> District: 0659 Malta K-12 Schools
> NOTE: Information shown on the asterisked lines below (*) is subject to change if your district's certified ANB is changed; any
> changes will be reflected on the FY2027 final budget form. (+) This symbol indicates whether the current ANB or 3 year average
> ANB (whichever is greater) is used to determine budget funding. Information shown on the asterisked line below (**) means that if a
> District qualifies for the Teacher Incentive Program, payment is doubled.
> 1. Certified ANB FY 2027 3 Year Avg ANB
> *Budget Unit ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement
> E1 MALTA K-6 275 65,682.00 1,832,490.00 278 65,682.00 1,852,397.40 +
> E3 LORING K-8 M1 MALTA 7-8 9 62,554.00 60,211.80 8 62,554.00 53,522.40 +
> 71 125,110.00 607,014.50 79 125,110.00 675,252.50 +
> H1 MALTA HS 9-12 150 375,333.00 1,279,462.50 + 136 375,333.00 1,160,522.00
> * Data For Achievement 12,885.30
> Threshold to Determine Disproportionate Costs 2.
> 3.
> 5.
> 7.
> * Direct State Aid 1,980,780.20
> ** Quality Educator 360,380.00
> 4. At Risk Student 19,981.08
> * Indian Education For All 13,456.95
> 6. American Indian Achievement Gap 23,040.00
> 8. Special Education Funding (FY 2027):
> NOTE: Block Grant Eligiblity Status = "Yes" means OPI records indicate you are qualified and will receive
> the funding listed. Block Grant Eligiblity Status = "No" means you have NOT yet qualified.
> Special Education Block Grant Eligibility Status Special Education Block Grant Rates Per Current ANB
> Instructional Block Grant Rate [IBG] Related Services Block Grant Rate [RSBG] Special Education Allowable Cost Payments
> * a. Instructional Block Grant Entitlement [IBG rate X Current Year ANB] * b. Related Services Block Grant Entitlement [RSBG rate X Current Year ANB] c. Reimbursement for Disproportionate Costs - See Page 2. * d. Total Special Education Allowable Cost Payment (District) [8a + 8b + 8c] Prorated Cooperative Cost Payments (Members of Cooperatives Only)
> * e. Related Services Block Grant Entitlement (Paid Directly to Coop) Required Local Match
> * f(i). District's Required Match for IBG [8a X 0.33] f(ii). District's Required Match for RSBG [8b X 0.33] * f(iii). District's RSBG Match to be Paid by District to Cooperative [8e X 0.33] * f(iv). Total Required Local Match to Avoid Reversions [8f(i) + 8f(ii) + 8f(iii)] Minimum Special Education Budget to Avoid Reversions
> * g. Minimum Special Education Budget to Avoid Reversions [8a + 8b + 8f(iv)] Montana Automated Education Financial and Information Reporting System
> 3/9/2026 11:13:55 AM PRD rptPreliminaryBudgetDataSheet Yes
> 168.51
> 56.17
> 3.45795135
> 85,097.55
> 28,365.85
> 0.00
> 113,463.40
> N/A
> 28,082.20
> 9,360.73
> N/A
> 37,442.93
> 150,906.33
> Page 7 of 15

**Fact:** 0659 Malta K-12, PDF page 758

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County:
> District:
> 36 Phillips
> 0659 Malta K-12 Schools
> Reimbursement For Disproportionate Costs
> EL HS K12
> a. FY 2025 Allowable Cost Expenditures
> Total K-12 Expenditures Prorated by FY 2025 ANB
> 289,792.20 96,597.40 386,389.60
> b. FY 2025 Amount to Avoid Reversion 103,085.40 34,925.10 138,010.50
> c. Reimbursement for Disproportionate Costs
> If (a-b) > 0 and a > (b * 3.45795135) then
> [a - (b * 3.45795135)] * 0.4
> 0.00 0.00 0.00
> 9. FY 2027 Budget Limits:
> * a. Required % of Special Ed Funding in Maximum [20-9-306(9), MCA] * b. BASE Budget 4,180,043.13
> c. Maximum Budget Limit 5,145,983.93
> d. Maximum Budget Limit Increase Amount 100%
> 0.00
> * e. Highest Budget Without A Vote (excluding tuition, excess reserves, flexible non-voted levy
> authority and other Over-BASE revenues) * f. Highest Budget With A Vote * g. Highest Voted Amount (9e-9d) 5,104,706.04
> 5,145,983.93
> 41,277.89
> 10. Prior Year Information for Budgeting:
> a. FY 2026 BASE Budget b. FY 2026 Maximum Budget c. FY 2026 Budget Limit ANB d. FY 2026 Adopted General Fund Budget e. Highest Levy Over-BASE Authorized or Imposed Between FY 2022 FY 2026 3,994,763.94
> 4,919,426.85
> 509
> 4,919,426.85
> 924,662.91
> 11. Debt Service Fund and County Retirement GTB:
> Elementary High School
> County
> a. Tax Year 2025 County Taxable Value 14,456,321 14,456,321
> b. FY 2026 County ANB 505 192
> c. County Retirement Mill Value per ANB 28.63 75.29
> d. County General Fund BASE GTBA Area 1,543,893.73 1,092,755.14
> 9.36 13.23
> e. County TV per General Fund BASE Area District
> h. District Debt Service Mill Value per ANB f. Tax Year 2025 District Taxable Value 7,074,802 7,074,802
> g. FY 2026 District Budget Limit ANB 374 135
> 18.92 52.41
> Statewide
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 11:13:55 AM PRD rptPreliminaryBudgetDataSheet Page 8 of 15

**Fact:** 0659 Malta K-12, PDF page 759

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> i. Statewide Retirement Mill Value per ANB 81.55 188.81
> j. Debt Service Assistance Mill Value per ANB 60.40 139.86
> k. Statewide General Fund BASE Value 44.97 80.37
> 12. Building Reserve Permissive Sub-Fund School Major Maintenance Aid Subsidy
> Elementary High School K-12
> a. b. District State Major Maintenance Aid (SMMA) Allowable
> Amount
> Calculated Amount of State School Major Maintenance Aid Per
> Dollar of Local Effort****
> 138,535.00
> 4.00
> **** State major maintenance aid per dollar of local effort calculated as per 20-9-525, MCA assumes full state funding for this program. Proration may
> apply due to limitations in state appropriation and/or available state revenue for funding.
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 11:13:55 AM PRD rptPreliminaryBudgetDataSheet Page 9 of 15

**Fact:** 0546 Ennis K-12, PDF page 643

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County: 28 Madison
> District: 0546 Ennis K-12 Schools
> NOTE: Information shown on the asterisked lines below (*) is subject to change if your district's certified ANB is changed; any
> changes will be reflected on the FY2027 final budget form. (+) This symbol indicates whether the current ANB or 3 year average
> ANB (whichever is greater) is used to determine budget funding. Information shown on the asterisked line below (**) means that if a
> District qualifies for the Teacher Incentive Program, payment is doubled.
> 1. Certified ANB FY 2027 3 Year Avg ANB
> *Budget Unit ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement ANB
> *Basic
> Entitlement
> *Per ANB
> Entitlement
> E1 ENNIS K-6 M1 ENNIS 7-8 246 62,554.00 1,639,959.00 + 247 62,554.00 1,646,600.80
> 85 125,110.00 726,410.00 + 78 125,110.00 666,724.50
> H1 ENNIS HS 9-12 134 375,333.00 1,143,522.50 + 132 375,333.00 1,126,521.00
> * Data For Achievement 11,634.30
> Threshold to Determine Disproportionate Costs 2.
> 3.
> 5.
> 7.
> * Direct State Aid 1,820,581.16
> ** Quality Educator 322,666.72
> 4. At Risk Student 5,707.67
> * Indian Education For All 12,150.45
> 6. American Indian Achievement Gap 2,560.00
> 8. Special Education Funding (FY 2027):
> NOTE: Block Grant Eligiblity Status = "Yes" means OPI records indicate you are qualified and will receive
> the funding listed. Block Grant Eligiblity Status = "No" means you have NOT yet qualified.
> Special Education Block Grant Eligibility Status Special Education Block Grant Rates Per Current ANB
> Instructional Block Grant Rate [IBG] Related Services Block Grant Rate [RSBG] Special Education Allowable Cost Payments
> * a. Instructional Block Grant Entitlement [IBG rate X Current Year ANB] * b. Related Services Block Grant Entitlement [RSBG rate X Current Year ANB] c. Reimbursement for Disproportionate Costs - See Page 2. * d. Total Special Education Allowable Cost Payment (District) [8a + 8b + 8c] Prorated Cooperative Cost Payments (Members of Cooperatives Only)
> * e. Related Services Block Grant Entitlement (Paid Directly to Coop) Required Local Match
> * f(i). District's Required Match for IBG [8a X 0.33] f(ii). District's Required Match for RSBG [8b X 0.33] * f(iii). District's RSBG Match to be Paid by District to Cooperative [8e X 0.33] * f(iv). Total Required Local Match to Avoid Reversions [8f(i) + 8f(ii) + 8f(iii)] Minimum Special Education Budget to Avoid Reversions
> * g. Minimum Special Education Budget to Avoid Reversions [8a + 8b + 8f(iv)] Yes
> 168.51
> 56.17
> 3.45795135
> 78,357.15
> N/A
> 0.00
> 78,357.15
> 26,119.05
> 25,857.86
> N/A
> 8,619.29
> 34,477.15
> 112,834.30
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 1:33:53 PM PRD rptPreliminaryBudgetDataSheet Page 16 of 18

**Fact:** 0546 Ennis K-12, PDF page 644

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> County:
> District:
> 28 Madison
> 0546 Ennis K-12 Schools
> Reimbursement For Disproportionate Costs
> EL HS K12
> a. FY 2025 Allowable Cost Expenditures
> Total K-12 Expenditures Prorated by FY 2025 ANB
> 251,675.01 97,873.61 349,548.62
> b. FY 2025 Amount to Avoid Reversion 72,959.79 28,360.54 101,320.33
> c. Reimbursement for Disproportionate Costs
> If (a-b) > 0 and a > (b * 3.45795135) then
> [a - (b * 3.45795135)] * 0.4
> 0.00 0.00 0.00
> 9. FY 2027 Budget Limits:
> * a. Required % of Special Ed Funding in Maximum [20-9-306(9), MCA] 100%
> * b. BASE Budget 3,733,177.57
> c. Maximum Budget Limit 4,771,345.38
> d. Maximum Budget Limit Increase Amount 160,904.39
> * e. Highest Budget Without A Vote (excluding tuition, excess reserves, flexible non-voted levy
> authority and other Over-BASE revenues) * f. Highest Budget With A Vote * g. Highest Voted Amount (9e-9d) 4,577,943.40
> 4,771,345.38
> 193,401.98
> 10. Prior Year Information for Budgeting:
> a. FY 2026 BASE Budget b. FY 2026 Maximum Budget c. FY 2026 Budget Limit ANB d. FY 2026 Adopted General Fund Budget e. Highest Levy Over-BASE Authorized or Imposed Between FY 2022 FY 2026 3,620,140.21
> 4,593,048.84
> 462
> 4,464,906.04
> 844,765.83
> 11. Debt Service Fund and County Retirement GTB:
> Elementary High School
> County
> a. Tax Year 2025 County Taxable Value 639,465,933 639,465,933
> b. FY 2026 County ANB 780 292
> c. County Retirement Mill Value per ANB 819.83 2,189.95
> d. County General Fund BASE GTBA Area 2,263,683.59 1,403,722.75
> 282.49 455.55
> e. County TV per General Fund BASE Area District
> h. District Debt Service Mill Value per ANB f. Tax Year 2025 District Taxable Value 618,023,218 618,023,218
> g. FY 2026 District Budget Limit ANB 324 138
> 1,907.48 4,478.43
> Statewide
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 1:33:53 PM PRD rptPreliminaryBudgetDataSheet Page 17 of 18

**Fact:** 0546 Ennis K-12, PDF page 645

> PRELIMINARY BUDGET DATA SHEET
> FY 2027
> i. Statewide Retirement Mill Value per ANB 81.55 188.81
> j. Debt Service Assistance Mill Value per ANB 60.40 139.86
> k. Statewide General Fund BASE Value 44.97 80.37
> 12. Building Reserve Permissive Sub-Fund School Major Maintenance Aid Subsidy
> Elementary High School K-12
> a. b. District State Major Maintenance Aid (SMMA) Allowable
> Amount
> Calculated Amount of State School Major Maintenance Aid Per
> Dollar of Local Effort****
> 133,130.00
> 0.18
> **** State major maintenance aid per dollar of local effort calculated as per 20-9-525, MCA assumes full state funding for this program. Proration may
> apply due to limitations in state appropriation and/or available state revenue for funding.
> Montana Automated Education Financial and Information Reporting System
> 3/9/2026 1:33:53 PM PRD rptPreliminaryBudgetDataSheet Page 18 of 18

### A62. OPI, Understanding Montana School Finance, FY 2026: 2023 charter act

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: December 2025
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/00.School%20Finance%20Home%20Page/School%20Finance%20Information/Understanding%20Montana%20School%20Finance%20FY2026.pdf
- Accessed: 2026-12-27
- Pinpoint: page 30
- File: Understanding_Montana_School_Finance_FY2026.txt

**Fact:** H.B. 549 is the public charter schools act

>  HB 549 establishes the public charter schools act, authorizing establishment of public charter schools.

## Not found

- A published statement of the FY 2027 preliminary multiplier (280%) or of how the final 2.99 divides between H.B. 156 section 25 and 20-9-365. Opened: OPI School-Finance, School-Finance-Budgets, School-Finance-Payments, School-Finance-County, OPI-Financial-Data-Files and STARS-Information pages; FY 2027 Budget Instructions; FY 2027 general fund worksheets; FY 2027 preliminary data sheets; the county GTB subsidy sheet; county forms presentation; FY 2026 equalization reports.
- A December 2026 forecast under 20-9-336(3) (would affect FY 2028): none seen on the OPI pages above.
- A FY 2027 county equalization report (latest posted is FY 2026).
- A separate list of entities meeting the teacher pay goal other than the quality educator entitlement report (A47).
- A statewide FY 2027 total of BASE aid as one figure. Use the component rows in A57 and A58 and the entitlement reports; appropriations are in H.B. 2 (not quoted here).
- A final (not preliminary) set of FY 2027 budget data sheets.
- Not fetched: 20-1-101 (definition of at-risk student), 20-7-451 to 457 (cooperatives), 20-9-166 (significant enrollment increase), 20-9-638, 20-9-806/805.
- No site refused a request. The OPI budget instructions address first returned 404 because of an HTML-encoded ampersand in my request; the corrected address from the same page returned 200.

---

# Montana, part B: revenue, property tax, reform legislation, other funds, school choice, study commission

Gathered 2026-12-27. MCA = Montana Code Annotated; LFD = Legislative Fiscal Division; OPI = Office of Public Instruction; DOR = Department of Revenue; SFIC = School Funding Interim Commission; BPE = Board of Public Education.
Quotes from PDFs keep the extraction's run-together words. Acts' PDF text runs struck and new words together, so current law is quoted from the MCA 2025.

## 1. Revenue shares


### B1. Revenues and Expenditures for Public Elementary and Secondary Education: FY 24 (NCES 2026-008), tables 1, 2, 4, 5

- Type: agency document
- Issuing body: National Center for Education Statistics
- Date: May 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-27
- Pinpoint: tables 1, 2, 4 and 5; table 1 is in thousands of dollars
- File: b-nces-fy24.txt

**Fact:** Table 1 column order and Montana row (total, local, state, federal revenue; then expenditures), in thousands. (PDF page 11; b-nces-fy24.txt)

> Montana 2,509,989 1,068,142 989,494 452,353 2,399,212 2,120,269 213,698 65,244

**Fact:** Table 1 United States row, revenue by source (thousands). (PDF page 11; b-nces-fy24.txt)

> $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060

**Fact:** Table 2, Montana revenue per pupil row (FY22, FY23, percent change, FY24, percent change). The extraction separates row labels from numbers; the row was matched by arithmetic (2,509,989 thousand / 149,291 pupils = 16,813). (PDF page 13; b-nces-fy24.txt)

> 17,267 16,604 -3.8 16,813 1.3

**Fact:** Table 2, United States revenue per pupil. (PDF page 13; b-nces-fy24.txt)

> $20,273 $20,548 4 1.4 $21,065 4 2.5

**Fact:** Table 4, Montana row: fall membership 149,291 and current expenditure per pupil $14,202 (then by function). (PDF page 17; b-nces-fy24.txt)

> Montana 149,291 14,202 8,162 5,353 942 443 491 801 1,467 714 496 666 21

**Fact:** Table 4, United States: membership 49,286,224 and current expenditure per pupil. (PDF page 17; b-nces-fy24.txt)

> United States6 49,286,224 $17,644

**Fact:** Table 5, Montana current expenditure per pupil, three years in constant dollars with percent changes. (PDF page 19; b-nces-fy24.txt)

> Montana 14,865 14,258 -4.1 14,202 -0.4

Researcher arithmetic (not source text). Montana FY 2024: total $2,509,989,000; local $1,068,142,000 (42.6%); state $989,494,000 (39.4%); federal $452,353,000 (18.0%); the three sum to the total. United States: total $1,038,226,203,000; local 42.5%, state 45.8%, federal 11.7%. Per pupil by source (divided by 149,291): local about $7,155, state about $6,628, federal about $3,030; US (divided by 49,286,224): local about $8,954, state about $9,651, federal about $2,460. Check column definitions against the table headers before publishing; research/kansas/sources.md and research/ohio/sources.md use the same report.

### B2. Montana School Finance Profile 2022-23 (Shanker Institute / School Finance Indicators Database)

- Type: secondary
- Issuing body: Albert Shanker Institute and Rutgers (School Finance Indicators Database)
- Date: published 2026; data year 2022-23
- URL: https://schoolfinancedata.org/sites/default/files/data/profiles26_mt.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1
- File: b-shanker-mt.txt

**Fact:** Data year. (PDF page 1; b-shanker-mt.txt)

> 2022-23 SCHOOL YEAR

**Fact:** State share and enrollment (Montana, then US average). A different year and measure from NCES FY 2024 above. (PDF page 1; b-shanker-mt.txt)

> Percent revenue from state sources 40.1 44.7 Total enrollment (U.S. rank) 150,733 (43)

The link opens (HTTP 200). Use it as the facts-box profile link only.

## 2. The 95 mills

### B3. MCA 20-9-331, basic county tax for elementary equalization

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0310/0200-0090-0030-0310.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-331
- File: b-mca-20-9-331.txt

**Fact:** 33 mills, county levy, elementary.

> (1) The county commissioners of each county shall levy an annual basic county tax of 33 mills on the dollar of the taxable value of all taxable property within the county, except for property subject to a tax or fee under 61-3-321(2) or (3), 61-3-529, 61-3-537, 61-3-562, 61-3-570, and 67-3-204, for the purposes of elementary equalization and state BASE funding program support.

**Fact:** Session-law history, last three.

> amd. Sec. 2, Ch. 772, L. 2023; amd. Sec. 3, Ch. 94, L. 2025; amd. Sec. 3, Ch. 658, L. 2025.

### B4. MCA 20-9-333, basic county tax for high school equalization

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0330/0200-0090-0030-0330.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-333
- File: b-mca-20-9-333.txt

**Fact:** 22 mills, county levy, high school.

> (1) The county commissioners of each county shall levy an annual basic county tax of 22 mills on the dollar of the taxable value of all taxable property within the county, except for property subject to a tax or fee under 61-3-321(2) or (3), 61-3-529, 61-3-537, 61-3-562, 61-3-570, and 67-3-204, for the purposes of high school equalization and state BASE funding program support.

### B5. MCA 20-9-360, state equalization aid levy

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0600/0200-0090-0030-0600.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-360
- File: b-mca-20-9-360.txt

**Fact:** 40 mills statewide, deposited to the school equalization and property tax reduction (SEPTR) account.

> 20-9-360. State equalization aid levy. There is a levy of 40 mills imposed by the county commissioners of each county on all taxable property within the state, except property for which a tax or fee is required under 61-3-321(2) or (3), 61-3-529, 61-3-537, 61-3-562, 61-3-570, and 67-3-204. Proceeds of the levy must be remitted to the department of revenue, as provided in 15-1-504, and must be deposited to the credit of the school equalization and property tax reduction account established in 20-9-336 for state equalization aid to the public schools of Montana.

### B6. MCA 20-9-336, school equalization and property tax reduction account

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0360/0200-0090-0030-0360.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-336
- File: b-mca-20-9-336.txt

**Fact:** The account is the second source of state equalization aid; excess balance goes to the guarantee account.

> (1) There is a school equalization and property tax reduction account in the state special revenue fund. Contingent on appropriation by the legislature, money in the account is for distribution to school districts as the second source of funding for state equalization aid as provided in 20-9-343. At fiscal yearend, any fund balance in the account exceeding what was appropriated must be transferred to the guarantee account established in 20-9-622.

**Fact:** From fiscal year 2027: December forecast, decrease trigger and growth uses.

> (3) (a) Beginning in fiscal year 2027, each December the superintendent of public instruction shall forecast the amount of revenue the account will receive in that fiscal year by dividing the sum of the taxable value of all property in the state reported by the department of revenue pursuant to 20-9-369 by 1,000 to determine a statewide value mill and then multiplying that amount by the total number of mills specified in 20-9-331, 20-9-333, and 20-9-360. (b) If the forecasted amount in subsection (3)(a) differs from the amount determined through the same calculation in the prior fiscal year and is less by an amount greater than $2 million, then the superintendent shall: (i) decrease the multiplier used to calculate the statewide guaranteed tax base ratio for the countywide levy for BASE funding support under 20-9-366 to the nearest whole number determined by the superintendent to result in a decrease in the amount of guaranteed tax base aid distributed to eligible counties equal to 85% of the decrease in the calculated amount between the 2 years; and (ii) decrease the multiplier used to calculate the statewide elementary and high school mill value per ANB for school retirement guaranteed tax base purposes under 20-9-366 to the nearest whole number determined by the superintendent to result in a decrease in the amount of retirement guaranteed tax base aid distributed to eligible counties equal to 15% of the decrease in the calculated amount between the 2 years. (c) If the forecasted amount in subsection (3)(a) is greater than the amount determined through the same calculation in the prior fiscal year, the superintendent, using an amount equal to 50% of the forecasted revenue growth up to revenue growth of 105% of the prior fiscal year revenue plus all forecasted revenue growth above 105% of the prior fiscal year revenue, shall: (i) first increase the multiplier used to calculate statewide mill value per elementary and high school ANB for retirement purposes under 20-9-366, not to exceed 305%, to the nearest whole number determined by the superintendent to result in an increase in the amount of guaranteed tax base aid distributed to eligible counties as close as mathematically possible to the excess amount determined in subsection (3)(c); and (ii) if there is an excess amount remaining after the 305% cap is hit under subsection (3)(c)(i), then: (A) the superintendent shall increase the percentages of the basic and per-ANB entitlements in 20-9-306 (3)(a) by whole numbers not to exceed 45.3% and 90% respectively, then the multiplier used to calculate the statewide elementary and high school guaranteed tax base ratios used for guaranteed tax base funding for the countywide levy for BASE funding support under 20-9-366 by whole numbers in a manner determined by the superintendent to result in an increase in the amount of guaranteed tax base aid distributed to eligible counties as close as mathematically possible to the excess amount remaining without an increase in the amount of countywide BASE funding levies on a statewide basis; and (B) in making the calculations under subsection (3)(c)(ii)(A) and in calculating the guaranteed tax base aid ratios under 20-9-366 for the ensuing school fiscal year, the superintendent shall utilize a GTBA budget area for the prior year based on the adjusted percentages of the basic and per-ANB entitlements.

**Fact:** Timing and persistence of adjustments; enacted by Ch. 772 L. 2023, amended by Ch. 424 and Ch. 658 L. 2025.

> (4) (a) The adjustments to the multipliers and percentages under subsection (3) are applicable to state equalization aid distributions in the fiscal year following the adjustment. (b) Adjustments to the multipliers and percentages made under subsection (3) remain in effect in subsequent years unless further changed under 20-9-366 or subsection (3) of this section or as otherwise provided by law. History: En. Sec. 1, Ch. 772, L. 2023; amd. Sec. 28, Ch. 424, L. 2025; amd. Sec. 5, Ch. 658, L. 2025.

### B7. MCA 15-10-420, procedure for calculating levy

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0150/chapter_0100/part_0040/section_0200/0150-0100-0040-0200.html
- Accessed: 2026-12-27
- Pinpoint: section 15-10-420
- File: b-mca-15-10-420.txt

**Fact:** Current general mill cap, including the 4% limit on inflation (later 2025 acts amended the text that H.B. 483 enacted).

> (1) (a) Subject to the provisions of 15-10-425(2)(b) and this section, a governmental entity that is authorized to impose mills may impose a mill levy sufficient to generate the amount of property taxes actually assessed in the prior year plus the average rate of inflation for the prior 3 years, not to exceed 4%.

**Fact:** School equalization mills and school district levies are now outside the cap.

> (5) This section does not apply to: (a) mills imposed under 15-10-109, 20-9-331, 20-9-333, 20-9-360, or 20-25-439; (b) school district levies established in Title 20 or any other title of the Montana Code Annotated; or

**Fact:** History: six 2025 acts.

> amd. Sec. 1, Ch. 95, L. 2025; amd. Sec. 2, Ch. 554, L. 2025; amd. Sec. 1, Ch. 636, L. 2025; amd. Sec. 1, Ch. 658, L. 2025; amd. Sec. 7, Ch. 775, L. 2025.

### B8. Bill service, 2025 session: chapter numbers

- Type: agency document
- Issuing body: Montana Legislative Services (bill service)
- Date: pulled 2026-12-27
- URL: https://bearbeta.legmt.gov/bills/v1/bills/filter (POST; public bill pages at https://bills.legmt.gov/)
- Accessed: 2026-12-27
- Pinpoint: session 20251
- File: b-bills-chapters.txt

**Fact:** Chapter number, HB 2 | Chapter 776.

> HB 2 | Chapter 776

**Fact:** Chapter number, HB 15 | Chapter 38 | Implement K-12 Inflation.

> HB 15 | Chapter 38 | Implement K-12 Inflation

**Fact:** Chapter number, HB 153 | Chapter 641.

> HB 153 | Chapter 641

**Fact:** Chapter number, HB 156 | Chapter 424 | Revise education funding laws by replacing school district BASE levies with countywide BASE levies.

> HB 156 | Chapter 424 | Revise education funding laws by replacing school district BASE levies with countywide BASE levies

**Fact:** Chapter number, HB 231 | Chapter 674.

> HB 231 | Chapter 674

**Fact:** Chapter number, HB 252 | Chapter 482 | Create the student and teacher advancement for results and success act (STARS).

> HB 252 | Chapter 482 | Create the student and teacher advancement for results and success act (STARS)

**Fact:** Chapter number, HB 483 | Chapter 658 | Revise laws to reduce property taxes while preserving the current 95 school equalization mills.

> HB 483 | Chapter 658 | Revise laws to reduce property taxes while preserving the current 95 school equalization mills

**Fact:** Chapter number, HB 515 | Chapter 687.

> HB 515 | Chapter 687

**Fact:** Chapter number, SB 542 | Chapter 767 | Generally revise property tax laws.

> SB 542 | Chapter 767 | Generally revise property tax laws

**Fact:** Chapter number, SB 181 | Chapter 557.

> SB 181 | Chapter 557

### B9. Chapter 658, Laws of 2025 (H.B. 483), enrolled

- Type: public act
- Issuing body: 69th Montana Legislature
- Date: 2025 session; effective on passage and approval
- URL: https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0658.pdf
- Accessed: 2026-12-27
- Pinpoint: title; sections 23-25
- File: b-ch0658-2025.txt

**Fact:** Title: purposes, including fixing the equalization mills and removing school levies from 15-10-420. (PDF page 1; b-ch0658-2025.txt)

> AN ACT GENERALLY REVISING SCHOOL FUNDING LAWS RELATED TO PROPERTY TAXES; REQUIRING THE OFFICE OF PUBLIC INSTRUCTION AND THE DEPARTMENT OF REVENUE TO COLLABORATE AND MITIGATE THE IMPACTS OF REAPPRAISAL ON SCHOOL PROPERTY TAXES; PROVIDING THAT THE STATE AND COUNTY SCHOOL EQUALIZATION MILLS AND VOCATIONAL- TECHNICAL EDUCATION MILLS ARE FIXED AMOUNTS; PROVIDING THAT SCHOOL LEVIES ARE NOT SUBJECT TO SECTION 15-10-420, MCA; REVISING THE PROPERTY TAX RELIEF MECHANISMS WITHIN THE SCHOOL EQUALIZATION AND PROPERTY TAX REDUCTION ACCOUNT; CONTINGENT ON PROPERTY TAX LEGISLATION ENACTED, INCREASING GUARANTEED TAX BASE MULTIPLIERS FOR FISCAL YEAR 2026 TO PROTECT PROPERTY TAXPAYERS; CONTINGENT ON PROPERTY TAX LEGISLATION ENACTED, LOWERING PROPERTY TAXES BY INCREASING THE ON-SCHEDULE REIMBURSEMENT RATES FOR SCHOOL TRANSPORTATION; REVISING THE STATE-COUNTY SHARE OF ON-SCHEDULE REIMBURSEMENTS FOR SCHOOL TRANSPORTATION; REVISING DEFINITIONS; AMENDING SECTIONS 15-10-420,

**Fact:** Contingent termination: sections 8 and 9 (GTB sections) end June 30, 2026 if H.B. 156 also passed (it did, Ch. 424). (PDF page 32; b-ch0658-2025.txt)

> Section 23. Coordination instruction. If both House Bill No. 156 and [this act] are passed and approved, then: (1) [sections 8 and 9 of this act], amending 20-9-367 and 20-9-368, terminate June 30, 2026; and (2) effective July 1, 2026, [section 19(2) of this act] must be replaced with:

**Fact:** Effective date. (PDF page 32; b-ch0658-2025.txt)

> [This act] is effective on passage and approval.

**Fact:** Applicability (the extraction splits the sentence). (PDF page 32; b-ch0658-2025.txt)

> [This act] applies to school district budgeting and funding distributions for

**Fact:** Applicability, second fragment. (PDF page 32; b-ch0658-2025.txt)

> school fiscal years beginning on or after July 1, 2025.

### B10. Governor Gianforte on the Supreme Court’s 95 public school mills ruling

- Type: agency document
- Issuing body: Montana Governor’s Office
- Date: November 22, 2023
- URL: https://news.mt.gov/Governors-Office/Governor_Gianforte_on_Supreme_Courts_95_Public_School_Mills_Ruling
- Accessed: 2026-12-27
- Pinpoint: statement
- File: b-gov-95ruling.txt

**Fact:** The administration’s position after the ruling.

> “I appreciate the Montana Supreme Court bringing clarity to the law around the 95 public school mills which the state collects and returns in full to school districts. Today’s decision reaffirms what has guided us: we have an obligation, both constitutional and moral, to ensure each Montana child has access to a quality education, and we won’t defund our public schools.

### B11. Property Tax Modernization Study, final report to the 69th Legislature

- Type: agency document
- Issuing body: Montana Revenue Interim Committee (Legislative Services)
- Date: August 2024
- URL: https://archive.legmt.gov/content/Committees/Interim/2023-2024/Revenue/Materials/prop-tax-final-report-FINAL.pdf
- Accessed: 2026-12-27
- Pinpoint: section "Court rules equalization mills calculation allows carryforward"
- File: b-ric-proptax-2024.txt

**Fact:** The 2023 dispute: 49 counties levied 77.9 mills; DOR used carried-forward mills to reach 95; the Supreme Court upheld DOR (2023 MT 225). (PDF page 17; b-ric-proptax-2024.txt)

> In the fall of 2023, 49 Montana counties issued tax bills that levied 77.9 mills for school equalization. The counties argued the DOR incorrectly calculated the school equalization mills under section 15-10-420(8), MCA. Section 15-10-420(1)(b), MCA, allows a governmental entity that does not impose the maximum number of authorized mills to carry forward the authority to a subsequent year. The DOR calculation resulted in 77.9 mills but used mills carried forward from prior years to reach the statutory maximum of 95 mills. The counties levying 77.9 mills asserted that the carryforward provisions do not apply to the calculation of the school equalization mills. In Montana Association of Counties v. State of Montana, 2023 MT 225, the Montana Supreme Court ruled the carryforward provisions of section 15-10-420, MCA, do apply to the school equalization levies because of the use of the term “governmental entity.” The Supreme Court also deferred to the agency’s statutory interpretation because it had not been challenged and calculations in multiple prior years resulted in banked mills.

**Fact:** The committee declined to request a bill fixing the mills at 95 (H.B. 483 did so in 2025). (PDF page 17; b-ric-proptax-2024.txt)

> The committee reviewed but did not request draft legislation to set the school equalization mills at 95 mills and the vocational-technical education levy at 1.5 mills.

The court opinion (MACo v. State, 2023 MT 225, No. OP 23-0635) belongs to the courts researcher; saved text C-maco_op.txt holds it.

### B12. 95 Mills Reappraisal Effects (presentation)

- Type: agency document
- Issuing body: Legislative Fiscal Division
- Date: July 31, 2023
- URL: https://archive.legmt.gov/content/Publications/fiscal/2025-Biennium/MARA/95-mills-Reappraisal-Effects-MARA-August-2023.pdf
- Accessed: 2026-12-27
- Pinpoint: slides on banked mills and H.B. 587
- File: b-lfd-mara95.txt

**Fact:** DOR banked mills above 95 and spent them down; table follows in the source. (PDF page 6; b-lfd-mara95.txt)

> The state school funding equalization mills are subject to 15‐10‐420, MCA but may not exceed 95 mills. When the calculation has yielded a calculated mill amount above 95, the DOR has banked the extra mills and spent them down in years when the calculation has yielded a calculated mill amount below 95

**Fact:** Tax year 2023 calculation: 81.2 mills, 13.8 below the 95 cap, drawn from banked mills. (PDF page 6; b-lfd-mara95.txt)

> 2023 81.2 95.0 (13.8) 29.1 – 13.8 = 15.3

**Fact:** H.B. 587 (2023) moved 95-mill revenue to a dedicated account. (PDF page 6; b-lfd-mara95.txt)

> HB 587 (2023 Session) directed revenue from the state 95 mills into a newly established state special revenue account dedicated specifically to school funding. Previously, the 95 mill revenue was deposited into the state general fund.

This July forecast (81.2 mills) and the fall 2023 figure (77.9, B11) are different calculations at different dates.

### B13. School Equalization and Property Tax Reduction Account (HB 587, 2023 Session)

- Type: agency document
- Issuing body: Legislative Services Division and LFD, to the Revenue Interim Committee
- Date: September 18, 2023
- URL: https://archive.legmt.gov/content/Committees/Interim/2023-2024/Revenue/Meetings/September-2023/HB_587_Basic_Mechanics.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 2-3
- File: b-hb587-mechanics.txt

**Fact:** Order of state sources as of July 1, 2023, with approximate FY 2024 amounts (superseded by later acts). (PDF page 2; b-hb587-mechanics.txt)

> State Sources of School Funding as of July 1, 2023 Guarantee Account 1st Source of State School Funding Unchanged Statutory Appropriation ~$50 M School Equalization and Property Tax Reduction Account (SEPTR) 2nd Source of State School Funding New (HB 587; 2023) Receives $ from the 95 mills (the 95 mills do not support the full amount of K-12 funding) HB 2 State Special Revenue Appropriation ~$430 M State General Fund 3rd and Final Source of State School Funding (ultimate backfill) Update (HB 587; 2023) - no longer receives revenue from the 95 mills HB 2 General Fund Appropriation ~$500 M (School funding is appropriated from the general fund in HB 2 as always, but will require less general fund due to the movement of the 95 mills to SEPTR) State sources of school funding total $1.0 billion for FY 2024 and include: • $880 million for BASE Aid • $12 million for state transportation reimbursements • $12 million for major maintenance aid • $15 million for debt service assistance

This and B14 (LFD calls the overflow mechanism "HB 587, 2023 Session") identify H.B. 587 as the 2023 act. 20-9-336 reads "En. Sec. 1, Ch. 772, L. 2023". No source opened states "H.B. 587 = Ch. 772" in one line; the bill service holds no 2023 session.

## 4. State money (appropriations); section 3 follows below

### B14. Legislative Fiscal Report 2027 Biennium, Section E (Education)

- Type: agency document
- Issuing body: Legislative Fiscal Division
- Date: 2025 (after the 2025 session)
- URL: https://archive.legmt.gov/content/Publications/fiscal/2027-Biennium/Budget-and-Revenue/Fiscal-Reports/Section-E-FR-27Bi.pdf
- Accessed: 2026-12-27
- Pinpoint: Office of Public Instruction, Local Education Activities
- File: b-lfd-fr-sectionE.txt

**Fact:** Order of sources for K-12 BASE aid, 95-mill projection, restricted biennial appropriation. BASE aid about $1.0 billion FY 2026 and $1.1 billion FY 2027. (PDF page 29; b-lfd-fr-sectionE.txt)

> K-12BASEaidisthelargestappropriationforOPI,accountingforapproximately$1.0billioninFY2026and$1.1billionin FY2027.ThereisanadditionalstatutoryappropriationforK-12BASEaidfromtheguaranteeaccount,whichisdescribed ingreaterdetailintheFundingsectionofthisreport.ThefirstsourceoffundingfortheK-12BASEaidappropriationin HB2istheSEPTRaccount,whichreceivestherevenuefromthe95schoolequalizationmills.The95millsareprojected tobringinapproximately$500.0millioneachyearofthe2027biennium,sogeneralfundisusedtofundtheremainder oftheK-12BASEaidappropriation.ThisK-12BASEaidappropriationwasadoptedbythelegislatureasrestrictedand biennial,meaningthatthefundingcannotbeusedforanotherpurposeandthatthefundingcanbespentatanypointover

**Fact:** Local Education Activities program by fund source, FY 2025 base, FY 2026, FY 2027. This is the whole program (BASE aid, other state grants, federal pass-through), not BASE aid alone. (PDF page 25; b-lfd-fr-sectionE.txt)

> General Fund 584,607,617 572,427,623 613,771,227 16,983,616 1.5% State/Other Special Rev. Funds 453,599,176 536,356,792 538,324,602 167,483,042 18.5% Federal Spec. Rev. Funds 155,735,391 164,414,575 164,414,575 17,358,368 5.6% Total Funds 1,193,942,184 1,273,198,990 1,316,510,404 201,825,026 8.5%

**Fact:** All-agency funding by source for the biennium: state equalization aid account (95 mills) and guarantee fund. (PDF page 6; b-lfd-fr-sectionE.txt)

> 02302 STATE EQUALIZATION AID ACCT 1,007,530,334 1,007,530,334 36.0% 02018 Guarantee Fund 118,610,870 118,610,870 4.2%

**Fact:** Contingency: H.B. 483 voided the earlier overflow appropriations and about $31.7 million. (PDF page 5; b-lfd-fr-sectionE.txt)

> • A decrease in general fund of approximately $31.7 million over the biennium for HB 483, which adjusts the SEPTR account overflow mechanisms (HB 587, 2023 Session) to provide for same-year local property tax reductions corresponding to increases in revenue from the 95 mills

**Fact:** No transportation-aid appropriation yet for the H.B. 483 increase (about $15.6 million a year). (PDF page 9; b-lfd-fr-sectionE.txt)

> approved, approximately $15.6 million will be appropriated for transportation aid each year of the biennium and there will be no funding for GTB multiplier increases. HB 2 includes coordination language voiding the SEPTR overflow appropriations from current law (see DPs 938, 939, and 940) because HB 483 was passed and approved. As there are no appropriations for transportation aid in neither HB 2 nor HB 483, it is assumed these funds will be requested in HB 3, the supplemental appropriations bill, in the 2027 Legislative Session.

**Fact:** Property tax change expected to reduce 95-mill revenue. (PDF page 8; b-lfd-fr-sectionE.txt)

> This bill is expected to substantially reduce statewide taxable value, and decrease revenues collected by the 95 school equalization mills.

**Fact:** STARS Act (H.B. 252) replaces the TEACH Act (H.B. 143, 2021). (PDF page 8; b-lfd-fr-sectionE.txt)

> HB 252 – HB 252, the Student and Teacher Advancement for Results and Success (STARS) Act, is a revised and enhanced version of the TEACH Act (HB 143, 2021 Session), which further incentivizes increases in teacher pay, particularly for teachers early in their careers. The STARS Act also incentivizes career and technical education through a Future Ready payment beginning in FY 2028, allows school districts with higher housing costs to increase their maximum budget limit to propose an additional over-BASE levy to the districts’ voters, and provides additional funding for the Advanced Opportunities Program.

**Fact:** H.B. 515 consolidates the major maintenance and debt service accounts and transfers $50.0 million to the school facilities trust. (PDF page 9; b-lfd-fr-sectionE.txt)

> HB 515 – HB 515 consolidates the two state special revenue funds used for state major maintenance aid and debt service assistance. The bill also adjusts the major maintenance aid formula and provides for a one-time transfer of $50.0 million to the school facilities trust.

**Fact:** Non-levy revenue of the 95 mills still goes to the general fund. (PDF page 36; b-lfd-fr-sectionE.txt)

> Non-levy revenue is revenue from a source other than property tax levies that generally has a connection to property taxation. Certain non-levy revenue associated with the 95 school equalization mills, primarily made up of coal gross proceeds and federal forest reserve funds, must be transferred to the state for K-12 BASE aid funding. HB 587 (2023 Session) redirected property tax revenue from the 95 mills from the general fund to the newly created SEPTR account. The legislation did not revise the deposit of non-levy revenue listed in equalization statutes, so it is still deposited into the general fund under current law.

**Fact:** LFD names the community choice act "HB 462, 2023"; OPI names H.B. 562 (see B55). Conflict. (PDF page 9; b-lfd-fr-sectionE.txt)

> SB 177 allows the Community Choice School Commission (HB 462, 2023 Session)

### B15. H.B. 2 (2025), General Appropriations Act (Ch. 776), K-12 BASE Aid line and coordination language

- Type: public act
- Issuing body: 69th Montana Legislature
- Date: 2025 session
- URL: https://bearbeta.legmt.gov/docs/v1/documents/getBillText?legislatureOrdinal=69&sessionOrdinal=20251&billType=HB&billNumber=2 (saved by the main session)
- Accessed: 2026-12-27
- Pinpoint: Section E, K-12 Local Education Activities
- File: HB0002-2025.txt

**Fact:** K-12 BASE Aid line, before coordination adjustments. Columns: FY 2026 general fund, state special, federal, proprietary, other, total; then FY 2027. (PDF page 48; HB0002-2025.txt)

> m. K-12 BASE Aid (Restricted/Biennial) 528,458,517 500,927,832 0 0 0 1,029,386,349 590,366,074 504,581,502 0 0 0 1,094,947,576

**Fact:** Coordination: H.B. 483 reduces FY 2027 debt service assistance and K-12 BASE Aid. (PDF page 50; HB0002-2025.txt)

> If HB 483 is passed and approved, Debt Service Assistance is decreased by $1,093,501 general fund in FY 2027 and K-12 BASE Aid is decreased by $30,651,425 general fund in FY 2027.

**Fact:** Coordination: H.B. 252 (STARS) adds to K-12 BASE Aid. (PDF page 50; HB0002-2025.txt)

> If HB 252 is passed and approved, K-12 BASE Aid is increased by $1,562,379 general fund in FY 2026 and $3,446,012 general fund in FY 2027.

Researcher check: 528,458,517 + 500,927,832 = 1,029,386,349 (FY 2026); 590,366,074 + 504,581,502 = 1,094,947,576 (FY 2027). The statutorily appropriated guarantee account money is not in H.B. 2. These printed figures precede the coordination instructions (several other bills also adjust the line), so do not add them to or compare them with LFD program totals as though they were the same stage.

### B16. 2029 Biennium Outlook, Section E summary

- Type: agency document
- Issuing body: Legislative Fiscal Division
- Date: June 2026
- URL: https://static.legmt.gov/Divisions/LFD/Budget/Outlook/2029-Biennium/2029Bi-Outlook-IBC-E-Summary-June2026.pdf
- Accessed: 2026-12-27
- Pinpoint: page 5
- File: b-lfd-outlook29.txt

**Fact:** 95-mill growth mechanism: half of growth under 5% plus all above; retirement GTB first, then the overflow mechanism, first funded in the 2029 biennium. (PDF page 5; b-lfd-outlook29.txt)

> Additionally, increases in 95 mill revenue year-over-year into the SEPTR account will trigger a reduction in local property taxes through equalization mechanisms. The reduction mechanism uses half of the increase in 95 mill revenue under 5.0% growth plus all increase above 5.0% growth. It first offsets county retirement GTB and then funds a newly created overflow GTB mechanism that increases school district BASE budgets without impacting local taxpayers. Projections for the 95 mill revenue indicate that the retirement GTB mechanism will be capped out and the new mechanism will be funded for the first time during the 2029 biennium.

### B17. MCA 20-9-343, definition of and revenue for state equalization aid

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0430/0200-0090-0030-0430.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-343
- File: b-mca-20-9-343.txt

**Fact:** State equalization aid covers GTB aid, BASE aid and state debt service assistance.

> (1) As used in this title, the term "state equalization aid" means revenue as required in this section for distribution to the public schools for guaranteed tax base aid, BASE aid, and state debt service assistance.

**Fact:** Trust interest and income go to the guarantee account.

> (3) The following money must be paid into the guarantee account provided for in 20-9-622 for the public schools of the state as indicated: (a) subject to 20-9-516(2)(a), interest and income money described in 20-9-341 and 20-9-342; and (b) investment income earned by investing interest and income money described in 20-9-341 and 20-9-342.

### B18. MCA 20-9-622, guarantee account

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0060/section_0220/0200-0090-0060-0220.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-622
- File: b-mca-20-9-622.txt

**Fact:** Common school trust money: first source of state equalization aid, statutorily appropriated.

> The guarantee account is statutorily appropriated, as provided in 17-7-502, for distribution to school districts as the first source of funding for state equalization aid as provided in 20-9-343.

**Fact:** Excess goes to the school facility and technology account.

> (2) Any excess interest and income revenue, as defined in 20-9-342, that is deposited in the guarantee account for distribution under this section must be transferred to the school facility and technology account provided for in 20-9-516.

### B19. K-12 Funding Basics: District General Fund, FY 2026 brochure

- Type: agency document
- Issuing body: Legislative Fiscal Division
- Date: FY 2026 adopted budgets
- URL: https://archive.legmt.gov/content/Publications/fiscal/2027-Biennium/Publications-and-Libraries/Brochures/School-District-General-Fund-FY26.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 1-2
- File: b-lfd-gf-brochure.txt

**Fact:** Statewide adopted general fund budgets $1.4 billion, about $1.0 billion state support. (PDF page 1; b-lfd-gf-brochure.txt)

> Statewide for FY 2026, districts adopted general fund budgets of $1.4 billion and will receive approximately $1.0 billion in state support.

**Fact:** BASE and MAX percentages of each block (table). (PDF page 1; b-lfd-gf-brochure.txt)

> Building Blocks BASE Budget Limit (required) MAX Budget Limit (allowed) Per-ANB Entitlement 80% 100% Basic Entitlement 80% 100% Special Education Payment 140% 175-200% Five State-Funded Components 100% 100% Housing Adjustment Not applicable % increase to MAX bdgt for certain districts

Page 2 is a graphic; its statewide amounts are reproduced by OPI budget data (B20).

### B20. FY 2027 Budget data file: statewide totals of adopted budgets, FY 2026 and FY 2027, and general fund recap

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: data as of October 6, 2026
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/07.OPI%20Financial%20Data%20Files/School%20Budget%20and%20Expenditure%20Data/Budget/FY%202027%20Budget.xlsx (linked from https://opi.mt.gov/Finance/School-Finance/OPI-Financial-Data-Files)
- Accessed: 2026-12-27
- Pinpoint: sheets Compare26to27 and GeneralFundRecap (converted to tab text; numbers are unrounded)
- File: b-opi-budget-fy27.txt

**Fact:** Title and date.

> Statewide Totals of Adopted Budgets for FY27 compared to FY26 - Data Oct 6, 2026

**Fact:** Adopted general fund budgets, FY 2026 and FY 2027 (columns: FY 2026, FY 2027, difference, percent).

> GF_BDGT Adopted General Fund Budget 1385171630.9800017 1421725687.5399992

**Fact:** BASE and maximum budgets.

> GF_BASE BASE Budget or Permissive Budget 1165083419.23 1186606539.6000006 21523120.370000601 1.8473458650905154E-2 GF_MAX Maximum General Fund Budget 1455585865.9999995 1483859709.4899988

**Fact:** Retirement fund budgets.

> RT_BDGT Adopted Retirement Fund Budget 222752388.88999999 232694643.03000003

**Fact:** County revenue to the retirement fund.

> COREV_RT County Revenue - Retirement 202766762.43000022 212902440.0799998

**Fact:** Retirement fund balance reappropriated and operating reserve.

> FBR_RT Fund Bal Reapprop- Retirement 19815337.609999996 19646750.340000007

**Fact:** Transportation, bus depreciation and tuition budgets.

> TR_BDGT Adopted Transportation Fund Budget 139688200.93000004 148246398.08000004 8558197.150000006 6.1266428324097705E-2 BD_BDGT Adopted Bus Depreciation Fund Budget 88240363.710000008 93601282.300000012 5360918.5900000036 6.0753586732921264E-2 TU_BDGT Adopted Tuition Fund Budget 67174789.24000001 73018862.180000022

**Fact:** Adult education, technology, flexibility, debt service and building reserve budgets.

> AE_BDGT Adopted Adult Education Fund Budget 15995307.700000005 18799758.529999994 2804450.8299999889 0.17532959556632899 NO_BDGT Adopted Non-Operating Fund Budget 511742.42999999993 480090.28 -31652.149999999907 -6.1851720991749522E-2 TE_BDGT Adopted Technology Fund Budget 41205886.139999971 42481022.909999989 1275136.7700000182 3.0945500496401147E-2 FL_BDGT Adopted Flexibility Fund Budget 72758760.729999989 72340849.650000006 -417911.07999998331 -5.743790518241601E-3 DS_BDGT Adopted Debt Service Fund Budget 138391366.72 148579928.67000002 10188561.950000018 7.3621369536829573E-2 BR_BDGT Adopted Building Reserve Fund Budget 171300491.59 175369656.32999986

**Fact:** Property tax levies by fund (several rows).

> PROPTAX_TR Property Tax Levies - Transportation 88530570.329999998 97857328.109999985 9326757.7799999863 0.10535070253398633 PROPTAX_BD Property Tax Levies - Bus Depreciation 17789397.450000007 20556448.59 2767051.1399999931 0.1555449614174533 PROPTAX_TU Property Tax Levies - Tuition 57843720.430000007 63549773.650000051 5706053.2200000435 9.8646027219242663E-2 PROPTAX_AE Property Tax Levies - Adult Educ 8466080.8599999994 12174214.860000001 3708134.0000000019 0.43799888771674245 PROPTAX_NO Property Tax Levies - Non-Operating 148231.28 144338.43 -3892.8500000000058 0 PROPTAX_TE Property Tax Levies - Technology 16038092.429999998 17596504.039999999 1558411.6100000013 9.7169386995483317E-2 PROPTAX_FL Property Tax Levies - Flexibility 2245492.5 0 -2245492.5 -1 PROPTAX_DS Property Tax Levies - Debt Service 118396898.08 127418167.55000001 9021269.4700000137 7.6195150517409688E-2 PROPTAX_BR Property Tax Levies - Building Reserve 36715172.239999995 33462259.280000001

**Fact:** State revenue to transportation, technology, flexibility and building reserve funds.

> STREV_TR State Revenue - Transportation Fund 27058354.51999997 27612515.940000001 554161.42000003159 2.0480233548216226E-2 STREV_TE State Revenue - Technology Fund 999931.13999999955 1000000.0000000003 68.860000000800937 6.8864742026936948E-5 STREV_FL State Revenue - Flexibility Fund 6965862.5100000054 7500983.9900000012 535121.47999999579 7.6820563028884042E-2 STREV_NO State Revenue - Non Operating Fund 0 1559.25 1559.25 0 STREV_BR State Revenue - Building Reserve Fund 19829093.019999988 21502866.340000004

**Fact:** From FY 2027 general fund GTB is county revenue, so the general fund "state" rows are not comparable between FY 2026 and FY 2027.

> *Note that general fund GTB, as of FY2027, is now considered a county revenue and will be distributed to school districts along with county levy, FBR & NLR to support the school district's BASE requirement area.

Budgets are adopted spending authority, not expenditures.

### B21. OPI school expenditures, FY 2024 and FY 2025, by fund

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: FY 2025 file (OPIEXP25)
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/07.OPI%20Financial%20Data%20Files/School%20Budget%20and%20Expenditure%20Data/School%20Expenditures/School%20Expenditures/OPIEXP25.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet ExpByFund24_25 (fund code, description, FY 2024, FY 2025, difference, percent)
- File: b-opi-exp-fy25.txt

**Fact:** Retirement fund spending, statewide.

> 14 Retirement Fund 181725300.61999989 192141380.74000043

**Fact:** General, transportation, bus depreciation funds.

> 01 General Fund 1261858346.7100034 1292605804.1700125 30747457.460009098 2.4366805941551162E-2 10 Transportation Fund 112430694.78999999 116253159.50999978 3822464.7199997902 3.399840877208371E-2 11 Bus Depreciation Fund 16071150.099999996 17623533.869999994

**Fact:** Debt service, building, building reserve.

> 50 Debt Service Fund 133142257.59999999 138507110.47000003 5364852.8700000346 4.0294140768723397E-2 60 Building Fund 76930945.99999994 93112797.639999971 16181851.64000003 0.21034255369744237 61 Building Reserve Fund 38448154.090000004 50986694.930000022

## 3. 2025 property tax changes (H.B. 231, Ch. 674; S.B. 542, Ch. 767)

### B22. MCA 15-6-134, class four property (residential and commercial rates)

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0150/chapter_0060/part_0010/section_0340/0150-0060-0010-0340.html
- Accessed: 2026-12-27
- Pinpoint: section 15-6-134
- File: b-mca-15-6-134.txt

**Fact:** Default residential rate 1.9%; homestead and long-term rental tiers; multifamily long-term rental 1.1%.

> (3) Subject to 15-24-1402, 15-24-1501, and 15-24-1502, class four property is taxed as follows: (a) Except as provided in subsections (3)(b) and (3)(c), class four residential property described in subsections (1)(a) through (1)(d) of this section is taxed at 1.9% of market value. (b) (i) The tax rate for class four residential property described in subsections (1)(a), (1)(b)(i), (1)(b)(ii), and (1)(d) of this section that qualifies for the homestead reduced tax rate provided for in 15-6-405 or the rental property reduced tax rate provided for in 15-6-411 is: (A) 0.76% for the market value that is less than or equal to the median residential value; (B) 0.9% for the market value that is greater than the median residential value and less than 2 times the median residential value; (C) 1.1% for the market value that is 2 times the median residential value or greater and less than 4 times the median residential value; and (D) 1.9% for the market value that is 4 times the median residential value or greater. (ii) The tax rate for a rental multifamily dwelling unit described in subsection (1)(b)(iv) that qualifies for the rental property reduced tax rate is 1.1%.

### B23. 2026 property tax changes (DOR web page)

- Type: agency document
- Issuing body: Montana Department of Revenue
- Date: tax year 2026
- URL: https://revenue.mt.gov/property/property-tax-changes/2026-property-tax-information
- Accessed: 2026-12-27
- Pinpoint: homestead, multifamily, commercial and agricultural rates
- File: b-dor-2026-property-tax-information.txt

**Fact:** Homestead and long-term rental tiers for tax year 2026, with dollar brackets.

> For Tax Year 2026: 0.76% on the first $378,000 of market value 0.90% on the portion between $378,001 and $756,000 1.10% on the portion between $756,001 and $1,511,999 1.90% on any portion over $1,512,000 or greater

**Fact:** Flat 1.90% for second homes, short-term rentals, vacant lots; 1.10% multifamily long-term rentals.

> The flat 1.90% tax rate applies to: Second homes Short-term rentals (e.g., VRBOs, Airbnbs, cabins) Vacant residential lots Multifamily Dwellings Multifamily dwellings used as long-term rentals: Flat tax rate: 1.10%

**Fact:** Commercial rates against a $379,000 median.

> an estimated statewide median value of $379,000: 2026 Tax Rates for Commercial & Industrial Property 2026 Tax Rates for Commercial & Industrial Property | Tax Rate | Assessed Value | 1.50% | <$2,274,000 (under 6x median) | 1.90% | ≥$2,274,000 (6x median or greater)

### B24. 2025 property tax changes (DOR web page)

- Type: agency document
- Issuing body: Montana Department of Revenue
- Date: tax year 2025
- URL: https://revenue.mt.gov/property/property-tax-changes/2025-property-tax-information
- Accessed: 2026-12-27
- Pinpoint: tax year 2025 rates
- File: b-dor-2025-property-tax-information.txt

**Fact:** Tax year 2025 residential tiers.

> 0.76% on the first $400,000 of market value 1.10% on the portion between $400,000 and $1.5 million 2.20% on any portion over $1.5 million

**Fact:** Tax year 2025 commercial rates.

> 1.40% on the first $400,000 of assessed value 1.89% on value above $400,000

### B25. Homestead reduced rate FAQ (DOR)

- Type: agency document
- Issuing body: Montana Department of Revenue
- Date: 2026
- URL: https://revenue.mt.gov/property/property-tax-changes/homestead-faqs
- Accessed: 2026-12-27
- Pinpoint: enrollment deadlines
- File: b-dor-homestead-faqs.txt

**Fact:** 2026 enrollment closed March 20, 2026.

> The enrollment deadline for 2026 was March 20, 2026.

**Fact:** 2027 enrollment closes March 1, 2027.

> closes on March 1, 2027.

### B26. H.B. 231 (2025), Ch. 674: property tax act, dates and fixed-levy provisions

- Type: public act
- Issuing body: 69th Montana Legislature
- Date: 2025 session
- URL: https://bearbeta.legmt.gov/docs/v1/documents/getBillText?legislatureOrdinal=69&sessionOrdinal=20251&billType=HB&billNumber=231 (saved by the main session)
- Accessed: 2026-12-27
- Pinpoint: sections 32-34
- File: HB0231-2025.txt

**Fact:** Retroactive applicability to tax years after 2024; rate tiers apply to tax years after 2025. (PDF page 44; HB0231-2025.txt)

> Section 32. Applicability -- retroactive applicability. (1) Except as provided in subsection (2), [this act] applies retroactively to property tax years beginning after December 31, 2024. (2) [Sections 1 through 6, 13, and 15 through 20] apply to property tax years beginning after December 31, 2025.

**Fact:** Terminations. (PDF page 44; HB0231-2025.txt)

> [Section 14] terminates December 31, 2025. [Sections 9 through 11 and 21] terminate June 30, 2026.

**Fact:** Contingent termination of sections 8 and 12 (reimbursements). (PDF page 44; HB0231-2025.txt)

> Section 34. Contingent termination. [Sections 8 and 12] terminate on the date that the department of revenue certifies to the code commissioner that reimbursements authorized pursuant to [section 8] have been completed.

### B27. S.B. 542 (2025), Ch. 767: property tax act title

- Type: public act
- Issuing body: 69th Montana Legislature
- Date: 2025 session
- URL: https://bearbeta.legmt.gov/docs/v1/documents/getBillText?legislatureOrdinal=69&sessionOrdinal=20251&billType=SB&billNumber=542 (saved by the main session)
- Accessed: 2026-12-27
- Pinpoint: title and section 29
- File: SB0542-2025.txt

**Fact:** Subjects of the act, including class three and class four rate changes. (PDF page 1; SB0542-2025.txt)

> AN ACT GENERALLY REVISING TAX LAWS; PROVIDING FOR A PROPERTY TAX REBATE ON A PRINCIPAL RESIDENCE BASED ON A CERTAIN AMOUNT OF PROPERTY TAXES PAID FOR TAX YEAR 2024; REDUCING CLASS THREE AGRICULTURAL PROPERTY TAX RATES; REVISING CLASS FOUR RESIDENTIAL AND COMMERCIAL PROPERTY TAX RATES; PROVIDING A LOWER TAX RATE FOR CERTAIN OWNER-OCCUPIED RESIDENTIAL PROPERTY AND LONG-TERM RENTALS; PROVIDING A LOWER TAX RATE FOR A PORTION OF COMMERCIAL PROPERTY VALUE; PROVIDING ELIGIBILITY AND APPLICATION REQUIREMENTS; PROVIDING FOR AN APPEAL PROCESS;

**Fact:** Terminations (first sentences of the termination section). (PDF page 44; SB0542-2025.txt)

> Section 29. (2) Termination. (1) [Section 14] terminates December 31, 2025. [Sections 1 through 3 and 22] and the inclusion of "[section 3]" in [section 23] terminate June 30, 2026.

I found no provision in H.B. 231 or S.B. 542 that caps or changes school district levies (searched "school"; the only hits concern the information printed on tax notices). School levies are outside 15-10-420 (B7). H.B. 231 modifies S.B. 542 (see B14).

## 5. Retirement (statewide totals in B20 and B21)

### B28. MCA 20-9-501, retirement costs and retirement fund

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0050/section_0010/0200-0090-0050-0010.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-501
- File: b-mca-20-9-501.txt

**Fact:** District pays employer contributions (TRS, PERS, social security, unemployment) from the retirement fund.

> (1) The trustees of a district or the management board of a cooperative employing personnel who are members of the teachers' retirement system or the public employees' retirement system, who are covered by unemployment insurance, or who are covered by any federal social security system requiring employer contributions shall establish a retirement fund for the purposes of budgeting and paying the employer's contributions to the systems as provided in subsection (2)(a).

**Fact:** Only for employees paid from state or local, certain cooperative, food service or impact aid sources; others follow salary.

> (b) For an employee whose benefits are not paid from the retirement fund, the district or the cooperative shall pay the employer's contributions to the retirement, federal social security, and unemployment insurance systems from the funding source that pays the employee's salary.

**Fact:** Operating reserve cap 20%.

> The retirement fund operating reserve may not be more than 20% of the final retirement fund budget for the ensuing school fiscal year and must be used for the purpose of paying retirement fund warrants issued by the district under the final retirement fund budget.

**Fact:** County superintendent totals net requirements by level and reports them to county commissioners.

> (a) total the net retirement fund levy requirements separately for all elementary school districts, all high school districts, and all community college districts of the county, including any prorated joint district or special education cooperative agreement levy requirements; and (b) report each levy requirement to the county commissioners

**Fact:** No voter vote in this section: commissioners fix the levy.

> (6) The county commissioners shall fix and set the county levy or district levy in accordance with 20-9-142.

**Fact:** Mills computed against retirement GTB aid plus taxable value.

> (9) The county superintendent shall calculate the number of mills to be levied on the taxable property in the county to finance the retirement fund net levy requirement by dividing the amount determined in subsection (5)(a) by the sum of: (a) the amount of guaranteed tax base aid that the county will receive for each mill levied, as certified by the superintendent of public instruction; and (b) the taxable valuation of the district divided by 1,000.

### B29. MCA 20-9-366, definitions (retirement and countywide BASE guaranteed tax base)

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0660/0200-0090-0030-0660.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-366
- File: b-mca-20-9-366.txt

**Fact:** Statewide mill value per ANB for retirement GTB: 189%, subject to adjustment under 20-9-336 and 20-9-365.

> (b) "Statewide mill value per elementary ANB" or "statewide mill value per high school ANB", for school retirement guaranteed tax base purposes, means, subject to adjustment under 20-9-336 and 20-9-365, the sum of the taxable valuation in the previous year of all property in the state, multiplied by 189%

**Fact:** County retirement mill value per ANB.

> (2) "County retirement mill value per elementary ANB" or "county retirement mill value per high school ANB" means the sum of the taxable valuation in the previous year of all property in the county divided by 1,000, with the quotient divided by the total county elementary ANB count or the total county high school ANB count used to calculate the elementary school districts' and high school districts' prior year total per-ANB entitlement amounts.

**Fact:** Facility guaranteed mill value per ANB: 140%.

> (3) "Facility guaranteed mill value per ANB", for school facility entitlement guaranteed tax base purposes, means the sum of the taxable valuation in the previous year of all property in the state, multiplied by 140%

### B30. SFIC final report (review copy): the retirement, major maintenance and debt service GTB formulas

- Type: agency document
- Issuing body: School Funding Interim Commission (Legislative Services)
- Date: review draft, August 13, 2026
- URL: https://docs.legmt.gov/download-ticket?ticketId=9c637333-66d1-4801-8945-48a7a99675d7
- Accessed: 2026-12-27
- Pinpoint: "Simplification of the current Funding Formula"
- File: b-sfic-finalreport.txt

**Fact:** Four GTB-type formulas. (PDF page 62; b-sfic-finalreport.txt)

> But GTB is complicated. Montana has several GTB or GTB-like formulas to equalize the revenue generating capacity of school districts and counties in funding schools: countywide BASE GTB (previously school district BASE GTB for FY 2026 and earlier), countywide retirement GTB, state major maintenance aid distributed by district, and state debt service assistance distributed by district. Each has its own measure of revenue generating capacity and complex mathematical formula to distribute equitable state support for educational programs.

**Fact:** ANB as a proxy for retirement costs. (PDF page 73; b-sfic-finalreport.txt)

> issue is that ANB is a particularly poor proxy for employee retirement costs, especially in counties composed

## 6. Other funds (statewide amounts in B20 and B21)

### B31. MCA 20-10-141, transportation mileage reimbursement rates

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0100/part_0010/section_0410/0200-0100-0010-0410.html
- Accessed: 2026-12-27
- Pinpoint: section 20-10-141
- File: b-mca-20-10-141.txt

**Fact:** Rates are the maximum state and county reimbursement, not a budget cap.

> (1) The mileage rates in subsection (2) for school transportation constitute the maximum reimbursement to districts for school transportation from state and county sources of transportation revenue under the provisions of 20-10-145 and 20-10-146. These rates may not limit the amount that a district may budget in its transportation fund budget in order to provide for the estimated and necessary cost of school transportation during the ensuing school fiscal year.

**Fact:** Statutory per-mile rates, subject to adjustment under section 20, Ch. 658 L. 2025 (the text shows base rates, not the adjusted ones).

> (2) Subject to adjustment by the superintendent of public instruction pursuant to section 20, Chapter 658, Laws of 2025: (a) the rate for each bus mile traveled must be determined in accordance with the following schedule: (i) 50 cents for a school bus as defined in 20-10-101(5)(a)(ii); (ii) 95 cents for a school bus with a rated capacity of not more than 49 passenger seating positions; (iii) $1.15 for a school bus with a rated capacity of 50 to 59 passenger seating positions; (iv) $1.36 for a school bus with a rated capacity of 60 to 69 passenger seating positions; (v) $1.57 for a school bus with a rated capacity of 70 to 79 passenger seating positions; and (vi) $1.80 for a school bus with 80 or more passenger seating positions. (b) Nonbus mileage, as provided in subsection (1), must be reimbursed at a rate of 50 cents a mile.

### B32. MCA 20-10-144, district transportation fund revenue and levy

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0100/part_0010/section_0440/0200-0100-0010-0440.html
- Accessed: 2026-12-27
- Pinpoint: section 20-10-144
- File: b-mca-20-10-144.txt

**Fact:** State three-fourths, county one-fourth of the smaller of schedule amount or budget.

> (2) (a) The schedule amount determined in subsection (1) or the total transportation fund budget, whichever is smaller, is divided by 4 and is used to determine the available state and county revenue to be budgeted on the following basis: (i) three-fourths is the budgeted state transportation reimbursement; and (ii) one-fourth is the budgeted county transportation fund reimbursement and must be financed in the manner provided in 20-10-146.

**Fact:** District levy covers the rest; no vote is stated.

> (4) The district levy requirement for each district's transportation fund must be computed by: (a) subtracting the schedule amount calculated in subsection (1) from the total preliminary transportation budget amount; and (b) subtracting the amount of money available to reduce the property tax on the district, as determined in subsection (3), from the amount determined in subsection (4)(a).

### B33. MCA 20-10-145, state transportation reimbursement

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0100/part_0010/section_0450/0200-0100-0010-0450.html
- Accessed: 2026-12-27
- Pinpoint: section 20-10-145
- File: b-mca-20-10-145.txt

**Fact:** Stated limit on the state share.

> The state transportation reimbursement is three-fourths of the reimbursement amounts established in 20-10-141 and 20-10-142 or one-half of the district's transportation fund budget, whichever is smaller,

Read with 20-10-144(2)(a) (B32), which divides the smaller of schedule amount or budget by 4 and assigns three-fourths to the state. Quote both; the wording differs.

### B34. MCA 20-10-146, county transportation reimbursement

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0100/part_0010/section_0460/0200-0100-0010-0460.html
- Accessed: 2026-12-27
- Pinpoint: section 20-10-146
- File: b-mca-20-10-146.txt

**Fact:** County share is one-third of the state payment; financed by a county levy.

> must be one-third the amount of the state transportation reimbursement payment

**Fact:** County net levy.

> (3) The net levy requirement determined in subsection (2)(c) must be reported to the county commissioners on or before the later of the first Tuesday in September or within 30 calendar days after receiving certified taxable values by the county superintendent, and a levy must be set by the county commissioners in accordance with 20-9-142.

### B35. MCA 20-10-147, bus depreciation reserve fund

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0100/part_0010/section_0470/0200-0100-0010-0470.html
- Accessed: 2026-12-27
- Pinpoint: section 20-10-147
- File: b-mca-20-10-147.txt

**Fact:** District may budget up to 20% of bus cost a year, 150% over time, by levy.

> (2) Whenever a bus depreciation reserve fund is established, the trustees may include in the district's budget, in accordance with the school budgeting provisions of this title, an amount each year that does not exceed 20% of the original cost of a bus or communication systems and safety devices installed on the bus. The amount budgeted may not, over time, exceed 150% of the original cost of a bus

### B36. MCA 20-9-502, building reserve fund

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0050/section_0020/0200-0090-0050-0020.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-502
- File: b-mca-20-9-502.txt

**Fact:** Voted building reserve levy: up to 20 years, majority of electors.

> (b) Except as provided in subsection (4)(b), a building reserve tax authorization may not be for more than 20 years.

**Fact:** Majority approval.

> (d) The building reserve proposition is approved if a majority of those electors voting at the election approve the establishment of or addition to the building reserve.

**Fact:** Nonvoted major maintenance levy of up to 10 mills, adopted by trustee resolution.

> The trustees of a district may authorize and impose a levy of no more than 10 mills on the taxable value of all taxable property within the district for that school fiscal year for the purposes of raising revenue for identified improvements or projects meeting the requirements of 20-9-525.

**Fact:** Voted transition-cost levy.

> (4) (a) A voted levy may be imposed and a subfund must be created with the approval of the qualified electors of the district to provide funding for transition costs incurred when the trustees:

**Fact:** Voted school safety levy.

> (b) A voted levy may be imposed with the approval of the qualified electors of the district to provide funding for improvements to school and student safety and security that meet any of the criteria set forth in 20-9-236(1).

### B37. MCA 20-9-525, school major maintenance aid

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0050/section_0250/0200-0090-0050-0250.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-525
- File: b-mca-20-9-525.txt

**Fact:** State aid: statewide taxable value ratio multiplied by 355%, floor 18% of district mill value, state share capped at 80%.

> (A) divide the total statewide taxable valuation by the statewide total of school major maintenance amounts and multiply the result by 355%;

**Fact:** 80% cap.

> not to exceed an amount that would result in the state aid composing more than 80% of the district's school major maintenance amount.

**Fact:** Proration if the appropriation is short.

> (4) If the appropriation for school major maintenance aid or the available funds in any school fiscal year are less than the amount of school major maintenance aid for which school districts would otherwise qualify, the superintendent of public instruction shall proportionally prorate the aid distributed to ensure that the distributions do not exceed the appropriated or available funds.

**Fact:** Coal severance tax trust is the money source named.

> acknowledging it has received funds from the coal severance tax trust fund.

**Fact:** Major maintenance amount formula.

> (b) "School major maintenance amount" means the sum of $40,000 and the product of $115 multiplied by the district's budgeted ANB for the prior fiscal year.

### B38. MCA 20-9-438, debt service fund budget

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0040/section_0380/0200-0090-0040-0380.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-438
- File: b-mca-20-9-438.txt

**Fact:** Trustees budget bond principal and interest; surplus reduces property tax.

> (1) The trustees of each school district having outstanding general obligation bonds shall include in the debt service fund of the final budget adopted in accordance with 20-9-133 an amount of money that is necessary to pay the interest and the principal amount becoming due during the ensuing school fiscal year for each series or installment of bonds, according to the terms and conditions of the bonds and the redemption plans of the trustees.

The bond election statutes were not fetched (see Not found). OPI data show debt service levies (B20).

### B39. MCA 20-9-370, school facility entitlement definitions

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0700/0200-0090-0030-0700.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-370
- File: b-mca-20-9-370.txt

**Fact:** Facility entitlement per ANB: $300 elementary, $450 high school, $370 middle school.

> (1) "School facility entitlement" means: (a) $300 per ANB for an elementary school district; (b) $450 per ANB for a high school district; or (c) $370 per ANB for an approved and accredited junior high school or middle school.

### B40. MCA 20-9-371, state reimbursement and advance for school facilities

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0710/0200-0090-0030-0710.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-371
- File: b-mca-20-9-371.txt

**Fact:** State debt service help formula.

> (1) The state reimbursement for school facilities for a district is the percentage determined in 20-9-346(2)(b) times (1-(district mill value per ANB/facility guaranteed mill value per ANB)) times the lesser of the total school facility entitlement calculated under the provisions of 20-9-370 or the district's current year debt service obligations on general obligation bonds that qualify under the provisions of 20-9-370(3).

**Fact:** Within appropriation: advance first, then reimbursement.

> (3) Within the available appropriation, the superintendent of public instruction shall first distribute to eligible districts the state advance for school facilities. From the remaining appropriation, the superintendent shall distribute to eligible districts the state reimbursement for school facilities.

### B41. MCA 20-9-533, technology acquisition and depreciation fund

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0050/section_0330/0200-0090-0050-0330.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-533
- File: b-mca-20-9-533.txt

**Fact:** Funded by state technology money (20-9-516) and other funds.

> (a) the state money received for school technology purposes under 20-9-516; and (b) other local, state, private, and federal funds received for the purpose of funding technology or technology-associated training.

**Fact:** Voted technology levy, majority, up to 10 years.

> (6) In addition to the funds received pursuant to subsection (2), the trustees of a school district may submit a proposition to the qualified electors of the district to approve an additional levy to fund costs of providing the technologies included in subsection (1). The election must be called and conducted in the manner prescribed by this title for school elections and in the manner prescribed by 15-10-425. A technology levy authorization approved after July 1, 2013, may not exceed 10 years.

MCA 20-9-534 was repealed (Sec. 11, Ch. 687, L. 2025) per the MCA page saved as b-mca-20-9-534.txt. The OPI December 2025 guide still cites it.

### B42. MCA 20-5-320, out-of-district attendance by parent request

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0050/part_0030/section_0200/0200-0050-0030-0200.html
- Accessed: 2026-12-27
- Pinpoint: section 20-5-320
- File: b-mca-20-5-320.txt

**Fact:** Parent request route.

> (1) A child may be enrolled in and attend a school in a Montana school district that is outside of the child's district of residence at the request of the child's parent or guardian as described in this section.

### B43. MCA 20-5-323, tuition and transportation

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0050/part_0030/section_0230/0200-0050-0030-0230.html
- Accessed: 2026-12-27
- Pinpoint: section 20-5-323
- File: b-mca-20-5-323.txt

**Fact:** Resident district pays; rate = the lesser over-BASE property tax percentage of either district, not to exceed 20%, of the tuition per-ANB amount (rule amended 2023 and 2025).

> (1) (a) Except as provided in subsections (1)(b), (1)(c), and (2) through (5), whenever a child enrolls in and attends a school outside of the child's district of residence under the provisions of 20-5-320 or 20-5-321, the district of residence shall pay the district of attendance a percentage equal to the lesser of the percentage of either school district's adopted general fund budget funded by over-BASE property tax levies in the year of attendance not to exceed 20% of the tuition per-ANB amount for the year of attendance as described in 20-5-324.

**Fact:** History shows 2023 and 2025 changes.

> amd. Sec. 5, Ch. 424, L. 2025;

### B44. MCA 20-5-324, tuition payment, financing

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0050/part_0030/section_0240/0200-0050-0030-0240.html
- Accessed: 2026-12-27
- Pinpoint: section 20-5-324
- File: b-mca-20-5-324.txt

**Fact:** Funded from the tuition fund levy or general fund at trustees' discretion; no vote stated.

> the district of residence shall finance any tuition amount required under 20-5-323 from the levy authorized to support the district tuition fund or from the district's general fund or any other legally available fund in the discretion of the trustees

### B45. MCA 20-7-705, adult education fund

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0070/part_0070/section_0050/0200-0070-0070-0050.html
- Accessed: 2026-12-27
- Pinpoint: section 20-7-705
- File: b-mca-20-7-705.txt

**Fact:** District may levy for adult education; no vote stated.

> (3) The trustees of a district may authorize the levy of a tax on the taxable value of all taxable property within the district for the operation of an adult education program.

### B46. MCA 20-9-543, school flexibility fund

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0050/section_0430/0200-0090-0050-0430.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-543
- File: b-mca-20-9-543.txt

**Fact:** Optional fund and its uses.

> (1) The trustees of a district may establish a school flexibility fund and may use the fund, in their discretion, for school district expenditures incurred for:

## 7. School choice

### B47. MCA 20-6-812, funding for public charter schools (H.B. 549, 2023; Ch. 510)

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0060/part_0080/section_0120/0200-0060-0080-0120.html
- Accessed: 2026-12-27
- Pinpoint: section 20-6-812
- File: b-mca-20-6-812.txt

**Fact:** Charter school run by a local board: separate budget unit with a basic entitlement above 70 elementary, 20 middle, 40 high school ANB.

> (b) A public charter school must be considered a separate budget unit of the located school district and must have its ANB calculated separately from other budget units of the district. Except as provided in subsection (2)(c), a public charter school must receive a basic entitlement calculated separately from other budget units of the district when its ANB is greater than: (i) 70 for an elementary school or program; (ii) 20 for a middle school or program; or (iii) 40 for a high school or program.

**Fact:** Charter school district BASE aid percentages.

> (b) The funding of the public charter school district must be distributed as BASE aid, except as provided in this subsection (3)(b), at 80% of the basic entitlement, 80% of the total per-ANB entitlement, 100% of the total quality educator and qualified staff payment, 100% of the total at-risk student payment, 100% of the total Indian education for all payment, 100% of the total American Indian achievement gap payment, 100% of the total data-for-achievement payment, and 140% of the special education allowable cost payment. The total amount of funding received by a public charter school district under this subsection (3)(b) is both the minimum amount and the maximum amount of state funding for the public charter school district unless otherwise appropriated by the legislature.

**Fact:** No tuition or fees for a charter school district; out-of-district law does not apply.

> (5) (a) Except as provided in subsection (5)(b), a public charter school district is prohibited from charging tuition and fees, and the provisions for out-of-district attendance under Title 20, chapter 5, part 3, do not apply to a public charter school district.

**Fact:** History, including 2025 amendments.

> En. Sec. 12, Ch. 510, L. 2023; amd. Sec. 5, Ch. 97, L. 2025; amd. Sec. 4, Ch. 243, L. 2025; amd. Sec. 3, Ch. 482, L. 2025.

### B48. List of Approved Public Charter Schools

- Type: agency document
- Issuing body: Montana Board of Public Education
- Date: updated March 16, 2026
- URL: https://bpe.mt.gov/List-of-Approved-Public-Charter-Schools.pdf
- Accessed: 2026-12-27
- Pinpoint: whole list
- File: b-bpe-charterlist.txt

**Fact:** List date. (PDF page 1; b-bpe-charterlist.txt)

> Updated 3/16/2026

**Fact:** One approved school opening 2027-2028 and others. (PDF page 1; b-bpe-charterlist.txt)

> Big Horn Academy Hardin Public Schools 2025-2026

Researcher count of the saved list: 24 entries (some open 2026-2027 or later). Check the count against the file before publishing.

### B49. MCA 20-11-124, funding of choice schools (community choice, H.B. 562, 2023; Ch. 513)

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0110/part_0010/section_0240/0200-0110-0010-0240.html
- Accessed: 2026-12-27
- Pinpoint: section 20-11-124
- File: b-mca-20-11-124.txt

**Fact:** Students counted in the resident district for ANB.

> (2) (a) A choice school student's enrollment must be included in the student's resident district enrollment counts for ANB purposes only.

**Fact:** Separate basic entitlement up to 80% in the located district budget.

> (b) A choice school must have a separate basic entitlement included in the general fund budget of the school district in which the choice school is physically located. The authorizer of the choice school shall determine the choice school's need for a basic entitlement and, not later than February 1, communicate to the superintendent of public instruction the percentage, not to exceed 80%, of the basic entitlement amount under 20-9-306 to be included in the located school district's general fund budget for the ensuing school fiscal year for the choice school.

**Fact:** Resident district BASE aid is reduced August-May by 10% of the student amount per student and paid to the choice school.

> (4) (a) The superintendent of public instruction shall: (i) reduce a resident school district's BASE aid payment in August through May by an amount equal to 10% of the student amount for the resident school district multiplied by the number of full-time equivalent resident students enrolled in a choice school that were included in the resident school district's general fund budget calculations; and (ii) by the fifth day of each month from September through June of the school fiscal year, distribute to the county treasurer in which the choice school is located the amount determined under subsection (4)(a)(i) for deposit in the choice school's general fund.

**Fact:** Student amount definition.

> (b) "Student amount" means the sum of: (i) the per-ANB rate for the total data-for-achievement payment rate under 20-9-306; (ii) the per-ANB rate for the total Indian education for all payment rate under 20-9-306; (iii) 140% of the per-ANB amounts of the instructional block grant and related services block grant under 20-9-321; and (iv) the applicable per-ANB maximum rate established in 20-9-306 for the choice school student multiplied by the ratio, rounded to the nearest 1/100 and not to exceed 1.00, of the resident school district's adopted general fund budget to its maximum general fund budget in the prior year.

### B50. Community choice schools: introduction (BPE)

- Type: agency document
- Issuing body: Montana Board of Public Education
- Date: accessed 2026-12-27
- URL: https://bpe.mt.gov/INTRODUCTION-CHOICE-SCHOOLS
- Accessed: 2026-12-27
- Pinpoint: page text
- File: b-bpe-choice.txt

**Fact:** A lawsuit stops applications and charter approvals.

> Due to a pending lawsuit against the State of Montana, the Choice Commission may not accept or review applications for Choice Schools, nor may the Choice Commission approve charter contracts.

No list of operating community choice schools exists on this page; on its terms none has been approved.

### B51. MCA 20-7-1709, special needs education savings accounts: funding (H.B. 393, 2023; Ch. 616; amended 2025)

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0070/part_0170/section_0090/0200-0070-0170-0090.html
- Accessed: 2026-12-27
- Pinpoint: section 20-7-1709
- File: b-mca-20-7-1709.txt

**Fact:** Resident district remits from its general fund one-tenth of the student amount per distribution, August-May.

> (2) (a) Beginning with the next distribution of BASE aid payments pursuant to 20-9-344 for the months of August through May, the resident school district shall remit to the office of public instruction the amount calculated in subsection (1) for each participating student by no later than the 10th of the month following the BASE aid distribution.

**Fact:** Money rules and 95/5 split.

> (3) The money remitted under subsection (2): (a) must be from the district's general fund; (b) may not include revenue from the guarantee account described in 20-9-622; and (c) must be accounted for under rules adopted by the superintendent of public instruction. (4) The superintendent of public instruction shall account for the money remitted under subsection (2) as follows: (a) 95% of the money must be deposited in accounts within the special needs equal opportunity education savings trust established in 20-7-1710 to be used only for reimbursing parents for the purchase of allowable educational resources pursuant to 20-7-1704; and (b) 5% of the money must be deposited in the office of public instruction special needs equal opportunity ESA administration account established in subsection (7).

**Fact:** Student stays in the resident district ANB.

> (5) The office of public instruction shall ensure that the participating student is included in the resident school district's ANB calculation pursuant to 20-9-311 in any year that the student remains otherwise eligible for inclusion and participates in the program. No other school district may count the student for ANB purposes. The participating student is not considered to be enrolled in the resident school district.

**Fact:** History.

> En. Sec. 9, Ch. 616, L. 2023; amd. Sec. 1, Ch. 408, L. 2025.

### B52. MCA 20-7-1703, education savings account definitions

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0070/part_0170/section_0030/0200-0070-0170-0030.html
- Accessed: 2026-12-27
- Pinpoint: section 20-7-1703
- File: b-mca-20-7-1703.txt

**Fact:** ESA student amount.

> (2) "ESA student amount" means the sum of: (a) the data-for-achievement payment rate under 20-9-306; (b) the Indian education for all payment rate under 20-9-306; (c) the per-ANB amounts of the instructional block grant and related services block grant under 20-9-321; and (d) the applicable per-ANB maximum rate established in 20-9-306 for the student multiplied by the ratio of adopted general fund budget to maximum general fund budget in the prior year, rounded to the nearest one hundredth and not to exceed 1.00, in the district in which the student is included for ANB purposes under the program.

**Fact:** Eligibility: child with a disability, ages 5 to 19.

> (7) "Qualified student" means a resident of the state who: (a) in the current school year: (i) is identified as a "child with a disability" under the Individuals With Disabilities Education Act, 20 U.S.C. 1400, et seq.; and (ii) is between the ages of 5 and 19 on September 10;

### B53. Education Savings Account program page (OPI)

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: announcement dated 12/18/2025
- URL: https://opi.mt.gov/Finance/Centralized-Services/Education-Savings-Account
- Accessed: 2026-12-27
- Pinpoint: announcement
- File: b-opi-esa.txt

**Fact:** Stay allowing the program to run through the school year, in MQEC and Disability Rights Montana v. State.

> A full stay has been granted through the end of the school year in the case Montana Quality Education Coalition and Disability Rights Montana v. State of Montana, allowing the Education Savings Account (ESA) program to continue operating for the remainder of the school year.

Court status belongs to the courts researcher (C-opi_esa_stay.txt). Participation counts were not found.

### B54. MCA 15-30-3111, student scholarship organization tax credit (temporary)

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0150/chapter_0300/part_0310/section_0110/0150-0300-0310-0110.html
- Accessed: 2026-12-27
- Pinpoint: section 15-30-3111
- File: b-mca-15-30-3111.txt

**Fact:** Credit equals donation up to $200,000.

> (1) Subject to subsection (4), a taxpayer or corporation is allowed a credit against the tax imposed by chapter 30 or 31 for donations made to a student scholarship organization. The donor may not direct or designate donations to a parent, legal guardian, or specific qualified education provider. The amount of the credit allowed is equal to the amount of the donation, not to exceed $200,000.

**Fact:** Aggregate cap and 20% growth.

> (4) (a) (i) The aggregate amount of tax credits allowed under this section is $2 million per year in tax year 2023 and $5 million per year in tax year 2024 and subsequent tax years except as provided in this subsection (4)(a). (ii) Beginning in 2024, by December 31 of each year, the department shall determine if 80% of the aggregate limit provided for in subsection (4)(a)(iii) in tax credits was preapproved by the department. If this condition is satisfied, the aggregate limit of tax credits allowed must be increased by 20% for the succeeding tax years.

**Fact:** Termination December 31, 2029.

> (Terminates December 31, 2029--sec. 20, Ch. 480, L. 2021, sec. 7, Ch. 558, L. 2023, sec. 12, Ch. 558, L. 2023.)

### B55. OPI, Understanding Montana School Finance FY 2026: 2023 school choice acts

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: December 2025
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/00.School%20Finance%20Home%20Page/School%20Finance%20Information/Understanding%20Montana%20School%20Finance%20FY2026.pdf
- Accessed: 2026-12-27
- Pinpoint: page 30
- File: Understanding_Montana_School_Finance_FY2026.txt

**Fact:** H.B. 393 ESA, H.B. 408 tax credits, H.B. 549 charter schools, H.B. 562 community choice. (PDF page 30; Understanding_Montana_School_Finance_FY2026.txt)

> HB 393 amends section 17-7-502, MCA, establishing the students with special need equal opportunity act.  HB 408 revises laws for student scholarship organizations and innovative education tax credits.  HB 549 establishes the public charter schools act, authorizing establishment of public charter schools.  HB 562 establishes the community choice school act, authorizing establishment of community choice schools.

### B56. Tax Credits for Qualified Education Contributions (guide), V3

- Type: agency document
- Issuing body: Montana Department of Revenue
- Date: December 2026
- URL: https://revenuefiles.mt.gov/files/Forms/Tax-Credits-for-Qualified-Education-Contributions.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 1-5
- File: b-dor-sso-guidance.txt

**Fact:** Two parallel credits: scholarship organizations and public school districts. (PDF page 3; b-dor-sso-guidance.txt)

> Montana has two similar tax credits for qualified education contributions. These credits are the Student Scholarship Organization Tax Credit and the Innovative Educational Program Tax Credit. They are both available to individual and business taxpayers who make donations to eligible education organizations.

**Fact:** 2026 cap $7,200,000 for each credit; rises for 2027. (PDF page 3; b-dor-sso-guidance.txt)

> For the 2026 tax year, the aggregate amount that could be claimed by taxpayers for each tax credit was $7,200,000. If 80% of a year’s credits are claimed, the aggregate amount for the following year increases by 20%; otherwise, the aggregate amount will remain the same. For 2026, the aggregate amount claimed for both credits exceeded the 80% threshold so the total available for 2027 increased for both.

**Fact:** 2027 cap for the scholarship credit. (PDF page 3; b-dor-sso-guidance.txt)

> Student Scholarship Tax Credit Threshold Tax Year Threshold Amount 2027 $8,640,000

**Fact:** Scholarship limit is the per-pupil average public expenditure (20-9-570). (PDF page 6; b-dor-sso-guidance.txt)

> A scholarship may not exceed the per-pupil average of total public school expenditures calculated in section 20-9-570, MCA.

**Fact:** District limit on retained innovative-program donations. (PDF page 7; b-dor-sso-guidance.txt)

> They may not retain donations that exceed either: ○ the greater of $50,000 or 15% of the PSD’s maximum general fund budget; or ○ 20% of the total aggregate credit amount ($8,640,000 in Tax Year 2027)

### B57. Student Scholarship Organization Credit (DOR web page)

- Type: agency document
- Issuing body: Montana Department of Revenue
- Date: accessed 2026-12-27
- URL: https://revenue.mt.gov/taxes/tax-credits/student-scholarship-org-credit
- Accessed: 2026-12-27
- Pinpoint: annual credit limits
- File: b-dor-sso.txt

**Fact:** 2026 limit reached 80%; 2027 limit $8,640,000.

> If at least 80% of the aggregate amount available for a year is claimed, the available amount for the next year will increase by 20%. At least 80% of the available amount for 2026 of $7,200,000 was claimed so the amount increases to $8,640,000 for 2027.

## 8. History

### B58. OPI, Understanding Montana School Finance FY 2026: History of School Finance Laws

- Type: agency document
- Issuing body: Montana Office of Public Instruction
- Date: December 2025
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/00.School%20Finance%20Home%20Page/School%20Finance%20Information/Understanding%20Montana%20School%20Finance%20FY2026.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 25-30
- File: Understanding_Montana_School_Finance_FY2026.txt

**Fact:** 1985 suit, 1988 Loble decision. (PDF page 25; Understanding_Montana_School_Finance_FY2026.txt)

> In 1985, a coalition of 64 school districts filed a lawsuit in Helena District Court claiming that the funding of the education system in Montana, guaranteed under the Montana Constitution, was unconstitutional. On January 13, 1988, the “Loble Decision” was handed down. This decision, which was challenged by the state of Montana and subsequently upheld by the Montana Supreme Court, confirmed that the State of Montana: “. . . Has failed to provide a system of quality public education granting to each student the equality of education opportunity guaranteed under Article X, Section I of Montana’s Constitution.”

**Fact:** 1989 special session H.B. 28; 1991 suits; H.B. 667; S.B. 460 and S.B. 390. (PDF page 25; Understanding_Montana_School_Finance_FY2026.txt)

> In June of 1989, a special session was called to address the problem. During that session, HB 28 was passed to solve the equity problem. HB 28 increased funding and instituted a Guaranteed Tax Base System (a mechanism designed to assist low wealth districts by subsidizing their tax base through state assistance). However, the under-funded coalition did not feel that this solved the equity problem and the funding disparity issue ended up back in District Court. The result was two additional equity lawsuits filed in 1991. Subsequent legislative action passed by HB 667 established the current method of school funding for all public-school districts in the state. It established a formula that created maximum and minimum general fund budget levels for all school districts. Each school district was required to be within that range on or before 1998. SB 460 (1999 session) and SB 390 (2001 session) expanded the capacity of districts to adopt budgets that exceed the “Maximum” level.

**Fact:** 2004 Sherlock decision; 2005, 2007, 2009, 2011 sessions. (PDF page 25; Understanding_Montana_School_Finance_FY2026.txt)

> In April 2004, the Sherlock decision in Columbia Falls v. Montana found the state share of school district spending inadequate and found that Montana’s funding formula is not reasonably related to the costs of providing a basic system of free quality public elementary and secondary schools. The state appealed the decision to the Montana Supreme Court and the Court upheld the Sherlock decision. In the 2005 legislative session, the legislature adopted a definition of a quality education and appointed a committee to study the formula and propose changes that would align it with the new definition. Also, schools received additional funding for FY 2007 from several new funding components, some which expanded the district general fund and some which were deposited as One-Time-Only payments (OTO) in the district miscellaneous programs fund. In the 2007 legislative session, the legislature provided additional funding which further expanded the district general fund and state OTO payments in the miscellaneous programs fund. In the 2009 legislative session, federal funds allocated to Montana in the American Recovery and Reinvestment Act (ARRA) were appropriated to support K-12 BASE aid in the district general fund and for federal grants to school districts for existing programs administered by the U.S. Department of Education in the miscellaneous programs fund. School districts and special education cooperatives received state OTO payments in the miscellaneous programs fund in support of deferred maintenance and energy efficiency expenditures. In the 2011 legislative session, the Pathway to Excellence Program was established to promote educational excellence in Montana's public schools through data-driven decision making and to maintain a focus on continuous improvement and increased academic achievement for public school students. The session also authorized the creation of multidistrict cooperatives, in addition to establishing new mechanisms for the distribution of oil and natural gas production taxes.

**Fact:** 2013: S.B. 175 basic entitlement, Data for Achievement, natural resource development payment. (PDF page 26; Understanding_Montana_School_Finance_FY2026.txt)

> In the 2013 legislative session, SB 175 redesigned the Basic Entitlement to provide additional resources for larger school districts. A new general fund budget component, the Data for Achievement (D4A) component, was added. The Natural Resource Development Funding (NRD) payment was established to provide a payment to each district in proportion to the district's direct state aid and to reduce local property taxes in support of general funds.

**Fact:** 2021: H.B. 143 teacher pay incentive. (PDF page 30; Understanding_Montana_School_Finance_FY2026.txt)

> HB 143 provides additional quality educator component payments for districts that meet legislative goals for competitive base pay of teachers.

**Fact:** 2017 (major maintenance) is in B37 history; 2023: H.B. 15 inflation and H.B. 203 tuition. (PDF page 30; Understanding_Montana_School_Finance_FY2026.txt)

> HB 15 amends section 20-9-306, MCA, providing inflationary increases of 2.70% for FY 2024 and 3.00% for FY 2025 for funding of base aid components.  HB 36 provides for significant enrollment increase payments based on the October enrollment count and repeals section 20-9-314, MCA.  HB 203 amends sections 20-5-320 through 20-5-324 and 20-9-141, MCA, revising out-of-district and tuition laws.

The guide mislabels its 2025-act entries as "2023" in places (claims.md). Use chapter numbers from B8 for 2025 acts.

### B59. A History of School Funding Litigation in Montana and the Legislative Response (slides)

- Type: agency document
- Issuing body: Montana Legislative Services Division
- Date: January 2021
- URL: https://archive.legmt.gov/content/Publications/fiscal/Session-2021/SubCom-E/School-Funding-Litigation-Background.pdf (saved by the courts researcher)
- Accessed: 2026-12-27
- Pinpoint: pages 4, 13, 22, 26
- File: C-lit_background_2021.txt

**Fact:** Flat grant 1935-1949; foundation program 1949-1993. (PDF page 4; C-lit_background_2021.txt)

> Flat grant formula 1935 - 1949 Local prop tax Increased reliance on prop tax State-funded flat grant State-funded flat grant $500 per teacher + 12₵ per pupil per day $500 per teacher + 12₵ per pupil per day Over time as costs increase Foundation program 1949 - 1993

**Fact:** H.B. 28, summer 1989 special session: GTB aid, county levies 45 to 55 mills, 40-mill statewide levy (the 95 mills). (PDF page 13; C-lit_background_2021.txt)

> LEGISLATIVE RESPONSE – HB 28 (SPECIAL SESSION SUMMER 1989)  Increased state share of foundation schedules  Decreased reliance on local district property taxes  Increased amount of permissive (nonvoted) taxing authority  Established Guaranteed Tax Base (GTB) aid to equalize revenue generating capacity  among districts to support district general fund; and  among counties to support countywide school retirement funds  Increased county equalization levies from 45 to 55 mills and established 40 mill statewide equalization levy (the 95 mills)  Removed coal and oil and natural gas from the property tax base and moved to production-based taxes for them

**Fact:** S.B. 424 (2003) inflation; S.B. 152 (2005) defines the basic system; S.B. 525 creates the Quality Schools Interim Committee. (PDF page 22; C-lit_background_2021.txt)

> SB 424 (2003) • Established 20-9-326 and inflationary adjustments to the basic and per-ANB entitlements • Increased state support for debt service assistance and transportation  2005 Regular session • SB 152 established 20-9-309 defining “basic system of free quality public elementary and secondary schools” and established “educationally relevant factors” that must be considered in the funding formula • Formed the Joint Select Committee on Education Funding to try and redesign Montana’s school funding formula • SB 525 created the Quality Schools Interim Committee (QSIC) to continue the select committee’s work

**Fact:** December 2005 special session: S.B. 1 four fully state-funded components; H.B. 1 facilities money. (PDF page 26; C-lit_background_2021.txt)

> 2005 December Special Session  SB 1 - Created 4 new, fully state-funded components to support BASE budgets: • Quality educator component (aka QE; about $3,300 per QE) • At-risk payment (about $5M distributed in proportion to fed Title I dollars) • Indian Ed for All (IEFA; about $22/ANB) • American Indian Achievement Gap payment (about $220/Indian student)  HB 1 • Appropriated $2.5M for a facilities condition inventory • Appropriated $23M for deferred maintenance

### B60. Helena Elementary School District No. 1 v. State, 236 Mont. 44 (1989): the 1949 foundation program

- Type: court opinion
- Issuing body: Montana Supreme Court (via Harvard Caselaw Access Project)
- Date: 1989
- URL: https://static.case.law/mont/236/html/0044-01.html
- Accessed: 2026-12-27
- Pinpoint: page *47-48
- File: C-Helena-1989-HCAP.txt

**Fact:** 1949 School Foundation Program.

> In 1949, the Montana Legislature enacted the Montana School Foundation Program.

### B61. MCA 20-9-309, basic system defined (S.B. 152, 2005) and the commission at least every 10 years

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0090/0200-0090-0030-0090.html
- Accessed: 2026-12-27
- Pinpoint: section 20-9-309
- File: b-mca-20-9-309.txt

**Fact:** Definition of the basic system.

> (2) As used in this section, a "basic system of free quality public elementary and secondary schools" means: (a) the educational program specified by the accreditation standards

**Fact:** Commission at least every 10 years.

> (5) At least every 10 years, the legislature shall form the school funding interim commission pursuant to 5-20-301 for the purpose of reassessing the state's school funding formula.

## 9. School Funding Interim Commission (2025-2026) and the 2015-2016 commission

### B62. MCA 5-20-301, school funding interim commission

- Type: statute
- Issuing body: Montana Legislature (Montana Code Annotated)
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0050/chapter_0200/part_0030/section_0010/0050-0200-0030-0010.html
- Accessed: 2026-12-27
- Pinpoint: section 5-20-301
- File: b-mca-5-20-301.txt

**Fact:** Formed 2015-2016 and each fifth interim after; duties; 2025-2026 working group. Amended by H.B. 153 (Ch. 641, L. 2025).

> (1) There is a school funding interim commission that must be formed during the 2015-2016 interim and each successive fifth interim pursuant to 20-9-309. The commission shall: (a) conduct a study to reassess the educational needs and costs related to the basic system of free quality public elementary and secondary schools; (b) if necessary, recommend to the following legislature changes

**Fact:** Membership.

> (3) The members of the commission are: (a) six members of the house of representatives, three from the majority party and three from the minority party, appointed by the speaker of the house in consultation with the house majority leader and the house minority leader; (b) six members of the senate, three from the majority party and three from the minority party, appointed by the president of the senate in consultation with the senate majority leader and the senate minority leader; (c) four members of the public to be appointed as follows: (i) two public members appointed by the speaker of the house with the consent of the house minority leader; and (ii) two public members appointed by the president of the senate with the consent of the senate minority leader; (d) the presiding officer of the board of public education or the presiding officer's designee; (e) the superintendent of public instruction or the superintendent's designee; (f) the presiding officer of the board of regents

### B63. SFIC, Funding the Basic System of Free Quality Public Elementary and Secondary Schools: final report to the 70th Legislature (REVIEW COPY)

- Type: agency document
- Issuing body: School Funding Interim Commission; Legislative Services staff
- Date: draft for review August 13, 2026
- URL: https://docs.legmt.gov/download-ticket?ticketId=9c637333-66d1-4801-8945-48a7a99675d7 (linked from https://www.legmt.gov/committees/interim/sfic/previous-materials/)
- Accessed: 2026-12-27
- Pinpoint: executive summary (pp. 4-6), background (pp. 7-12), appendix A
- File: b-sfic-finalreport.txt

**Fact:** The posted copy is a draft. (PDF page 1; b-sfic-finalreport.txt)

> FINAL REPORT TO THE 70TH MONTANA LEGISLATURE School Funding Interim Commission (SFIC) Commission Staff DRAFT For Review on 8/13/2026

**Fact:** Meetings. (PDF page 7; b-sfic-finalreport.txt)

> The 2025-26 School Funding Interim Commission (SFIC) convened for the first time on June 4, 2025, embarking on a tightly packed 15 months of exploration, discovery, and education about Montana’s K-12 school funding formula. The Commission met 13 times, for a total of 21 meeting days, in addition to 6 “roadshow” days outside of Helena, which many Commissioners were able to attend.

**Fact:** Findings and recommendations, executive summary (adequacy through facilities). (PDF page 4; b-sfic-finalreport.txt)

> Adequacy • Finding: Montana’s current BASE-level school funding is not adequate to meet the constitutional goal of “develop[ing] the full educational potential of each person” and providing equality of educational opportunity. • Recommendation: The 2027 Legislature should enact legislation envisioned by the SFIC to bring Montana’s BASE-level school funding to an adequate level, and the 2025-26 SFIC’s work should be used as the basis for a comprehensive funding formula redesign aimed at achieving adequacy and equalization. Inflation • Finding: The current inflationary mechanism has resulted in school district BASE budgets losing purchasing power during, and in the years following, periods of high inflation. • Recommendations: Revise the inflationary mechanism to: remove the 3% “cap;” minimize the “lag;” and replace the CPI metric with a composite that is less volatile. Special Education • Findings: 1. Schools’ requirement to provide special education services may affect local property taxpayers and/or other educational programs when special education funding is insufficient to cover the costs of providing services; 2. The state special education allowable cost payment has not kept pace with inflation or with the increased number of students; and 3. IEPs requiring extraordinarily high-cost services can cause budgetary strain, particularly in small districts. • Recommendations: 1. Increase and revise the state special education allowable cost payment through PD 13 – SPED COST; 2. Establish a high-cost pool through PD 10 – SPED POOL; and 3. Continue examining regionalization, cooperative boundaries, disproportionate cost reimbursement, student-based payments, and funding “weights” based on actual cost of services. Facilities • Finding: State support needs to be consistent, targeted, and flexible for the wide variety of district needs. • Recommendations: 1. Revise the Major Maintenance program through PD 11 – FAC to increase revenue into the SFTA, ensure district facility reporting, and revise the SMMA “box” calculation; and 2. Enact a bond guarantee program to give districts access to lower interest rates.

**Fact:** Governance and SFIC going forward (note "every four years"; the governance section failed the final vote, B65). (PDF page 4; b-sfic-finalreport.txt)

> Educational Governance, Coordination, and Strategic Planning • Finding: The “Phase I” / ”Constitutional Players” work needs to be continued through ongoing interagency collaboration rather than through SFIC. • Recommendation: Require EDIC and EIBC to meet jointly and convene the “Constitutional Players” at least twice each interim, through bill draft PD 10 – MEET. SFIC Going Forward • Finding: The SFIC must meet more frequently for better nimbleness and responsiveness to needs. • Recommendation: Revise the SFIC statute through PD 08 – SFIC to meet every four years, and clarify the funding formula focus of the SFIC.

**Fact:** At-risk, English learners, 6th grade, American Indian education, instructional materials. (PDF page 4; b-sfic-finalreport.txt)

> Revise and Increase At-Risk Payment • Finding: Current state support for at-risk students is among the lowest in the nation. • Recommendation: Increase the current At-Risk Payment and revise its distribution through PD 15 – AT RISK, to decouple from federal Title I funding and use actual student counts. English Language Learners (ELLs) • Finding: Montana is the only state that provides no supplemental state funding for ELLs. • Recommendation: Create a new per-ELL-student funding component through PD 11 – ELLS. Fund 6th Graders in Middle School at Same ANB Rates as 7th and 8th Graders • Finding: 6th grade students generate a lower per-ANB entitlement than their 7th and 8th grade classmates. • Recommendation: Revise the per-ANB entitlement through PD 12 – ANB6 to fund 6th in parity with 7th and 8th graders. American Indian Education • Findings: 1. State support for Indian Education For All (IEFA) is insufficient for low-population schools; and 2. State support for the American Indian Achievement Gap (AIAG) payment is insufficient for closing the educational achievement gap between American Indian students and non-Indian students. • Recommendations: 1. Increase the minimum IEFA payment to $1000/district, through PD 08 – IEFA; 2. Increase the AIAG payment to $750 per identified student, through PD 09 – AIAG; 3. Reevaluate the IEFA program and district spending to ensure objectives are being met; and 4. Consider moving IEFA funding into a specialized fund. High-Quality Instructional Materials (HQIM) • Finding: High-performing education systems ensure access to world-class instructional materials. • Recommendation: Create a state program through PD 16 – HQIM to support district access to HQIMs and accompanying professional development.

**Fact:** Simplification, redesign, data, mental health, ANB, isolation. (PDF page 5; b-sfic-finalreport.txt)

> Simplification of the Current Funding Formula • Finding: While some sophistication is necessary, Montana’s formula has some unnecessary complexities. • Recommendation: Prioritize reducing, rather than increasing, complexity when revising the formula. Redesigning Montana’s School Funding Formula • Finding: Montana’s school funding formula needs a more thorough redesign. • Recommendation: Using the work of the 2025-2026 SFIC, future SFICs and legislatures must consider: the foundation formula design; components that address fixed costs, incurred by districts of all sizes and circumstances, of providing education; and moving money that has “strings attached” into funds designed for granular accountability. Data Systems • Finding: Montana’s school and student data systems need to be improved. • Recommendations: 1. Modernize/integrate school and student data systems; 2. Review and update the chart of accounts; 3. Avoid opacity when providing school districts with greater flexibility (LEG); and 4. Ensure meaningful data sharing between state agencies Student Mental Health • Finding: Students report increasing rates of sadness, hopelessness, and feeling unsafe at school. • Recommendations: 1. Devote budget and staffing resources to continue efforts to understand and support mental health; and 2. Define the state’s and state entities’ roles in addressing student mental health. Average Number Belonging (ANB) Generally and as a Proxy for Costs • Finding: The term “average number belonging” or “ANB” in Montana’s current formula adds complexity, and should not be used as a proxy for educational costs. • Recommendation: Define a term to mean full-time equivalent student count, and find a different proxy for certain educational costs. Geographic Isolation / Non-isolation • Finding: Montana’s funding formula makes little distinction between all small schools and districts and those small schools and districts that are isolated and necessary. • Recommendation: Examine the school and district isolation and non-isolation definition and funding mechanisms, and ensure adequate funding for small, isolated, and necessary schools.

**Fact:** Fiscal estimates are staff estimates, not fiscal notes. (PDF page 6; b-sfic-finalreport.txt)

> PLEASE NOTE THAT THIS INFORMATION IS PROVIDED FOR REFERENCE ONLY AND DOES NOT REPRESENT A “FISCAL NOTE” THAT WOULD BE PROVIDED DURING THE LEGISLATIVE PROCESS.

**Fact:** 2005 adequacy study and the 2015-2016 commission in brief. (PDF page 15; b-sfic-finalreport.txt)

> The 2005 Quality Schools Interim Committee (QSIC) contracted for an adequacy study,8 and the four methodologies used produced a wide range of increased funding requirements. The 2015-2016 SFIC did not conduct any sort of cost study, as the SFIC was not provided the necessary appropriation to contract for one, and instead decided to focus on exploring what seemed to be the areas of greatest concern with the funding formula at the time.

**Fact:** H.B. 153 additions to membership. (PDF page 11; b-sfic-finalreport.txt)

> • expanded the 2025-2026 Commission’s mission (see “Phase I and IEEWG” section of this report); • provided aspirational goals for changes to the funding formula; and • modified the Commission’s membership to add: o the presiding officer of the Board of Public Education (or designee); o the Superintendent of Public Instruction (or designee); o the presiding officer of the Board of Regents (or designee); and o the Governor (or designee).

**Fact:** Appointment note (member list follows in appendix A). (PDF page 77; b-sfic-finalreport.txt)

> Pursuant to House Bill No. 153, Commission members were appointed from both legislative chambers, and other entities, prior to May 1, 2025.

Members listed in appendix A: Senators Beard, Fern (replacing Windy Boy), Mandeville, Morigeau, Novak, Vinton; Representatives Bedey (Chair), Matthews (Vice Chair), Barker, Deming, Muszkiewicz, Romano; public members Burnett, Potter, Schreiber, Waterman; also Christian, Bhatt (replacing Rachel Green), Hedalen, Tharp. Read appendix A in the file for each one's seat. The review copy says "every four years" in the executive summary; its "SFIC going forward" section (PD 08) should be read for the schedule, which says reconvene in the 2027-2028 interim and then every 6 years: conflict inside the document. The 2015-2016 commission's own final report is in part C (C11).

### B64. SFIC draft finding and recommendation on adequacy

- Type: agency document
- Issuing body: School Funding Interim Commission
- Date: August 2026 meeting
- URL: https://docs.legmt.gov/download-ticket?ticketId=f86a85bb-5f12-48c7-a7e6-74687b417e81
- Accessed: 2026-12-27
- Pinpoint: whole document
- File: b-sfic-adequacy.txt

**Fact:** Finding and recommendation; the words "shortfall" are the commission's. (PDF page 1; b-sfic-adequacy.txt)

> Commission finding: Based on the results of the commission’s adequacy study, and consistent with other indicators revealed during its work, the present school funding formula’s “base amount for school equity” (BASE) for school district general funds is not adequate to meet the requirements set forth in Article X, Section 1, of the Montana Constitution. Per the adequacy study, the BASE funding gap stands at approximately $433 million (for FY 2026). A portion of that gap currently is being bridged by $220 million in revenue from other sources, primarily over-BASE levies, leaving a net shortfall of $213 million. Commission recommendation: In the short run, the Legislature should close the $213 million funding shortfall by adopting recommendations included in this report to increase BASE funding while leaving over-BASE components of the current funding formula in place. However, this move alone is not sufficient to ensure equalization requirements are met. Going forward, the Commission’s research and findings should serve as the basis for a comprehensive redesign of the formula for calculating the BASE-level funding needed to achieve both adequacy and equalization.

Review wording. The motion to include the adequacy finding carried 12-8 (B65).

### B65. SFIC minutes, August 13, 2026: votes on the final report

- Type: agency document
- Issuing body: School Funding Interim Commission
- Date: August 13, 2026
- URL: https://docs.legmt.gov/download-ticket?ticketId=f6bc46ee-d725-4a28-b820-cff18dc40f3a
- Accessed: 2026-12-27
- Pinpoint: motions and votes
- File: b-sfic-minutes-aug13.txt

**Fact:** Adequacy finding. (PDF page 3; b-sfic-minutes-aug13.txt)

> moved to accept the adequacy finding as part of the final commission report.

**Fact:** Adequacy vote. (PDF page 3; b-sfic-minutes-aug13.txt)

> 00:09:25 Carried 12 - 8 by roll call vote

**Fact:** Governance section with PD 10 - MEET. (PDF page 5; b-sfic-minutes-aug13.txt)

> moved to adopt the language in the “educational governance, coordination, and strategic planning” section

**Fact:** It failed (nine names voting yes). (PDF page 6; b-sfic-minutes-aug13.txt)

> 00:55:27 Failed 11 - 9 by roll call vote with Comm’r Clayton Christian, Rep. Brad Barker, Rep. David Bedey, Rep. Eric Matthews, Rep. Luke Muszkiewicz, Rep. Melissa Romano, Sen. Dave Fern, Sen. Jacinda Morigeau, Sen. Sara Novak voting yes.

**Fact:** PD 09 - AIAG motion. (PDF page 9; b-sfic-minutes-aug13.txt)

> moved to adopt PD 09 - AIAG as a recommendation.

**Fact:** It failed. (PDF page 9; b-sfic-minutes-aug13.txt)

> 01:58:43 Failed 11 - 9 by roll call vote with Comm’r Martha Potter, Comm’r Tim Tharp, Comm’r Mike Waterman, Rep. Erik Matthews, Rep. Luke Muszkiewicz, Rep. Melissa Romano, Sen. Dave Fern, Sen. Jacinda Morigeau, Sen. Sara Novak voting yes.

**Fact:** Report as a whole. (PDF page 13; b-sfic-minutes-aug13.txt)

> moved to accept the report as a whole.

**Fact:** Vote on the whole. (PDF page 13; b-sfic-minutes-aug13.txt)

> 03:06:26 Carried 13 - 7 by roll call vote

So the review copy still lists PD 10 - MEET (governance) and the AIAG $750 increase, but both motions failed; no commission bill for either appears among the 2027 drafts (B67). The adopted report text was not found. Other votes: inflation with PD 09 - INFL 14-6; PD 10 SPED POOL 19-1; PD 13 SPED COST 16-4; facilities with PD 11 MMA 15-5; SFIC going forward with PD 08 16-4; at-risk section 17-3 and PD 15 14-6; ELL 15-5; 6th grade 14-6; PD 08 IEFA 16-4; American Indian education section 17-3; HQIM 13-6.

### B66. SFIC previous materials: every posted meeting document

- Type: agency document
- Issuing body: Montana Legislature
- Date: accessed 2026-12-27
- URL: https://www.legmt.gov/committees/interim/sfic/previous-materials/
- Accessed: 2026-12-27
- Pinpoint: full link list in the saved file b-sfic-doclist.txt (title | URL, one per line, about 260 lines)
- File: b-sfic-doclist.txt

**Fact:** Final report entry.

> Final Report (Review Copy) | https://docs.legmt.gov/download-ticket?ticketId=9c637333-66d1-4801-8945-48a7a99675d7

**Fact:** Consultant adequacy study posted.

> APA MT SSD Study Report | https://docs.legmt.gov/download-ticket?ticketId=5c82da92-50df-4a1e-9add-2afdfe27f9a3

## 10. What to watch: session opening January 4, 2027

### B67. Bill service, session 20271: school funding bills and drafts (selection)

- Type: bill
- Issuing body: Montana Legislature (bill service)
- Date: pulled 2026-12-27
- URL: https://bearbeta.legmt.gov/bills/v1/bills/filter (POST); public pages https://bills.legmt.gov/
- Accessed: 2026-12-27
- Pinpoint: saved list b-bills-20271.txt (97 school-related drafts selected by title). Request-by id 43 = SFIC, 4 = Education Interim Committee. Nothing here is law.
- File: b-bills-20271.txt

**Fact:** LC0547.

> LC0547 | HB | 79 | Revise school funding laws to modify the inflationary adjustment | (H) Referred to Committee

**Fact:** LC0548.

> LC0548 | HB | 31 | Create special education extraordinary costs program | (H) Referred to Committee

**Fact:** LC0549.

> LC0549 | SB | 27 | Revise special education finance laws to increase total SPED allocation | (S) Hearing

**Fact:** LC0550.

> LC0550 | HB | 138 | Generally revise laws related to school facilities | (H) Introduced

**Fact:** LC0551.

> LC0551 | HB | 29 | Revise school funding interim commission statutory requirements and review timeline | (H) Referred to Committee

**Fact:** LC0552.

> LC0552 | SB | 67 | Revise at-risk student payment calculation and distribution | (S) Hearing

**Fact:** LC0553.

> LC0553 | HB | 30 | Establish funding for students with limited English proficiency | (H) Referred to Committee

**Fact:** LC0554.

> LC0554 | HB | 161 | Provide funding for 6th graders at high school ANB rate | (H) Introduced

**Fact:** LC0555.

> LC0555 | SB | 48 | Increase minimum Indian education for all funding to a district | (S) Hearing Canceled

**Fact:** LC0556.

> LC0556 | HB | 78 | Implement high-quality instructional materials in curriculum and instruction | (H) Referred to Committee

**Fact:** LC0537.

> LC0537 | SB | 43 | Provide funding for special education students up to age 22 | (S) Hearing

**Fact:** LC0538.

> LC0538 | SB | 44 | Generally revise school finance laws for transportation rates and GTB multiplier | (S) Hearing

**Fact:** LC0539.

> LC0539 | HB | 166 | Revise school funding laws related to advanced opportunity aid distribution | (H) Introduced

**Fact:** LC0675.

> LC0675 | HB | 15 | Implement K-12 inflation adjustments | (H) Introduced

**Fact:** LC0260.

> LC0260 | SB | 3 | Sunset or reapprove existing voter approved levies | (S) Referred to Committee

**Fact:** LC0261.

> LC0261 | SB | 85 | Require bond questions to be on even-year general elections | (S) Hearing

**Fact:** LC1838.

> LC1838 | - | - | Eliminate countywide BASE levies and return to school district BASE levies | (LC) Draft in Input/Proofing

**Fact:** LC2188.

> LC2188 | - | - | Generally revise student scholarship organization tax credit | (LC) Drafter Assigned

**Fact:** LC4663.

> LC4663 | - | - | Revise community choice schools act | (LC) Drafter Assigned

**Fact:** LC4622.

> LC4622 | - | - | Revise laws related to charter schools | (LC) Drafter Assigned

**Fact:** LC1689.

> LC1689 | - | - | Generally revise ANB funding laws | (LC) Drafter Assigned

**Fact:** LC2258.

> LC2258 | - | - | Revising school equalization taxation | (LC) Drafter Assigned

**Fact:** LC4604.

> LC4604 | - | - | Establish a school equalization mills protection act | (LC) Draft On Hold

**Fact:** LC4361.

> LC4361 | - | - | Transfer general fund to school facilities trust | (LC) Drafter Assigned

**Fact:** LC0546.

> LC0546 | - | - | Implement and clarify STARS act | (LC) Draft On Hold

### B68. Governor's 2029 Biennium Executive Budget, Section E (Office of Public Instruction, Local Education Activities)

- Type: agency document
- Issuing body: Governor's Office of Budget and Program Planning
- Date: 2029 biennium; released before the January 2027 session
- URL: https://gov.mt.gov/_docs/budget_budget2029/SectionE.pdf (from https://budget.mt.gov/Budgets)
- Accessed: 2026-12-27
- Pinpoint: pages E-6 to E-8
- File: b-bud29-SectionE.txt

**Fact:** Program totals: base, FY 2028, FY 2029. (PDF page 5; b-bud29-SectionE.txt)

> Total Funds $1,330,834,404 $83,877,391 $1,414,711,795 $128,805,740 $1,459,640,144

**Fact:** Proposed change packages (GF and total columns). (PDF page 5; b-bud29-SectionE.txt)

> PL - 901 - Increase - K-12 BASE Aid Inflationary 29,990,887 29,990,887 61,565,525 61,565,525 PL - 902 - Increase At Risk Payment Inflationary 193,138 193,138 396,006 396,006 PL - 903 - SMMA Funding 2,426,146 2,426,146 2,771,524 2,771,524 PL - 905 - Transportation Adjustment (3,000,000) (3,000,000) (3,000,000) (3,000,000) PL - 906 - Transformational Learning Funding (2,563,590) (2,563,590) (2,563,590) (2,563,590) PL - 907 - Advanced Opportunities Funding 1,345,930 1,345,930 1,505,773 1,505,773 PL - 908 - School Foods Match 20,000 20,000 20,000 20,000 PL - 909 - In-state Treatment Funding 1,190,000 1,190,000 1,190,000 1,190,000 PL - 910 - National Board Certified Teachers 100,000 100,000 100,000 100,000 PL - 912 - GTB Adjustments - HB 483 0 54,400,000 0 67,650,000 PL - 913 - State Share Revenue - HB 483 (11,100,000) 0 (22,600,000) 0 PL - 914 - SEPTR Adjustment 25,779,000 0 40,376,000 0 Total Present Law Adjustments $44,381,511 $84,102,511 $79,761,238 $129,635,238 New Proposals NP - 904 - Debt Service Assistance Authority 0 1,000,000 0 1,000,000 NP - 911 - SPED 19-21 yr olds in Base Aid 400,000 400,000 400,000 400,000 NP - 915 - SMMA Adjustment (11,551,120) (11,551,120) (11,896,498) (11,896,498) NP - 916 - SMMA SSR Adjustment 0 9,426,000 0 9,167,000 NP - 917 - Cell Phone Free Schools (BIEN/OTO) 500,000 500,000 500,000 500,000 NP - 918 - Business Equipment Tax Adjustment 910,000 0 1,180,000 0

**Fact:** Inflation: 2.93% FY 2028 and 2.99% FY 2029. (PDF page 6; b-bud29-SectionE.txt)

> This change package is for a general fund increase of $29.9 million in FY 2028 and $61.5 million in FY 2029 for BASE Aid inflationary increases for the basic entitlement, per-ANB entitlement, the quality educator payment, the Indian education for all payment, data for achievement payment, special education allowable cost payment and the American Indian achievement gap payment. This request includes funding for both change in enrollment (ANB) and the inflation calculated per 20-9-326, MCA, of 2.93% in FY 2028 and 2.99% in FY 2029, to the statutory funding rates in 20-9-306, MCA.

**Fact:** H.B. 483 increases from the 95 mills. (PDF page 7; b-bud29-SectionE.txt)

> This request increases state special revenue by $54.4 million in FY 2028 and $67.6 million in FY 2029 to account for state equalization aid account (SEPTR/95 mills) revenue as the result of implementation of HB 483 from the 2025 Legislative Session. Increases to the percentages of basic and per-ANB entitlements and increases to the multiplier used to calculate the statewide elementary and high school guaranteed tax base ratios result in an increase in funding for state equalization aid.

### B69. Governor's 2029 budget letter and OBPP supplemental requests

- Type: agency document
- Issuing body: Office of the Governor; OBPP
- Date: 2029 biennium budget
- URL: https://gov.mt.gov/_docs/budget_budget2029/GovernorsLetter2029BExecutiveBudget.pdf ; https://gov.mt.gov/_docs/budget_budget2029/OBPPREF.pdf
- Accessed: 2026-12-27
- Pinpoint: letter; supplemental appropriations
- File: b-bud29-GovernorsLetter2029BExecutiveBudget.txt, b-bud29-OBPPREF.txt

**Fact:** Governor's statement. (PDF page 1; b-bud29-GovernorsLetter2029BExecutiveBudget.txt)

> We also keep our commitments to Montanans across our state by fully funding public education and public safety.

**Fact:** OPI supplemental for FY 2027: $25.692 million. (PDF page 6; b-bud29-OBPPREF.txt)

> The Office of Public Instruction requests a supplemental appropriation of $25.692 million to cover necessary and unbudgeted expenditures.

**Fact:** BASE Aid part, $21.25 million. (PDF page 6; b-bud29-OBPPREF.txt)

> The supplemental request of $21.25 million for BASE Aid is driven by unanticipated variations in taxable valuations, changes to GTB include annual fluctuations in non-levy revenues and fund balance reappropriation.

**Fact:** School facilities trust top-off proposal. (PDF page 7; b-bud29-OBPPREF.txt)

> Top off School Facilities Trust - This legislation proposes to transfer general fund to the school facilities trust to bring the trust to its statutory cap of $300M. The anticipated transfer amount is $13M.

## Not found

- Special session 2025-2026: the bill service session list holds only the 2025 regular session (sine die 2025-04-30) and the 2027 regular session; no special session appears (sess list at bearbeta.legmt.gov/legislators/v1/sessions; not saved as a quotable file).
- Enrolled texts of 2023 H.B. 549, 562, 393, 587 (bill document service returns 404; archive.legmt.gov billpdf path 404). Chapter numbers come from MCA histories (510, 513, 616, 772).
- Session-law texts before 2025 (H.B. 28 of 1989, H.B. 667, S.B. 152, S.B. 1 and H.B. 1 of December 2005, S.B. 175, H.B. 143): not fetched; rely on the OPI and Legislative Services histories (B58, B59).
- The 2007 special session act (S.B. 2, May 2007, full-time kindergarten ANB) appears only in C-sfc_2016.txt (part C).
- Adopted (post-August 13) SFIC final report: only the review copy is posted. Provisional bill drafts and the consultant (APA) study were not opened.
- DOR's own 2023 memo setting out 77.9 mills (the figure is from B11).
- Counts of education savings account students; any operating community choice school.
- School bond election statutes (MCA title 20, chapter 9, part 4) and permissive/voted general fund election statute were not fetched by me.
- OPI pages for community choice and charter schools returned 404. No site refused a request (no 403/429).

## Conflicts

1. Community choice act number: LFD says H.B. 462 (2023) (B14); OPI says H.B. 562 (B55).
2. SFIC review copy: executive summary says the commission should meet every four years; the body text of the same draft describes a six-year cycle. Governance (PD 10 - MEET) and AIAG (PD 09) recommendations appear in the review copy although both motions failed 11-9 (B65).
3. 15-10-420 inflation wording: H.B. 483 as enrolled differs from the current MCA ("not to exceed 4%"), which later 2025 acts amended. Use the MCA.
4. H.B. 2 printed K-12 BASE Aid line precedes coordination adjustments; LFD totals are the whole program after the session (B14, B15).
5. 20-10-145(1) states the state transportation share as three-fourths of rate amounts or one-half of the budget; 20-10-144(2)(a) divides the smaller of schedule amount or budget by 4 and gives the state three-fourths (B32, B33). Both are current MCA text.
6. NCES state share 39.4% (FY 2024) and Shanker 40.1% (2022-23) differ by year and measure.
7. OPI December 2025 guide cites MCA 20-9-534, repealed in 2025, and labels some 2025 acts as 2023.
8. H.B. 231 and S.B. 542 both amend 15-6-134; quote the MCA for rates. DOR's 2025 and 2026 pages give different brackets by tax year.

---

# Montana, part C: constitution and court cases on school funding

Gathered 2026-12-27. Today's date: 2026-12-27. Quotes are verbatim from the saved texts; Harvard Caselaw Access Project (HCAP) page breaks appear as `*46` inside some quotes. Text from scanned or numbered-line court filings may carry line numbers.

## Summary: what courts have and have not ordered

- Two Montana Supreme Court merits decisions held the school funding system unconstitutional: Helena Elementary (1989, equality of educational opportunity, C4) and Columbia Falls (2005, basic system of free quality schools, C8). Neither set a dollar amount or a state share. Both left the remedy to the Legislature.
- The last ruling found on the funding system's adequacy is the district court order of December 15, 2008, which declined any supplemental relief (C9). No appeal of it was found. A separate taxpayer challenge was held no longer justiciable in 2006 (C10).
- On statewide school mills the Supreme Court upheld a statewide levy (1974, C3) and ordered counties to levy the mills as the Department of Revenue calculates them (2023, C13).
- No court ruling was found that orders a funding level, and none on the 2025 teacher pay act or the countywide BASE levy (see Not found).
- Pending or unresolved on 2026-12-27 (as far as sources reach): education savings accounts appeal (C19-C21, C31); community choice schools (C17-C18, last official status October 2025 and an undated Board of Public Education page); Indian education settlement awaiting or just past final approval (C15-C16); Senate Bill 542 property tax suits (C22-C23).

## Constitution


### C1. Montana Constitution, article X, section 1 (educational goals and duties)
- Type: statute (constitution), official code compilation
- Issuing body: Montana Legislature, Montana Code Annotated 2025
- Date: 1972 constitution; 2025 code
- URL: https://mca.legmt.gov/bills/mca/title_0000/article_0100/part_0010/section_0010/0000-0100-0010-0010.html (accessed 2026-12-27)
- Pinpoint: art. X, sec. 1(1)-(3)
- File: const_0010.txt

**Fact:** Goal and guarantee, subsection (1).
> (1) It is the goal of the people to establish a system of education which will develop the full educational potential of each person. Equality of educational opportunity is guaranteed to each person of the state.


**Fact:** American Indian cultural heritage, subsection (2).
> (2) The state recognizes the distinct and unique cultural heritage of the American Indians and is committed in its educational goals to the preservation of their cultural integrity.


**Fact:** Basic system of free quality schools; state share, subsection (3).
> (3) The legislature shall provide a basic system of free quality public elementary and secondary schools. The legislature may provide such other educational institutions, public libraries, and educational programs as it deems desirable. It shall fund and distribute in an equitable manner to the school districts the state's share of the cost of the basic elementary and secondary school system.


### C2. Montana Constitution, article X, sections 2, 3, 5, 6 and 8
- Type: statute (constitution), official code compilation
- Issuing body: Montana Legislature, Montana Code Annotated 2025
- Date: 1972 constitution; 2025 code
- URL: https://mca.legmt.gov/bills/mca/title_0000/article_0100/part_0010/sections_index.html (each section has its own page) (accessed 2026-12-27)
- Pinpoint: art. X, secs. 2, 3, 5, 6, 8
- File: const_0020.txt, const_0030.txt, const_0050.txt, const_0060.txt, const_0080.txt

**Fact:** Section 2, what makes up the public school fund.
> Section 2. Public school fund. The public school fund of the state shall consist of: (1) Proceeds from the school lands which have been or may hereafter be granted by the United States, (2) Lands granted in lieu thereof, (3) Lands given or granted by any person or corporation under any law or grant of the United States, (4) All other grants of land or money made from the United States for general educational purposes or without special purpose, (5) All interests in estates that escheat to the state, (6) All unclaimed shares and dividends of any corporation incorporated in the state, (7) All other grants, gifts, devises or bequests made to the state for general educational purposes.


**Fact:** Section 3, fund inviolate.
> Section 3. Public school fund inviolate. The public school fund shall forever remain inviolate, guaranteed by the state against loss or diversion.


**Fact:** Section 5(1), 95 percent of fund income apportioned to districts.
> Section 5. Public school fund revenue. (1) Ninety-five percent of all the interest received on the public school fund and ninety-five percent of all rent received from the leasing of school lands and all other income from the public school fund shall be equitably apportioned annually to public elementary and secondary school districts as provided by law.


**Fact:** Section 5(2), 5 percent returns to the fund.
> (2) The remaining five percent of all interest received on the public school fund, and the remaining five percent of all rent received from the leasing of school lands and all other income from the public school fund shall annually be added to the public school fund and become and forever remain an inseparable and inviolable part thereof.


**Fact:** Section 6, no aid to sectarian schools.
> Section 6. Aid prohibited to sectarian schools. (1) The legislature, counties, cities, towns, school districts, and public corporations shall not make any direct or indirect appropriation or payment from any public fund or monies, or any grant of lands or other property for any sectarian purpose or to aid any church, school, academy, seminary, college, university, or other literary or scientific institution, controlled in whole or in part by any church, sect, or denomination. (2) This section shall not apply to funds from federal sources provided to the state for the express purpose of distribution to non-public education.


**Fact:** Section 8, local trustees.
> Section 8. School district trustees. The supervision and control of schools in each school district shall be vested in a board of trustees to be elected as provided by law.


## Court cases


### C3. State ex rel. Woodahl v. Straub, 164 Mont. 141, 520 P.2d 776 (1974), via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: February 6, 1974; rehearing denied April 24, 1974
- URL: https://static.case.law/mont/164/html/0141-01.html (accessed 2026-12-27)
- Pinpoint: 164 Mont. at 147-154
- File: C-Woodahl-1974.txt

Who sued: the Attorney General and the Department of Revenue, against Fallon County officials who withheld school tax money. Vote: five justices, no dissent. Held: the school levies of Chapter 355, Laws of 1973 are state taxes and are facially valid. Not decided: the program as applied, or the 7 percent budget limit as applied.


**Fact:** The levy required of counties was a state tax. (at 147)
> It is clear that a tax imposed by state law and levied uniformly on all property within a state is a state rather than a local tax.


**Fact:** State may fund its share with a statewide property tax. (at 148-149)
> The only mandate *149contained in Art. X, Sec. 1(3), Montana Constitution 1972, is that the legislature fully fund the state’s share of the cost of basic education. It is silent as to the means the legislature may employ for this purpose.


**Fact:** Held valid on its face; county treasurer ordered to remit. (at 154)
> This opinion'constitutes a judgment that Chapter 355 is constitutionally valid on its face. Therefore, defendant Silver Roth, County Treasurer of Fallon County, is ordered to remit forthwith to the state those monies collected under authority of Chapter 355.


**Fact:** As-applied challenge left open. (at 154)
> Accordingly, while not foreclosing a consideration of the foundation program and the budget limitations of Chapter 355 as applied, we hold that on its face the program is a rational method of providing the required basic public education.


### C4. Helena Elementary School District No. 1 v. State, 236 Mont. 44, 769 P.2d 684 (1989), with the January 4, 1990 Supplement and Amendment, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: February 1, 1989; supplement January 4, 1990
- URL: https://static.case.law/mont/236/html/0044-01.html (accessed 2026-12-27)
- Pinpoint: 236 Mont. at 46-62
- File: C-Helena-1989-HCAP.txt

Who sued: Helena and Billings elementary and high school districts and others; the Montana Education Association intervened. Vote: opinion by Justice Weber, joined by the Chief Justice and five justices; Justice Sheehy also concurred separately (attorney fees). No dissent.


**Fact:** The challenge concerned the 1985-86 system. (at 46)
> In this action for declaratory judgment, plaintiffs challenge the constitutionality of the 1985-86 method of funding public elementary and secondary schools in the State of Montana. The District Court for the First Judicial District, Lewis and Clark County, ruled in its primary holding that the system of funding violated the 1972 Montana Constitution.


**Fact:** Spending disparities shown. (at 48)
> The evidence established great differences in the wealth of the various school districts and, more significantly, established disparities of spending per pupil as high as 8 to 1 in comparisons between similarly-sized school districts.


**Fact:** Equality of educational opportunity binds all branches. (at 53)
> We specifically conclude that the guarantee of equality of educational opportunity applies to each person of the State of Montana, and is binding upon all branches of government whether at the state, local, or school district level.


**Fact:** Holding. (at 55)
> We conclude that as a result of the failure to adequately fund the Foundation Program, forcing an excessive reliance on permissive and voted levies, the State has failed to provide a system of quality public education granting to each student the equality of educational opportunity guaranteed under Art. X, § 1, Mont. Const. We specifically affirm that portion of the District Court’s conclusion of Law 17 which holds that the spending disparities among the State’s school districts translate into a denial of equality of educational opportunity. We hold that the 1985-86 system of funding public elementary and secondary schools in Montana is in violation of Article X, Section 1 of the Montana Constitution.


**Fact:** Not decided: equal protection, and whether education is a fundamental right. (at 55)
> Because we have concluded that the school funding system is unconstitutional under Art. X, § 1, Mont. Const., we do not find it necessary to consider the equal protection issue. We therefore make no decision with regard to the findings of fact and conclusions of law relating to the equal protection of the law analysis of the District Court, and in particular do not rule upon the determination by the District Court that education is a fundamental right.


**Fact:** Not ordered: state or local percentages. (at 55)
> Several of the parties suggested that in the event we concluded the school funding was unconstitutional, we should spell out the percentages which are required on the part of the State under the Foundation Program and for the districts under the voted levy system. We are not able to reach that type of conclusion.


**Fact:** American Indian education must be addressed in school funding. (at 58)
> That provision establishes a special burden in Montana for the education of American Indian children which must be addressed as a part of the school funding issues.


**Fact:** Legislature acted in a special session; effective date delayed by orders of June 30 and July 17, 1989. (at 60)
> The Montana Legislature was unable to enact a new law with regard to school funding during the regular 1989 session. A special session was required. On June 30 and July 17, 1989, this Court issued Orders delaying the effective date of the ruling of unconstitutionality and specifically advised that remittitur shall not issue until the specific Order of this Court. Extensive legislation with regard to the funding of Montana public schools was subsequently enacted by the Legislature and approved by the Governor.


**Fact:** 1990 supplement delayed the effective date to July 1, 1991. (at 61)
> The effective date of our February 1, 1989, Opinion, as supplemented and amended herein, is hereby delayed until July 1, 1991, and on that date the holdings of this Opinion shall become fully in effect for all purposes.


**Fact:** 1990: the Supreme Court gave up jurisdiction; any new challenge needed a new suit. It did not dismiss a case on the merits. (at 61)
> We decline to retain jurisdiction in this matter. The legislative changes in 1989 and 1991 will require new and different proof on the part of any parties challenging the same. We conclude that should such action be necessary, it can be presented in a new and separate court action.


### C5. Helena Elementary School District No. 1 v. State, Cause No. ADV-85-370, Opinion and Order (trial court, Judge Henry Loble)
- Type: court opinion (trial court; scanned copy on the Legislature site, machine-read text with errors)
- Issuing body: Montana First Judicial District Court, Lewis and Clark County
- Date: 1988 (date line garbled in the scan; open the PDF to confirm)
- URL: https://archive.legmt.gov/content/Publications/fiscal/Education/Helena-Elementary-Decision.pdf (accessed 2026-12-27)
- Pinpoint: order paragraphs 1-3, pp. 125-126 (PDF p. 143)
- File: C-Helena-Elementary-Decision.txt

The court's own document, but the text layer is poor. Use the Supreme Court opinion (C4) for quotes where possible. Sheridan County taxpayers, Hays-Lodge Pole districts and others intervened as defendants.


**Fact:** The trial court gave the Legislature until October 1, 1989.
> in order Eo provide che Legislature with the opportunity to searcki for and Preseng an equitable system of school financing in chis State, this decision will becooe effective uPon October


### C6. A History of Legal Challenges to Public School Funding, Part 1 (memorandum to the Education and Local Government Interim Committee), and A History of School Funding Litigation in Montana (2021 slides)
- Type: agency document
- Issuing body: Montana Legislative Services Division (Dan Whyte, staff attorney); slides posted for a 2021 legislative subcommittee
- Date: September 15, 2011; 2021
- URL: https://archive.legmt.gov/content/Publications/fiscal/Education/History%20of%20Education%20Case%20Law.pdf ; https://archive.legmt.gov/content/Publications/fiscal/Session-2021/SubCom-E/School-Funding-Litigation-Background.pdf (accessed 2026-12-27)
- Pinpoint: memo pp. 4-5; slides 13-15
- File: C-caselaw_memo.txt, C-lit_background_2021.txt

This is the source for the 1990s suits. No published opinion on their merits was found.


**Fact:** 1989 special session response.
> The Legislature was unable to enact a law with regard to school funding during the 1989 Legislative Session. However, the Legislature passed HB 28 during a special session in the summer of 1989.


**Fact:** 1991 suits by the Helena coalition and by the Montana Rural Education Association.
> Despite several changes made to school funding through HB 28, the funding system was challenged again in August 1991, nearly the same plaintiff coalition as the initial Helena Elementary case filed a new action in district court. Thirty-five elementary districts and 30 secondary school districts, representing 40% of Montana's student population sued arguing that substantial disparities still existed. Additionally, the Montana Rural Education Association filed its own suit.


**Fact:** HB 667 (1993) and dismissal.
> During the 1993 Legislative Session, in reaction to the lawsuits, HB 667 was passed. In order to equalize school funding, HB 667 limited expenditure disparities to 25% from lowest to highest spending districts. The bill also recognized school district size and education costs as educationally-relevant reasons for the expenditure disparities. As a result of the passage of HB 667, the pending lawsuits were dismissed.


**Fact:** HB 28 changes, including the 95 mills.
> Increased state share of foundation schedules  Decreased reliance on local district property taxes  Increased amount of permissive (nonvoted) taxing authority  Established Guaranteed Tax Base (GTB) aid to equalize revenue generating capacity  among districts to support district general fund; and  among counties to support countywide school retirement funds  Increased county equalization levies from 45 to 55 mills and established 40 mill statewide equalization levy (the 95 mills)  Removed coal and oil and natural gas from the property tax base and moved to production-based taxes for them


**Fact:** "Helena II": tried in January 1993, no ruling because HB 667 passed.
> Helena Elementary School District and the Montana Rural Education Association each filed suit against the state in 1991, alleging that the Legislature had failed to fix the unconstitutional elements at issue in Helena I when it passed HB 28. The cases went to trial in January 1993, but before the District Court could issue its ruling, the Legislature passed HB 667, which was an overhaul of many of the elements of the school funding system that hadn't been fixed with HB 28. Because of the enactment of HB 667, the court declined to rule on the issues presented at trial, which were argued based on "the now defunct House Bill 28".


Conflict in wording: the 2011 memo says the pending suits "were dismissed"; the slides say the district court "declined to rule" on the issues tried. A "underfunded school districts" coalition was not found by that name; the memo describes "nearly the same plaintiff coalition as the initial Helena Elementary case".


### C7. Columbia Falls Elementary School District No. 6 v. State, Cause No. BDV-2002-528, Findings of Fact, Conclusions of Law and Order (Judge Jeffrey Sherlock)
- Type: court opinion (trial court; unsigned-date copy on the Legislature site)
- Issuing body: Montana First Judicial District Court, Lewis and Clark County
- Date: April 2004 (the 2008 order gives April 15, 2004)
- URL: https://archive.legmt.gov/content/Publications/fiscal/Education/CF-decision-I.pdf (accessed 2026-12-27)
- Pinpoint: findings 191-199; conclusions 2, 8-10, 15 (pp. 52-58)
- File: C-CF-decision-I.txt

The court's own document. Plaintiffs: six communities' districts, MEA-MFT, Montana School Boards Association, Montana Rural Education Association, School Administrators of Montana, parents.


**Fact:** No definition of the basic system or state share percentage set. (finding 191)
> 191. This Court does not find it necessary or proper to define or specifically determine the components of a “basic system of free quality public elementary and secondary schools.” Also, it is unnecessary to declare a specified percentage that would be sufficient to satisfy the State's share of the cost of this system.


**Fact:** Basic system costs go beyond the general fund. (finding 192)
> 192. In this regard, it is important to further recognize and find that the State’s constitutional obligations are not limited to general fund budgets. Rather, the cost of the basic system includes all costs, whether funded through the general fund or other funds, including such significant funds as capital outlay/debt service, retirement and transportation.


**Fact:** No equal protection violation (later ordered vacated). (conclusion 2)
> does not violate the equal protection provisions of Article II, Section 4 of the Montana Constitution.


**Fact:** Article X, section 1(2) violation. (conclusion 8)
> 8. This Court hereby rules that the current state funding system violates Article X, Section 1(2) of the Montana Constitution in that the State has failed to recognize the distinct and unique cultural heritage of American Indians and has shown no commitment in its educational goals to the preservation of their cultural identity.


**Fact:** Inadequate funding violation. (conclusion 9)
> 9. This Court hereby rules that the current Montana school funding system violates Article X, Section 1 of the Montana Constitution in that it fails to provide adequate funding for Montana's public schools.


**Fact:** State not paying its share. (conclusion 10)
> 10. This Court further rules that the State of Montana has violated Article X, Section 1 of the Montana Constitution in that the State is not paying its share of the cost of the basic elementary and secondary school system.


**Fact:** Delayed effect to October 1, 2005. (conclusion 15)
> Unless otherwise ordered by the supreme court, this Court further orders that the effects of this Court's decision shall not go into effect until October 1, 2005, which will give the next Montana Legislature ample time to address the very complicated and difficult issues involved in this case.


### C8. Columbia Falls Elementary School District No. 6 v. State, 2005 MT 69, 326 Mont. 304, 109 P.3d 257, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: March 22, 2005 (order of November 9, 2004 preceded it)
- URL: https://static.case.law/mont/326/html/0304-01.html (accessed 2026-12-27)
- Pinpoint: paragraphs 1, 11, 19, 27-41
- File: C-ColumbiaFalls-2005.txt

Vote: opinion by Justice Leaphart; concurrences listed for Justices Cotter, Warner, Nelson and a District Judge sitting for former Justice Regnier; Justice Nelson (joined by Justice Cotter) and Justice Rice (joined by Chief Justice Gray) also wrote special concurrences. No dissent. Justice Rice's concurrence would have held that the State failed to pay its share; that is not the Court's holding.


**Fact:** Affirmed under section 1(3); definition of quality left to the Legislature. (¶ 11)
> We affirm the court’s determination that the current system violates Article X, Section 1(3), but we also defer to the Legislature for the definition of “quality” as used in that constitutional provision.


**Fact:** Question is justiciable. (¶ 19)
> As the final guardian and protector of the right to education, it is incumbent upon the court to assure that the system enacted by the Legislature enforces, protects and fulfills the right. We conclude this issue is justiciable.


**Fact:** Funding not tied to any understanding of quality. (¶ 25)
> This funding system is not correlated with any understanding of what constitutes a “quality” education.


**Fact:** No adequacy conclusion possible without a definition. (¶ 27)
> Without an assessment of what constitutes a “quality” education, the Legislature has no reference point from which to relate funding to relevant educational needs. In the absence of a threshold definition of quality, we cannot conclude that the system is adequately funded as required by Article X, Section 1(3).


**Fact:** Current system constitutionally deficient whatever definition is chosen. (¶ 31)
> We also conclude, however, that given the unchallenged findings made by the District Court, whatever definition the Legislature devises, the current funding system is not grounded in principles of quality, and cannot be deemed constitutionally sufficient.


**Fact:** Not decided: whether the State pays its share. (¶ 33)
> ¶33 In light of our holding on issue number two above, we decline to address this issue.


**Fact:** Indian education findings stand because the State did not contest them. (¶ 35)
> Therefore, we merely recognize that the findings and conclusions of the District Court regarding Article X, Section 1(2), of the Montana Constitution stand unchallenged.


**Fact:** Effective date of October 1, 2005 affirmed. (¶ 37)
> ¶37 We affirm the District’s Court’s selection of October 1,2005, as the effective date of its order.


**Fact:** Equal protection not reached; district court told to vacate that conclusion. (¶ 39)
> Accordingly, we direct the District Court to vacate its conclusion that the system does not violate the Equal Protection Clause of Article II, Section 4, of the Montana Constitution.


**Fact:** Attorney fees remanded. (¶ 41)
> Therefore, we vacate the District Court’s denial of attorney fees and remand for reconsideration in light of Montrust.


### C9. Columbia Falls Elementary School District No. 6 v. State, Cause No. BDV-2002-528, Findings of Fact, Conclusions of Law and Order on supplemental relief, 2008 Mont. Dist. LEXIS 483
- Type: court opinion (trial court; LexisNexis printout posted on the Legislature site)
- Issuing body: Montana First Judicial District Court, Lewis and Clark County (Judge Sherlock)
- Date: December 15, 2008
- URL: https://archive.legmt.gov/content/Publications/fiscal/Education/CF-Decision-II.pdf (accessed 2026-12-27)
- Pinpoint: paragraphs P4-P6, P146, P153, P158-P159, P163-P178
- File: C-CF-Decision-II.txt

The court's text, in a commercial database printout: paragraph numbers are the database's. Who moved: the plaintiffs, for supplemental relief (June 2006, renewed February 2008). No appeal found. Note the line breaks and hyphenation of the printout are kept in the quotes.


**Fact:** Result. (P177)
> P177. Based on the Findings of Fact and Conclusions of Law set forth above, this Court declines to award any supplemental relief sought by Plaintiffs.


**Fact:** Good faith finding. (P167)
> P167. [*76] 5. This Court concludes that the State is in the process of making a good faith effort to preserve and protect Montana's constitutional commitment to a sound public education system.


**Fact:** Legislature fulfilled its duty to define the basic system. (P164)
> P164. 2. The legislature [*75] has fulfilled its con- stitutional duty to define a basic system of free quality public elementary and secondary schools by enacting Section 20-9-309, MCA.


**Fact:** No obligation to fund whatever districts adopt. (P166)
> P166. 4. This Court concludes that it is not the obli- gation of the legislature to fully fund whatever programs the individual school districts have adopted. The legisla- ture is under no obligation to adopt an expenditure-based system in which the legislature would be required to fund whatever the districts request.


**Fact:** Why no remedy. (P159)
> P159. 131. The Court is also faced with what remedy to provide. The Court concludes that it will not order any supplemental or additional relief. This Court concludes that the legislature and the state of Montana have made a good faith attempt to address the various problems men- tioned by this Court and the supreme court. Tens of mil- lions of dollars of additional funding have been supplied to the school districts. Further, the exact remedy that this Court could provide is unclear. Given that lack of clarity and the good faith steps taken by the State, the Court concludes that [*74] the current problems do not warrant this Court to take any action at this time.


**Fact:** Some components not tied to cost (finding). (P153)
> It is clear that some components in the formula are not based on costs, for example, the dif- ference between a basic entitlement for an elementary school district with one school is the same as a basic entitlement for an elementary school district with fifteen schools. Nor is there any relevant study that justifies the difference in the basic entitlement between an elementary school and a high school district. Further, and also troub- ling, is the fact that, as mentioned above, there is no bright line connecting some of the determined costs to amounts allocated by the legislature.


### C10. Stroebe v. State, 2006 MT 19, 331 Mont. 23, 127 P.3d 1051, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: January 24, 2006
- URL: https://static.case.law/mont/331/html/0023-01.html (accessed 2026-12-27)
- Pinpoint: paragraphs 1, 6, 17
- File: C-Stroebe-2006.txt

Who sued: taxpayers Conrad and Teresa Stroebe. Held: their challenge to the funding system was not justiciable after Columbia Falls. Decided no merits question on school funding. Timeline: no.


**Fact:** Not justiciable. (¶ 6)
> Because we conclude that this matter is no longer justiciable, we decline to address the issues raised by the Appellants herein.


**Fact:** Reason. (¶ 17)
> Columbia Falls requires that the system undergo reform, and, consequently, a further constitutional challenge to the funding system at this time is not “one upon which the judgment of the court may effectively operate.”


### C11. 2015-2016 School Funding Interim Commission, final report, "K-12 School Funding: A 10-Year Review"
- Type: agency document
- Issuing body: Montana Legislature, School Funding Interim Commission
- Date: 2016
- URL: https://archive.legmt.gov/content/Committees/Interim/2015-2016/School-Funding/Meetings/Aug-2016/SFC-FINAL-REPORT.pdf (accessed 2026-12-27)
- Pinpoint: pp. 3-4, 10
- File: C-sfc_2016.txt

Use for what followed Columbia Falls. The commission's summary, not a court document.


**Fact:** 2005 regular session and the Quality Schools Interim Committee.
> 2005 Regular Session—the Legislature established a definition of a basic system of free quality public schools and formed a joint select committee to redesign the funding formula; the committee did not accomplish this task and formed the Quality Schools Interim Committee (QSIC) to complete the work by December 1, 2005, in anticipation of a special session


**Fact:** December 2005 special session.
> December 2005—the Legislature met in special session and enacted legislation adding new components to the funding formula, increasing state funding to schools


**Fact:** SB 152 (2005) definition.
> SB 152 (2005) provided a definition of basic system of free quality public elementary and secondary school that includes “the educational program specified by the accreditation standards provided for in 20-7-111, which represent the minimum standards upon which a basic system of free quality public elementary and secondary schools is built.”


**Fact:** SB 1 (December 2005 special session) Indian Education for All payment.
> HB 2 (2005) appropriated $2.3 million to OPI and $1.1 million to districts for Indian Education for All. During the December special session of 2005, SB 1 created an Indian Education for All payment in the funding formula and HB 1 provided $7 million to districts for curriculum development.


**Fact:** Ten-year study requirement (SB 128, 2015).
> Senate Bill 128 answered that question by creating a School Funding Interim Commission and requiring its formation every 10 years beginning with the 2015-2016 interim. The commission’s duties are to: • conduct a study to reassess the educational needs and costs related to the basic system of free quality public elementary and secondary schools; • if necessary, recommend to the following legislature changes to the state's funding formula; and • issue a report on the commission's findings and recommendations, including any draft legislation for amending the state school funding formula, by no later than September 15 preceding the next regular legislative session.


### C12. Powder River County v. State, 2002 MT 259, 312 Mont. 198, 60 P.3d 357, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: November 21, 2002
- URL: https://static.case.law/mont/312/html/0198-01.html (accessed 2026-12-27)
- Pinpoint: paragraphs 9-15, 119
- File: C-PowderRiver-2002.txt

Who sued: four counties and two taxpayers, challenging how House Bill 28 (1989) and Senate Bill 412 (1995) taxed coal, oil and natural gas for school equalization. Held: District Court judgments for the State affirmed in all respects. Opinion by Justice Rice, six others concurring including a district judge. Decided tax questions, not school funding adequacy. Timeline: no (possible context note for the 1989 response).


**Fact:** HB 28 imposed a 40 mill levy and raised county levies (50 mills in all). (¶ 13)
> ¶13 HB 28 imposed numerous tax changes in support of state equalization aid funding. Among these changes, HB 28 imposed a 40 mill statewide levy on each county on all taxable property within the state. It also increased county elementary levy from 28 milla to 33 mills and increased the levy for high schools from 17 to 22 mills, for a total statewide increase on all taxable property of 50 mills.


**Fact:** Affirmed. (¶ 119)
> ¶119 The decisions of the District Court are affirmed in their entirety.


### C13. Montana Association of Counties v. State, 2023 MT 225, No. OP 23-0635
- Type: court opinion (Montana Supreme Court copy)
- Issuing body: Montana Supreme Court
- Date: November 22, 2023
- URL: https://juddocumentservice.mt.gov/getDocByCTrackId?DocId=452813 (accessed 2026-12-27)
- Pinpoint: paragraphs 2-4, 7, 14-17
- File: C-maco_op.txt

Who sued: the Montana Association of Counties and two county commissioners (McGinley, Strohmaier), against the State and the Department of Revenue. Vote: opinion by Chief Justice McGrath, concurred in by six justices; no dissent. Held: the department may carry forward ("bank") statewide school mills and counties must levy them. Not decided: any question of funding adequacy; the text of the opinion does not rule on the MQEC petition (see C14).


**Fact:** The claim. (¶ 2)
> Specifically, MACo argues that DOR lacks authority to require taxing entities to “bank” mills exceeding the amount counties were statutorily authorized to levy in one year, and then to use the banked mills to mandate that counties must levy up to the statutory maximum in later years.


**Fact:** Cause of the dispute. (¶ 3)
> This dispute arose from the recent dramatic increase in property values across Montana. For the current tax year, statewide property evaluations have “increased by 39% for all classes of property and 48.5% for residential properties.” DOR has responded to the rise in property values by increasing statewide mills, which is expected to amount to an increase of roughly $80 million in tax revenue.


**Fact:** Holding. (¶ 4)
> We hold that Montana counties must levy taxes according to DOR’s methodology for calculating statewide mills. MACo’s reading of the statute is irreconcilable with the Montana Constitution and clear intent of the Legislature, and we defer to DOR’s longstanding understanding that it shares authority with local jurisdictions to “bank” mills pursuant to § 15-10-420(1)(b), MCA.


**Fact:** The 95 mills. (¶ 7)
> Each county is required to levy 33 mills for elementary equalization, 22 mills for high school equalization, and 40 mills for equalization aid.


**Fact:** Banking history. (¶ 14)
> According to DOR, it banked mills each year between 2001 and 2017, then again in 2019 and 2021, when its calculation yielded a number of mills that exceeded the statutory cap. DOR used those banked mills to reach the statutory cap in 2018, 2020, and 2022.


**Fact:** Order. (¶ 17)
> ¶17 IT IS FURTHER ORDERED that the counties shall levy statewide mills pursuant to DOR’s calculations for the current and future tax years.


### C14. Property Tax Litigation Update (memorandum to the Revenue Interim Committee)
- Type: agency document
- Issuing body: Montana Legislative Services Division (Jaret Coles, staff attorney)
- Date: January 9, 2024
- URL: https://archive.legmt.gov/content/Committees/Interim/2023-2024/Local-Government/Meetings/January-23-2024/2.8-property-litigation.pdf (accessed 2026-12-27)
- Pinpoint: pp. 1-2
- File: C-prop_lit_2024.txt

**Fact:** Montana Quality Education Coalition v. Beaverhead County dismissed December 21, 2023.
> In Montana Quality Education Coalition v. Beaverhead County, OP. 23-0592 (Filed Oct. 10, 2023), the MQEC was seeking a writ of mandate from the Montana Supreme Court that would require all 56 counties in the state to levy 95 mills in accordance with the Montana Department of Revenue's (DOR) calculation that was transmitted to the counties on September 11, 2023. On December 21, 2023, the Montana Supreme Court dismissed the case based on the ruling in Montana Association of Counties v. State of Montana, 2023 MT 225, which addressed the relief sought by MQEC.


**Fact:** State v. Missoula County dismissed.
> In State of Montana v. Missoula County, DV-32-2023-0000994-DK (Filed Oct. 2, 2023), the state, acting by and through the Department of Administration, filed an action for declaratory relief in the Fourth Judicial District under the Uniform Declaratory Judgments Act to "settle and to afford relief from uncertainty and insecurity with respect to rights, status, and other legal relations." See section 27-8-102, MCA. The request asked the Court to declare that the DOR's interpretation of section 15-10-420, MCA, was correct and that it is permissible to carry forward or bank mills under section 15-10- 420(1)(b), MCA. The request asked further that the Court declare that counties are obligated to impose the number of mills calculated by the DOR. On November 29, 2023, the Court ordered a dismissal of the case.


**Fact:** A class action over the mill calculation (Molnar) was closed on the plaintiff's notice.
> On December 18, 2023, the Plaintiff filed a Notice of Dismissal, and the case was closed.


### C15. Yellow Kidney (DuPuis-Pablo) v. Montana Office of Public Instruction, No. DDV-21-0398, Order Granting Joint Motion for Preliminary Approval of Class Action Settlement Agreement
- Type: court opinion (trial court order; copy of the filed order hosted by the ACLU, a party's counsel)
- Issuing body: Montana Eighth Judicial District Court, Cascade County (Judge Amy Eddy)
- Date: August 24, 2026
- URL: https://assets.aclu.org/live/uploads/2026/08/Order-Order-1.pdf (accessed 2026-12-27)
- Pinpoint: paragraphs 1, 10
- File: C-yk_order.txt

This is a state district court case, not a federal one as the task lead said. The defendants are the Office of Public Instruction and the Superintendent.


**Fact:** Court and caption.
> MONTANA EIGHTH JUDICIAL DISTRICT COURT COUNTY OF CASCADE


**Fact:** Preliminary approval only. (¶ 1)
> The representations, agreements, terms, and conditions of the Agreement and the exhibits attached to the Motion are preliminarily approved pending a final hearing on the Agreement as provided herein.


**Fact:** Final approval hearing set for December 14, 2026. (¶ 10)
> Final Approval Hearing December 14, 2026, at 9:00 a.m.


### C16. Joint motion for preliminary approval of the class settlement, No. DDV-21-0398
- Type: court filing (parties' motion; hosted by the ACLU)
- Issuing body: Parties to Yellow Kidney v. Office of Public Instruction
- Date: August 24, 2026
- URL: https://assets.aclu.org/live/uploads/2026/08/2026-08-24-Motion-for-Preliminary-Approval-of-Class-Action-Settlement.pdf (accessed 2026-12-27)
- Pinpoint: background and settlement summary
- File: C-yk_motion.txt

**Fact:** Filed July 22, 2021.
> After Plaintiffs filed their original class action complaint on July 22, 2021 (Doc. 1)


**Fact:** Class certified October 25, 2023.
> On October 25, 2023, this Court granted Plaintiffs' motion and certified a class under Montana Rule of Civil Procedure 23(b)(2) consisting of all Montana K-12 public school system enrolled students, now and in the future, appointed the named individual Plaintiffs as class representatives, and appointed the American Civil Liberties Union-Montana, the American Civil Liberties Union Foundation, and the Native American Rights Fund as Class Counsel.


**Fact:** Board of Public Education settled separately and was dismissed.
> This Court dismissed the Montana Board of Public


**Fact:** Proposed terms: accreditation-based monitoring and possible funding reductions.
> OPI will implement monitoring and enforcement mechanisms, including targeted follow-up for low-scoring schools, annual evaluation of at least seven schools’ IEFA expenditures for ten years, and potential funding reductions for


No order on final approval was found (see Not found).


### C17. Felchle v. State, No. DDV-2023-425, Opinion and Order on Motion for Preliminary Injunction (House Bill 562, community choice schools)
- Type: court opinion (trial court order; copy of the filed order hosted by the League of Women Voters, a plaintiff)
- Issuing body: Montana First Judicial District Court, Lewis and Clark County (Judge Christopher Abbott)
- Date: September 6, 2023
- URL: https://www.lwv.org/sites/default/files/2023-09/2023-09-06%20-%20Opinion%20granting%20and%20denying%20PI%20in%20part.pdf (accessed 2026-12-27)
- Pinpoint: pp. 29, 33, 38-39
- File: C-lwv_pi.txt

Who sued: Jessica Felchle, Beau Wright, the Montana Quality Education Coalition, the League of Women Voters of Montana and others. A preliminary ruling, not a merits decision.


**Fact:** Public school fund diversion claim not likely to succeed.
> Plaintiffs are not likely to succeed on the merits of their Article X, Section 3 claim.


**Fact:** Likely success in part. (p. 33)
> Plaintiffs appear likely to succeed at least in part on their claims in Counts I, II, and IV


**Fact:** Sections 5-16 of HB 562 enjoined. (p. 38)
> 2. The Court preliminarily ENJOINS and RESTRAINS the Governor, the Superintendent of Public Instruction, the State of Montana, and its officers, employees, agents, successors, and assigns from enforcing or executing Sections 5–16 of House Bill 562, 2023 Mont. Laws 513, until further order of the


**Fact:** Commission may not approve applications. (p. 39)
> approve or deny applications for authorizers or choice schools while the preliminary injunction is in effect.


### C18. Status of the community choice schools suit: Litigation Update to the Legislative Council, and the Board of Public Education "Choice Schools" page
- Type: agency document
- Issuing body: Montana Legislative Services Division (Julie Johnson); Montana Board of Public Education
- Date: October 27, 2025; page undated
- URL: https://archive.legmt.gov/content/Committees/Interim/2025-2026/Legislative-Council/October_28-29_2025/2.2_Oct_2025_Litigation_update_for_Leg_Council.pdf ; https://bpe.mt.gov/INTRODUCTION-CHOICE-SCHOOLS (accessed 2026-12-27)
- Pinpoint: memo p. 3; web page
- File: C-lc_lit_2025.txt, C-bpe-choice.txt

**Fact:** As of October 2025 the case awaited a summary judgment ruling (the memo spells the name "Felche").
> Felche v. State, DV-2023-425-IJ (Mont. Dist. Ct.) This case involves charter schools legislation from HB 562. A temporary injunction has been issued and the case is awaiting a court order on motion for summary judgment.


**Fact:** Same memo: education savings account suit, then awaiting summary judgment (ruled December 2025, see C19).
> Disability Rights Montana v. Gianforte, DV-2024-44 (Mont. Dist. Ct.) This litigation involved education savings accounts for special needs students that were provided for in HB 393. A preliminary injunction was denied in June of 2024 and the case is awaiting an order on summary judgment following oral argument.


**Fact:** Board page: the commission still may not approve charter contracts (undated, read 2026-12-27).
> Due to a pending lawsuit against the State of Montana, the Choice Commission may not accept or review applications for Choice Schools, nor may the Choice Commission approve charter contracts. At this time, the Choice Commission may convene, develop organizational and charter application policies, fundraise, and hire support staff.


### C19. Montana Quality Education Coalition and Disability Rights Montana v. State, No. DA 26-0179: State appellants' opening brief, describing the district court judgment on House Bill 393 (education savings accounts)
- Type: court filing (party brief, Supreme Court docket copy); secondary for what the district court held
- Issuing body: State of Montana (Attorney General) for the appellants
- Date: 2026 (appeal docketed 2026)
- URL: https://juddocumentservice.mt.gov/getDocByCTrackId?DocId=572570 (accessed 2026-12-27)
- Pinpoint: statement of the case, pp. 1-4
- File: C-jds_572570.txt

The district court's own judgment (cause ADV-2024-44, December 2025) was not obtained. These quotes are a party's account of it. Who sued: the Montana Quality Education Coalition and Disability Rights Montana. HB 393 is a 2023 act (the same brief calls it "HB 393 (2025)" once and cites it as HB 393 (2023) later).


**Fact:** Claims.
> Appellees alleged that HB 393 violated Montana Constitution Article V, § 11(5) (appropriations to private institutions or individuals), Article X, § 1(1) (equality of educational opportunity), Article VIII, § 14 (appropriation for money from treasury), and Article X, § 8 (supervision and control of school district schools by board of trustees). Appellees sought declaratory


**Fact:** Ruling on appropriation.
> The district court granted Plaintiffs’ motion for summary judgment as to Count III, holding that “HB 393 violates Article VIII, Section 14 because it does not meet the statutory requirements set forth in Montana Code Annotated § 17-7-502” and “[i]t is not an appropriation ‘made by law.’”


**Fact:** Local trustee claim rejected.
> Finally, the district court denied Plaintiffs’ motion on Count IV because “[a]ny statutory conflict between existing law and HB 393 is resolved by general rules of statutory construction” so “HB 393 does not violate Article X, Section 8 of the Montana Constitution.”


**Fact:** Stay to end of the school fiscal year.
> staying its judgment until the conclusion of the current school fiscal year.


**Fact:** Both sides appealed.
> Defendants timely appealed the district court’s summary judgment order and final judgment.


### C20. Notice of appeal of intervenor Sue Vinton (ADV 2024-44)
- Type: court filing (Supreme Court docket copy)
- Issuing body: Intervenor-defendant
- Date: 2026 (after March 18, 2026)
- URL: https://juddocumentservice.mt.gov/getDocByCTrackId?DocId=561126 (accessed 2026-12-27)
- Pinpoint: p. 2
- File: C-jds_561126.txt

**Fact:** Dates of the judgments appealed.
> the final judgment entered on December 15, 2025 (Doc. 88), the motion to alter or amend the judgment and injunction under M. R. Civ. P. 59(e) that was filed on January 12, 2026 (Doc. 105) and was deemed denied on March 13, 2026, the judgment entered on March 18, 2026 (Doc. 119), and all previous or related orders and rulings that led to or resulted in the orders.


### C21. Superintendent Hedalen Announces Judge Granting A Full Stay Allowing ESA Reimbursements
- Type: agency document (news release)
- Issuing body: Montana Office of Public Instruction
- Date: December 18, 2025
- URL: https://content.govdelivery.com/accounts/MTOPI/bulletins/400928c (accessed 2026-12-27)
- Pinpoint: body
- File: C-opi_esa_stay.txt

**Fact:** Program continued through June 30, 2026.
> Under the court’s order, the Office of Public Instruction (OPI) will continue administering the ESA program, including processing approved reimbursements and payments, through June 30, 2026.


Whether the program operates after June 30, 2026 was not confirmed from an official source. The State's brief (C19) and the intervenor's opening brief ( https://juddocumentservice.mt.gov/getDocByCTrackId?DocId=572781 , dated June 17, 2026) ask the Supreme Court to reverse the injunction, which indicates it was still in place when filed. No Supreme Court decision in DA 26-0179 was found.


### C31. Intervenor-appellant's opening brief, DA 26-0179 (header misprints "DA 29-0179")
- Type: court filing (party brief)
- Issuing body: Intervenor Sue Vinton
- Date: June 17, 2026
- URL: https://juddocumentservice.mt.gov/getDocByCTrackId?DocId=572781 (accessed 2026-12-27)
- Pinpoint: argument headings
- File: C-jds_572781.txt

**Fact:** The appellant seeks reversal of an injunction of the program.
> The injunction of the ESA Program cannot stand because it relies entirely on resolving disputed material facts in Plaintiffs’ favor.


### C22. Department of Revenue Major Case Update (memorandum to the Revenue Interim Committee): Hertz v. State, Senate Bill 542
- Type: agency document
- Issuing body: Montana Department of Revenue (Dave Stewart, Chief Legal Counsel)
- Date: February 23, 2026
- URL: https://archive.legmt.gov/content/Committees/Interim/2025-2026/RIC/Meetings/February_23_24_2026/DOR-Litigation-Memo.pdf (accessed 2026-12-27)
- Pinpoint: p. 2
- File: C-dor_lit_2026.txt

This is a property tax suit; it does not challenge the school equalization mills by name.


**Fact:** Suit filed January 21, 2026 on single-subject and original-purpose grounds.
> Hertz et. al. v. State of Montana, MDOR, and Brendan Beatty, in his official capacity as Director of DOR. On January 21, 2026, state Senators Greg Hertz and Tom McGillvray, and former state Senator Keith Regier, as Plaintiffs, filed suit in the Eighteenth Judicial District Court in Gallatin County alleging that Senate Bill 542 (2025) (SB 542) violates Article V, Sections 11(1) and 11(4) of the Montana Constitution. The suit requests the Court to issue declaratory judgment(s) on various legal theories that SB 542 is unconstitutional and void.


### C23. Petition for original jurisdiction and declaratory judgment, In the matter of SB 542
- Type: court filing (Governor's petition)
- Issuing body: Governor Greg Gianforte
- Date: March 2026
- URL: https://gov.mt.gov/_docs/governor/260316MTSCFiling.pdf (accessed 2026-12-27)
- Pinpoint: introduction, p. 1
- File: C-gov260316.txt

Shows the Governor asked the Supreme Court to take the question directly. The court's order dismissing the petition was not obtained (see Not found), so do not state the outcome from this source.


**Fact:** The petition concerns SB 542.
> IN THE MATTER OF SB 542 GREG GIANFORTE, IN HIS OFFICIAL CAP A CITY AS GOVERNOR OF MONTANA, Petitioner. PETITION FOR ORIGINAL JURISDICTION AND DECLARATORY JUDGMENT


### C24. Court Order on Public Charter Schools is a Win for Montana Students (Montana Quality Education Coalition suit over House Bill 549 implementation)
- Type: agency document (news release by a defendant; secondary for the court's holding)
- Issuing body: Montana Office of Public Instruction (Superintendent Arntzen)
- Date: 2024 (page shows no date in the saved text)
- URL: https://news.mt.gov/Office-of-Public-Instruction/Court-Order-on-Public-Charter-Schools-is-a-Win-for-Montana-Students (accessed 2026-12-27)
- Pinpoint: body
- File: C-opi_charter.txt

The complaint and order were not obtained. The release quotes the order; it does not give the court, cause number or date. Do not treat this as a ruling on HB 549's constitutionality.


**Fact:** What the release says the order required.
> The court also ordered OPI to not require existing information in the school opening statutes for elementary schools: “compliance with the parental petition, county superintendent approval and county commission approval provisions.”


**Fact:** Schools and contracts.
> notified the 11 school districts that have the 19 Public Charter School contracts.


### C25. Espinoza v. Montana Department of Revenue, 2018 MT 306, 393 Mont. 446, 435 P.3d 603, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: December 12, 2018
- URL: https://static.case.law/p3d/435/html/0603-01.html (accessed 2026-12-27)
- Pinpoint: paragraphs 1-3, 28, 45
- File: C-Espinoza-2018.txt

Who sued: three parents, against the Department of Revenue, over its "Rule 1" excluding religious schools from the tax credit scholarship program. Vote: opinion by Justice McKinnon; Justice Gustafson concurred (joined by Chief Justice McGrath and Justice Sandefur); Justice Sandefur concurred; Justices Baker and Rice dissented. Concerned a tax credit, not the public school funding formula.


**Fact:** Holding and result. (¶ 45)
> We conclude the Tax Credit Program violates Article X, Section 6 's stringent prohibition on aid to sectarian schools. Because the Tax Credit Program is unconstitutional, Rule 1 is superfluous and, further, the Department exceeded the scope of its rulemaking authority when it enacted Rule 1. We accordingly reverse the District Court's order granting Plaintiffs summary judgment and determine the Tax Credit Program, § 15-30-3111, MCA, must be severed from the remainder of Part 31, §§ 15-30-3101 to -3114, MCA.


**Fact:** Unconstitutional in all applications. (¶ 28)
> We ultimately conclude the Tax Credit Program aids sectarian schools in violation of Article X, Section 6, and that it is unconstitutional in all of its applications.


### C26. Espinoza v. Montana Department of Revenue, 591 U.S. 464 (2020), No. 18-1195 (slip opinion)
- Type: court opinion
- Issuing body: Supreme Court of the United States
- Date: June 30, 2020
- URL: https://www.supremecourt.gov/opinions/19pdf/18-1195_g314.pdf (accessed 2026-12-27)
- Pinpoint: syllabus; opinion of the Court
- File: C-Espinoza-US-2020.txt

Slip opinion pagination. The U.S. Reports citation 591 U.S. 464 was supplied in the task; the slip copy reads "591 U. S. ____", so confirm the page number before printing it.


**Fact:** Vote.
> ROBERTS, C. J., delivered the opinion of the Court, in which THOMAS, ALITO, GORSUCH, and KAVANAUGH, JJ., joined. THOMAS, J., filed a con- curring opinion, in which GORSUCH, J., joined. ALITO, J., and GORSUCH, J., filed concurring opinions. GINSBURG, J., filed a dissenting opinion, in which KAGAN, J., joined. BREYER, J., filed a dissenting opinion, in which KAGAN, J., joined as to Part I. SOTOMAYOR, J., filed a dissenting opinion.


**Fact:** Holding (syllabus).
> Held: The application of the no-aid provision discriminated against reli- gious schools and the families whose children attend or hope to attend them in violation of the Free Exercise Clause of the Federal Constitu- tion.

**Fact:** The state court could not strike the program on the no-aid clause (syllabus (e)).

> Because the Free Exercise Clause barred the application of the no-aid provision here, the Montana Supreme Court had no authority to invalidate the program on the basis of that provision.

**Fact:** Disposition.

> 393 Mont. 446, 435 P. 3d 603, reversed and remanded.


**Fact:** Judgment.
> The judgment of the Montana Supreme Court is reversed, and the case is remanded for further proceedings not incon- sistent with this opinion. It is so ordered.


## Other Montana Supreme Court rulings (one line each)


### C27. State ex rel. Bartmess v. Board of Trustees, 223 Mont. 269, 726 P.2d 801, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: September 18, 1986
- URL: https://static.case.law/mont/223/html/0269-01.html (accessed 2026-12-27)
- Pinpoint: opinion of the Court
- File: C-Bartmess-1986.txt

Upheld a grade requirement for extracurricular activities under Article X and equal protection. Not a funding case. Timeline: no.


**Fact:** Result. (opinion of the Court)
> We hold that the District Court did not err in holding that participation in existing extracurricular activities is not a fundamental right. We further hold that the 2.0 rule does not violate the Constitution of the State of Montana.


### C28. Kaptein v. Conrad School District, 281 Mont. 152, 931 P.2d 1311, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: February 6, 1997
- URL: https://static.case.law/mont/281/html/0152-01.html (accessed 2026-12-27)
- Pinpoint: opinion and concurrences
- File: C-Kaptein-1997.txt

A private school student sought to play on a public school team; decision for the district affirmed; a special concurrence relies on Article X, section 6. Not a funding case. Timeline: no.


**Fact:** Result. (opinion and concurrences)
> Accordingly, we affirm the decision of the District Court.


### C29. Madison County v. State (Office of Public Instruction), 1998 MT 285, 291 Mont. 446, 968 P.2d 732, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: November 24, 1998
- URL: https://static.case.law/mont/291/html/0446-01.html (accessed 2026-12-27)
- Pinpoint: ¶ 20
- File: C-MadisonCounty-1998.txt

How property tax settlement money is distributed among levies, including school levies. Narrow. Timeline: no.


**Fact:** Result. (¶ 20)
> ¶20 We hold that the settlement paid by Cyprus to Madison County was property tax revenue which must be distributed according to the mills levied in the year the settlement was paid. We therefore reverse the decision of the District Court.


### C30. Montanans for the Responsible Use of the School Trust v. Darkenwald, 2005 MT 190, 328 Mont. 105, 119 P.3d 27, via Harvard Caselaw Access Project
- Type: court opinion
- Issuing body: Montana Supreme Court
- Date: August 9, 2005
- URL: https://static.case.law/mont/328/html/0105-01.html (accessed 2026-12-27)
- Pinpoint: ¶ 65
- File: C-Darkenwald-2005.txt

School trust revenue: rejected a challenge to Senate Bill 495, with a dissent. Trust management, not the funding formula. Timeline: no.


**Fact:** Result. (¶ 65)
> ¶65 We affirm the District Court.


## Not found

- Final approval order, Yellow Kidney (DuPuis-Pablo), after the December 14, 2026 hearing. Tried: the ACLU of Montana case page (latest update August 25, 2026) and searches.
- Felchle: any summary judgment or later ruling; any Supreme Court ruling on the preliminary injunction. Tried: Legislature litigation memo (October 2025), Board of Public Education page, searches. A search summary mentioned a May 13, 2025 summary judgment and an appeal, but it could not be tied to Felchle in any document opened, so it is not used.
- DA 26-0179: the district court judgment (ADV-2024-44, December 15, 2025) and any Supreme Court decision. juddocumentservice DocId=580165 returned an empty file.
- Supreme Court order dismissing the Governor's SB 542 petition (reported March 31, 2026); the Gallatin County district court ruling on SB 542 (reported December 1, 2026); the second SB 542 suit (equal protection, reported October 2026). Only Daily Montanan reports were seen. Its robots.txt disallows ClaudeBot, anthropic-ai and Claude-Web: three articles were fetched before this was checked; the saved copies were deleted and nothing from them is used as a source.
- Any lawsuit challenging the countywide BASE levy (House Bill 156, 2025) or House Bill 231 itself, or the 2025 teacher pay act. None turned up; this is not proof none exists.
- The Montana Quality Education Coalition order in the HB 549 charter suit.
- Post-2017 Montana Supreme Court school funding rulings: HCAP's Montana Reports were searched by text through volume 389 (2017); for later years only search results and the courts.mt.gov 2026 index (read in part) were checked.

## Open by hand

- courts.mt.gov and the docket search (juddocumentservice.mt.gov): DA 26-0179; the SB 542 petition order and any appeal; any Felchle appeal.
- Lewis and Clark County District Court: DDV-2023-425 (Felchle), ADV-2024-44 (education savings accounts).
- Gallatin County District Court: both Hertz suits.
- Cascade County District Court: DDV-21-0398 final approval.

## Method notes

- HCAP search: all Montana Reports volume zips 158-389 were downloaded from static.case.law and searched for article X section 1, "equality of educational opportunity", "basic system of free quality", equalization levy wording and school funding terms. static.case.law robots.txt disallows all agents; used under the project's standing rule in CLAUDE.md.
- assets.aclu.org asks for a 10-second crawl delay; two PDFs were fetched back to back.
- legmt.gov requests were spaced at least 10 seconds apart. leg.mt.gov redirects to archive.legmt.gov, which was used.
- dl/c/ holds the downloaded files.

---

# Montana source packet, part D: main session additions

Gathered 2026-12-27. Part D controls where it differs from part C on the status of pending cases (C17 to C23, C31).

### D1. Montana Quality Education Coalition v. State, ADV-2024-44, Order on Motions for Summary Judgment (H.B. 393, education savings accounts)
- Type: court opinion (trial court order; copy of the filed order hosted by the plaintiffs' counsel)
- Issuing body: Montana First Judicial District Court, Lewis and Clark County (Judge Mike Menahan)
- Date: December 8, 2025
- URL: https://uppersevenlaw.com/s/2025-08-2025-Dkt-86-Ord-MSJ.pdf (accessed 2026-12-27)
- Pinpoint: pp. 21-23
- File: D-esa-order-msj.txt

**Fact:** The program had no valid appropriation (Count III).

> HB 393 violates Article VIII, Section 14
> because it does not meet the statutory requirements set forth in Montana Code
> Annotated § 17-7-502. It is not an appropriation “made by law.”

**Fact:** The local trustee claim failed (Count IV).

> HB 393 does not violate Article X, Section 8 of the Montana Constitution.

**Fact:** The equality of educational opportunity claim (Count II) was not decided.

> There are genuine issues of material fact which preclude summary
> judgement on Count II.

### D2. Same case, Judgment
- Type: court opinion (trial court judgment; hosted by the plaintiffs' counsel)
- Issuing body: Montana First Judicial District Court
- Date: December 15, 2025
- URL: https://uppersevenlaw.com/s/2025-12-15-Dkt-88-Judgment.pdf (accessed 2026-12-27)
- File: D-esa-judgment.txt

**Fact:** Declaration and injunction.

> DECLARES that House Bill 393 is unconstitutional under Article VIII, Section 14

### D3. Same case, Order on Motion to Vacate Stay
- Type: court opinion (trial court order; hosted by the plaintiffs' counsel)
- Issuing body: Montana First Judicial District Court
- Date: February 9, 2026
- URL: https://uppersevenlaw.com/s/2026-02-09-Dkt-117-Ord-Pls-Opposed-Mot-to-Vacate-Opposed-Stay.pdf (accessed 2026-12-27)
- Pinpoint: pp. 8-9
- File: D-esa-vacate-stay.txt

**Fact:** Judgment stayed only to the end of the school fiscal year (June 30, 2026).

> 2025, Judgment is STAYED until the conclusion of the current school fiscal
> year.

**Fact:** Number of students.

> there are only sixty-four students enrolled in the program

### D4. Montana Quality Education Coalition v. First Judicial District Court, OP 25-0888, Order
- Type: court opinion (Supreme Court order; scanned copy hosted by the petitioners' counsel; no text layer, typed from the images)
- Issuing body: Montana Supreme Court
- Date: January 13, 2026
- URL: https://uppersevenlaw.com/s/2026-01-13-Ord-Final-Disposition-Deny-1.pdf (accessed 2026-12-27)
- File: D-esa-sc-order.txt

**Fact:** Petition against the stay dismissed for a service failure. The court did not rule on the program.

> This failure to comply with the mandatory provisions of Rule 14(6) leaves this Court without jurisdiction to entertain the matter.

### D5. Plaintiffs' counsel case page, education savings accounts
- Type: secondary (party's counsel)
- Issuing body: Upper Seven Law
- Date: undated; lists filings through November 30, 2026
- URL: https://uppersevenlaw.com/mqec-v-gianforte (accessed 2026-12-27)
- File: D-mqec-page.txt

**Fact:** On appeal; briefs filed. No Supreme Court decision listed.

> The case is currently on appeal to the Montana Supreme Court and briefing began on June 17, 2026.

### D6. Plaintiffs' counsel case page, community choice schools
- Type: secondary (party's counsel)
- Issuing body: Upper Seven Law
- Date: undated
- URL: https://uppersevenlaw.com/felchle-v-montana (accessed 2026-12-27)
- File: D-felchle-page.txt

**Fact:** No ruling yet on summary judgment.

> Summary judgment motions are fully briefed, the district court heard argument in February 2025, and we are awaiting a decision from the district court.

### D7. Judge Upholds 2025 Property Tax Law, Lawmaker Plaintiffs Plan to Appeal
- Type: secondary (news report)
- Issuing body: Flathead Beacon
- Date: December 2, 2026
- URL: https://flatheadbeacon.com/2026/12/02/judge-upholds-2025-property-tax-law-lawmaker-plaintiffs-to-appeal/ (accessed 2026-12-27)
- File: D-sb542-beacon.txt

**Fact:** S.B. 542 upheld December 1, 2026 (Hertz v. State, Gallatin County). The court's own order was not obtained.

> A Gallatin County judge on Tuesday upheld a 2025 law that created tiered property tax rates and funded $90 million in homeowner rebates, rejecting the first of two legal challenges to Senate Bill 542. The plaintiffs said they will appeal to the Montana Supreme Court.

**Fact:** A second suit is pending.

> It argues SB 542 violates taxpayers’ right to equal protection under the state and federal constitutions.

**Fact:** No hearing yet in the second suit.

> A hearing has not been held in that case.

### D8. Montana judge blocks education savings accounts for students with special needs
- Type: secondary (news report)
- Issuing body: Montana Free Press
- Date: December 9, 2025
- URL: https://montanafreepress.org/2025/12/09/montana-judge-blocks-education-savings-accounts-for-students-with-special-needs/ (accessed 2026-12-27)
- File: D-esa-ruling.txt

**Fact:** How the program moved money.

> OPI would deposit 95% of those funds into a student’s ESA and retain 5% for administration.

### D9. Montana Families Deserve Their Education Options Back (opinion column)
- Type: secondary (advocacy column by the Mountain States Policy Center)
- Issuing body: Flathead Beacon
- Date: October 26, 2026
- URL: https://flatheadbeacon.com/2026/10/26/montana-families-deserve-their-education-options-back/ (accessed 2026-12-27)
- File: D-esa-oct2026.txt

**Fact:** Families could not use the accounts in 2026-27.

> Montana students trying to access the state’s new Education Savings Accounts (ESAs) couldn’t use them this school year

### D10. MCA 20-9-421 and 20-9-428, school bond elections
- Type: statute
- Issuing body: Montana Legislature
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0040/section_0280/0200-0090-0040-0280.html (20-9-428); https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0040/section_0210/0200-0090-0040-0210.html (20-9-421) (accessed 2026-12-27)
- File: MCA_20-9-428.txt, MCA_20-9-421.txt

**Fact:** Bonds need voter approval, with stated exceptions (20-9-421).

> unless the issuance of bonds has been authorized by the qualified electors of the school district at an election called for the purpose of considering a proposition to issue the bonds.

**Fact:** Approval depends on turnout (20-9-428(1)(b)).

> (i) 40% or more, the school bond proposition is approved and adopted if a majority of the votes were cast in favor of the proposition, otherwise it is rejected; (ii) more than 30% but less than 40%, the school bond proposition is approved and adopted if 60% or more of the votes were cast in favor of the proposition, otherwise it is rejected; or (iii) 30% or less, the school bond proposition is rejected.

**Fact:** Mail ballot, general and primary elections need only a majority (20-9-428(1)(c)).

> the determination of the approval or rejection of the bond proposition is made by a majority of the votes cast on the issue.

### D11. Atlas rebuild of FY 2027 district budgets
- Type: calculation by the Atlas (`rebuild-check.py`); not a source text
- Inputs: OPI FY 2027 adopted budgets (October 6, 2026), OPI county mills file, OPI preliminary data sheets (March 2026), final tax base ratios (A49)

Within $1: direct state aid 380 of 387 districts, BASE budget 382, maximum budget 380. All seven example districts match to the cent. County BASE mills within half a mill: elementary 49 of 56 counties, high school 48 of 56. Student counts, the five payments, special education payments, the data sheets' special education percentage and the housing-cost increase were taken from the state, not rebuilt.

### D12. 20-9-309, MCA (Montana Code Annotated 2025): the basic system and what the formula must consider

- Type: statute
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0090/part_0030/section_0090/0200-0090-0030-0090.html (accessed 2026-12-27)
- File: b-mca-20-9-309.txt

**Fact:** The basic system includes programs for students with special needs, qualified teachers, facilities and transportation.

> (d) qualified and effective teachers or administrators and qualified staff to implement the programs in subsections (2)(a) through (2)(c);

> (f) transportation of students pursuant to Title 20, chapter 10;

**Fact:** The funding formula must rest on the definition of the basic system and its costs.

> (i) is based on the definition of a basic system of free quality public elementary and secondary schools and reflects the costs associated with providing that system as determined in subsection (4)(a);

**Fact:** Factors the Legislature must consider.

> (b) the needs of isolated schools with low population density;

> (e) the needs of American Indian students; and

> (f) the ability of school districts to attract and retain qualified educators and other personnel.

### D13. OPI, Certified Retirement GTB Subsidy Per Mill Per ANB, FY 2027 (final)

- Type: agency data report
- Date: 4/30/2026
- URL: https://opifiles.mt.gov/Portals/182/Page%20Files/School%20Finance/04.County/Information/Retirement%20Guaranteed%20Tax%20Base%20Subsidy/FY2027%20Retirement%20Guaranteed%20Tax%20Base%20Subsidy.pdf (accessed 2026-12-27)
- File: OPI_FY2027_Retirement_Guaranteed_Tax_Base_Subsidy.txt
- Columns: high school ANB, elementary ANB, taxable value, mill value per ANB (high school, elementary), subsidy per mill per ANB (high school, elementary)

**Fact:** Statewide guaranteed mill values per ANB.

> Statewide Mill Value/ANB: EL = 81.55 HS = 188.81

**Fact:** Yellowstone and Madison counties.

> 56 Yellowstone 7,438 17,166 420,942,495 56.59 24.52 132.22 57.03

> 28 Madison 292 780 639,465,933 2189.95 819.83 0.00 0.00

### D14. OPI, Understanding Montana School Finance, FY 2026: what the general fund pays for

- Type: agency guide
- Date: December 2025
- URL: https://opifiles.mt.gov/portals/182/Page%20Files/School%20Finance/00.School%20Finance%20Home%20Page/School%20Finance%20Information/Understanding%20Montana%20School%20Finance%20FY2026.pdf (accessed 2026-12-27)
- File: Understanding_Montana_School_Finance_FY2026.txt

**Fact:** Definition of the general fund.

> The school general fund is defined as the fund used to account for the financing of a district's operation and

### D15. 20-6-803, MCA (Montana Code Annotated 2025): charter school definitions

- Type: statute
- Date: Montana Code Annotated 2025
- URL: https://mca.legmt.gov/bills/mca/title_0200/chapter_0060/part_0080/section_0030/0200-0060-0080-0030.html (accessed 2026-12-27)
- File: MCA_20-6-803.txt

**Fact:** A charter school may be governed by a local school board or by a separate charter school district's board.

> (b) is governed by a local school board or, in the case of a governing board other than a local school board, by the governing board of the public charter school district of which the charter school is a part;

**Fact:** A charter school district may not levy taxes.

> (b) is not a taxing jurisdiction;

## Part Z. Added 2026-12-30 (open questions)

### Z1. Hertz v. State, No. DA 26-0856, motion to expedite

- Type: court filing by the plaintiffs
- Date: December 2026
- URL: https://juddocumentservice.mt.gov/getDocByCTrackId?DocId=596054 (accessed 2026-12-30)
- File: z-hertz-motion.txt

**Fact:** The plaintiffs appealed on December 1, 2026.

> On December 1, 2026, the District Court granted Appellees’ cross-motion for summary judgment. Appellants filed their notice of appeal the same day.

### Z2. Montana Free Press, settlement approved

- Type: news; secondary
- Date: December 16, 2026
- URL: https://montanafreepress.org/2026/12/16/indian-education-for-all-settlement-montana (accessed 2026-12-30)
- File: z-mtfp-iefa.txt

**Fact:** The court approved the settlement on Tuesday, December 15, 2026.

> A district court judge on Tuesday approved a settlement agreement between a group of Montana students, families and tribes and the state Office of Public Instruction

### Z3. School Funding Interim Commission, final report

- Type: legislative commission
- Date: September 1, 2026
- URL: https://docs.legmt.gov/download-ticket?ticketId=ba29b713-d402-4b13-a25f-53a880da1e22 (accessed 2026-12-30)
- File: z-sfic-final.txt

**Fact:** The adequacy finding.

> funds is not adequate to meet the requirements set forth in Article X, section 1, of the Montana Constitution. According to the adequacy study, the BASE funding gap stands at approximately $433 million (for FY 2026).

**Fact:** The net shortfall.

> leaving a net shortfall of $213 million.
