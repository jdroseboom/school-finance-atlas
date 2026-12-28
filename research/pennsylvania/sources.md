# Pennsylvania source packet

Built 2026-12-27 by the main session (part S) and three `source-researcher` runs (parts A, B, C).

## Retrieval notes

- The General Assembly's site (www.palegis.us) refused an automated request for robots.txt. Part S was read in the owner's own browser and from PDFs the owner saved. No script requested a page there.
- www.pacodeandbulletin.gov disallows automated access and was not used. ujsportal.pacourts.us refused the docket sheet (401).
- static.case.law disallows all agents in robots.txt. It was used for opinions under the owner's standing rule in `CLAUDE.md`.
- Workbook rows are quoted as the extraction saved them: values without number formatting.

## Cautions

1. **The law controls.** Part S is current through Act 20 of July 12, 2026. Where part A says a statute text was needed or an act number was not found, part S has it. The 2024, 2025 and 2026 School Code acts are Act 55, Act 47 and Act 20.
2. **2026-27 supplements** are set by section 2599.6(a.6)(3) and (a.7)(3), added in 2026. The Department's page (A18) credits only Act 47 of 2025.
3. **Special education size adjustment:** the Department's note (A4) says 0.7. Section 2509.5(bbb)(2)(v)(C) says one-half, and one-half reproduces the Department's figures in all 500 districts.
4. **2025-26 basic education:** the workbook's narrative (A14) is out of date. Use the data sheet: $325,000,000 through the formula.
5. **2026-27 increases:** use $58,000,000 and $55,000,000 (B14, S9), not the $50 million in B6.
6. **Adequacy timeline:** no year count is in the statute. "Nine-year" and "eight-year" are House Appropriations staff descriptions (B5).
7. **Act 1 wage measure:** the act says the preceding calendar year (S7). The Department uses 36 months under Act 6 of 2011 (B15, B17).
8. **Special education tuition:** the 16 percent assumption still applies to brick-and-mortar charter schools. Actual membership applies only to cyber charter schools (S4, S5, B26).
9. **State share of retirement costs:** the rule is at least half, by a formula (A25). B37 gives about 55 percent overall.
10. **The 2023 order** contains declarations only (C8). The $4.6 billion figure is a witness's.
11. **Table 1 in B16** extracts out of order. Nine districts for special education and one for voter-approved debt add to the ten approved.

## Verification

`check-quotes.mjs` was run on each part and on the joined packet. `rebuild-check.py` rebuilds the 2026-27 payments of all 500 districts.

# Part S: the law itself

### S1. Public School Code of 1949, section 2502.56, basic education funding from 2023-24

- Type: statute
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/unconsolidated/law-information?SessYr=1949&SessInd=0&ActNum=014.
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: 24 P.S. § 25-2502.56
- File: s-school-code.txt
- Note: Added by Act 55 of 2024 (P.L.618); amended by Act 47 of 2025 (P.L.244) and Act 20 of 2026 (P.L.220).

**Fact:** Allocation, supplements, weights, indexes and definitions (whole section)

> Section 2502.56.  Student-Weighted Basic Education Funding Beginning with 2023-2024 School Year.--(a)  The General Assembly finds and declares that the student-weighted basic education funding formula is the result of the work of the Basic Education Funding Commission reconstituted under section 123(k).

> (b)  For the 2023-2024 school year and each school year thereafter, the Commonwealth shall pay to each school district a basic education funding allocation which shall consist of the following:

> (1)  An amount equal to the school district's basic education funding allocation for the 2022-2023 school year.

> (2)  A student-based allocation to be calculated as follows:

> (i)  Multiply the school district's student-weighted average daily membership by the median household income index and local effort capacity index.

> (ii)  Multiply the product in subparagraph (i) by the difference between the amount appropriated for the allocation of basic education funding to school districts and the sum of the amounts appropriated for the allocation in paragraph (1) and subsections (c) and (c.1). ((ii) amended Nov. 12, 2025, P.L.244, No.47)

> (iii)  Divide the product in subparagraph (ii) by the sum of the products in subparagraph (i) for all school districts.

> (c)  The Commonwealth shall pay a hold harmless relief supplement as follows:

> (1)  For the most recent fiscal year, for each school district, multiply the product determined in subsection (b)(2)(i) by the amount appropriated for the allocation of basic education funding to school districts under subsection (b).

> (2)  Divide the product in paragraph (1) by the sum of the products in subsection (b)(2)(i).

> (3)  Subtract the amount allocated to the school district under subsection (b) from the quotient in paragraph (2).

> (4)  Determine the greater of zero dollars ($0) or the difference calculated under paragraph (3).

> (5)  Multiply the amount determined in paragraph (4) by zero dollars ($0) except as follows:

> (i)  For the 2023-2024 school year, multiply the amount determined in paragraph (4) by sixty million dollars ($60,000,000).

> (ii)  (Reserved).

> (6)  Divide the product in paragraph (5) by the sum of the amounts determined in paragraph (4).

> (7)  Payments made under this subsection shall be deemed to be part of the school district's allocation amount under subsection (b)(1) for the immediately succeeding school year and each school year thereafter.

> (c.1)  For the 2024-2025 school year, the Commonwealth shall pay an amount equal to five million dollars ($5,000,000) to a school district located in a county of the second class A with a 2021-2022 adjusted average daily membership greater than 5,590 and less than 5,595 and a 2021-2022 current expenditure of less than one hundred ten million dollars ($110,000,000). Payments under this subsection shall be deemed to be part of the school district's allocation amount under subsection (b)(1) for the immediately succeeding school year and each school year thereafter. ((c.1) added Nov. 12, 2025, P.L.244, No.47)

> (c.2)  For the 2025-2026 school year, the Commonwealth shall make supplemental basic education funding payments. Supplemental payments under this subsection shall be deemed to be part of the school district's allocation amount under subsection (b)(1) for the immediately succeeding school year and each school year thereafter. The supplemental payments shall be made as follows:

> (1)  Two million five hundred thousand dollars ($2,500,000) to a school district located in a county of the third class with a 2021-2022 adjusted average daily membership greater than 4,205 and less than 4,210 and a 2021-2022 current expenditure of less than sixty-two million dollars ($62,000,000).

> (2)  One million dollars ($1,000,000) to a school district located in a county of the third class with a 2021-2022 adjusted average daily membership greater than 4,530 and less than 4,540 and a 2021-2022 current expenditure of greater than seventy-eight million dollars ($78,000,000).

> (3)  Three million five hundred thousand dollars ($3,500,000) to a school district located in a county of the second class A with a 2021-2022 adjusted average daily membership greater than 960 and less than 965 and a 2021-2022 current expenditure of greater than twenty-three million dollars ($23,000,000).

> (4)  One million dollars ($1,000,000) to a school district located in a county of the third class with a 2021-2022 adjusted average daily membership greater than 1,615 and less than 1,620 and a 2021-2022 current expenditure of less than twenty-nine million five hundred thousand dollars ($29,500,000).

> ((c.2) added July 12, 2026, P.L.220, No.20)

> (d)  For the purpose of this section:

> (1)  Student-weighted average daily membership for a school district shall be the sum of the following:

> (i)  The average of the school district's three most recent years' average daily membership.

> (ii)  The acute poverty average daily membership calculated as follows:

> (A)  Multiply the school district's acute poverty percentage by its average daily membership.

> (B)  Multiply the product in clause (A) by six-tenths (0.6).

> (iii)  The poverty average daily membership calculated as follows:

> (A)  Multiply the school district's poverty percentage by its average daily membership.

> (B)  Multiply the product in clause (A) by three-tenths (0.3).

> (iv)  The concentrated poverty average daily membership for a qualifying school district with concentrated poverty to be calculated as follows:

> (A)  Multiply the school district's acute poverty percentage by its average daily membership.

> (B)  Multiply the product in clause (A) by three-tenths (0.3).

> (v)  The number of the school district's limited English-proficient students multiplied by six-tenths (0.6).

> (vi)  The average daily membership for the school district's students enrolled in charter schools and cyber charter schools multiplied by two-tenths (0.2).

> (vii)  The sparsity/size adjustment for qualifying school districts with a sparsity/size ratio greater than the sparsity/size ratio that represents the seventieth percentile sparsity/size ratio for all school districts calculated as follows:

> (A)  Divide the school district's sparsity/size ratio by the sparsity/size ratio that represents the seventieth percentile for all school districts.

> (B)  Subtract one (1) from the quotient in clause (A).

> (C)  Multiply the sum of subparagraphs (i), (ii), (iii), (iv), (v) and (vi) by the amount in clause (B).

> (D)  Multiply the product in clause (C) by seven-tenths (0.7).

> (2)  Local effort index for a school district shall be calculated as follows:

> (i)  Determine the school district's local effort factor calculated as follows:

> (A)  Multiply the school district's median household income by its number of households.

> (B)  Divide the school district's local tax-related revenue by the product in clause (A).

> (C)  Multiply the quotient in clause (B) by one thousand (1,000).

> (D)  Divide the product in clause (C) by the Statewide median of clause (C).

> (ii)  Determine the school district's excess spending factor, to be calculated as follows:

> (A)  Divide the school district's current expenditures by the sum of its average daily membership and the amounts in paragraph (1)(ii), (iii), (iv), (v), (vi) and (vii).

> (B)  Divide the quotient in clause (A) by the Statewide median of clause (A).

> (C)  Divide one (1) by the quotient in clause (B).

> (iii)  Multiply the school district's local effort factor by the lesser of one (1) or the school district's excess spending factor.

> (3)  Local capacity index for a qualifying school district shall be calculated as follows:

> (i)  Divide the school district's local tax-related revenue by the sum of its market value and personal income valuation.

> (ii)  Multiply the sum of the school district's market value and personal income valuation by the Statewide median of subparagraph (i).

> (iii)  Determine the school district's local capacity per student by dividing the product in subparagraph (ii) by the sum of its average daily membership and the amounts in paragraph (1)(ii), (iii), (iv), (v), (vi) and (vii).

> (iv)  If the school district's local capacity per student is less than the Statewide median of subparagraph (iii):

> (A)  Divide the school district's local capacity per student by the Statewide median.

> (B)  Subtract the quotient in clause (A) from one (1).

> (4)  Local effort capacity index for a school district shall equal the sum of its local effort index and local capacity index.

> (5)  The data used to calculate the factors and indexes in this section shall be based on the most recent years for which data is available as determined by the Department of Education and be fixed as of the first day of June preceding the school year in which the allocation occurs. Data fixed on the first day of June shall be revised by the Department of Education if it is subsequently found to be incorrect.

> (e)  For purposes of this section:

> (1)  "Acute poverty percentage" shall mean the number of children six (6) to seventeen (17) years of age living in a household where the ratio of income to poverty is less than one hundred percent (100%) of the Federal poverty guidelines divided by the total number of children six (6) to seventeen (17) years of age as determined by the average of the three most recent five-year estimates of the United States Census Bureau's American Community Survey.

> (2)  "Current expenditures" shall mean the General Fund expenditures in functional classifications of instruction, support services and operation of noninstructional services. Beginning with the 2016-2017 school year, "current expenditures" shall mean the General Fund expenditures in functional classifications of instruction, support services and operation of noninstructional services, minus General Fund revenues for tuition from patrons.

> (3)  "Households" shall mean the number of households in each school district as determined by the average of the three most recent five-year estimates of the United States Census Bureau's American Community Survey.

> (4)  "Median household income" shall mean the median household income for school districts and the State as determined by the average of the three most recent five-year estimates of the United States Census Bureau's American Community Survey.

> (5)  "Median household income index" shall mean a number calculated as follows:

> (i)  Divide a school district's median household income by the State median household income.

> (ii)  Divide one (1) by the quotient in subparagraph (i).

> (6)  "Poverty percentage" shall mean the number of children six (6) to seventeen (17) years of age living in a household where the ratio of income to poverty is between one hundred percent (100%) and one hundred eighty-four percent (184%) of the Federal poverty guidelines divided by the total number of children six (6) to seventeen (17) years of age as determined by the average of the three most recent five-year estimates of the United States Census Bureau's American Community Survey.

> (7)  "Qualifying school district with concentrated poverty" shall mean a school district where in any of the three most recent five-year estimates of the United States Census Bureau's American Community Survey the number of children six (6) to seventeen (17) years of age living in a household where the ratio of income to poverty is less than one hundred percent (100%) of the Federal poverty guidelines divided by the total number of children six (6) to seventeen (17) years of age is equal to or greater than thirty percent (30%).

> (8)  "Size ratio" shall mean a number calculated as follows:

> (i)  Divide the average of a school district's three (3) most recent years' average daily membership by the Statewide average of the three (3) most recent years' average daily membership for all school districts.

> (ii)  Multiply the amount in subparagraph (i) by five-tenths (0.5).

> (iii)  Subtract the amount in subparagraph (ii) from one (1).

> (9)  "Sparsity ratio" shall mean a number calculated as follows:

> (i)  Divide the average of a school district's three (3) most recent years' average daily membership by its total square miles as reported in the latest decennial census as reported by the United States Census Bureau.

> (ii)  Divide the State total average daily membership by the State total square miles.

> (iii)  Divide the quotient in subparagraph (i) by the quotient in subparagraph (ii).

> (iv)  Multiply the quotient in subparagraph (iii) by five-tenths (0.5).

> (v)  Subtract the product in subparagraph (iv) from one (1).

> (10)  "Sparsity/size ratio" shall mean a number calculated by adding the following amounts:


### S2. Public School Code of 1949, section 2599.6, Ready-to-Learn Block Grant, adequacy and tax equity supplements

- Type: statute
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/unconsolidated/law-information?SessYr=1949&SessInd=0&ActNum=014.
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: 24 P.S. § 25-2599.6
- File: s-school-code.txt

**Fact:** Foundation amount, adequacy, tax equity and minimum supplements; bar on referendum exceptions

> (a.5)  For the 2024-2025 school year and each school year thereafter, each school entity shall receive a Ready-to-Learn Block Grant foundation amount not less than the amount allocated or awarded to the school entity from the appropriation for the Ready-to-Learn Block Grant during the immediately preceding school year. ((a.5) added July 11, 2024, P.L.618, No.55)

> (a.6)  The Commonwealth shall pay an adequacy supplement from the Ready-to-Learn Block Grant appropriation as follows:

> (1)  For the 2024-2025 school year:

> (i)  Multiply the amount determined in subsection (f)(1) by $493,798,000.

> (ii)  Divide the product in subparagraph (i) by the sum of the amounts determined in subsection (f)(1).

> (2)  For the 2025-2026 school year:

> (i)  Divide the amount determined in subsection (f)(1) by the sum of the amounts determined in subsection (f)(1) for each school district.

> (ii)  Multiply the quotient determined in subparagraph (i) by $526,440,000.

> ((2) amended Nov. 12, 2025, P.L.244, No.47)

> (3)  For the 2026-2027 school year:

> (i)  Divide the amount determined in subsection (f)(1) by the sum of the amounts determined in subsection (f)(1) for each school district.

> (ii)  Multiply the quotient determined in subparagraph (i) by $526,440,000.

> ((3) added July 12, 2026, P.L.220, No.20)

> ((a.6) added July 11, 2024, P.L.618, No.55)

> (a.7)  The Commonwealth shall pay a tax equity supplement from the Ready-to-Learn Block Grant appropriation as follows:

> (1)  For the 2024-2025 school year:

> (i)  Multiply the amount determined in subsection (g)(1) by $32,202,000.

> (ii)  Divide the product in subparagraph (i) by the sum of the amounts determined in (g)(1).

> (2)  For the 2025-2026 school year:

> (i)  Subtract the amount received under paragraph (1) from the amount determined in subsection (g)(1).

> (ii)  Divide the difference in subparagraph (i) by the sum of the amounts determined in subparagraph (i) for each school district.

> (iii)  Multiply the quotient determined in subparagraph (ii) by $32,202,000.

> ((2) amended Nov. 12, 2025, P.L.244, No.47)

> (3)  For the 2026-2027 school year:

> (i)  Divide the amount determined in subsection (g)(1) by the sum of the amounts determined in subsection (g)(1) for each school district.

> (ii)  Multiply the quotient determined in subparagraph (i) by $32,202,000.

> ((3) added July 12, 2026, P.L.220, No.20)

> (a.8)  No school district that receives funding under subsection (a.6) or (a.7) shall seek a referendum exception under section 333 of the act of June 27, 2006 (1st Sp.Sess., P.L.1873, No.1), known as the Taxpayer Relief Act, for the 2025-2026, 2026-2027 and 2027-2028 school years. A school district is not required to apply for and receive the funding under subsection (a.6) or (a.7) for which it is eligible. ((a.8) amended July 12, 2026, P.L.220, No.20)

> (a.9)  The Commonwealth shall pay a minimum allocation supplement, for which the provisions under subsections (b)(1), (c)(3) and (d)(2) shall apply, from the Ready-to-Learn Block Grant appropriation as follows:

> (1)  For the 2025-2026 school year:

> (i)  If the sum of the amounts determined under subsections (a.6)(2)(ii) and (a.7)(2) for the school district is less than $50,000, the difference of $50,000 minus the sum of the amounts determined under subsections (a.6)(2)(ii) and (a.7)(2) for the school district.

> (ii)  If the sum of the amounts determined under subsections (a.6)(2)(ii) and (a.7)(2) for the school district is greater than or equal to $50,000, $0.

> (2)  For the 2026-2027 school year:

> (i)  If the sum of the amounts determined under subsections (a.6)(3)(ii) and (a.7)(3)(ii) for the school district is less than $50,000, the difference of $50,000 minus the sum of the amounts determined under subsections (a.6)(3)(ii) and (a.7)(3)(ii) for the school district.

> (ii)  If the sum of the amounts determined under subsections (a.6)(3)(ii) and (a.7)(3)(ii) for the school district is greater than or equal to $50,000, $0.

> ((2) amended July 12, 2026, P.L.220, No.20)

> ((a.9) added Nov. 12, 2025, P.L.244, No.47)


**Fact:** Allowed uses (opening)

> (b)  (1)  Except as provided in subsection (g)(3), funding received by a school entity under subsections (a.5) and (a.6) shall be used to establish, maintain or expand any of the following programs or activities:


**Fact:** Reports, charter tuition treatment, data date, adequacy gap, poverty adjustments, tax equity gap and uses

> (c)  (1)  Through the 2023-2024 fiscal year, to be eligible to receive funding under this section, each school entity shall submit a plan for approval to the department outlining how the funding will be used.

> (2)  Within 30 days of notice of funding on a form developed by the department, a school district shall indicate how it intends to use funding on programs or activities to improve student academic progress.

> (3)  Beginning in the 2024-2025 fiscal year, within 60 days after the conclusion of a school year in which a school district received money under subsection (a.5) or (a.6), the school district shall submit to the Department of Education in a form and manner determined by the Department of Education a report summarizing how the money received under subsection (a.5) or (a.6) was used in accordance with the allowable uses under subsection (b). The information in the report shall at a minimum:

> (i)  Indicate the amount of funds expended on programs or activities to improve student academic progress programs or activities.

> (ii)  Identify whether the funds were used to establish, maintain or expand the programs or activities to improve student academic progress.

> (iii)  Describe how the programs or activities for which the funds were used improved student academic progress.

> (4)  The Department of Education shall publish the reports submitted under paragraph (2) on the Department of Education's publicly accessible Internet website.

> ((c) amended July 11, 2024, P.L.618, No.55)

> (d)  (1)  The amount equal to the revenues received by a school district under subsections (a)(2) and (a.7), including payments made under subsection (a.7) that have been deemed to be part of the school district's Ready-to-Learn Block Grant foundation amount under subsection (a.5), shall not be included in the school district's budgeted total expenditure per average daily membership used to calculate the amount to be paid to a charter school under section 1725-A(a)(2) and (3).

> (2)  Notwithstanding subsection (b), a school district may spend the money received under subsections (a.5) and (a.6) on increased charter school tuition costs.

> ((d) amended July 11, 2024, P.L.618, No.55)

> (e)  (1)  The data used to calculate the factors under subsections (f) and (g) shall be based on the most recent data that was available as of June 1, 2023, allowing for corrections and revisions as determined by the department.

> (2)  Student-weighted average daily membership for a school district shall be the sum of the following:

> (i)  The student-weighted average daily membership calculated for the 2022-2023 school year under section 2502.53(c)(1).

> (ii)  The weighted special education student headcount calculated as the sum of the following:

> (A)  The most recent three-year average of the number of special education students who reside in the school district for which the annual expenditure is in Category 1 in accordance with section 2509.5 multiplied by sixty-four hundredths (0.64).

> (B)  The most recent three-year average of the number of special education students who reside in the school district for which the annual expenditure is in Category 2 in accordance with section 2509.5 multiplied by four and three hundredths (4.03).

> (C)  The most recent three-year average of the number of special education students who reside in the school district for which the annual expenditure is in Category 3 in accordance with section 2509.5 multiplied by nine and thirty-seven hundredths (9.37).

> (3)  As used in this section, the following words and phrases shall have the meanings given to them in this paragraph:

> "Current expenditures" shall have the same meaning as in section 2502.53.

> "Local effort rate" shall mean a school district's local tax-related revenue divided by the sum of its market value and personal income valuation.

> "Local tax-related revenue" shall have the same meaning as in section 2502.53.

> ((e) amended July 11, 2024, P.L.618, No.55)

> (f)  The provisions in this subsection relate to the adequacy supplement. The following shall apply:

> (1)  The department shall calculate an adequacy gap for each school district as follows:

> (i)  For each school district, multiply $14,120 by the school district's student-weighted average daily membership calculated under subsection (e)(2).

> (ii)  Subtract the school district's current expenditures from the amount calculated for the school district under subparagraph (i).

> (iii)  Determine the greater of $0 or the difference calculated under subparagraph (ii).

> (iv)  Subtract the adequacy adjustment under paragraph (3) from the amount determined in subparagraph (iii). For the 2025-2026 fiscal year and each fiscal year thereafter, the adequacy adjustment determined in paragraph (3) for each school district shall be zero.

> (v)  Add the poverty adjustment under paragraph (4) to the difference in subparagraph (iv).

> ((1) amended Nov. 12, 2025, P.L.244, No.47)

> (2)  The department shall determine the following:

> (i)  The local effort rate that represents the thirty-third percentile local effort rate for all school districts.

> (ii)  The local effort rate that represents the sixty-sixth percentile local effort rate for all school districts.

> (3)  The department shall calculate an adequacy adjustment for the purpose under paragraph (1)(iv) for each school district as follows:

> (i)  For a school district that meets all of the following criteria, subparagraph (ii) shall apply:

> (A)  Has an amount greater than $0 under paragraph (1)(ii).

> (B)  Has a local effort rate less than the amount determined under paragraph (2)(i).

> (C)  Has a ten-year percentage change in average daily membership less than 10%.

> (ii)  The adequacy adjustment shall be calculated as follows:

> (A)  Multiply the amount determined in paragraph (2)(i) by the sum of the school district's market value and personal income.

> (B)  Subtract the school district's local tax-related revenue from the school district's product in clause (A).

> (iii)  For a school district that meets all of the following criteria, subparagraph (iv) shall apply:

> (A)  Has an amount greater than $0 under paragraph (1)(ii).

> (B)  Has a local effort rate less than the amount determined under paragraph (2)(ii).

> (C)  Has a ten-year percentage change in average daily membership greater than or equal to 10%.

> (D)  Has a local capacity per student under section 2502.53(c)(3)(iii) above the Statewide median of all school districts under section 2502.53(c)(3)(iii).

> (iv)  The adequacy adjustment shall be calculated as follows:

> (A)  Multiply the amount determined in paragraph (2)(ii) by the sum of the school district's market value and personal income.

> (B)  Subtract the school district's local tax-related revenue from the school district's product in clause (A).

> (v)  For all other school districts that do not meet the criteria in subparagraph (i) or (iii), the adequacy adjustment shall be 0.

> (4)  The poverty adjustment for the purpose under paragraph (1)(v) shall be as follows:

> (i)  $14,400,000 for a school district located in a county of the second class A with a 2021-2022 adjusted average daily membership greater than 7,035 and less than 7,040 and a 2021-2022 current expenditure of less than $140,000,000.

> (ii)  $2,000,000 for a school district located in a county of the third class with a 2021-2022 adjusted average daily membership greater than 1,615 and less than 1,620 and a 2021-2022 current expenditure of less than $30,000,000.

> (iii)  $4,800,000 for a school district located in a county of the third class with a 2021-2022 adjusted average daily membership greater than 2,352 and less than 2,357 and a 2021-2022 current expenditure of less than $40,000,000.

> (iv)  $2,400,000 for a school district located in a county of the second class A with a 2021-2022 adjusted average daily membership greater than 3,390 and less than 3,395 and a 2021-2022 current expenditure of less than $70,000,000.

> (v)  $4,000,000 for a school district located in a county of the second class with a 2021-2022 adjusted average daily membership greater than 4,445 and less than 4,450 and a 2021-2022 current expenditure of less than $100,000,000.

> (vi)  $10,000,000 for a school district located in a county of the second class A with a 2021-2022 adjusted average daily membership greater than 4,695 and less than 4,700 and a 2021-2022 current expenditure of less than $100,000,000.

> (vii)  $17,600,000 for a school district located in a county of the second class A with a 2021-2022 adjusted average daily membership greater than 8,410 and less than 8,415 and a 2021-2022 current expenditure of less than $160,000,000.

> (viii)  $9,600,000 for a school district located in a county of the second class A with a 2021-2022 adjusted average daily membership greater than 5,590 and less than 5,595 and a 2021-2022 current expenditure of less than $110,000,000.

> (ix)  $19,200,000 for a school district located in a county of the third class with a 2021-2022 adjusted average daily membership greater than 8,495 and less than 8,500 and a 2021-2022 current expenditure of less than $125,000,000.

> (x)  $20,000,000 for a school district located in a county of the third class with a 2021-2022 adjusted average daily membership greater than 10,120 and less than 10,125 and a 2021-2022 current expenditure of less than $160,000,000.

> (xi)  $24,000,000 for a school district located in a county of the second class A with a 2021-2022 adjusted average daily membership greater than 10,180 and less than 10,185 and a 2021-2022 current expenditure of less than $230,000,000.

> ((f) added July 11, 2024, P.L.618, No.55)

> (g)  The provisions in this subsection relate to the tax equity supplement. The following shall apply:

> (1)  The department shall calculate a tax equity gap for each school district as follows:

> (i)  The department shall determine the local effort rate that represents the ninetieth percentile local effort rate for all school districts.

> (ii)  Multiply the amount determined in subparagraph (i) by the sum of the school district's market value and personal income.

> (iii)  Subtract the school district's product in subparagraph (ii) from the school district's local tax-related revenue.

> (iv)  Determine the greater of $0 or the difference calculated in subparagraph (iii) for each school district.

> (v)  Multiply the amount determined under subparagraph (iv) by a local capacity per student factor calculated as follows for each school district:

> (A)  Divide the school district's local capacity per student determined under section 2502.53(c)(3)(iii) by the Statewide median of all school districts under section 2502.53(c)(3)(iii).

> (B)  Subtract one from the quotient calculated under clause (A).

> (C)  Subtract the difference calculated under clause (B) from one.

> (D)  Determine the lesser of one or the difference calculated under clause (C).

> (2)  (Reserved).

> (3)  For money available to a school district under subsection (a.7), including payments made under subsection (a.7) that have been deemed to be part of the school district's Ready-to-Learn Block Grant foundation amount under subsection (a.5), the following shall apply:

> (i)  Within 30 days of the effective date of a State law providing for the appropriation for the Ready-to-Learn Block Grant, the department shall notify each school district of the amount of money available to be received by the school district, the allowable uses of the money and the process by which a school district may apply to the department and receive the money.

> (ii)  To be eligible to receive available money, the local board of school directors must adopt a resolution in conjunction with actions taken in accordance with the adoption and submission requirements under section 311(a) and (d) of the Taxpayer Relief Act, related to the adoption of preliminary budgets that declares the school district's intent to receive and use the available money for a purpose specified under subparagraph (iii) during the subsequent fiscal year for which the money has been appropriated by the General Assembly.

> (iii)  A local board of school directors that adopts a resolution under subparagraph (ii) shall use any money received for any of the following purposes:

> (A)  Mitigating or preventing an increase in the millage rate of real estate property taxes levied by the school district.

> (B)  Supplementing the amount calculated by the school district for the homestead and farmstead exclusion under section 342 of the Taxpayer Relief Act.

> (C)  Establishing, maintaining or expanding a program provided by the school district that supplements the rebates provided under Chapter 13 of the Taxpayer Relief Act.

> (D)  Mitigating or replacing the loss of revenue received by the school district resulting from a decision of a court of this Commonwealth within the previous five years relating to an assessment appeal under Article V of the act of May 22, 1933 (P.L.853, No.155), known as The General County Assessment Law.

> (E)  Reducing debt.

> (4)  The department shall post on its publicly accessible Internet website information regarding the actions taken by each local board of school directors under paragraph (3)(ii) and use of the money available under subsection (a.7), including payments made under subsection (a.7) that have been deemed to be part of the school district's base Ready-to-Learn Block Grant amount under subsection (a.5), by each local board of school directors as specified under paragraph (3)(iii).

> ((g) added July 11, 2024, P.L.618, No.55)

> (h)  As used in this section, the following words and phrases shall have the meanings given to them in this subsection:

> "Department" shall mean the Department of Education of the Commonwealth.

> "School entity" shall mean a school district, charter school, regional charter school or cyber charter school.

> ((h) added July 11, 2024, P.L.618, No.55)

> (2599.6 amended Nov. 6, 2017, P.L.1142, No.55)


### S3. Public School Code of 1949, section 2509.5(bbb), special education funding

- Type: statute
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/unconsolidated/law-information?SessYr=1949&SessInd=0&ActNum=014.
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: 24 P.S. § 25-2509.5(bbb)
- File: s-school-code.txt

**Fact:** Base amount and student-based allocation

> (bbb)  (1)  During the 2016-2017 school year and each school year thereafter, except the 2020-2021 school year which shall be governed by subsection (ccc), each school district shall receive an amount equal to the amount it received for the 2013-2014 school year under subsection (aaa) and a student-based allocation. The total amount available to distribute to school districts through the student-based allocation shall equal the difference between the amount allocated for special education payments for school districts and the sum of the amounts received under subsection (aaa) for the 2013-2014 school year to all school districts. The student-based allocation for each school district shall be calculated as follows: (Intro. par. amended June 5, 2020, P.L.223, No.30)

> (i)  Multiply the sum of the school district's weighted special education student headcount and its sparsity/size adjustment calculated under paragraph (2)(v) by its market value/income aid ratio and its equalized millage multiplier calculated under paragraph (2)(vi).

> (ii)  Multiply the product under subparagraph (i) by the total amount available for the student-based allocation.

> (iii)  Divide the product under subparagraph (ii) by the sum of the products under subparagraph (i) for all school districts.

> (2)  For the purposes of paragraph (1)(i):

> (i)  Except as otherwise provided in subparagraph (i.1), the weighted special education student headcount for each school district shall be the sum of the following:

> (A)  The number of special education students who reside in the school district for which the annual expenditure is in Category 1 multiplied by one and fifty-one hundredths (1.51).

> (B)  The number of special education students who reside in the school district for which the annual expenditure is in Category 2 multiplied by three and seventy-seven hundredths (3.77).

> (C)  The number of special education students who reside in the school district for which the annual expenditure is in Category 3 multiplied by seven and forty-six hundredths (7.46).

> ((i) amended July 8, 2022, P.L.620, No.55)

> (i.1)  Beginning in the 2022-2023 school year and each year thereafter, the weighted special education student headcount for each school district shall be the sum of the following:

> (A)  The most recent three-year average of the number of special education students who reside in the school district for which the annual expenditure is in Category 1 multiplied by one and sixty-four hundredths (1.64).

> (B)  The most recent three-year average of the number of special education students who reside in the school district for which the annual expenditure is in Category 2 multiplied by three and eight hundredths (3.08).

> (C)  The most recent three-year average of the number of special education students who reside in the school district for which the annual expenditure is in Category 3 multiplied by six and thirty-four hundredths (6.34).

> ((i.1) added July 8, 2022, P.L.620, No.55)

> (ii)  The sparsity ratio shall be calculated for each school district as follows:

> (A)  Divide the school district's average daily membership per square mile by the Commonwealth's average daily membership per square mile.

> (B)  Multiply the quotient under clause (A) by one-half (0.5).

> (C)  Subtract the product under clause (B) from one (1).

> (iii)  The size ratio for each school district shall be calculated as follows:

> (A)  Divide the school district's average daily membership by the average of the average daily membership of all school districts.

> (B)  Multiply the quotient under clause (A) by one-half (0.5).

> (C)  Subtract the product under clause (B) from one (1).

> (iv)  The sparsity/size ratio for each school district shall be calculated by adding forty percent (40%) of the sparsity ratio and sixty percent (60%) of the size ratio.

> (v)  The sparsity/size adjustment for qualifying school districts with a sparsity/size ratio greater than the sparsity/size ratio that represents the seventieth percentile of the sparsity/size ratio for all school districts shall be calculated as follows:

> (A)  Divide the school district's sparsity/size ratio by the sparsity/size ratio that represents the seventieth percentile of the sparsity/size ratio for all school districts.

> (B)  Subtract one (1) from the quotient under clause (A).

> (C)  Multiply the remainder under clause (B) by one-half (0.5).

> (D)  Multiply the product under clause (C) by the school district's weighted special education student headcount.

> (vi)  The equalized millage multiplier for each school district shall be calculated as follows:

> (A)  For a school district with an equalized millage rate greater than or equal to the equalized millage rate that represents the seventieth percentile of the equalized millage rate of all school districts, the school district's equalized millage multiplier shall be one (1).

> (B)  For a school district with an equalized millage rate less than the equalized millage rate that represents the seventieth percentile of the equalized millage rate of all school districts, the school district's equalized millage multiplier shall be calculated by dividing the school district's equalized millage rate by the equalized millage rate that represents the seventieth percentile of the equalized millage rate of all school districts.

> (vii)  The dollar ranges for the annual expenditure amounts designated as Category 1, Category 2 and Category 3 under subparagraph (i) shall be based on the information reported to the department under section 1372(8). For the purposes of subparagraph (i), Category 3 shall be the sum of the students reported in Categories 3A and 3B under section 1372(8), and for any school year in which information is compiled and available for Category 1A and Category 1B under section 1372(8), Category 1 shall be the sum of Category 1A and Category 1B. ((vii) amended July 8, 2022, P.L.620, No.55)

> (viii)  The data used to calculate the provisions under subparagraphs (ii), (iii) and (vi) shall be averaged for the three most recent years for which data is available as determined by the Department of Education. ((viii) amended July 8, 2022, P.L.620, No.55)

> (ix)  The data used for the calculations made in this section shall be fixed as of the first day of June preceding the school year in which the allocation occurs. Data fixed on the first day of June shall be revised by the Department of Education if it is subsequently found to be incorrect. ((ix) added July 8, 2022, P.L.620, No.55)

> ((bbb) added July 13, 2016, P.L.716, No.86)


### S4. Public School Code of 1949, section 1725-A, funding for charter schools

- Type: statute
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/unconsolidated/law-information?SessYr=1949&SessInd=0&ActNum=014.
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: 24 P.S. § 17-1725-A
- File: s-school-code.txt

**Fact:** Tuition calculation, payment, reporting

> Section 1725-A.  Funding for Charter Schools.--(a)  Funding for a charter school shall be provided in the following manner:

> (1)  There shall be no tuition charge for a resident or nonresident student attending a charter school.

> (2)  For non-special education students, the charter school shall receive for each student enrolled no less than the budgeted total expenditure per average daily membership of the prior school year, as defined in section 2501(20), minus the budgeted expenditures of the district of residence for nonpublic school programs; adult education programs; community/junior college programs; student transportation services; for special education programs; facilities acquisition, construction and improvement services; and other financing uses, including debt service and fund transfers as provided in the Manual of Accounting and Related Financial Procedures for Pennsylvania School Systems established by the department. This amount shall be paid by the district of residence of each student.

> (3)  For special education students, the charter school shall receive for each student enrolled the same funding as for each non-special education student as provided in clause (2), plus an additional amount determined by dividing the district of residence's total special education expenditure by the product of multiplying the combined percentage of section 2509.5(k) times the district of residence's total average daily membership for the prior school year. This amount shall be paid by the district of residence of each student.

> (4)  A charter school may request the intermediate unit in which the charter school is located to provide services to assist the charter school to address the specific needs of exceptional students. The intermediate unit shall assist the charter school and bill the charter school for the services. The intermediate unit may not charge the charter school more for any service than it charges the constituent districts of the intermediate unit.

> (5)  Payments shall be made to the charter school in twelve (12) equal monthly payments, by the fifth day of each month, within the operating school year. A student enrolled in a charter school shall be included in the average daily membership of the student's district of residence for the purpose of providing basic education funding payments and special education funding pursuant to Article XXV. If a school district fails to make a payment to a charter school as prescribed in this clause, the secretary shall deduct the estimated amount, as documented by the charter school, from any and all State payments made to the district after receipt of documentation from the charter school. No later than October 1 of each year, a charter school shall submit to the school district of residence of each student final documentation of payment to be made based on the average daily membership for the students enrolled in the charter school from the school district for the previous school year. If a school district fails to make payment to the charter school, the secretary shall deduct and pay the amount as documented by the charter school from any and all State payments made to the district after receipt of documentation from the charter school from the appropriations for the fiscal year in which the final documentation of payment was submitted to the school district of residence. ((5) amended July 13, 2016, P.L.716, No.86)

> (6)  Within thirty (30) days after the secretary makes the deduction described in clause (5), a school district may notify the secretary that the deduction made from State payments to the district under this subsection is inaccurate. The secretary shall provide the school district with an opportunity to be heard concerning whether the charter school documented that its students were enrolled in the charter school, the period of time during which each student was enrolled, the school district of residence of each student and whether the amounts deducted from the school district were accurate.

> (7)  Beginning November 1, 2024, and each year thereafter, each school district shall report the per-student amount to be paid and the component financial data used to calculate the per-student amount to be paid in clauses (2) and (3) and section 1725.1-A for the current school year in a manner and form prescribed by the department. Any subsequent revision to the information reported under this clause shall be reported to the department within fifteen (15) days of the revision. The department shall post the information received under this clause within thirty (30) days of receipt in an electronic format on the department's publicly accessible Internet website. ((7) added July 11, 2024, P.L.618, No.55)

> ((a) amended June 29, 2002, P.L.524, No.88)

> (b)  The Commonwealth shall provide temporary financial assistance to a school district due to the enrollment of students in a charter school who attended a nonpublic school in the prior school year in order to offset the additional costs directly related to the enrollment of those students in a public charter school. The Commonwealth shall pay the school district of residence of a student enrolled in a nonpublic school in the prior school year who is attending a charter school an amount equal to the school district of residence's basic education subsidy for the current school year divided by the district's average daily membership for the prior school year. This payment shall occur only for the first year of the attendance of the student in a charter school, starting with school year 1997-1998. Total payments of temporary financial assistance to school districts on behalf of a student enrolling in a charter school who attended a nonpublic school in the prior school year shall be limited to funds appropriated for this program in a fiscal year. If the total of the amount needed for all students enrolled in a nonpublic school in the prior school year who enroll in a charter school exceeds the appropriation for the temporary financial assistance program, the amount paid to a school district for each qualifying student shall be pro rata reduced. Receipt of funds under this subsection shall not preclude a school district from applying for a grant under subsection (c).


### S5. Public School Code of 1949, section 1725.1-A, funding for cyber charter schools

- Type: statute
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/unconsolidated/law-information?SessYr=1949&SessInd=0&ActNum=014.
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: 24 P.S. § 17-1725.1-A
- File: s-school-code.txt

**Fact:** Whole section, as amended November 12, 2025

> Section 1725.1-A.  Funding for Cyber Charter Schools.--(a)  There shall be no tuition charge for a resident or nonresident student attending a cyber charter school.

> (b)  Notwithstanding section 1725-A(a)(2) and (3), per-student funding amounts for non-special education students and special education students attending a cyber charter school shall be calculated in accordance with this section and shall be paid by the school district of residence of each student.

> (c)  Effective January 1, 2025, through the end of the 2024-2025 school year, for special education students, a cyber charter school shall receive for each student enrolled the lesser of:

> (1)  the amount calculated under section 1725-A(a)(3); or

> (2)  the same funding as for each non-special education student as provided in section 1725-A(a)(2), plus an additional amount determined by dividing the district of residence's total special education expenditure by the school district of residence's total special education average daily membership for the prior school year.

> (d)  For the 2024-2025 school year, the monthly payments for July through December for special education students shall be based upon the rate calculated under section 1725-A(a)(3) and the monthly payments for January through June for special education students shall be based upon the rate calculated in subsection (c).

> (e)  For the 2025-2026 school year and each school year thereafter, for non-special education students, a cyber charter school shall receive for each student enrolled an amount calculated as follows:

> (1)  The amount under section 1725-A(a)(2) adjusted as follows:

> (i)  The budgeted expenditures of the school district shall include the following additional deductions: tuition paid to cyber charter schools for non-special education students; tax assessment and collection services; sixty per centum of student activities; and sixty per centum of operations and maintenance of plant services.

> (ii)  The average daily membership of the school district for students enrolled in a cyber charter school shall be deducted from the average daily membership of the school district.

> (2)  Multiply the amount determined under paragraph (1) by the following:

> (i)  For a school district of the first class A, the lesser of one (1) or the amount determined under section 2502.56(d)(2)(ii) for the school district for the most recent year available as of the first day of June preceding the school year for which the per-student funding amounts apply.

> (ii)  For all other school districts, one (1).

> (f)  For the 2025-2026 school year and each school year thereafter, for special education students, a cyber charter school shall receive for each student enrolled the lesser of:

> (1)  the same funding as for each non-special education student as provided in section 1725-A(a)(2), plus an additional amount determined by dividing the school district of residence's total special education expenditure by the school district of residence's total special education average daily membership for the prior school year; or

> (2)  the amount determined under subsection (e) for the school district multiplied by one and eighty-nine hundredths (1.89).

> (g)  Notwithstanding section 1725-A(a)(5), payments shall be made to the cyber charter school in twelve (12) equal monthly payments, by the fifth day of each month, within the operating school year. A student enrolled in a cyber charter school shall be included in the average daily membership of the student's school district of residence for the purpose of providing basic education funding payments and special education funding pursuant to Article XXV. If a school district fails to make a payment to a cyber charter school as prescribed in this subsection, the secretary shall deduct the estimated amount, as documented by the cyber charter school using the most recently available per-student amounts posted under section 1725-A(a)(7), from any and all State payments made to the district after receipt of documentation from the cyber charter school. The secretary shall not make a deduction on behalf of a cyber charter school unless the documentation from the cyber charter school uses the per-student amount that is posted under section 1725-A(a)(7). No later than October 1 of each year, a cyber charter school shall submit to the school district of residence of each student final documentation of payment to be made using the per-student amounts posted under section 1725-A(a)(7) and the average daily membership for the students enrolled in the cyber charter school from the school district for the previous school year. If a school district fails to make payment to the cyber charter school, the secretary shall deduct and pay the amount as documented by the cyber charter school using the per-student amounts posted under section 1725-A(a)(7) from any and all State payments made to the school district after receipt of documentation from the cyber charter school from the appropriations for the fiscal year in which the final documentation of payment was submitted to the school district of residence.

> (h)  Notwithstanding section 1725-A(a)(6), not later than thirty (30) days after the secretary makes the deduction described in subsection (g), a school district may notify the secretary that the deduction made from State payments to the school district under this subsection is inaccurate. The secretary shall provide the school district with an opportunity to be heard concerning whether the cyber charter school documented that its students were enrolled in the cyber charter school, the period of time during which each student was enrolled, the school district of residence of each student and whether the amounts deducted from the school district were accurate.

> (1725.1-A amended Nov. 12, 2025, P.L.244, No.47)


### S6. Public School Code of 1949, smaller provisions

- Type: statute
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/unconsolidated/law-information?SessYr=1949&SessInd=0&ActNum=014.
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: sections named in each fact
- File: s-school-code.txt

**Fact:** Section 123(k): basic education commission meets every five years

> (k)  (1)  Every five (5) years, the commission shall be reconstituted in accordance with subsection (c), shall meet and hold public hearings to review the operation of the basic education funding provisions of this section, shall make a further report and shall issue the report to the recipients listed in subsection (i)(12).


**Fact:** Section 122(k): special education commission meets every five years

> (k)  (1)  Every five (5) years the commission shall be reconstituted in accordance with subsection (c) and shall meet and hold public hearings to review the operation of the special education funding provisions of this section, shall make a further report and shall issue the report to the recipients listed in subsection (i)(5). When in receipt of a further report recommending changes to the special education funding formula, the General Assembly shall consider and take action to enact the formula into law in accordance with subsection (j).


**Fact:** Section 2509.8(e) to (h): extraordinary special education expenses (contingency fund)

> (f)  (i)  For the 2016-2017 school year and each school year thereafter, an amount equal to one percent (1%) of the special education appropriation shall be distributed to school districts and charter schools for extraordinary expenses incurred in providing a special education program or service to one or more students with disabilities as approved by the Secretary of Education. Such special education program or service shall include, but not be limited to, the transportation of students with disabilities; services related to occupational therapy, physical therapy, speech and language, hearing impairments or visual impairments; or training in orientation and mobility for children who are visually impaired or blind.

> (ii)  Funds distributed to a school district or charter school under this subsection shall be allocated for students for which expenses are incurred on an annual basis that are equal to or greater than seventy-five thousand dollars ($75,000) as follows:

> (A)  For a student for whom expenses are equal to or greater than seventy-five thousand dollars ($75,000) and less than or equal to one hundred thousand dollars ($100,000), subtract the State subsidies paid on behalf of the student to the school district or, for a student enrolled in a charter school, the charter school payment received by the charter school where the child is enrolled from the expense incurred for the student and multiply the difference by the school district's or charter school's market value/personal income aid ratio.

> (B)  For a student for which expenses are greater than one hundred thousand dollars ($100,000), subtract the State subsidies paid on behalf of the student to the school district or, for a student enrolled in a charter school, the charter school payment received by the charter school where the child is enrolled from the expense incurred for the student.

> (iii)  No school district or charter school shall in any school year receive an amount under subclause (i) which exceeds the total amount of funding available multiplied by the percentage equal to the greatest percentage of the State's special education students enrolled in a school district or charter school.

> (g)  For the 2025-2026 school year, an amount equal to five million dollars ($5,000,000) from uncommitted, unexpended funds available in the special education appropriation shall be distributed to charter schools established under section 1717-A in a school district of the first class for extraordinary expenses incurred in providing a special education program or service to one or more students with disabilities as approved by the Secretary of Education. The following shall apply:

> (h)  For the 2026-2027 school year and each year thereafter, an amount equal to five million dollars ($5,000,000) from the special education appropriation shall be distributed to charter schools established under section 1717-A in a school district of the first class for extraordinary expenses incurred in providing a special education program or service to one or more students with disabilities as approved by the Secretary of Education. The following shall apply:


**Fact:** Section 2541(a): pupil transportation

> Section 2541.  Payments on Account of Pupil Transportation.--(a)  School districts shall be paid by the Commonwealth for every school year on account of pupil transportation which, and the means and contracts providing for which, have been approved by the Department of Education, in the cases hereinafter enumerated, an amount to be determined by multiplying the cost of approved reimbursable pupil transportation incurred by the district by the district's aid ratio. In determining the formula for the cost of approved reimbursable transportation, the Secretary of Education may prescribe the methods of determining approved mileages and the utilized passenger capacity of vehicles for reimbursement purposes. For the school year 1998-1999 and each school year thereafter, any school entity which contracts with one or more school entities to provide pupil transportation services shall be reimbursed in accordance with the formula specified by the Department of Education for district-owned vehicles. In addition thereto, the Commonwealth shall pay to each district qualifying a payment for excessive cost of transportation, said amount to be determined by subtracting from the cost of the approved reimbursable transportation the sum of the Commonwealth transportation payment immediately above, plus the product of one-half mill (0.0005) times the latest market value of the district as determined by the State Tax Equalization Board, provided such amount is not negative. In addition thereto, the Commonwealth shall pay to school districts which own their own vehicles, an annual depreciation charge of ten per centum (10%), to be calculated on the basis of the approved cost at which the district acquired the vehicle for which depreciation is claimed. With respect to vehicles purchased prior to January 1, 1956, the number of depreciation payments shall be limited to ten such payments. With respect to vehicles purchased on or after January 1, 1956, the annual depreciation charge shall not exceed seven hundred dollars ($700) for such vehicles. The number of annual depreciation charges shall be limited, so that the total amount of such payments shall not exceed the cost of the vehicle as approved by the Department of Education at the time of the purchase. In no case shall the Commonwealth pay, in depreciation charges, more than ten thousand five hundred dollars ($10,500) for any one vehicle. ((a) amended Dec. 21, 1998, P.L.1194, No.154)


**Fact:** Section 2006-B(a): caps on educational improvement and opportunity scholarship tax credits

> (1)  The total aggregate amount of all tax credits approved for contributions from business firms to scholarship organizations, educational improvement organizations and pre-kindergarten scholarship organizations shall not exceed $590,000,000 in a fiscal year. The following shall apply:

> (i)  No less than $375,000,000 of the total aggregate amount shall be used to provide tax credits for contributions from business firms to scholarship organizations.

> (ii)  No less than $74,500,000 of the total aggregate amount shall be used to provide tax credits for contributions from business firms to educational improvement organizations.

> (iii)  The total aggregate amount of all tax credits approved for contributions from business firms to pre-kindergarten scholarship organizations shall not exceed $30,500,000 in a fiscal year.

> (iv)  No less than $110,000,000 of the total aggregate amount shall be used to provide tax credits for contributions from business firms to increase the scholarship or pre-kindergarten scholarship by up to $2,000 or, in the case of a scholarship for a student attending a secondary school, by up to $4,000, for a student attending an economically disadvantaged school, to the extent that the total amount of scholarships, pre-kindergarten scholarships and opportunity scholarships will not exceed the lesser of $8,500 or the school's tuition.

> ((1) amended Nov. 12, 2025, P.L.244, No.47)

> (2)  The total aggregate amount of all tax credits approved for contributions from business firms to opportunity scholarship organizations shall not exceed $90,000,000 in a fiscal year.


**Fact:** Section 2606-J: school construction reimbursement; the adjustment factor is zero from July 1, 2020

> Section 2606-J.  Project reimbursement.

> (a)  General rule.--The Commonwealth shall reimburse a school entity that receives department approval on an application under section 2602-J(a)(3) by the amount calculated as follows:

> (1)  Multiply the base reimbursement amount by the adjustment factor.

> (2)  Multiply the product under paragraph (1) by the lesser of the project's enrollment and full-time equivalent building capacity.

> (3)  Multiply the product under paragraph (2) by the school entity's wealth factor.

> (b)  Limitation.--The maximum payment under this section shall not exceed 65% of a project's structural cost.

> (c)  Installment payments.--A school entity shall receive equal payments over 20 years totaling the amount determined for reimbursement under subsections (a) and (b).

> (d)  Adjustment factor.--Beginning July 1, 2020, the adjustment factor shall be zero.

> (2606-J added July 2, 2019, P.L.417, No.70)


**Fact:** Section 2608-J: applies only once money is appropriated

> Section 2608-J.  Applicability.

> This article shall apply to projects for which approval and reimbursement is sought and to the maintenance project grant program beginning the first fiscal year in which money is specifically appropriated for the purposes of this article.

> (2608-J amended July 12, 2026, P.L.220, No.20)


**Fact:** Section 652: boards of first class A districts levy taxes; first class limit

> Section 652.  Tax Levy; Purposes; Limitations.--In all school districts of the first class the school taxes for the following fiscal year shall be levied annually, by the board of public education thereof, on or after the second Monday of November and before the first Monday of December following. In all school districts of the first class A the school taxes for the following fiscal year shall be levied annually by the board of public education on or after the first Monday of December and before the end of the current fiscal year. The board of public education thereof shall annually levy a tax on each dollar of the total assessments of all property assessed and certified for taxation in said district, which tax shall be ascertained, determined, and fixed by adding together the following:


**Fact:** Section 2501(20): total expenditure per average daily membership

> (20)  "Total Expenditure per Average Daily Membership." A school district's total expenditures shall include all General Fund expenditures and other financing uses for a school year, as designated in the Manual of Accounting and Related Financial Procedures for Pennsylvania School Systems. The total expenditures so determined, when divided by the average daily membership for the same school year for the district, shall be the total expenditure per average daily membership. ((20) added June 7, 1993, P.L.49, No.16)


### S7. Taxpayer Relief Act (Act 1 of 2006, Special Session 1)

- Type: statute
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/unconsolidated/law-information?SessYr=2006&SessInd=1&ActNum=0001.
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: 53 P.S. § 6926.101 and following; section numbers in each fact
- File: s-act1-2006.txt

**Fact:** Section 302: board of school directors; school district (leaves out first class districts)

> "Board of school directors." A board of school directors of a school district of the first class A, second class, third class or fourth class.

> "School district." A school district of the first class A, second class, third class or fourth class.


**Fact:** Section 302: index

> "Index." As follows: (1) Except as set forth in paragraph (2), the average of the percentage increase in the Statewide average weekly wage and the employment cost index. (2) For a school district with a market value/income aid ratio greater than 0.400 for the school year prior to the school year for which the index is calculated, the value under paragraph (1) multiplied by the sum of: (i) 0.75; and (ii) the school district's market value/income aid ratio for the school year prior to the school year for which the index is calculated.


**Fact:** Section 302: statewide average weekly wage, for the preceding calendar year

> "Statewide average weekly wage." That amount determined by the Department of Labor and Industry in the same manner that it determines the average weekly wage under section 404(e)(2) of the act of December 5, 1936 (2nd Sp.Sess., 1937 P.L.2897, No.1), known as the Unemployment Compensation Law, except that it shall be calculated for the preceding calendar year.


**Fact:** Section 302: employment cost index

> "Employment cost index." The most recent official figures, for the previous 12-month period beginning July 1 and ending June 30 for the Employment Cost Index Series for Elementary and Secondary Schools, reported by the Bureau of Labor Statistics of the Federal Department of Labor.


**Fact:** Section 333(b)(1), (2): limits without a referendum

> (1) Increase the rate of a tax levied for the support of the public schools by more than the index.

> (2) Levy a tax for the support of the public schools which was not levied in the 2005-2006 fiscal year.


**Fact:** Section 333(c)(1): referendum

> (1) In order to take an action prohibited under subsection (b)(1), at the election immediately preceding the start of the school district fiscal year in which the proposed tax increase would take effect, a referendum stating the specific rate or rates of the tax increase must be submitted to the electors of the school district, and a majority of the electors voting on the question must approve the increase.


**Fact:** Section 333(d)(1): if voters say no

> (1) If a referendum question submitted under subsection (c)(1) is not approved, the board of school directors may approve an increase in the tax rate of not more than the index.


**Fact:** Section 333(f): when an exception applies

> (f) Referendum exceptions.--A school district may, without seeking voter approval under subsection (c), increase the rate of a tax levied for the support of the public schools by more than the index if all of the following apply: (1) The revenue raised by the allowable increase under the index is insufficient to balance the proposed budget due to one or more of the expenditures listed in paragraph (2). (2) The revenue generated by increasing the rate of a tax by more than the index will be used to pay for any of the following:


**Fact:** Section 333(f)(2)(iii)(B) and (v): voter-approved debt; special education

> (B) To pay interest and principal on any electoral debt incurred under 53 Pa.C.S. Pt. VII Subpt. B. An increase under this clause shall be rescinded following the final payment of interest and principal.

> (v) Costs incurred in providing special education programs and services to students with disabilities if the increase in expenditures on special education programs and services, net of State special education payments, was greater than the index. The dollar amount of this exception shall be equal to the portion of the increase that exceeds the index.


**Fact:** Section 333(l): index published by September 1

> (l) Index calculation.--No later than August 15, 2005, and each August 15 thereafter, the department shall calculate the index. The department shall publish the index by September 1, 2005, and each September 1 thereafter in the Pennsylvania Bulletin.


**Fact:** Section 333(n)(1): retirement contributions

> (1) The provisions of subsections (f) and (j) shall apply to a school district's share of payments to the Public School Employees' Retirement System as required under 24 Pa.C.S. § 8327 (relating to payments by employers) if the increase in estimated payments between the current year and the upcoming year, as determined by the department under this section, is greater than the index.


**Fact:** Section 505(b): property tax reduction allocation

> (b) Payment.--For the fiscal year commencing July 1, 2006, and July 1 of each fiscal year thereafter, except as set forth in subsection (c), the department shall pay to each eligible school district a property tax reduction allocation equal to the amount calculated under subsection (a)(3).


### S8. Constitution of Pennsylvania

- Type: constitution
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/consolidated/view-statute?txtType=HTM&ttl=0
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: articles named in each fact
- File: s-constitution.txt

**Fact:** Article III, section 14

> The General Assembly shall provide for the maintenance and support of a thorough and efficient system of public education to serve the needs of the Commonwealth.


**Fact:** Article VIII, section 1

> All taxes shall be uniform, upon the same class of subjects, within the territorial limits of the authority levying the tax, and shall be levied and collected under general laws.


### S9. General Appropriation Act of 2026 (House Bill 2400, Printer's No. 3765; Act 1A of 2026)

- Type: public act (enacted bill text)
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/legislation/bills/2025/hb2400
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: Department of Education lines
- File: s-hb2400-pn3765.txt
- Note: Signed July 12, 2026 (B9). The amounts equal the Department of Education's enacted table (B14).

**Fact:** 2026-27 state amounts: basic education; Ready-to-Learn block grant; special education; facility improvement; safety; rentals and sinking fund; transportation; nonpublic transportation; Social Security; retirement (in that order)

> STATE APPROPRIATION....... 8,320,444,000

> STATE APPROPRIATION....... 1,948,481,000

> STATE APPROPRIATION....... 1,581,815,000

> STATE APPROPRIATION....... 125,000,000

> STATE APPROPRIATION....... 100,000,000

> STATE APPROPRIATION....... 174,423,000

> STATE APPROPRIATION....... 732,813,000

> STATE APPROPRIATION....... 64,468,000

> STATE APPROPRIATION....... 713,558,000

> STATE APPROPRIATION....... 3,361,000,000


### S10. Public School Code of 1949, further provisions the page uses

- Type: statute
- Issuing body: Pennsylvania General Assembly
- URL: https://www.palegis.us/statutes/unconsolidated/law-information?SessYr=1949&SessInd=0&ActNum=014.
- Accessed: 2026-12-27 (through the owner's own browser)
- Pinpoint: sections 202, 901-A, 1701-A
- File: s-school-code.txt, b-taxation-manual.txt, a-plancon.txt

**Fact:** Section 202: first class and first class A districts, by population

> Each school district having a population of one million (1,000,000), or more, shall be a school district of the first class;

> Each school district having a population of two hundred fifty thousand (250,000), or more, but of less than one million (1,000,000), shall be a school district of the first class A;

**Fact:** Pittsburgh is the first class A district (DCED, Taxation Manual, B23; file b-taxation-manual.txt)

> School Districts, First Class A (Pittsburgh)

**Fact:** PlanCon is short for Planning and Construction Workbook (PDE page, A28; file a-plancon.txt)

> PlanCon is an acronym for Planning and Construction Workbook

**Fact:** Section 901-A: every district is assigned to an intermediate unit

> Each school district of the Commonwealth shall be assigned to an intermediate unit, and shall be entitled to the services of an intermediate unit

**Fact:** Charter School Law added in 1997

> (Art. XVII-A added June 19, 1997, P.L.225, No.22)

# Part A: formula and current figures

Built 2026-12-27. Quotes are from the text files in `source-text/`. Workbook text is this project's extraction: each row is `R<row number>: value | value`, empty cells are empty fields, values are stored values without number formatting (0.007 means 0.7%). PDF text keeps the extractor's line order.

Acts and fiscal years: the 2026-27 amounts below come from the 2026-27 enacted budget (House Bill (HB) 2400, Printer's Number (PN) 3765, as titled in the House Appropriations tracking run). No source opened states the act numbers of the 2026 General Appropriation Act or of any 2026 School Code amendment. PDE says the 2026-27 Ready to Learn allocations follow the School Code as amended by Act 47 of 2025.

## Source map

| Topic | Sources |
|---|---|
| 1. Basic education funding (BEF) | A2, A9, A10, A11, A12, A13, A14 |
| 2. Adequacy and tax equity supplements | A3, A11, A12, A15, A16, A18, A19, A20 |
| 3. Special education funding | A4, A21, A22, A35 |
| 4. Smaller payments | Table below; A1, A5, A7, A22 to A29 |
| 5. Definitions and data files | A30 to A34, A36 |
| 6. Example districts and rural list | A2 to A6, A34, A36, A37, A38 |

## Smaller state payments, 2026-27 (dollars in thousands, from A1)

| Payment (appropriation name) | 2025-26 | 2026-27 enacted | How distributed: quoted in |
|---|---|---|---|
| Ready to Learn Block Grant | 1,383,481 | 1,948,481 | A3, A20 |
| Pupil Transportation | 720,957 | 732,813 | A22, A23 |
| Nonpublic and Charter School Pupil Transportation | 67,390 | 64,468 | A22, A23 |
| Career and Technical Education (CTE) | 144,138 | 154,138 | A5, A22 |
| CTE Equipment Grants | 20,000 | 20,000 | A22 |
| School Employees' Social Security | 691,533 | 713,558 | A22, A24 |
| School Employees' Retirement | 3,252,000 | 3,361,000 | A22, A25 |
| Cyber charter reimbursement (Cyber Charter Transition) | 0 | 0 (no line in A1; A7 shows 100,000 for 2024-25) | A22 |
| School Safety and Security Fund Transfer, Physical and Mental Health | 100,000 | 100,000 | A22, A26 |
| Pre-K Counts | 326,813 | 330,563 | A22, A29 |
| Head Start Supplemental Assistance | 90,878 | 91,921 | amount only |
| Early Intervention | 453,284 | 494,505 | amount only |
| Transfer to Public School Facility Improvement Grant Program | 125,000 | 125,000 | A22, A27 |
| Authority Rentals and Sinking Fund Requirements (PlanCon school construction) | 165,074 | 174,423 | A22, A28 |

The "quoted in" column points to the quoted line for each payment. A22 is the Governor's February 2026 proposal: use it for how a payment works, not for enacted amounts.

### A1. Summary of State Appropriations, Department of Education, 2026-27 enacted budget (July 2026)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: July 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/education-budget/2026-27%20pde%20enacted%20budget%20final.xlsx
- Accessed: 2026-12-27
- Pinpoint: Sheet STATE; row numbers in each quote
- File: a-pde-2026-27-enacted-budget.txt

**Fact:** Columns and units

> R3: July 2026

> R4: (Dollar Amounts in Thousands)

> R5: | 2025-26 Actual with Supplementals | 2026-27 Enacted Budget | Variance Between 2025-26 Available and 2026-27 Enacted Budget | % Increase/ Decrease

**Fact:** Basic Education Funding

> R21: Basic Education Funding | 8262444 | 8320444 | 58000 | 0.007

**Fact:** Facility grant transfer

> R23: Transfer to Public School Facility Improvement Grant Program | 125000 | 125000 | 0 | 0

**Fact:** Ready to Learn Block Grant

> R24: Ready to Learn Block Grant | 1383481 | 1948481 | 565000 | 0.4084

**Fact:** School safety and mental health transfer

> R25: School Safety and Security Fund Transfer-Physical and Mental Health | 100000 | 100000 | 0 | 0

**Fact:** Pre-K Counts

> R26: Pre-K Counts | 326813 | 330563 | 3750 | 0.0115

**Fact:** Head Start

> R27: Head Start Supplemental Assistance | 90878 | 91921 | 1043 | 0.0115

**Fact:** Career and Technical Education

> R31: Career and Technical Education | 144138 | 154138 | 10000 | 0.0694

**Fact:** CTE equipment grants

> R32: Career and Technical Education Equipment Grants | 20000 | 20000 | 0 | 0

**Fact:** Authority rentals and sinking fund

> R33: Authority Rentals and Sinking Fund Requirements | 165074 | 174423 | 9349 | 0.0566

**Fact:** Pupil transportation

> R34: Pupil Transportation ( a ) | 720957 | 732813 | 11856 | 0.0164

**Fact:** Nonpublic and charter transportation

> R35: Nonpublic and Charter School Pupil Transportation | 67390 | 64468 | -2922 | -0.0434

**Fact:** Special Education

> R36: Special Education | 1526815 | 1581815 | 55000 | 0.036

**Fact:** Early Intervention

> R37: Early Intervention | 453284 | 494505 | 41221 | 0.0909

**Fact:** Social Security

> R44: School Employees' Social Security ( c ) | 691533 | 713558 | 22025 | 0.0318

**Fact:** Retirement

> R45: School Employees' Retirement | 3252000 | 3361000 | 109000 | 0.0335

**Fact:** Subtotal, support of public schools

> R46: SUBTOTAL - SUPPORT OF PUBLIC SCHOOLS | 17737414 | 18643917 | 906503 | 0.0511

### A2. 2026-27 Estimated Basic Education Funding (workbook)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: July 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/education-budget/2026-27%20estimated%20basic%20education%20funding.xlsx
- Accessed: 2026-12-27
- Pinpoint: Sheet Narrative and the four data sheets
- File: a-pde-2026-27-bef.txt

**Fact:** 2026-27 appropriation and change

> R3: The enacted 2026-27 fiscal year budget includes $8,320,444,000 for the Basic Education Funding appropriation. This amount is a $58,000,000 (0.70%) increase over the 2025-26 enacted fiscal year appropriation to continue sustained investment in school district basic education programs.

**Fact:** Base amount: 2023-24 allocation plus 2024-25 Hold Harmless Relief Supplement; $8,000,000 to four districts; $375,000,000 through the formula

> R7: 1. Each school district will receive a Base amount that is equivalent to its 2023-24 Basic Education Funding allocation plus the Hold Harmless Relief Supplement from the 2024-25 BEF formula.

> R8: 2. Four (4) school districts will receive $8,000,000 based on qualifications of location county class, 2021-22 adjusted ADM, and 2021-22 current expenditures.

> R9: 3. Each school district will receive a share of $375,000,000 through the student-weighted distribution formula to continue sustained investment in school district basic education programs.

**Fact:** How formula money is shared

> R11: The formula distribution for each school district is a prorata share of funding based on the school district’s total student-weighted average daily membership (ADM). multiplied by its median household income index and its local effort capacity index.

**Fact:** Student-weighted average daily membership (ADM) and weights

> R13: • Student-weighted ADM equals the sum of:

> R14: (a) the average of the school district’s three most recent years’ adjusted ADM, plus

> R15: (b) the acute poverty ADM calculated by multiplying the school district’s ADM by its 3-year average census acute poverty percentage (0-99%)and 0.6, plus

> R16: (c) the poverty ADM calculated by multiplying the school district’s ADM by its 3-year average poverty percentage (100-184%) and 0.3, plus

> R17: (d) the concentrated poverty ADM for qualifying school districts (qualification could occur in any of latest three census years) with an acute poverty percentage (0-99%) equal to or greater than 30% calculated by multiplying the school district’s ADM by its acute poverty percentage (0-99%) by 0.3, plus

> R18: (e) the number of the school district’s limited English-proficient students multiplied by 0.6, plus

> R19: (f) the ADM for the school district’s students enrolled in charter schools and cyber charter schools multiplied by 0.2, plus

> R20: (g) the sparsity/size adjustment for qualifying school districts with a sparsity size ratio greater than the 70th percentile calculated by: dividing the school district’s sparsity/size ratio by the ratio at the 70th percentile; subtracting 1; multiplying by the sum of (a) through (f); multiplying by 0.7.

**Fact:** Sparsity/size ratio

> R22: Sparsity/size ratio is calculated as follows:

> R23: • Calculate the sparsity ratio: divide the school district’s ADM per square mile by the state total ADM per square mile; multiply by 0.5; subtract from 1.

> R24: • Calculate the size ratio: divide the school district’s ADM by the average of the ADM for all school districts; multiply by 0.5; subtract from 1.

> R25: • Calculate the combined sparsity/size ratio by weighting the sparsity ratio at 40 percent and the size ratio at 60 percent.

**Fact:** Median household income index and local effort capacity index

> R27: • Median household index is calculated for each school district as follows: divide 1 by its 3-year average median household income divided by the 3-year average State median household income.

> R29: • Local effort capacity index equals the sum of the local effort index and the local capacity index.

> R30: (a) Local effort index equals the local effort factor multiplied by the lesser of 1 or the excess spending factor.

> R31: • Local effort factor is calculated for each school district as follows: divide its local tax-related revenue by its median household income multiplied by its number of households; multiply by 1,000; divide by the Statewide median.

> R32: • Excess spending factor is calculated for each school district as follows: divide 1 by its net current expenditures per student-weighted ADM divided by the Statewide median.

> R33: (b) Local capacity index is calculated as follows:

> R34: • If the school district’s local capacity per student-weighted ADM is less than the Statewide median, divide its local capacity per student-weighted ADM by the Statewide median. If the school district’s local capacity per student-weighted ADM is equal to or greater than the Statewide median, the local capacity index is zero.

> R35: • Local capacity per student-weighted ADM for each school district is calculated as follows: multiply the sum of its market value and personal income by the Statewide median local effort rate; divide by its student-weighted ADM.

> R36: • Local effort rate for each school district is calculated as follows: divide its local tax-related income by the sum of its market value and personal income.

**Fact:** Column headings, allocation sheet

> R1: AUN | School District | County | 2026-27 Estimated BEF July 2026 | 2026-27 Base BEF | 2026-27 Supp BEF (c.2)(1) | 2026-27 Estimated Student-Weighted Distribution | 2025-26 final BEF Apr 2026 | Dollar Change | Percent Change

**Fact:** Statewide totals, allocation sheet, row 503 (total allocation, base, c.2 supplement $8,000,000, formula $375,000,000, 2025-26 final, change)

> R503: | | | 8320970748 | 7937970736.460004 | 8000000 | 375000000.0700001 | 8262970736.419998 | 58000016 | 0.007

**Fact:** Districts receiving the $8,000,000 (Muhlenberg, Morrisville Borough, Steelton-Highspire, Whitehall-Coplay)

> R84: 114065503 | Muhlenberg SD | Berks | 14464957 | 10714358.92 | 2500000 | 1250597.65 | 11751419.78 | 2713537 | 0.2309

> R112: 122097203 | Morrisville Borough SD | Bucks | 7053934 | 3466137.81 | 3500000 | 87796.66 | 3537871.86 | 3516062 | 0.9938

> R200: 115228003 | Steelton-Highspire SD | Dauphin | 14530754 | 12776025.67 | 1000000 | 754728.07 | 13421695.17 | 1109059 | 0.0826

> R317: 121397803 | Whitehall-Coplay SD | Lehigh | 15471400 | 13195854.61 | 1000000 | 1275544.96 | 14233202.34 | 1238198 | 0.087

**Fact:** Example districts, allocation sheet

> R1: AUN | School District | County | 2026-27 Estimated BEF July 2026 | 2026-27 Base BEF | 2026-27 Supp BEF (c.2)(1) | 2026-27 Estimated Student-Weighted Distribution | 2025-26 final BEF Apr 2026 | Dollar Change | Percent Change

> R86: 114067002 | Reading SD | Berks | 216181034 | 204748364.39 | 0 | 11432669.51 | 214837465.76 | 1343568 | 0.0063

> R142: 121136603 | Panther Valley SD | Carbon | 15115913 | 14213970.47 | 0 | 901942.33 | 15012560.73 | 103352 | 0.0069

> R217: 125239652 | William Penn SD | Delaware | 41167195 | 38988555.35 | 0 | 2178639.4 | 40693312.8 | 473882 | 0.0116

> R365: 123464502 | Lower Merion SD | Montgomery | 6279561 | 5870005.21 | 0 | 409555.87 | 6216645.31 | 62916 | 0.0101

> R400: 126515001 | Philadelphia City SD | Philadelphia | 1567236183 | 1491965876.3 | 0 | 75270306.97 | 1557329059.98 | 9907123 | 0.0064

**Fact:** Example districts, Student-Weighting sheet

> R1: AUN | School District | County | 2024 ACS 5-yr Median Household Income | 2023 ACS 5-yr Median Household Income | 2022 ACS 5-yr Median Household Income | 3-year average ACS Median Household Income | 2024 ACS 5-yr Households | 2023 ACS 5-yr Households | 2022 ACS 5-yr Households | 3-year average ACS Households | 3-year average ACS Median Household Income Index | Sparsity/ Size Ratio for BEF | 2026-27 Sparsity/ Size Adjustment (SSA) | 2024 ACS 5-yr Acute Poverty Percent 0-99% | 2024 ACS 5-yr Poverty Percent 100-184% | 2023 ACS 5-yr Acute Poverty Percent 0-99% | 2023 ACS 5-yr Poverty Percent 100-184% | 2022 ACS 5-yr Acute Poverty Percent 0-99% | 2022 ACS 5-yr Poverty Percent 100-184% | 3-year average ACS Poverty 0-99% | 3-year average ACS Poverty 100-184% | Estimated Acute Poverty Weight @ 0.6 | Estimated Poverty Weight @ 0.3 | Estimated Concentrated Poverty Weight @ 0.3 | Total Estimated Weighted Poverty ADM | 2024-25 CS ADM | Estimated CS Weight @ 0.2 | 2025-26 LEP Count (SD + CS) | Estimated ELL Weight @ 0.6 | 2024-25 adj ADM | 2023-24 adj ADM | 2022-23 adj ADM | 2021-22 adj ADM | BEF 3-yr avg ADM | Student-weighted ADM ADD-ON w/o SS Adj | Student-weighted ADM ADD-ON w/ SS Adj | Total Student-Weighted ADM | Local Effort Capacity Index | Total Student-Weighted ADM * MHII * LECI | 2026-27 Estimated Student-Weighted Distribution

> R86: 114067002 | Reading SD | Berks | 44091 | 45599 | 42852 | 44181 | 33164 | 32899 | 32692 | 32918 | 1.7143 | -10.1424 | 0 | 0.3902 | 0.29 | 0.3619 | 0.3035 | 0.3889 | 0.288 | 0.3803 | 0.2938 | 4031.231 | 1557.16 | 2015.615 | 7604.006 | 1305.692 | 261.138 | 6140 | 3684 | 17666.889 | 17609.046 | 18002.091 | 18407.838 | 17759.342 | 11549.144 | 11549.144 | 29308.486 | 1.63 | 81896.966 | 11432669.51

> R142: 121136603 | Panther Valley SD | Carbon | 54475 | 52852 | 50559 | 52629 | 5082 | 4949 | 5100 | 5044 | 1.4391 | 0.4674 | 0 | 0.2355 | 0.2435 | 0.2334 | 0.1993 | 0.1584 | 0.2025 | 0.2091 | 0.2151 | 273.08 | 140.458 | 0 | 413.538 | 299.063 | 59.813 | 78 | 46.8 | 2176.631 | 2179.839 | 2100.226 | 2071.693 | 2152.232 | 520.151 | 520.151 | 2672.383 | 1.68 | 6460.988 | 901942.33

> R217: 125239652 | William Penn SD | Delaware | 55970 | 59429 | 57564 | 57654 | 17793 | 17154 | 17016 | 17321 | 1.3137 | -5.9465 | 0 | 0.247 | 0.1944 | 0.2543 | 0.184 | 0.2942 | 0.2149 | 0.2652 | 0.1978 | 889.65 | 331.774 | 0 | 1221.424 | 909.7860000000002 | 181.957 | 311 | 186.6 | 5591.061 | 5516.435 | 5592.089 | 5591.125 | 5566.528 | 1589.981 | 1589.981 | 7156.509 | 1.66 | 15606.5 | 2178639.4

> R365: 123464502 | Lower Merion SD | Montgomery | 171307 | 166969 | 157719 | 165332 | 26078 | 26187 | 26059 | 26108 | 0.4581 | -1.6549 | 0 | 0.0511 | 0.0358 | 0.0452 | 0.0409 | 0.0527 | 0.0255 | 0.0497 | 0.0341 | 257.619 | 88.378 | 0 | 345.997 | 41.821 | 8.364 | 283 | 169.8 | 8639.139 | 8414.159 | 8434.727 | 8423.594 | 8496.008 | 524.161 | 524.161 | 9020.169 | 0.71 | 2933.819 | 409555.87

> R400: 126515001 | Philadelphia City SD | Philadelphia | 61953 | 60698 | 57537 | 60063 | 679428 | 669222 | 659129 | 669260 | 1.261 | -24.0917 | 0 | 0.2962 | 0.2383 | 0.3089 | 0.2406 | 0.3323 | 0.228 | 0.3125 | 0.2356 | 36996.647 | 13946.256 | 18498.323 | 69441.226 | 78665.626 | 15733.125 | 32465 | 19479 | 197315.448 | 196205.955 | 195880.246 | 197718.664 | 196467.216 | 104653.351 | 104653.351 | 301120.567 | 1.42 | 539192.51 | 75270306.97

**Fact:** Student-Weighting sheet totals and weights block (rows 503 to 508)

> R503: | | | 77971 | 76081 | 73170 | 75741 | 5274853 | 5235339 | 5193727 | 5234647 | 531.9267000000007 | 0.7688 | 11514.624 | 66.99700000000007 | 81.31729999999997 | 69.20630000000001 | 81.16749999999998 | 69.54690000000001 | 80.8866 | 68.58409999999999 | 81.12450000000007 | 155986.45299999995 | 79499.41399999998 | 35554.291000000005 | 271040.1579999999 | 167628.30300000007 | 33525.65999999999 | 121028 | 72616.8 | 1672633.0830000006 | 1673346.7599999984 | 1677844.0959999994 | | 1674607.977000002 | 377182.61800000037 | 388697.2420000003 | 2063305.2189999998 | 533.0199999999999 | 2649649.3740000003 | 375000000.00000006

> R504: | | | State Median HHI | State Median HHI | State Median HHI | State Median HHI | | | | | | 70th

> R505: | | | | | | | | | | | | | | | | | | | | | | 0.6 | 0.3 | 0.3 | | | 0.2 | | 0.6

> R506: | | | | | | | | | | | | | | | | | | | | | | Poverty Weight (Tier 1, 0-99%) | Poverty Weight (Tier 2, 100-184%) | Poverty Concentration Threshold (Tier 1)

> R507: | | | | | | | | | | | | | | | | | | | | | | | | 0.3

> R508: | | | | | | | | | | | | | | | | | | | | | | | | Poverty Concentration Additional Weight

**Fact:** Example districts, Local Effort Capacity Index sheet

> R1: AUN | School District | County | 3-year average ACS Median Household Income | 3-year average ACS Households | County class | Local Effort for BEF formula | Percentile | Local Effort per Household | Local Effort Factor (based on Median Household Income) | 2024-25 prelim Current Exp minus Tuition from Patrons rev | 2024-25 adj ADM | Student-Weighted ADM add-on plus Sparsity-Size Adj | 2024-25 Current Exp per Weighted Student | Excess Exp Factor (2024-25 Current Exp per adj ADM plus Weighted Poverty ADM Ratio based on median) | Local Effort Index | Local Effort Rate (Local Effort divided by (MV +PI)) | (MV + PI) * Median Local Effort Rate | Local Capacity per Weighted Student | Local Capacity Index | Local Effort Capacity Index | 2024-25 State Property Tax Reduction Allocation | 2024 STEB Market Value | 2023 Adjusted Personal Income | 2024-25 Curr Exp | 2024-25 tax rev | 2024-25 local gov't | 2024-25 other local rev | 2024-25 tuit from patr | 2021-22 Curr Exp

> R86: 114067002 | Reading SD | Berks | 44181 | 32918 | 3 | 55376155.93 | 0.0146 | 38.08 | 0.81 | 333292114.78 | 17666.889 | 11549.144 | 11407.85 | 1.5264 | 0.81 | 0.0146 | 48126347 | 1647.26 | 0.82 | 1.63 | 5433739.35 | 2384228585 | 1405247524 | 333304217.78 | 49084716.58 | 0 | 857700 | 12103 | 274540812.1

> R142: 121136603 | Panther Valley SD | Carbon | 52629 | 5044 | 6 | 12634715.33 | 0.0193 | 47.6 | 1.01 | 41941199.85 | 2176.631 | 520.151 | 15552.31 | 1.1196 | 1.01 | 0.0193 | 8310873 | 3081.77 | 0.67 | 1.68 | 1118722.82 | 408683243 | 245716206 | 41948817.35 | 11444480.1 | 0 | 71512.41 | 7617.5 | 28866901.15

> R217: 125239652 | William Penn SD | Delaware | 57654 | 17321 | 2a | 58397512.95 | 0.0191 | 58.48 | 1.24 | 123939557.1 | 5591.061 | 1589.981 | 17259.27 | 1.0089 | 1.24 | 0.0191 | 38797237 | 5402.73 | 0.42 | 1.66 | 5154297.16 | 2135103867 | 919796663 | 123945374.68 | 53243215.79 | 0 | 0 | 5817.58 | 109967369.01

> R365: 123464502 | Lower Merion SD | Montgomery | 165332 | 26108 | 2a | 269633987.56 | 0.0102 | 62.47 | 1.32 | 295405954.79 | 8639.139 | 524.161 | 32237.94 | 0.5401 | 0.71 | 0.0102 | 335707604 | 36636.1 | 0 | 0.71 | 5476411.62 | 16702623682 | 9731045928 | 295698838.36 | 264157377.94 | 0 | 198 | 292883.57 | 262101317.66

> R400: 126515001 | Philadelphia City SD | Philadelphia | 60063 | 669260 | 1 | 2146482216.26 | 0.0135 | 53.4 | 1.13 | 4546698737.43 | 197315.448 | 104653.351 | 15056.85 | 1.1565 | 1.13 | 0.0135 | 2020803345 | 6692.09 | 0.29 | 1.42 | 130631753.26 | 118589938937 | 40528434706 | 4549788019.43 | 1702292213 | 17683976 | 295874274 | 3089282 | 3864738509.98

**Fact:** Local Effort Capacity Index sheet, rows 503 on

> R503: | | | | 5234647 | | 21710628187.78999 | 0.0131 | 47.275000000000006 | 501.1599999999999 | 35753186832.65001 | 1668905.4909999997 | 388785.3829999998 | 17412.8 | 501.0735999999998 | 462.51999999999987 | 0.0127 | 21082287006 | 9370.18 | 75.97999999999999 | 538.5000000000001 | 931060391.7199997 | 1188238228083 | 471784371270 | 35859069386.59 | 20400241383.200016 | 18744930.69 | 360581482.18 | 105882553.94000001 | 31049171117.77001

> R504: | | | | | | | | | | | | | Median | | | Median | | Median

**Fact:** Example districts, Sparsity-Size Ratio sheet

> R1: AUN | School District | County | 2020 Total Square Miles | 3-yr avg ADM | 2024-25 adj ADM | 2023-24 adj ADM | 2022-23 adj ADM | Sparsity Ratio (step 1) | Sparsity Ratio (step 2) | Sparsity Ratio (step 3) | Sparsity Ratio (step 4) | Size Ratio (step 1) | Size Ratio (step 2) | Size Ratio (step 3) | 2026-27 Sparsity/ Size Ratio for BEF

> R86: 114067002 | Reading SD | Berks | 10.081 | 17759.342 | 17666.889 | 17609.046 | 18002.091 | 1761.6647 | 47.7444 | 23.8722 | -22.8722 | 5.3118 | 2.6559 | -1.6559 | -10.1424

> R142: 121136603 | Panther Valley SD | Carbon | 34.367999999999995 | 2152.232 | 2176.631 | 2179.839 | 2100.226 | 62.6231 | 1.6972 | 0.8486 | 0.1514 | 0.6437 | 0.3218 | 0.6782 | 0.4674

> R217: 125239652 | William Penn SD | Delaware | 4.68 | 5566.528 | 5591.061 | 5516.435 | 5592.089 | 1189.429 | 32.2357 | 16.1178 | -15.1178 | 1.6649 | 0.8324 | 0.1676 | -5.9465

> R365: 123464502 | Lower Merion SD | Montgomery | 24.332 | 8496.008 | 8639.139 | 8414.159 | 8434.727 | 349.1701 | 9.4631 | 4.7315 | -3.7315 | 2.5411 | 1.2705 | -0.2705 | -1.6549

> R400: 126515001 | Philadelphia City SD | Philadelphia | 142.698 | 196467.216 | 197315.448 | 196205.955 | 195880.246 | 1376.8042 | 37.3139 | 18.6569 | -17.6569 | 58.7634 | 29.3817 | -28.3817 | -24.0917

**Fact:** Sparsity-Size Ratio sheet totals and 70th percentile

> R503: | | | 45305.672000000035 | 1674607.977000002 | 1672633.0830000006 | 1673346.7599999984 | 1677844.0959999994 | 36.9624 | | | | | | | 0.7688

> R504: | | | | 3349.216 | | | | | | | | | | | 70th

### A3. 2026-27 Ready to Learn Block Grant (workbook), including Adequacy and Tax Equity Supplements

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: July 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/education-budget/2026-27%20ready%20to%20learn%20block%20grant.xlsx
- Accessed: 2026-12-27
- Pinpoint: Sheet Narrative and the three data sheets
- File: a-pde-2026-27-rtl.txt

**Fact:** Appropriation and the four parts

> R3: The enacted 2026-27 fiscal year budget includes $1,948,481,000 for the Ready to Learn Block Grant appropriation. This amount is a $565,000,000 (40.8%) increase over the 2025-26 enacted fiscal year appropriation.

> R7: 1. Each school district and charter school will receive a Foundation (base) amount, totaling $1,383,402,000, equivalent to its 2025-26 Ready to Learn Block Grant Foundation, Adequacy Supplement, and Tax Equity Supplement.

> R8: 2. Qualifying school districts will receive a share of $526,440,000 for an Adequacy Supplement.

> R9: 3. Qualifying school districts will receive a share of $6,437,000 for a mimum adequacy supplement for K-12 education

> R10: 3. Qualifying school districts will receive a share of $32,202,000 for a Tax Equity Supplement.

**Fact:** Adequacy target: $14,120 per student, using BEF student-weighted ADM plus the special education weighted count; adequacy gap; share

> R12: The Adequacy and Tax Equity Supplements are determined using data from the Basic Education Funding formula as follows:

> R14: (a) The Adequacy Supplement is calculated by:

> R15: • Calculating an Adequacy Target for each school district, equal to the sum of the school district's total student-weighted BEF ADM and weighted student count from the SEF formula (adjusted to eliminate duplicity in student counts in BEF ADM) multiplied by $14,120.

> R16: • Calculating the Adequacy Gap for each school district, equal to the difference (if greater than $0) between the net current expenditures used in the 2023-24 BEF formula and the school district's adequacy target.

> R17: • Determine the state's share of each school district's adequacy gap by 1) calculating and adding a poverty adjustment to the adequacy gap.

> R18: • The adequacy supplement for each school district is a share of $526,440,000 based on the sum of all school districts' adequacy gaps.

**Fact:** Minimum Adequacy Supplement: $50,000 floor

> R20: (b) The Minimum Adequacy Supplement is calculated as follows:

> R21: • For all school districts whose Adequacy and Tax Equity supplements sum to less than $50,000, the minimum adequacy supplement is $50,000 minus the sum of their Adequacy and Tax Equity supplements.

> R22: • For all other school districts, the minimum adequacy supplement is $0.

**Fact:** Tax Equity Supplement: 90th percentile local effort rate and fractional local capacity index

> R24: (c) The Tax Equity Supplement is calculated by:

> R25: • For all school districts with a Local Effort Rate greater than the 90th percentile, provide a tax equity supplement equal to the difference between the school district’s revenue generated at its current local effort rate and the revenue it would generate at the 90th percentile local effort rate, and multiply that difference by a fractional local capacity index.

> R26: • The fractional local capacity index is calculated for school district with a local capacity greater than the median by dividing a school district’s local capacity per weighted student by the median value, subtracting one, and then subtracting that result from one. The value is one for school districts below the median value.

**Fact:** Column headings, main sheet

> R1: Ctgy | AUN | LEA Name | County | 2026-27 Ready to Learn Block Grant July 2026 | 2026-27 RTL- Foundation | 2026-27 RTL-Adequacy Supplement | 2026-27 RTL-Tax Equity Supplement

**Fact:** Column headings, Adequacy sheet (data years: 2021-22 expenditures, 2021 market value, 2020 income)

> R1: AUN | School District | County | 2026-27 Adequacy and Minimum Supplements July 2026 | 2026-27 Adequacy Supplement July 2026 | 2026-27 Minimum Supplement July 2026 | Poverty Adjustment | 2021-22 State Property Tax Reduction Allocation | 2021 STEB Market Value | 2020 Adjusted Personal Income | 2021-22 Current Expenditures minus Tuition from Patrons rev | 2021-22 Curr Exp | 2021-22 tax rev | 2021-22 local gov't | 2021-22 other local rev | 2021-22 tuit from patr | Total Student-Weighted ADM | 2021-22 Cat 1 Count (SD+CS) | 2021-22 Cat 2 Count (SD+CS) | 2021-22 Cat 3 Count (SD+CS) | 2020-21 Cat 1 Count (SD+CS) | 2020-21 Cat 2 Count (SD+CS) | 2020-21 Cat 3 Count (SD+CS) | 2019-20 Cat 1 Count (SD+CS) | 2019-20 Cat 2 Count (SD+CS) | 2019-20 Cat 3 Count (SD+CS) | Act 16 Weighted Student Count | Total WSC for Adequacy calc | Adequacy Target Weighted Student Count (new) x $14,120 | Adequacy Gap | Local Effort for Adequacy (from 2023-24 BEF data) | Local Capacity per weighted student (from 2023-24 final BEF) | Local Effort Rate (Local Effort divided by (MV +PI)) | County class (only relevant counties)

**Fact:** Column headings, Tax Equity sheet

> R1: AUN | School District | County | 2026-27 Tax Equity Supplement July 2026 | Tax Equity Gap x Local Capacity per Student Factor | 2021 STEB Market Value | 2020 Adjusted Personal Income | Local Capacity per weighted student (from 2023-24 final BEF) | Local Capacity per student divided by median | Local Capacity per Student Factor

**Fact:** Adequacy sheet, statewide totals row: adequacy $526,440,000 (stored 526439999.9399996), minimum 6,432,902

> R503: | | | 532872901.9599996 | 526439999.9399996 | 6432902.02 | | | | | | | | | | | | | | | | | | | | | | | | | | 8257.78 | 0.014

**Fact:** Adequacy sheet footer: counts (364, 136) and local effort rate percentiles (33rd, 66th, 90th)

> R504: | | | | 364 | 136 | | | | | | | | | | | | | | | | | | | | | | | | | | Median | Median

> R506: | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | 33rd

> R507: | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | 0.0127

> R508: | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | 66th

> R509: | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | 0.0155

> R510: | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | 90th

> R511: | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | 0.01921

**Fact:** Tax Equity sheet statewide row: $32,202,000 paid against a total gap of 257,616,004.75

> R503: | | | 32202000 | 257616004.74999997 | | | 8257.78

**Fact:** Example districts, main sheet

> R1: Ctgy | AUN | LEA Name | County | 2026-27 Ready to Learn Block Grant July 2026 | 2026-27 RTL- Foundation | 2026-27 RTL-Adequacy Supplement | 2026-27 RTL-Tax Equity Supplement

> R86: 1 | 114067002 | Reading SD | Berks | 81694730.85 | 56065030.35 | 25629700.5 | 0

> R142: 1 | 121136603 | Panther Valley SD | Carbon | 6327833.1 | 4331680.68 | 1748162.37 | 247990.05

> R217: 1 | 125239652 | William Penn SD | Delaware | 14273016.64 | 9892773.58 | 3164381.47 | 1215861.59

> R365: 1 | 123464502 | Lower Merion SD | Montgomery | 340611 | 290611 | 50000 | 0

> R400: 1 | 126515001 | Philadelphia City SD | Philadelphia | 452820856.97 | 316203752.97 | 136617104 | 0

**Fact:** Example districts, Adequacy sheet

> R1: AUN | School District | County | 2026-27 Adequacy and Minimum Supplements July 2026 | 2026-27 Adequacy Supplement July 2026 | 2026-27 Minimum Supplement July 2026 | Poverty Adjustment | 2021-22 State Property Tax Reduction Allocation | 2021 STEB Market Value | 2020 Adjusted Personal Income | 2021-22 Current Expenditures minus Tuition from Patrons rev | 2021-22 Curr Exp | 2021-22 tax rev | 2021-22 local gov't | 2021-22 other local rev | 2021-22 tuit from patr | Total Student-Weighted ADM | 2021-22 Cat 1 Count (SD+CS) | 2021-22 Cat 2 Count (SD+CS) | 2021-22 Cat 3 Count (SD+CS) | 2020-21 Cat 1 Count (SD+CS) | 2020-21 Cat 2 Count (SD+CS) | 2020-21 Cat 3 Count (SD+CS) | 2019-20 Cat 1 Count (SD+CS) | 2019-20 Cat 2 Count (SD+CS) | 2019-20 Cat 3 Count (SD+CS) | Act 16 Weighted Student Count | Total WSC for Adequacy calc | Adequacy Target Weighted Student Count (new) x $14,120 | Adequacy Gap | Local Effort for Adequacy (from 2023-24 BEF data) | Local Capacity per weighted student (from 2023-24 final BEF) | Local Effort Rate (Local Effort divided by (MV +PI)) | County class (only relevant counties)

> R86: 114067002 | Reading SD | Berks | 25629700.5 | 25629700.5 | 0 | 0 | 3682825.02 | 1759835931 | 1073037060 | 274482448.13 | 274540812.1 | 44916141.3 | 0 | 693881.56 | 58363.97 | 29856.184 | 5063 | 398 | 138 | 4594 | 446 | 165 | 4588 | 523 | 122 | 6202.687 | 36058.871 | 509151258.52 | 234668810.39 | 49292847.88 | 1329.53 | 0.0174 | 3

> R142: 121136603 | Panther Valley SD | Carbon | 1748162.37 | 1748162.37 | 0 | 0 | 738581.18 | 331066290 | 200145373 | 28843155.79 | 28866901.15 | 11373507.39 | 0 | 76407.95 | 23745.36 | 2344.801 | 543 | 52 | 33 | 517 | 53 | 30 | 454 | 55 | 31 | 831.513 | 3176.314 | 44849553.68 | 16006397.89 | 12188496.52 | 3047.98 | 0.0229

> R217: 125239652 | William Penn SD | Delaware | 3164381.47 | 3164381.47 | 0 | 9600000 | 3404335.45 | 1485511563 | 854683956 | 109941093.89 | 109967369.01 | 51028097.44 | 0 | 249615.93 | 26275.12 | 7134.336 | 992 | 128 | 63 | 956 | 162 | 55 | 941 | 151 | 143 | 2023.92 | 9158.256 | 129314574.72 | 19373480.83 | 54682048.82 | 4620.45 | 0.0234 | 2a

> R365: 123464502 | Lower Merion SD | Montgomery | 50000 | 0 | 50000 | 0 | 3473793.65 | 14358311503 | 8899879707 | 262044782.06 | 262101317.66 | 250769113.68 | 0 | 2847.79 | 56535.6 | 9029.799 | 1722 | 56 | 117 | 1664 | 51 | 114 | 1525 | 38 | 139 | 2398.097 | 11427.896 | 161361891.52 | 0 | 254245755.12 | 36478.23 | 0.0109 | 2a

> R400: 126515001 | Philadelphia City SD | Philadelphia | 136617104 | 136617104 | 0 | 0 | 86280300.59 | 100781161122 | 32328889201 | 3864585041.41 | 3864738509.98 | 1341457136.11 | 17761962.4 | 273676567.93 | 153468.57 | 305270.301 | 35598 | 4574 | 2041 | 33242 | 3958 | 1800 | 33367 | 4343 | 1895 | 57015.017 | 362285.318 | 5115468690.16 | 1250883648.75 | 1719175967.03 | 6176.62 | 0.0129

**Fact:** Example districts, Tax Equity sheet

> R1: AUN | School District | County | 2026-27 Tax Equity Supplement July 2026 | Tax Equity Gap x Local Capacity per Student Factor | 2021 STEB Market Value | 2020 Adjusted Personal Income | Local Capacity per weighted student (from 2023-24 final BEF) | Local Capacity per student divided by median | Local Capacity per Student Factor

> R86: 114067002 | Reading SD | Berks | 0 | 0 | 1759835931 | 1073037060 | 1329.53 | 0.161 | 1

> R142: 121136603 | Panther Valley SD | Carbon | 247990.05 | 1983920.47 | 331066290 | 200145373 | 3047.98 | 0.3691 | 1

> R217: 125239652 | William Penn SD | Delaware | 1215861.59 | 9726892.9 | 1485511563 | 854683956 | 4620.45 | 0.5595 | 1

> R365: 123464502 | Lower Merion SD | Montgomery | 0 | 0 | 14358311503 | 8899879707 | 36478.23 | 4.4174 | -2.4174

> R400: 126515001 | Philadelphia City SD | Philadelphia | 0 | 0 | 100781161122 | 32328889201 | 6176.62 | 0.748 | 1

Calculation by the researcher from this workbook's rows (not stated in the file): in 2026-27, 364 districts have an Adequacy Supplement above zero (sum $526,440,000), 136 a Minimum Supplement above zero (sum $6,432,902), 50 a Tax Equity Supplement above zero (sum $32,202,000), and 363 an Adequacy Gap above zero. The footer row also shows 364 and 136. The one-district difference between 364 and 363 was not traced.

Calculation: $32,202,000 is one eighth of $257,616,005 (A15 labels the second installment column `M = K/8`).

### A4. 2026-27 Estimated Special Education Funding (workbook)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: July 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/education-budget/2026-27%20estimated%20special%20education%20funding.xlsx
- Accessed: 2026-12-27
- Pinpoint: Sheets Narrative, 2026-27 est SEF, SE components
- File: a-pde-2026-27-sef.txt

**Fact:** Appropriation and change

> R3: The enacted 2026-27 fiscal year budget includes $1,581,815,000 for the Special Education appropriation. This amount is a $55,000,000 increase (3.6%) over the 2025-2026 appropriation.

> R5: For the Special Education Funding component, increases in the component after the 2013-2014 fiscal year will be distributed based on three categories of support for students with disabilities.

**Fact:** Base year 2013-14 and the $514,250,000 distributed by formula

> R7: For the enacted 2026-27 budget, a school district will receive an estimated allocation as follows:

> R9: 1. An amount equal to its 2013-2014 Base Special Education Funding allocation ($947,535,830.06).

> R10: 2. A prorata share of $514,250,000, based on the school district’s adjusted weighted special education student count multiplied by its market value/personal income aid ratio and its equalized mills multiplier.

**Fact:** Adjusted count and category weights 1.64, 3.08, 6.34

> R12: • Adjusted special education student count equals the sum of:

> R13: a. The sum of the weighted-student counts for categories 1, 2 and 3 calculated by multiplying the number of students in each student category by its weighting --- 1.64, 3.08, and 6.34, respectively, and

> R14: b. The sparsity/size adjustment for qualifying school districts.

> R16: • Sparsity/size adjustment is calculated as follows:

> R17: a. If the school district’s sparsity/size ratio is greater than the 70th percentile sparsity/size ratio, divide the school district’s ratio by the 70th percentile ratio; subtract 1; multiply by 0.7; multiply by the weighted-student count.

> R18: b. If the school district’s sparsity/size ratio is less than or equal to the 70th percentile sparsity/size ratio, the sparsity/size adjustment is 0.

**Fact:** Sparsity/size ratio and equalized mills multiplier

> R20: • Sparsity/size ratio is calculated as follows:

> R21: a. Calculate the sparsity ratio: divide the school district’s average daily membership per square mile by the state total average daily membership per square mile; multiply by 0.5; subtract from 1.

> R22: b. Calculate the size ratio: divide the school district’s average daily membership by the average of the average daily membership for all school districts; multiply by 0.5; subtract from 1.

> R23: c. Calculate the combined sparsity/size ratio by weighting the sparsity ratio at 40 percent and the size ratio at 60 percent.

> R25: • Equalized mills multiplier is calculated as follows:

> R26: a. Calculate the average of the most recent three years of equalized mills.

> R27: b. If the school district’s 3-year average equalized mills is greater than the 70th percentile equalized mills, its equalized mills multiplier equals 1.

> R28: c. If the school district’s 3-year average equalized mills is less than or equal to the 70th percentile equalized mills, divide the school district’s equalized mills by the 70th percentile equalized mills.

**Fact:** Column headings

> R1: AUN | School District | County | 2026-27 est SEF July 2026 | 2025-26 final SEF Apr 2026 | Dollar change | Percent change | 2013-14 Base SEF | 2026-27 Proposed Student-Based Allocation | Adjusted WSC x MV/PI Aid Ratio x EMM | Weighted Student Count (WSC) plus SSA | Weighted Student Count | 3-yr avg Cat 1 x 1.64 factor | 3-yr avg Cat 2 x 3.08 factor | 3-yr avg Cat 3 x 6.34 factor | 2024-25 Cat 1 Count (SD+CS) | 2024-25 Cat 2 Count (SD+CS) | 2024-25 Cat 3 Count (SD+CS) | 2023-24 Cat 1 Count (SD+CS) | 2023-24 Cat 2 Count (SD+CS) | 2023-24 Cat 3 Count (SD+CS) | 2022-23 Cat 1 Count (SD+CS) | 2022-23 Cat 2 Count (SD+CS) | 2022-23 Cat 3 Count (SD+CS) | 2020 Total Square Miles | 2025-26 MV/PI Aid Ratio | ADM 3-yr avg | 2024-25 total ADM | 2023-24 total ADM | 2022-23 total ADM | Sparsity Ratio (step 1) | Sparsity Ratio (step 2) | Sparsity Ratio (step 3) | Sparsity Ratio | Size Ratio (step 1) | Size Ratio (step 2) | Size Ratio | Sparsity/ Size Ratio | Sparsity/Size Adjustment (SSA) | Equalized mills 3-yr avg | 2024-25 prelim Equalized Mills | 2023-24 Equalized Mills | 2022-23 Equalized Mills | Equalized Mills Multiplier (EMM)

**Fact:** Statewide totals row (total, 2025-26, change, base 947,535,830.06, formula 514,249,999.99)

> R503: | | | 1461785843 | 1415035830.2000012 | 46750021 | 0.033 | 947535830.0600001 | 514249999.9900003 | 329441.3769999998 | 718745.8129999998 | 715721 | 558125 | 80277 | 77319 | 348102 | 27775 | 14298 | 341838 | 26023 | 11719 | 330997 | 24407 | 10604 | 45305.672000000035 | | 1683512.9530000014 | | | | 37.159 | | | | | | | 0.77 | | 21.3

**Fact:** Components of the $1,581,815,000 appropriation, including the Contingency Fund

> R1: 2026-27 Special Education Appropriation

> R2: Component Listing

> R4: Special Education Funding (estimated) | 1461785843

> R5: Contingency Fund | 14012437.75

> R6: Contingency Fund APS | 1750082.25

> R7: Contingency Fund Philadelphia CSs | 5000000

> R8: Cordero Community Services | 563000

> R9: Intermediate Unit Core Services | 86693860

> R10: Intermediate Unit Institutionalized Children (Net) | 2343000

> R11: Private Residential Rehabilitative Institutions | 1500000

> R12: Special Education Out of State | 3000000

> R13: Special Education Wards of State | 5166777

> R15: Total 2026-27 Estimated State Appropriation | 1581815000

> R19: Note: Amounts for PRRI, Out of State, and Wards of State are rough estimates. Actual payment amounts will not be known until after receipt of payment requests (OOS, WOS) or finalization of audits (PRRI).

**Fact:** Example districts

> R1: AUN | School District | County | 2026-27 est SEF July 2026 | 2025-26 final SEF Apr 2026 | Dollar change | Percent change | 2013-14 Base SEF | 2026-27 Proposed Student-Based Allocation | Adjusted WSC x MV/PI Aid Ratio x EMM | Weighted Student Count (WSC) plus SSA | Weighted Student Count | 3-yr avg Cat 1 x 1.64 factor | 3-yr avg Cat 2 x 3.08 factor | 3-yr avg Cat 3 x 6.34 factor | 2024-25 Cat 1 Count (SD+CS) | 2024-25 Cat 2 Count (SD+CS) | 2024-25 Cat 3 Count (SD+CS) | 2023-24 Cat 1 Count (SD+CS) | 2023-24 Cat 2 Count (SD+CS) | 2023-24 Cat 3 Count (SD+CS) | 2022-23 Cat 1 Count (SD+CS) | 2022-23 Cat 2 Count (SD+CS) | 2022-23 Cat 3 Count (SD+CS) | 2020 Total Square Miles | 2025-26 MV/PI Aid Ratio | ADM 3-yr avg | 2024-25 total ADM | 2023-24 total ADM | 2022-23 total ADM | Sparsity Ratio (step 1) | Sparsity Ratio (step 2) | Sparsity Ratio (step 3) | Sparsity Ratio | Size Ratio (step 1) | Size Ratio (step 2) | Size Ratio | Sparsity/ Size Ratio | Sparsity/Size Adjustment (SSA) | Equalized mills 3-yr avg | 2024-25 prelim Equalized Mills | 2023-24 Equalized Mills | 2022-23 Equalized Mills | Equalized Mills Multiplier (EMM)

> R86: 114067002 | Reading SD | Berks | 23934749 | 22373071.96 | 1561677 | 0.07 | 9265618.71 | 14669130.78 | 9906.144 | 11123 | 11123 | 7042 | 2230 | 1851 | 4346 | 970 | 353 | 3826 | 720 | 398 | 4710 | 482 | 125 | 10.081 | 0.8906 | 17849.664 | 17746.871 | 17693.474 | 18108.647 | 1770.6243 | 47.7518 | 23.8759 | -22.8759 | 5.3126 | 2.6563 | -1.6563 | -10.1441 | 0 | 22.8 | 20.8 | 24.5 | 23.1 | 1

> R142: 121136603 | Panther Valley SD | Carbon | 2616208 | 2514265.24 | 101943 | 0.041 | 903569.3 | 1712638.33 | 1156.554 | 1370 | 1370 | 959 | 145 | 266 | 561 | 43 | 42 | 611 | 54 | 40 | 584 | 45 | 43 | 34.367999999999995 | 0.8442 | 2152.332 | 2176.831 | 2179.939 | 2100.226 | 62.626 | 1.6889 | 0.8444 | 0.1556 | 0.6406 | 0.3203 | 0.6797 | 0.47 | 0 | 30.3 | 28 | 31.4 | 31.6 | 1

> R217: 125239652 | William Penn SD | Delaware | 7354426 | 6648043.05 | 706383 | 0.106 | 3952896.03 | 3401530.36 | 2297.072 | 3171 | 3171 | 1514 | 484 | 1173 | 737 | 260 | 311 | 1006 | 92 | 187 | 1026 | 120 | 57 | 4.68 | 0.7244 | 5566.814 | 5591.917 | 5516.435 | 5592.089 | 1189.4901 | 32.0792 | 16.0396 | -15.0396 | 1.6568 | 0.8284 | 0.1716 | -5.9128 | 0 | 27.3 | 25.6 | 28.8 | 27.6 | 1

> R365: 123464502 | Lower Merion SD | Montgomery | 3589666 | 3524055.21 | 65611 | 0.019 | 2864773.59 | 724892.71 | 489.524 | 4131 | 4131 | 3132 | 200 | 799 | 2002 | 65 | 119 | 1854 | 63 | 132 | 1875 | 66 | 126 | 24.332 | 0.15 | 8592.313 | 8639.139 | 8554.803 | 8582.996 | 353.1281 | 9.5234 | 4.7617 | -3.7617 | 2.5573 | 1.2786 | -0.2786 | -1.6718 | 0 | 16.2 | 15.8 | 16.5 | 16.2 | 0.79

> R400: 126515001 | Philadelphia City SD | Philadelphia | 198344516 | 187531969.72 | 10812546 | 0.058 | 127243862.37 | 71100653.51 | 48014.659 | 95883 | 95883 | 59206 | 16142 | 20535 | 36265 | 5332 | 3740 | 35970 | 5305 | 3494 | 36068 | 5087 | 2482 | 142.698 | 0.7053 | 196467.55 | 197315.448 | 196206.455 | 195880.746 | 1376.8066 | 37.131 | 18.5655 | -17.5655 | 58.4752 | 29.2376 | -28.2376 | -23.9687 | 0 | 14.6 | 14.3 | 15.2 | 14.2 | 0.71

### A5. 2026-27 Estimated Secondary Career and Technical Education Subsidy (SCTES) (workbook)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: 2026 (file is marked estimated; no month in the extracted text)
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/education-budget/2026-27%20estimated%20secondary%20cte%20subsidy.xlsx
- Accessed: 2026-12-27
- Pinpoint: Sheets Factors and Totals, SD Allocation, CTC Allocation, CS Allocation
- File: a-pde-2026-27-cte.txt

The workbook has no narrative sheet. The method is quoted in A22.

**Fact:** Statewide factors and total

> R1: Range Equalized Mills | High Equalized Mills | Low Equalized Mills | State Median Estimated AIE per WADM | 2026-27 Estimated SCTES July 2026

> R2: 33.1 | 33.5 | 0.4 | 12281 | 141722920

**Fact:** Column headings, district allocation

> R1: SD AUN | School District | County | 2026-27 Estimated SCTES July 2026 | Estimated AIE per WADM | BER | 2024-25 Estimated Equalized Mills | 2025-26 MV/PI Aid Ratio to Use | 2024-25 Vocational ADM | 2024-25 ADM x muiltiplier

Example districts with a row on the district allocation sheet: 0.

**Fact:** Example districts, career and technical center (CTC) allocation sheet

> R1: CTC AUN | CTC Name | CTC County | SD AUN | SD Name | SD County | 2026-27 Estimated SCTES July 2026 | Estimated AIE per WADM | BER | 2024-25 Estimated Equalized Mills | 2025-26 MV/PI Aid Ratio to Use | 2024-25 Vocational ADM | 2024-25 ADM x muiltiplier

> R67: 114060557 | Berks CTC | Berks | 114067002 | Reading SD * | Berks | 1137 | 9524.93 | 12204 | 20.8 | 0.8906 | 0.449 | 0.134

> R98: 121131507 | Carbon Career & Technical Institute | Carbon | 121136603 | Panther Valley SD | Carbon | 159184 | 9086 | 12248 | 28 | 0.8442 | 69.41 | 20.753

> R108: 123460957 | Central Montco Technical High School | Montgomery | 123464502 | Lower Merion SD | Montgomery | 93026 | 22561 | 12174 | 15.8 | 0.375 | 68.153 | 20.377

> R144: 124151607 | Chester County Technical College HS | Chester | 123464502 | Lower Merion SD | Montgomery | 2141 | 22561 | 12174 | 15.8 | 0.375 | 1.571 | 0.469

> R158: 124151607 | Chester County Technical College HS | Chester | 114067002 | Reading SD *E196 | Berks | 4080 | 9524.93 | 12204 | 20.8 | 0.8906 | 1.611 | 0.481

> R242: 125232407 | Delaware County Technical High School | Delaware | 123464502 | Lower Merion SD | Montgomery | 1365 | 22561 | 12174 | 15.8 | 0.375 | 1 | 0.299

> R252: 125232407 | Delaware County Technical High School | Delaware | 125239652 | William Penn SD *E290 | Delaware | 323997 | 13119.68 | 12233 | 25.6 | 0.7244 | 122.281 | 36.562

> R523: 126514007 | Philadelphia AVTS | Philadelphia | 126515001 | Philadelphia City SD | Philadelphia | 12148696 | 11575 | 12165 | 14.3 | 0.7053 | 4976.954 | 1488.109

> R528: 114067107 | Reading Muhlenberg CTC | Berks | 114067002 | Reading SD *E566 | Berks | 2146336 | 9524.93 | 12204 | 20.8 | 0.8906 | 846.218 | 253.019

**Fact:** Example districts on the charter school allocation sheet (all rows)

> R2: 126513734 | Mastery CS-Gratz Campus | Philadelphia | 126515001 | Philadelphia City SD | Philadelphia | 304609 | 11575 | 12165 | 14.3 | 0.7053 | 152.859 | 37.312

> R3: 126519434 | Universal Audenried CS | Philadelphia | 126515001 | Philadelphia City SD | Philadelphia | 792701 | 11575 | 12165 | 14.3 | 0.7053 | 397.787 | 97.099

### A6. Estimated Subsidy Increases for School Districts in 2026/27 Budget Agreement

- Type: agency document (legislative committee staff)
- Issuing body: Pennsylvania House Appropriations Committee (Democratic majority staff)
- Date: 2026-07-13
- URL: https://www.houseappropriations.com/files/Documents/SD%20budget%20day%20track_updated.pdf (page https://www.houseappropriations.com/Topic/2026-2027/865; byte-identical to the main session download)
- Accessed: 2026-12-27
- Pinpoint: Pages 1, 2 and 11 and the district rows
- File: a-hac-2026-27-sd-track.txt

**Fact:** Column headings

> Estimated Subsidy Increases for School Districts in 2026/27 Budget Agreement School District County 2025/26 Basic Education Funding 2026/27 Basic Education Funding BEF Change 2025/26 to 2026/27 2025/26 Special Education Funding 2026/27 Special Education Funding SEF Change 2025/26 to 2026/27 2025/26 Ready to Learn 2026/27 Ready to Learn RTL Change 2025/26 to 2026/27 1- Year Discretionary Subsidies Increase BEF, SEF, RTL 2025/26 to 2026/27 4-Year Discretionary Subsidies Increase BEF, SEF, RTL 2022/23 to 2026/27

**Fact:** Statewide row

> Statewide $8,262,970,736 $8,320,970,736 $58,000,000 0.7% $1,415,035,830 $1,461,785,830 $46,750,000 3.3% $1,376,693,560 $1,941,768,461 $565,074,902 $669,824,902 6.1% $2,919,442,986 33.2%

**Fact:** Philadelphia City SD row

> Philadelphia City SD Philadelphia $1,557,329,060 $1,567,236,183 $9,907,123 0.6% $187,531,970 $198,344,516 $10,812,546 5.8% $316,203,753 $452,820,857 $136,617,104 $157,336,773 7.6% $608,234,358 37.8%

**Fact:** Reading SD row

> Reading SD Berks $214,837,466 $216,181,034 $1,343,568 0.6% $22,373,072 $23,934,749 $1,561,678 7.0% $56,065,030 $81,694,731 $25,629,701 $28,534,946 9.7% $115,562,128 56.0%

**Fact:** William Penn SD row

> William Penn SD Delaware $40,693,313 $41,167,195 $473,882 1.2% $6,648,043 $7,354,426 $706,383 10.6% $9,892,774 $14,273,017 $4,380,243 $5,560,508 9.7% $25,477,989 68.3%

**Fact:** Lower Merion SD row

> Lower Merion SD Montgomery $6,216,645 $6,279,561 $62,916 1.0% $3,524,055 $3,589,666 $65,611 1.9% $290,611 $340,611 $50,000 $178,527 1.8% $1,634,533 19.1%

**Fact:** Panther Valley SD row

> Panther Valley SD Carbon $15,012,561 $15,115,913 $103,352 0.7% $2,514,265 $2,616,208 $101,942 4.1% $4,331,681 $6,327,833 $1,996,152 $2,201,447 10.1% $9,977,832 70.9%

**Fact:** Note on Interboro special education data

> 1 The year-over-year decrease in SEF shown for Interboro School District is due to a data submission error by the school district. The final 2026/27 SEF distribution will use corrected data, and with this correction, the district's allocation is estimated to increase year-over-year.

### A7. 2026/27 Budget Tracking Run (HB 2400 PN 3765)

- Type: agency document (legislative committee staff)
- Issuing body: Pennsylvania House Appropriations Committee (Democratic majority staff)
- Date: 2026-07-12
- URL: https://www.houseappropriations.com/files/Documents/Track%20-%202026-27%20-%20HB2400%20PN3765.pdf (page https://www.houseappropriations.com/Topic/2026-2027/864; byte-identical to the main session download)
- Accessed: 2026-12-27
- Pinpoint: Education lines, dollars in thousands
- File: a-hac-2026-27-track.txt

**Fact:** Columns: 2024/25 Actual, 2025/26 Available, supplemental, revised, 2026/27 proposed, 2026/27 budget

> 2026/27 Budget Tracking Run ($ amounts in thousands)

**Fact:** Basic Education Funding

> Education Basic Education Funding S 8,157,444 8,262,444 8,262,444 8,312,444 8,320,444 58,000 0.7%

**Fact:** Cyber Charter Transition

> Education Cyber Charter Transition S 100,000 0 0 0 0 0

**Fact:** Ready to Learn Block Grants

> Education Ready to Learn Block Grants S 821,500 1,383,481 1,383,481 1,948,481 1,948,481 565,000 40.8%

**Fact:** Special Education

> Education Special Education S 1,486,815 1,526,815 1,526,815 1,576,815 1,581,815 55,000 3.6%

**Fact:** Transfer to Public School Facility

> Education Transfer to Public School Facility Improvement Grant Program S 100,000 125,000 125,000 125,000 125,000 0 0.0%

**Fact:** Career and Technical Education

> Education Career and Technical Education S 144,138 144,138 144,138 158,451 154,138 10,000 6.9%

**Fact:** Pupil Transportation

> Education Pupil Transportation S 692,821 735,908 (14,951) 720,957 732,813 732,813 11,856 1.6%

**Fact:** Authority Rentals

> Education Authority Rentals and Sinking Fund Requirements S 217,007 165,074 165,074 209,423 174,423 9,349 5.7%

**Fact:** School Employees' Social

> Education School Employees' Social Security S 651,866 678,367 13,166 691,533 716,558 713,558 22,025 3.2%

**Fact:** School Employees' Retirement

> Education School Employees' Retirement S 3,089,000 3,252,000 3,252,000 3,361,000 3,361,000 109,000 3.4%

### A8. 2026/27 Budget Summary

- Type: agency document (legislative committee staff)
- Issuing body: Pennsylvania House Appropriations Committee (Democratic majority staff)
- Date: 2026-07-11 (file name)
- URL: https://www.houseappropriations.com/files/Documents/2026_27%20Budget%20Summary%20071126.pdf
- Accessed: 2026-12-27
- Pinpoint: Page 1
- File: a-hac-budget-summary-2026-27.txt

**Fact:** Third installment of adequacy and equity funding; BEF and special education increases as described by the committee

> K-12 Education o $565 million to provide the third installment of adequacy and equity funding o $8.3 billion total, a $50 million increase in Basic Education Funding distributed through the fair funding formula o $1.5 billion total, a $50 million increase in Special Education Funding distributed through the special education fair funding formula o $154 million total, a $10 million or 6.9% increase, for Career and Technical Education

Conflict: A8 says Basic Education Funding rose $50 million; A1, A2 and A7 show $58,000,000. The $58,000,000 equals the $50 million rise in the formula amount ($325,000,000 in the 2025-26 data, A14) plus the $8,000,000 in A2 (researcher's reading of the columns).

### A9. 2016-17 Basic Education Funding (final workbook)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: November 2017 (sheet name)
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/historical-files-and-reports/basic-education/finances%20bef%202016-17.xlsx
- Accessed: 2026-12-27
- Pinpoint: Sheet Narrative and row 503
- File: a-bef-2016-17.txt

**Fact:** 2016-17: base allocation plus $352,398,839 through the formula

> R3: The enacted budget includes $5,895,079,000 for the 2016-2017 Basic Education Funding appropriation. This amount is a $200,000,000 increase (3.46 percent) over the 2015-2016 appropriation.

> R5: The Basic Education Funding allocation for 2016-2017 is calculated as follows:

> R7: 1. Each school district will receive an amount equal to its Basic Education Funding base allocation.

> R9: 2. Each school district will receive a distribution in the student-weighted basic education funding formula determined as follows:

> R11: A prorata share of $352,398,839 based on the school district’s student-weighted average daily membership multiplied by its median household index and its local effort capacity index.

**Fact:** 2016-17 weights used single-year poverty, current expenditures (not net) and a single-year income index

> R13: (a) the average of the school district’s three most recent years’ average daily membership, plus

> R14: (b) the acute poverty average daily membership calculated by multiplying the school district’s average daily membership by its acute poverty percentage and 0.6, plus

> R15: (c) the poverty average daily membership calculated by multiplying the school district’s average daily membership by its poverty percentage and 0.3, plus

> R16: (d) the concentrated poverty average daily membership for qualifying school districts with an acute poverty percentage equal to or greater than 30% calculated by multiplying the school district’s average daily membership by its acute poverty percentage by 0.3, plus

> R26: • Median household index is calculated for each school district as follows: divide 1 by its median household income divided by the State median household income.

> R31: • Excess spending factor is calculated for each school district as follows: divide 1 by its current expenditures per student-weighted average daily membership divided by the Statewide median.

**Fact:** 2016-17 totals

> R1: AUN | School District | County | 2016-17 BEF | 2016-17 BEF Adj Allocation | Base BEF Allocation | 2016-17 Student-Weighted Distribution | 2015-16 Adjustment Factor

> R503: | | | 5894810556.360002 | 5893981644.200004 | 5542411716.679994 | 352398839.6799999

### A10. PA's Fair Funding Formula for Basic Education Explained (budget briefing)

- Type: agency document (legislative committee staff; includes staff opinion)
- Issuing body: Pennsylvania House Appropriations Committee (Democratic majority staff)
- Date: 2020-10-16
- URL: https://www.houseappropriations.com/files/Documents/BEF_Primer_102820.pdf
- Accessed: 2026-12-27
- Pinpoint: Pages 2, 4 and 8
- File: a-hac-befprimer-2020.txt

The briefing argues against hold harmless. Use it for the history of the base, not for its characterizations.

**Fact:** 2015 commission recommendation and Act 51 of 2014

> In 2015, in accordance with Act 51 of 2014, the Basic Education Funding Commission (BEFC), a bipartisan group of members of the General Assembly and administration officials, unanimously recommended a new formula based upon the tenets

**Fact:** Before 2015-16 hold harmless applied annually; the guarantee was then frozen at 2014/15

> In Pennsylvania, beginning in 1992/93 and continuing for more than 20 years, “hold- harmed” was applied annually – essentially “you get what you got last year, plus ‘x’ amount of this new money.” With the adoption of the fair funding formula in 2015/16, Pennsylvania moved away from the annual “hold- harmed” policy by freezing the “hold-harmed” guarantee at 2014/15 levels.

**Fact:** Base through 2020: the 2014/15 amount

> each school district receives the BEF subsidy amount it received in 2014/15 (with adjustments in a few cases) plus its fair share (determined by the fair funding formula) of new funding added to the BEF total since 2014/15.

**Fact:** 2020/21 did not use the formula

> For 2020/21, policymakers temporarily paused the fair funding formula and chose to provide each school district with the same amount it received in 2019/20 given the uncertainty of the global pandemic and resulting economic crisis.

**Fact:** Table 3 footnotes: Act 35 of 2016, Act 44 of 2017, Social Security roll-in

> 1BEF Appropriation includes 2014/15 Basic Education Formula Enhancement appropriation (per Act 1A of 2016); Base amount reflects school districts' share which was less than the total amount appropriated. 2Act 35 of 2016 provided a $15 million supplemental BEF appropriation for 2015/16 (allocated as base adjustments for Chester-Upland SD and Wilkinsburg SD). 3Base amount changed slightly based upon prior year recalculations and audits. 4Act 44 of 2017 increased the base amount for Erie City SD. 5Section 2502.53(b)(iv) of the Public School Code specifies the BEF formula amount given the school district social security roll-in; base amount adjusted slightly based upon prior year recalculations and audits. 6The 2020/21 distribution did not use the fair funding formula and instead established the 2019/20 allocation as a temporary base.

### A11. Basic Education Funding Commission, Report and Recommendations (January 11, 2024)

- Type: agency document (statutory commission report; recommendations, not law; adopted 8-7 according to news coverage not quoted here)
- Issuing body: Basic Education Funding Commission, General Assembly
- Date: 2024-01-11
- URL: https://www.pahouse.com/files/Documents/2024-01-11_123718__Report2.pdf
- Accessed: 2026-12-27
- Pinpoint: Report pages 5 to 12 (PDF pages 8 to 15)
- File: a-befc-report-2024.txt

Extraction note: the PDF's "ti", "ff", "ffi" and "fi" ligatures extracted as unreadable characters; they were replaced with the letters in the saved text. The downloaded PDF in `dl/` is unchanged.

**Fact:** Recommendation 1: three-year averages, concentrated poverty lookback, reset the base to 2023/24, at least $200 million a year

> 1. Employ a three-year average of the Census’ American Community Survey poverty, median household income, and number of households datasets to smooth the trend line for changing factors. 8 2. Extend the qualification for the concentrated poverty factor by allowing a district to qualify if it had 30% or greater acute poverty level in any of the previous three years rather than only the most recent year. For the concentrated poverty weight, the commission recommends multiplying the most recent year ADM by the three-year average acute poverty level and the 0.3 weight. 3. For the 2024/25 distribution and thereatier, reset the base to the 2023/24 allocation, reducing the number of districts that may lose state BEF formula dollars in the future. 4. Provide at least a $200 million increase through the updated formula each year to help school districts with rising costs and inflationary pressures.

**Fact:** Value of a weighted student rose with more money in the formula

> As more money has flowed through the formula, the value of each weighted and adjusted ADM has increased – from $52.14 in 2015/16 to $754.78 in 2023/24 according to Ms. Barrick

**Fact:** Successful-schools method and $13,704 base cost

> The Commission identifies a Pennsylvania-centric approach to define adequacy based upon the following parameters: 1. Use Pennsylvania’s performance standards25 to ascertain which districts are successful. 26 2. Use Pennsylvania’s school funding formulas to calculate weighted student counts. 27 3. Determine what those successful Pennsylvania schools spend28 per weighted student. 4. Apply the successful schools’ adequate spending level as a target for all school districts. Using this methodology, the median spending by successful schools is $13,704 per weighted student.

**Fact:** Target, gap, 387 districts, $5.4 billion

> A school district’s adequacy target is equal to $13,704 multiplied by its weighted student count. An adequacy gap exists where a school district’s current expenditures are below its adequacy target. Out of PA’s 500 school districts, 387, or 77%, have an adequacy gap because they spend below $13,704 per weighted student, and the other 113 school districts are currently spending at or above the recommended adequacy target. Following this methodology, in total, the statewide adequacy gap is $5.4 billion, to which it is important to assign a state and local responsibility.

**Fact:** How the commission defined a successful school and adjusted the weighted count (footnotes 26 and 27)

> 26 A successful school is defined as one that both meets the state’s interim graduation rates in 2020/21 and 2021/22 (htps://www.education.pa.gov/DataAndReporting/Pages/HighSchoolGraduation.aspx) and the proficiency standards for English, math, and science on the PSSAs and Keystone Exams in either 2020/21 or 2021/22 (htps://www.education.pa.gov/DataAndReporting/Assessments/Pages/default.aspx); See Appendix A for listing. 27 For this adequacy calculation, two changes are made to the BEF formula’s weighted student count. First, a five year average (17/18 to 21/22) of the percent low-income data school districts report to PDE is used in place of the Census poverty data, which is still used to inform the split between 0-99% and 100-184% of the federal poverty level. Second, the weighted student count from the Special Education Funding (SEF) formula is added. For this purpose, the SEF weighted student uses the true cost ratios between the general education average and the three cost categories (to avoid double-counting -- 0.64, 4.03, and 9.37, respectively).

**Fact:** Spending definition (footnote 28)

> 28 Spending includes current expenditures net of tuition for patrons revenue (same definition as in Section 2502.53). Current expenditures includes costs associated with instruction, support services, and operation of noninstructional services, and it excludes facilities acquisition and other financing uses.

**Fact:** Local share (33rd or 66th percentile) and tax equity (above the 66th percentile)

> 1. For school districts with an adequacy gap, set the local share equal to the amount of revenue the district would raise if it increased its local tax effort rate to the: a. 33rd percentile local effort rate; or b. 66th percentile local effort rate, if the district has a local capacity above the statewide median and experienced 10% or more growth in its average daily membership over the past 10 years. 2. For all school districts with a local tax effort rate greater than the 66th percentile, provide a tax equity supplement equal to the difference between the school district’s revenue generated at its current local tax effort rate and the revenue it would generate at the 66th percentile local tax effort rate, and multiply that difference by a fractional local capacity index.

**Fact:** Totals and seven-year phase-in recommended

> The methodology referenced above identifies a $5.4 billion adequacy gap, of which, $291 million is determined to be the local responsibility of low tax effort school districts and $5.1 billion rests upon the state; an additional $955 million in state investment is identified to provide tax equity supplements for high tax effort districts. These investments need to be included in the stable BEF base in subsequent years to provide predictability for school districts. A state investment of this size must be phased in, and the Commission recommends a seven-year period. Using the methodology described, this equates to an $871 million adequacy investment in the first year.

Conflicts with enacted versions: the commission recommended tax equity above the 66th percentile and a seven-year phase-in; the 2026-27 workbook (A3) uses the 90th percentile. A search result (news, not a source) says Act 55 of 2024 set nine years; A15 column headings divide by about 9 (`I = E/~9`). The statute text is needed.

### A12. 2024/25 Budget Summary

- Type: agency document (legislative committee staff)
- Issuing body: Pennsylvania House Appropriations Committee (Democratic majority staff)
- Date: 2024-07-11
- URL: https://www.houseappropriations.com/files/Documents/2024_25%20Budget%20SUMMARY%20071124%202.pdf
- Accessed: 2026-12-27
- Pinpoint: Pages 2 and 3 and the legislation list
- File: a-hac-summary-2024-25.txt

**Fact:** 2024-25 new items: adequacy $493 million, tax equity $32 million, $60 million hold harmless relief, $100 million cyber charter reimbursement

> $225 million through the basic education fair funding formula (2.9% increase)  $100 million or 7.2% increase in Special Education Funding  $100 million for mental health and physical safety  $30 million increase for Career and Technical Education (CTE) • $12.7 million or 12% increase for the CTE subsidy • $5 million or 33% increase for CTE equipment grants • $12 million for PA Smart (STEM grants) o NEW subsidies:  $493 million adequacy supplement (in Ready to Learn Block Grant)  $32 million tax equity supplement (in Ready to Learn Block Grant)  $60 million through a new hold harmless relief supplement (in BEF)  $100 million for a new cyber charter reimbursement • $100 million for Public School Facility Improvement Grant Program through the Commonwealth Financing Authority (CFA)

**Fact:** 2024 cyber charter special education tuition change

> Cyber charter school tuition reform (takes effect January 1, 2025) [NEW] o Provides an estimated $34.5 million in savings to school districts in 2024/25

**Fact:** The 2024 School Code act

> School Code (SB700, Act 55 of 2024)

### A13. 2023-24 and 2024-25 Basic Education Funding (final workbooks)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: May 2024 and May 2025 (column and sheet names)
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/historical-files-and-reports/basic-education/ (finances%20bef%202023-24.xlsx, finances%20bef%202024-25.xlsx)
- Accessed: 2026-12-27
- Pinpoint: Column headings and row 503
- File: a-bef-2023-24.txt, a-bef-2024-25.txt

**Fact:** 2023-24 columns and statewide totals

> R1: AUN | School District | County | 2023-24 final BEF May2024 | Base BEF | 2023-24 Student-Weighted Distribution

> R503: | | | 7872444049.010004 | 5881411805.559993 | 1991032243.449999

**Fact:** 2023-24 example districts

> R86: 114067002 | Reading SD | Berks | 201937489.98 | 137467053.95 | 64470436.03

> R142: 121136603 | Panther Valley SD | Carbon | 13968441.85 | 8895014.73 | 5073427.12

> R217: 125239652 | William Penn SD | Delaware | 33619345.54 | 23401221.01 | 10218124.53

> R365: 123464502 | Lower Merion SD | Montgomery | 5715515.65 | 3497127.54 | 2218388.11

> R400: 126515001 | Philadelphia City SD | Philadelphia | 1485989116.35 | 1107444317.33 | 378544799.02

**Fact:** 2024-25 columns and statewide totals

> R1: AUN | School District | County | 2024-25 Total BEF May 2025 | 2024-25 Base BEF | 2024-25 Student-Weighted Distribution | 2024-25 Hold Harmless Supplement

> R503: | | | 8157444048.939997 | 7872444049.010004 | 224999999.90999994 | 60000000.02

**Fact:** 2024-25 example districts

> R86: 114067002 | Reading SD | Berks | 211999612.14 | 201937489.98 | 7251247.75 | 2810874.41

> R142: 121136603 | Panther Valley SD | Carbon | 14742452.31 | 13968441.85 | 528481.84 | 245528.62

> R217: 125239652 | William Penn SD | Delaware | 35143783.5 | 33619345.54 | 1155228.15 | 369209.81

> R365: 123464502 | Lower Merion SD | Montgomery | 6114686.8 | 5715515.65 | 244681.59 | 154489.56

> R400: 126515001 | Philadelphia City SD | Philadelphia | 1537579722.12 | 1485989116.35 | 45615892.02 | 5974713.75

### A14. 2025-26 Basic Education Funding (final workbook)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: April 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/historical-files-and-reports/basic-education/finances%20bef%202025-26.xlsx
- Accessed: 2026-12-27
- Pinpoint: Narrative, columns, row 503
- File: a-bef-2025-26.txt

**Fact:** Narrative: appropriation, base, and $300,000,000 formula amount

> R3: Pennsylvania's 2025-26 enacted fiscal year budget includes $8,157,444,000 for the Basic Education Funding appropriation. This amount is a $75,000,000 (0.92%) increase over the 2024-25 enacted fiscal year appropriation to continue sustained investment in school district basic education programs.

> R7: 1. Each school district will receive a Base amount that is equivalent to its 2023-24 Basic Education Funding allocation plus the Hold Harmless Relief Supplement from the 2024-25 BEF formula.

> R8: 2. Each school district will receive a share of $300,000,000 through the student-weighted distribution formula to continue sustained investment in school district basic education programs.

**Fact:** Data sheet: columns (includes a section 2502.53(c.1) supplement) and totals (c.1 $5,000,000; formula about $325,000,000)

> R1: AUN | School District | County | 2025-26 final BEF Apr 2026 | Base BEF for 2025-26 | 2023-24 final-rev BEF Apr 2026 | 2024-25 Hold Harmless Supplement Apr 2026 | 2025-26 2502.53(c.1) supplement | 2025-26 Student-Weighted Distribution

> R503: | | | 8262970736.419998 | 7932970736.460004 | 7872996829.560003 | 59973906.900000006 | 5000000 | 324999999.96000004

**Fact:** William Penn received the $5,000,000; its 2026-27 base (A2) includes it

> R217: 125239652 | William Penn SD | Delaware | 40693312.8 | 33988555.35 | 33619345.54 | 369209.81 | 5000000 | 1704757.45

Conflict inside the source: the narrative says $8,157,444,000 and $300,000,000 (8,157,444,000 is the 2024-25 appropriation in A7), but the data columns total 8,262,970,736 with 324,999,999.96 through the formula. A1 and A7 give the 2025-26 appropriation as 8,262,444 (thousands). Treat the narrative as out of date and do not quote it for 2025-26 amounts.

### A15. Adequacy and Equity Funding (Ready to Learn Block Grant), 2025/26 detail

- Type: agency document (legislative committee staff)
- Issuing body: Pennsylvania House Appropriations Committee (Democratic majority staff)
- Date: 2025-12-01
- URL: https://www.houseappropriations.com/files/Documents/25-26R~1.PDF (page https://www.houseappropriations.com/Topic/2025-2026/851)
- Accessed: 2026-12-27
- Pinpoint: Column headings and statewide row (pages 2 and on); footnotes on page 13
- File: a-hac-rtl-detail-2025-26.txt

**Fact:** Column headings: state and local share of the gap; installments of about one ninth (adequacy) and one eighth (tax equity); minimum of $50,000

> D E F G = E + F H = G/D I = E/~9 J = G/~9 K L = K/D M = K/8 N = K/8 O P School District County 2021-22 Current Expenditures2 State Share of Adequacy Gap1 Local Share Expectation of Adequacy Gap1 Total Adequacy Gap1 Total Adequacy Gap as a share of SD's Current Expenditures2 First Adequacy Installment 2024-2025 Second Adequacy Installment 2025-2026 Total Tax Equity Gap Total Tax Equity Gap as a share of SD's Current Expenditures2 First Tax Equity Installment 2024-2025 Second Tax Equity Installment 2025-2026 Additional RTL Supplement 2025-2026 Max of ($50k - (H+K)) or $0 Total 2025-2026 Ready to Learn (RTL) Block Grant Appropriation3

**Fact:** Statewide row: state share $4,519,393,868, local share $298,558,605, installments $493,798,000 and $526,440,000, tax equity $32,202,000 twice, additional supplement $6,434,396

> Statewide $30,958,705,897 $4,519,393,868 $298,558,605 $4,818,412,107 15.6% $493,798,000 $526,440,000 $257,616,005 0.8% $32,202,000 $32,202,000 $6,434,396 $1,376,693,560

**Fact:** Philadelphia City SD row

> Philadelphia City SD Philadelphia $3,864,585,041 $1,250,859,009 $0 $1,250,859,009 32.4% $136,671,354 $136,663,739 $0 0.0% $0 $0 $0 $316,203,753

**Fact:** Reading SD row

> Reading SD Berks $274,482,448 $234,668,810 $0 $234,668,810 85.5% $25,640,383 $25,638,954 $0 0.0% $0 $0 $0 $56,065,030

**Fact:** William Penn SD row

> William Penn SD Delaware $109,941,094 $28,973,481 $0 $28,973,481 26.4% $3,165,700 $3,165,524 $9,726,893 8.8% $1,215,862 $1,215,862 $0 $9,892,774

**Fact:** Lower Merion SD row

> Lower Merion SD Montgomery $262,044,782 $0 $0 $0 0.0% $0 $0 $0 0.0% $0 $0 $50,000 $290,611

**Fact:** Panther Valley SD row

> Panther Valley SD Carbon $28,843,156 $16,006,398 $0 $16,006,398 55.5% $1,748,891 $1,748,794 $1,983,920 6.9% $247,990 $247,990 $0 $4,331,681

**Fact:** Footnotes: data revisions; 2021-22 spending is the measuring year

> 1 Data were revised between 2024-25 and 2025-26 to reflect corrected annual financial reports. The adequacy gap calculations depicted reflect the most recent data available. 2 Using 2021-22 Current Expenditures as that is the year against which the adequacy and equity gaps were measured; net of tuition from patrons revenue. RTL payments to charter schools: 3 Includes the base amount (equal to the 2024-25 RTL allocation, including the first adequacy/equity installments), the second adequacy/equity installments, and the minimum supplement. $6,645,184

Conflict: A15 shows an additional supplement (the $50,000 floor) already in 2025-26; A3 and A18 call the 2026-27 minimum adequacy supplement "new".

### A16. Ready to Learn Block Grant and predecessor grants, 2004-05 to 2025-26 (workbook)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: 2025-26 file
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/historical-files-and-reports/ready-to-learn-block-grant---pa-accountability-grants/rtl-pag%202004-05%20to%202025-26.xlsx
- Accessed: 2026-12-27
- Pinpoint: Column headings, Total row, district rows
- File: a-rtl-history.txt

**Fact:** Columns

> R1: Ctgy | AUN | LEA Name | County | 2025-26 Total RTLBG | 2025-26 RTLBG-Fdn | 2025-26 RTLBG-AdeqSupp | 2025-26 RTLBG-TaxEqSupp | 2024-25 Total RTLBG | 2024-25 RTLBG-Fdn | 2024-25 RTLBG-AdeqSupp | 2024-25 RTLBG-TaxEqSupp | 2023-24 RTLBG | 2022-23 RTLBG | 2021-22 RTLBG | 2020-21 RTLBG | 2019-20 RTLBG | 2018-19 RTLBG | 2017-18 RTLBG | 2016-17 RTLBG | 2015-16 RTLBG | 2014-15 RTLBG | 2013-14 PAG | 2012-13 PAG | 2010-11 PAG Supp (paid in 2011-12) | 2010-11 PAG | 2009-10 PAG | 2008-09 PAG | 2007-08 PAG | 2006-07 ABG | 2005-06 ABG | 2004-05 ABG | Note

**Fact:** Statewide totals row

> R676: | | Total | | 1383340655.4400005 | 818262347.0500001 | 532876308.3900003 | 32202000.000000007 | 818404652.0500001 | 292404652 | 493798000.04999995 | 32202000 | 292404652 | 269491285 | 269491285 | 248991777 | 261061081 | 249071138 | 249071138 | 249167475 | 249275985 | 199977166 | 100000000 | 100000000 | 100000000 | 254526000 | 271425000 | 271425000 | 275000000 | 250000000 | 200000000 | 200000000

**Fact:** Example districts

> R86: 1 | 114067002 | Reading SD | Berks | 56065030.35 | 30426075.9 | 25638954.45 | 0 | 30426075.9 | 4785693 | 25640382.9 | | 4785693 | 4785693 | 4785693 | 4785693 | 4785693 | 4785693 | 4785693 | 4785693 | 4785693 | 3774126 | 1912874 | 1912874 | 1912874 | 4868762 | 5192019 | 5192019 | 5260404 | 4426514 | 3501880 | 3501880

> R142: 1 | 121136603 | Panther Valley SD | Carbon | 4331680.68 | 2334897.05 | 1748793.57 | 247990.06 | 2334897.05 | 338016 | 1748891 | 247990.05 | 338016 | 338016 | 338016 | 338016 | 338016 | 338016 | 338016 | 338016 | 338016 | 259707 | 115620 | 115620 | 115620 | 294283 | 313822 | 313822 | 317955 | 311721 | 243444 | 243444

> R217: 1 | 125239652 | William Penn SD | Delaware | 9892773.58 | 5511387.97 | 3165524.02 | 1215861.59 | 5511387.97 | 1129826 | 3165700.38 | 1215861.59 | 1129826 | 1129826 | 1129826 | 1129826 | 1129826 | 1129826 | 1129826 | 1129826 | 1129826 | 905768 | 493508 | 493508 | 493508 | 1256107 | 1339505 | 1339505 | 1357148 | 1295668 | 1015011 | 1015011

> R365: 1 | 123464502 | Lower Merion SD | Montgomery | 290611 | 240611 | 50000 | 0 | 240611 | 240611 | | | 240611 | 240611 | 240611 | 240611 | 240611 | 240611 | 240611 | 240611 | 240611 | 179033 | 65732 | 65732 | 65732 | 167304 | 178412 | 178412 | 180762 | 177218 | 142885 | 142885

> R400: 1 | 126515001 | Philadelphia City SD | Philadelphia | 316203752.97 | 179540013.55 | 136663739.42 | 0 | 179540013.55 | 42868660 | 136671353.55 | | 42868660 | 40368660 | 40368660 | 40368660 | 40368660 | 40368660 | 40368660 | 40368660 | 40368660 | 33773846 | 21639578 | 21639578 | 21639576 | 55078359 | 58735223 | 58735223 | 59508839 | 50508134 | 40280769 | 40280769

Calculation from this file's district rows (category 1): 2024-25 Adequacy Supplement above zero in 348 districts (sum $493,798,000), Tax Equity in 50 (sum $32,202,000). 2025-26 adequacy column above zero in 482 districts (sum $532,876,308, which mixes in the $50,000-floor amounts; 137 of the 482 are $50,000 or less); tax equity in 50 ($32,202,000).

### A17. 2025/26 Budget Summary, Act 1A of 2025

- Type: agency document (legislative committee staff)
- Issuing body: Pennsylvania House Appropriations Committee (Democratic majority staff)
- Date: 2025-11-12 (file name)
- URL: https://www.houseappropriations.com/files/Documents/Budget%20Summary%20SB160%20111225.pdf
- Accessed: 2026-12-27
- Pinpoint: Page 1
- File: a-hac-summary-2025-26.txt

**Fact:** 2025-26: second installment, BEF, special education, cyber charter savings

> Fully funds the second installment ($565 million increase) of adequacy and tax equity payments to meet our constitutional obligation to public schools. o $105 million or 1.3% increase for Basic Education Funding. o $40 million or 2.7% increase for Special Education Funding. o $28.5 million or 6.7% increase for Early Intervention (3–5 year olds). o $178 million or 14.6% in estimated savings to school districts from cyber charter funding reform.  $100 million in cyber charter transition is eliminated.

### A18. Ready to Learn Block Grant (web page)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated; 2026-27 content
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/ready-to-learn-block-grant
- Accessed: 2026-12-27
- Pinpoint: Opening section and acceptable uses
- File: a-rtl-page.txt

**Fact:** 2026-27 parts and governing act

> The 2026-2027 Ready to Learn Block Grant appropriation includes: a Foundation amount of $1,383,402,000; an increase of $526,440,000 in funding through the Adequacy Supplement; a new minimum adequacy supplement of $6,437,000; and an increase of $32,202,000 in the Tax Equity Supplement. Allocations will be distributed based on amendments made to the School Code through Act 47 of 2025.

**Fact:** Tax Equity Supplement allowed uses

> For school districts receiving the Tax Equity Supplement, a resolution of the intent to receive and use the Tax Equity Supplement is required. See Tax Equity Supplement for more detail. The following is the acceptable use of that funding source: Mitigating or preventing an increase in the millage rate of real estate property taxes levied by the school district; Supplementing the amount calculated by the school district for the homestead and farmstead exclusion under section 342 of the Taxpayer Relief Act: Establishing, maintaining or expanding a program provided by the school district that supplements senior tax rebates provided under chapter 13 of the Taxpayer Relief Act; Mitigating or replacing the loss of revenue received by the school district resulting from a decision of a court of this commonwealth within the previous five years relating to an assessment appeal: and Reducing debt.

**Fact:** Reporting requirement from Act 55 of 2024

> Act 55 of 2024 requires a school entity that receives Ready‐to‐Learn funds to report to PDE on how the money received was used. This is through the e-grant application.

### A19. 2026-27 Ready to Learn Block Grant General Information and FAQs

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: 2026
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/ready-to-learn-block-grant/ready-to-learn-block-grant-general-information-and-faqs
- Accessed: 2026-12-27
- Pinpoint: FAQ
- File: a-rtl-faq.txt

**Fact:** Eligibility

> All school districts and certain charter schools are eligible for 2026-27 RTL allocations. The online spreadsheet (Excel) provides details of the LEAs that qualify for each portion of 2026-27 RTL appropriation.

**Fact:** Supplements roll into the Foundation

> School Code language provides for Adequacy and Equity supplements to become part of the RTL Foundation.

**Fact:** Tax equity money is spent the following year

> The statutory language related to the Tax Equity Supplement requires the funds received in the current year to be used in the subsequent year.

**Fact:** Resolution requirement and section 2599.6

> Statutory language indicates that “…the local board of school directors must adopt a resolution in conjunction with actions taken in accordance with the adoption and submission requirements under section 311(a) and (d) of the Taxpayer Relief Act, related to the adoption of preliminary budgets that declares the school district's intent to receive and use the available money…” This language has been determined to be broad enough to mean that a Tax Equity Supplement resolution doesn’t have to be adopted at the exact same time as the Act 1 actions (resolution or preliminary budget) but the timing should be similar.

> that meets the requirements of the statute, 2599.6(g)(3)(iii).

### A20. Expanded description of acceptable uses of Ready to Learn Foundation and Adequacy allocations; Tax Equity Supplement page

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated; cites Act 55 of 2024
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/ready-to-learn-block-grant/expanded-use and /tax-equity-supplement
- Accessed: 2026-12-27
- Pinpoint: Uses list
- File: a-rtl-expanded.txt, a-rtl-taxeq.txt

**Fact:** Uses of Foundation and Adequacy money (start of list)

> To establish, maintain or expand any of the following programs or activities: I. Programs or activities that focus on high-quality academics, including any of the following: (A) A quality pre-kindergarten program aligned with the current academic standards contained in 22 Pa. Code Ch. 4

**Fact:** Tax equity eligibility text quoted from Act 55 of 2024 (the page sets it in capitals)

> “TO BE ELIGIBLE TO RECEIVE AVAILABLE MONEY, THE LOCAL BOARD OF SCHOOL DIRECTORS MUST ADOPT A RESOLUTION IN CONJUNCTION WITH ACTIONS TAKEN IN ACCORDANCE WITH THE ADOPTION AND SUBMISSION REQUIREMENTS UNDER SECTION 311(A) AND (D) OF THE ACT OF JUNE 27, 2006 (1ST SP.SESS., P.L.1873, NO.1), KNOWN AS THE TAXPAYER RELIEF ACT, RELATED TO THE ADOPTION OF PRELIMINARY BUDGETS THAT DECLARE THE SCHOOL DISTRICT'S INTENT TO RECEIVE AND USE THE AVAILABLE MONEY FOR A PURPOSE SPECIFIED UNDER SUBPARAGRAPH (III) DURING THE SUBSEQUENT FISCAL YEAR FOR WHICH THE MONEY HAS BEEN APPROPRIATED BY THE GENERAL ASSEMBLY.”

### A21. Special Education Funding, 2023-24 to 2025-26 (final workbooks)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: May 2024, 2025, April 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/historical-files-and-reports/special-education/ (finances%20sef%202023-24.xlsx, 2024-25, 2025-26)
- Accessed: 2026-12-27
- Pinpoint: Narrative rows 3, 9, 10 and row 503
- File: a-sef-2023-24.txt, a-sef-2024-25.txt, a-sef-2025-26.txt

**Fact:** 2023-24 appropriation, base, formula amount, totals

> R3: The enacted budget for fiscal year 2023-24 includes $1,386,815,000 for the Special Education appropriation. This amount is a $50,000,000 increase (x.xx%) over the 2022-2023 appropriation.

> R9: 1. An amount equal to its 2013-2014 Base Special Education Funding allocation ($947,535,830.06).

> R10: 2. A prorata share of $336,600,000, based on the school district’s adjusted weighted special education student count multiplied by its market value/personal income aid ratio and its equalized mills multiplier.

> R503: | | | 1284135830.0499995 | 947535830.0600007 | 336599999.9899998 | 304140.15300000017 | 664993.0519999999 | 662343 | 526654 | 72480 | 63209 | 330997 | 24407 | 10604 | 317899 | 22304 | 9536 | 314511 | 23924 | 9800 | 45305.672 | 275.88079999999985 | 1698414.6439999987 | | | | 37.4879 | | | | | | | 0.773 | | 21.7

**Fact:** 2023-24 example districts

> R86: 114067002 | Reading SD | Berks | 19316799.09 | 9265618.71 | 10051180.38 | 9081.9 | 10091 | 10091 | 7787 | 1404 | 900 | 5063 | 398 | 138 | 4594 | 446 | 165 | 4588 | 523 | 122 | 10.081 | 0.9 | 18636.884 | 18622.127 | 18626.467 | 18662.059 | 1848.7138 | 49.3149 | 24.6574 | -23.6574 | 5.4865 | 2.7432 | -1.7432 | -10.5088 | 0 | 24.5 | 25.5 | 22.7 | 25.3 | 1

> R142: 121136603 | Panther Valley SD | Carbon | 1989455.14 | 903569.3 | 1085885.84 | 981.169 | 1188 | 1188 | 828 | 163 | 197 | 543 | 52 | 33 | 517 | 53 | 30 | 454 | 55 | 31 | 34.367999999999995 | 0.8259 | 1976.621 | 2071.693 | 2001.194 | 1856.976 | 57.5134 | 1.5341 | 0.767 | 0.233 | 0.5819 | 0.2909 | 0.7091 | 0.5186 | 0 | 34.5 | 34.3 | 36.5 | 32.6 | 1

> R217: 125239652 | William Penn SD | Delaware | 6028525.26 | 3952896.03 | 2075629.23 | 1875.467 | 2584 | 2584 | 1579 | 453 | 552 | 992 | 128 | 63 | 956 | 162 | 55 | 941 | 151 | 143 | 4.68 | 0.7258 | 5634.746 | 5591.125 | 5593.288 | 5719.826 | 1204.0055 | 32.1171 | 16.0585 | -15.0585 | 1.6588 | 0.8294 | 0.1706 | -5.921 | 0 | 34.6 | 34.3 | 34.5 | 35 | 1

> R365: 123464502 | Lower Merion SD | Montgomery | 3332610.17 | 2864773.59 | 467836.58 | 422.721 | 3613 | 3613 | 2685 | 148 | 780 | 1722 | 56 | 117 | 1664 | 51 | 114 | 1525 | 38 | 139 | 24.332 | 0.15 | 8714.398 | 8589.266 | 8674.401 | 8879.528 | 358.1455 | 9.5536 | 4.7768 | -3.7768 | 2.5654 | 1.2827 | -0.2827 | -1.6803 | 0 | 17 | 17.4 | 16.8 | 16.9 | 0.78

> R400: 126515001 | Philadelphia City SD | Philadelphia | 167651796.62 | 127243862.37 | 40407934.25 | 36511.216 | 81214 | 81214 | 55873 | 13219 | 12122 | 35598 | 4574 | 2041 | 33242 | 3958 | 1800 | 33367 | 4343 | 1895 | 142.698 | 0.7136 | 201280.652 | 197718.347 | 201624.761 | 204498.849 | 1410.5359 | 37.6264 | 18.8132 | -17.8132 | 59.2554 | 29.6277 | -28.6277 | -24.3019 | 0 | 13.7 | 13.3 | 13.5 | 14.2 | 0.63

**Fact:** 2024-25 appropriation, base, formula amount, totals

> R3: The enacted budget for fiscal year 2024-25 includes $1,436,815,000 for the Special Education appropriation. This amount is a $50,000,000 increase over the 2023-2024 appropriation.

> R9: 1. An amount equal to its 2013-2014 Base Special Education Funding allocation ($947,535,830.06).

> R10: 2. A prorata share of $430,100,000, based on the school district’s adjusted weighted special education student count multiplied by its market value/personal income aid ratio and its equalized mills multiplier.

> R503: | | | 1377635830.1700003 | 947535830.0600001 | 430100000.1099998 | 316405.50199999986 | 686772.3769999999 | 683869 | 541885 | 74691 | 67293 | 341836 | 26024 | 11720 | 330997 | 24407 | 10604 | 318401 | 22304 | 9536 | 45305.672000000035 | | 1686707.606 | | | | 37.2295 | | | | | | | 0.7698 | | 21.4

**Fact:** 2024-25 example districts

> R86: 114067002 | Reading SD | Berks | 21703894.42 | 9265618.71 | 12438275.71 | 9150.288 | 10122 | 10122 | 7854 | 1361 | 907 | 4710 | 482 | 125 | 5063 | 398 | 138 | 4594 | 446 | 165 | 10.081 | 0.904 | 18452.414 | 18108.647 | 18622.127 | 18626.467 | 1830.415 | 49.1657 | 24.5828 | -23.5828 | 5.4699 | 2.7349 | -1.7349 | -10.474 | 0 | 23.8 | 23.1 | 25.5 | 22.7 | 1

> R142: 121136603 | Panther Valley SD | Carbon | 2356640.42 | 903569.3 | 1453071.12 | 1068.96 | 1275 | 1275 | 899 | 154 | 222 | 584 | 45 | 43 | 543 | 52 | 33 | 517 | 53 | 30 | 34.367999999999995 | 0.8384 | 2057.704 | 2100.226 | 2071.693 | 2001.194 | 59.8726 | 1.6082 | 0.8041 | 0.1959 | 0.6099 | 0.3049 | 0.6951 | 0.4954 | 0 | 34.1 | 31.6 | 34.3 | 36.5 | 1

> R217: 125239652 | William Penn SD | Delaware | 6423849.61 | 3952896.03 | 2470953.58 | 1817.771 | 2415 | 2415 | 1625 | 422 | 368 | 1026 | 120 | 57 | 992 | 128 | 63 | 956 | 162 | 55 | 4.68 | 0.7527 | 5592.167 | 5592.089 | 5591.125 | 5593.288 | 1194.9074 | 32.0957 | 16.0478 | -15.0478 | 1.6577 | 0.8288 | 0.1712 | -5.9164 | 0 | 32.1 | 27.6 | 34.3 | 34.5 | 1

> R365: 123464502 | Lower Merion SD | Montgomery | 3470722.84 | 2864773.59 | 605949.25 | 445.77 | 3810 | 3810 | 2877 | 179 | 754 | 1875 | 66 | 126 | 1722 | 56 | 117 | 1664 | 51 | 114 | 24.332 | 0.15 | 8615.554 | 8582.996 | 8589.266 | 8674.401 | 354.0832 | 9.5108 | 4.7554 | -3.7554 | 2.5539 | 1.2769 | -0.2769 | -1.6683 | 0 | 16.8 | 16.2 | 17.4 | 16.8 | 0.78

> R400: 126515001 | Philadelphia City SD | Philadelphia | 179544793.05 | 127243862.37 | 52300930.68 | 38475.476 | 84697 | 84697 | 57349 | 13983 | 13365 | 36068 | 5087 | 2482 | 35598 | 4574 | 2041 | 33242 | 3958 | 1800 | 142.698 | 0.7098 | 198408.57 | 195880.746 | 197720.203 | 201624.761 | 1390.4089 | 37.3469 | 18.6734 | -17.6734 | 58.8153 | 29.4076 | -28.4076 | -24.1139 | 0 | 13.7 | 14.2 | 13.3 | 13.5 | 0.64

**Fact:** 2025-26 appropriation, base, formula amount, totals

> R3: Pennsylvania's 2025-26 enacted fiscal year budget includes $1,526,815,000 for the Special Education appropriation. This amount is a $40,000,000 increase (2.7%) over the 2024-2025 appropriation.

> R9: 1. An amount equal to its 2013-2014 Base Special Education Funding allocation ($947,535,830.06).

> R10: 2. A prorata share of $467,500,000, based on the school district’s adjusted weighted special education student count multiplied by its market value/personal income aid ratio and its equalized mills multiplier.

> R503: | | | 1415035830.2000012 | 947535830.0600007 | 467500000.1400007 | 328874.4670000004 | 718748.0110000002 | 715723 | 558124 | 80280 | 77319 | 348102 | 27775 | 14298 | 341836 | 26025 | 11720 | 330997 | 24407 | 10604 | 45305.672 | | 1683562.3630000013 | | | | 37.1601 | | | | | | | 0.77 | | 21.3

**Fact:** 2025-26 example districts

> R86: 114067002 | Reading SD | Berks | 22373071.96 | 9265618.71 | 13107453.25 | 9220.763 | 10471 | 10471 | 7434 | 1642 | 1395 | 3826 | 720 | 398 | 4710 | 482 | 125 | 5063 | 398 | 138 | 10.081 | 0.8806 | 18141.416 | 17693.474 | 18108.647 | 18622.127 | 1799.5651 | 48.4273 | 24.2136 | -23.2136 | 5.3878 | 2.6939 | -1.6939 | -10.3017 | 0 | 24.4 | 24.5 | 23.1 | 25.5 | 1

> R142: 121136603 | Panther Valley SD | Carbon | 2514265.24 | 903569.3 | 1610695.94 | 1133.084 | 1351 | 1351 | 950 | 154 | 247 | 611 | 54 | 40 | 584 | 45 | 43 | 543 | 52 | 33 | 34.367999999999995 | 0.8387 | 2117.286 | 2179.939 | 2100.226 | 2071.693 | 61.6063 | 1.6578 | 0.8289 | 0.1711 | 0.6288 | 0.3144 | 0.6856 | 0.4798 | 0 | 32.4 | 31.4 | 31.6 | 34.3 | 1

> R217: 125239652 | William Penn SD | Delaware | 6648043.05 | 3952896.03 | 2695147.02 | 1895.968 | 2648 | 2648 | 1653 | 348 | 647 | 1006 | 92 | 187 | 1026 | 120 | 57 | 992 | 128 | 63 | 4.68 | 0.716 | 5566.55 | 5516.435 | 5592.089 | 5591.125 | 1189.4337 | 32.0083 | 16.0041 | -15.0041 | 1.6532 | 0.8266 | 0.1734 | -5.8976 | 0 | 30.2 | 28.8 | 27.6 | 34.3 | 1

> R365: 123464502 | Lower Merion SD | Montgomery | 3524055.21 | 2864773.59 | 659281.62 | 463.788 | 3964 | 3964 | 2980 | 191 | 793 | 1854 | 63 | 132 | 1875 | 66 | 126 | 1722 | 56 | 117 | 24.332 | 0.15 | 8575.688 | 8554.803 | 8582.996 | 8589.266 | 352.4448 | 9.4844 | 4.7422 | -3.7422 | 2.5468 | 1.2734 | -0.2734 | -1.6609 | 0 | 16.7 | 16.5 | 16.2 | 17.4 | 0.78

> R400: 126515001 | Philadelphia City SD | Philadelphia | 187531969.72 | 127243862.37 | 60288107.35 | 42411.164 | 91148 | 91148 | 58842 | 15366 | 16940 | 35970 | 5305 | 3494 | 36068 | 5087 | 2482 | 35598 | 4574 | 2041 | 142.698 | 0.705 | 196602.468 | 196206.455 | 195880.746 | 197720.203 | 1377.752 | 37.0761 | 18.538 | -17.538 | 58.3888 | 29.1944 | -28.1944 | -23.9318 | 0 | 14.2 | 15.2 | 14.2 | 13.3 | 0.66

### A22. Summary of the Governor's Recommended Budget, Department of Education, 2026-27

- Type: agency document (proposal, not enacted)
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: February 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/education-budget/legislativematerials/2026-27%20education%20summary%20of%20the%20governors%20recommended%20budget.pdf
- Accessed: 2026-12-27
- Pinpoint: Program narratives and "Disbursement Criteria" (PDF pages 24 to 69)
- File: a-gov-summary-2026-27.txt

**Fact:** Cyber charter reimbursement: basis, and no funding in 2025-26 or 2026-27

> This appropriation provides funding to reimburse school districts for the cost of tuition paid to cyber charter schools. (B.) STATUTORY AUTHORITY Funding to school districts are provided for under Section 2591.1 (e) of the Public School Code. (C.) DISBURSEMENT CRITERIA (INCLUDING FORMULA) Funds are used for reimbursement based on the total tuition paid by a school district for students enrolled in a cyber charter school. 7. COST ASSUMPTIONS No funding provided in FY 2025-26 or FY 2026-27.

**Fact:** Ready to Learn: statutory authority and foundation floor

> 24 P.S. § 25-2599.6 (C.) DISBURSEMENT CRITERIA (INCLUDING FORMULA) School districts and charter schools eligible for funding under the Ready To Learn appropriation must submit a plan for how funds will be used. Funds for foundation grants will be allocated based on amounts received by the school entity in an amount not less than the amount received by the school entity from the appropriation for the Ready To Learn Block Grant during the 2024-25 fiscal year. Additional funding proposed for adequacy and tax equity supplements will be distributed to qualifying districts based on a formula in Section 25-2599.6 of the Pennsylvania Public School Code, as amended by Act 47 of 2025.

**Fact:** School safety and mental health transfer

> Funds will be transferred to the School Safety and Security Fund to be driven out as grants by the School Safety and Security Committee of the Pennsylvania Commission on Crime and Delinquency.

**Fact:** Pre-K Counts distribution and proposed rates

> Funds are disbursed through a competitive grant process that occurs every 5-years or when additional funding is available and gives priority to communities with a high percentage of unmet need. Eligible provider types are school districts, head start agencies, private licensed nursery schools, and DHS-licensed childcare facilities with a Keystone STARS Quality Rating of 3 or 4.

> For FY 2026-27, a $7,500,000 initiative is recommended to invest in high-quality early childhood education for 3- and 4-year-olds by increasing the cost per child from $10,750 to $11,000 for full time slots and from $5,375 to $5,500 for part time slots.

**Fact:** Secondary CTE subsidy formula factors, section 2502.8

> allocation is determined using the formula described in Section 2502.8 of the Pennsylvania Public School Code. The formula uses the weighted vocational average daily membership, the market value/personal income aid ratio, and the actual instructional expense as factors for reimbursement. Additional funding since school year 2000-01 is distributed to career and technical centers, school districts and charter schools with eight or more programs, and to school districts and charter schools offering a vocational agricultural program.

**Fact:** CTE equipment grants

> Career and Technical Education Equipment grants are distributed through a formula.

**Fact:** PlanCon reimbursements

> Since FY 2016-17, PlanCon reimbursements have been wholly or partially funded through the PlanCon Bond Projects Fund. This is a special revenue fund created by Act 25 of 2016 for the reimbursement of school construction costs from the net proceeds of bonds issued through the Commonwealth Financing Authority. The Act authorized up to $2.5 billion in debt to be issued by June 30, 2025. The first bond was issued in October 2016, the second in January 2018, and the third in May 2019. The statutory authority to issue debt expired on June 30, 2025.

> PlanCon reimbursements occur via semi-annual payments. The charter school reimbursement payment occurs on an annual basis.

**Fact:** Facility improvement grant transfer

> Funding will be transferred to the Public School Facility Grant Program administered by the Commonwealth Financing Authority.

**Fact:** Pupil transportation formula

> The current formula pays school districts using a vehicle-based formula, which includes the following factors:  Vehicle allowance, based on the age and capacity of a vehicle,  Mileage allowance,  Utilized passenger capacity miles allowance, and  Excess driver hour allowances, when approved by the department. The allowances in the formula are kept current by adjustments determined in accordance with the percentage change in the consumer price index (CPI) for the year immediately preceding the year of operation, as specified in the State Board of Education Regulations Sections 23.35, 23.36 and 23.39.

**Fact:** Nonpublic and charter transportation: $385 per student

> School districts will receive $385 for each of an estimated 167,450 nonpublic and charter school students transported during the 2025-26 school year.

**Fact:** Special education components and distribution

> Special Education Contingency Fund - $15,762,520 Competitive grants to school districts and charter schools for the education of extraordinary cost students.

> School District Funding: These funds are disbursed through the Special Education Funding formula six times during the fiscal year. Special Education Contingency Fund: These funds are disbursed through competitive grants to school districts and charter schools.

**Fact:** Social Security reimbursement share; Act 33 of 2023 moved it out of BEF

> For employees with an employment history prior to July 1, 1994, the Commonwealth reimburses the school entity for 50 percent of the employer's share of Social Security and Medicare expenses. For employees hired after June 30, 1994, with no previous public school employment, the Commonwealth reimburses the school entity based upon the greater of its market value/personal income aid ratio or 50 percent. (B.) STATUTORY AUTHORITY

> Act 33 of 2023 ended the required payment of Social Security subsidy to school districts from the Basic Education Funding appropriation.

**Fact:** Retirement reimbursement share

> Beginning with FY 1995-96, employees hired by a public school entity after June 30, 1994, with no previous public school employment, the Commonwealth reimburses the school entity based upon the greater of its market value/personal income aid ratio or 50 percent. Employees with a public school employment history prior to July 1,1994, the Commonwealth reimburses the school entity 50 percent of the employer's share of retirement expenses.

### A23. School Code transportation sections (PDE compilation) and pupil transportation pages

- Type: agency document (PDE reproduction of statute; main session to check against the official code)
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated compilation; cost index dated 2026-01-13
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/pupil-transportation/pupiltransp%20schoolcode%20transportation.pdf
- Accessed: 2026-12-27
- Pinpoint: Sections 2509.3 and 2541; FAQ; cost index table
- File: a-trans-code.txt, a-transport-faq.txt, a-trans-costindex.txt

Other addresses: transportation FAQ https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/reporting/pupil-transportation/pupil-transportation-faqs ; cost index https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/pupil-transportation/pupil-transportation-subsidy/cost%20index%20history.pdf

**Fact:** Nonpublic transportation payment, current step $385

> thereafter, each school district shall be paid the sum of three hundred eighty-five ($385) for each nonpublic school pupil transported.

**Fact:** Subsidy share based on aid ratio and the 50 percent floor (compilation text)

> for the approved reimbursable costs incurred in providing transportation under section 1361 for nonpublic school pupils and under section 1362 for hazardous conditions: Provided, however, that no district shall receive less than fifty percent (50%) of such approved reimbursable

**Fact:** State subsidy covers about half of district cost on average

> Yes. On a statewide average, the pupil transportation subsidy covers approximately half of a school district's transportation costs.

**Fact:** Cost index, latest row

> 2025 2.70% 7.634 2026-27 2027-28

### A24. Reimbursement of Social Security and Medicare Tax Contributions

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/reporting/reimbursement-of-social-security-and-medicare-tax-contributions
- Accessed: 2026-12-27
- Pinpoint: Page text
- File: a-ssmed.txt

**Fact:** Share and timing

> This amount, equal to the sum of (a) 50% of contributions for "existing" employees and (b) the greater of 50% or the market value/personal income aid ratio for "new" employees, is paid quarterly, following the receipt of data from each LEA.

### A25. PSERS employer contribution rate fact sheet (fiscal year 2027-28)

- Type: agency document
- Issuing body: Public School Employees' Retirement System (PSERS)
- Date: certified 2026-12-17
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/psers/documents/transparency/ecr-resources/ecr%20fact%20sheet.pdf
- Accessed: 2026-12-27
- Pinpoint: Pages 1 and 2
- File: a-psers-ecr-faq.txt

**Fact:** State reimbursement of the school employer share

> School entities are responsible for paying 100% of the employer share of contributions to PSERS. The Commonwealth reimburses school entities for half of the payment for employees hired on or before June 30, 1994. School entities are reimbursed by the Commonwealth based on a statutory formula for employees hired after June 30, 1994, but not less than half of the payment.

**Fact:** Fiscal year 2027-28 rate (2026-27 rate is in the rate history table of this file)

> certified an employer contribution rate (ECR) of 33.08% for fiscal year 2027-28, which is effective July 1, 2027.

### A26. School Safety and Security (grant program page)

- Type: agency document
- Issuing body: Pennsylvania Commission on Crime and Delinquency (PCCD)
- Date: undated
- URL: https://www.pa.gov/agencies/pccd/programs-and-services/school-safety-and-security
- Accessed: 2026-12-27
- Pinpoint: Grant description
- File: a-pccd-mhs.txt

**Fact:** Who else can receive grants and eligible uses

> Grants are available to eligible nonpublic schools to address school violence and school mental health, and to municipalities, law enforcement agencies, and approved school security personnel third-party vendors for provision of school security personnel services.

### A27. Public School Facility Improvement Grant Program

- Type: agency document
- Issuing body: Department of Community and Economic Development (DCED)
- Date: undated
- URL: https://dced.pa.gov/programs/public-school-facility-improvement-grant-program/
- Accessed: 2026-12-27
- Pinpoint: Program description
- File: a-dced-facility.txt

**Fact:** Who may apply; project floor and grant cap

> A school entity is eligible to apply for a grant. “School Entity” is defined as a school district or area career and technical school. Funding Grants are available for eligible improvement projects with a total project cost of $500,000 or more. Grants shall not exceed $5,000,000 for any project.

### A28. School Construction and Facilities (PlanCon)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated; 2026/2027 content
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/school-construction-improvements-reconfigurations/school-construction-and-facilities-plancon
- Accessed: 2026-12-27
- Pinpoint: Opening section
- File: a-plancon.txt

**Fact:** Status of new applications

> Applications for PlanCon 2.0 (under Act 70 of 2019) & the Maintenance Program (under Act 70 of 2019) for the 2026/2027 school year are not being accepted. This does not affect the PDE-2071 Reimbursement Applications for existing projects.

### A29. Pennsylvania Pre-K Counts

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated
- URL: https://www.pa.gov/agencies/education/programs-and-services/instruction/early-learning/preschool-programs
- Accessed: 2026-12-27
- Pinpoint: Program description
- File: a-prek.txt

**Fact:** Eligibility

> Pennsylvania Pre-K Counts (Pre-K Counts) provides quality half-day and full-day pre-kindergarten to eligible 3 and 4 year olds in Pennsylvania. Pre-K Counts is designed for children who: Are between age 3 and until the entry age for kindergarten; Are at risk of school failure and living in families earning up to 300 percent of the federal income poverty level

### A30. Aid Ratio Calculation Methodology

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: August 2018
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/financial-data-elements/aid-ratios/finances%20aidratio%20calcmethodology.pdf
- Accessed: 2026-12-27
- Pinpoint: Page 1
- File: a-aid-method.txt

**Fact:** Market value, personal income and combined aid ratios

> Market Value Aid Ratio (MV AR): 1 - ( School District Market Value / SD WADM State Total Market Value / State Total WADM * 0.5 ) Personal Income Aid Ratio (PI AR): 1 - ( School District Personal Income / SD WADM State Total Personal Income / State Total WADM * 0.5 ) Market Value / Personal Income Aid Ratio (MV / PI AR): ( 0.6 * MV AR ) + ( 0.4 * PI AR )

**Fact:** Definitions of market value, personal income and weighted average daily membership

> Market Value (MV) : Sales value of taxable real estate as certified by the State Tax Equalization Board. The 2016 market value is used in the calculation of the market value aid ratio for payable year 2018-2019.

> Personal Income (PI) : Personal income, excluding out-of-state income, reported on PA-40 income tax form. Data is certified by the Department of Revenue. The 2016 personal income is used in the calculation of the personal income aid ratio for payable year 2018-2019. Note: ‘State Total’ personal income includes out-of-state income.

> Weighted Average Daily Membership (WADM) : Calculated by weighting half-time kindergarten ADM at 0.5, full-time kindergarten and elementary ADM at 1.0, and secondary ADM at 1.36. The 2016-2017 WADM is used in the calculation of the aid ratios for payable year 2018-2019.

### A31. Financial Data Elements (web page)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/financial-data/financial-data-elements
- Accessed: 2026-12-27
- Pinpoint: Aid Ratios, ADM, Personal Income sections
- File: a-fde.txt

**Fact:** Aid ratio meaning and uses

> Aid ratio is the general term for three numerical values - market value aid ratio (MV AR), personal income aid ratio (PI AR), and market value/personal income aid ratio (MV/PI AR) - calculated in accordance with Section 2501(14), (14.1), and (14.2) of the School Code. Various state subsidies use aid ratios in their calculations. The MV/PI AR represents the relative wealth (market value and income), in relation to the state average, for each pupil in a school district.

> The MV AR is used in the following subsidies: Pupil Transportation Subsidy and Authority Rentals and Sinking Fund Requirements; the MV/PI AR is used in all other state subsidies that require an aid ratio. In addition, the MV/PI AR is used in the calculation of the Act 1 adjusted index for each school district.

**Fact:** ADM and weighted ADM

> Average daily membership (ADM) is the term used for all resident pupils of the school district for whom the school district is financially responsible. It is calculated by dividing the aggregate days membership for all children on active rolls by the number of days the school district is in session.

> Weighted average daily membership (WADM) is the term used for the assignment of weight by grade level to ADM. The current weighting is half-time kindergarten at 0.5, full-time kindergarten and elementary (grades 1-6) at 1.0, and secondary (grades 7-12) at 1.36.

**Fact:** Personal income source

> These files reflect personal income for residents of the school district, excluding out-of-state income, as reported on the PA-40 income tax return. Data is certified to PDE by the Department of Revenue.

### A32. Annual Financial Report (AFR) glossaries (revenue and equalized mills; expenditures)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/financial-data/summary-of-annual-financial-report-data/ (selected-revenue-data-and-equalized-mills-...-glossary-of-terms, glossary-of-expenditures)
- Accessed: 2026-12-27
- Pinpoint: Terms
- File: a-afr-glossary-rev.txt, a-afr-glossary-exp.txt

**Fact:** Equalized mills

> A standardized millage calculated by dividing a school district’s total taxes collected and remitted by its total market value as certified by the Pennsylvania State Tax Equalization Board.

**Fact:** Current expenditures

> Includes expenditures with reference to the functional classifications of Instruction, Support Services, and Operation of Noninstructional Services.

**Fact:** Actual instruction expense per weighted ADM

> Actual instruction expense divided by the school district's weighted average daily membership.

There is no separate PDE "basic education funding" explanatory page among the pages found; the formula is explained in the narrative sheets (A2, A9, A14). "Net current expenditures" (current expenditures minus tuition from patrons) is stated in A2, A3 and A11.

### A33. General Information Regarding Child Accounting (glossary)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: undated
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/reporting/child-accounting/general-information-regarding-child-accounting
- Accessed: 2026-12-27
- Pinpoint: Glossary
- File: a-childacct.txt

**Fact:** ADM and weighted ADM

> AVERAGE DAILY MEMBERSHIP (ADM): The average number of students in membership during the reporting period (aggregate days membership divided by days in session).

> WEIGHTED AVERAGE DAILY MEMBERSHIP (WADM): The assignment of weight by instructional level to the average daily membership. The current weighting is half-time kindergarten at 0.5; full-time kindergarten at 1.0; elementary (grades 1-6) at 1.0; and secondary (grades 7-12) at 1.36.

### A34. District-level data files (inputs)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: years as stated per file
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/financial-data/ and https://www.pa.gov/agencies/education/data-and-reporting/enrollment (exact file addresses in the list below)
- Accessed: 2026-12-27
- Pinpoint: Column headings per sheet
- File: a-adm-2024-25.txt, a-adm-2015-16.txt, a-aid-2026-27.txt, a-aid-2025-26.txt, a-pi-2023.txt, a-selected-2022-23.txt, a-retax-2026-27.txt, a-aie.txt, a-afr-exp-2024-25.txt, a-afr-rev-2024-25.txt, a-el-counts-2025-26.txt, a-enroll-2025-26.txt, a-etran-2023-24.txt, a-charter-selexp-2026-27.txt, a-sctes-2025-26.txt

Downloaded copies are in `dl/` with the same names. Formula inputs not published as separate files (American Community Survey poverty, income and households; charter ADM; English learner counts; special education category counts; square miles; local effort) are columns in the A2 and A4 workbooks.

**Fact:** a-adm-2024-25: ADM and weighted ADM by district, 2024-25, plus charter ADM by district and by school. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/financial-data-elements/average-daily-membership/finances%20adm-wadm%202024-25.xlsx

> R1: AUN | School District | County | 2024-25 Average Daily Membership (ADM) | 2024-25 Weighted Average Daily Membership (WADM) | 2024-25 Adjusted ADM | 2024-25 Nonresident ADM for PDE-363 | 2024-25 total ADM for PDE-363 | ADM Pre-Kindergarten HT | ADM Pre-Kindergarten FT | ADM Kindergarten HT4 | ADM Kindergarten FT4 | ADM Kindergarten HT5 | ADM Kindergarten FT5 | ADM Elementary | ADM Secondary | WADM Pre-Kindergarten HT | WADM Pre-Kindergarten FT | WADM Kindergarten HT4 | WADM Kindergarten FT4 | WADM Kindergarten HT5 | WADM Kindergarten FT5 | WADM Elementary | WADM Secondary | Adjustment Factor | 2024-25 Special Education ADM for PDE-363

> R1: AUN | School District | County | 2024-25 Average Daily Membership (ADM) in Charter Schools

> R1: AUN | Charter School | 2024-25 Average Daily Membership (ADM)

**Fact:** a-adm-2024-25: example district rows (first sheet with them)

> R86: 114067002 | Reading SD | Berks | 17746.871 | 20693.722 | 17666.889 | 22.574 | 17769.445 | 0 | 0 | 159.964 | 0 | 0 | 1280.522 | 7898.515 | 8407.87 | 0 | 0 | 79.982 | 0 | 0 | 1280.522 | 7898.515 | 11434.703 | 1 | 4936.044

> R142: 121136603 | Panther Valley SD | Carbon | 2176.831 | 2551.693 | 2176.631 | 7.125 | 2183.956 | 0 | 0 | 0 | 0 | 0.4 | 143.551 | 991.039 | 1041.841 | 0 | 0 | 0 | 0 | 0.2 | 143.551 | 991.039 | 1416.903 | 1 | 622.081

> R217: 125239652 | William Penn SD | Delaware | 5591.917 | 6546.159 | 5591.061 | 34.434 | 5626.351 | 0 | 0 | 0 | 0 | 1.712 | 392.168 | 2544.986 | 2653.051 | 0 | 0 | 0 | 0 | 0.856 | 392.168 | 2544.986 | 3608.149 | 1 | 1105.798

> R365: 123464502 | Lower Merion SD | Montgomery | 8639.139 | 10192.018 | 8639.139 | 8.152 | 8647.291 | 0 | 0 | 0 | 0 | 0 | 486.886 | 3838.698 | 4313.555 | 0 | 0 | 0 | 0 | 0 | 486.886 | 3838.698 | 5866.434 | 1 | 1891.933

> R400: 126515001 | Philadelphia City SD | Philadelphia | 197315.448 | 230323.313 | 197315.448 | 43.806 | 197359.254 | 0 | 1670.536 | 0 | 70.859 | 0 | 13821.487 | 90064.051 | 91688.515 | 0 | 1670.536 | 0 | 70.859 | 0 | 13821.487 | 90064.051 | 124696.38 | 1 | 45227.749

**Fact:** a-adm-2015-16: ADM and weighted ADM by district, 2015-16. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/financial-data-elements/average-daily-membership/finances%20adm-wadm%202015-16.xlsx

> R1: AUN | School District | County | 2015-16 Average Daily Membership | 2015-16 Weighted Average Daily Membership | 2015-16 Adjusted ADM | ADM Pre-Kindergarten HT | ADM Pre-Kindergarten FT | ADM Kindergarten HT4 | ADM Kindergarten FT4 | ADM Kindergarten HT5 | ADM Kindergarten FT5 | ADM Elementary | ADM Secondary | WADM Pre-Kindergarten HT | WADM Pre-Kindergarten FT | WADM Kindergarten HT4 | WADM Kindergarten FT4 | WADM Kindergarten HT5 | WADM Kindergarten FT5 | WADM Elementary | WADM Secondary | Adjustment Factor

**Fact:** a-adm-2015-16: example district rows (first sheet with them)

> R86: 114067002 | Reading SD | Berks | 18348.321 | 20887.231 | 18129.099 | 0 | 0 | 438.444 | 0.696 | 0 | 1440.012 | 8807.689 | 7661.48 | 0 | 0 | 219.222 | 0.696 | 0 | 1440.012 | 8807.689 | 10419.612 | 1

> R142: 121136603 | Panther Valley SD | Carbon | 1789.153 | 2032.027 | 1742.32 | 0 | 0 | 0 | 0 | 93.666 | 19.904 | 870.841 | 804.742 | 0 | 0 | 0 | 0 | 46.833 | 19.904 | 870.841 | 1094.449 | 1

> R217: 125239652 | William Penn SD | Delaware | 5635.777 | 6509.764 | 5635.777 | 0 | 0 | 0 | 0 | 0 | 442.891 | 2765.144 | 2427.742 | 0 | 0 | 0 | 0 | 0 | 442.891 | 2765.144 | 3301.729 | 1

> R365: 123464502 | Lower Merion SD | Montgomery | 8412.186 | 9610.072 | 8193.957 | 0 | 0 | 0 | 0 | 436.457 | 33.094 | 4008.98 | 3933.655 | 0 | 0 | 0 | 0 | 218.228 | 33.094 | 4008.98 | 5349.77 | 0.99884

> R400: 126515001 | Philadelphia City SD | Philadelphia | 204059.939 | 235364.573 | 204057.762 | 0 | 1598.633 | 0 | 77.363 | 4.354 | 16314.809 | 99101.414 | 86963.366 | 0 | 1598.633 | 0 | 77.363 | 2.177 | 16314.809 | 99101.414 | 118270.177 | 0.99983

**Fact:** a-aid-2026-27: Aid ratios for 2026-27 (2024 market value and income, 2024-25 weighted ADM). URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/financial-data-elements/aid-ratios/finances%20aidratio%202026-2027.xlsx

> R1: Fiscal Year | AUN | School District | County | 2024 Market Value | 2024 Personal Income | 2024-25 WADM | MV per WADM | 2026-27 Market Value Aid Ratio Aug 2025 | PI per WADM | Personal Income Aid Ratio | 2026-27 Market Value / Personal Income Aid Ratio August 2026

> R1: Fiscal Year | AUN | LEA Name | 2024 Market Value | 2024 Personal Income | 2024-25 WADM | MV per WADM | 2026-27 Market Value Aid Ratio Aug 2026 | PI per WADM | Personal Income Aid Ratio | 2026-27 Market Value / Personal Income Aid Ratio August 2026 | IU AUN | Filter

> R1: Fiscal Year | AUN | LEA Name | 2024 Market Value | 2024 Personal Income | 2024-25 WADM | MV per WADM | 2026-27 Market Value Aid Ratio Aug 2026 | PI per WADM | Personal Income Aid Ratio | 2026-27 Market Value / Personal Income Aid Ratio August 2026 | CTC AUN | Filter

> R1: Fiscal Year | AUN | LEA Name | 2024 Market Value | 2024 Personal Income | 2024-25 WADM | MV per WADM | 2026-27 Market Value Aid Ratio Aug 2026 | PI per WADM | Personal Income Aid Ratio | 2026-27 Market Value / Personal Income Aid Ratio August 2026 | CS AUN | Filter

**Fact:** a-aid-2026-27: example district rows (first sheet with them)

> R234: 2026-2027 | 123464502 | Lower Merion SD | Montgomery | 16702623682 | 11229462937 | 10192.018 | 1638794 | 0.1 | 1101789 | 0.1 | 0.15

> R320: 2026-2027 | 121136603 | Panther Valley SD | Carbon | 408683243 | 253431252 | 2551.693 | 160161 | 0.8659 | 99318 | 0.8158 | 0.8458

> R336: 2026-2027 | 126515001 | Philadelphia City SD | Philadelphia * | 69624211435 | 46091538762 | 230323.313 | 302289 | 0.7469 | 200116 | 0.6289 | 0.6996

> R356: 2026-2027 | 114067002 | Reading SD | Berks | 2384228585 | 1497033958 | 20693.722 | 115215 | 0.9036 | 72342 | 0.8659 | 0.8884

> R485: 2026-2027 | 125239652 | William Penn SD | Delaware | 2135103867 | 1028209694 | 6546.159 | 326161 | 0.7269 | 157070 | 0.7087 | 0.7195

**Fact:** a-aid-2025-26: Aid ratios for 2025-26. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/financial-data-elements/aid-ratios/finances%20aidratio%202025-2026.xlsx

> R1: Fiscal Year | AUN | School District | County | 2023 Market Value | 2023 Personal Income | 2023-24 WADM | MV per WADM | 2025-26 Market Value Aid Ratio Aug 2025 | PI per WADM | Personal Income Aid Ratio | 2025-26 Market Value / Personal Income Aid Ratio Sep 2025

> R1: Fiscal Year | AUN | LEA Name | 2023 Market Value | 2023 Personal Income | 2023-24 WADM | MV per WADM | 2025-26 Market Value Aid Ratio Aug 2025 | PI per WADM | Personal Income Aid Ratio | 2025-26 Market Value / Personal Income Aid Ratio Aug 2025 | IU AUN | Filter

> R1: Fiscal Year | AUN | LEA Name | 2023 Market Value | 2023 Personal Income | 2023-24 WADM | MV per WADM | 2025-26 Market Value Aid Ratio Aug 2025 | PI per WADM | Personal Income Aid Ratio | 2025-26 Market Value / Personal Income Aid Ratio Aug 2025 | CTC AUN | Filter

> R1: Fiscal Year | AUN | LEA Name | 2023 Market Value | 2023 Personal Income | 2023-24 WADM | MV per WADM | 2025-26 Market Value Aid Ratio Aug 2025 | PI per WADM | Personal Income Aid Ratio | 2025-26 Market Value / Personal Income Aid Ratio Aug 2025 | CS AUN | Filter

**Fact:** a-pi-2023: Personal income, tax year 2023. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/financial-data-elements/personal-income/personal%20income%202023.xlsx

> R1: AUN | School District | County | Records | Compensation | Net Profits | Dividends & Interest | Miscellaneous Income | Out-of-State Tax Records | Out-of-State Tax Credit | Out-of-State Income (calculated) | Total Personal Income | Adjusted Personal Income June 2025

**Fact:** a-selected-2022-23: Selected data 2022-23: aid ratio, ADM, equalized mills, population density, expense per pupil. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/financial-data-elements/selected-data/selected%20data%202022-2023.xlsx

> R1: AUN | School District | County | 2024-25 MV/PI Aid Ratio | Rank | 2022-23 WADM | 2022-23 ADM | Rank | 2022-23 Eq Mills | Rank | 2020 Pop per Sq Mile | Rank | 2022-23 AIE per WADM | Rank | 2022-23 Total Exp per ADM | Rank

**Fact:** a-selected-2022-23: example district rows (first sheet with them)

> R86: 114067002 | Reading SD | Berks | 0.8806 | 2 | 21087.24 | 18108.647 | 4 | 23.1 | 86 | 9434.8 | 3 | 8358.95 | 471 | 19496.58 | 360

> R142: 121136603 | Panther Valley SD | Carbon | 0.8387 | 10 | 2447.015 | 2100.226 | 240 | 31.6 | 6 | 378.9 | 229 | 8500.66 | 465 | 15542.9 | 495

> R217: 125239652 | William Penn SD | Delaware | 0.716 | 70 | 6521.124 | 5592.089 | 59 | 27.6 | 23 | 9253.8 | 4 | 11667.12 | 180 | 21655.71 | 215

> R365: 123464502 | Lower Merion SD | Montgomery | 0.15 | 484 | 10001.094 | 8582.996 | 26 | 16.2 | 311 | 2799.8 | 55 | 21265.47 | 3 | 35778.66 | 3

> R400: 126515001 | Philadelphia City SD | Philadelphia | 0.7051 | 87 | 228193.334 | 195880.746 | 1 | 14.2 | 399 | 11239.1 | 1 | 10033.51 | 328 | 21644.78 | 216

**Fact:** a-retax-2026-27: Real estate mills, 2026-27. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/financial-data-elements/real-estate-tax-rates/finances%20retaxrates%202026-2027.xlsx

> R1: AUN | School District | Tax County | Municipality / Other Info | FY 2026-27 CY 2027 Real Estate Mills | FY 2026-27 Additional Community College Mills

**Fact:** a-retax-2026-27: example district rows (first sheet with them)

> R289: 123464502 | Lower Merion SD | Montgomery | | 36.5017

> R385: 121136603 | Panther Valley SD | Carbon | | 67.83

> R386: 121136603 | Panther Valley SD | Schuylkill | | 12.71

> R405: 126515001 | Philadelphia City SD | Philadelphia | | 7.839

> R429: 114067002 | Reading SD | Berks | | 18.29

> R587: 125239652 | William Penn SD | Delaware | | 34.29

**Fact:** a-aie: Actual instruction expense, 2008-09 to 2023-24. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/summary-of-afr-data/afr-data-detailed/finances%20aie%200809-2324.xlsx

> R1: AUN | School District | County | 2023-24 | 2022-23 | 2021-22 | 2020-21 | 2019-20 | 2018-19 | 2017-18 | 2016-17 | 2015-16 | 2014-15 | 2013-14 | 2012-13 | 2011-12 | 2010-11 | 2009-10 | 2008-09

**Fact:** a-afr-exp-2024-25: AFR expenditures 2024-25 (includes current expenditures). URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/summary-of-afr-data/afr-data-summary-level/finances%20afr%20expenditures%202024-2025.xlsx

> R1: Ctg | AUN | LEA Name | County | Instruction 1000 | Support Services 2000 | Operation of Non-Instructional Services 3000 | Current Expenditures | Facilities Acquisition, Construction and Improvement Services 4000 | Other Expenditures and Financing Uses 5000 | Total Expenditures | Actual Instruction Expense | Regular Programs - Elem/Sec 1100 | Special Programs - Elem/Sec 1200 | Vocational Education 1300 | Other Instructional Programs - E/S 1400 | Nonpublic School Programs 1500 | Adult Education Programs 1600 | Higher Education Programs for Secondary Students 1700 | Pre-Kindergarten 1800 | Support Services -Students 2100 | Support Services - Instructional Staff 2200 | Support Services - Administration 2300 | Support Services - Pupil Health 2400 | Support Services - Business 2500 | Operation & Maintenance of Plant Services 2600 | Student Transportation Services 2700 | Support Services - Central 2800 | Other Support Services 2900

> R1: AUN | LEA Name | County | 2024-25 Average Daily Membership | 2024-25 Weighted Average Daily Membership | Instruction per ADM | Support Services per ADM | Non-Instructional per ADM | Current Exp per ADM | Facilites, Acquistion & Construction per ADM | Other Financing Uses per ADM | Total Exp per ADM

**Fact:** a-afr-exp-2024-25: example district rows (first sheet with them)

> R86: 1 | 114067002 | Reading SD | Berks

> R142: 1 | 121136603 | Panther Valley SD | Carbon | 26487678.32 | 9484660.89 | 577020.43 | 36549359.64 | | 2377483.36 | 38926843 | | 14187603.57 | 9417181.4 | 690270.48 | 1497901.81 | | 68254.06 | 14347 | 612120 | 1145503.2 | 777210.74 | 1666209.41 | 406976.76 | 570678.27 | 3235197.5 | 1631689.36 | | 51195.65

> R217: 1 | 125239652 | William Penn SD | Delaware | | | | 0

> R365: 1 | 123464502 | Lower Merion SD | Montgomery | 187881236.49 | 101237504.71 | 6580097.16 | 295698838.36 | | 33266539.02 | 328965377.38 | | 124297209.87 | 61685969.46 | 876251.07 | 1021154.11 | 651.98 | | | | 11756407.37 | 8728457.46 | 18772205.56 | 4536660.35 | 1511735.81 | 23879473.19 | 21574184.44 | 9689120.49 | 789260.04

> R400: 1 | 126515001 | Philadelphia City SD | Philadelphia | 3371634336.64 | 1156000589.76 | 22153093.03 | 4549788019.43 | 137167298.77 | 365180523.14 | 5052135841.34 | | 2074257953.16 | 1021409162.4 | 31824429.89 | 90434852.55 | 19797308.76 | | | 133910629.88 | 137014211.61 | 137974683.23 | 193824213.92 | 38094062.17 | 31861952.55 | 350937195.58 | 203499652.42 | 62672604.35 | 122013.93

**Fact:** a-afr-rev-2024-25: AFR revenues 2024-25; taxes collected and equalized mills. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/summary-of-afr-data/afr-data-summary-level/finances%20afr%20revenues%202024-2025.xlsx

> R1: Cat | AUN | LEA Name | County | Total Revenue | Local Taxes (6111-6400) | Local Other (6500-6999) | Total Local Revenue 6000 | Local % of Total Revenue | Total State Revenue 7000 | State % of Total Revenue | Revenue from Federal Sources 8000 | Federal % of Total Revenue | Total Other Revenue 9000 | Other % of Total Revenue

> R1: AUN | LEA Name | County | 2024-25 Average Daily Membership | Total Revenue per ADM | Total Rank | Local Revenue per ADM | Total Rank | State Revenue per ADM | Total Rank | Federal Revenue per ADM | Total Rank | Other Revenue per ADM | Total Rank

> R1: AUN | School District | County | Total Taxes Collected | Current and Interim Real Estate Taxes Collected | Public Utility Realty Taxes Collected | Payment in Lieu of Taxes Collected | §679 Per Capita Taxes Collected | Act 1, Act 511 and First Class SD Taxes Collected | Delinquent Taxes Collected | 2024 STEB Market Value

**Fact:** a-afr-rev-2024-25: example district rows (first sheet with them)

> R86: 1 | 114067002 | Reading SD | Berks

> R142: 1 | 121136603 | Panther Valley SD | Carbon | 43784949.47 | 12755255.23 | 2858695.24 | 15613950.47 | 0.3566 | 26399378.25 | 0.6029 | 1757570.75 | 0.0401 | 14050 | 0.0003

> R217: 1 | 125239652 | William Penn SD | Delaware

> R365: 1 | 123464502 | Lower Merion SD | Montgomery | 326149117.47 | 264157377.94 | 9520596.17 | 273677974.11 | 0.8391 | 50086260.75 | 0.1536 | 2384882.61 | 0.0073 | | 0

> R400: 1 | 126515001 | Philadelphia City SD | Philadelphia | 5150630672.05 | 1702292213 | 372373409 | 2074665622 | 0.4028 | 2431106707.05 | 0.472 | 639516339 | 0.1242 | 5342004 | 0.001

**Fact:** a-el-counts-2025-26: English learner counts, 2025-26. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/data-and-reporting/english-learners/2025-2026%20el%20student%20counts%20by%20lea%20and%20school.xlsx

> R6: AUN | LEA Name | EL Students

> R6: AUN | LEA Name | Home Language | EL Students

> R6: Home Language | PKA | PKP | PKF | K4A | K4P | K4F | K5A | K5P | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | EL Students

> R1: EL Students by Race/Ethnicity

> R6: AUN | LEA Name | School Number | School Name | EL Students

> R6: LEA Name | AUN | School Number | School Name | PKA | PKP | PKF | K4A | K4P | K4F | K5A | K5P | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

**Fact:** a-enroll-2025-26: October 1 enrollment 2025-26, including charter enrollment by resident district. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/data-and-reporting/enrollment/public-school/enrollment%20public%20schools%202025-2026.xlsx

> R1: CONTACT:

> R5: AUN | LEA Name | LEA Type | County | PKA | PKP | PKF | K4A | K4P | K4F | K5A | K5P | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

> R5: AUN | LEA Name | LEA Type | County | School Number | School Name | PKA | PKP | PKF | K4A | K4P | K4F | K5A | K5P | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

> R5: AUN | LEA Name | LEA Type | County | School Number | School Name | Student Gender Code | PKA | PKP | PKF | K4A | K4P | K4F | K5A | K5P | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

> R5: AUN | LEA Name | LEA Type | County | Race | PKA | PKP | PKF | K4A | K4P | K4F | K5A | K5P | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

> R5: Charter School AUN | Charter School Name | LEA Type | Charter School County | Resident District AUN | Resident District Name | Resident District County | Resident District IU | PKA | PKP | PKF | K4A | K4P | K4F | K5A | K5P | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

> R3: County Code | County | PKH | PKF | K4H | K4F | K5H | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

> R3: County Code | County | Gender | PKH | PKF | K4H | K4F | K5H | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

**Fact:** a-etran-2023-24: Transportation data and payments, 2023-24. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/pupil-transportation/sy%202023-24%20etran%20data.xlsx

> R1: SchoolYear | InstCtgyCode | AUNumber | InstName | CountyName | E2700F100 | E2700F220 | E2700F300 | E2700F400 | E2700F522 | E2700F524 | E2700F530 | E2700F540 | E2700F550 | E2700F580 | E2700F590 | E2700F600 | E2700F800 | E2700T000 | E2700T220 | E2700T230 | E2700T511 | E2700T512 | E2700T513 | E2700T514 | E2700T515 | E2700T516 | E2700T519 | E2700T700 | REV6961 | TRAN_1_1_1 | TRAN_1_2_1 | TRAN_1_4_1 | MarketValueAmount | MarketValueAidRatio | SSFraction | TotalExpendituresToFromSchool | ProratedStateSSReimbursement | ProratedStateRetirementReimbursement | DepreciationOffset | TotalFederal | TotalDeductions | NetDistExpenditure_AFROnly | TotalExpenditure | NetDistExpenditure_PreAdjustment | MileAdjustmentFrac | NetDistExpenditure_MileageAdjustment | MaxAllowableCost

> R1: SchoolYear | InstCtgyCode | AUNumber | InstName | CountyName | NotificationType | NotificationNumber | ContractorName | Amount Paid Contractor

> R1: SchoolYear | InstCtgyCode | AUNumber | InstName | CountyName | TotalAmountPaidContractor_FB | TotalAmountPaidContractor_CON | TotalofAdjustedAllowances_DOB | TotalAdjustedAllowXCostIndex_DOB | TotalVehCostDeduction_DOB | TotalFinalFormulaAllowance_DOB | TotalDepreciationPaid_DOB | TotalVehAllowance_DOB | TotalMileageAllowance_DOB | TotalUPCMAllowance_DOB | TotalExcessHrsAllowance_DOB | TotalOfAllowances_DOB | TotalAdjustedVehAllowance_DOB | TotalAdjustedMileageAllowance_DOB | TotalAdjustedUPCMAllowance_DOB | TotalAdjustedExcessHrsAllowance_DOB | TotalApprovedAnnualMiles_DOB | TotalUPCM_Miles_DOB | TotalAnnualMiles_DOB | TotalApprovedAnnualExcessHrs_DOB | ApprovedAnnualMilesRatio_DOB | TotalOfAllowances_CON | TotalAllowXCostIndex_CON | TotalVehCostDeduction_CON | TotalFinalFormulaAllowance_CON | MaxAllowableCost_CON | TotalDepreciationPaid_CON | TotalVehAllowance_CON | TotalMileageAllowance_CON | TotalUPCMAllowance_CON | TotalExcessHrsAllowance_CON | TotalApprovedAnnualMiles_CON | TotalUPCM_Miles_CON | TotalAnnualMiles_CON | TotalAppAnnExcessHrs_CON

> R1: SchoolYear | InstCtgyCode | AUNumber | InstName | CountyName | VIN | DepreciationAmount

> R1: SchoolYear | InstCtgyDesc | SubmittingAUN | InstName | CountyName | AUNReceivingService | AUNReceivingService_InstName | PercentContracted | PercentLEAOwned | PercentFareBased | ContractedAmount_PDE_Advance | LEAOwnedAmount_PDE_Advance | FareBasedAmount_PDE_Advance | ContractedAmount_Approved | LEAOwnedAmount_Approved | FareBasedAmount_Approved | AidRatioStateShare | DepreciationStateShare | SD_DeductionFromPDE2548

> R1: SchoolYear | InstCtgyDesc | AUNumber | InstName | CountyName | TotalPercentContracted | TotalPercentLEAOwned | TotalPercentFareBased | TotalContractedAmount_PDE_Advance | TotalLEAOwnedAmount_PDE_Advance | TotalFareBasedAmount_PDE_Advance | TotalContractedAmount_Approved | TotalLEAOwnedAmount_Approved | TotalFareBasedAmount_Approved | TotalStateShare | TotalDepreciationStateShare | TotalSD_DeductionFromPDE2548

> R1: SchoolYear | InstCtgyCode | AUNumber | InstName | CountyName | NotificationType | NotificationNumber | ContractorName | SupplementCode | ApprovedAnnualMiles | UtilizedPassengerCapacityMiles | TotalAnnualMiles | ApprovedAnnualExcessHours | VehicleAllowance | MileageAllowance | UPCMAllowance | ExcessHrsAllowance | TotalOfAllowances | AdjustedVehicleAllowance | AdjustedMileageAllowance | AdjustedUPCMAllowance | AdjustedExcessHrsAllowance | AdjustedTotalOfAllowances | VehicleCostDeduction | DepreciationAmtPaid | AdjustedAllowancesXCostIndex | FinalFormulaAllowance | Amount Paid Contractor | MaxAllowableCost

> R1: SchoolYear | InstCtgyCode | AUNumber | InstName | CountyName | PaymentType | PaymentAmount | PaymentMonth | PaymentYear

**Fact:** a-charter-selexp-2026-27: Charter tuition rates per district, 2026-27. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/instruction/charter-schools/charter-school-funding/csfunding%20selexp%202026-2027.xlsx

> R1: AUN | School District | County | 2026-27 Nonspecial Education Expenditure per ADM For all brick and mortar CSs | 2026-27 Nonspecial Education Expenditure per ADM For all Cyber CSs | 2026-27 Special Education Expenditure per ADM For all brick and mortar CSs | 2026-27 Special Education Expenditure per ADM For all cyber CSs | Month Posted | Note

**Fact:** a-charter-selexp-2026-27: example district rows (first sheet with them)

> R234: 123464502 | Lower Merion SD | Montgomery | 25242.83 | 23135.77 | 71199.62 | 43726.61 | November 2026

> R320: 121136603 | Panther Valley SD | Carbon | 12002.97 | 10174.22 | 48734.77 | 19229.28 | November 2026

> R336: 126515001 | Philadelphia City SD | Philadelphia | 16515.08 | 15416.52 | 49768.95 | 29137.22 | September 2026

> R356: 114067002 | Reading SD | Berks | 17573.28 | 16333.85 | 51618.08 | 30870.98 | October 2026

> R485: 125239652 | William Penn SD | Delaware | 14961.86 | 15027.93 | 53491.4 | 28402.79 | November 2026

**Fact:** a-sctes-2025-26: Secondary CTE subsidy, 2025-26 final. URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/historical-files-and-reports/secondary-career-and-tech-ed/finances%20sctes%202025-26.xlsx

> R1: Range Equalized Mills | High Equalized Mills | Low Equalized Mills | State Median Estimated AIE per WADM | 2025-26 Final SCTES May 2026

> R1: SD AUN | School District | County | 2025-26 Final SCTES May 2026 | 2023-24 AIE per WADM | BER | 2023-24 Equalized Mills | 2024-25 MV/PI Aid Ratio to Use | 2023-24 Vocational ADM | 2023-24 ADM x muiltiplier

> R1: CTC AUN | CTC Name | CTC County | SD AUN | School District | County | 2025-26 Final SCTES May 2026 | 2023-24 AIE per WADM | BER | 2023-24 Equalized Mills | 2024-25 MV/PI Aid Ratio to Use | 2023-24 Vocational ADM | 2023-24 ADM x muiltiplier

> R1: CS AUN | CS Name | CS County | SD AUN | School District | County | 2025-26 Final SCTES May 2026 | 2023-24 AIE per WADM | BER | 2023-24 Equalized Mills | 2024-25 MV/PI Aid Ratio to Use | 2023-24 Vocational ADM | 2023-24 ADM x muiltiplier

### A35. 2024-25 Report on Expenditures Relating to Exceptional Pennsylvania Students (Act 16)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: February 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/instruction/special-education/act-16/act%2016%202024-25%20report.pdf
- Accessed: 2026-12-27
- Pinpoint: Executive summary
- File: a-act16-report-2024-25.txt, a-act16.txt

Statewide counts only. No district-level Act 16 cost file was found; district counts by category are columns in A4.

**Fact:** Categories and dollar ranges

> Section 1372 of the Public School Code requires the Pennsylvania Department of Education (PDE) to annually compile information listing the number of students with disabilities for which expenditures are under $5,394.78 (Category 1A); between $5,394.79 - $29,458.89 (Category 1B); between $29,458.90 - $58,917.77 (Category 2); between $58,917.78 - $88,376.71 (Category 3A); and over $$88,376.72 (Category 3B) for the prior school year.

**Fact:** Counts, 2023-24 and 2024-25

> Category Cost Range FY 2023-24 # of Students FY 2024-25 # of Students Increase/ Decrease 1A $1.00 - $5,394.78 94,893 91,615 3,278 1B $5,394.79 - $29,458.89 252,701 261,198 8,497 2 $29,458.90 - $58,917.77 26,777 30,288 3,511 3A $58,917.78 - $88,376.71 6,571 9,321 2,750 3B Over $88,376.72 4,760 6,248 1,488

**Fact:** PDE Act 16 web page ranges (page address: https://www.pa.gov/agencies/education/programs-and-services/instruction/elementary-and-secondary-education/special-education/funding-and-fiscal-guidelines/act-16-reporting-of-expenditures-relating-to-exceptional-students)

> $1.00 - $5,802.63

> $5,802.64 - $31,685.98

> $63,371.96 - $9,5057.99

Conflict: the PDE web page lists ranges starting at $1.00 - $5,802.63, while the February 2026 report for 2024-25 uses $1.00 - $5,394.78. The page's year label was not matched to the report; quote the report for 2024-25. The page also prints "$9,5057.99" (a typo in the source).

### A36. Charter school tuition rates, 2026-27, based on PDE-363 forms

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: December 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/instruction/charter-schools/charter-school-funding/csfunding%20selexp%202026-2027.xlsx
- Accessed: 2026-12-27
- Pinpoint: District rows
- File: a-charter-selexp-2026-27.txt

**Fact:** Rates for the example districts

> R1: AUN | School District | County | 2026-27 Nonspecial Education Expenditure per ADM For all brick and mortar CSs | 2026-27 Nonspecial Education Expenditure per ADM For all Cyber CSs | 2026-27 Special Education Expenditure per ADM For all brick and mortar CSs | 2026-27 Special Education Expenditure per ADM For all cyber CSs | Month Posted | Note

> R234: 123464502 | Lower Merion SD | Montgomery | 25242.83 | 23135.77 | 71199.62 | 43726.61 | November 2026

> R320: 121136603 | Panther Valley SD | Carbon | 12002.97 | 10174.22 | 48734.77 | 19229.28 | November 2026

> R336: 126515001 | Philadelphia City SD | Philadelphia | 16515.08 | 15416.52 | 49768.95 | 29137.22 | September 2026

> R356: 114067002 | Reading SD | Berks | 17573.28 | 16333.85 | 51618.08 | 30870.98 | October 2026

> R485: 125239652 | William Penn SD | Delaware | 14961.86 | 15027.93 | 53491.4 | 28402.79 | November 2026

### A37. Rural Urban Definitions

- Type: agency document (legislative research agency)
- Issuing body: Center for Rural Pennsylvania
- Date: undated; 2020 Census
- URL: https://www.rural.pa.gov/data/rural-urban-definitions
- Accessed: 2026-12-27
- Pinpoint: Definition paragraphs
- File: a-crp-definitions.txt

**Fact:** Rural school district definition

> A county or school district is rural when the number of people per square mile within the county or school district is fewer than 291. Counties and school districts that have 291 people or more per square mile are considered urban.

> At the school district level, 238 of the state's 500 public school districts are rural.

### A38. Ten rural districts with the largest percentage drop in ADM, 2012-13 to 2024-25 (researcher calculation)

- Type: agency document (calculation from A9, A2 and A34 data)
- Issuing body: Pennsylvania Department of Education (PDE); calculation by the researcher
- Date: 2026-12-27
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances (files in A9, A2, A34)
- Accessed: 2026-12-27
- Pinpoint: Sparsity-Size Ratio sheets; selected data; BEF sheet
- File: a-bef-2016-17.txt, a-pde-2026-27-bef.txt, a-selected-2022-23.txt

Method (calculation, not stated by any source): rural means 2020 population per square mile under 291 (A37's threshold, applied to the density column of the 2022-23 selected data file); 241 districts qualify here, against 238 stated by the Center, whose densities may be computed differently. The span is 2012-13 adjusted ADM (the earliest year in the files opened, from the 2016-17 BEF workbook) to 2024-25 adjusted ADM (2026-27 BEF workbook). Values are as published in each file and were not restated.

| District | County | 2020 density | ADM 2012-13 | ADM 2024-25 | Change (calc.) | 2026-27 estimated BEF |
|---|---|---|---|---|---|---|
| Shade-Central City SD | Somerset | 49.8 | 528.959 | 317.514 | -40.0% | 4289341 |
| Jamestown Area SD | Mercer | 63.3 | 557.458 | 344.512 | -38.2% | 3557770 |
| Forest Area SD | Forest | 14.9 | 565.987 | 359.94 | -36.4% | 3790360 |
| Turkeyfoot Valley Area SD | Somerset | 25.4 | 408.73 | 274.655 | -32.8% | 2592409 |
| Lakeview SD | Mercer | 56.2 | 1244.694 | 843.654 | -32.2% | 7238810 |
| West Middlesex Area SD | Mercer | 131.5 | 1017.514 | 714.753 | -29.8% | 5820723 |
| Northern Cambria SD | Cambria | 119.6 | 1193.918 | 849.624 | -28.8% | 10198926 |
| Austin Area SD | Potter | 5 | 177.515 | 127.458 | -28.2% | 1798736 |
| Central Greene SD | Greene | 88.3 | 1979.524 | 1432.183 | -27.7% | 10403415 |
| Wilmington Area SD | Lawrence | 110 | 1370.169 | 992.444 | -27.6% | 6528794 |

**Fact:** Column headings: 2016-17 BEF sparsity sheet, 2026-27 BEF sparsity sheet, BEF allocation sheet

> R1: AUN | School District | County | 2010 Total Square Miles | 3-yr avg ADM | 2014-15 adj ADM | 2013-14 adj ADM | 2012-13 adj ADM | Sparsity Ratio | Size Ratio | 2016-17 Sparsity/ Size Ratio for BEF

> R1: AUN | School District | County | 2020 Total Square Miles | 3-yr avg ADM | 2024-25 adj ADM | 2023-24 adj ADM | 2022-23 adj ADM | Sparsity Ratio (step 1) | Sparsity Ratio (step 2) | Sparsity Ratio (step 3) | Sparsity Ratio (step 4) | Size Ratio (step 1) | Size Ratio (step 2) | Size Ratio (step 3) | 2026-27 Sparsity/ Size Ratio for BEF

> R1: AUN | School District | County | 2026-27 Estimated BEF July 2026 | 2026-27 Base BEF | 2026-27 Supp BEF (c.2)(1) | 2026-27 Estimated Student-Weighted Distribution | 2025-26 final BEF Apr 2026 | Dollar Change | Percent Change

**Fact:** Shade-Central City SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R428: 108567204 | Shade-Central City SD | Somerset | 69.3 | 507.129 | 492.603 | 499.825 | 528.959 | 0.9037 | 0.9264 | 0.9173

> R428: 108567204 | Shade-Central City SD | Somerset | 69.3 | 330.233 | 317.514 | 335.395 | 337.789 | 4.7652 | 0.1291 | 0.0645 | 0.9355 | 0.0987 | 0.0493 | 0.9507 | 0.9446

> R428: 108567204 | Shade-Central City SD | Somerset | 4289341 | 4224815.12 | 0 | 64525.5 | 4279824.42 | 9517 | 0.0022

> R427: 108567204 | Shade-Central City SD | Somerset | 0.6411 | 152 | 398.9 | 337.789 | 494 | 16.6 | 295 | 49.8 | 449 | 14528.93 | 44 | 26842.26 | 40

**Fact:** Jamestown Area SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R347: 104433604 | Jamestown Area SD | Mercer | 61.61 | 540.439 | 522.05 | 541.809 | 557.458 | 0.8845 | 0.9215 | 0.9067

> R347: 104433604 | Jamestown Area SD | Mercer | 61.609 | 366.931 | 344.512 | 366.439 | 389.841 | 5.9558 | 0.1614 | 0.0807 | 0.9193 | 0.1097 | 0.0548 | 0.9452 | 0.9348

> R347: 104433604 | Jamestown Area SD | Mercer | 3557770 | 3492022.29 | 0 | 65747.54 | 3560720.87 | -2951 | -0.0008

> R347: 104433604 | Jamestown Area SD | Mercer | 0.541 | 288 | 467.602 | 389.841 | 490 | 13.8 | 412 | 63.3 | 411 | 12316.62 | 130 | 26016.97 | 56

**Fact:** Forest Area SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R240: 106272003 | Forest Area SD | Forest | 503.781 | 539.611 | 501.574 | 551.272 | 565.987 | 0.9859 | 0.9216 | 0.9473

> R240: 106272003 | Forest Area SD | Forest | 503.775 | 375.078 | 359.94 | 374.996 | 390.298 | 0.7445 | 0.0201 | 0.01 | 0.99 | 0.1121 | 0.056 | 0.944 | 0.9624

> R240: 106272003 | Forest Area SD | Forest | 3790360 | 3671321.46 | 0 | 119038.6 | 3813249.09 | -22889 | -0.006

> R240: 106272003 | Forest Area SD | Forest | 0.2938 | 450 | 462.228 | 390.298 | 489 | 13.4 | 425 | 14.9 | 496 | 17719.77 | 6 | 37198.45 | 2

**Fact:** Turkeyfoot Valley Area SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R431: 108568404 | Turkeyfoot Valley Area SD | Somerset | 102.58 | 400.983 | 387.192 | 407.026 | 408.73 | 0.9486 | 0.9418 | 0.9445

> R431: 108568404 | Turkeyfoot Valley Area SD | Somerset | 102.914 | 278.044 | 274.655 | 274.051 | 285.427 | 2.7017 | 0.0732 | 0.0366 | 0.9634 | 0.0831 | 0.0415 | 0.9585 | 0.9604

> R431: 108568404 | Turkeyfoot Valley Area SD | Somerset | 2592409 | 2532912.96 | 0 | 59495.64 | 2584751.61 | 7657 | 0.003

> R430: 108568404 | Turkeyfoot Valley Area SD | Somerset | 0.5318 | 301 | 333.732 | 286.205 | 496 | 9.1 | 497 | 25.4 | 491 | 10999.51 | 231 | 22580.3 | 165

**Fact:** Lakeview SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R348: 104433903 | Lakeview SD | Mercer | 144.167 | 1207.154 | 1161.686 | 1215.081 | 1244.694 | 0.8898 | 0.8246 | 0.8506

> R348: 104433903 | Lakeview SD | Mercer | 144.168 | 861.326 | 843.654 | 858.589 | 881.734 | 5.9744 | 0.1619 | 0.0809 | 0.9191 | 0.2576 | 0.1288 | 0.8712 | 0.8903

> R348: 104433903 | Lakeview SD | Mercer | 7238810 | 7126768.74 | 0 | 112040.82 | 7220451.65 | 18358 | 0.0025

> R348: 104433903 | Lakeview SD | Mercer | 0.5389 | 292 | 1039.127 | 881.734 | 432 | 10.2 | 489 | 56.2 | 431 | 11864.75 | 161 | 24654.93 | 82

**Fact:** West Middlesex Area SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R353: 104437503 | West Middlesex Area SD | Mercer | 52.047 | 997.893 | 971.54 | 1004.625 | 1017.514 | 0.7476 | 0.855 | 0.812

> R353: 104437503 | West Middlesex Area SD | Mercer | 51.784 | 723.718 | 714.753 | 729.728 | 726.672 | 13.9757 | 0.3787 | 0.1893 | 0.8107 | 0.2164 | 0.1082 | 0.8918 | 0.8593

> R353: 104437503 | West Middlesex Area SD | Mercer | 5820723 | 5731523.79 | 0 | 89199.07 | 5803855.3 | 16868 | 0.0029

> R353: 104437503 | West Middlesex Area SD | Mercer | 0.5597 | 266 | 855.518 | 726.672 | 456 | 14.8 | 377 | 131.5 | 347 | 10821.56 | 250 | 24064.31 | 95

**Fact:** Northern Cambria SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R133: 108114503 | Northern Cambria SD | Cambria | 62.435 | 1155.206 | 1110.38 | 1161.32 | 1193.918 | 0.7564 | 0.8322 | 0.8018

> R133: 108114503 | Northern Cambria SD | Cambria | 62.696999999999996 | 866.818 | 849.624 | 863.496 | 887.333 | 13.8255 | 0.3746 | 0.1873 | 0.8127 | 0.2592 | 0.1296 | 0.8704 | 0.8473

> R133: 108114503 | Northern Cambria SD | Cambria | 10198926 | 9940085.31 | 0 | 258840.9 | 10173867.65 | 25058 | 0.0025

> R133: 108114503 | Northern Cambria SD | Cambria | 0.7342 | 54 | 1065.159 | 887.639 | 431 | 15.1 | 366 | 119.6 | 355 | 11287.68 | 206 | 25679.6 | 64

**Fact:** Austin Area SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R403: 109530304 | Austin Area SD | Potter | 226.054 | 178.541 | 169.847 | 188.262 | 177.515 | 0.9896 | 0.9741 | 0.9803

> R403: 109530304 | Austin Area SD | Potter | 226.064 | 135.018 | 127.458 | 132.723 | 144.872 | 0.5972 | 0.0161 | 0.008 | 0.992 | 0.0403 | 0.0201 | 0.9799 | 0.9847

> R403: 109530304 | Austin Area SD | Potter | 1798736 | 1748589.76 | 0 | 50145.77 | 1791206.88 | 7529 | 0.0042

> R402: 109530304 | Austin Area SD | Potter | 0.5276 | 308 | 172.914 | 144.872 | 499 | 16.6 | 295 | 5 | 500 | 17233.96 | 8 | 31199.17 | 10

**Fact:** Central Greene SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R250: 101301403 | Central Greene SD | Greene | 169.777 | 1931.769 | 1871.213 | 1944.57 | 1979.524 | 0.8502 | 0.7193 | 0.7716

> R250: 101301403 | Central Greene SD | Greene | 169.77700000000002 | 1418.122 | 1432.183 | 1409.899 | 1412.283 | 8.3528 | 0.2263 | 0.1131 | 0.8869 | 0.4241 | 0.212 | 0.788 | 0.8275

> R250: 101301403 | Central Greene SD | Greene | 10403415 | 10152051.35 | 0 | 251363.74 | 10398849.49 | 4566 | 0.0004

> R250: 101301403 | Central Greene SD | Greene | 0.4833 | 357 | 1655.04 | 1412.327 | 339 | 18.3 | 232 | 88.3 | 383 | 12148.71 | 141 | 26107.32 | 53

**Fact:** Wilmington Area SD: 2012-13 row, 2026-27 membership row, 2026-27 BEF row, density row

> R302: 104378003 | Wilmington Area SD | Lawrence | 99.399 | 1310.331 | 1254.788 | 1306.036 | 1370.169 | 0.8265 | 0.8096 | 0.8163

> R302: 104378003 | Wilmington Area SD | Lawrence | 98.999 | 992.448 | 992.444 | 977.454 | 1007.445 | 10.0248 | 0.2716 | 0.1358 | 0.8642 | 0.2968 | 0.1484 | 0.8516 | 0.8566

> R302: 104378003 | Wilmington Area SD | Lawrence | 6528794 | 6390352.76 | 0 | 138440.8 | 6509739.81 | 19054 | 0.0029

> R302: 104378003 | Wilmington Area SD | Lawrence | 0.4774 | 364 | 1189.924 | 1007.445 | 403 | 13.4 | 425 | 110 | 366 | 11194.73 | 212 | 23772.98 | 110

### A39. Kane Area School District (McKean County): rows from the state files

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: 2026
- URL: see A2, A3, A4, A30, A34, A36, B19, B22 and B30 for each file's address
- Accessed: 2026-12-27
- Pinpoint: Kane Area SD rows
- File: a-pde-2026-27-bef.txt, a-pde-2026-27-rtl.txt, a-pde-2026-27-sef.txt, a-aid-2026-27.txt, a-charter-selexp-2026-27.txt, a-adm-2015-16.txt, b-idx-ssact1-adjindexhistory-2027-28.txt, a-selected-2022-23.txt, b-afr-localrev.txt, b-afr-tuitionsched.txt
- Note: added by the main session. Kane Area is the shrinking rural example (owner, 2026-12-27).

**Fact:** Basic education funding, 2026-27: totals, weights, local effort, sparsity (sheets in order)

> R338: 109422303 | Kane Area SD | McKean | 10149700 | 9860553.68 | 0 | 289146.55 | 10119310.57 | 30389 | 0.003

> R338: 109422303 | Kane Area SD | McKean | 56088 | 57026 | 52576 | 55230 | 3012 | 2971 | 2923 | 2969 | 1.3714 | 0.8888 | 119.428 | 0.0749 | 0.314 | 0.028 | 0.3301 | 0.0504 | 0.3183 | 0.0511 | 0.3208 | 29.698 | 93.22 | 0 | 122.918 | 54.01499999999999 | 10.803 | 1 | 0.6 | 968.619 | 993.741 | 1021.032 | 1015.788 | 994.464 | 134.321 | 253.749 | 1248.213 | 1.21 | 2071.277 | 289146.55

> R338: 109422303 | Kane Area SD | McKean | 55230 | 2969 | 6 | 5246144.39 | 0.0123 | 31.99 | 0.68 | 18950646.32 | 968.619 | 253.749 | 15503.23 | 1.1232 | 0.68 | 0.0123 | 5415632 | 4430.44 | 0.53 | 1.21 | 506211.5 | 261753019 | 164674671 | 18953160.41 | 4734989.54 | 0 | 4943.35 | 2514.09 | 16820758.05

> R338: 109422303 | Kane Area SD | McKean | 245.55800000000002 | 994.464 | 968.619 | 993.741 | 1021.032 | 4.0498 | 0.1097 | 0.0548 | 0.9452 | 0.2974 | 0.1487 | 0.8513 | 0.8888


**Fact:** Ready to Learn, adequacy and tax equity, 2026-27

> R338: 1 | 109422303 | Kane Area SD | McKean | 1640733.96 | 1175978.48 | 464755.48 | 0

> R338: 109422303 | Kane Area SD | McKean | 464755.48 | 464755.48 | 0 | 0 | 339537.08 | 223621711 | 135320575 | 16814489.37 | 16820758.05 | 4527715.86 | 0 | 9266.11 | 6268.68 | 1326.936 | 202 | 9 | 0 | 216 | 4 | 1 | 212 | 3 | 2 | 165.263 | 1492.199 | 21069849.88 | 4255360.509999998 | 4876519.050000001 | 3906.33 | 0.0136

> R338: 109422303 | Kane Area SD | McKean | 0 | 0 | 223621711 | 135320575 | 3906.33 | 0.473 | 1


**Fact:** Special education, 2026-27

> R338: 109422303 | Kane Area SD | McKean | 1213315 | 1174979.59 | 38335 | 0.033 | 755439.33 | 457875.76 | 309.206 | 435.523 | 405 | 367 | 25 | 13 | 219 | 8 | 2 | 228 | 9 | 2 | 225 | 7 | 1 | 245.55800000000002 | 0.7717 | 994.464 | 968.619 | 993.741 | 1021.032 | 4.0498 | 0.1092 | 0.0546 | 0.9454 | 0.2959 | 0.1479 | 0.8521 | 0.8894 | 30.523 | 18.8 | 18.3 | 19.2 | 18.8 | 0.92


**Fact:** Aid ratio, 2026-27

> R209: 2026-2027 | 109422303 | Kane Area SD | McKean | 261753019 | 185112904 | 1136.749 | 230264 | 0.8072 | 162844 | 0.698 | 0.7635


**Fact:** Charter tuition rates, 2026-27

> R209: 109422303 | Kane Area SD | Mckean | 17062.32 | 15704.92 | 39195.29 | 29682.3 | November 2026


**Fact:** Membership, 2015-16

> R338: 109422303 | Kane Area SD | McKean | 1182.287 | 1387.784 | 1182.287 | 0 | 0 | 0 | 0.016 | 0 | 90.576 | 520.87 | 570.825 | 0 | 0 | 0 | 0.016 | 0 | 90.576 | 520.87 | 776.322 | 1


**Fact:** Index history, 2027-28 back to 2018-19

> 109422303 | Kane Area SD | McKean | 5.3999999999999999E-2 | 5.2999999999999999E-2 | 6.0999999999999999E-2 | 8.1000000000000003E-2 | 6.3E-2 | 5.1999999999999998E-2 | 4.5999999999999999E-2 | 0.04 | 3.5000000000000003E-2 | 3.6999999999999998E-2


**Fact:** Selected data 2022-23, including people per square mile

> R338: 109422303 | Kane Area SD | Mckean | 0.7746 | 35 | 1200.215 | 1021.032 | 400 | 18.8 | 211 | 29.1 | 484 | 9037.37 | 432 | 21441.41 | 228


**Fact:** Local revenue, 2024-25

> 1 | 109422303 | Kane Area SD | McKean | 5497637.21 | 2933200.12 | 2321.36 | 4128.78 | 31041.93 | 223187.36 | 17133.5 | 310253.90000000002 | 17133.400000000001 |  |  |  |  |  | 794218.58 | 20249.02 | 66002.789999999994 |  |  |  |  |  |  |  |  |  |  |  |  |  | 316118.8 | 422593.62 |  | 26933.8 |  |  |  |  | 183516 |  |  |  |  |  |  | 17850.2 | 75461.600000000006 | 2514.09 |  |  |  |  |  |  |  |  |  |  |  | 28371.27 | 463.74 | 4943.3500000000004


**Fact:** Tuition paid, 2024-25

> 109422303 | Kane Area SD | McKean | 10398.48 | 0 | 479959.97 | 16183.79 | 567092.85 | 211783.57 | 137073.01999999999 |  | 86874.1 | 5707.17

## Not found or not opened

- www.palegis.us, www.legis.state.pa.us, www.pacodeandbulletin.gov: not requested (access rules). Statute texts are listed below.
- A statute-based or agency narrative for the 2024-25 adequacy and tax equity method, and the 2025-26 per-student base cost: not found in the pages and files opened. $13,704 is from the commission report (A11); $14,120 is from the 2026-27 workbook (A3).
- A separate PDE basic education funding explainer page: none found in the pa.gov sitemap pages searched.
- District-level Act 16 special education cost file: not found (only statewide report, A35).
- District-level American Community Survey poverty file from PDE: not found; the values are columns in A2.
- Career and technical education equipment grant formula and Head Start, Early Intervention distribution: no quoted method.
- House Appropriations 2024-25 Education Spreadsheet (https://www.houseappropriations.com/files/Documents/2024_25%20Education%20Spreadsheet.pdf): downloaded, but it has no extractable text.
- PDE summary-level AFR workbook `afr 2024-2025.xlsx` (95 MB): downloaded to `dl/a-afr-2024-25.xlsx`, not extracted; the expenditure and revenue summary files were extracted instead.
- No site refused a request. Sites used: www.pa.gov, www.houseappropriations.com, www.pahouse.com, dced.pa.gov, www.rural.pa.gov (robots.txt read first for each). The Independent Fiscal Office site was not used.

## Statute text needed

Public School Code of 1949 (24 P.S. numbering where the agency documents give it):

- Section 2502.53 (basic education funding), including (b)(iv), (c.1), (c.2)(1) and the base definition after the 2024 and 2025 amendments
- Section 2599.6 (Ready to Learn; Adequacy Supplement, Minimum Adequacy Supplement, Tax Equity Supplement incl. (g)(3)(iii); base cost, poverty adjustment, local share, percentile, phase-in years, uses)
- Section 2599.7 and 24 Pa.C.S. 8329 (Social Security); 24 Pa.C.S. 8326 and 8535 (retirement)
- Sections 2509.5 (special education formula, category definitions), 2509.8 (contingency fund), 2509.1 (intermediate units)
- Sections 2509.3, 2541 (transportation); section 1726-A (charter transportation)
- Section 2502.8 (CTE subsidy); section 1855 (CTE equipment grants)
- Section 2574 (school construction reimbursement); Fiscal Code section 1753.2-E (facility grants)
- Section 2591.1(e) (cyber charter reimbursement); section 1306-B (school safety grants); sections 1511-D to 1517-D (Pre-K Counts)
- Sections 1372(8) (Act 16 reporting), 1725-A (charter tuition), 2501 (aid ratios, ADM definitions)
- Acts: Act 35 of 2016, Act 33 of 2023, Act 55 of 2024, Act 47 of 2025, and the 2026 General Appropriation and School Code acts (numbers not found)

# Part B: revenue, property tax, charters and history

Gathered 2026-12-27. Saved texts are in `source-text/` (files starting `b-`); downloads are in `dl/`. Quotes are copied from the extracted text, so PDF extraction defects (split or missing ligatures) appear as they are in the saved file.

House Appropriations Committee documents are written by the majority (Democratic) caucus staff. Party-caucus and news pages are labeled secondary.

Sections after the last source: Computed figures, Conflicts, Not found, Statute text needed.

## 1. NCES revenue and the Shanker profile

### B1. NCES, Revenues and Expenditures for Public Elementary and Secondary Education: School Year 2023-24 (Fiscal Year 2024), NCES 2026-008

- Type: agency document (federal; primary)
- Issuing body: National Center for Education Statistics
- Date: 2026 (fiscal year 2024 data, provisional)
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pp. 11-18, tables 1, 2 and 4
- File: b-nces-fy24.txt

**Fact:** Table 1 is in thousands of dollars; columns are total, local, state, federal revenues, then expenditures

> Table 1. Source of revenues and type of expenditures for public elementary and secondary education, by state or jurisdiction: FY 2024
> Revenues [in thousands of dollars] Expenditures [in thousands of dollars]
> State or jurisdiction Total Local1 State Federal2 Total Total current3 Capital outlay4 Other5

**Fact:** Table 1, Pennsylvania: total 42,291,266; local 21,871,055; state 15,664,903; federal 4,755,308 (thousands)

> Pennsylvania 42,291,266 21,871,055 15,664,903 4,755,308 41,197,062 35,826,497 3,686,065 1,684,501

**Fact:** Table 1, United States

> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060 $1,014,384,966 7, 8, 9 $869,620,176 7, 8 $109,015,607 7, 8 $35,749,182 7, 9

**Fact:** Table 2, total revenue per pupil, FY 2022 to FY 2024: Pennsylvania $25,025 in FY 2024

> Pennsylvania 24,746 24,698 -0.2 25,025 1.3

**Fact:** Table 2, United States $21,065 in FY 2024

> United States3 $20,273 $20,548 4 1.4 $21,065 4 2.5

**Fact:** Table 4, Pennsylvania 2023-24 student membership 1,689,986

> Pennsylvania 1,689,986 21,199 12,774 7,653 1,392 817 567 951 1,981 1,063 882 660 111

**Fact:** Table 4, United States membership

> United States6 49,286,224 $17,644 7, 8 $10,329 7, 8 $6,623 7, 8 $1,215 7, 8 $919 7, 8 $366 7, 8 $974 7, 8 $1,689 7, 8 $728 7, 8 $732 7, 8 $663 7, 8 $30 8

**Fact:** Footnote on Pennsylvania data

> the NPEFS total student membership. District of Columbia, Idaho, Michigan, New Hampshire, Pennsylvania, and South Carolina indicated that one or

### B2. USAFacts, How are public schools in Pennsylvania funded?

- Type: secondary
- Issuing body: USAFacts
- Date: updated September 30, 2026
- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/pennsylvania/
- Accessed: 2026-12-27
- Pinpoint: opening paragraph
- File: b-usafacts.txt

**Fact:** Shares of 2023-24 revenue (NCES data): local 51.7%, state 37%, federal 11.2%

> Pennsylvania public schools are funded primarily from local governments. In the 2023–2024 school year, the most recent year of available data, about 51.7% of Pennsylvania public school funding came from local sources like property taxes. Another 37% came through state programs, and the federal government provided the remaining 11.2%. Altogether, public schools in Pennsylvania received $42.3 billion in funding, or $25,000 per student.

### B3. School Finance Indicators Database, Pennsylvania profile, 2022-23

- Type: secondary
- Issuing body: Albert Shanker Institute and Rutgers (SFID)
- Date: 2022-23 data
- URL: https://www.schoolfinancedata.org/sites/default/files/data/profiles26_pa.pdf
- Accessed: 2026-12-27
- Pinpoint: p. 1
- File: b-shanker-pa.txt
- Note: Atlas links to this profile and does not reuse its indicators.

**Fact:** Address of the Shanker profile; it covers 2022-23

> Summary: This 2022-23 profile of Pennsylvania's public K-12 school finance system focuses on three

## 2. State General Fund and enacted budgets

### B4. Governor's Executive Budget 2026-27

- Type: agency document (a proposal, not the enacted budget)
- Issuing body: Office of the Budget
- Date: February 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/budget/documents/publications-and-reports/commonwealthbudget/2026-27-budget-documents/2026-27%20budget%20document.web.v.3.pdf
- Accessed: 2026-12-27
- Pinpoint: revenue summary section
- File: b-budgetbook.txt

**Fact:** Which taxes make up the General Fund

> Tax revenues are the primary source of funding of the General Fund. Personal income tax, sales and use tax, and corporate
> net income tax provide the majority of projected General Fund tax revenue. Nontax revenues are typically from profit
> transfers from the Liquor Control Board, interest, licenses and fees, and the escheats or unclaimed property program. One-
> time transfers from special funds can also be major contributors to nontax revenues.

**Fact:** Actual 2024-25 and estimated later General Fund revenue: corporate net income, personal income, sales and use, total (thousands; columns begin with 2024-25 actual)

> Corporate Net Income Tax .... $ 5,170,014 $ 4,741,200 $ 4,749,000 $ 5,245,000 $ 4,937,700 $ 4,673,700 $ 4,298,800
> Personal Income Tax ............ 18,956,524 19,825,300 20,941,600 22,055,400 23,080,000 24,106,100 24,899,900
> Sales and Use Tax ................ 14,693,178 15,317,500 15,981,000 16,362,100 17,004,100 17,516,900 18,027,800

> Total General Fund ............... $ 44,156,791 $ 45,688,300 $ 48,332,300 $ 51,076,100 $ 52,663,300 $ 54,192,000 $ 55,384,200

**Fact:** Governor proposal (not enacted as written): further cyber charter change

> Commonwealth. These changes updated the cyber charter funding formula by removing costs that arbitrarily inflated tuition

> a tuition rate that more closely matches cyber charters’ actual costs, further improvements still need to be made. This budget
> proposes to further align the calculation, saving school districts an estimated $75 million annually, bringing total savings

### B5. House Appropriations Committee, 2025/26 Budget in Depth

- Type: secondary (legislative majority staff)
- Issuing body: House Appropriations Committee (D)
- Date: December 31, 2025
- URL: https://www.houseappropriations.com/files/Documents/2025_26%20Budget%20In%20Depth%202.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 1-3 (acts, General Fund), 9-11 (adequacy, tax equity, cyber, facilities, tax credits), 21 (pensions)
- File: b-indepth-2025.txt

**Fact:** 2025-26 bills and acts: General Appropriations Act SB 160, Act 1A of 2025

> • General Appropriations Act (SB 160, Act 1A of 2025)

**Fact:** 2025-26 School Code: SB 315, Act 47 of 2025

> • School Code (SB 315, Act 47 of 2025)

**Fact:** 2025-26 General Fund spending $50.09 billion

> The 2025/26 budget spends $50.09 billion from the state General Fund. This is an increase of $2.27 billion or
> 4.7% over fiscal year 2024/25, after adjusting for supplemental appropriations.

**Fact:** 2024-25 General Fund revenue actuals, $ millions

> General Fund revenues for fiscal year 2024/25 finished $321 million, or 0.7% above the official estimate with a
> total of $46.4 billion. The table that follows provides the breakdown by tax source.

> Corporate Net Income Ta $5,354.9 $5,170.0 ($184.9) -3.5%

> Sales and Use Tax $14,535.6 $14,693.2 $157.6 1.1%

> Personal Income Tax $18,770.3 $18,956.5 $186.2 1.0%

**Fact:** Adequacy formula: local share removed in 2025-26; $526.4 million

> The 2025/26 budget package reformed the adequacy formula to remove the local share expectation. As a
> result, the money available for adequacy supplements was prorated against the total adequacy gap ($4.8
> billion). 132 school districts benefit from this change. To ensure that no school district receives a supplement
> less than the amount they received in the prior year, the General Assembly increased the amount of money
> available for adequacy payments in 2025/26 to $526.4 million. View the total adequacy gap and payments by

**Fact:** Adequacy timeline, p. 9 (nine years)

> Adequacy supplements build on each other year-over-year, meaning that a school district’s 2024/25
> adequacy supplement is baked into its base RTLBG payment for 2025/26. The General Assembly is currently
> following a nine-year timeline for addressing the adequacy gap.

**Fact:** Tax equity definition, p. 9-10

> Tax equity funding is for school districts with a “local tax effort” above the 90th percentile. With 500 school
> districts, the 90th percentile cutoff means the 50 highest taxing school districts. “Local tax effort” is calculated
> by dividing each district’s local taxes collected (e.g., real estate taxes and other local school taxes) by the sum

> of its total market value and total personal income. The tax equity formula never included a local share
> expectation, and no changes were made to the formula in 2025/26. Therefore, the 2025/26 tax equity

**Fact:** Timeline stated in the tax equity paragraph (eight years)

> Like adequacy supplements, tax equity supplements build on each other year-over-year. The General
> Assembly is currently following an eight-year timeline for paying the adequacy gap.

**Fact:** Cyber charter: 63,850 students in 2024-25; $1.2 billion tuition in 2023-24

> In 2024/25, cyber charter schools enrolled 63,850 students, which is about 3.8% of the 1.68 million public school
> students in Pennsylvania. When a student enrolls in a cyber charter school, the student’s school district of
> residence is responsible for paying the cyber charter school the statutorily set tuition rate. In 2023/24 (latest
> data available), school districts spent $1.2 billion on cyber charter school tuition.

**Fact:** The $100 million cyber transition appropriation was eliminated in 2025-26; Act 47 savings estimate $178 million

> This year’s budget package eliminated the cyber charter transition appropriation and provided new cyber
> charter school tuition rate reforms. If these new reforms had been in place in 2024/25, school districts would
> have saved an additional $178 million in aggregate, or 14.6% of estimated cyber charter costs. Depending

**Fact:** Act 47 of 2025: nonspecial cyber rate deductions

> plant services. Additionally, nonspecial education cyber charter school costs and cyber charter school
> average daily membership are excluded from the calculation.

**Fact:** Act 47 of 2025: deductions added (first part of the sentence)

> The cyber charter school tuition reforms enacted this year under the omnibus School Code bill, Act 47 of 2025,
> make changes to both the nonspecial education and special education tuition rate calculations. The

> education), or that cyber charters are not responsible for (e.g., pupil transportation). Act 47 of 2025 reduced
> the cyber charter nonspecial education tuition rate by adding additional spending category deductions for
> tax assessment and collection services, 60% of student activities, and 60% of operations and maintenance of

**Fact:** Act 47 of 2025: cyber special education rate is the lesser of two methods; 1.89 multiplier

> For each special education student, the tuition rate paid by the student’s school district of residence for the
> 2025/26 school year will be the lesser of the following:
> • Last year’s calculation method: Sum the nonspecial education rate (not including the new
> deductions) and the special education add-on rate. The add-on rate is based upon the school district
> of residence’s selected special education expenditures per special education student.
> • New calculation method under Act 47 of 2025: Multiply the nonspecial education rate (including the
> new deductions) by 1.89.
> o The 1.89 multiplier reflects a three-year average of the statewide ratio of the weighted
> student count to the actual student count for special education students. The weighted
> student count is based on three categories of need for special education students, with a 1.64
> multiplier for lower cost students (about 90% of those with an IEP), a 3.08 multiplier for
> middle cost students (about 7% of those with an IEP), and a 6.34 multiplier for higher cost

**Fact:** School construction: facility grant program $125 million; PlanCon 2.0 delayed to July 1, 2026; $190 million for legacy PlanCon

> The 2025/26 budget provides $125 million for the Public School Facility Improvement Grant Program, which
> represents a $25 million increase over the 2024/25 appropriation. Like last year, $25 million of the total Public
> School Facility appropriation is set aside for the Solar for Schools program established under Act 68 of 2024.
> The opening of PlanCon 2.0 and the maintenance program is delayed until July 1, 2026. The commonwealth
> continues to pay legacy costs associated with PlanCon 1.0. This year, $190 million was provided for PlanCon.
> Of this, $165 million was appropriated from the General Fund under Act 1A of 2025, and $25 million was
> provided via a one-time transfer from Commonwealth Financing Authority (CFA) accounts under Act 45 of

**Fact:** Tax credit cap: +$50 million in 2025-26; EITC and OSTC total $680 million

> Act 47 of 2025 provides a $50 million increase in the Educational Improvement Tax Credit (EITC) program,
> which is all directed toward the supplemental scholarship for students attending economically
> disadvantaged schools6
> . The total cap between EITC and the Opportunity Scholarship Tax Credit (OSTC)
> programs has increased from $280 million in 2021/22 to $680 million in 2025/26.

**Fact:** PSERS employer share and 2025-26 appropriation and rate

> PSERS’ employer contributions are divided, with approximately half coming from the local school district and
> the other half coming from the commonwealth. The appropriation for the commonwealth share is housed
> within the Department of Education. For fiscal year 2025/26, the enacted budget includes an increase of $163
> million, or 5.3%, for a total of $3.25 billion. The PSERS employer contribution rate for 2025/26 is 34%, and the
> funded ratio is 68.3%.

### B6. House Appropriations Committee, 2026/27 Budget Summary

- Type: secondary (legislative majority staff)
- Issuing body: House Appropriations Committee (D)
- Date: July 11, 2026
- URL: https://www.houseappropriations.com/files/Documents/2026_27%20Budget%20Summary%20071126.pdf
- Accessed: 2026-12-27
- Pinpoint: p. 1
- File: b-sum-2026.txt

**Fact:** 2026-27 General Fund $50.84 billion, 3.7% over revised 2025-26, no new taxes

> • State General Fund budget of $50.84 billion, $1.82 billion or 3.7% increase over revised 2025/26
> • Does not transfer funds from the Rainy Day Fund – current balance of $7.74 billion
> • Balances the budget without any new taxes

**Fact:** 2026-27 K-12 lines as summarized (note the $50 million increases, see Conflicts)

> • K-12 Education
> o $565 million to provide the third installment of adequacy and equity funding
> o $8.3 billion total, a $50 million increase in Basic Education Funding distributed through the fair funding
> formula
> o $1.5 billion total, a $50 million increase in Special Education Funding distributed through the special
> education fair funding formula
> o $154 million total, a $10 million or 6.9% increase, for Career and Technical Education

### B7. House Appropriations Committee, 2025/26 Budget Summary

- Type: secondary (legislative majority staff)
- Issuing body: House Appropriations Committee (D)
- Date: November 12, 2025
- URL: https://www.houseappropriations.com/files/Documents/Budget%20Summary%20SB160%20111225.pdf
- Accessed: 2026-12-27
- Pinpoint: p. 1 (SB 160 PN 1309)
- File: b-sum-2025.txt

**Fact:** 2025-26 General Fund $50.09 billion

> • The total state General Fund spend is $50.09 billion, which is a $2.27 billion or 4.7% increase over 2024/25 (revised).

### B8. House Appropriations Committee, 2024/25 Budget Summary

- Type: secondary (legislative majority staff)
- Issuing body: House Appropriations Committee (D)
- Date: July 11, 2024
- URL: https://www.houseappropriations.com/files/Documents/2024_25%20Budget%20SUMMARY%20071124%202.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 1-3
- File: b-sum-2024.txt

**Fact:** 2024-25 budget bills and act numbers

> The 2024/25 budget package includes the following bills:
> • General Appropriations Act (SB1001, Act 1A of 2024)
> • Fiscal Code (HB2310, Act 54 of 2024)
> • Tax Code (SB654, Act 56 of 2024)
> • School Code (SB700, Act 55 of 2024)

**Fact:** New 2024-25 subsidies: adequacy, tax equity, hold harmless relief, cyber reimbursement

> o NEW subsidies:
>  $493 million adequacy supplement (in Ready to Learn Block Grant)
>  $32 million tax equity supplement (in Ready to Learn Block Grant)
>  $60 million through a new hold harmless relief supplement (in BEF)
>  $100 million for a new cyber charter reimbursement

**Fact:** Change to special education tuition (first part)

> • Cyber charter school tuition reform (takes effect January 1, 2025) [NEW]
> o Provides an estimated $34.5 million in savings to school districts in 2024/25 through changes to the
> special education tuition calculation. Under current law, the special education add-on tuition rate for
> charter school students is determined by dividing the resident school district’s special education
> expenditures (net of deductions) by 16% of the school district’s average daily membership. The school
> code bill changes the calculation to use each school district’s actual special education average daily

**Fact:** Change to special education tuition (continued on p. 3)

> membership in place of the outdated 16% assumption. For 2022/23, the median school district’s special

**Fact:** 2024-25 tax credit caps by line (columns: 2023/24 increase, percent, unused credits, 2024/25 cap, increase, percent)

> EITC - Scholarship Organizations $62,000,000 24% $25,000,000 $375,000,000 $50,000,000 15%
> EITC - Supplemental Scholarships for Economically Disadvantaged $48,000,000 400% $47,000,000 $60,000,000 $0 0%
> EITC - Educational Improvement Organizations $10,000,000 22% $0 $74,500,000 $20,000,000 37%
> EITC - Pre-Kindergarten Scholarship Organizations $10,000,000 49% $9,000,000 $30,500,000 $0 0%
> Educational Improvement Tax Credit (EITC) Total: $130,000,000 38% $81,000,000 $540,000,000 $70,000,000 15%
> Opportunity Scholarship Tax Credit (OSTC) Total: $20,000,000 31% $18,000,000 $90,000,000 $5,000,000 6%
> Educational Tax Credits (EITC and OSTC) Total: $150,000,000 37% $99,000,000 $630,000,000 $75,000,000 14%

### B9. Office of the Budget, Expenditure Symbol Notification for the General Appropriation Act of 2026

- Type: agency document
- Issuing body: Office of the Budget
- Date: July 12, 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/budget/documents/publications-and-reports/esn/2026-27-esn%27s/26-018%20general%20bill.pdf
- Accessed: 2026-12-27
- Pinpoint: p. 1
- File: b-esn-2026.txt

**Fact:** Signing date and act number of the General Appropriation Act of 2026

> On July 12, 2026, the Governor signed Act 1-A known as the General Appropriation Act of 2026.

**Fact:** 2026-27 General Bill totals: General Fund state funds $50,181,905,000 (this act only; differs from the $50.84 billion all-bill total)

> State Funds II $50,181,905,000
> Federal Funds II 50,273,754,000
> Total General Fund Appropriations $100,455,659,000

### B10. Office of the Budget, Expenditure Symbol Notification for the General Appropriation Act of 2025

- Type: agency document
- Issuing body: Office of the Budget
- Date: November 12, 2025
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/budget/documents/publications-and-reports/esn/2025-26-esn's/25-026%20general%20bill.pdf
- Accessed: 2026-12-27
- Pinpoint: p. 1
- File: b-esn-2025.txt

**Fact:** Signing date and act number of the General Appropriation Act of 2025

> On November 12, 2025, the Governor signed Act 1-A known as the General Appropriation Act of 2025.

### B11. Office of the Budget, Expenditure Symbol Notification for the General Appropriation Act of 2024

- Type: agency document
- Issuing body: Office of the Budget
- Date: July 12, 2024
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/budget/documents/publications-and-reports/esn/2024-25-esn%27s/24-018%20gen%20bill.pdf
- Accessed: 2026-12-27
- Pinpoint: p. 1
- File: b-esn-2024.txt

**Fact:** Signing date and act number of the General Appropriation Act of 2024

> On July 11, 2024, the Governor signed Act 1-A known as the General Appropriation Act of 2024.

### B12. Governor Shapiro Signs Bipartisan 2026-27 Budget

- Type: agency document (press release)
- Issuing body: Office of the Governor
- Date: July 12, 2026
- URL: https://www.pa.gov/governor/newsroom/2026-press-releases/governor-shapiro-signs-bipartisan-2026-27-budget--securing-major
- Accessed: 2026-12-27
- Pinpoint: body and final paragraph
- File: b-gov-signs.txt

**Fact:** 2026-27 K-12 increases as announced

> Governor Shapiro Signs Bipartisan 2026-27 Budget, Securing Major Priorities from His Budget Proposal Including Historic Investments in Education, More Funding for Vo-Tech, More State Troopers, and Child Care Support for Families

**Fact:** Bills signed with the budget (HB 1505 School Code; HB 2400 General Appropriations)

> Governor Shapiro also signed HB 1505, SB 146, HB 2400, HB 2412, HB 2413, and HB 2401 into law, in addition to HB 96, SB 604, SB 971, SB 972, and SB 1259.

### B13. Pennsylvania Senate Democrats, Post Session Report, July 12, 2026

- Type: secondary (party caucus)
- Issuing body: Senate Democratic Caucus
- Date: July 12, 2026
- URL: https://pasenate.com/post-session-report-sunday-july-12-2026/
- Accessed: 2026-12-27
- Pinpoint: Senate floor list
- File: b-dems-ps-sunday-july-12.txt

**Fact:** HB 1505 PN 3764 is the 2026 School Code bill; HB 2400 PN 3765 is the General Appropriations Act

> HB 1505 PN 3764 (Hanbidge): Public School Code (budget). Underlying bill adds intermediate units to the eligible provider definition in the Pre-K Counts Program. The bill was approved 45-5.
> HB 2400 PN 3765 (J. Harris): General Appropriations Act for FY 2026-2027. The bill was approved, 44-6.

### B14. PDE, Summary of State Appropriations, 2026-27 enacted (spreadsheet)

- Type: agency document
- Issuing body: Pennsylvania Department of Education (PDE)
- Date: July 2026
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/school-finances/education-budget
- Accessed: 2026-12-27
- Pinpoint: sheet STATE; columns are 2025-26 actual with supplementals, 2026-27 enacted, change, percent; dollars in thousands
- File: b-pde-2026-27-enacted-budget.txt
- Note: File downloaded from the Education Budget page (saved by the main session as dl/pde-2026-27-enacted-budget.xlsx). There is no cyber charter reimbursement line in either year shown.

**Fact:** Header

> DEPARTMENT OF EDUCATION
> SUMMARY OF STATE APPROPRIATIONS
> July 2026
> (Dollar Amounts in Thousands)

**Fact:** PreK-12 Support of Public Schools lines, 2025-26 and 2026-27

> SUPPORT OF PUBLIC SCHOOLS |  |  |   |  
> Basic Education Funding | 8262444 | 8320444 | 58000 | 7.0000000000000001E-3
> Dual Enrollment Payments | 7000 | 7000 | 0 | 0
> Transfer to Public School Facility Improvement Grant Program | 125000 | 125000 | 0 | 0
> Ready to Learn Block Grant | 1383481 | 1948481 | 565000 | 0.40839999999999999
> School Safety and Security Fund Transfer-Physical and Mental Health | 100000 | 100000 | 0 | 0
> Pre-K Counts | 326813 | 330563 | 3750 | 1.15E-2
> Head Start Supplemental Assistance  | 90878 | 91921 | 1043 | 1.15E-2
> Mobile Science, Mathematics and Literacy Education Programs | 12175 | 12175 | 0 | 0
> Teacher Professional Development  | 5044 | 7044 | 2000 | 0.39650000000000002
> Adult and Family Literacy | 16728 | 16728 | 0 | 0
> Career and Technical Education  | 144138 | 154138 | 10000 | 6.9400000000000003E-2
> Career and Technical Education Equipment Grants | 20000 | 20000 | 0 | 0
> Authority Rentals and Sinking Fund Requirements | 165074 | 174423 | 9349 | 5.6599999999999998E-2
> Pupil Transportation ( a ) | 720957 | 732813 | 11856 | 1.6400000000000001E-2
> Nonpublic and Charter School Pupil Transportation | 67390 | 64468 | -2922 | -4.3400000000000001E-2
> Special Education  | 1526815 | 1581815 | 55000 | 3.5999999999999997E-2
> Early Intervention | 453284 | 494505 | 41221 | 9.0899999999999995E-2
> Tuition for Orphans and Children Placed in Private Homes | 39752 | 38452 | -1300 | -3.27E-2
> Payments in Lieu of Taxes | 178 | 179 | 1 | 5.5999999999999999E-3
> Education of Migrant Laborers' Children | 1075 | 1107 | 32 | 2.98E-2
> PA Chartered Schools for the Deaf and Blind | 79893 | 82580 | 2687 | 3.3599999999999998E-2
> Special Education - Approved Private Schools   | 162264 | 167721 | 5457 | 3.3599999999999998E-2
> School Food Services ( b ) | 83498 | 97802 | 14304 | 0.17130000000000001
> School Employees' Social Security ( c ) | 691533 | 713558 | 22025 | 3.1800000000000002E-2
> School Employees' Retirement | 3252000 | 3361000 | 109000 | 3.3500000000000002E-2
> SUBTOTAL - SUPPORT OF PUBLIC SCHOOLS | 17737414 | 18643917 | 906503 | 5.11E-2

**Fact:** General Fund grand total for the Department of Education

> GRAND TOTAL GENERAL FUND | 19723699 | 20648517 | 924818 | 4.6899999999999997E-2

## 3. Act 1 of 2006 (Taxpayer Relief Act) and property tax

### B15. PDE, Referendum Exception Guidelines for the 2026-2027 Fiscal Year

- Type: agency document
- Issuing body: PDE
- Date: February 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/referendumexceptions/proptax%20referendum%20exception%20guidelines.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 1-11 (sections 302, 311, 313, 333 as cited by PDE)
- File: b-re-guidelines.txt

**Fact:** Not applicable to Philadelphia; Pittsburgh and Scranton dates differ

> Special Session Act 1 of 2006
> (Does not apply to Philadelphia City SD)
> (Dates do not apply to Pittsburgh SD and Scranton SD)

**Fact:** What a district must do when a proposed rate increase exceeds its index

> must be taken. If proposed tax rate increases exceed the school district’s index, (1) the tax rate
> increase must be reduced to the index, (2) a referendum exception must be sought from PDE,
> or (3) the tax rate increases must be approved by voters at the general primary election on May
> 19, 2026.

**Fact:** Alternative: resolution not to exceed the index

> In lieu of a preliminary budget process, school districts have the option of adopting a resolution
> indicating that the rate of any tax will not be raised by more than its index. School districts must
> submit a copy of this resolution and a schedule of proposed tax rate increases to PDE by
> February 3, 2026. After review of the school district’s resolution and proposed tax rate
> increases, PDE will inform each school district in writing by February 13, 2026, whether the
> proposed tax rate increases are less than or equal to its index.

**Fact:** Base index, adjusted index; 2026-27 base index 3.5% (note the 36-month wording, see Conflicts)

> Each September, PDE publishes the index for use in the determination of allowable tax rate
> increases in the following fiscal year. The base index is the average of the percentage increase
> in the statewide average weekly wage, as determined by the PA Department of Labor and
> Industry, for the preceding thirty-six months ending December 31 and the percentage increase
> in the Employment Cost Index for Elementary and Secondary Schools, as determined by the
> Bureau of Labor Statistics in the U.S. Department of Labor, for the previous 12-month period
> ending June 30. For a school district with a market value/personal income aid ratio (MV/PI AR)
> greater than 0.4000, its index equals the base index multiplied by the sum of 0.75 and its MV/PI
> AR for the current year.
> Note: Section 404(e)(2) of the Unemployment Compensation Law was amended by Act 6 of
> 2011, which required that the average weekly wage be calculated for a 36-month period.
> For the 2026-2027 fiscal year, the base index is 3.5%. The index for each school district is

**Fact:** Exceptions under 333(f) and 333(n); four in total

> Section 333(f), as amended by Act 25 of 2011, provides for three referendum exceptions. A
> fourth exception is provided for in section 333(n).

**Fact:** Test for a 333(f) exception

> If approved by PDE, a school district may, without seeking voter approval, increase the rate of a
> tax levied for the support of public schools by more than its index if all of the following apply:
> (1) The revenue raised by the allowable increase under the school district’s index is insufficient
> to balance the proposed budget due to one or more of the expenditures listed in paragraph (2).
> (2) The revenue generated by increasing the rate of a tax by more than the school district’s
> index will be used to pay for any of the following:

**Fact:** School construction exception: debt incurred before the effective date

> 1. Costs associated with paying principal and interest on the indebtedness, incurred under
> the Local Government Unit Debt Act prior to effective date, qualify for an exception.

**Fact:** Electoral debt exception

> 1. Costs associated with paying principal and interest on any voter-approved debt,
> incurred under the Local Government Unit Debt Act, qualify for an exception. Voter
> approval must have occurred prior to requesting a referendum exception.

**Fact:** Special education exception

> If costs for special education programs and services for students with disabilities increased by
> more than the school district’s index between 2023-2024 and 2024-2025, the school district is
> eligible for an exception equal to the increase in the school district’s share of expenditures (i.e.
> costs in each year not offset by state Special Education Funding and Contingency Funds) that
> exceed its index.

**Fact:** Retirement contribution exception

> If the anticipated increase in the school district’s (i.e. local) share of payments to the Public
> School Employees’ Retirement System between 2025-2026 or 2026-2027 is greater than the
> school district’s index, the school district will be eligible for an exception equal to the portion of
> the estimated payment increase that exceeds its index. The amount of state revenue reported
> for function 7820 must be at least 50% of the expenditures listed for object code 230.

**Fact:** PSERS rates used in the worked example

> 2026-2027 estimated SD share of payments to PSERS (at 33.59%): $724,345
> 2025-2026 estimated SD share of payments to PSERS (at 34.00%): $685,800

### B16. PDE, Taxpayer Relief Act Report on Referendum Exceptions for School Year 2026-2027

- Type: agency document
- Issuing body: PDE
- Date: April 2026 (reviewed May 2026)
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/referendumexceptions/2026-27%20report%20on%20referendum%20exceptions.pdf
- Accessed: 2026-12-27
- Pinpoint: report pp. 1-8 (PDF pp. 4-11)
- File: b-re-report-2627.txt
- Note: The row labels in Table 1 extract out of order; check the PDF page before assigning amounts to types.

**Fact:** 2026-27 base index and adjusted index method

> In September 2025, the Department calculated the index for each school district as required by
> law. The base index of 3.5 percent is the average of the percentage increase in the statewide
> average weekly wage, as determined by the Pennsylvania Department of Labor and Industry, for
> the preceding calendar year and the percentage increase in the Employment Cost Index for
> Elementary and Secondary Schools, as determined by the Bureau of Labor Statistics in the U.S.
> Department of Labor, for the previous 12-month period ending June 30. School districts with
> lower wealth (i.e., a market value/personal income aid ratio (MV/PI AR) greater than 0.4000),
> receive an adjusted index that is achieved by multiplying the base index by the sum of 0.75 and
> each school district’s MV/PI AR for the current year.

**Fact:** Counts: 464 resolutions, 17 preliminary budgets over the index, 16 districts complied with neither

> adopting a resolution may not apply for referendum exceptions or ask voters for a tax increase
> above the inflation index. For school year 2026-2027: 464 school districts adopted and
> submitted a resolution to PDE certifying that tax rates would not be increased above their index;
> 17 school districts adopted and submitted a preliminary budget to PDE with real estate tax rates
> over the index. The remaining 16 school districts did not provide PDE with any information
> signifying compliance with the Act 1 requirements to adopt either a resolution or preliminary
> budget and, therefore, are not permitted to increase tax rates above their index.

**Fact:** Twelve districts adopted rates above the index

> Of the 17 school districts that adopted a preliminary budget, 12 adopted real estate tax rates that
> exceeded the school district’s index. The tax rate increases in the remaining 5 school districts
> that adopted a preliminary budget did not exceed the school district’s index.

**Fact:** Districts that received 2025-26 adequacy or tax equity supplements could not request a 2026-27 exception (section 2599.6(a.8))

> Note: none of the twelve school districts that adopted a preliminary budget with tax rates above
> their index received either the 2025-2026 Adequacy or Tax Equity Supplement, a component of
> the 2025-2026 Ready to Learn Block Grant appropriation. Pursuant to School Code section
> 2599.6(a.8), school districts that received either the Adequacy or Tax Equity Supplements in
> 2025-2026 were prohibited from requesting a referendum exception for 2026-2027.

**Fact:** Ten districts approved

> The Department received and approved referendum exception requests from ten school districts.

**Fact:** History of approvals and use, 2008-09 to 2026-27

> 2008-2009 $143,189,572 $41,093,962 28.7% 102 66 64.7%
> 2009-2010 $84,853,037 $13,072,387 15.4% 61 18 29.5%
> 2010-2011 $192,420,114 $67,647,774 35.2% 133 84 63.2%
> 2011-2012 $265,830,906 $95,538,548 35.9% 228 135 59.2%
> 2012-2013 $159,942,625 $48,174,306 30.1% 197 105 53.3%
> 2013-2014 $121,708,954 $30,484,314 25.0% 171 93 54.4%
> 2014-2015 $121,097,346 $39,284,177 32.4% 164 92 56.1%
> 2015-2016 $132,751,446 $36,206,209 27.3% 172 83 48.3%
> 2016-2017 $144,280,586 $47,960,372 33.2% 179 92 51.4%
> 2017-2018 $99,542,024 $23,105,124 23.2% 129 55 42.6%
> 2018-2019 $54,306,649 $19,777,445 36.4% 98 54 55.1%
> 2019-2020 $52,943,105 $18,551,572 35.0% 84 41 48.8%
> 2020-2021 $44,906,658 $6,001,026 13.4% 64 18 28.1%
> 2021-2022 $10,717,996 $2,726,138 25.4% 30 7 23.3%
> 2022-2023 $4,560,963 $625,202 13.7% 12 4 33.3%
> 2023-2024 $4,732,658 $623,870 13.2% 7 4 57.1%
> 2024-2025 $2,366,477 $1,731,902 73.2% 3 2 66.7%
> 2025-2026 $14,878,534 $11,008,031 73.9% 8 7 87.5%
> 2026-2027 $23,140,163 10

**Fact:** 2026-27 by type: special education $18,309,337 (9 districts), electoral debt $4,830,826 (1), total $23,140,163

> Pension Obligations
> 0 0.0% $0 0.0%
> Special Education Expenditures
> School Construction
> Grandfathered Debt
> School Construction
> Electoral Debt
> 9 90.0% $18,309,337 79.1%
> 0 0.0% $0 0.0%
> 1 10.0% $4,830,826 20.9%
> Totals

> 10 100.0% $23,140,163 100.0%

### B17. PDE, Act 1 Index base index history, 2018-19 to 2027-28

- Type: agency document
- Issuing body: PDE
- Date: September 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/act1index/ssact1%20baseindexhistory%202027-28.pdf
- Accessed: 2026-12-27
- Pinpoint: p. 1
- File: b-idx-ssact1-baseindexhistory-2027-28.txt

**Fact:** Base index by year: 2027-28 3.6%, 2026-27 3.5%

> Use for school year: 2027-2028 2026-2027 2025-2026 2024-2025 2023-2024 2022-2023 2021-2022 2020-2021 2019-2020 2018-2019

> Base index: 3.6% 3.5% 4.0% 5.3% 4.1% 3.4% 3.0% 2.6% 2.3% 2.4%

**Fact:** Definition: average weekly wage for the preceding calendar year, and employment cost index

> Statewide Average Weekly Wage
> That amount determined by the Department of Labor and Industry in the same manner that it determines the average weekly wage under section 404(e)(2) of
> the act of December 5, 1936 (2nd Sp.Sess., 1937 P.L.2897, No.1), known as the Unemployment Compensation Law, except that it shall be calculated for the preceding
> calendar year.

**Fact:** Footnote: a 36-month period under Act 6 of 2011

> ** SAWW calculation changed by Act 6 of 2011 to a 36-month from 12-month

**Fact:** Adjusted index definition

> (1) Except as set forth in paragraph (2), the average of the percentage increase in the Statewide average weekly wage and the employment cost index.
> (2) For a school district with a market value/income aid ratio greater than 0.4000 for the school year prior to the school year for which the index is calculated,
> the value under paragraph (1) multiplied by the sum of:
> (i) 0.75; and
> (ii) the school district's market value/income aid ratio for the school year prior to the school year for which the index is calculated.

### B18. PDE, Act 1 Index (web page)

- Type: agency document
- Issuing body: PDE
- Date: current page
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/property-tax-relief/act-1-index
- Accessed: 2026-12-27
- Pinpoint: page body
- File: b-index-page.txt

**Fact:** Index applies to each tax the district levies; adjusted index example

> This page contains information on the Act 1 index, which is used to determine the maximum tax increases for each tax the school district levies (without PDE exception or voter approval).
> The base index is calculated by averaging the percent increases in the Pennsylvania statewide average weekly wage and the Federal employment cost index for elementary/secondary schools.
> Additionally, for school districts with a market value/personal income aid ratio (MV/PI AR) greater than 0.4000, the value of their index is adjusted upward by multiplying the base index by the sum of 0.75 and their MV/PI AR. For example, if the base index is 2.4% and the school district's MV/PI AR is 0.6000, the school district's adjusted index is 2.4% x (0.75 + 0.6000) = 3.2%.

### B19. PDE, 2027-28 School District Adjusted Index Listing (spreadsheet)

- Type: agency document
- Issuing body: PDE
- Date: September 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/property-tax-relief/act1index/ssact1%20adjindex%202027-28.xlsx
- Accessed: 2026-12-27
- Pinpoint: one row per district; values are decimals (0.042 = 4.2%)
- File: b-idx-ssact1-adjindex-2027-28.txt
- Note: Philadelphia rows are present in PDE files although Act 1 referendum rules do not apply to it. The adjusted index history file (2018-19 to 2027-28) is saved as b-idx-ssact1-adjindexhistory-2027-28.txt.

**Fact:** Columns

> AUN | School District | County | 2026-27 MV/PI Aid Ratio | 2027-28 Adjusted Index

**Fact:** Example rows

> 119350303 | Abington Heights SD | Lackawanna | 0.40989999999999999 | 4.2000000000000003E-2

> 114067002 | Reading SD | Berks | 0.88839999999999997 | 5.8999999999999997E-2

> 123464502 | Lower Merion SD | Montgomery | 0.15 | 3.5999999999999997E-2

> 125239652 | William Penn SD | Delaware | 0.71950000000000003 | 5.2999999999999999E-2

> 121136603 | Panther Valley SD | Carbon | 0.8458 | 5.7000000000000002E-2

### B20. PDE, Property Tax Relief (web page with taxpayer questions)

- Type: agency document
- Issuing body: PDE
- Date: current page
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/grants-and-funding/property-tax-relief
- Accessed: 2026-12-27
- Pinpoint: Frequently Asked Questions
- File: b-ptr-page.txt

**Fact:** Act 1 dates and gaming source

> Special Session Act 1 of 2006, the Taxpayer Relief Act, was signed on June 27, 2006, and modified in June 2011 by Act 25 of 2011. This law eases the financial burden of home ownership by providing school districts the means to lower property taxes to homeowners, especially senior​ citizens​, via the funding provided by gaming revenue. It is anticipated that, ultimately, gaming will generate $1 billion each year for local property tax relief.

**Fact:** Homestead and farmstead exclusions

> A homestead exclusion lowers property taxes by reducing the taxable assessed value of the home. For example, if a home is assessed at $50,000 and the homestead exclusion is $5,000, then the homeowner only pays taxes on an assessed value of $45,000.
> A homestead must be a Pennsylvanian's permanent primary residence on which property taxes are paid. Included with the term "homestead exclusion" is "farmstead exclusion."
> A farmstead exclusion provides property tax relief to farmers. A farmstead applies to buildings used for agricultural purposes on a farm that is at least 10 contiguous acres. The farmstead must also be the primary residence of its owner. Farmers can be eligible for both a homestead exclusion and a farmstead exclusion since each covers a different part of the property.

**Fact:** Application deadline

> Homestead exclusion applications are due by March 1. Homeowners cannot be required to resubmit their application more than once every three years. Residents that acquire property in the school district after the March 1 deadline must wait until the following year to qualify for a homestead or farmstead exclusion.

**Fact:** Philadelphia uses the money for wage tax reduction; Scranton option

> In Philadelphia, the state funding for tax relief will be used to reduce wage taxes instead of property taxes. Wage taxes will be reduced for both resident and commuter wage taxpayers. Scranton School District has the option of using up to 50% of its property tax reduction allocation to reduce the rate of its earned income and net profits tax.

**Fact:** Income tax referendum: who must offer it; at least 98% to property tax relief

> All school districts, except Philadelphia, Pittsburgh and Scranton, must give voters the opportunity to raise the local Earned Income and Net Profits Tax (EIT) or switch to a Personal Income Tax (PIT) at a municipal election in order to raise revenue to fund local property tax relief. The school board will decide which kind of income tax voters will get to decide on, and at what rate. At least 98% of the additional revenue must be used for local property tax relief; up to 2% can be used for the school district's operations.

**Fact:** Voters can overrule a board that rejects gaming funds

> Choosing whether to receive state-funded property tax relief – If a school board rejects state funding for property tax relief through gaming, then the final decision goes to the voters. In a referendum question, voters can overrule their school board and decide to accept state-funded property tax relief.

**Fact:** When allocations are paid

> ​State Property Tax Reduction Allocations are provided to school districts in the fiscal year following certification by the Secretary of the Budget that sufficient funds are available for a distribution.

**Fact:** Referendum requirement applies to property and other school taxes

> The law requires a voter referendum if a school district proposes to raise its property tax rate – or the rate for other school taxes – faster than its inflation index after accounting for approved referendum exceptions.

### B21. Secretary of the Budget, 2026-27 property tax relief certification

- Type: agency document
- Issuing body: Office of the Budget
- Date: April 14, 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/budget/documents/publications-and-reports/property-tax-relief/2026-27%20property%20tax%20relief%20certification.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 1-2
- File: b-cert-2627.txt

**Fact:** $1.367 billion available including rebates; nineteenth year

> This certification for the 2026-27 fiscal year marks the nineteenth year of sustained or
> increased statewide property tax relief for Pennsylvania homeowners. This year, $1.367 billion will
> be available for property tax relief, including funding for the enhanced Property Tax and Rent Rebate

**Fact:** $1.025 billion for statewide property tax relief and $33.1 million Sterling Act reimbursements

> In addition, $33.1 million will be used to reimburse eligible school districts pursuant to
> Section 324 of the Taxpayer Relief Act. These are known as Sterling Act reimbursements. I also certify
> that $1.025 billion will be available for statewide property tax relief, which is consistent with the

> amount from the previous year.

**Fact:** Gaming Fund transfers that reduced deposits

> In the six months prior to this certification $671.9 million was deposited into the Property Tax
> Relief Fund. This amount was reduced due to transfers from the State Gaming Fund to the General
> Fund ($100 million) and Tourism Promotion Fund ($50 million) per Act 45 of 2025 (Sections 1934-
> A(d) and (e) of the Fiscal Code). Based on estimates provided by the Department of Revenue, it is

## 4. Local taxes and Philadelphia

### B22. PDE, Annual Financial Report data: local revenue, 2015-16 to 2024-25 (spreadsheet)

- Type: agency document
- Issuing body: PDE
- Date: fiscal year 2024-25 (sheet "2024-25")
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/summary-of-afr-data/afr-data-detailed/finances%20afr%20localrev%201516-2425.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet 2024-25
- File: b-afr-localrev.txt
- Note: Columns align by position with the heading row. For Philadelphia: current real estate 1,092,410,359; liquor sales 89,125,372; cigarette 58,438,131; sales and use 120,000,000; general business 6,254,373; business use and occupancy 195,695,373; non-business income 68,707,470.

**Fact:** Column headings, in order

> Cat | AUN | LEA Name | County | Total Local Revenue 6000  | Current Real Estate Taxes 6111 | Interim Real Estate Taxes 6112 | Public Utility Realty Tax 6113 | Payment in Lieu State & Local 6114 | Payment in Lieu Federal 6115 | Per Capita, Section 679 6120 | Current Act 1 Earned Income Tax 6131 | Current Act 511 Per Capita Taxes 6141 | Current Act 511 Occupation Taxes-Flat Rate 6142 | Current Act 511 Local Services Taxes 6143 | Current Act 511 Business Privilege Taxes-Flat Rate 6145 | Current Act 511 Mechanical Device Taxes-Flat Rate 6146 | Current Act 511 Taxes-Other Flat Rate Assessments 6149 | Current Act 511 Earned Income Taxes 6151 | Current Act 511 Occupation Taxes 6152 | Current Act 511 Real Estate Transfer Taxes 6153 | Current Act 511 Amusement Taxes 6154 | Current Act 511 Business Privilege Taxes 6155 | Current Act 511 Mechanical Device Taxes-Percentage 6156 | Current Act 511 Mercantile Taxes 6157 | Current Act 511 Taxes-Other Proportional Assessments 6159 | Earned Income Tax 6161 | Liquor Sales Tax 6162 | Cigarette Tax 6163 | Sales and Use Tax 6164 | General Business Taxes 6165 | Business Use & Occupancy Tax 6166 | Non-Business Income Tax 6167 | Real Estate Transfer Tax 6168 | Delinquent Taxes 6400 | Earnings on Investments 6500 | Food Service Revenue 6600 | Revenue from LEA Activities 6700 | Revenue from Local Gov't Units 6810 | State Revenue from Other Public Schools 6821 | State Revenue from Other Sources 6829 | Federal Revenue from Other PA LEAs  6831 | Federal IDEA Revenue Received as Pass Through 6832 | Federal ARP Act IDEA Revenue Received as Pass Through for Other PA LEAs 6833 | Federal ARP Act IDEA Preschool Revenue Received as Pass Through from Other PA LEAs 6834 | Federal COVID Related Revenue Received as Pass Through 6837 | Federal COVID Related Revenue Received as Pass Through from Other PA LEAs 6838 | Federal Revenue from Other Sources 6839 | Other Federal Revenue from Intermediary Sources 6890 | Rentals 6910 | Contributions from Private Sources 6920 | Regular Day School Tuition 6941 | Summer School Tuition 6942 | Adult Education Tuition 6943 | Receipts from Other LEAs in PA - Education 6944 | Receipts from Out-of-State LEAs 6945 | Receipts From Member Districts – AVTS / Special Program Jointure Only 6946 | Other Tuition from Patrons 6949 | Transportation Services Provided Other PA LEAs 6961 | Other Services Provided Other PA LEAs 6962 | All Other Services Provided Other Govt's 6969 | Services Provided Other Funds 6970 | Revenue from Community Services Activities 6980 | Refunds of a Prior Year Expenditure 6991 | Energy Efficiency Revenues and Incentives 6992 | Other Revenues Not Specified Elsewhere 6999

**Fact:** All school districts, 2024-25 totals by local source (total local $21,270,468,858; current real estate $15,829,712,328; Act 511 earned income $1,863,599,638)

>  |  | School District |  | 21270468857.909992 | 15829712328.480005 | 81736247.819999948 | 17104614.140000001 | 46377516.339999951 | 1040177.81 | 7461349.2800000003 | 84239144.159999996 | 8165631.1599999983 | 5885476.7399999993 | 14945418.089999996 | 3729.39 | 42471 | 2050682.25 | 1863599637.609998 | 22252839.379999999 | 323505650.92000049 | 5821750.71 | 26135727.879999999 | 911428.92 | 29891317.119999994 | 10587721.02 | 172146433.06999999 | 89125372 | 58438131 | 120000000 | 6254373 | 195695373 | 68707470 | 16145359.060000001 | 611893479.00000024 | 581817732.34999931 | 0 | 40786950.520000003 | 18356245.809999999 | 8146076.8000000017 | 7625899.8099999987 | 25954871.429999989 | 268675825.21999997 | 717394.98 | 21551 | 379495.4 | 1604333.9400000002 | 1026787.7000000002 | 735210.03 | 36533101.019999988 | 49649933.330000006 | 7704964.8999999994 | 2929277.39 | 1264204.3800000001 | 80453934.189999983 | 297852.31999999995 | 0 | 8259729.6599999992 | 2789236.1199999992 | 1931815.8599999996 | 268507 | 3237856.5500000003 | 7010964.0200000005 | 33750515.950000003 | 1600749.7999999998 | 357060990.07999998

**Fact:** Philadelphia City SD, 2024-25 (empty cells are preserved as blanks)

> 1 | 126515001 | Philadelphia City SD | Philadelphia | 2074665622 | 1092410359 |  | 1416784 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 89125372 | 58438131 | 120000000 | 6254373 | 195695373 | 68707470 |  | 70244351 | 37680109 |  | 340210 | 17683976 |  |  |  |  |  |  |  |  |  |  | 900359 | 15688249 | 239899 |  |  | 2849383 |  |  |  |  |  |  |  |  | 1116950 |  | 295874274

### B23. DCED, Taxation Manual (11th edition)

- Type: agency document
- Issuing body: Department of Community and Economic Development (DCED)
- Date: November 2022
- URL: https://dced.pa.gov/download/Taxation%20Manual/?wpdmdl=56385
- Accessed: 2026-12-27
- Pinpoint: sections on the Local Tax Enabling Act and earned income taxes
- File: b-taxation-manual.txt

**Fact:** Sterling Act of 1932: Philadelphia taxing power

> By far the most extensive grant of nonreal estate taxing power to any political subdivision in Pennsylvania, and the
> earliest of this type, was conveyed to Philadelphia by the Sterling Act of 1932. This act gives the “city the authority .
> . . to levy, assess and collect . . . such taxes on persons, transactions, occupations, privileges, subjects and personal
> property . . . as it shall determine. . . .”1 The city may not levy or collect a tax on any subject preempted by a state
> tax or license fee, but otherwise there are no limits on the kinds of taxes Philadelphia can impose, no limits on the
> rates of those taxes, and no limit on the aggregate amount of revenue that can be raised.

**Fact:** Little Sterling Act of 1963: Council may authorize school district taxes; no nonresident earned income tax

> A 1963 law, dubbed the Little Sterling Act, allows Philadelphia city council to authorize the levy of any tax
> authorized by the Sterling Act for the Philadelphia School District.3 The only limitation is the prohibition against
> levying an earned income tax on nonresidents.

**Fact:** Which subdivisions the Local Tax Enabling Act (Act 511 of 1965) covers

> Philadelphia and the Philadelphia school district. The Local Tax Enabling Act is applicable to other classes of
> political subdivisions in the commonwealth, except counties and the Pittsburgh school district. It was first enacted

**Fact:** Act 511 authorizes school district earned income taxes; exemption option

> The Local Tax Enabling Act authorizes local earned income taxes for other municipalities and school districts.2 The
> tax is levied on the wages, salaries, commissions, net profits or other compensation of persons subject to the
> jurisdiction of the taxing body. Municipalities and school districts levying earned income taxes may exempt persons
> whose income from all sources is less than $12,000 per year from the earned income tax.3 The exemption must be
> adopted as part of or an amendment to the tax-levying ordinance or resolution. Local taxing bodies have the

**Fact:** One percent limit and 50/50 sharing; Pittsburgh and Scranton

> The Pittsburgh School District tax is limited to two percent.11 A special provision of the Local Tax Enabling Act
> allows the Scranton School District to levy the tax at one percent without the sharing requirement mandated for
> other school districts under the Act.12
> In general, all other jurisdictions adopting income taxes under the Local Tax Enabling Act are limited to
> one percent. Where both municipality and school district levy the tax, the one percent limit must be shared on a
> 50/50 basis, unless otherwise agreed to by the taxing bodies.13 The sharing requirement, plus the crediting

**Fact:** Act 50 of 1998: voter-approved earned income tax up to 1.5%

> Act 50 of 1998 authorizes school districts to levy earned income taxes up to 1.5% with the approval of the voters.25
> The question presented to the voters must include the initial new rate. The increase in earned income tax revenues

**Fact:** Real estate tax millage limits and Act 1

> School Districts, Second, Third and Fourth Class . . . . . . . . . . . . . . .25 mills
> The statutory rate limits for school districts are misleading because schools can levy unlimited additional millage to
> pay salaries and debt service. For third through eighth class counties, cities, boroughs and townships, an additional

### B24. School District of Philadelphia, FY2024-25 Consolidated Budget

- Type: agency document (district)
- Issuing body: School District of Philadelphia
- Date: April 2024 (projections, not the latest year)
- URL: https://cdn.philasd.org/offices/budget/FY25_Consolidated_Budget_Book_Final.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 20, 33-37
- File: b-phl-fy25-book.txt

**Fact:** Local tax revenue by tax: actual 2022-23, projected 2023-24 and 2024-25

> Actual Projected Projected
> 2022/2023 2023/2024 2024/2025
> GENERAL FUND
> LOCAL TAX REVENUE
> Real Estate Tax -Current 937,007,720 981,699,000 1,080,839,000
> Real Estate Tax -Delinquent 34,678,806 36,864,000 36,126,000
> Liquor Sales Tax 85,976,508 88,455,973 88,109,652
> School (Non-Business) Income Tax 60,393,005 64,055,458 65,656,844
> Business Use and Occupancy Tax 183,286,323 199,571,536 201,567,251
> Cigare e Tax 58,179,028 58,000,000 58,000,000
> Sales Tax 120,000,000 120,000,000 120,000,000
> Ridesharing Revenue 8,121,665 7,022,864 6,800,000
> Payments in Lieu of Taxes 0 0 0
> Public U lity Realty Tax 1,239,194 1,198,774 1,198,774
> TOTAL - LOCAL TAX REVENUE 1,488,882,249 1,556,867,605 1,658,297,521

**Fact:** Real estate tax: levied by resolutions of the district governing body under a City Council ordinance; millage

> Real Estate Tax – Current: The proposed FY25 tax on real estate in Philadelphia, for public school
> purposes, is 7.839 mills on assessed valuation as certified by the City Office of Property Assessment
> (total millage for School District and City is 13.998). The present tax of 7.681 mills for FY24 was
> levied by Resolutions of the Governing Body of the School District of Philadelphia adopted on June
> 29, 2023 under the Ordinance of the Council of the City enacted on June 9, 2017.

**Fact:** Liquor sales tax and school income tax

> Liquor Sales Tax: Effective January 1, 1995 a tax was levied on the sale, at retail, of liquor and malt,
> and brewed beverages at the rate of 10% of the sale price by ordinance of City Council.
> School (Non-Business) Income Tax: An ordinance of City Council approved by the Mayor on
> December 1, 1967, and annually reenacted thereafter, authorized the Governing Body of the District
> to levy this tax. The current rate is 3.75 percent on the non-business income of Philadelphia
> residents. The tax is applied to income from dividends, interest on securities, etc.
> Business Use and Occupancy Tax: The Council of the City of Philadelphia approved this tax on June

**Fact:** Business use and occupancy tax

> Business Use and Occupancy Tax: The Council of the City of Philadelphia approved this tax on June
> 4, 1970, authorizing the Governing Body of the District to impose a tax for general public school
> purposes on the use or occupancy of real estate within the School District for the purpose of
> carrying on any business, trade, occupation, profession, vocation, or any other commercial or
> industrial activity. Current rate of tax is $1.21 per $100 of assessed value of real estate as levied by
> ordinance of City Council enacted on June 9, 2017.

**Fact:** Cigarette tax and sales tax

> Cigarette Tax: On September 24, 2014, the Governor of Pennsylvania signed into law House Bill
> 1177, which authorizes the School District to impose and assess an excise tax upon the sale or
> possession of cigarettes within the School District at a rate of 10 cents per cigarette. Pursuant to an
> ordinance of the City enacted June 6, 2013 and resolutions of the School District adopted June 27,
> 2013 and June 30, 2014, the School District has imposed the cigarette tax, effective October 2014.
> Subsequently, the State Legislature passed on July 13, 2016 Act 84 which guaranteed the School
> District will receive a minimum of $58M.
> Sales Tax: An amendment to the Tax Reform Code authorized the City to impose a 1% sales and use
> tax starting July 1, 2014, in addition to the 1% sales and use tax authorized in the PICA law. The first
> $120 million tax receipts will be paid directly to the School District by the State Treasurer.

**Fact:** Ridesharing revenue and public utility realty tax

> Ridesharing Revenue: Act 85 of 2016 provides a transportation network company operating in
> Philadelphia shall pay an assessment amount equal to 1.4% of the gross receipts from all fares
> charged to all passengers for prearranged rides. The State Treasury shall distribute 66.67% to the
> School District and 33.33% to the Philadelphia Parking Authority. The current legislation is set to
> expire December 31, 2027.
> Public Utility Realty Tax: Act 66 of 1970 (P.L. 168) provides that the Bureau of Corporation Taxes
> distribute to local taxing authorities the amounts collected based on realty of various public
> utilities located throughout the Commonwealth. This distribution is calculated on tax effort.

### B25. School District of Philadelphia, budget update

- Type: agency document (district)
- Issuing body: School District of Philadelphia
- Date: March 13, 2026
- URL: https://www.philasd.org/blog/2026/03/13/26budgetupdate/
- Accessed: 2026-12-27
- Pinpoint: body
- File: b-phl-blog.txt

**Fact:** Structural deficit and 2026-27 cuts

> Despite this progress, we are still facing budget challenges, including a $300 million structural deficit that is a result of historic underfunding and the loss of Federal COVID funds. In an effort to eliminate the deficit by school year 2029-2030, the District will cut $225 million in operating costs in school year 2026-2027, while preventing any teacher layoffs and budget or position cuts to the 18 schools recommended for closure. This will be achieved in the following ways:

## 5. Charter and cyber charter schools

### B26. PDE-363, Funding for Charter Schools: Calculation of Selected Expenditures per ADM (form, v8.2026.1)

- Type: agency document (form)
- Issuing body: PDE
- Date: version 8.2026.1
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/instruction/charter-schools/charter-school-funding/pde-363%202026.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet PDE-363 Printable Report
- File: b-pde363-2026.txt

**Fact:** Nonspecial education rate, brick and mortar and cyber

>  | NONSPECIAL EDUCATION STUDENTS
>  |  TOTAL EXPENDITURES |  |  |  |  |  |  |  |  |  |  | (a)
>  |  Minus TOTAL DEDUCTIONS for Brick and Mortar CSs   (see page 2) |  |  |  |  |  |  |  |  | 0 |  | (b.1)
>  |  Minus TOTAL DEDUCTIONS for Cyber CSs   (see page 2) |  |  |  |  |  |  |  |  | 0 | 0 | (b.2)
>  |  SELECTED EXPENDITURES for Brick and Mortar CSs   (a - b.1) |  |  |  |  |  |  |  |  |  |  | (c.1)
>  |  SELECTED EXPENDITURES for Cyber CSs   (a - b.1 - b.2) |  |  |  |  |  |  |  |  |  |  | (c.2)
>  |  TOTAL AVERAGE DAILY MEMBERSHIP (ADM) |  |  |  |  |  |  |  |   (d.1)
>  |  TOTAL CYBER CS AVERAGE DAILY MEMBERSHIP (ADM) |  |  |  |  |  |  |  |   (d.2)
>  |  Section 1725.1-A(e) Multiplier |  |  |  |  |  |  |  |   (e)
>  |       FUNDING FOR NONSPECIAL EDUCATION STUDENTS   (c / d)
>  |       FUNDING FOR NONSPECIAL EDUCATION STUDENTS   (c.1 / d.1) |  |  |  |  |  |  |  |  |  |  | (f.1)
>  |        Brick and Mortar Charter Schools
>  |       FUNDING FOR NONSPECIAL EDUCATION STUDENTS   (c.2 / (d.1 - d.2) * e) |  |  |  |  |  |  |  |  |  |  | (f.2)
>  |        Cyber Charter Schools

**Fact:** Special education rate: brick and mortar uses the 16% assumption (l.1); cyber is the lesser of actual special education ADM method (m.1) and nonspecial cyber rate x 1.89 (m.2)

>  |       FUNDING FOR NONSPECIAL EDUCATION STUDENTS   (c.1 / d.1) |  |  |  |  |  |  |  |  |  |  | (f.1)
>  |        Brick and Mortar Charter Schools
>  |       FUNDING FOR NONSPECIAL EDUCATION STUDENTS   (c.2 / (d.1 - d.2) * e) |  |  |  |  |  |  |  |  |  |  | (f.2)
>  |        Cyber Charter Schools
>  | SPECIAL EDUCATION STUDENTS
>  |  1200 SPECIAL EDUCATION EXPENDITURES |  |  |  |  |  |  |  |   (g)
>  |  Minus SPECIAL EDUCATION DEDUCTIONS   (see page 2) |  |  |  |  |  | 0 |  |   (h)
>  |  SELECTED EXPENDITURES   (g - h) |  |  |  |  |  |  |  |   (i)
>  |  TOTAL AVERAGE DAILY MEMBERSHIP (ADM)   multiplied by  0.16   (d.1 x 0.16)
>  |  |  |  |  |  |  |  |  |   (j)
>  |  SPECIAL EDUCATION ADM |  |  |  |  |  |  |  |   (k)
>  |  SPECIAL EDUCATION EXPENDITURES divided by   0.16 x TOTAL ADM   (i / j)
>  |  |  |  |  |  |  |  |  |   (l.1)
>  |  SPECIAL EDUCATION EXPENDITURES divided by   SPECIAL EDUCATION ADM   (i / k)
>  |  |  |  |  |  |  |  |  |   (l.2)
>  |  Nonspecial Rate B&M (f.1) + Spec Ed Exp / Spec Ed ADM (l.2) |  |  |  |  |  |  |  |   (m.1)
>  |  Nonspecial Rate Cyber (f.2) x 1.89 |  |  |  |  |  |  |  |   (m.2)
>  |       FUNDING FOR SPECIAL EDUCATION STUDENTS   (f.1 + l.1) |  |  |  |  |  |  |  |  |  |  | (n.1)
>  |        Brick and Mortar Charter Schools
>  |       FUNDING FOR SPECIAL EDUCATION STUDENTS   (lesser of m.1 or m.2) |  |  |  |  |  |  |  |  |  |  | (n.2)

**Fact:** Filing deadline and copy to charter schools

>  | Submit to ra-CSFunding@pa.gov no later than November 1.
>  | Provide a copy of this form to each charter school in which residents of the school district are enrolled.

**Fact:** Deductions from total expenditures for all charter schools

> 1100   Regular Education  (federal only; include object 562-federal, as applicable)
> 1200   Special Education
> 1300   Vocational Education  (federal only)
> 1400   Other Instructional Programs  (federal only)
> 1500   Nonpublic School Programs
> 1600   Adult Education Programs
> 1700   Community / Junior College Programs
> 1800   Prekindergarten  (federal only)
> 1800   Prekindergarten  (state PreK counts only)
> 2100   Pupil Personnel  (federal only)
> 2200   Instructional Staff  (federal only)
> 2300   Administration  (federal only; include account 2330-federal, as applicable)
> 2400   Pupil Health  (federal only)
> 2500   Business  (federal only)
> 2600   Operation and Maintenance of Plant Services  (federal only)
> 2700   Student Transportation Services
> 2800   Central  (federal only)
> 2900   Other Support Services  (federal only)
> 3000   Operation of Noninstructional Services  (federal only; include account 3200-federal, as applicable)
> 4000   Facilities Acquisition, Construction and Improvement
> 5000   Other Financing Uses
> 7360   School Safety and Security Grants
> 75xx   Ready to Learn Block Grant (from online spreadsheet) |  |  |  | RTL Deduction File |  | Deductions conform to statutory allowance

**Fact:** Additional deductions for cyber charter schools only

> 1100-562   Nonspecial Education Tuition to Cyber Charter Schools
> 2330   Tax Assessment and Collection Services (total non-federal)
> 2600   Operation and Maintenance of Plant Services (total non-federal)
> 3200   Student Activities (total non-federal)

**Fact:** Deductions from special education expenditures

> Deductions from Special Education Expenditures
> 1200   Special Education  (federal only)
> 1280   Early Intervention  (state only)

### B27. PDE, Charter School Funding (web page)

- Type: agency document
- Issuing body: PDE
- Date: current page
- URL: https://www.pa.gov/agencies/education/programs-and-services/instruction/elementary-and-secondary-education/charter-schools/charter-school-funding
- Accessed: 2026-12-27
- Pinpoint: page body
- File: b-cs-funding.txt

**Fact:** The resident district pays; subsidy redirection when it does not

> Charter schools do not charge students tuition – they receive the majority of funding from their students' resident school districts. The amount a charter school receives is based upon a statutory funding formula, which requires tuition rates for both nonspecial and special education students.

> Pursuant to Section 1725-A(a)(5) of the Pennsylvania Public School Code, a charter school may ask Pennsylvania's Secretary of Education to redirect a school district's subsidy when the school district fails to pay the charter school for educating resident students. This request must be prepared and submitted in the format required by PDE. Beginning in February 2022, the Consolidated Financial Reporting System (CFRS) is the required platform to be used for a subsidy redirection request.

### B28. House Appropriations Committee, 2024/25 Budget in Depth

- Type: secondary (legislative majority staff)
- Issuing body: House Appropriations Committee (D)
- Date: September 2, 2024
- URL: https://www.houseappropriations.com/files/Documents/2024_%2025%20Budget%20In%20Depth.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 7-8
- File: b-indepth-2024.txt

**Fact:** $100 million cyber charter transition appropriation in 2024-25, 9.2% of 2022-23 cyber tuition

> The 2024/25 budget includes a new $100 million appropriation for cyber charter transition. This appropriation
> provides a prorated reimbursement to school districts based upon their share of cyber charter tuition
> expenditures. In other words, in 2024/25, the state is covering 9.2% of each school district’s 2022/23 cyber
> charter school tuition bill.

**Fact:** Earlier reimbursement eliminated in 2011-12

> Pennsylvania’s previous charter school reimbursement program was eliminated in 2011/12. In its final year, it
> provided a roughly 26% reimbursement, included an equity component, and encompassed brick and mortar
> charter school costs in addition to cyber costs. In 2010/11, the charter school reimbursement appropriation was
> $220 million.

**Fact:** Act 55 of 2024 cyber change and savings

> Act 55 of 2024 reforms the cyber charter school tuition calculation through changes to the special education
> tuition calculation. This reform takes effect January 1, 2025, so it is only in place for half of the 2024/25 school
> year. The full-year savings to school districts are estimated to be $69 million, or about 6% of cyber charter school
> costs.

### B29. PDE, School Code PK-12 Implementation Guide (2025-26 and 2026-27 sections)

- Type: agency document
- Issuing body: PDE
- Date: page includes the October 2026 legislative update
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/school-services/school-code-implementation-guide
- Accessed: 2026-12-27
- Pinpoint: Cyber Charter Funding (section 1725.1-A), Cyber enrollment (section 1723-A)
- File: b-sc-guide.txt

**Fact:** 2025 change (section 1725.1-A), in PDE words

> A cyber charter school student’s school district of residence is responsible for the statutorily set tuition rate.
> The nonspecial education tuition rate is based upon the school district of residence’s selected expenditures per student. Selected expenditures are the total expenditures net of deductions for spending categories that cyber charter schools receive directly (e.g., federal funding), that are accounted for separately (i.e., special education), or that cyber charters are either not responsible for (e.g., pupil transportation) or prohibited from (e.g., pre-kindergarten).
> The changes reduce the cyber charter nonspecial education tuition rate by adding additional spending category deductions for tax assessment and collection services, 60% of student activities, and 60% of operations and maintenance of plant services.
> Nonspecial education cyber charter school costs and cyber charter school ADM are also excluded from the calculation.
> PDE must make redirection payments based upon the most recently available rates required to be posted by the Department.

**Fact:** 2026 change: habitually truant students and cyber enrollment

> Before enrolling a student in a cyber charter school after the school year begins, the cyber charter must confirm the student is not habitually truant and request the student’s attendance/truancy record from the student’s prior school.
> No later than five (5) business days after receiving the cyber charter school's written request, the student's prior school entity or nonpublic school shall provide the cyber charter school with the student's attendance and truancy record.
> A cyber charter school may not enroll a student who is habitually truant during the current school year or receive payment from the student's school district of residence unless a judge determines the transfer is in the educational best interest of the child.

### B30. PDE, Annual Financial Report data: tuition schedule, 2015-16 to 2024-25 (spreadsheet)

- Type: agency document
- Issuing body: PDE
- Date: fiscal years 2024-25 and 2023-24
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/summary-of-afr-data/afr-data-detailed/finances%20afr%20tuitionsched%201516-2425.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheets 2024-25 and 2023-24; statewide total row is the last row of each sheet (500 school districts)
- File: b-afr-tuitionsched.txt

**Fact:** Column headings

> AUN | School District | County | Tuition to Other SDs in the State | Tuition to Brick & Mortar Charter Schools: Nonspecial | Tuition to Cyber Charter Schools: Nonspecial | Tuition to Brick & Mortar Charter Schools: Special | Tuition to Cyber Charter Schools: Special | Tuition to Nonpublic Schools | Tuition to CTCs | Tuition to Higher Ed and Technical Institutes | Tuition to Approved Private Schools | Tuition to PRRIs and Detention Centers | Tuition to Other LEAs

**Fact:** 2024-25 totals (second to fifth figures are: brick-and-mortar nonspecial $1,263,728,563; cyber nonspecial $693,459,808; brick-and-mortar special $722,204,335; cyber special $583,808,131; the first is tuition to other districts)

>  |  |  | 200315244.35999992 | 1263728563.4199998 | 693459808.44999981 | 722204334.82000005 | 583808130.55999994 | 210558926.07000002 | 498167590.50000018 | 27216528.530000009 | 161911780.87000003 | 78019967.789999962 | 69959512.13000001

**Fact:** 2023-24 totals

>  |  |  | 185412561.51000002 | 1171936633.4800003 | 663350461.69999981 | 620070287.65999985 | 556546987.22000003 | 204869819.41 | 510527620.29999977 | 29043156.879999992 | 157057022.06000012 | 67812939.720000029 | 62269767.399999999

**Fact:** Philadelphia 2024-25 row

> 126515001 | Philadelphia City SD | Philadelphia | 51320374.939999998 | 806363077.36000001 | 151901269.99000001 | 409964630.86000001 | 140213733.87 |  | 23511405.960000001 |  | 16171404.58 | 3949920.37 | 4061646.78

### B31. PDE, Pennsylvania Charter School Enrollment 2025-2026 (spreadsheet)

- Type: agency document
- Issuing body: PDE
- Date: October 1, 2025 enrollment
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/instruction/charter-schools/enrollment-data/pennsylvania%20charter%20school%20enrollment%202025-2026.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet LEA
- File: b-cs-enroll-2526.txt
- Note: Counting rows of sheet LEA gives 159 charter schools (CS) with 104,700 students and 14 cyber charter schools with 69,317 students (computed, see below).

**Fact:** Sheet heading and columns

> October 1 Enrollment by LEA
> Year: 2025-2026
> AUN | LEA Name | LEA Type | County | PKA | PKP | PKF | K4A | K4P | K4F | K5A | K5P | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total

### B32. PDE, Public School Enrollment Report 2025-2026 (spreadsheet)

- Type: agency document
- Issuing body: PDE
- Date: October 1, 2025 enrollment
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/data-and-reporting/enrollment/public-school/enrollment%20public%20schools%202025-2026.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet Statewide
- File: b-enroll-public-2526.txt
- Note: Sheet LEA has 499 school district rows (1,486,147 students), 159 charter schools, 14 cyber charters; LEA sums exceed the statewide unique count.

**Fact:** Statewide enrollment 1,669,278

> October 1 Enrollment Statewide by Grade
> Year: 2025-2026
>  | PKH | PKF | K4H | K4F | K5H | K5F | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012 | Total
> Enrollment Total | 633 | 7100 | 599 | 791 | 11709 | 99202 | 117003 | 120493 | 123209 | 128965 | 123997 | 128464 | 129499 | 130639 | 138908 | 135995 | 134428 | 137644 | 1669278

### B33. PDE, Summary of the Governor's Recommended Budget 2025-26

- Type: agency document
- Issuing body: PDE
- Date: 2025
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/education-budget/legislativematerials/2025-26%20education%20summary%20of%20the%20governors%20recommended%20budget.pdf
- Accessed: 2026-12-27
- Pinpoint: introduction
- File: b-pde-gov-budget-2025.txt

**Fact:** 500 school districts and 179 charter and cyber schools (2025)

> students who attend the commonwealth's 500 school districts, 179 charter and cyber schools, and numerous non-public

## 6. Tax credit scholarships (EITC and OSTC)

### B34. DCED, Educational Improvement Tax Credit Program (EITC)

- Type: agency document
- Issuing body: DCED
- Date: current page (2025-26 reporting; income limit as posted)
- URL: https://dced.pa.gov/programs/educational-improvement-tax-credit-program-eitc/
- Accessed: 2026-12-27
- Pinpoint: program overview
- File: b-dced-eitc.txt

**Fact:** Recipients of contributions

> Tax credits to eligible businesses contributing to a Scholarship Organization, an Educational Improvement Organization, and/or a Pre-Kindergarten Scholarship Organization.

**Fact:** Household income limit

> Students are eligible to receive a scholarship if their household’s annual income is no greater than $122,322 plus $21,531 for each dependent member of the household.

**Fact:** Credit rate and per-business maximum

> Tax credits equal to 75 percent of its contribution up to a maximum of $750,000 per taxable year. Can be increased to 90 percent of the contribution, if business agrees to provide same amount for two consecutive tax years. For contributions to Pre-Kindergarten Scholarship Organizations, a business may receive a tax credit equal to 100 percent of the first $10,000 contributed and up to 90 percent of the remaining amount contributed up to a maximum credit of $200,000 annually.

**Fact:** First come, first served until credits are exhausted

> The business application guide explains the process of applying. Tax credit applications will be processed on a first-come, first-served basis by day submitted. All applications received on a specific day will be processed on a random basis before moving on to the next day’s applications. Applications will be approved until the amount of available tax credits is exhausted.

### B35. DCED, Opportunity Scholarship Tax Credit Program (OSTC)

- Type: agency document
- Issuing body: DCED
- Date: current page
- URL: https://dced.pa.gov/programs/opportunity-scholarship-tax-credit-program-ostc/
- Accessed: 2026-12-27
- Pinpoint: program overview
- File: b-dced-ostc.txt

**Fact:** How it works and the low-achieving school definition

>  The program provides tax credits to eligible businesses contributing to an Opportunity Scholarship Organization. Business contributions are then used by Opportunity Scholarship Organizations to provide tuition assistance in the form of scholarships to eligible students residing within the boundaries of a low-achieving school to attend another public school outside of their district or nonpublic school. A low-achieving school is defined as a public elementary or secondary school ranking in the bottom 15 percent of their designation as an elementary or secondary school based upon combined math and reading Pennsylvania System of School Assessment (PSSA) scores.

**Fact:** Income limit and maximum scholarship for 2025-26

>  Students who live within the attendance boundaries of a low-achieving school, as determined by the Pennsylvania Department of Education, are eligible to receive a scholarship if their household’s annual income is no greater than $122,322 plus $21,531 for each dependent member of the household. For the 2025-26 school year, the maximum scholarship award available to non-special education students is $8,500 and the maximum for a special education student is $15,000.

**Fact:** Credit rate and per-business maximum

>  Tax credits may be applied against the tax liability of a business for the tax year in which the contribution was made. The tax credits awarded to businesses will be equal to 75 percent of their contribution amount, which can be increased to 90 percent upon the business committing for two years. The total may not exceed $750,000 per taxable year.

**Fact:** Program funding figure printed on this page ($50 million; conflicts with the HAC cap of $90 million)

>  Tax credits equal to 75 percent of its contribution up to a maximum of $750,000 per taxable year; can be increased to 90 percent of the contribution, if a business agrees to provide same amount for two consecutive tax years. Total program funding is $50 million.

Current caps: see B5 (EITC and OSTC total $680 million in 2025-26) and B8 (2024-25 line-by-line caps). No source opened states caps as amended in 2026.

## 7. Pensions, school construction, intermediate units

### B36. PSERS Board Certifies Decrease in FY 2026-27 Employer Contribution Rate

- Type: agency document
- Issuing body: Public School Employees' Retirement System (PSERS)
- Date: December 12, 2025
- URL: https://www.pa.gov/agencies/psers/newsroom/12122025
- Accessed: 2026-12-27
- Pinpoint: first paragraphs
- File: b-psers-rate.txt

**Fact:** 2026-27 employer contribution rate 33.59%, from 34%

> The ECR for the July 1, 2026 to June 30, 2027 fiscal year will decrease to 33.59%, a 41-basis point decrease from the current rate of 34%, the board’s actuarial firm Gallagher indicated in its December report.

### B37. PSERS, Budget Report to the Appropriations Committees, Fiscal Year 2026-27

- Type: agency document
- Issuing body: PSERS
- Date: early 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/psers/documents/transparency/financial-reports/budgethearing/budget%20hearing%20report%20fy2026-27.pdf
- Accessed: 2026-12-27
- Pinpoint: employer contributions section
- File: b-psers-budget.txt

**Fact:** Rate components

> At its December 2025 meeting, the Board certified the ECR for fiscal year ending June 30, 2027, at
> 33.59%, an employer contribution estimate of $5.664 billion. This rate consists of a 32.52% DB Plan rate,
> 0.51% DC Plan average rate, and 0.56% Premium Assistance rate. The ECR for the fiscal year ending
> June 30, 2026, is 34.00%, which consists of a 32.96% DB Plan rate, 0.42% DC Plan average rate, and

**Fact:** State and employer split: about 55% / 45% (see Conflicts)

> The Commonwealth allocates its contributions to PSERS as part of the Department of Education budget.
> Approximately 55% of the total employer contributions come from the Commonwealth, while employers
> contribute the remaining 45%. Table 3.1 shows the actual amount appropriated by the Commonwealth for

### B38. PDE, School Construction and Facilities (PlanCon)

- Type: agency document
- Issuing body: PDE
- Date: current page
- URL: https://www.pa.gov/agencies/education/programs-and-services/schools/school-construction-improvements-reconfigurations/school-construction-and-facilities-plancon
- Accessed: 2026-12-27
- Pinpoint: notice
- File: b-plancon-page.txt

**Fact:** New PlanCon 2.0 and maintenance applications not accepted for 2026/2027

> Applications for PlanCon 2.0 (under Act 70 of 2019) & the Maintenance Program (under Act 70 of 2019) for the 2026/2027 school year are not being accepted. This does not affect the PDE-2071 Reimbursement Applications for existing projects. ​

### B39. PDE, Summary of the Governor's Recommended Budget 2026-27

- Type: agency document (proposal)
- Issuing body: PDE
- Date: February 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/education-budget/legislativematerials/2026-27%20education%20summary%20of%20the%20governors%20recommended%20budget.pdf
- Accessed: 2026-12-27
- Pinpoint: PlanCon (Authority Rentals), Special Education
- File: b-gov-budget-2026.txt

**Fact:** PlanCon bond authority (Act 25 of 2016) expired June 30, 2025; reimbursements paid from the General Fund

> Since FY 2016-17, PlanCon reimbursements have been wholly or partially funded through the PlanCon
> Bond Projects Fund. This is a special revenue fund created by Act 25 of 2016 for the reimbursement of
> school construction costs from the net proceeds of bonds issued through the Commonwealth Financing
> Authority. The Act authorized up to $2.5 billion in debt to be issued by June 30, 2025. The first bond was
> issued in October 2016, the second in January 2018, and the third in May 2019. The statutory authority to
> issue debt expired on June 30, 2025.
> The recommended appropriation for FY2026-27 assumes that all projected reimbursements due to school
> districts in FY2026-27 will be paid through the General Fund appropriation. No new debt will be needed to
> be issued to fund the remainder of payments through the PlanCon program.

**Fact:** Statutory citation and semi-annual payment

> 24 P.S. § 25-2574
> (C.) DISBURSEMENT CRITERIA (INCLUDING FORMULA)
> PlanCon reimbursements occur via semi-annual payments. The charter school reimbursement payment

**Fact:** Intermediate unit core services funding and other special education set-asides (proposed 2026-27)

> Core Services Funding to Intermediate Units - $86,693,860
> Payments to intermediate units on account of special education services.

### B40. PDE, Manual of Accounting and Financial Reporting (2026)

- Type: agency document
- Issuing body: PDE, Office of the Comptroller
- Date: 2026
- URL: https://www.pa.gov/content/dam/copapwp-pagov/en/education/documents/schools/grants-and-funding/school-finances/comptrollers-office/manual%20of%20accounting.pdf
- Accessed: 2026-12-27
- Pinpoint: Intermediate Units
- File: b-manual-acct.txt

**Fact:** Created by Act 102 of 1970; no taxing power; how they are funded

> Intermediate units (lUs) were created by the Pennsylvania Legislature under Act 102 of 1970 Section
> 901A of the School Code to provide services to school districts. lUs are governed by a board of
> directors whose membership comes from representatives from their member school district board of
> directors.
> Act 102 suggests that IU services include curriculum development and instructional improvement,

**Fact:** Funding sources

> IUs, unlike school districts, are not empowered to levy taxes. Revenue is received from a variety of
> sources: state and federal grants, and fees for services provided to other local education agencies,
> local governments and individuals. Funding for the IU programs of service (those suggested in Act
> 102) is provided by either subsidy withholding from school districts by PDE or by direct payment to the
> IU from the school districts. lUs have the option to charge their member school districts only for
> services that each district requests. When this option is exercised, an IU invoices the school districts
> that elect to receive the service. If a district elects not to receive the service, that district is not charged
> a cost for that particular service.

## 8. Reform history

### B41. Basic Education Funding Commission, Report and Recommendations (2015)

- Type: agency document (legislative commission report)
- Issuing body: Basic Education Funding Commission
- Date: June 2015 (file name dated 061815)
- URL: https://www.houseappropriations.com/files/Documents/ED_BEFC_Final_Report_061815.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 4-5, 18-23
- File: b-befc-2015.txt

**Fact:** Act 51 of 2014 created the commission; 15 hearings

> The Basic Education Funding Commission was established pursuant to Act 51 of 2014 (House Bill
> 1738, prime sponsored by Representative Bernie O’Neill) in order to examine the basic education
> funding formula. The Commission held 15 hearings across the Commonwealth in 2014 and 2015. The
> Commission received testimony from over 110 individuals including superintendents, academics, school

**Fact:** Constitution, 1874 and 1968

> Article III, Section 14 of the Pennsylvania Constitution has often been identified as the locus of
> the state’s, and specifically the General Assembly’s, responsibility to fund a system of public
> education. First adopted in the Constitution of 1874, the General Assembly was to “maintain
> and support a thorough and efficient system of public schools”3 and it was later modified in the
> Constitution of 1968 to read as follows:

**Fact:** Act 580 of 1966: 50 percent state share goal and weighted average daily membership

> Prior to Act 580 of 1966, school districts were reimbursed by the Commonwealth using a
> formula based upon “district teaching units,” comprised of a legislatively determined number of
> pupils. Funding was calculated by multiplying for each district the number of district teaching
> units by a dollar amount fixed by the legislature multiplied by each district’s standard
> reimbursement fraction. The passage of Act 580 of 1966 represented a considerable change in
> the method used to distribute these dollars. Act 580 included language to establish the goal for
> the “State’s share of total reimbursable cost” for school districts at 50 percent. The formula for
> the 1966-1967 year also introduced new components to the formula, such as “Weighted Average
> Daily Membership (WADM),” “Actual Instructional Expense (AIE) per ADM,” and “Aid Ratio.

**Fact:** Act 31 of 1983: ESBE formula and Factor for Educational Expense

> Act 31 ended the state’s 50 percent reimbursement guarantee, which was last reached by the state
> in 1974-1975.5 The act established into law the calculation for the Equalized Subsidy for Basic
> Education (ESBE). ESBE would go on to serve as the basis for school district instructional
> payments for ten years.
> Under ESBE, school districts’ base education subsidies were determined by a new Factor for
> Educational Expense (FEE) set by the General Assembly at $1,650 in Act 31. The formula was
> calculated as follows:

**Fact:** Act 31 minimum increase (hold harmless)

> tax effort, and population per square mile. Importantly, Act 31 included language to guarantee a
> minimum of a two percent increase, which held school districts harmless over their previous
> year’s subsidy regardless of changing enrollment or local wealth.

> year’s subsidy regardless of changing enrollment or local wealth.

**Fact:** Act 85 of 1992 froze the ESBE formula

> The passage of Act 85 of 1992 serves as an important turning point in basic education funding
> from the Commonwealth, most significantly because there were no changes in the components of
> the formula and no additional funding added to the basic education funding line item. Act 85
> froze the provisions of the ESBE formula, as well as the supplements.

**Fact:** 1994-95 to 2007-08: hold harmless plus supplements

> With fiscal year 1994-1995, the basic education formula continued to distribute state dollars
> based on hold harmless funding for school districts with annual increases in the appropriation
> line item driven out through supplements targeted to different school districts. It is important to
> note that with each subsequent year, the supplements for the previous year were built into the
> hold harmless provision. This pattern would continue through fiscal year 2007-2008.

**Fact:** Act 61 of 2008: weighted formula after the Costing Out Study; three of six years funded

> A 2006 Costing Out Study authorized by the General Assembly identified an adequacy funding
> target for each school district. Act 61 established a weighted student funding formula
> incorporating factors for poverty, geographic cost differentials, English Language proficiency,
> special needs and tax effort. The General Assembly approved funding for three years of a
> proposed six year phase in of the new formula designed to address the adequacy gap.

**Fact:** 2011 to 2013 school code acts (Act 24, Act 82, Act 59)

> Act 82 contained the Omnibus School Code amendment in the 2012-2013 fiscal year, which also
> contained the basic education funding formula. The formula provided that the Commonwealth
> would pay each school district an amount equal to the amount paid in the previous fiscal year.

### B42. House Appropriations Committee, Basic Education Funding primer

- Type: secondary (legislative majority staff)
- Issuing body: House Appropriations Committee (D)
- Date: October 2020
- URL: https://www.houseappropriations.com/files/Documents/BEF_Primer_102820.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 2, 4 and footnote
- File: b-bef-primer-2020.txt

**Fact:** 2015 commission recommendation was unanimous; next review timing (Act 30 of 2020)

> In 2015, in accordance with Act 51 of 2014, the Basic Education Funding Commission (BEFC), a bipartisan group
> of members of the General Assembly and administration officials, unanimously recommended a new formula
> based upon the tenets of accountability, transparency, predictability, and equity. Every five years, the BEFC is
> statutorily required to “meet and hold public hearings to review the operation of the basic education funding
> provisions” and issue a new report to the leaders of the General Assembly. The first review by the reconstituted
> BEFC should have occurred between 2019/20 and 2020/21, but Act 30 of 2020 delayed the first meeting until
> July 1, 2022 with the report now due by November 30, 2023.

**Fact:** 1992-93 annual hold harmless and the 2014-15 freeze

> executed in different ways. In Pennsylvania, beginning in 1992/93 and continuing for more than 20 years, “hold-
> harmed” was applied annually – essentially “you get what you got last year, plus ‘x’ amount of this new money.”
> With the adoption of the fair funding formula in 2015/16, Pennsylvania moved away from the annual “hold-
> harmed” policy by freezing the “hold-harmed” guarantee at 2014/15 levels.

**Fact:** Act 35 of 2016 footnote

> 2Act 35 of 2016 provided a $15 million supplemental BEF appropriation for 2015/16 (allocated as base adjustments for Chester-Upland SD and

### B43. House Appropriations Committee, Special Education Funding Commission: Summary of Final Report

- Type: secondary (legislative majority staff summary)
- Issuing body: House Appropriations Committee (D)
- Date: December 13, 2013
- URL: https://www.houseappropriations.com/files/Documents/ED_Special_Ed_Commission_Report_Summary_121313.pdf
- Accessed: 2026-12-27
- Pinpoint: slides 1-6
- File: b-sefc-summary-2013.txt

**Fact:** Commission authorized by Act 3 of 2013; report released December 11, 2013

> Summary of Final Report Released December 11, 2013

> • Authorized by Act 3 of 2013 (HB 2)

**Fact:** Excess cost system before 1991; census system since

> • Excess Cost System
> – Used prior to 1991
> – State paid difference between regular education and actual special education
> student costs
> • Costs increased rapidly; potential incentive for over-identification
> • Census System
> – 1991 to present
> – State assumes 15% of all students are special education and that 1% have
> severe disabilities

### B44. Basic Education Funding Commission, Majority Report (January 11, 2024)

- Type: agency document (legislative commission majority report)
- Issuing body: Basic Education Funding Commission
- Date: January 11, 2024
- URL: https://www.pahouse.com/files/Documents/2024-01-11_023404__MajorityReport.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 1-12; Appendix B
- File: b-beF-majority-2024.txt

**Fact:** Adopted by the commission

> MAJORITY REPORT
> ADOPTED BY
> COMMISSION
> January 11, 2024

**Fact:** Dissenting members acknowledged

> dissent from this report. While we were not able to come to a total agreement on all aspects of the

**Fact:** Act 35 of 2016 established the formula as section 2502.53

> recommended by the original BEFC in 2015 and established as Sec�on 2502.53 of the Public School Code
> by the General Assembly via Act 35 of 2016. The formula applies to a subset of funds appropriated for

**Fact:** Adequacy target method

> 1. Use Pennsylvania’s performance standards25 to ascertain which districts are successful.
> 26
> 2. Use Pennsylvania’s school funding formulas to calculate weighted student counts.
> 27
> 3. Determine what those successful Pennsylvania schools spend28 per weighted student.
> 4. Apply the successful schools’ adequate spending level as a target for all school districts.
> Using this methodology, the median spending by successful schools is $13,704 per weighted student.
> This median figure excludes the model districts that spend more than one standard devia�on above the
> average among the successful schools.

**Fact:** 387 of 500 districts below target; $5.4 billion gap

> A school district’s adequacy target is equal to $13,704 mul�plied by its weighted student count. An
> adequacy gap exists where a school district’s current expenditures are below its adequacy target. Out of
> PA’s 500 school districts, 387, or 77%, have an adequacy gap because they spend below $13,704 per
> weighted student, and the other 113 school districts are currently spending at or above the
> recommended adequacy target. Following this methodology, in total, the statewide adequacy gap is $5.4

**Fact:** Local share and tax equity method

> The Commission recommends two adjustments to any adequacy methodology that is u�lized:
> 1. For school districts with an adequacy gap, set the local share equal to the amount of revenue the
> district would raise if it increased its local tax eﬀort rate to the:
> a. 33rd percen�le local eﬀort rate; or
> b. 66th percen�le local eﬀort rate, if the district has a local capacity above the statewide
> median and experienced 10% or more growth in its average daily membership over the
> past 10 years.
> 2. For all school districts with a local tax eﬀort rate greater than the 66th percen�le, provide a tax
> equity supplement equal to the diﬀerence between the school district’s revenue generated at its
> current local tax eﬀort rate and the revenue it would generate at the 66th percen�le local tax
> eﬀort rate, and mul�ply that diﬀerence by a frac�onal local capacity index.
> 29Just like the

**Fact:** Totals: $291 million local, $5.1 billion state, $955 million tax equity

> school districts enjoy. The methodology referenced above iden�fies a $5.4 billion adequacy gap, of
> which, $291 million is determined to be the local responsibility of low tax eﬀort school districts and $5.1
> billion rests upon the state; an addi�onal $955 million in state investment is iden�fied to provide tax
> equity supplements for high tax eﬀort districts. These investments need to be included in the stable BEF
> base in subsequent years to provide predictability for school districts.

**Fact:** Seven-year phase-in; $871 million first year

> A state investment of this size must be phased in, and the Commission recommends a seven-year period.
> Using the methodology described, this equates to an $871 million adequacy investment in the first year.

**Fact:** BEF formula recommendation

> 1. Reduce the vola�lity in the basic educa�on funding (BEF) formula by using three-year averages
> in certain data elements, lessening the concentrated poverty “cliﬀ,” and rese�ng the base at the
> 2023/24 distribu�on level. Provide at least a $200 million increase through this updated BEF

### B45. City & State Pennsylvania, State panel advances Dem-backed report

- Type: secondary (news)
- Issuing body: City & State Pennsylvania
- Date: January 11, 2024
- URL: https://www.cityandstatepa.com/policy/2024/01/state-panel-advances-dem-backed-report-school-funding-recommendations/393301/
- Accessed: 2026-12-27
- Pinpoint: body
- File: b-cityandstate-befc.txt

**Fact:** 8-7 vote

> The commission voted 8-7 to approve a report presented by state Rep. Mike Sturla, the Democratic co-chair of the commission, which makes eight recommendations for how lawmakers, the governor and the state Board of Education can improve education in the state. 

**Fact:** Who voted how

> With the exception of Democratic state Sen. Lindsey Williams, all Democrats on the commission, including three appointees from Gov. Josh Shapiro’s administration, voted to approve Report #2, while all Republicans voted against it.

**Fact:** Republican report failed 6-6-3

> Prior to the successful vote on Report #2, the committee deadlocked on a separate report, Report #1, which was presented by Republican state Sen. Kristin Phillips-Hill, the commission’s GOP co-chair. The commission failed to approve the report after Democrats voted against the report and three administration appointees abstained from the vote, bringing the final vote to 6-6-3. 

### B46. Senator Kearney statement on the commission vote

- Type: secondary (party caucus)
- Issuing body: Senate Democratic Caucus
- Date: January 12, 2024
- URL: https://pasenate.com/senator-kearney-applauds-basic-education-funding-commissions-vote-to-approve-2024-funding-report/
- Accessed: 2026-12-27
- Pinpoint: first paragraph
- File: b-dems-kearney.txt

**Fact:** Voted 8-7 on January 11

> DELAWARE COUNTY, PA – January 12, 2024 – On January 11, the Basic Education Funding Commission held a hearing and voted 8-7 to approve the 2024 Basic Education Funding Report.

## 10. End of the 2025-26 session and proposals

### B47. WITF / Spotlight PA, As Pennsylvania's legislature wraps up its session

- Type: secondary (news)
- Issuing body: WITF (Spotlight PA)
- Date: October 27, 2026
- URL: https://www.witf.org/2026/10/27/as-pennsylvanias-legislature-wraps-up-its-session-many-bipartisan-bills-are-poised-to-fail/
- Accessed: 2026-12-27
- Pinpoint: body
- File: b-witf.txt

**Fact:** Unfinished bills restart next session

> Post-election, lawmakers have only a handful of voting days on the calendar before the next two-year legislative session begins. While it’s possible they could address some of these issues then, so-called sine die sessions have not recently seen significant action, and any bills that are partially through the process will need to restart next session.

### B48. Pennsylvania Senate Democrats, Post Session Report, November 17, 2026

- Type: secondary (party caucus)
- Issuing body: Senate Democratic Caucus
- Date: November 17, 2026
- URL: https://pasenate.com/post-session-report-tuesday-november-17-2026/
- Accessed: 2026-12-27
- Pinpoint: heading
- File: b-dems-ps-tuesday-november-17.txt

**Fact:** Latest Senate session report in the 2026 list

>  Post Session Report :: Tuesday, November 17, 2026 - Pennsylvania Senate Democrats 

## Computed figures (arithmetic from the sources above; not quoted)

| Figure | Computation | Source |
|---|---|---|
| PA per student, FY2024: local $12,942, state $9,269, federal $2,814, total $25,025 | Table 1 thousands x 1,000 / 1,689,986 | B1 |
| PA shares: local 51.7%, state 37.0%, federal 11.2% | Table 1 | B1 (matches B2) |
| US per student: local $8,954, state $9,651, federal $2,460 | Table 1 / 49,286,224 | B1 |
| 2024-25 charter and cyber tuition, 500 school districts: $3,263,200,837; of which cyber $1,277,267,939 and brick-and-mortar $1,985,932,898 | sum of the four charter columns | B30 |
| 2023-24: $3,011,904,370; cyber $1,219,897,449 (agrees with $1.2 billion in B5) | same | B30 |
| Enrollment, Oct 1 2025: 159 charter schools 104,700; 14 cyber charters 69,317; 499 school districts 1,486,147; 28 intermediate units 11,020 | row counts and sums, sheet LEA | B31, B32 |

## Conflicts

1. Act 1 wage measure period. B15 says the average weekly wage is taken over the preceding 36 months ending December 31. B16 and B17 say the preceding calendar year; B17's own footnote says Act 6 of 2011 changed it to 36 months.
2. 2026-27 and 2025-26 school increases. B6 (July 11, 2026) says a $50 million increase each in Basic and Special Education. B12 and B14 show $58,000,000 and $55,000,000. B14 is the enacted appropriation table.
3. General Fund totals. B6 $50.84 billion (B12 $50.85 billion) against B9 General Fund state funds $50,181,905,000 in the General Appropriations Act alone. 2025-26: $50.09 billion (B5, B7) against $49,423,580,000 (B10). These appear to be different measures; no source opened reconciles them.
4. Adequacy timeline. B5 says nine years on p. 9 and, in the tax equity paragraph on p. 10, "eight-year timeline for paying the adequacy gap."
5. PSERS state share. B5: approximately half. B37: approximately 55%.
6. PSERS appropriation. B37 projects $3.336 billion for 2026-27; B14 enacted $3,361,000,000.
7. Number of charter and cyber schools. B33: 179 (2025). B31 rows: 173 (October 1, 2025).
8. OSTC program size. B35: "Total program funding is $50 million." B8: 2024-25 OSTC cap $90,000,000.
9. Special education tuition. B8 describes replacing the 16% assumption with actual special education membership for charter school students. The 2026 PDE-363 form (B26) still uses 0.16 for brick-and-mortar charters and actual membership only in the cyber computation. Check 24 P.S. 17-1725-A and 1725.1-A.

## Not found

- School District of Philadelphia 2026-27 budget book (amounts by tax for the latest year). The district keeps it on Google Drive; drive.usercontent.google.com disallows automated download in robots.txt, so it was not fetched. Open by hand: https://drive.google.com/drive/folders/1kfGZyzF6I5K0OlohMrvRrvWiyMDJ6xah , folder FY2027, Budget Books, "FY27 Consolidated Budget Book.pdf" (file id 18vGg20cNNd7K_XI6fWVH-f0JYIHLqak0). Guessed FY26 and FY27 file names on cdn.philasd.org returned 404. Latest amounts here: 2024-25 actuals from PDE (B22) and the FY2025 budget projections (B24). https://www.philasd.org/finance/ gives only a 2026-27 total of $4.9 billion revenue (saved as b-phl-budget.txt).
- Text of the Republican report of the 2024 commission (only its failure, in B45).
- The full Special Education Funding Commission report (only the House Appropriations summary, B43).
- Act number of the 2026 School Code bill (HB 1505, PN 3764), and an official text of its contents beyond B29.
- "Act 14 of 1949": no fetched document gives the act number (they say "Public School Code of 1949").
- "Act 35 of 2024": no support found. The 2024 School Code act is Act 55 of 2024 (B8). Act 35 of 2016 is the formula act (B44).
- An official statement of the date the 2025-26 legislative session ended.
- An official list of education finance bills pending at session end; B47 is the only general statement. The Governor's further cyber charter proposal (B4) is a proposal; no source opened shows it enacted.
- EITC and OSTC caps as of 2026-27: no source opened states a 2026 change or confirms none.
- Number of districts that sought exceptions is given for requests approved (10) and preliminary budgets over index (17); B16 does not state a separate count of requests submitted.
- No site refused a request. www.palegis.us, www.legis.state.pa.us and www.pacodeandbulletin.gov were not requested, as instructed.

## Statute text needed

1. Taxpayer Relief Act (Act 1 of 2006, Special Session 1): sections 302, 311, 313, 324, 333(f), (j), (n), and the homestead exclusion and referendum provisions (B15, B20, B21). Also Act 25 of 2011 and the Act 6 of 2011 wage-period change.
2. School Code, charters: 24 P.S. 17-1716-A, 17-1723-A, 17-1725-A, 17-1725.1-A, 17-1748-A.
3. School Code 2599.6, including (a.2), (a.7), (a.8) (Ready to Learn, adequacy, tax equity).
4. School Code 2502.53 (basic education formula) and 2509.5 (special education).
5. School Code 2574 (construction reimbursement) and section 901-A (intermediate units).
6. 2024, 2025 and 2026 School Code acts: Act 55 of 2024, Act 47 of 2025, HB 1505 of 2026 (act number and contents).
7. Public School Code of 1949 (to confirm "Act 14").
8. Local taxes: Local Tax Enabling Act (Act 511 of 1965), Sterling Act (1932) and the 1963 "Little Sterling Act".
9. EITC and OSTC: the Tax Reform Code article and current caps.
10. PSERS: the Retirement Code provision on the Commonwealth's reimbursement of employer contributions.

# Part C: courts

Gathered 2026-12-27. Quotes are verbatim from the saved texts. Text in the "Case data" and "Note" lines is the researcher's summary and is not a quote. Page numbers: HCAP star pages (*419) for reporter cases; slip-opinion page numbers for pacourts.us PDFs.

Note on access: static.case.law's robots.txt reads "Disallow: /". It was used only because the task and the owner's standing rule allow it for opinions (C1, C2, C3, C4, C11, C12, C13).

## Earlier school funding cases

### C1. Danson v. Casey (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: March 14, 1979 (argued May 23, 1978; rehearing denied April 13, 1979)
- URL: https://static.case.law/pa/484/html/0415-01.html (accessed 2026-12-27)
- Pinpoint: 484 Pa. 415, 399 A.2d 360; pages *418-*429
- Case data: author Roberts, J. Appellants: parents of Philadelphia public school children and the School District of Philadelphia, against the State Treasurer and Secretary of Education. Pomeroy did not participate; Manderino dissented, joined by Nix. Result: dismissal affirmed. Funding effect: none; the statutory system stayed.
- File: source-text/c-pa-484.txt

**Fact:** Who sued and what they claimed (*418-*419)
> Appellants allege that because the Philadelphia School District has and can expect to have inadequate revenues, the statutory system by which the School District of Philadelphia is funded violates Article III, section 321 and Article *419Ill, section 142 of the Pennsylvania Constitution. Appellants, the School District of Philadelphia and parents of children attending Philadelphia public schools, filed a Petition for Review in Commonwealth Court in April 1977.

**Fact:** The merits claim (*420)
> Appellants’ constitutional challenge to the state financing system is broad and general. They do not purport to challenge any particular portion of either the state subsidy or local taxation aspects of the scheme. Instead, appellants’ basic constitutional claim is that, viewed as a whole, the Pennsylvania system of school financing fails to provide Philadelphia’s public school children with a thorough and efficient education and denies them equal educational opportunity solely because of their residence in the School District of Philadelphia.

**Fact:** Disposition (*420)
> When viewed in this light it is clear that appellants have failed to state a justiciable cause of action. We therefore affirm the decree of Commonwealth Court dismissing the action.

**Fact:** Text of article III, section 14 as quoted (footnote 2; "Ill" is the scan's rendering of "III")
> . Pa.Const., art. Ill, § 14 provides: “The General Assembly shall provide for the maintenance and support of a thorough and efficient system of public education to serve the needs of the Commonwealth.”

**Fact:** Courts cannot set a manageable standard short of equal dollars (*427)
> *427Even were this Court to attempt to define the specific components of a “thorough and efficient education” in a manner which would foresee the needs of the future, the only judicially manageable standard this Court could adopt would be the rigid rule that each pupil must receive the same dollar expenditures. Even appellants recognize, however, that expenditures are not the exclusive yardstick of educational quality, or even of educational quantity. It must indeed be obvious that the same total educational and administrative expenditures by two school districts do not necessarily produce identical educational services. The educational product is dependent upon many factors, including the wisdom of the expenditures as well as the efficiency and economy with which available resources are utilized.

**Fact:** Uniformity: the framers rejected it in favor of local control (*427)
> In originally adopting the “thorough and efficient” amendment to the Pennsylvania Constitution of 1873, the framers considered and rejected the possibility of specifically requiring the Commonwealth’s system of education be uniform. II Debates of the Convention to Amend the Constitution of Pennsylvania, 422-26 (1873). Instead, the framers endorsed the concept of local control to meet diverse local needs and took notice of the right of local communities to utilize local tax revenues to expand educational programs subsidized by the state.

**Fact:** Holding on article III, section 14 (*427-*428)
> Nor is uniformity required by Article III, section 14. As long as the legislative scheme for financing public education “has a reasonable relation” to “[providing] for the maintenance and support of a thorough and efficient system of public schools,” Teachers Tenure Act Cases, 329 Pa. at 224, 197 A. at 352, the General Assembly has fulfilled its constitutional duty to the public school students of Philadelphia. The Legislature has enacted a financing scheme reasonably related to maintenance and support of a system of public education in the Commonwealth of Pennsylvania. The framework is neutral with regard to the School District *428of Philadelphia and provides it with its fair share of state subsidy funds.

**Fact:** Closing statement (*429)
> This Court, however, may not abrogate or intrude upon the lawfully enacted scheme by which public education is funded, not only in Philadelphia, but throughout the Commonwealth.

### C2. Marrero v. Commonwealth (Commonwealth Court) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Commonwealth Court of Pennsylvania (en banc)
- Date: March 2, 1998
- URL: https://static.case.law/a2d/709/html/0956-01.html (accessed 2026-12-27)
- Pinpoint: 709 A.2d 956; pages *959-*967
- Case data: author Kelley, J.; President Judge Colins concurred; Pellegrini, J. dissented; panel of six. Petitioners included the City and School District of Philadelphia. Result: petition dismissed with prejudice as nonjusticiable.
- File: source-text/c-a2d-709.txt

**Fact:** Holding (*966)
> In light of the foregoing, it is clear that we are unable to grant the requested relief as this matter is nonjusticiable.

**Fact:** Order
> AND NOW, this 2nd day of March, 1998, the preliminary objections of the Executive Branch Respondents and the Legislative Branch Respondents raising the issue of jus-ticiability, and the preliminary objection of the Executive Branch raising the issue of the correct styling of the instant petition for review are sustained, and the Petitioners’ petition for review in the nature of a complaint for declaratory judgment is dismissed with prejudice.

**Fact:** Dissent (Pellegrini, J.)
> I respectfully dissent from the majority’s decision that the allegations raised by the School District are non-justiciable. The School District alleges that the Commonwealth has failed to provide for a “thorough and efficient system” of education as required by Article 3, Section 14 of the Pennsylvania Constitution. One of the duties of the judiciary is to ensure that the government functions within the bounds of the Constitution. See Pennsylvania AFL-CIO v. Commonwealth, 691 A.2d 1023 (Pa.Cmwlth.1997). Because this case involves questions as to whether the General Assembly carried out its constitutional mandates, I believe it is justiciable.

### C3. Marrero v. Commonwealth (Supreme Court) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: October 1, 1999 (submitted December 3, 1998)
- URL: https://static.case.law/pa/559/html/0014-01.html (accessed 2026-12-27)
- Pinpoint: 559 Pa. 14, 739 A.2d 110; pages *15-*20
- Case data: author Flaherty, C.J.; panel of seven; Zappala, Cappy and Nigro concurred in the result. Result: affirmed. Funding effect: none; the funding challenge was not heard on the merits.
- File: source-text/c-pa-559.txt

**Fact:** Who sued and the claim (*15)
> Appellants, the City of Philadelphia, the School District of Philadelphia, Aspira, Inc., the Philadelphia branch of the NAACP, and students and parents in the school district, claimed, in substance, that the General Assembly violated the Pennsylvania Constitution by failing to provide adequate funding for the Philadelphia School District in violation of Article III, section 14 of the constitution which obligates the General Assembly to “provide for the maintenance and support of a thorough and efficient system of public education.”

**Fact:** Issue (*16)
> The sole issue is whether Commonwealth Court committed a variety of errors in dismissing appellants’ claims due to nonjusticiability.

**Fact:** Lower court standard the Supreme Court repeated (quoting Marrero, 709 A.2d at 965-66) (*20)
> Thus, this court will not inquire into the reason, wisdom, or expediency of the legislative policy with regard to education, nor any matters relating to legislative determinations of school policy or the scope of educational activity. In short, as the Supreme Court was unable to judicially define what constitutes a “normal program of educational services” in Danson, this court is likewise unable to judicially define what constitutes an “adequate” education or what funds are “adequate” to support such a program. These are matters which are exclusively within the purview of the General Assembly’s powers, and they are not subject to intervention by the judicial branch of our government.

**Fact:** Holding: affirmed (*20)
> The foregoing summary of the rationale of Commonwealth Court discloses no error, but rather a conscientious adherence to precedent which forecloses the relief sought by appellants. The judgment of Commonwealth Court will be affirmed.

**Fact:** Concurrence in the result
> Justices ZAPPALA, GAPPY and NIGRO concur in the result.

### C4. Pennsylvania Ass'n of Rural and Small Schools v. Ridge (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: October 1, 1999
- URL: https://static.case.law/a2d/737/html/0246-02.html (accessed 2026-12-27)
- Pinpoint: 737 A.2d 246-247 (per curiam order)
- Case data: per curiam; Commonwealth Court order affirmed, no opinion. Below: No. 11 M.D. 1991, unreported single-judge opinion of Judge Pellegrini filed July 9, 1998 (not obtained, see Not found). This source does not state what the Commonwealth Court held. Funding effect: none stated.
- File: source-text/c-a2d-737.txt

**Fact:** Petitioners and respondents (opening of the caption)
> PENNSYLVANIA ASSOCIATION OF RURAL AND SMALL SCHOOLS; Clairton City School District;

**Fact:** Entire order
> AND NOW, this 1st day October, 1999 the order of the Commonwealth Court is affirmed.

## William Penn School District v. Pennsylvania Department of Education (No. 587 M.D. 2014)

### C5. William Penn, Commonwealth Court dismissal (2015)

- Type: court opinion
- Issuing body: Commonwealth Court of Pennsylvania (en banc)
- Date: April 21, 2015 (argued March 11, 2015)
- URL: https://www.pacourts.us/assets/opinions/Commonwealth/out/587MD14_4-21-15.pdf (accessed 2026-12-27)
- Pinpoint: 114 A.3d 456 (cite as given in C7 and C8); slip op. pp. 11-13
- Case data: author Pellegrini, P.J. The Supreme Court (C7, p. 30) calls it a unanimous, published decision. Result: petition dismissed. Reversed in 2017 (C7).
- File: source-text/c-williampenn-cmwlth-2015.txt

**Fact:** Why it dismissed (slip op. pp. 11-13)
> This Court can no more determine what level of annual funding would be sufficient for each student in each district in the statewide system to achieve the required proficiencies than the Supreme Court was able to determine what constitutes an “adequate” education or what level of funding would be “adequate” for each student in such a system in Marrero II or Danson. This is a legislative policy determination14 that has been solely committed to the General Assembly under Article 3, Section 14. Accordingly because Marrero II and Danson preclude our review of Petitioners’ claims in this matter as nonjusticiable political questions and require the grant of Respondents’ first preliminary objections, 15 the preliminary objections of the Executive Branch Respondents and the Legislative Branch Respondents are sustained and Petitioners’ petition for review is dismissed.

### C6. William Penn, Commonwealth Court on remand (2018)

- Type: court opinion
- Issuing body: Commonwealth Court of Pennsylvania
- Date: May 7, 2018 (argued March 7, 2018); not reported
- URL: https://www.pacourts.us/assets/opinions/Commonwealth/out/587MD14_5-7-18.pdf (accessed 2026-12-27)
- Pinpoint: slip op. p. 2 (PDF page 3)
- Case data: author Simpson, J. Later order of August 20, 2018 denied the mootness application (recited in C8; the order PDF is a scan and is not quoted).
- File: source-text/c-williampenn-cmwlth-2018-05-07.txt

**Fact:** Ruling: preliminary objections overruled, mootness deferred
> Before this Court, on remand from our Supreme Court, are preliminary objections to a petition for review filed in this Court’s original jurisdiction. As explained below, we overrule the preliminary objections.1 Also before us is an application for dismissal filed by Respondent Joseph B. Scarnati III, President Pro-Tempore of the Pennsylvania Senate, contending the claims in the petition for review are moot. As explained in more detail below, we defer ruling on the application for dismissal, pending further development of the pleadings or the record.

### C7. William Penn, Supreme Court of Pennsylvania (2017)

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: September 28, 2017 (argued September 13, 2016)
- URL: https://www.pacourts.us/assets/opinions/Supreme/out/J-82-2016mo.pdf (accessed 2026-12-27)
- Pinpoint: 170 A.3d 414 (cite as given in C8); No. 46 MAP 2015; slip op. [J-82-2016] pp. 1-86
- Case data: author Wecht, J., joined by Todd, Donohue, Dougherty and Mundy (5-2). Saylor, C.J. and Baer, J. dissented; Dougherty also concurred (the separate opinions were not read). Result: reversed and remanded. Funding effect: no money ordered and no merits ruling; the funding claims could go to trial.
- File: source-text/c-williampenn-pa-2017.txt

**Fact:** The claim (p. 2)
> Appellant-Petitioners in this case are school districts, individuals, and groups with an interest in the quality of public education in Pennsylvania. They contend that the General Assembly and other Respondents collectively have failed to live up to the mandate, embodied in our Constitution’s Education Clause, that the General Assembly “provide for the maintenance and support of a thorough and efficient system of public education.”

**Fact:** Text of article III, section 14 as quoted (p. 2 n.2)
> See PA. CONST. art. III, § 14 (“The General Assembly shall provide for the maintenance and support of a thorough and efficient system of public education to serve the needs of the Commonwealth.”).

**Fact:** Equal protection theory (p. 28)
> In their second count, Petitioners assert that Respondents have violated equal protection principles under Article III, Section 32 of the Pennsylvania Constitution. They aver that education is a fundamental right, triggering strict scrutiny of the disadvantageous classification reflected in the disparity of educational resources at the disposal of low and high-wealth districts.

**Fact:** Mootness: Act 35 (the 2016 formula) did not moot the case (p. 35)
> Changes in the formula do not render the questions presented moot, nor do they materially affect the substance of our ruling in the case’s present posture.

**Fact:** Danson and local control (p. 46 n.40)
> Furthermore, recitations of the need for local control cannot relieve the General Assembly of its exclusive obligation under the Education Clause.

**Fact:** Criticism of the earlier line of cases (sentence opening; continues on the next page)
> We find irreconcilable deficiencies in the rigor, clarity, and consistency of the line

**Fact:** Holding on justiciability of the Education Clause claim; earlier cases yield (p. 84. This is the operative wording; the opinion does not say "Danson and Marrero are overruled" in the passages quoted)
> We hold that our Education Clause, viewed in the overarching context of our cases taking up the question of abstention from political questions, compels the same result. To the extent our prior cases suggest a contrary result, they must yield.

**Fact:** Holding on equal protection (p. 83)
> For the foregoing reasons, we hold that the Commonwealth Court erred in determining that Petitioners’ equal protection claim presented a non-justiciable political question. Viewed as necessarily derivative of Petitioners’ Education Clause claim, Petitioners’ equal protection claim is justiciable for the reasons set forth above.

**Fact:** Right to education left open (p. 83)
> We decline at this time to address what individual right to education Petitioners may have, and concomitantly what level of scrutiny should apply to Petitioners’ claims, as these issues lie outside the ambit of the justiciability question we are called upon to answer here. It suffices at this time to note that our prior precedent is inconclusive. We intend only to dispel any notion that our decision in Marrero II resolved the question as a matter of law.

**Fact:** Order and vote (p. 86)
> The Commonwealth Court’s order sustaining the Commonwealth’s preliminary objections is reversed. This case is remanded for further proceedings consistent with this Opinion. Justices Todd, Donohue, Dougherty and Mundy join the opinion. Justice Dougherty files a concurring opinion. Chief Justice Saylor files a dissenting opinion. Justice Baer files a dissenting opinion.

### C8. William Penn, trial decision and order (February 7, 2023)

- Type: court opinion
- Issuing body: Commonwealth Court of Pennsylvania, President Judge Renée Cohn Jubelirer (single judge)
- Date: February 7, 2023
- URL: https://www.pacourts.us/assets/opinions/Commonwealth/out/587MD14(2)_4-17-23.pdf (accessed 2026-12-27)
- Pinpoint: 294 A.3d 537 (cite as given in C20); No. 587 M.D. 2014; slip op. pp. 1-778 plus order
- Case data: Petitioners are six school districts (Greater Johnstown, Lancaster, Panther Valley, Shenandoah Valley, Wilkes-Barre Area, William Penn), parents and students, PARSS and the NAACP-Pennsylvania State Conference. Respondents: Department of Education, Governor, Secretary of Education, Speaker of the House, President pro tempore of the Senate, State Board of Education; Rep. Cutler intervened after trial. The pacourts file name carries the date 4-17-23; the document is stamped FILED February 7, 2023.
- File: source-text/c-williampenn-cmwlth-2023-02-07.txt

**Fact:** Trial (p. 3)
> Finally, on November 12, 2021, the Court heard the parties’ opening statements. Over the course of 49 days, dozens of witnesses testified live, and numerous others testified via deposition. The trial transcript alone spans over 15,000 pages. In addition, nearly 1,700 exhibits were admitted into the record.

**Fact:** Parties: the organizations (footnote 4)
> Organizational Petitioners are the Pennsylvania Association of Rural and Small Schools and the NAACP-Pennsylvania State Conference.

**Fact:** Finding: the standard (pp. 773-774; breaks off at a footnote and page turn, and ends "public education" on p. 774)
> Upon consideration of the plain language of the Education Clause, “as understood by the people when they voted on its adoption,” Robinson Township, 83 A.3d at 943, the Court concludes it requires that every student receive a meaningful opportunity to succeed academically, socially, and civically, which requires that all students have access to a comprehensive, effective, and contemporary system of

**Fact:** Finding: inputs (p. 774)
> The findings regarding inputs, such as funding, courses, curricula and programs, staffing, facilities, and instrumentalities of learning, demonstrate manifest deficiencies between low-wealth districts, such as Petitioner Districts, and their more affluent counterparts.

**Fact:** Holding: Education Clause violated (pp. 774-775)
> Accordingly, the Court concludes Petitioners satisfied their burden of establishing the Education Clause was clearly, palpably, and plainly violated because of a failure to provide all students with access to a comprehensive, effective, and contemporary system of public education that will give them a meaningful opportunity to succeed academically, socially, and civically.

**Fact:** Holding: fundamental right (p. 775)
> Based upon the plain language of the Constitution and the history of the Education Clause, this Court concludes the right to public education is a fundamental right explicitly and/or implicitly derived from the Pennsylvania Constitution.

**Fact:** Standard of review and equal protection holding (p. 775)
> Finally, the Court interpreted and applied the Equal Protection Clause to the credited facts in this case. Applying strict scrutiny, the Court concludes Petitioners have established an equal protection violation. No compelling government purpose has been espoused for the disparities identified between low-wealth and high-wealth school districts. Even applying the less stringent intermediate or rational basis scrutiny, the Court would conclude that there is no rational basis for such disparities.

**Fact:** Local control rejected as a justification (pp. 770-771)
> The sole reason proffered by Legislative Respondents to justify the classification is that the current system promotes local control.124 This Court, much like the Pennsylvania Supreme Court and numerous other courts across the nation, is not persuaded that this is a compelling government interest that justifies the distinction.

**Fact:** Finding: cause of the disparity (p. 769)
> This disparity is the result of a funding system that is heavily dependent on local tax revenue, which benefits students in high-wealth districts. (FOF ¶¶ 293, 295, 379.) It is also impacted by a funding formula that does not adequately take into account student needs, which are generally higher in low-wealth districts.

**Fact:** Finding: inadequate funding in low-wealth districts (pp. 678-679)
> The Court finds the Costing Out Study, the subsequent calculation of adequacy targets and shortfalls, the BEF Commission, the Fair Funding Formula, and the Level Up Formula, all credibly establish the existence of inadequate education funding in low wealth districts like Petitioners, a situation known to the Legislature.

**Fact:** Dollar figures: a finding about testimony, not an order (FOF ¶ 1894)
> According to Dr. Kelly, in 2010-11, when the Department calculated this adequacy shortfall for the final time, school districts had a collective adequacy shortfall of $4.5 billion, with an outstanding state target of $2.4 billion.

**Fact:** Expert shortfall of $4.6 billion (petitioners' witness) (FOF ¶ 1895, p. 426)
> For 2018-19, those calculations demonstrate that 428 of the Commonwealth’s school districts, representing 86% of the Commonwealth’s students, have an adequacy shortfall, and this shortfall totals $4.6 billion.

**Fact:** The court discounted that figure (p. 679)
> Similarly, Dr. Kelly’s calculated $4+ billion shortfall, which is premised on the relevance and accuracy of the Costing Out Study’s shortfall, suffers from the same limitations. While the Court questions the current relevance of the figures from the original Costing Out Study and, therefore, Dr. Kelly’s calculations based on those figures, it does accept the overarching principle that more equitable resources, whether monetary or otherwise, are needed, as will be seen in the discussion of other inputs and outputs.

**Fact:** Remedy left to the other branches (pp. 775-776)
> Therefore, it seems only reasonable to allow Respondents, comprised of the Executive and Legislative branches of government and administrative agencies with expertise in the field of education, the first opportunity, in conjunction with Petitioners, to devise a plan to address the constitutional deficiencies identified herein.

**Fact:** No particular reform or money-only reform required (p. 776)
> Nothing in the foregoing opinion undermines the ability of the General Assembly to continue providing local control to school boards or infringes on any of the sister branches of government’s authority. Nor does it require reform to be entirely financial.

**Fact:** Order, declarations 1-3 (Order)
> Petitioners’ Petition for Review is GRANTED. The Court DECLARES as follows: 1. The Education Clause, article III, section 14 of the Pennsylvania Constitution, requires that every student receive a meaningful opportunity to succeed academically, socially, and civically, which requires that all students have access to a comprehensive, effective, and contemporary system of public education; 2. Respondents have not fulfilled their obligations to all children under the Education Clause in violation of the rights of Petitioners; 3. Education is a fundamental right guaranteed by the Pennsylvania Constitution to all school-age children residing in the Commonwealth;

**Fact:** Order, declarations 4-6 (Order)
> 4. Article III, section 32 of the Pennsylvania Constitution imposes upon Respondents an obligation to provide a system of public education that does not discriminate against students based on the level of income and value of taxable property in their school districts; 5. Students who reside in school districts with low property values and incomes are deprived of the same opportunities and resources as students who reside in school districts with high property values and incomes; 6. The disparity among school districts with high property values and incomes and school districts with low property values and incomes is not justified by any compelling government interest nor is it rationally related to any legitimate government objective; and

**Fact:** Order, declaration 7
> 7. As a result of these disparities, Petitioners and students attending low- wealth districts are being deprived of equal protection of law.

**Fact:** No money damages (Order n.1)
> As the Court is not awarding monetary damages, the claim is dismissed as moot without prejudice to raise in the future, if necessary.

Note (researcher's reading of the three-page order): it grants the petition and makes seven declarations. It names no dollar amount, no deadline, no formula, no injunction, and does not retain jurisdiction.

### C9. William Penn, post-trial opinion and judgment (June 21, 2023)

- Type: court opinion
- Issuing body: Commonwealth Court of Pennsylvania (Cohn Jubelirer, P.J.)
- Date: June 21, 2023 (argued May 22, 2023); not reported
- URL: https://www.pacourts.us/Storage/media/pdfs/20230622/171606-june21,2023-opinion.pdf (accessed 2026-12-27)
- Pinpoint: slip op. pp. 1-13 and order
- Case data: post-trial motion filed by Sen. Ward and Rep. Cutler. Result: denied; judgment entered for petitioners.
- File: source-text/c-williampenn-cmwlth-2023-06-21.txt

**Fact:** Court gave respondents first discretion on remedy (p. 11)
> The Court reiterates, as it stated in its Opinion, (Op. at 775-76), that it has given Respondents broad discretion, in the first instance, to fashion an appropriate remedy, thereby seeking to respect the separation of powers while simultaneously seeking to fulfill the Court’s obligation to ensure constitutional compliance.

**Fact:** What the court tasked respondents to do (p. 13)
> Having faced the “formidable challenge” given to the Court by the Supreme Court head on, this Court now tasks Respondents with the challenge of delivering a system of public education that the Pennsylvania Constitution requires – one that provides for every student to receive a meaningful opportunity to succeed academically, socially, and civically, which requires that all students have access to a comprehensive, effective, and contemporary system of public education.

**Fact:** Districts may spend more (p. 9)
> nothing in the Court’s order is intended to prevent districts or parents from providing more for their children. Rather, the Court’s Order requires that the General Assembly must ensure that every child is provided the constitutional minimum – “a meaningful opportunity to succeed academically, socially, and civically.”

**Fact:** Order
> NOW, June 21, 2023, the Joint Application in the Nature of a Motion for Post- Trial Relief is DENIED, and judgment is entered in favor of Petitioners.

### C10. Joint statement: legislative leaders will not appeal

- Type: secondary (petitioners' counsel)
- Issuing body: Public Interest Law Center, Education Law Center-PA and O'Melveny
- Date: July 24, 2023
- URL: https://pubintlaw.org/cases-and-projects/legislative-leaders-will-not-appeal-to-the-pa-supreme-court-in-the-school-funding-lawsuit/ (accessed 2026-12-27)
- Pinpoint: whole page
- Note: no court document recording finality was found. Finality rests on this counsel statement; the page also reports that leaders Cutler and Ward did not appeal and does not mention other respondents.
- File: source-text/c-pilc-no-appeal-2023-07-24.txt

**Fact:** No appeal; final
> July 24, 2023 – House Minority Leader Bryan Cutler and Senate President Pro Tempore Kim Ward will not appeal Commonwealth Court’s decision finding that Pennsylvania’s public school funding system violates the state constitution. The deadline was Friday, July 21 at midnight. With the decision by legislative leaders not to appeal the comprehensive, decisive Feb. 7 school funding order, the decision is now final and there is no excuse for state lawmakers to delay action any further.

## Property tax, charter and Philadelphia cases

### C11. Valley Forge Towers Apartments N, LP v. Upper Merion Area School District (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: July 5, 2017
- URL: https://static.case.law/a3d/163/html/0962-02.html (accessed 2026-12-27)
- Pinpoint: 163 A.3d 962; pages *975-*979
- Case data: author Saylor, C.J.; Baer, Todd, Donohue, Dougherty, Wecht and Mundy joined (unanimous). Result: reversed and remanded on preliminary objections. Funding effect: limits how a school district may pick assessments to appeal to raise property tax revenue; no state aid effect.
- File: source-text/c-a3d-163.txt

**Fact:** Principles (*975)
> First, all property in a taxing district is a single class, and, as a consequence, the Uniformity Clause does not permit the government, including taxing authorities, to treat different property sub-classifications in a disparate manner.

**Fact:** Holding (*978)
> it follows that a taxing authority is not permitted to implement a program of only appealing the assessments of one sub-classification of properties, where that sub-classification is drawn according to property type—that is, its use as commercial, apartment complex, single-family residential, industrial, or the like.

**Fact:** Limit of the holding (*980)
> Our task is limited to enforcing the constitutional boundaries of any such approach, and our holding here is limited to the conclusion that the appeal policy Appellants have alleged—in terms of its classification of properties by type and/or the residency status of their owners—transgresses those boundaries. Accordingly, Appellants’ complaint sets forth a valid claim that the School District’s appeal policy violates the Uniformity Clause.

**Fact:** Disposition
> For the reasons given above, the School District’s preliminary objections should not have been sustained. The order of the Commonwealth Court is accordingly reversed and the matter is remanded for further proceedings.

### C12. West Philadelphia Achievement Charter Elementary School v. School District of Philadelphia (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: February 16, 2016
- URL: https://static.case.law/a3d/132/html/0957-01.html (accessed 2026-12-27)
- Pinpoint: 132 A.3d 957
- Case data: author Saylor, C.J., joined by Todd, Dougherty and Wecht; Baer dissented, joined by Donohue; Eakin did not participate (4-2). Funding effect: the School Reform Commission's suspensions of School Code provisions under section 696(i)(3), including the one ending direct Department of Education payments to charter schools, were declared void.
- File: source-text/c-a3d-132.txt

**Fact:** One suspension at issue concerned charter funding
> Finally, SRC-2013-1 eliminated the ability of charter schools to receive funding for enrolled students directly from the Department of Education. To achieve this, SRC-2013-1 suspended Section 17-1725-A(a)(5) and all associated regulations.

**Fact:** Holding and relief
> In summary, we hold that Section 696(i)(3) of the School Code, 24 P.S. § 6-696(i)(3), is unconstitutional as it violates the non-delegation rule of Article II, Section 1. Accordingly Respondents’ actions taken pursuant to that provision are null and void, and Respondents are permanently enjoined from taking further action under the authority it confers.

### C13. Slippery Rock Area School District v. Pennsylvania Cyber Charter School (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: November 23, 2011
- URL: https://static.case.law/a3d/31/html/0657-01.html (accessed 2026-12-27)
- Pinpoint: 31 A.3d 657; pages *666-*667
- Case data: author Orie Melvin, J., joined by Castille, C.J., Eakin, Baer, Todd and McCaffery (Saylor's position was not checked). Result: reversed. Funding effect: a district that does not offer 4-year-old kindergarten does not pay a cyber charter for it.
- File: source-text/c-a3d-31.txt

**Fact:** Holding
> For the reasons that follow, we conclude that the school district is not required to fund the program. Accordingly, we reverse the order of the Commonwealth Court.

**Fact:** Rule on conflicts (*666)
> When faced with such a conflict, we hold that the cyber charter school is bound by the policy of the school district in which the student resides. Our holding is guided by the recognition that the district’s funding obligation is inextricably linked to its duty to provide a public education.

### C20. Warren v. Commonwealth (used only for the William Penn reporter citation and a 2026 description of its relief)

- Type: court opinion (different subject: indigent defense; plurality and separate opinions)
- Issuing body: Commonwealth Court of Pennsylvania, No. 309 M.D. 2024
- Date: September 21, 2026
- URL: https://www.pacourts.us/assets/opinions/Commonwealth/out/309MD24_9-21-26.pdf (accessed 2026-12-27)
- Pinpoint: PDF page 96; concurring and dissenting opinion of Wolf, J.
- File: source-text/c-warren-cmwlth-2026.txt

**Fact:** William Penn cite and that it issued declaratory relief only
> William Penn School District v. Pennsylvania Department of Education, 294 A.3d 537 (Pa. Cmwlth. 2023)—this Court’s landmark education funding case—where we issued declaratory relief following trial but declined to direct specific appropriations, which afforded the Commonwealth respondents time to act consistently with this Court’s declarations.

### C14. Downingtown Area School District v. Chester County Board of Assessment Appeals

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: May 19, 2026 (argued September 11, 2025)
- URL: https://www.pacourts.us/assets/opinions/Supreme/out/J-72B-2025mo%20-%20106787412358990462.pdf (accessed 2026-12-27)
- Pinpoint: Nos. 45 and 46 MAP 2024; slip op. [J-72A-2025 and J-72B-2025] pp. 1-36
- Case data: author Mundy, J., joined by Wecht, Brobson and McCaffery (4-3); dissents by Donohue (with Todd, C.J., and Dougherty) and Dougherty (with Todd and Donohue). Result: Commonwealth Court judgment vacated, remanded; other preserved issues still open there. Funding effect: districts may use a revenue threshold, applied without regard to property type, to choose assessment appeals.
- File: source-text/c-downingtown-pa-2026.txt

**Fact:** The policy (p. 2)
> The parcels are located within appellant Downingtown Area School District, which has a policy under which it only appeals property assessments that may result in additional tax revenues of at least $10,000 per annum. The policy does not limit the number of appeals the School District may lodge in each tax year, and it instructs the district to appeal without regard for the type or use of the parcel.

**Fact:** Article VIII, section 1 as quoted (p. 5)
> the exercise of that discretion is limited by the Uniformity Clause, which states: All taxes shall be uniform, upon the same class of subjects, within the territorial limits of the authority levying the tax, and shall be levied and collected under general laws. PA. CONST. art. VIII, § 1.

**Fact:** Holding (p. 34)
> We held in Part III above that a taxing district’s policy, pursuant to which it appeals the most nonuniform properties as measured by their tax-liability deficit without regard to property type, usage, or owner residency status, enhances uniformity and is permissible under the Uniformity Clause.

**Fact:** Disposition (p. 35)
> Accordingly, the judgment of the Commonwealth Court is vacated, and the matter is remanded to that court for further proceedings consistent with this opinion.

**Fact:** Vote (p. 36)
> Justices Wecht, Brobson and McCaffery join the opinion. Justice Donohue files a dissenting opinion in which Chief Justice Todd and Justice Dougherty join. Justice Dougherty files a dissenting opinion in which Chief Justice Todd and Justice Donohue join.

### C15. Bell v. Wilkinsburg School District

- Type: court opinion
- Issuing body: Supreme Court of Pennsylvania
- Date: January 21, 2026 (argued April 10, 2025)
- URL: https://www.pacourts.us/assets/opinions/Supreme/out/J-30-2025mo%20-%20106650048343948561.pdf (accessed 2026-12-27)
- Pinpoint: No. 23 WAP 2024; slip op. [J-30-2025] pp. 1-21
- Case data: author Dougherty, J., joined by Todd, C.J., Donohue, Wecht and McCaffery; Mundy dissented; Brobson did not participate (5-1). Result: affirmed. Funding effect: transportation cost only; minor for a funding page.
- File: source-text/c-bell-pa-2026.txt

**Fact:** Holding (p. 1)
> In this appeal we are tasked with determining whether Section 1726-A(a) of the Charter School Law (“CSL”), 24 P.S. §17-1726-A(a), 1 permits a school district to furnish different modes of free transportation to students enrolled in public charter schools than to students attending traditional public schools. Consistent with the unambiguous text of the statute, we hold it does. We therefore affirm.

## After the judgment: 2024-2026 (secondary; petitioners' counsel)

No court filing or decision in No. 587 M.D. 2014 dated 2024-2026, and no enforcement petition, was found. That is a search result, not a finding that none exists (the docket sheet was blocked). The statements below describe legislative action; check figures against the legislative and budget parts of this packet.

### C16. State officials recognize massive adequacy gap for public schools. Now they must fill it

- Type: secondary (advocacy)
- Issuing body: Education Law Center-PA and Public Interest Law Center
- Date: July 11, 2024
- URL: https://pubintlaw.org/cases-and-projects/state-officials-recognize-massive-adequacy-gap-for-public-schools-now-they-must-fill-it/ (accessed 2026-12-27)
- Pinpoint: whole page
- File: source-text/c-pilc-budget-statement-2024-07-11.txt

**Fact:** 2024 budget: $4.5 billion gap recognized
> But even though legislators artificially reduced the size of the state’s funding shortfall by undercounting students in poverty, at least now there is bipartisan agreement that adequately funded education requires, at minimum, an additional $4.5 billion, distributed to the communities that need it most.

**Fact:** Counsel's view that no timeline was set
> And the same budget legislation that admits the scope of the Commonwealth’s constitutional shortfall still leaves nearly 90 percent of that hole to be filled by some undefined date in the future, or not at all.

### C17. Out of the rubble of a budget standoff, the path to fully funded schools remains intact

- Type: secondary (advocacy)
- Issuing body: Education Law Center-PA and Public Interest Law Center
- Date: November 12, 2025 (date from page source)
- URL: https://www.elc-pa.org/resource/news-release-out-of-the-rubble-of-a-budget-standoff-the-path-to-fully-funded-schools-remains-intact/ (accessed 2026-12-27)
- Pinpoint: whole page
- File: source-text/c-elc-budget-statement-2025.txt

**Fact:** 2025-26 budget continued the increases; counsel says years remain
> This work is far from over. Lawmakers have committed to a path to fully funded public schools, but that constitutional mandate remains years from completion.

### C18. Joint statement on Gov. Shapiro's FY27 budget proposal

- Type: secondary (advocacy)
- Issuing body: Education Law Center-PA and Public Interest Law Center
- Date: date not shown on the page (concerns the FY2026-27 proposal)
- URL: https://www.elc-pa.org/resource/joint-statement-from-education-law-center-pa-and-public-interest-law-center-on-gov-shapiros-fy27-budget-proposal/ (accessed 2026-12-27)
- Pinpoint: whole page
- File: source-text/c-elc-fy27-statement-2026.txt

**Fact:** Counsel asked for a faster timeline
> Although the Governor’s proposal to continue the path towards funding adequacy is critical, the General Assembly must build on the governor’s proposal by addressing outstanding needs and accelerating the timeline to close the adequacy gap.

### C19. Historic School Funding Lawsuit Is A Game Changer For Our Students (FAQ)

- Type: secondary (advocacy)
- Issuing body: Education Law Center-PA
- Date: 2023 (uploaded March 2023 per URL)
- URL: https://www.elc-pa.org/wp-content/uploads/2023/03/FAQ-Re-School-Funding-Decision-final.pdf (accessed 2026-12-27)
- Pinpoint: PDF pp. 1-2
- Note: CONFLICT. This FAQ says the court "ordered" officials to begin working on a new system. The formal order in C8 contains declarations only; the opinion (C8, pp. 775-776) says it is reasonable to "allow" respondents the first opportunity to devise a plan. Follow C8.
- File: source-text/c-elc-faq-2023.txt

**Fact:** Advocacy description of the order
> The Court ordered the state legislature, the governor, and education officials to begin working along with petitioners on a new system that provides additional funding that is a distributed in a way that ensures all children, regardless of the wealth of their community, can receive a comprehensive effective public education that prepares them for today’s world.

## Not found

- Commonwealth Court opinion in PARSS v. Ridge, No. 11 M.D. 1991 (July 9, 1998), Pellegrini, J. Unreported. Not located; no holding of that opinion is in this packet. The Supreme Court (C7, p. 4 n.6) says a copy is appended to petitioners' brief in the 2017 appeal.
- Docket sheet for 587 M.D. 2014: https://ujsportal.pacourts.us/Report/PacDocketSheet?docketNumber=587%20MD%202014 returned 401 "Unauthorized request". Blocked, check by hand. Needed to confirm that no appeal was filed and that nothing has been filed since 2023.
- Any enforcement petition or court ruling in William Penn from 2024 through December 2026. Searched web, pubintlaw.org and elc-pa.org sitemaps.
- Any Pennsylvania appellate ruling on the EITC or OSTC tax credit scholarship programs. One web search found none.
- Charter tuition: no 2023-2026 Pennsylvania Supreme Court ruling on tuition calculation was found. The search was not exhaustive; lower-court charter cases were not reviewed.
- 2018 order of August 20 denying the mootness application: the elc-pa.org PDF is a scan with no text layer; recited in C8.
- pacourts.us URL https://www.pacourts.us/assets/opinions/Commonwealth/out/587MD14_2-7-23.pdf: 404 (the opinion is at the URL in C8).

## Leads corrected or dropped

- "Danson on uniformity and local control": supported (C1).
- "2016 Philadelphia case on suspending the School Code": supported; it is a nondelegation holding under article II, section 1 (C12), not a funding formula case.
- "2017: what it overruled": the opinion's wording is that prior cases "must yield" to the extent they suggest a contrary result (C7). Say that rather than "overruled Marrero".

# Computed by the Atlas (main session)

Calculations from the files above, by `rebuild-check.py` and arithmetic. Not quoted from any source.

| Figure on the page | How it was computed | Inputs |
|---|---|---|
| Median district 2,006 students; smallest 2.805; largest 197,315 | 2024-25 adjusted average daily membership, 500 districts | A2 |
| Reading ranks 499th and Lower Merion 6th in property value per student | 2024 market value / 2024-25 membership | A2 |
| Kane Area down 18 percent | 1,182.287 (2015-16) to 968.619 (2024-25) | A39 |
| Base total $7,937,970,736.46; remainder $374,473,263.54, or $374,473,264; difference $526,736 | appropriation less base and $8,000,000 | A2, S9 |
| $139.60 per point | $375,000,000 / sum of formula scores | A2 |
| 95 percent, 4.5 percent; base share by district 95.2, 94.7, 94.7, 93.5, 94.0, 97.2 | base / total | A2 |
| 49 districts with the concentrated poverty weight; 150 with the sparsity and size adjustment; 249 with local capacity points | counts above zero | A2 |
| All money through the formula: Reading $253,664,188; Kane Area $6,414,977; 178 districts higher, 322 lower | $8,320,444,000 x score / sum of scores | A2 |
| Rebuild: 497 of 499; median $41; 364 of 364 within $1; 45 of 50; 459 of 499 | `rebuild-check.py` | A2, A3, A4, S1 to S3 |
| Adequacy gap total $4,820,151,870; poverty adjustments $128,000,000; 10.9 percent of each gap; 364 districts | sums; $526,440,000 / gap total | A3, S2 |
| Three adequacy payments $1,546,678,000, or 32 percent of the gap | 493,798,000 + 526,440,000 + 526,440,000 | S2 |
| Poverty adjustments by district name | column G of the Adequacy sheet, matched to the amounts in section 2599.6(f)(4) | A3, S2 |
| Local effort rate 1.29, 1.74, 2.34, 1.09, 2.29, 1.36 percent; cutoff about 1.92 percent | file values x 100; 90th percentile | A3 |
| Three payments together: $2,218,401,556; $321,810,514; $62,794,638; $10,209,838; $24,059,954; $13,003,749. Per student $11,243; $18,215; $11,231; $1,182; $11,054; $13,425 | sums; divided by 2024-25 membership | A2, A3, A4 |
| Contingency fund $15,762,520 | 14,012,437.75 + 1,750,082.25 (equals the line in A22) | A4 |
| Charter tuition 2024-25: $3,263,200,837; cyber $1,277,267,939; Philadelphia $1,508,442,712, or 46 percent | sums of columns | B30 |
| Charter students 104,700; cyber charter students 69,317; 28 intermediate units | row counts and sums | B31, B32 |
| Real estate tax 74 percent of local revenue; transfer tax $323,505,651 | 15,829,712,328 / 21,270,468,858; column 6153 | B22 |
| NCES shares and amounts per student | see the table of computed figures in part B | B1 |
| Median local capacity, $9,343 per weighted student (basic education, 2026-27). The $8,257.78 in A3 is a different median, for tax equity | median of the Local Capacity per Weighted Student column | A2 |
| Tax equity gaps total $257,616,005; 12.5 percent paid | $32,202,000 / total | A3 |
