# Massachusetts source packet

Built December 28, 2026. Four parts: A formula, required spending and separate aids; B local taxes, other programs and history; C constitution and courts; D district data (main session). Read in parts with `node scripts/sources/packet.mjs`.

## Retrieval notes

- Downloads went through `dl/get.py`, which reads robots.txt, keeps each site's delay and stops after a refusal. www.doe.mass.edu asks for 15 seconds between requests.
- Refused or not used: budget.digital.mass.gov (403); archives.lib.state.ma.us (429 after a researcher asked for an address that does not exist; not tried again); www.sec.state.ma.us (robots.txt answered with a script page); static.case.law (no scripts; one page read in the owner's Chrome, C21).

## Cautions

- **Hancock (C9):** five Justices agreed only on denying relief and ending the case. The Chief Justice's reasoning is a plurality of three. The department's page (C7) calls it the majority opinion; follow the opinion.
- **McDuffy:** the opinion itself is quoted in C21 (read in the owner's Chrome). Four of five Justices found the duty unmet; Justice O'Connor did not join that part. It left equal protection undecided.
- **District counts:** 62 districts have foundation aid above last year's aid (A22, D8). 43 have foundation aid of at least last year's aid plus $160 a student; that count is the Atlas's.
- **Transportation percentages** for FY 2027 (90 regional, 56.1 homeless) are from a Senate committee proposal (A36), not enacted.
- **Circuit breaker transportation:** 75 percent for FY 2027 (A11), "notwithstanding" the 2019 act's 100 percent (A13).
- **Growth factor:** section 2 has a clause comparing a factor with growth in state school aid (A1). Its reach is unclear, and DESE's FY 2027 factors exceed that growth. State both facts only.
- **Pension amount** ($5,130,518,640, B20) covers state employees, teachers and Boston teachers, not teachers alone.
- **Question 5** (November 2026): no official result found (B61). Do not state one.
- **Rates in chapter 70, section 3:** the General Laws page omits its two tables (A3); they are in the 2019 act (A13).
- **Rural aid:** the $4 million supplemental is counted once, in the $20 million total (A37, B34).

## Part A. Formula, required spending and separate aids

Built December 28, 2026. All downloads went through `dl/get.py` except one stray WebFetch request to www.doe.mass.edu, which returned 404 and gave no content (see Not found). "Chapter 70" means General Laws chapter 70. "c. 137" is chapter 137 of the Acts of 2026, the fiscal year (FY) 2027 budget. Stage words: enacted, actual, budgeted, estimated, prorated.

### A1. General Laws chapter 70, section 2 (definitions)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section2
- Accessed: 2026-12-28
- Pinpoint: section 2(a)
- File: m-gl-ch70-s2.txt
- Note: The page carries bracketed notes: definitions of "Evidence-based literacy instruction" and "Five research-based areas in reading instruction" inserted by 2026, 113, effective September 24, 2026. Neither enters the formula.

**Fact:** Assumed in-school special education share: 4 per cent, plus 5 per cent of vocational

> "Assumed in-school special education enrollment'', 4 per cent of the total foundation enrollment in a district, not including vocational or preschool enrollment, plus 5 per cent of vocational school enrollment.

**Fact:** Assumed tuitioned-out share: 1 per cent

> "Assumed tuitioned-out special education enrollment'', 1 per cent of the total foundation enrollment in a district, not including vocational or preschool enrollment.

**Fact:** Base aid is last year's chapter 70 aid

> "Base aid'', in a fiscal year, the amount of chapter 70 school aid provided to the district in the prior fiscal year.

**Fact:** Chapter 70 aid: greater of foundation aid or base aid plus minimum aid

> "Chapter 70 school aid'', for each district, the greater of: (i) foundation aid; or (ii) the sum of base aid and minimum aid; provided, however, that no nonoperating district shall receive chapter 70 school aid in an amount greater than its foundation budget.

**Fact:** Combined effort yield

> "Combined effort yield'', the sum of: (i) a municipality's equalized property valuation multiplied by the uniform property percentage; and (ii) its municipal income multiplied by the uniform income percentage.

**Fact:** Meaning of district

> "District'' or "School district'', the school department of a city or town, a regional school district, an independent vocational school or a vocational school or agricultural school operated by a county.

**Fact:** Effort reduction percentage is set each year in the budget

> "Effort reduction percentage'', the percentage of excess effort to be reduced in a given fiscal year, as specified annually in the general appropriations act, and applied to each municipality with excess effort in the calculation of the required local contribution.

**Fact:** Equalized property valuation

> "Equalized property valuation'', the most recent equalized property valuation for a municipality as determined by the department of revenue pursuant to sections 9, 10 and 10C of chapter 58.

**Fact:** Excess effort

> "Excess effort'', a municipality's preliminary local contribution minus its target local contribution; provided, however, that "excess effort'' shall not be less than 0.

**Fact:** Foundation aid

> "Foundation aid'', for each district, the difference between the district's foundation budget and the required local contribution.

**Fact:** Foundation allotments, with the yearly inflation floor on rates

> "Foundation allotments'', the sum of the foundation category costs for each district; provided, however, that the sum in each foundation category shall be the product of enrollment in each foundation enrollment category that is eligible for the respective foundation category and the per-pupil rate assigned to each foundation category; provided further, that in each year the per-pupil rate for each foundation category, except employee benefits and fixed charges, shall not be less than the prior year's foundation per-pupil rate adjusted by the foundation inflation index; and provided further, that in each year the rate for employee benefits and fixed charges shall not be less than the prior year's rate adjusted by the foundation employee benefits inflation rate.

**Fact:** Foundation budget: eleven categories

> "Foundation budget'', the sum of the foundation allotments for the following foundation categories: (i) administration; (ii) instructional leadership; (iii) classroom and specialist teachers; (iv) other teaching services; (v) professional development; (vi) instructional materials, equipment and technology; (vii) guidance and psychological services; (viii) pupil services; (ix) operations and maintenance; (x) employee benefits and fixed charges; and (xi) special education tuition.

**Fact:** Employee benefits inflation rate (no cap stated)

> "Foundation employee benefits inflation rate'', the average annual rate of growth of the average premium of all group insurance commission plans over the 3 prior fiscal years as calculated by the group insurance commission.

**Fact:** Foundation enrollment

> "Foundation enrollment'', in a fiscal year, the number of students on October 1 for whom the district is financially responsible, including students attending programs outside of the district for whom the district is required to pay tuition; provided, however, that each student shall be assigned to 1 of the following categories: (i) preschool; (ii) kindergarten, half-time: (iii) kindergarten, full-time; (iv) elementary school; (v) junior high school or middle school; (vi) high school; or (vii) vocational school.

**Fact:** Foundation increments and low-income groups

> "Foundation increments'', the additional resources provided for the education of students designated as English learners or low-income; provided, however, that the increments shall be constituted by the product of a district's foundation enrollment deemed eligible for such increments and the amounts assigned for each foundation category; provided further, that for low-income students the amount of the foundation increment shall be determined by the low-income group into which each district is assigned; provided further, that districts shall be assigned low-income groups based on the share of low-income students in the district; and provided further, that the share of low-income students in the district shall be the quotient of: (i) the district's low-income enrollment as calculated under this section; and (ii) the sum of the number of students attending school in a district, regardless of residence and tuition paying status, and the number of students that the district is sending to charter schools.

**Fact:** Foundation inflation index and the 1.045 cap

> "Foundation inflation index'', the lesser of: (i) the ratio of the value of the implicit price deflator for state and local government purchases in the third quarter of the prior fiscal year to its value in the third quarter of the fiscal year 2 years prior; and (ii) 1.045.

**Fact:** General revenue sharing aid (input to growth factor)

> "General revenue sharing aid'', the amount of assistance from the commonwealth to a city or town in a fiscal year from: (i) payments in lieu of taxes for state-owned land; and (ii) amounts appropriated in items 1233-2350 and 1233-2400 in the annual general appropriations act.

**Fact:** Low-income: 185 per cent of poverty guidelines

> "Low-income'', a designation for those students whose family's income is not more than 185 per cent of the federal poverty guidelines used to determine financial eligibility for certain federal programs; provided, however, that if a consistent and accurate method for determining the income eligibility of all students is not available for all districts, the department shall develop a method to estimate the share of low-income students in each district; provided further, that the department shall submit a report to the clerks of the house of representatives and the senate, the chairs of the joint committee on education and the chairs of the house and senate committees on ways and means on any estimation method not later than November 1 prior to the implementation of any new estimation method in the following fiscal year; and provided further, that for the purpose of determining a district's foundation budget, a district's low-income enrollment shall include the number of low-income students attending school in a district regardless of residence or tuition-paying status plus the number of low-income students that the district is sending to charter schools.

**Fact:** Minimum aid, floor of $30

> "Minimum aid'', the greater of: (i) a district's minimum aid adjustment less its base aid; and (ii) a district's foundation enrollment multiplied by a per-pupil dollar amount specified annually in the general appropriations act, but which shall not be less than $30, which shall be the minimum aid increment above base aid.

**Fact:** Minimum aid adjustment (rates of chapter 41 of 2019, plus $30)

> "Minimum aid adjustment'', in each fiscal year, the sum of: (i) the greater of a district's foundation aid or base aid calculated using the base and incremental rates set forth in section 3 of chapter 41 of the acts of 2019 using the foundation inflation index as defined in section 2 of chapter 70; and (ii) a district's foundation enrollment multiplied by $30.

**Fact:** Municipal income

> "Municipal income'', the most recent aggregate personal income for a municipality as determined by the department of revenue.

**Fact:** Municipal revenue growth factor, including the clause on state school aid growth

> "Municipal revenue growth factor'', the change in local general revenues calculated by subtracting 1 from the quotient calculated by dividing the sum of: (i) the maximum levy for the fiscal year estimated by multiplying the levy limit of the prior fiscal year by a factor equal to 102.5 per cent plus the average of the percentage increases in the levy limit due to new growth adjustments over the last 3 available years as certified by the department of revenue or as otherwise estimated by the division of local services within the department of revenue where it appears that a municipality may not be entitled to increase its minimum levy limit by 2.5 per cent; provided, however, that if the highest percentage during such 3-year period exceeds the average of the other 2 years' percentages by more than 2 percentage points, then the lowest 3 of the last 4 years shall be used for such calculation; (ii) the amount of general revenue-sharing aid for the fiscal year; and (iii) other budgeted recurring receipts, not including user fees or other charges determined by the division of local services to be associated with the provision of specific municipal services for the prior fiscal year, by the sum of: (A) the actual levy limit for the prior fiscal year; (B) the amount of general revenue-sharing aid received for the prior fiscal year; and (C) other recurring receipts, not including user fees or other charges determined by the division of local services to be associated with the provision of specific municipal services budgeted by the municipality for the fiscal year preceding the prior fiscal year, if any; provided further, that for the purposes of this calculation, the levy limit shall exclude any amounts generated by overrides applicable to any year after the fiscal year ending June 30, 1993; provided further, that in the absence of an actual levy limit for the prior fiscal year, the actual levy limit for the prior fiscal year shall be estimated by multiplying the actual levy limit of the fiscal year preceding the prior fiscal year by a factor equal to 102.5 per cent plus the average of the percentage increases in the levy limit due to new growth as specified above; provided further, that such factor shall not be greater than the factor determined by subtracting 1 from the quotient calculated by dividing total state school aid for the current fiscal year by total state school aid for the prior fiscal year; and provided further, that in making any calculations required by this definition, the division of local services may substitute more current information or such other information as would produce a more accurate estimate of the change in a municipality's general local revenues and the department shall use such growth factor to calculate preliminary contribution, minimum contribution and any other factor that directly or indirectly uses the municipal growth factor.

**Fact:** Net school spending: what counts and what does not

> "Net school spending'', the total amount spent for the support of public education, including tuition payments for children residing in the district who attend a school in another district or other approved facility, including a charter school, determined without regard to whether such amounts are regularly charged to school or nonschool accounts by the municipality for accounting purposes; provided, however, that "net school spending'' shall not include any spending for school construction, long-term debt service, school meals, transportation of students to and from their homes or adult and community learning programs; provided further, that "net school spending'' shall not include expenditures from grants, other state aid programs, tuition revenue or revenue from activities, admissions and other charges or any other revenue attributable to public education; provided further, that such revenue shall be made available to the school district that generated the revenue in addition to any financial resources made available by municipalities or from state assistance; provided further, that the department, in consultation with the department of revenue, shall promulgate regulations to ensure a uniform method of determining which municipal expenditures are appropriated for the support of public education and which revenues are attributable to public education in accordance with this chapter; and provided further, that the regulations shall include provisions for resolving disputes that may arise between municipal and school officials.

**Fact:** Preliminary local contribution

> "Preliminary local contribution'', the product of: (i) a municipality's required local contribution for the prior fiscal year; and (ii) the sum of the municipality's municipal revenue growth factor and 1.

**Fact:** Required local contribution: effort reduction, 1 and 2 per cent increases, 175 per cent rule, allocation among districts

> "Required local contribution'', a municipality's preliminary local contribution; provided, however, that if the preliminary local contribution is greater than the target local contribution, then the preliminary local contribution shall be reduced by the product of its excess effort and the effort reduction percentage; provided further, that if the preliminary local contribution as a percentage of the foundation budget is between 2.5 and 7.5 percentage points below the target local share, then the preliminary local contribution shall be increased by 1 per cent; provided further, that if the preliminary local contribution as a percentage of the foundation budget is more than 7.5 percentage points below the target local share, then the preliminary local contribution shall be increased by 2 per cent; provided further, that in a municipality with a combined effort yield equal to or greater than 175 per cent of its foundation budget, the required local contribution shall not be less than 82.5 per cent of the municipality's foundation budget; and provided further, that the commissioner shall allocate each municipality's required local contribution among the districts to which the municipality belongs and such allocation shall be in proportion to each district's share of the municipality's foundation budget.

**Fact:** Required net school spending

> "Required net school spending'', the sum of a district's chapter 70 school aid and its required local contribution.

**Fact:** Target local contribution, 82.5 per cent maximum

> "Target local contribution'', the lesser of: (i) a municipality's combined effort yield; or (ii) 82.5 per cent of its total foundation budget.

**Fact:** Target local share

> "Target local share'', the percentage of each municipality's foundation budget represented by its target local contribution.

**Fact:** Statewide target share, not above 59 per cent

> "Total state target local contribution'', the per cent of the total state foundation budget which is to be funded through required local contributions, provided that the per cent shall be specified annually in the general appropriations act but shall not exceed 59 per cent.

**Fact:** Uniform income percentage

> "Uniform income percentage'', a factor calculated annually by the commissioner so that the total statewide municipal income multiplied by the uniform income percentage is equal to half of the total state target local contribution.

**Fact:** Uniform property percentage

> "Uniform property percentage'', a factor calculated annually by the commissioner so that the total state equalized property valuation multiplied by the uniform property percentage is equal to half of the total state target local contribution.

**Fact:** Wage adjustment factor

> "Wage adjustment factor'', an adjusted difference between the average annual wage for all jobs in the labor market area in which a municipality is located and the average annual wage in the commonwealth; provided, however, that average annual wage figures shall be published annually by the division of employment and training; provided further, that the wage adjustment factor shall be the sum of: (i) 1; and (ii) a fraction, the numerator of which shall be the product of: (A) 1/3 and the difference resulting from subtracting the average annual wage in the commonwealth from the average annual wage of the community; and (B) the denominator of which shall be the average annual wage in the commonwealth; provided further, that the average annual wage of the community shall be the sum of: (a) 0.8 multiplied by the average annual wage for all jobs in the labor market area in which the municipality is located; and (b) 0.2 multiplied by the average annual wage of the municipality; and provided further, that the "wage adjustment factor'' shall not be less than 1.

### A2. General Laws chapter 70, sections 1 and 3A

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section1 and https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section3A
- Accessed: 2026-12-28
- Pinpoint: sections 1, 3A
- File: a-gl-ch70-s1.txt, a-gl-ch70-s3A.txt

**Fact:** Section 1: intent, "subject to appropriation"

> Section 1. It is the intention of the general court, subject to appropriation, to assure fair and adequate minimum per student funding for public schools in the commonwealth by defining a foundation budget and a standard of local funding effort applicable to every city and town in the commonwealth.

**Fact:** Section 3A: the formula data go to the ways and means committees

> Section 3A. The secretary of administration and finance in cooperation with the commissioner of revenue and the commissioner of education shall make available to the house and senate committees on ways and means, in an electronically compatible format the criteria, components, equations, and underlying data necessary to generate the required minimum local contribution and each component of state aid authorized for distribution to municipalities and school districts pursuant to this chapter.

### A3. General Laws chapter 70, section 3 (foundation budget)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section3
- Accessed: 2026-12-28
- Pinpoint: section 3(a)
- File: m-gl-ch70-s3.txt
- Note: The page refers to "table 1" and "table 2" but prints neither (the raw page dl/pages/ch70-s3.html has no table element). The tables are in St. 2019, c. 132, section 6 (A13).

**Fact:** Foundation budget for each district, based on prior-year enrollment, tables 1 and 2, inflation from FY 2021

> Section 3. (a) There shall be a foundation budget for the school district in each municipality, regional school district, independent vocational school and vocational school and agricultural school operated by a county. The foundation budget shall be calculated based on each district's foundation enrollment for the prior fiscal year. Foundation budgets shall be based on the per pupil amounts in table 1 and the foundation increment amounts in table 2; provided, however, that the special education in-school and special education tuitioned-out enrollments shall be assumed enrollments. Beginning in fiscal year 2021 and in each year thereafter, the employee benefits and fixed charges allotments shall be adjusted by the foundation employee benefits inflation rate and all other foundation allotments and foundation increments shall be adjusted by the foundation inflation index.

**Fact:** Wage factor applies to all allotments except three; increments added for low-income and English learner students

> Each district's wage adjustment factor shall be applied to all of the foundation allotments except the allotments for instructional materials, equipment and technology, employee benefits and fixed charges and special education tuition. For each student identified as being low-income or an English learner, the increments in the following table shall be added to each foundation allotment.

### A4. General Laws chapter 70, section 4 (foundation budget review commission)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: text effective July 1, 2026 (amended by St. 2026, c. 137, section 64)
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section4
- Accessed: 2026-12-28
- Pinpoint: section 4(a), (d)
- File: m-gl-ch70-s4.txt
- Note: The page prints both the old text (until July 1, 2026) and the new. Quote the new.

**Fact:** A commission reviews the foundation budget at least every 10 years

> Section 4. (a) Upon action of the general court, there shall be a foundation budget review commission to review the way foundation budgets are calculated and to make recommendations for potential changes in those calculations as the commission deems appropriate for prekindergarten to grade 12, inclusive; provided, however, that the commission shall be established not less than every 10 years.

**Fact:** The commission files its report with the legislature

> The commission shall file its report with findings and recommendations, including any legislative or regulatory changes that may be necessary to implement its recommendations, by filing the same with the clerks of the house of representatives and the senate, the house and senate committees on ways and means and the joint committee on education.

### A5. General Laws chapter 70, section 6 (municipal appropriation)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section6
- Accessed: 2026-12-28
- Pinpoint: section 6
- File: m-gl-ch70-s6.txt

**Fact:** Each municipality must appropriate at least net school spending, and its required contribution to each regional district

> Section 6. In addition to the amounts appropriated for long-term debt service, school meals, adult education, student transportation and tuition revenue, each municipality shall annually appropriate for the support of public schools in the municipality in an amount not less than the net school spending requirement. Each municipality shall also appropriate not less than its minimum required local contribution for each regional school district to which the municipality belongs.

**Fact:** Commissioner estimates by March 1 and revises within 30 days of the budget

> The commissioner shall estimate and report such amounts to each municipality and regional school district as early as possible, but not later than March 1, for the following fiscal year and shall revise such estimates within 30 days following the enactment of the general appropriations act.

**Fact:** Regional budgets meet required net school spending; extra spending is charged by the regional agreement

> Notwithstanding the terms of any regional school district agreements to the contrary, no regional school district shall be required to submit a budget to its members before receiving the commissioner's initial estimate. Each regional school district budget shall provide for not less than the net school spending requirement. The district may choose to spend additional amounts; provided, however, that such decisions shall be made and such amounts charged to members according to the district's regional agreement.

### A6. General Laws chapter 70, section 6A (recalculation and appeal of the required contribution)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section6A
- Accessed: 2026-12-28
- Pinpoint: section 6A(a)-(e), (i)
- File: a-gl-ch70-s6A.txt

**Fact:** Grounds for appeal by a city or town

> (b) A city or town that used qualifying revenue amounts in a fiscal year which are not available for use in the next fiscal year, or that is required to use revenue for extraordinary non-school-related expenses for which it did not have to use revenues in the preceding fiscal year or that has an excessive certified municipal revenue growth factor which is greater than or equal to 1.5 times the state average municipal revenue growth factor may appeal to the department of revenue, not later than October 1, for an adjustment of its minimum required local contribution and net school spending for that fiscal year.

**Fact:** Reduction on a valid appeal

> (c) If an appeal is determined to be valid, the department of revenue may reduce proportionately the minimum required local contribution amount based on the amount of shortfall in revenue or based on the amount of increase in extraordinary expenditures in the current fiscal year; provided however, that no adjustment to the minimum required local contribution on account of an extraordinary expense in the budget for the fiscal year in which the waiver is granted, shall affect the calculation of the minimum required local contribution in subsequent fiscal years.

**Fact:** Growth factor appeal: permanent reduction

> (d) If upon submission of adequate documentation, the department of revenue determines that a municipality's appeal regarding an excessive municipal revenue growth factor is valid, the department of revenue shall recalculate the municipal revenue growth factor and the department of elementary and secondary education shall use the revised growth factor to calculate the preliminary local contribution, the minimum required local contribution and any other factor that directly or indirectly uses the municipal revenue growth factor. Any relief granted as a result of an excessive municipal revenue growth factor shall constitute a permanent reduction in the minimum required local contribution.

**Fact:** State aid does not change because of a redetermination

> (i) The amount of financial assistance due from the commonwealth in any fiscal year, under this chapter or any other law, shall not be changed on account of any redetermination of the minimum required local contribution pursuant to this section.

### A7. General Laws chapter 70, sections 8, 9, 10 and 13

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section8 (and /Section9, /Section10, /Section13)
- Accessed: 2026-12-28
- Pinpoint: sections 8, 9, 10, 13
- File: a-gl-ch70-s8.txt, a-gl-ch70-s9.txt, a-gl-ch70-s10.txt, a-gl-ch70-s13.txt

**Fact:** Section 8: districts need not spend by foundation category

> Section 8. Except as required by General Law, each school district may determine how to allocate any funds appropriated for the support of public schools without regard to the categories employed in calculating the foundation budget;

**Fact:** Section 9: districts report actual spending by foundation category

> Section 9. Each school district shall report district and school level data to the commissioner, in a form and manner prescribed by the commissioner, on expenditures and staffing for each foundation category. The reports shall provide actual spending for each foundation category. The reports shall be made publicly available on the department's website.

**Fact:** Section 10: aid is subject to appropriation; charter and school choice tuition deducted

> Section 10. Subject to appropriation, each municipality, regional school district, independent vocational school and county operating an agricultural school or vocational school shall receive chapter 70 school aid as provided in this chapter. Tuition payments required pursuant to section 89 of chapter 71 and section 12B of chapter 76 shall be deducted from such aid.

**Fact:** Section 13: foundation aid has priority if the appropriation is short

> Section 13. If the amount appropriated for chapter 70 school aid in a fiscal year is less than the amount prescribed in sections 2 and 3, priority shall be given to funding foundation aid.

### A8. General Laws chapter 70, section 11 (spending shortfalls)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section11
- Accessed: 2026-12-28
- Pinpoint: section 11
- File: a-gl-ch70-s11.txt

**Fact:** Shortfall up to 5 per cent carries into the next year; beyond that state aid is reduced

> Section 11. If in any fiscal year a district's actual expenditure for public education is less than the amount required to be appropriated for public education pursuant to this chapter, the difference, up to 5 per cent of the amount required to be appropriated, shall be spent for public education in the following fiscal year; provided, however, that any unexpended funds, whether appropriated to the school committee account or to town accounts for expenditure to meet public education costs, shall be deemed reappropriated for public education in the following year without further action by the appropriating authority; provided, further, that the amount of state school aid for the following fiscal year shall be reduced by the amount said difference exceeds 5 per cent of the amount required to be appropriated; and provided, further, that in any year in which additional money is required to be spent due to a spending deficiency in the prior year, if a district fails to spend the carried forward amount or under-spends its current year budget by more than 5 per cent of the amount required to be appropriated for that year, state school aid in the following year shall be reduced by the entire difference between those amounts. The board shall promulgate regulations to enforce the provisions of this section.

### A9. General Laws chapter 70, sections 14 and 15

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section14 and /Section15
- Accessed: 2026-12-28
- Pinpoint: sections 14, 15
- File: a-gl-ch70-s14.txt, a-gl-ch70-s15.txt

**Fact:** Section 14: certain districts may exempt themselves, keeping only FY 1993 base aid

> Section 14. For any district in which fewer than twenty percent of the students scored below the state average on the assessment tests required by chapter sixty-nine, the city or town, or all cities and towns comprising a regional school district, may exempt the district from the provisions of this chapter by accepting this section in the manner prescribed by section four of chapter four. Any district so exempted shall continue to receive fiscal year nineteen hundred and ninety-three base aid, but shall not receive any additional state aid and shall not be required to meet the local obligation requirements of this chapter.

**Fact:** Section 15: applies to all cities, towns and regional districts

> Section 15. This chapter shall apply to all cities, towns, and regional school districts, notwithstanding section twenty-seven C of chapter twenty-nine, and without regard to any acceptance or appropriation by a city, town or regional school district or to any appropriation by the general court.

### A10. St. 2026, c. 137 (FY 2027 budget), section 3: chapter 70 rules and rate table

- Type: public act
- Issuing body: General Court of Massachusetts
- Date: approved July 9, 2026
- URL: https://malegislature.gov/Budget/FY2027/FinalBudget
- Accessed: 2026-12-28
- Pinpoint: section 3 (FY 2027 distribution and formula rules)
- File: m-st2026-c137.txt

**Fact:** The printed distribution controls over the text; it is in full satisfaction of chapter 70

> For fiscal year 2027 the total amounts to be distributed and paid to each city, town and regional school district from item 7061-0008 of section 2, shall be as set forth in the following lists. If there is conflict between the language of this section and the distribution listed below, the distribution below shall control. The specified amounts distributed from said item 7061-0008 of said section 2 shall be deemed in full satisfaction of the amounts due under chapter 70 of the General Laws.

**Fact:** FY 2027 aid is calculated under chapter 70; low-income count; special education shares 5.00 and 4.00 per cent

> For fiscal year 2027, a district’s school aid shall be calculated according to the provisions of said chapter 70 of the General Laws. The foundation budget category of “low-income enrollment” for the purpose of calculating foundation enrollment shall be determined by financial eligibility for certain federal programs, as defined by the provisions of section 2 of said chapter 70, and including a number of students identified and approved as low income through the supplemental claiming system established and posted by the department for that purpose, as well as students identified and approved as homeless for purposes of calculating the McKinney-Vento homelessness grant program administered by the department, consistent with the conditions provided for in said section 2 of said chapter 70. Provided further, that the assumed special education enrollment percentage for vocational school students shall be set at 5.00 per cent and the assumed special education enrollment percentage for non-vocational school students shall be set at 4.00 per cent.

**Fact:** Rates close the gap to tables 1 and 2

> Foundation budget rates for employee benefits and fixed charges, guidance and psychological services, special education out-of-district tuition, English learners and low-income students shall be increased to close the gap between the rates used in fiscal year 2021 and the rates established in tables 1 and 2 of section 3 of said chapter 70 of the General Laws, consistent with adjustments prescribed in said section 3 of said chapter 70 and set at the rates identified in the table below.

**Fact:** Yearly settings: 59 per cent, 100 per cent effort reduction, $160 minimum aid; aid is the greater of two amounts (enacted)

> Required local contributions shall be calculated pursuant to said chapter 70; provided, that municipal revenue growth factors shall be calculated in a manner consistent with calculations made in fiscal year 2026; provided further, that the total statewide target local contribution shall be 59 per cent and the effort reduction percentage shall be 100 per cent; and provided further that the minimum aid per pupil dollar amount shall be $160. Said chapter 70 aid for fiscal year 2027 shall be the greater of: (i) foundation aid; or (ii) the sum of base aid and minimum aid. No non-operating district shall receive said chapter 70 aid in an amount greater than the district’s foundation budget.

**Fact:** FY 2027 rate table, base rates (cells in the order of the column headings; enacted)

> Base Rates | | Administration | Instructional Leadership | Classroom & Specialist Teachers | Other Teaching Services | Professional Development | Instructional Materials, Equipment & Technology | Guidance & Psychological Services | Pupil Services | Operations & Maintenance | Employee Benefits/ Fixed Charges | Special Education Tuition | Total, All Categories | Pre-school | 234.97 | 424.36 | 1,945.84 | 499.05 | 76.96 | 281.62 | 226.58 | 56.31 | 540.34 | 1,036.80 | 0.00 | 5,322.83 | Kindergarten half-day | 234.97 | 424.36 | 1,945.84 | 499.05 | 76.96 | 281.62 | 226.58 | 56.31 | 540.34 | 1,036.80 | 0.00 | 5,322.83 | Kindergarten full-day | 469.93 | 848.74 | 3,891.69 | 998.14 | 154.00 | 563.28 | 453.16 | 112.67 | 1,080.67 | 2,073.56 | 0.00 | 10,645.84 | Elementary | 469.93 | 848.74 | 3,891.63 | 998.14 | 154.02 | 563.28 | 453.16 | 168.97 | 1,080.67 | 2,073.56 | 0.00 | 10,702.10 | Junior/Middle | 469.93 | 848.74 | 3,424.65 | 718.52 | 166.94 | 563.28 | 453.16 | 276.02 | 1,171.58 | 2,239.93 | 0.00 | 10,332.75 | High School | 469.93 | 848.74 | 5,036.23 | 598.16 | 161.88 | 901.24 | 472.52 | 636.49 | 1,135.97 | 1,977.51 | 0.00 | 12,238.67 | Vocational | 469.93 | 848.74 | 8,561.64 | 598.16 | 267.63 | 1,577.15 | 472.52 | 636.49 | 2,126.02 | 2,488.68 | 0.00 | 18,046.96

**Fact:** FY 2027 rate table, special education and incremental rates (enacted)

> Special Education & Incremental Rates | | Administration | Instructional Leadership | Classroom & Specialist Teachers | Other Teaching Services | Professional Development | Instructional Materials, Equipment & Technology | Guidance & Psychological Services | Pupil Services | Operations & Maintenance | Employee Benefits/ Fixed Charges | Special Education Tuition | Total, All Categories | Special Ed-in district | 3,243.28 | 0.00 | 10,702.02 | 9,992.32 | 516.26 | 450.60 | 0.00 | 0.00 | 3,622.90 | 4,718.22 | 0.00 | 33,245.60 | Special Ed-tuitioned out | 4,137.24 | 0.00 | 0.00 | 63.20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 39,280.88 | 43,481.32 | English learners PK-5 | 120.50 | 210.87 | 1,476.04 | 210.87 | 60.24 | 150.61 | 90.37 | 30.13 | 361.48 | 384.32 | 0.00 | 3,095.43 | English learners 6-8 | 129.25 | 226.15 | 1,583.04 | 226.15 | 64.61 | 161.53 | 96.93 | 32.32 | 387.68 | 412.17 | 0.00 | 3,319.83 | English learners high school/voc | 155.07 | 271.39 | 1,899.66 | 271.39 | 77.53 | 193.83 | 116.30 | 38.77 | 465.22 | 494.61 | 0.00 | 3,983.77 | Low-income group 1 | 57.28 | 271.38 | 2,649.26 | 0.00 | 128.53 | 19.70 | 107.27 | 557.44 | 0.00 | 497.03 | 0.00 | 4,287.89 | Low-income group 2 | 60.86 | 288.35 | 2,814.85 | 0.00 | 136.57 | 20.94 | 113.98 | 592.28 | 0.00 | 528.10 | 0.00 | 4,555.93 | Low-income group 3 | 64.44 | 305.32 | 2,980.43 | 0.00 | 144.60 | 22.17 | 120.69 | 627.13 | 0.00 | 559.16 | 0.00 | 4,823.94 | Low-income group 4 | 68.02 | 322.27 | 3,146.00 | 0.00 | 152.63 | 23.39 | 127.39 | 661.96 | 0.00 | 590.23 | 0.00 | 5,091.89 | Low-income group 5 | 71.59 | 339.23 | 3,311.58 | 0.00 | 160.67 | 24.63 | 134.10 | 696.80 | 0.00 | 621.29 | 0.00 | 5,359.89 | Low-income group 6 | 80.19 | 379.95 | 3,708.98 | 0.00 | 179.94 | 27.59 | 150.18 | 780.42 | 0.00 | 695.85 | 0.00 | 6,003.10 | Low-income group 7 | 88.78 | 420.64 | 4,106.36 | 0.00 | 199.22 | 30.54 | 166.28 | 864.04 | 0.00 | 770.39 | 0.00 | 6,646.25 | Low-income group 8 | 97.38 | 461.36 | 4,503.75 | 0.00 | 218.50 | 33.50 | 182.37 | 947.65 | 0.00 | 844.95 | 0.00 | 7,289.46 | Low-income group 9 | 105.97 | 502.07 | 4,901.14 | 0.00 | 237.78 | 36.44 | 198.45 | 1,031.27 | 0.00 | 919.51 | 0.00 | 7,932.63 | Low-income group 10 | 114.55 | 542.78 | 5,298.53 | 0.00 | 257.06 | 39.41 | 214.55 | 1,114.88 | 0.00 | 994.08 | 0.00 | 8,575.84 | Low-income group 11 | 128.88 | 610.61 | 5,960.85 | 0.00 | 289.19 | 44.33 | 241.38 | 1,254.25 | 0.00 | 1,118.32 | 0.00 | 9,647.81 | Low-income group 12 | 143.20 | 678.47 | 6,623.17 | 0.00 | 321.32 | 49.26 | 268.19 | 1,393.60 | 0.00 | 1,242.58 | 0.00 | 10,719.79

### A11. St. 2026, c. 137, section 2: school appropriation items

- Type: public act
- Issuing body: General Court of Massachusetts
- Date: approved July 9, 2026
- URL: https://malegislature.gov/Budget/FY2027/FinalBudget
- Accessed: 2026-12-28
- Pinpoint: items 1599-0008, 1596-2451, 7010-0005, 7035-0006, 7035-0008, 7061-0008, 7061-0012, 7061-9010, 7061-9813
- File: m-st2026-c137.txt
- Note: Enacted amounts as printed in the act. Supplemental budgets are separate acts and are not in these figures. No item 7035-0007 and no item 1596-2604 appears in the saved text.

**Fact:** Item 7061-0008, chapter 70 aid, $7,658,399,506

> 7061-0008 For school aid to cities, towns, regional school districts, counties maintaining agricultural schools, independent vocational schools and independent agricultural and technical schools to be distributed under chapters 70 and 76 of the General Laws and section 3.......................................... $7,658,399,506

**Fact:** Item 7061-0012, circuit breaker, $654,644,886: opening terms, 75 per cent of out-of-district transportation, proration, FY 2026 claims

> 7061-0012 For the reimbursement of extraordinary special education costs under section 5A of chapter 71B of the General Laws; provided, that the approved costs threshold for fiscal year 2027 shall be as defined in said section 5A of said chapter 71B and the program shall reimburse municipalities for both the eligible instructional costs and for the cost of required out-of-district transportation associated with implementing individual education plans of students receiving special education services in a manner consistent with said section 5A of said chapter 71B; provided further, that notwithstanding section 27 of chapter 132 of the acts of 2019, the program shall reimburse 75 per cent of all required out-of-district transportation costs eligible for reimbursement in fiscal year 2027; provided further, that reimbursements shall be prorated as necessary so that the expenses of this item shall not exceed the amount appropriated in this item; provided further, that upon receipt by the department of elementary and secondary education of required special education cost reports from school districts, the department of elementary and secondary education shall reimburse districts based on fiscal year 2026 claims;

**Fact:** Item 7061-0012 amount

> prior appropriation continued..................................................... $654,644,886

**Fact:** Item 7061-9010, charter tuition reimbursement, $200,402,605: capital facilities rate $1,288, 100 per cent of the state obligation, payment priorities

> 7061-9010 For fiscal year 2027 reimbursements to certain cities, towns and regional school districts of charter school tuition and the per-pupil capital facilities component included in the charter school tuition amount for commonwealth charter schools, as calculated under subsections (ff) and (gg) of section 89 of chapter 71 of the General Laws; provided, that notwithstanding said subsection (ff) of said section 89 of said chapter 71 or any other general or special law to the contrary, the per-pupil capital facilities component of the commonwealth charter school tuition rate for fiscal year 2027 shall be $1,288; provided further, that under section 25 of chapter 132 of the acts of 2019, the department shall provide under this appropriation not less than 100 per cent of the total eligible state obligation in fiscal year 2027; and provided further, that if the amount appropriated is insufficient to fully fund all reimbursements required by said section 89 of said chapter 71, the department shall fund the reimbursements in accordance with the following priorities: (i) the payment of the first year tuition for students previously enrolled in a private or parochial school or students who are homeschooled; (ii) the payment of tuition for siblings where required by subsection (i) of said section 89 of said chapter 71; (iii) the per-pupil capital facilities component; (iv) the 100 per cent increase reimbursement; and (v) the remaining increase reimbursements, beginning with the most recent year.................... $200,402,605

**Fact:** Item 7061-9813, rural school aid, $16,000,000: eligibility, priority order, not chapter 70 aid for FY 2028 contributions

> 7061-9813 For rural school aid to eligible towns and regional school districts, excluding vocational schools, independent agricultural, technical schools and charter schools; provided, that a school district shall be eligible for rural school aid if a school district has a student density of not more than 35 students per square mile and an average annual per capita income of not more than the average annual per capita income for the commonwealth for the same period; provided further, that rural school aid shall be allocated equitably in the following priority order: (i) school districts serving less than 11 students per square mile; (ii) school districts serving not more than 21 students per square mile; and (iii) school districts serving not more than 35 students per square mile; provided further, that not later than December 1, 2026, the department of elementary and secondary education shall submit a report to the house and senate committees on ways and means detailing: (a) recommendations for additional adjustments to the rural school aid calculation for fiscal year 2028 to improve the accuracy and equity of the student density component and the per capita income component; and (b) the calculation and planned distribution of funds to school districts; provided further, that not later than February 2, 2027, any district receiving funds under this item shall submit a plan to the department of elementary and secondary education outlining steps the district will take to increase regional collaboration, consolidation or other efficiencies over the next 3 fiscal years; provided further, that not later than April 1, 2027, that the department of elementary and secondary education shall submit a report to the joint committee on education and the house and senate committees on ways and means detailing steps that participating districts have taken in regionalization and consolidation; and provided further, that funds distributed from this item shall not be considered chapter 70 aid for the calculation of the minimum required local contribution for fiscal year 2028............................................. $16,000,000

**Fact:** Item 7035-0006, regional school transportation, $57,162,492, obligation capped at the appropriation

> 7035-0006 For reimbursements to regional school districts for the transportation of pupils; provided, that notwithstanding any general or special law to the contrary, the commonwealth’s obligation shall not exceed the amount appropriated in this item; provided further, that the department of elementary and secondary education shall explore alternative transportation delivery, contracting and reimbursement models to identify possible economical and efficient approaches by which districts can transport students to public schools and related opportunities; provided further, that not less than $50,000 shall be expended to the town of Hopedale for the planning, design and implementation of a security system for the Hopedale Junior Senior High School; and provided further, that not later than February 2, 2027, the department shall submit the results of its review to the joint committee on education, the house and senate committees on ways and means and the executive office for administration and finance...................................................... $57,162,492

**Fact:** Item 1596-2451, additional regional and vocational transportation money, $58,415,894

> 1596-2451 For reimbursements to regional school districts for the transportation of pupils and to cities, towns, regional vocational or county agricultural school districts, independent vocational schools and collaboratives for certain expenditures for transportation of nonresident pupils to approved vocational-technical programs of any regional or county agricultural school district, city, town, independent school or collaborative under section 8A of chapter 74 of the General Laws; provided further, that funds from this item for reimbursements to regional school districts for the transportation of pupils shall be in addition to funds appropriated in item 7035-0006; and provided further, that the commissioner of elementary and secondary education may transfer funds from this item to said item 7035-0006......................... $58,415,894

**Fact:** Item 7035-0008, homeless student transportation, $35,219,466

> 7035-0008 For reimbursements to cities, towns and regional school districts for the cost of transportation of nonresident pupils as required by the federal McKinney-Vento Homeless Assistance Act, 42 U.S.C. 119; provided, that not later than February 12, 2027, the department of elementary and secondary education shall submit to the house and senate committees on ways and means a preliminary estimate of the costs eligible for reimbursement under this item in fiscal year 2028; and provided further, that the commonwealth’s obligation shall not exceed the amount appropriated in this item $35,219,466

**Fact:** Item 1599-0008, reserve for chapter 70 reductions from unexpected drops in English learners, $4,000,000

> 1599-0008 For a reserve to offset reductions in state aid distributed to cities and towns under chapter 70 of the General Laws due to unexpected reductions in English language learners..... $4,000,000

**Fact:** Item 7010-0005 (FY 2027) sets aside money for the foundation budget review commission

> provided further, that not less than $250,000 shall be expended for the foundation budget review commission established in section 4 of chapter 70 of the General Laws;

### A12. St. 2026, c. 137, outside sections 64-68, 110, 111 and 135

- Type: public act
- Issuing body: General Court of Massachusetts
- Date: approved July 9, 2026
- URL: https://malegislature.gov/Budget/FY2027/FinalBudget
- Accessed: 2026-12-28
- Pinpoint: sections 64, 65, 66, 67, 68, 110, 111, 133, 135
- File: m-st2026-c137.txt
- Note: Section 64 is the only outside section found that amends chapter 70. Section 65 amends chapter 71, section 89(mm) (Horace Mann charter data). Sections 66-68 amend chapter 71B (transportation cost detail); section 103 sets chapter 71B program prices. The search was of section headings naming chapters 70, 71 and 71B.

**Fact:** Section 64 replaces chapter 70, section 4

> SECTION 64. Chapter 70 of the General Laws is hereby amended by striking out section 4, as appearing in the 2024 Official Edition, and inserting in place thereof the following section:-

**Fact:** Section 111: first commission report by October 31, 2028, using the local contribution study; may review other programs

> SECTION 111. Not later than October 31, 2028, the foundation budget review commission shall file its first report pursuant to section 4 of chapter 70 of the General Laws, inserted by section 64; provided, however, that prior to filing the first report, the commission shall review recommendations and utilize data from the local contribution study completed by the department of elementary and secondary education pursuant to item 7010-0005 of section 2 of chapter 9 of the acts of 2025. If the commission recommendations include proposals that would result in increased costs to the commonwealth the commission shall identify available resources to support any recommendations. The review may include other school finance programs not included in the foundation budget including, but not limited to: (i) aid to rural schools; (ii) charter school costs; (iii) out-of-district special education costs; and (iv) municipal school district transportation costs, including road mileage and geographic area.

**Fact:** Section 65 amends chapter 71, section 89

> SECTION 65. Section 89 of chapter 71 of the General Laws, as so appearing, is hereby amended by striking out subsection (mm) and inserting in place thereof the following 2 subsections:-

**Fact:** Section 66 amends chapter 71B, section 5A

> SECTION 66. Section 5A of chapter 71B of the General Laws, as so appearing, is hereby amended by inserting after the definition of “Approved costs threshold” the following definition:-

**Fact:** Section 135: effective July 1, 2026 unless otherwise provided

> SECTION 135. Except as otherwise provided, this act shall take effect on July 1, 2026.

### A13. St. 2019, c. 132 (Student Opportunity Act)

- Type: public act
- Issuing body: General Court of Massachusetts
- Date: 2019
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2019/Chapter132
- Accessed: 2026-12-28
- Pinpoint: section 6 (tables 1 and 2 of chapter 70, section 3), sections 25, 26, 27, 30
- File: a-st2019-c132.txt
- Note: This is the text as enacted. Current law is the General Laws (A1, A3); the General Laws page does not print the tables.

**Fact:** Table 1, base foundation budget amounts before inflation adjustment (cells follow the column headings)

> Table 1: Base Foundation Budget Amounts | | Administration | Instructional Leadership | Classroom & Specialist Teachers | Other Teaching Services | Professional Development | Instructional Materials, Equipment & Technology | Guidance & Psychological | Pupil Services | Operations & Maintenance | Employee Benefits/Fixed Charges | Special Ed Tuition | Total, all categories | Pre-School | 195.97 | 353.93 | 1,622.88 | 416.22 | 64.18 | 234.89 | 188.97 | 46.96 | 450.66 | 745.55 | 0.00 | 4,320.21 | Kindergarten (half) | 195.97 | 353.93 | 1,622.88 | 416.22 | 64.18 | 234.89 | 188.97 | 46.96 | 450.66 | 745.55 | 0.00 | 4,320.21 | Kindergarten (full) | 391.93 | 707.86 | 3,245.76 | 832.47 | 128.42 | 469.78 | 377.95 | 93.97 | 901.30 | 1,491.09 | 0.00 | 8,640.53 | Elementary | 391.93 | 707.86 | 3,245.72 | 832.47 | 128.44 | 469.78 | 377.95 | 140.93 | 901.30 | 1,491.09 | 0.00 | 8,687.47 | Junior/Middle | 391.93 | 707.86 | 2,856.25 | 599.25 | 139.24 | 469.78 | 377.95 | 230.21 | 977.13 | 1,610.72 | 0.00 | 8,360.32 | High School | 391.93 | 707.86 | 4,200.34 | 498.88 | 135.01 | 751.65 | 394.09 | 530.85 | 947.43 | 1,422.01 | 0.00 | 9,980.05 | Vocational | 391.93 | 707.86 | 7,140.62 | 498.88 | 223.21 | 1,315.37 | 394.09 | 530.85 | 1,773.15 | 1,789.60 | 0.00 | 14,765.56 | Special Ed in-school | 2,704.98 | 0.00 | 8,925.75 | 8,333.85 | 430.57 | 375.82 | 0.00 | 0.00 | 3,021.59 | 3,392.84 | 0.00 | 27,185.40 | Special Ed tuitioned-out | 3,450.56 | 0.00 | 0.00 | 52.71 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 32,761.24 | 36,264.51

**Fact:** Table 2, incremental amounts

> Table 2: Incremental Foundation Budget Amounts | | Administration | Instructional Leadership | Classroom & Specialist Teachers | Other Teaching Services | Professional Development | Instructional Materials, Equipment & Technology | Guidance & Psychological | Pupil Services | Operations & Maintenance | Employee Benefits/Fixed Charges | Special Ed Tuition | Total, all categories | EL PK-5 | 100.50 | 175.87 | 1,231.05 | 175.87 | 50.24 | 125.61 | 75.37 | 25.13 | 301.48 | 276.36 | 0.00 | 2,537.49 | EL 6-8 | 107.79 | 188.62 | 1,320.30 | 188.62 | 53.89 | 134.72 | 80.84 | 26.95 | 323.34 | 296.39 | 0.00 | 2,721.46 | EL High School | 129.34 | 226.35 | 1,584.36 | 226.35 | 64.66 | 161.66 | 97.00 | 32.34 | 388.01 | 355.67 | 0.00 | 3,265.74 | 0-5.99% Low-income | 47.77 | 226.34 | 2,209.55 | 0.00 | 107.20 | 16.43 | 89.47 | 464.92 | 0.00 | 357.41 | 0.00 | 3,519.10 | 6-11.99% Low-income | 50.76 | 240.49 | 2,347.65 | 0.00 | 113.90 | 17.46 | 95.06 | 493.98 | 0.00 | 379.75 | 0.00 | 3,739.05 | 12-17.99% Low-income | 53.74 | 254.64 | 2,485.75 | 0.00 | 120.60 | 18.49 | 100.66 | 523.04 | 0.00 | 402.09 | 0.00 | 3,958.99 | 18-23.99% Low-income | 56.73 | 268.78 | 2,623.85 | 0.00 | 127.30 | 19.51 | 106.25 | 552.09 | 0.00 | 424.43 | 0.00 | 4,178.94 | 24-29.99% Low-income | 59.71 | 282.93 | 2,761.94 | 0.00 | 134.00 | 20.54 | 111.84 | 581.15 | 0.00 | 446.77 | 0.00 | 4,398.88 | 30-35.99% Low-income | 66.88 | 316.88 | 3,093.38 | 0.00 | 150.07 | 23.01 | 125.26 | 650.89 | 0.00 | 500.38 | 0.00 | 4,926.75 | 36-41.99% Low-income | 74.05 | 350.83 | 3,424.81 | 0.00 | 166.15 | 25.47 | 138.68 | 720.63 | 0.00 | 553.99 | 0.00 | 5,454.61 | 42-47.99% Low-income | 81.21 | 384.78 | 3,756.24 | 0.00 | 182.23 | 27.94 | 152.10 | 790.36 | 0.00 | 607.60 | 0.00 | 5,982.48 | 48-53.99% Low-income | 88.38 | 418.74 | 4,087.68 | 0.00 | 198.31 | 30.40 | 165.52 | 860.10 | 0.00 | 661.21 | 0.00 | 6,510.34 | 54-69.99% Low-income | 95.54 | 452.69 | 4,419.11 | 0.00 | 214.39 | 32.87 | 178.94 | 929.84 | 0.00 | 714.83 | 0.00 | 7,038.21 | 70-79.99% Low-income | 107.49 | 509.27 | 4,971.50 | 0.00 | 241.19 | 36.97 | 201.31 | 1,046.07 | 0.00 | 804.18 | 0.00 | 7,917.98 | 80%+ Low-income | 119.43 | 565.86 | 5,523.89 | 0.00 | 267.99 | 41.08 | 223.68 | 1,162.30 | 0.00 | 893.53 | 0.00 | 8,797.76

**Fact:** Section 30: full incorporation not later than FY 2027, subject to appropriation, "equitable and consistent" steps

> SECTION 30. Notwithstanding any general or special law to the contrary, the foundation and increment amounts set forth in section 6 of this act shall be fully incorporated in the general appropriations act not later than fiscal year 2027, subject to appropriation; provided, however, that in each year prior to full incorporation, the general appropriations act shall increase foundation and increment amounts over the prior fiscal year in an equitable and consistent manner.

**Fact:** Section 25: charter reimbursement schedule, 100 per cent from FY 2023

> SECTION 25. Notwithstanding any general or special law to the contrary, appropriations for reimbursements to certain cities, towns and regional school districts of charter school tuition and the per-pupil capital needs component included in the charter school tuition amount for commonwealth charter schools as calculated under subsections (ff) and (gg) of section 89 of chapter 71 of the General Laws shall be made in accordance with the following funding schedule: (i) not less than 75 per cent of the total eligible state obligation in fiscal year 2021; (ii) not less than 90 per cent of the total eligible state obligation in fiscal year 2022; and (iii) not less than 100 per cent of the total eligible state obligation in fiscal year 2023.

**Fact:** Section 26: comptroller fills a shortfall in 7061-9010 from the year-end surplus

> SECTION 26. Notwithstanding any general or special law to the contrary, in fiscal year 2023 and any year thereafter, or upon completion of the funding schedule set forth in section 25 of this act, while certifying the consolidated net surplus in the budgetary funds to the Commonwealth Stabilization Fund pursuant to section 5C of chapter 29 of the General Laws, the comptroller shall consult with the commissioner of elementary and secondary education to determine if the appropriation for line item 7061-9010 meets the full obligation under subsection (gg) of section 89 of chapter 71 of the General Laws.

**Fact:** Section 26, second sentence

> If the obligation is not met, the comptroller shall, prior to transferring funds under said section 5C of said chapter 29, transfer an amount from available funds necessary to fulfill that obligation as calculated by the commissioner of elementary and secondary education.

**Fact:** Section 27: out-of-district transportation phase-in, 100 per cent in FY 2024

> SECTION 27. Notwithstanding any general or special law to the contrary, required out-of-district transportation costs associated with implementing individual education plans of students receiving special education services shall be eligible for reimbursement under section 5A of chapter 71B of the General Laws in accordance with the following schedule: (i) 25 per cent of all required out-of-district transportation costs eligible for reimbursement in fiscal year 2021; (ii) 50 per cent of all required out-of-district transportation costs eligible for reimbursement in fiscal year 2022; (iii) 75 per cent of all required out-of-district transportation costs eligible for reimbursement in fiscal year 2023; and (iv) 100 per cent of all required out-of-district transportation costs eligible for reimbursement in fiscal year 2024.

### A14. St. 2019, c. 41 (FY 2020 budget), section 3

- Type: public act
- Issuing body: General Court of Massachusetts
- Date: 2019
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2019/Chapter41
- Accessed: 2026-12-28
- Pinpoint: section 3
- File: a-st2019-c41.txt
- Note: These are the "base and incremental rates set forth in section 3 of chapter 41" that the current minimum aid adjustment uses (A1).

**Fact:** FY 2020 rates were set in this section

> Notwithstanding the provisions of section 3 of chapter 70 of the General Laws, foundation budget rates shall be set as identified in the tables below.

### A15. St. 2020, c. 227 (FY 2021 budget), section 3

- Type: public act
- Issuing body: General Court of Massachusetts
- Date: 2020
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2020/Chapter227
- Accessed: 2026-12-28
- Pinpoint: section 3
- File: a-st2020-c227.txt
- Note: FY 2021: the 2019 rates were not phased in.

**Fact:** FY 2021 used chapter 41 of 2019 rates plus inflation

> Notwithstanding the provisions of section 3 of chapter 70 of the General Laws, as so amended, foundation budget rates shall be those set in chapter 41 of the acts of 2019, inflated by the “foundation inflation index” as calculated and applied for the fiscal year 2020 foundation budget.

**Fact:** FY 2021 had no minimum aid increment

> There shall be no "minimum aid increment" in fiscal year 2021.

### A16. St. 2021, c. 24 (FY 2022 budget), section 3 and item 7061-0008

- Type: public act
- Issuing body: General Court of Massachusetts
- Date: 2021
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2021/Chapter24
- Accessed: 2026-12-28
- Pinpoint: section 3; item 7061-0008
- File: a-st2021-c24.txt
- Note: No department FY 2022 final-aid page was reachable; FY 2022 figures come from the act.

**Fact:** FY 2022 special education shares 4.83 and 3.83 per cent

> provided further, that the assumed special education enrollment percentage for vocational school students shall be set at 4.83 per cent, the assumed special education enrollment percentage for non-vocational school students shall be set at 3.83 per cent

**Fact:** FY 2022 rates raised by one-sixth of the gap

> shall be increased by one-sixth of the gap between the fiscal year 2021 rates and the target rates established by said chapter 70 and shall be set as identified in the tables below.

**Fact:** FY 2022 settings: 59 per cent, 100 per cent

> provided further, that the total state target local contribution shall be 59 per cent and the effort reduction percentage shall be 100 per cent.

**Fact:** FY 2022 minimum aid $30

> For fiscal year 2022, base aid shall be the amount of chapter 70 school aid provided to the district in the prior fiscal year. Foundation aid shall be the difference between the district’s foundation budget and the required local contribution. Minimum aid shall be the greater of a district’s: (i) minimum aid adjustment less its base aid; and (ii) a district’s foundation enrollment multiplied by $30.

**Fact:** FY 2022 appropriation $5,503,268,224 (enacted)

> 7061-0008 For school aid to cities, towns, regional school districts, counties maintaining agricultural schools, independent vocational schools and independent agricultural and technical schools to be distributed under chapters 70 and 76 of the General Laws and section 3 $5,503,268,224

### A17. DESE, FY2023 Final Chapter 70 Aid and Net School Spending Requirements

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: July 28, 2022 budget; page updated October 7, 2022
- URL: https://www.doe.mass.edu/finance/chapter70/fy2023/chapter-2023.html
- Accessed: 2026-12-28
- Pinpoint: page text
- File: a-dese-ch70-fy23.txt

**Fact:** Enacted aid and increase

> On July 28, 2022 Governor Baker signed the FY2023 state budget that authorizes $5,998,209,887 in Chapter 70 education aid to Massachusetts school districts (7061-0008 and 7061-0009). This budget increases aid by $494.9 million or 8.99% over FY2022. Every operating district receives at least $60 in additional aid per student.

**Fact:** Inflation rates: employee benefits

> A new employee benefits inflation rate is applied to the employee benefits and fixed charges category. This is based on the enrollment-weighted, three-year average premium increase for all Group Insurance Commission plans; for FY2023 the increase is 4.51%. An inflation rate of 4.50% is applied to all other foundation budget rates, based on the U.S. Department of Commerce's state and local government price deflator

**Fact:** Statewide foundation enrollment

> Statewide, foundation enrollment decreased from 907,506 in FY2022 to 903,751 in FY2023, a decrease of 3,755 or 0.4%. Foundation enrollment decreased for 153 districts, while 27 districts experienced enrollment

**Fact:** Low-income enrollment

> Statewide, low-income enrollment for FY2023 is 407,501, compared to 382,088 in FY2022, which included students matched through direct certification or an estimated student count based on FY2016 low-income enrollment.

**Fact:** Settings: 59 per cent, 100 per cent, $60

> Total state target local contribution: 59% Effort reduction: 100% Minimum aid: $60 per pupil

**Fact:** Fraction of gap closed: 2/6

> For FY2023, the rates have been increased by 2/6ths of the gap between the rates in FY2021—the base year used in the calculations—and the final target rates.

**Fact:** Charter reimbursement schedule and FY 2023 amount (enacted)

> The Act requires 75% of the total state obligation to be funded in the first year, 90% in the second, and 100% in subsequent years. The FY2023 budget includes an increase of $89.2 million over the FY2022 GAA for Charter School Tuition Reimbursements (7061-9010) to $243.8 million.

### A18. DESE, FY2024 Final Chapter 70 Aid and Net School Spending Requirements

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: August 9, 2023 budget
- URL: https://www.doe.mass.edu/finance/chapter70/fy2024/chapter-2024.html
- Accessed: 2026-12-28
- Pinpoint: page text
- File: a-dese-ch70-fy24.txt

**Fact:** Enacted aid and increase

> On August 9, 2023, Governor Healey signed the FY2024 state budget that authorizes $6,592,623,086 in Chapter 70 education aid to Massachusetts school districts (7061-0008). This budget increases aid by $594 million or 9.9% over FY2023. Every operating district receives at least $60 in additional aid per student.

**Fact:** Inflation rates: employee benefits

> A new employee benefits inflation rate is applied to the employee benefits and fixed charges category. This is based on the enrollment-weighted, three-year average premium increase for all Group Insurance Commission plans; for FY2024 the increase is 5.16%. An inflation rate of 4.50% is applied to all other foundation budget rates, based on the U.S. Department of Commerce's state and local government price deflator

**Fact:** Statewide foundation enrollment

> Statewide, foundation enrollment increased from 903,751 in FY2023 to 905,106 in FY2024, an increase of 1,355 or 0.15%. Foundation enrollment decreased for 195 districts, while 161 districts experienced enrollment

**Fact:** Low-income enrollment

> Statewide, low-income enrollment for FY2024 is 421,305, compared to 407,501 in FY2023.

**Fact:** Settings: 59 per cent, 100 per cent, $60

> Total state target local contribution: 59% Effort reduction: 100% Minimum aid: $60 per pupil

**Fact:** Fraction of gap closed: 3/6

> For FY2024, the rates have been increased by 3/6ths (or one half) of the gap between the rates in FY2021—the base year used in the calculations—and the final target rates.

### A19. DESE, FY2025 Final Chapter 70 Aid and Net School Spending Requirements

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: July 29, 2024 budget; page updated August 2, 2024
- URL: https://www.doe.mass.edu/finance/chapter70/fy2025/chapter-2025.html
- Accessed: 2026-12-28
- Pinpoint: page text
- File: a-dese-ch70-fy25.txt

**Fact:** Enacted aid and increase

> On July 29, 2024, Governor Healey signed the FY2025 state budget that authorizes $6,901,918,685 in Chapter 70 education aid to Massachusetts school districts (7061-0008). This budget increases aid by $309,295,599 or 4.7% over FY2024. Every operating district receives at least $104 in additional aid per student.

**Fact:** Inflation rates: employee benefits

> A new employee benefits inflation rate is applied to the employee benefits and fixed charges category. This is based on the enrollment-weighted, three-year average premium increase for all Group Insurance Commission plans; for FY2025 the increase is 5.03%. An inflation rate of 1.35% is applied to all other foundation budget rates, based on the U.S. Department of Commerce's state and local government price deflator

**Fact:** Statewide foundation enrollment

> Statewide, foundation enrollment increased from 905,106 in FY2024 to 905,572 in FY2025, an increase of 466 students. Foundation enrollment decreased for 164 districts, while 149 districts experienced enrollment

**Fact:** Low-income enrollment

> Statewide, low-income enrollment for FY2025 is 415,821, compared to 421,305 in FY2024.

**Fact:** Settings: 59 per cent, 100 per cent, $104

> Total state target local contribution: 59% Effort reduction: 100% Minimum aid: $104 per pupil

**Fact:** Fraction of gap closed: 4/6

> For FY2025, the rates have been increased by 4/6ths of the gap between the rates in FY2021—the base year used in the calculations—and the final target rates.

### A20. DESE, FY2026 Final Chapter 70 Aid and Net School Spending Requirements

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: July 4, 2025 budget; page updated August 19, 2025
- URL: https://www.doe.mass.edu/finance/chapter70/fy2026/chapter-2026.html
- Accessed: 2026-12-28
- Pinpoint: page text
- File: a-dese-ch70-fy26.txt

**Fact:** Enacted aid and increase

> On July 4, 2025, Governor Healey signed the FY2026 state budget that authorizes $7,361,864,552 in Chapter 70 education aid to Massachusetts school districts (7061-0008). This budget increases aid by $459,945,867 or 6.7% over FY2025. Every operating district receives at least $150 in additional aid per student.

**Fact:** Inflation rates: employee benefits

> A new employee benefits inflation rate is applied to the employee benefits and fixed charges category. This is based on the enrollment-weighted, three-year average premium increase for all Group Insurance Commission plans; for FY2026 the increase is 6.13%. An inflation rate of 1.93% is applied to all other foundation budget rates, based on the U.S. Department of Commerce's state and local government price deflator

**Fact:** Statewide foundation enrollment

> Statewide, foundation enrollment decreased from 905,572 in FY2025 to 905,254 in FY2026, a decrease of 318 students. Foundation enrollment decreased for 196 districts, while 118 districts experienced enrollment

**Fact:** Low-income enrollment

> Statewide, low-income enrollment for FY2026 is 419,861, compared to 415,821 in FY2025.

**Fact:** Settings: 59 per cent, 100 per cent, $150

> Total state target local contribution: 59% Effort reduction: 100% Minimum aid: $150 per pupil

**Fact:** Fraction of gap closed: 5/6

> For FY2026, the rates have been increased by 5/6ths of the gap between the rates in FY2021—the base year used in the calculations—and the final target rates.

### A21. DESE, FY2027 Final Chapter 70 Aid and Net School Spending Requirements

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: July 9, 2026; page updated July 28, 2026
- URL: https://www.doe.mass.edu/finance/chapter70/fy2027/chapter-2027.html
- Accessed: 2026-12-28
- Pinpoint: page text
- File: m-dese-ch70-fy27.txt

**Fact:** Enacted aid and increase

> On July 9, 2026, Governor Healey signed the FY2027 state budget that authorizes $7,658,399,506 in Chapter 70 education aid to Massachusetts school districts (7061-0008). This budget increases aid by $296,534,954 or 4.03% over FY2026. Every operating district receives at least $160 in additional aid per student.

**Fact:** Inflation rates: employee benefits

> A new employee benefits inflation rate is applied to the employee benefits and fixed charges category. This is based on the enrollment-weighted, three-year average premium increase for all Group Insurance Commission plans; for FY2027 the increase is 8.29%. An inflation rate of 2.76% is applied to all other foundation budget rates, based on the U.S. Department of Commerce's state and local government price deflator

**Fact:** Statewide foundation enrollment

> Statewide, foundation enrollment decreased from 905,307 in FY2026 to 890,681 in FY2027, a decrease of 14,626 students. Foundation enrollment decreased for 235 districts, while 82 districts experienced enrollment

**Fact:** Low-income enrollment

> Statewide, low-income enrollment for FY2027 is 400,805, compared to 419,861 in FY2026.

**Fact:** Settings

> Total state target local contribution: 59% Effort reduction: 100% Minimum aid: $160 per pupil

**Fact:** 6/6 of the gap, final target rates

> For FY2027, the rates have been increased by 6/6ths of the gap between the rates in FY2021—the base year used in the calculations—and represent the final target rates.

**Fact:** Inflation 2.76 per cent

> An inflation rate of 2.76% is applied to all other foundation budget rates, based on the U.S. Department of Commerce's state and local government price deflator.

**Fact:** Minimum aid guarantee: every district gets FY 2026 aid plus $160 a student

> Finally, the formula's minimum aid provision guarantees all districts receive at least the same amount of aid in FY2027 as they did in FY2026 plus a $160 per pupil increase.

**Fact:** Charter: facilities rate $1,288, 100-60-40 reimbursement, $200 million (enacted)

> Finally, the facilities component of the tuition rate is $1,288 per pupil, with this cost fully reimbursed by the state as in prior years. The reimbursement formula for transitional aid to districts reflects the change enacted by Section 38 of the FY20 budget, which provided for a reimbursement of 100% of any tuition increase in the first year, 60% in the second year, and 40% in the third year. Funding for first year reimbursements is prioritized first, followed by funding for second year reimbursements. The FY2027 budget includes $200 million for charter school tuition reimbursements (7061-9010), an increase of $1.4 million from the FY2026 GAA.

**Fact:** Reimbursement formula

> The reimbursement formula for transitional aid to districts reflects the change enacted by Section 38 of the FY20 budget, which provided for a reimbursement of 100% of any tuition increase in the first year, 60% in the second year, and 40% in the third year.

### A22. DESE, FY27 Chapter 70 Aid and Required Contribution Calculations

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: July 9, 2026
- URL: https://www.doe.mass.edu/finance/chapter70/fy2027/chapter-2027-whitepaper.docx
- Accessed: 2026-12-28
- Pinpoint: Summary of how the formula works; How the Student Opportunity Act changes the foundation budget; Appendix A
- File: m-dese-fy27-whitepaper.txt
- Note: The page says statewide low-income enrollment "for FY26 is 400,805"; A20 and A21 give 419,861 for FY 2026 and 400,805 for FY 2027.

**Fact:** 62 districts receive foundation aid; others get $160 per pupil

> In FY27, the Chapter 70 aid calculation begins with each district's FY26 Chapter 70 amount. If the sum of that amount and the required local contribution is less than the district's foundation budget, then foundation aid is added to cover the gap; 62 districts receive foundation aid in FY27. Otherwise, districts receive minimum aid increases of $160 per pupil.

**Fact:** Target share 59 per cent; maximum local share 82.5 per cent

> The target calculations assume that local contributions in total should cover 59 percent of the statewide foundation budget (target local share), with state aid covering the remaining 41 percent (target aid share). The target local share and target aid share for any individual city or town will vary in proportion to the municipality's wealth. The target calculation also includes a maximum local share of 82.5 percent, thus ensuring that all communities will get some minimum amount of state funding.

**Fact:** Statewide foundation budget $15.83 billion

> The total statewide foundation budget in FY27 is $15.83 billion, an increase of $516.3 million or 3.37 percent over FY26.

**Fact:** Sixth year of implementation; final sixth

> From FY24 - FY26, the rates were increased each year in all five areas by 1/6th of the gap between the FY21 rates and the final target rates. In FY27, the rates have been increased by the final 1/6th of the gap, resulting in an overall increase of 6/6th or 100% of the targets since FY21.

**Fact:** Inflation computation and the 4.50 per cent cap

> An inflation increase of 2.76 percent has been applied to all other foundation budget rates, based on the U.S. Department of Commerce’s state and local government price deflator and capped at the 4.50 percent maximum set in the SOA. In accordance with the Chapter 70 statute, inflation is defined as the ratio of the current year's third-quarter inflation index (2025 = 134.09) to the prior year's third-quarter index (2024 = 130.49) before applying the cap.

**Fact:** Minimum aid adjustment is a hold-harmless

> The SOA also adds a new minimum aid adjustment to the formula. This provides hold harmless aid to school districts that would otherwise have higher aid levels if the SOA were not implemented.

**Fact:** Uniform percentages for FY 2027

> For FY27, the property percentage is set at 0.331 percent and is applied to each municipality's 2024 aggregate equalized property valuation. The income percentage is set at 1.5899 percent and is applied to each municipality's aggregate total personal income, as reported to the Department of Revenue (DOR) by local residents for the 2023 calendar year.

**Fact:** 193 communities at the 82.5 per cent maximum

> In FY27, the formula assigns 193 communities their maximum local contribution (i.e., 82.5 percent of foundation).

**Fact:** 175 per cent rule affects 13 communities

> In addition, municipalities with combined effort yields equal to or greater than 175 percent of foundation cannot have local contribution requirements less than 82.5 percent of foundation. This change impacts 13 communities, adding $953 thousand to their contribution requirements.

**Fact:** State average growth factor 4.73 per cent

> The state average MRGF is 4.73 percent.

**Fact:** 87 of 351 contributions brought down to target

> If the preliminary local contribution is greater than the target local contribution, contributions are brought down to target, closing 100 percent of the gap to determine the required local contribution. In FY27, this impacts contributions for 87 or 25 percent of the 351 cities and towns.

**Fact:** 263 below target; $51.7 million of increments

> In FY27, 263 cities and towns have preliminary contributions that are below target by $655.4 million. Those who fall below by more than 2.5 percent are required to make additional increments totaling $51.7 million to get closer to their effort goals.

**Fact:** Allocation of a town contribution among its districts

> Most cities and towns belong to at least one regional school district. Some operate a local district and are members of as many as three regionals. A municipality's total contribution is apportioned among the various districts to which it belongs, based on each district's share of the total foundation budget for all of the municipality's students.

**Fact:** Preschool and half-day kindergarten students count as half in total foundation enrollment

> A district’s total foundation enrollment equals the sum the above full-day headcounts plus the students in pre-kindergarten and half-day kindergarten divided by two (to reflect their relative full-time equivalency).

### A23. St. 2025, c. 9 (FY 2026 budget), item 7010-0005: local contribution study

- Type: public act
- Issuing body: General Court of Massachusetts
- Date: 2025
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2025/Chapter9
- Accessed: 2026-12-28
- Pinpoint: item 7010-0005
- File: a-st2025-c9.txt

**Fact:** DESE to study the local contribution formula

> provided further, that not less than $200,000 shall be expended for the department to study and make recommendations to improve the adequacy and equitability of the formula to determine a municipality’s target local contribution and required local contribution, as those terms are defined in section 2 of chapter 70 of the General Laws; provided further, that said study and recommendations shall include, but not be limited to: (i) the adequacy and equity of the methodology used to determine a municipality’s target local contribution and required local contribution as a measure of a municipality’s ability to contribute to its foundation budget;

**Fact:** Study topics include Proposition 2 1/2 and the 82.5 per cent cap

> (v) the impact of the growing number of municipalities that are subject to the 82.5 per cent maximum local required contribution cap; (vi) the number of municipalities receiving minimum per pupil aid and the impact of such aid on those municipalities; (vii) the impact of section 21C of chapter 59 of the General Laws on municipalities and their ability to make their required local contributions;

**Fact:** Final report due June 30, 2026

> provided further, that not later than June 30, 2026, the department shall submit its final report to the joint committee on education and the house and senate committees on ways and means, which shall include any recommendations for regulatory and legislative changes

### A24. 603 CMR 10.00, School Finance and Accountability

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE) (Board regulation)
- Date: most recently amended June 25, 2013
- URL: https://www.doe.mass.edu/lawsregs/603cmr10.html
- Accessed: 2026-12-28
- Pinpoint: 10.06(1)-(6)
- File: a-cmr10.txt

**Fact:** Last amendment

> Most Recently amended by the Board of Education: June 25, 2013.

**Fact:** 10.06(2): what counts as net school spending

> (2) The sum of the following expenditures for public education from local revenues and Massachusetts General Laws M.G.L. c. 70 school aid, reported in accordance with 603 Code of Massachusetts Regulations CMR 10.04 and 10.05 and the guidelines published by the Department, shall be considered a school district's annual net school spending for purposes of determining compliance with the requirements of Massachusetts General Laws M.G.L. c. 70: (a) district and school site administrative services and materials; (b) student instructional services, materials and equipment; (c) student support services; including attendance, health services, food services (not including the cost of food), and school security; (d) student activities; including athletics, performance groups and clubs; (e) operation and routine maintenance of school facilities and equipment; (f) extraordinary maintenance of school facilities; (g) health insurance and retirement contributions for current school district employees; (h) non-employee insurance; (i) rental or lease of land, buildings, or building space for student instruction or school administration purposes for a period not exceeding three years; (j) interest on short term borrowing in anticipation of revenue to fund current year operating expenses, except in a year when state aid payments to the district or municipality have been delayed or forfeited for failure to comply with student or financial data reporting requirements; (k) tuition and related charges for students attending other public schools, collaborative programs, or private schools by agreement of the school committee or assignment by a state agency; (l) assessments, minus any reimbursements, for school choice and charter school students attending schools outside the district; (m) the cost of health insurance for retired teachers in a school district where such costs were considered by the Department to be part of the district's net school spending in fiscal year 1994.

**Fact:** 10.06(3): revenues subtracted

> (3) In calculating actual or estimated net school spending, a city, town or regional school district's total expenditures for the items specified in 603 Code of Massachusetts Regulations CMR 10.06(2) shall be reduced by the school district or municipality's general fund receipts for tuition received for students attending the district's schools, earnings on investments by the school district, rental fees for the use of school district facilities, insurance reimbursements for services provided to students in the district's schools, reimbursements pursuant to Massachusetts General Laws M.G.L. c. 40S, and any other general fund revenues generated by the school district available to support current year operating expenses.

**Fact:** 10.06(4): compliance comparison

> (4) The Department shall compare each school district's net school spending in the prior fiscal year with the net school appropriation required by Massachusetts General Laws M.G.L. c. 70, § 6 to determine the district's compliance with Massachusetts General Laws M.G.L. c. 70 net school spending requirements.

**Fact:** 10.06(5): carried-forward deficiency

> (5) The Commissioner shall, after receipt of a district's End-of-Year Financial Report, notify the school district superintendent and municipal officials of any prior year spending deficiency and resulting expenditure obligation carried forward into the current fiscal year pursuant to Massachusetts General Laws M.G.L. c. 70, § 11. In such instances, any funds remaining in the school district's account at the close of the fiscal year shall be reserved by the municipal accountant or regional school treasurer and shall be made available to the school district without further appropriation. If the amount of the prior year's net school spending deficiency is greater than the amount of the school district's unspent funds available to be carried forward, an amount sufficient to meet the carried forward spending obligation must be appropriated by the municipality or municipalities responsible for the financial support of the school district.

**Fact:** 10.06(6): aid reduction

> (6) If, in any fiscal year, a district's actual expenditures for public education are less than the amount required under Massachusetts General Laws M.G.L. c. 70 taking into consideration any permitted carry-forward, the Department shall direct the Commissioner of Revenue to reduce the district's state school aid distribution by the amounts set forth in Massachusetts General Laws M.G. L. c. 70, § 11. When a deduction is so taken, there shall be no corresponding reduction in the district's net school spending requirement for the current year.

### A25. DESE, Guidance Concerning Retiree Health Insurance and Section 260 of the FY15 State Budget

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: about 2014-2015 (undated; votes due before June 1, 2015)
- URL: https://www.doe.mass.edu/finance/chapter70/RetireeHInsurance-Section260.docx
- Accessed: 2026-12-28
- Pinpoint: opening paragraphs
- File: a-dese-retiree260.txt
- Note: Old count: 127 districts is as of the guidance. No current count found.

**Fact:** 127 districts may not count retired teacher health insurance

> Currently there are 127 school districts that are not allowed to count their retired teachers health insurance toward meeting their Chapter 70 net school spending requirements, because that expense was not included in their requirements in FY’94, the first year of implementation of the Education Reform Act of 1993.

**Fact:** Local option to phase it in

> Section 260 of the FY’15 state budget authorizes local governing bodies to determine by majority vote to begin a four-year phase-in toward including this cost when actual net school spending is calculated. The phase-in would begin in FY16. The section gives the commissioner of education discretion to delay or limit the implementation in certain underperforming districts.

### A26. DESE, Compliance With Net School Spending Requirements (page)

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: updated August 19, 2026
- URL: https://www.doe.mass.edu/finance/chapter70/compliance.html
- Accessed: 2026-12-28
- Pinpoint: page text
- File: a-dese-compliance.txt

**Fact:** Consequences of non-compliance

> The Commonwealth's school finance statute, Chapter 70 of the General Laws, establishes an annual net school spending requirement for each Massachusetts school district. Failure to comply with this requirement may result in non-approval of a municipality's tax rate, enforcement action by the Attorney General, or loss of state aid.

**Fact:** Data source

> Detailed data about prior year expenditures and current year budgets are submitted annually on each school district's End-of-Year Pupil and Financial Report. Once a district's information has passed DESE review, its compliance report is published on this website.

### A27. DESE, Chapter 70 Net School Spending Compliance, FY25 (workbooks comply-fy2025.xlsx and nss-fy2025.xlsm)

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: data as of July 2026
- URL: https://www.doe.mass.edu/finance/chapter70/comply-fy2025.xlsx and https://www.doe.mass.edu/finance/chapter70/nss-fy2025.xlsm
- Accessed: 2026-12-28
- Pinpoint: sheet ComplySum (column headings; district rows); sheet Report
- File: a-dese-comply-fy25.txt, a-dese-nss-fy25.txt
- Note: This is the department's own statement of stage: FY 2025 is "Actual", FY 2026 is "Budgeted". Row cells are as extracted: required NSS, actual NSS, difference, actual as % of required, foundation budget, actual as % of foundation, then FY 2026 required, budgeted, change, difference, %, foundation budget, %.

**Fact:** Data date and scope

> Data as of July 2026 Office of School Finance Net School Spending (NSS) and Foundation Budget FY25 and FY26 318 Districts Reporting

**Fact:** Column headings: FY25 actual, FY26 budgeted

> LEA | District Name | FY25 Required NSS | FY25 Actual NSS | FY25 Amt Over or Under Req'd | Actual as % of Req'd | FY25 Foundation Budget | Actual NSS as % of Foundation

**Fact:** Abington: FY 2025 required and actual, FY 2026 required and budgeted net school spending

> 0001 | Abington | 32236385 | 36623076.619999997 | 4386691.6199999973 | 1.1360788940819511 | 32236384.530000001 | 1.1360789106457527 | 33612890 | 38802069.460000001 | 5.9497809608110519E-2

**Fact:** Brockton: FY 2025 required and actual, FY 2026 required and budgeted net school spending

> 0044 | Brockton | 321491912.48652744 | 307566021.76501989 | -13925890.721507549 | 0.9566835426316016 | 314919037.39999998 | 0.97665109198958799 | 358646735.72150755 | 351050737.63530827 | 0.14138335444449923

**Fact:** Wellesley: FY 2025 required and actual, FY 2026 required and budgeted net school spending

> 0317 | Wellesley | 54537874 | 109790839.59199999 | 55252965.591999993 | 2.0131118347590884 | 53567076.590000004 | 2.0495955086803437 | 55002556 | 116193655.18799999 | 5.8318304330250773E-2

**Fact:** Hoosac Valley: FY 2025 required and actual, FY 2026 required and budgeted net school spending

> 0603 | Hoosac Valley | 18240973 | 20351060.134999994 | 2110087.1349999942 | 1.1156784309148418 | 18240972.629999999 | 1.11567845354527 | 19020586 | 21278180 | 4.5556342463237781E-2

**Fact:** Mohawk Trail: FY 2025 required and actual, FY 2026 required and budgeted net school spending

> 0717 | Mohawk Trail | 13524402.000000896 | 19273812.879462734 | 5749410.8794618379 | 1.4251138704292772 | 11760100.91 | 1.6389156034429584 | 13760775.000000896 | 19684577.209999997 | 2.1312043086967727E-2

**Fact:** Boston: FY 2025 required and actual, FY 2026 required and budgeted net school spending

> 0035 | Boston | 1182075543 | 1629284358.2916844 | 447208815.29168439 | 1.3783250723187361 | 1145949554 | 1.4217766851992548 | 1252532101 | 1669053924.2388425 | 2.4409223438968477E-2

**Fact:** FY26 compliance view is budgeted

> Chapter 70 Net School Spending Compliance, Budgeted FY26

### A28. DESE, Chapter 70 District Profile workbook (profile.xlsx)

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: file read December 28, 2026
- URL: https://www.doe.mass.edu/finance/chapter70/profile.xlsx
- Accessed: 2026-12-28
- Pinpoint: sheet Summary
- File: a-dese-profile.txt
- Note: In the district table FY 2026 is marked "FY26*" and the per-pupil table labels it "Budgeted"; FY 2025 carries no mark.

**Fact:** Footnote mark for budgeted year

> * Budgeted

**Fact:** What net school spending includes and excludes, in the workbook

> Net School Spending includes municipal indirect spending for schools but excludes capital expenditures, transportation, grants and revolving funds.

### A29. General Laws chapter 71, section 16B (regional budgets and assessments)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter71/Section16B
- Accessed: 2026-12-28
- Pinpoint: section 16B
- File: a-gl-ch71-s16B.txt

**Fact:** Two-thirds vote; apportionment by the regional agreement

> The regional district school committee, by a two-thirds vote of all its members, shall annually determine the amounts necessary to be raised, after deducting the amount of aid such district is to receive pursuant to section sixteen D, to maintain and operate the district school or schools during the next fiscal year, and amounts required for payment of debt and interest incurred by the district which will be due in the said year, and shall apportion the amount so determined among the several municipalities in accordance with the terms of the regional school district agreement.

**Fact:** Members may reallocate required contributions by unanimous approval

> The members of a regional school district, including a vocational regional school district, may elect to reallocate the sum of their required local contributions to the district in accordance with the regional agreement; provided, however, that the total sum of their required contributions shall not be decreased.

**Fact:** Budget needs approval of two-thirds of members

> The annual regional school district budget as adopted by a two-thirds vote of the regional school district committee shall require the approval of two-thirds of the local appropriating authorities of the member municipalities. The regional school district budget so approved shall be apportioned between or among the member municipalities and paid in accordance with the terms of the agreement.

**Fact:** No budget by December 1: state takes over operation

> In the event a budget is not adopted by December first in any year, the department shall assume operation of the district and funds for same shall be deducted from local aid distributed to member towns.

### A30. 603 CMR 41.00, Regional School Districts

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE) (Board regulation)
- Date: most recently amended September 30, 2025
- URL: https://www.doe.mass.edu/lawsregs/603cmr41.html
- Accessed: 2026-12-28
- Pinpoint: 41.01 definitions; 41.05
- File: a-cmr41.txt

**Fact:** Alternative assessment method

> Alternative Assessment Method. The calculation of members' assessments pursuant to the local option provided in the fourth paragraph of Massachusetts General Laws M.G.L. c. 71, § 16B. Each such assessment shall be allocated pursuant to the assessment provisions of the regional agreement. Each member's assessment shall be the sum of the following amounts: (a) the member's share of the regional school district's net school spending, as defined by Massachusetts General Laws M.G.L. c. 70, § 2, and (b) the member's share of costs for transportation, capital and debt service, and all other expenditures not included in the regional school district's net school spending.

**Fact:** Statutory assessment method

> Statutory Assessment Method. The calculation of members' assessments pursuant to the provisions of Massachusetts General Laws M.G.L. c.70, § 6. Each assessment shall be the sum of the following amounts: (a) the member's required local contribution to the regional school district as determined by the Commissioner; (b) the member's share of that portion of the regional school district's net school spending, as defined by Massachusetts General Laws M.G.L. c.70, § 2, that exceeds the total required local contribution for all members, this share to be allocated pursuant to the assessment provisions of the regional agreement; and (c) the member's share of costs for transportation, capital and debt service, and all other expenditures not included in the regional school district's net school spending, this share to be allocated pursuant to the assessment provisions of the regional agreement.

**Fact:** Alternative method needs approval of all members

> (b) The use of the alternative assessment method shall require the approval of the local appropriating authorities of all the members; such approval may be given by separate positive votes of the local appropriating authorities of all the members to approve the use of the alternative assessment method and positive votes of two-thirds of the local appropriating authorities of the members to approve the budget. If a separate vote is not taken to approve the use of the alternative assessment method, the approval of the budget or the assessment based on the alternative assessment method by a local appropriating authority shall be deemed approval of the method.

### A31. General Laws chapter 71B, section 5A (special education circuit breaker)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: text includes 2026, 137 insertions effective July 1, 2026
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter71B/Section5A
- Accessed: 2026-12-28
- Pinpoint: section 5A(a)-(c), (f), (h)
- File: a-gl-ch71b-s5A.txt

**Fact:** Threshold: $45,793 in FY 2020, then indexed

> "Approved costs threshold'', $45,793 in fiscal year 2020 and adjusted by the foundation inflation index, as defined in section 2 of chapter 70, in each subsequent year.

**Fact:** Program covers instruction and out-of-district transportation; outside chapter 70 and base aid

> (b) There shall be, subject to appropriation, a special education reimbursement program. The program shall reimburse municipalities for the eligible instructional costs and for the cost of required out-of-district transportation associated with implementing individual education plans of students receiving special education services pursuant to this chapter. The reimbursements shall be in addition to amounts distributed pursuant to chapter 70 and shall not be included in the calculation of base aid, as defined in said chapter 70, for any subsequent fiscal year.

**Fact:** 75 per cent above the threshold

> The costs of programs shall be reimbursed at 75 per cent of all the instructional and transportation costs that exceed the approved costs threshold.

**Fact:** 100 per cent for certain students

> Notwithstanding the preceding paragraph, the reimbursement rate for students who have no parent or guardian living in the commonwealth and for any school age child placed in a school district other than a home town by, or under the auspices of, the department of transitional assistance or the department of children and families shall be 100 per cent of all instructional and transportation costs that exceed the approved costs threshold.

**Fact:** Based on prior-year costs, paid quarterly

> (f) Reimbursements shall be made based on the previous year's per pupil instructional costs, as pursuant to subsection (c), in compliance with department of education audits and procedures. Reimbursements shall be made in 4 quarterly payments to coincide with the distribution of funds made available pursuant to said chapter 70. Each quarterly payment shall be equal to 25 per cent of the estimated reimbursements for the previous year's submissions, subject to appropriation.

**Fact:** Priority to instructional costs if short

> (h) If in a fiscal year the amount appropriated pursuant to this section is less than the amount prescribed in subsection (c), then priority shall be given to instructional costs.

### A32. DESE, Circuit Breaker Threshold and Reimbursement Rates

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: updated July 20, 2026
- URL: https://www.doe.mass.edu/finance/circuitbreaker/rates.html
- Accessed: 2026-12-28
- Pinpoint: table of historic thresholds
- File: a-dese-cb-rates.txt
- Note: Columns: services provided year, instruction rate, transportation rate, threshold, inflation index. Reimbursement paid in FY 2027 is for FY 2026 services. The FY 2026 and FY 2027 rates are "TBD".

**Fact:** FY 2023-2027 rows

> FY 2023 | 75.00% | 57.76% of 100% of eligible costs | $49,494 | 4.50% | FY 2024 | 75.00% | 75.00% 7 | $51,721 | 4.50% | FY 2025 | 75.00% | 67.89% | $52,419 | 1.35% | FY 2026 | TBD | TBD | $53,431 | 1.93% | FY 2027 | TBD | TBD | $54,906 | 2.76%

**Fact:** Full funding means 75 per cent

> Funds disbursed through the Circuit Breaker Program are subject to annual legislative appropriation. When fully funded, the program reimburses districts for 75% of costs exceeding the annual per-student claim threshold.

### A33. DESE, Circuit Breaker Payments

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: updated December 18, 2026
- URL: https://www.doe.mass.edu/finance/circuitbreaker/payments/default.html
- Accessed: 2026-12-28
- Pinpoint: statewide table
- File: a-dese-cb-payments.txt

**Fact:** FY 2025 and FY 2026 statewide payments (actual)

> FY 2025 | 10,703 | $580,089,557 | $8,000,000 | $588,089,557 | FY 2026 | 10,763 | $654,908,055 | $8,730,418 | $663,638,473

### A34. General Laws chapter 71, section 16C (regional school transportation)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter71/Section16C
- Accessed: 2026-12-28
- Pinpoint: section 16C
- File: a-gl-ch71-s16C.txt

**Fact:** Full reimbursement, subject to appropriation; none within 1.5 miles

> The regional school district shall be subject to all laws pertaining to school transportation; and when the agreement provides for the furnishing of transportation by the regional school district, the regional school district shall be obliged to provide transportation for all school children in grades kindergarten through twelve and the commonwealth shall reimburse such district to the full extent of the amounts expended for such transportation, subject to appropriation; provided, however, that no reimbursement for transportation between school and home shall be made on account of any pupil who resides less than one and one-half miles from the school of attendance, measured by a commonly traveled route.

**Fact:** Payment by November 20

> The state treasurer shall annually, on or before November twentieth, pay to the regional school districts, subject to appropriation, the sums required for such reimbursement and approved by the commissioner of education.

### A35. DESE, FY2025 transportation reimbursement workbook

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: FY 2025
- URL: https://www.doe.mass.edu/finance/transportation/reimbursement/fy2025.xlsx
- Accessed: 2026-12-28
- Pinpoint: sheets Regional, Homeless, Voc OOD (header rows and totals)
- File: a-dese-transport-fy25.txt
- Note: Latest year published. Totals rows: regional entitlement column total is not labeled as such in the extraction, so read the workbook before using totals.

**Fact:** FY 2025 regional reimbursement rate 84.834 per cent (actual)

> LEA | DOR | LEA Name | Entitlement | Reimb (rounded) 84.834%

**Fact:** Adams Cheshire (Hoosac Valley) row

> 603 | 603 | ADAMS CHESHIRE | 427079 | 362309

**Fact:** Homeless totals: entitlement, reimbursement

> 46935881.038367972 | 28675231

### A36. DESE, memo to the Board on the Senate Ways and Means FY 2027 budget

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: May 2026
- URL: https://www.doe.mass.edu/bese/docs/fy2026/2026-05/item3.docx
- Accessed: 2026-12-28
- Pinpoint: Transportation Reimbursements
- File: a-dese-bese-2026-05.txt
- Note: PROPOSED stage, not enacted. The enacted items (A11) differ in structure: $57,162,492 in 7035-0006 plus part of $58,415,894 in 1596-2451. No enacted-year percentage was found.

**Fact:** Projected 90 per cent regional reimbursement under the Senate committee proposal

> The FY27 SWM budget also proposes $114.1M for Regional School Transportation (7035-0006) and $1.4M Non-Resident Vocational Transportation (7035-0007). This funding level should reimburse regional school transportation at 90% of the projected entitlement and 25% of the Non-Resident-Vocational entitlement.

**Fact:** Projected 56.1 per cent homeless reimbursement (proposed)

> Homeless Student Transportation (7035-0008) is funded at $35.2M, an increase of $6.5M over the current fiscal year. SWM funds the program consistent with the Governor and House for FY27. This funding level should reimburse Homeless Student Transportation at 56.1% of the projected entitlement.

### A37. DESE, FY2027 Rural School Aid (page)

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: FY 2027
- URL: https://www.doe.mass.edu/finance/chapter70/foundation/fy2027-rural-school-aid.html
- Accessed: 2026-12-28
- Pinpoint: page text
- File: m-dese-rural-fy27.txt

**Fact:** $20 million: $16 million from the FY 2027 budget and $4 million from the FY 2026 Fair Share supplemental

> The Department is distributing $20 million in Rural School Aid funding in fiscal year 2027, including $16 million from the fiscal year 2027 General Appropriations Act (GAA) (line item 7061-9813 ) and $4 million from the fiscal year 2026 Fair Share Supplemental Budget.

**Fact:** Eligibility and 67 districts

> In accordance with the line-item language, the Department identified districts eligible for Rural School Aid based on student density (not more than 35 students per square mile) and per capita income (less than $58,132 per capita according to 2023 data from the Department of Revenue). Based on these criteria, there are 67 school districts eligible to receive Rural School Aid in fiscal year 2027 .

**Fact:** Priority groups and proration by target aid

> Rural School Aid is allocated across three priority groups based on student density. Priority 1 districts serve not more than 11 students per square mile, Priority 2 districts serve more than 11 and not more than 21 students per square mile, and Priority 3 districts serve more than 21 and not more than 35 students per square mile. The Department allocated $10.0 million (50 percent) for Priority 1 districts, $6 million (30 percent) for Priority 2 districts, and $4 million (20 percent) for Priority 3 districts. The Rural School Aid that districts in each priority group receive is based on a prorated share of their fiscal year 2027 Chapter 70 target aid.

### A38. DESE, FY2027 Rural School Aid district list (fy2027-rural-school-aid.xlsx)

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: FY 2027
- URL: https://www.doe.mass.edu/finance/chapter70/foundation/fy2027-rural-school-aid.xlsx
- Accessed: 2026-12-28
- Pinpoint: sheet RuralSchoolAid
- File: a-dese-rural-fy27-list.txt
- Note: Last cell of each row is the total FY27 award. Mohawk Trail $894,209.23; Hoosac Valley $390,557.69. No row for Abington, Boston, Brockton or Wellesley appears in the list.

**Fact:** Mohawk Trail award

> 717 | Mohawk Trail | 1 | 735.00000000734997 | 228.72999999999996 | 3.2133957067605916 | 1 | 30767 | 1 | 1 | P1 | 0.3468 | 12109031.570121091 | 4199412.1485179942 | 5713.4859162938783 | 4199412.1485179942 | 8.9420922929550145E-2 | 894209.22929550149 | 0.21293676297314018 | - | - | - | - | - | - | - | - | 894209.23

**Fact:** Hoosac Valley award

> 603 | Hoosac Valley | 1 | 1121 | 49.7 | 22.555331991951707 | 1 | 31941 | 1 | 1 | P3 | 0.59399999999999997 | 19737213.429999996 | 11723904.777419997 | 10458.434234986617 | - | - | - | - | - | - | - | - | 11723904.777419997 | 9.7639423273419665E-2 | 390557.69

### A39. DESE, FY2026 Supplemental Rural School Aid

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: updated June 16, 2026
- URL: https://www.doe.mass.edu/finance/chapter70/foundation/fy2026-supplemental.html
- Accessed: 2026-12-28
- Pinpoint: page text
- File: a-dese-rural-fy26-supp.txt

**Fact:** FY 2026: $4 million supplemental on $12 million

> The fiscal year 2026 supplemental budget includes $4 million in additional funding for the Rural School Aid program in addition to the $12 million included in the fiscal year 2026 General Appropriations Act (GAA).

### A40. General Laws chapter 71, section 89(ff)-(gg) (charter tuition and reimbursement)

- Type: statute
- Issuing body: General Court of Massachusetts
- Date: current as fetched
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter71/Section89
- Accessed: 2026-12-28
- Pinpoint: subsections (ff), (gg)
- File: a-gl-ch71-s89.txt

**Fact:** (ff): tuition reflects the sending district's per pupil spending

> (ff) Commonwealth charter schools shall be funded as follows: the commonwealth shall pay a tuition amount to the charter school, which shall be the sum of the tuition amounts calculated separately for each district sending students to the charter school. Tuition amounts for each sending district shall be calculated by the department using the formula set forth herein, to reflect, as much as practicable, the actual per pupil spending amount that would be expended in the district if the students attended the district schools. The tuition amount shall be calculated separately for each district sending students to a charter school, and for each charter school to which a district sends students. Each district's per pupil tuition amount for each charter school to which it sends students shall include a per pupil foundation budget component, adjusted to reflect the actual net school spending in the sending district, and a per pupil facilities component.

**Fact:** (ff): tuition deducted from the sending district's state school aid

> The state treasurer is hereby authorized and directed to deduct a district's total charter school tuition amount, as calculated herein, from the total state school aid, as defined in section 2 of said chapter 70, of the district in which the student resides prior to the distribution of said aid.

**Fact:** (ff): facilities funding not less than $1,088 per pupil

> The department shall, subject to appropriation, provide funding to charter schools for a portion of the per pupil facilities needs component included in the charter tuition amount and shall reimburse the sending school districts for said costs. In fiscal year 2023 and thereafter, such funding shall not be less than $1,088 per pupil.

**Fact:** (gg): 100, 60, 40 per cent reimbursement, subject to appropriation

> (gg) Any district whose total charter school tuition amount is greater than its total charter school tuition amount for the previous year shall be reimbursed by the commonwealth in accordance with this paragraph and subject to appropriation; provided, however, that no funds for said reimbursements shall be deducted from funds distributed pursuant to chapter 70. The district's reimbursement shall be 100 per cent of the increase in the year in which the increase occurs, 60 per cent of the increase in the year following the increase and 40 per cent of the increase in the second year following the increase.

### A41. NCES, Revenues and Expenditures for Public Elementary and Secondary Education: School Year 2023-24 (Fiscal Year 2024), NCES 2026-008

- Type: agency document
- Issuing body: National Center for Education Statistics
- Date: May 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-28
- Pinpoint: tables 1, 2, 4
- File: a-nces-fy24.txt
- Note: Table 1 is in thousands of dollars, columns: total revenue, local, state, federal, total expenditures, current, capital outlay, other. Massachusetts total $25,557,970,000; local $12,755,197,000; state $10,791,502,000; federal $2,011,271,000.

**Fact:** Table 1 column headings

> Revenues [in thousands of dollars] Expenditures [in thousands of dollars] State or jurisdiction Total Local1 State Federal2 Total Total current3 Capital outlay4 Other5

**Fact:** Table 1, Massachusetts

> Massachusetts 25,557,970 12,755,197 10,791,502 2,011,271 26,009,979 24,710,821 856,951 442,207

**Fact:** Table 2, total revenue per pupil, Massachusetts $27,933 in FY 2024

> Massachusetts 26,180 25,806 -1.4 27,933 8.2 10

**Fact:** Table 2 footnote on the FY 2024 rise

> 10 In Massachusetts for FY 24, the increase is primarily attributable to a state-wide expansion of the school meals program.

**Fact:** Table 2, United States $21,065

> United States3 $20,273 $20,548 4 1.4 $21,065

**Fact:** Table 4, Massachusetts membership 914,958

> Massachusetts 914,958 27,008

### A42. USAFacts, How are public schools in Massachusetts funded?

- Type: secondary
- Issuing body: USAFacts (uses NCES data)
- Date: 2023-24 data
- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/massachusetts/
- Accessed: 2026-12-28
- Pinpoint: opening paragraph
- File: a-usafacts.txt

**Fact:** Shares: 49.9 local, 42.2 state, 7.9 federal

> In the 2023–2024 school year, the most recent year of available data, about 49.9% of Massachusetts public school funding came from local sources like property taxes. Another 42.2% came through state programs, and the federal government provided the remaining 7.9%. Altogether, public schools in Massachusetts received $25.6 billion in funding, or $27,900 per student.

### A43. School Finance Indicators Database, Massachusetts state profile

- Type: secondary
- Issuing body: Albert Shanker Institute and Rutgers Graduate School of Education (schoolfinancedata.org)
- Date: 2022-23 school year data
- URL: https://www.schoolfinancedata.org/sites/default/files/data/profiles26_ma.pdf
- Accessed: 2026-12-28
- Pinpoint: page 1
- File: a-shanker.txt

**Fact:** The profile (link only; do not reuse ratings)

> 2022-23 SCHOOL YEAR MASSACHUSETTS Summary: This 2022-23 profile of Massachusetts's public K-12 school finance system focuses on three core indicators: fiscal effort, statewide adequacy, and equal opportunity.

### A44. Growth factor rule in the yearly budget acts, FY 2021 to FY 2027

- Type: public acts
- Issuing body: General Court of Massachusetts
- Date: 2020 to 2025
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2022/Chapter126, https://malegislature.gov/Laws/SessionLaws/Acts/2023/Chapter28 and https://malegislature.gov/Laws/SessionLaws/Acts/2024/Chapter140 (others: A15, A16, A23)
- Accessed: 2026-12-28
- Pinpoint: section 3 of each act
- File: a-st2022-c126.txt, a-st2023-c28.txt, a-st2024-c140.txt, a-st2021-c24.txt, a-st2025-c9.txt, a-st2020-c227.txt
- Note: with A10 (FY 2027, "calculations made in fiscal year 2026") these form an unbroken chain back to FY 2021. Nothing found explains what the clause in section 2 on growth in state school aid does.

**Fact:** FY 2021: the factor in the governor's budget submission was used

> Preliminary local contribution shall be the municipality's fiscal year 2020 minimum required local contribution, increased or decreased by the municipal revenue growth factor used in the Governor’s House 2 budget submission for fiscal year 2021

**Fact:** FY 2022: as in FY 2021

> Required local contributions shall be calculated using the provisions of said chapter 70; provided, that municipal revenue growth factors shall be calculated in a manner consistent with calculations made in fiscal year 2021

**Fact:** FY 2023 (St. 2022, c. 126): as in FY 2022

> Required local contributions shall be calculated pursuant to said chapter 70; provided, that municipal revenue growth factors shall be calculated in a manner consistent with calculations made in fiscal year 2022; provided further, that the total statewide target local contribution shall be 59 per cent and the effort reduction percentage shall be 100 per cent

**Fact:** FY 2024 (St. 2023, c. 28): as in FY 2023

> Required local contributions shall be calculated pursuant to said chapter 70; provided, that municipal revenue growth factors shall be calculated in a manner consistent with calculations made in fiscal year 2023; provided further, that the total statewide target local contribution shall be 59 percent and the effort reduction percentage shall be 100 percent;

**Fact:** FY 2025 (St. 2024, c. 140): as in FY 2024

> Required local contributions shall be calculated pursuant to said chapter 70; provided, that municipal revenue growth factors shall be calculated in a manner consistent with calculations made in fiscal year 2024; provided further, that the total statewide target local contribution shall be 59 percent and the effort reduction percentage shall be 100 percent;

**Fact:** FY 2026: as in FY 2025

> Required local contributions shall be calculated pursuant to said chapter 70; provided, that municipal revenue growth factors shall be calculated in a manner consistent with calculations made in fiscal year 2025

### A45. DESE's compliance worksheet: how a shortfall is divided between carry-over and penalty

- Type: agency document
- Issuing body: Massachusetts Department of Elementary and Secondary Education (DESE)
- Date: July 2026
- URL: https://www.doe.mass.edu/finance/chapter70/nss-fy2025.xlsm
- Accessed: 2026-12-28
- Pinpoint: sheet Report, lines 19, 21 and 22
- File: a-dese-nss-fy25.txt
- Note: the penalty is the part of the shortfall above 5 percent of the requirement. Brockton's shortfalls, 2.2 percent (FY 2024) and 4.3 percent (FY 2025), are below 5 percent, so the penalty line is zero. Its FY 2026 and FY 2027 aid equal the formula amounts (D3, D6).

**Fact:** Line 19, the shortfall

> Shortfall in Net School Spending (15 - 18)

**Fact:** Line 21, the amount carried over

> FY25 Carry-Over into FY26 (Line 19 or 5% of line 16 )

**Fact:** Line 22, the penalty

> Penalty (19 - 21)

#### A: Answers to the caller's questions (pointers, not page text)

- Question 4 (does a minimum aid increase enter the next base?): yes on the face of the definitions. "Base aid" is last year's "chapter 70 school aid", and that is the greater of foundation aid or base aid plus minimum aid (A1). Circuit breaker money is excluded from base aid (A31). Rural aid is not chapter 70 aid for the FY 2028 contribution (A11).
- Question 5 (does more state aid change the required contribution?): the contribution starts from last year's contribution times the growth factor (A1). Chapter 70 aid is not a term in "general revenue sharing aid" (A1), which is state-owned land payments and items 1233-2350 and 1233-2400. The clause comparing with state school aid growth caps "such factor" in the sentence on estimating a missing prior-year levy limit; on its placement it limits that estimating factor, not the growth factor as a whole. That reading is the researcher's and needs the main session's judgment.
- After FY 2027: the law keeps inflating rates each year (A1, A3), leaves the three settings to each budget (A1), and calls for the review commission (A4, A12). No text found sets a sunset for the formula or for the minimum aid adjustment.
- The count of 43 districts whose foundation aid is at least last year's aid plus $160 a student is the main session's computation. No department statement of 43 was found. The department's count is 62 (A22).

#### A: Not found

- FY 2022 department final-aid page: `https://www.doe.mass.edu/finance/chapter70/fy2022/chapter-2022.html` redirects to a 404 and the Chapter 70 index does not link one. FY 2022 is sourced from the act (A16). FY 2022 inflation rates and statewide aid change were not found in a department statement. FY 2022 foundation enrollment (907,506) appears only in A17.
- The local contribution study's final report (due June 30, 2026): not found. Tried the Chapter 70 index (links only the FY2021 study), a guessed DESE address (`/finance/chapter70/fy2026-local-contribution-study.html`, 404 both by get.py and by one WebFetch request made before I used the script, which was against the brief), and two web searches.
- Enacted FY 2027 reimbursement percentages for regional and homeless transportation, and final FY 2026 and FY 2027 circuit breaker rates ("TBD" in A32).
- An FY 2027 enrollment or hold-harmless grant: the act's saved text contains no "hold harmless"; the only related item found is the 1599-0008 reserve (A11). The FY 2022 pandemic enrollment grant has a department page (`/finance/chapter70/foundation/enrollment-disruption-aid.html`), not fetched.
- The supplemental budget acts (circuit breaker Fair Share money, $4 million rural aid): not opened; act numbers not confirmed.
- The preliminary circuit breaker or regional school aid under chapter 71, section 16D: section fetched (`a-gl-ch71-s16D.txt`) but not used; no current appropriation for it was identified.
- Whether any later act changed the 2019 rate tables: not checked beyond the General Laws page, which prints no tables.

#### A: Needed from the owner

- Nothing blocked. No site refused a request.

#### A: Conflicts

1. Circuit breaker out-of-district transportation: St. 2019, c. 132, section 27 says 100 per cent of eligible costs from FY 2024 (A13); item 7061-0012 of c. 137 says 75 per cent in FY 2027 "notwithstanding" that section (A11). The budget controls for FY 2027.
2. Minimum aid: code floor $30 (A1), FY 2027 budget $160 (A10). Not a true conflict.
3. FY 2026 foundation enrollment: 905,254 (A20, FY 2026 page) and 905,307 (A21, FY 2027 page). The department does not explain the difference.
4. Low-income enrollment 400,805 is labeled FY26 in the white paper (A22) and FY2027 on the FY 2027 page (A21).
Checked and consistent: the 2019 act's charter reimbursement schedule (100 per cent from FY 2023, A13) and the later department pages.

## Part B. Local taxes, other programs and history

Built 2026-12-28. Downloads only through `dl/get.py`. FY = fiscal year (July 1 to June 30). Quotes are copied from the saved texts with line breaks collapsed. Cautions, "Not found", "Needed from the owner" and "Conflicts" are at the end.

#### B: 1. Who raises the money

### B1. Massachusetts state profile (Roger Hatch, School Finance Administrator), in NCES state finance programs series

- Type: agency document
- Issuing body: Massachusetts Department of Education, published by the National Center for Education Statistics (NCES)
- Date: undated; data for FY1998-99
- URL: https://nces.ed.gov/edfin/pdf/StFinance/Massachu.pdf
- Accessed: 2026-12-28
- Pinpoint: PDF pp. 1-3, I. General Background and II. Local School Revenue
- File: b-nces-ma-profile.txt

About 1999. Use for the structural statement and history, not for current counts. See also B6 (Local Mandates report) and B51 (State Auditor).

**Fact:** School districts have no separate taxing power

> School districts do not have separate taxing powers. Municipalities depend heavily upon property tax levies

**Fact:** Cities and towns hold taxing authority and approve school budgets, including regional ones

> Local taxation and spending authority resides with cities and towns, whose city councils and town meetings must approve the budgets of any school districts to which they belong.

**Fact:** Pre-1993 formula: passed 1965, rewritten 1978, replaced 1993

> The original Chapter 70 formula—named after the authorizing statute—was passed in 1965, and completely revised in 1978 with the Collins-Boverini plan. That formula reimbursed a share of what it would cost each district to spend at the state average, inverse to its ability to pay (defined as property value per capita). It remained in statute until the Education Reform Act of 1993, which replaced it with the current Chapter 70 formula.

**Fact:** Proposition 2 1/2 and state aid in the 1980s

> The Proposition 2½ tax limitation law passed in 1980 and has, for the most part, transformed the local budget process into a revenue-driven approach. State aid during the 1980s - including the old Chapter 70 formula - attempted to offset some of the deep cuts in school and municipal budgets that occurred because of required decreases in property tax levies.

**Fact:** 1985 law, chapter 188, and the early 1990s aid cuts

> As a result of a 1985 education reform law, Chapter 188, the Collins-Boverini formula was supplemented during the late 1980s by the Equal Education Opportunity grant program that sought to raise lower-spending districts to 85% of the state average. That program has been subsumed into the current funding base. Commonwealth revenue deficits resulted in large state aid cuts in FY90, FY91 and FY92, erasing many of the gains that had been made toward greater school finance equity in the 1980s.

**Fact:** 1993 program: foundation budget and seven-year guarantee

> The Chapter 70 state aid program was enacted in June, 1993 and implemented immediately for FY94. It has doubled state funding for education, from $1.289 to $2.566 billion in FY99. The program defines a foundation budget spending target for each school district that rose with inflation and enrollment to a statewide average of $6,442 per pupil in FY99. The statute guarantees seven years of state funding increases through the formula; the final guaranteed increase will occur in FY2000. The goal is for a combination of state aid and local revenues to bring all cities and towns up to their individual foundation budgets by FY2000, while capping the amount any community should be required to pay out of local resources to reach that target.

### B2. General Laws chapter 71, section 34: support of schools; appropriations

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter71/Section34
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 71, s. 34
- File: b-gl-71-34.txt

**Fact:** City or town must provide a sufficient amount; appropriation sets the ceiling

> Every city and town shall annually provide an amount of money sufficient for the support of the public schools as required by this chapter, provided however, that no city or town shall be required to provide more money for the support of the public schools than is appropriated by vote of the legislative body of the city or town.

**Fact:** One total vote; no line-item restrictions

> In acting on appropriations for educational costs, the city or town appropriating body shall vote on the total amount of the appropriations requested and shall not allocate appropriations among accounts or place any restriction on such appropriations.

**Fact:** School committee decides spending within the total

> The vote of the legislative body of a city or town shall establish the total appropriation for the support of the public schools, but may not limit the authority of the school committee to determine expenditures within the total appropriation.

### B3. General Laws chapter 71, section 16B: regional district budgets and apportionment

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter71/Section16B
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 71, s. 16B
- File: b-gl-71-16b.txt

Part A covers regional assessments in detail.

**Fact:** Regional school committee sets the amount and apportions it to member municipalities

> The regional district school committee, by a two-thirds vote of all its members, shall annually determine the amounts necessary to be raised, after deducting the amount of aid such district is to receive pursuant to section sixteen D, to maintain and operate the district school or schools during the next fiscal year, and amounts required for payment of debt and interest incurred by the district which will be due in the said year, and shall apportion the amount so determined among the several municipalities in accordance with the terms of the regional school district agreement.

**Fact:** Approval by two-thirds of the member appropriating authorities

> The annual regional school district budget as adopted by a two-thirds vote of the regional school district committee shall require the approval of two-thirds of the local appropriating authorities of the member municipalities. The regional school district budget so approved shall be apportioned between or among the member municipalities and paid in accordance with the terms of the agreement.

#### B: 2. Proposition 2 1/2

### B4. General Laws chapter 59, section 21C: limitations on total taxes assessed

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIX/Chapter59/Section21C
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 59, s. 21C
- File: b-gl-59-21c.txt

The section also has older transition rules (paragraphs (d), (e)) for communities above 2.5 per cent.

**Fact:** Levy ceiling: 2.5 per cent of full and fair cash value

> (b) The total taxes assessed within any city or town under the provisions of this chapter shall not exceed two and one-half per cent of the full and fair cash valuation in said city or town in any fiscal year.

**Fact:** Levy limit: 102.5 per cent of last year's maximum, plus overrides and new growth

> (f) in any city or town in which the total taxes assessed result in a percentage which is less than or equal to the limits imposed pursuant to paragraph (b), the total taxes assessed for any fiscal year shall not exceed an amount equal to one hundred and two and one-half per cent of the maximum levy limit for the preceding fiscal year as determined by the commissioner of revenue; provided, however, that the total taxes assessed may be further increased by those amounts approved in accordance with the provisions of paragraph (g); and provided further, that the total amount of taxes assessed for the then current fiscal year may be increased by an amount equal to the tax rate for the preceding fiscal year multiplied by the amount of increase in the assessed valuation of any parcel of real, or article of personal property over the assessed valuation of such property during the prior year which shall become subject to taxation for the first time, or taxed as a separate parcel for the first time during such fiscal year, or which has had an increase in its assessed valuation over the prior year's valuation unless such increased assessed valuation is due to revaluation of the entire city or town.

**Fact:** Override vote: majority of the appropriating authority to place it

> (g) The local appropriating authority of any city or town which is subject to the provisions of paragraph (f) may, by majority vote, seek voter approval to assess taxes in excess of amount allowed pursuant to said paragraph (f) by a specified amount.

**Fact:** Override approval: majority of voters

> Said question shall be deemed approved if a majority of the persons voting thereon shall vote ''yes''.

**Fact:** Underride: placed by the appropriating authority or local initiative; majority of voters

> (h) In a city or town, if a majority of the local appropriating authority or the people by local initiative procedure shall so require, there shall be a special election called in order to submit a question to the voters as to whether said city or town should be required to assess taxes by a specified amount below that amount allowed pursuant to this section. The question submitted to the voters shall be worded as follows:— ''Shall the (city/town) of ___ be required to reduce the amount of real estate and personal property taxes to be assessed for the fiscal year beginning July first, nineteen hundred and ___ by an amount equal to $___? YES ___ NO ___''. If a majority of the persons voting on the question shall vote ''yes'', the limit on total taxes assessed shall be decreased to the percentage so voted for that fiscal year.

**Fact:** Capital outlay expenditure exclusion: two-thirds to place

> (i1/2) The local appropriating authority of any city or town may, by a two-thirds vote, seek voter approval to assess taxes in excess of the levy limitation for certain capital outlay expenditures.

**Fact:** Capital outlay exclusion: majority of voters

> provided, further, that said question shall be deemed approved if a majority of the persons voting thereon shall vote ''yes''. Capital outlay expenditures may be authorized for any municipal purpose for which the city or town would be authorized to borrow money under section seven or eight of chapter forty-four.

**Fact:** Debt exclusion (debt not outstanding November 4, 1980): two-thirds to place

> (k) The local appropriating authority of any city or town may, by two-thirds vote, seek voter approval at a regular or special election to assess taxes in excess of the amount allowed pursuant to this section for the payment of principal and interest on bonds, notes or certificates of indebtedness, excluding tax revenue anticipation notes, issued by the city or town and for the city's or town's apportioned share of the principal and interest on such bonds or notes issued by a regional governmental unit which were not outstanding as of November fourth, nineteen hundred and eighty;

**Fact:** Excluded amounts stay outside the levy limit base

> (l) Amounts exempted from the tax limit under paragraph (i1/2), (j), (k) or (n) shall not be included in calculating the ''total taxes assessed'' in paragraph (a) or the maximum levy limit in paragraph (f).

### B5. Levy Limits: A Primer on Proposition 2 1/2 (second copy of the rates)

- Type: agency document
- Issuing body: Department of Revenue, Division of Local Services (DLS)
- Date: Rev. 6/07
- URL: https://www.mass.gov/doc/levy-limits-a-primer-on-proposition-2-12-0/download
- Accessed: 2026-12-28
- Pinpoint: PDF pp. 4-12
- File: b-dls-primer.txt

Dated 2007. Its figures agree with B4 (2.5 per cent ceiling, 2.5 per cent growth, majority override).

**Fact:** Levy ceiling 2.5 per cent

> First, a community cannot levy more than 2.5 percent of the total full and fair cash value of all taxable real and per- sonal property in the community. In this primer we will refer to the full and fair cash value limit as the levy ceiling.

**Fact:** Automatic 2.5 per cent increase

> Automatic 2.5 percent increase. Each year, a community’s levy limit automatically increases by 2.5 percent over the previous year’s levy limit. This does not require any action on the part of local officials; the Department of Revenue calculates this increase automatically.

**Fact:** New growth raises the levy limit

> New Growth. A community is able to increase its levy limit each year to reflect new growth in the tax base. Asses- sors are required to submit information on growth in the tax base for approval by the Department of Revenue as part of the tax rate setting process. New growth is discussed on page 8.

**Fact:** Override is permanent; exclusion is temporary

> An override enables a community to permanently increase its levy limit, while an exclusion only allows for a temporary in- crease in taxes over a community’s levy limit.

**Fact:** Exclusions: two-thirds of the board or council, then majority of voters

> Both of these exclusions require a two-thirds vote of the community’s selectmen, or town or city council (with the mayor’s approval if required by law) in order to be presented to the voters. A majority vote of approval by the elec- torate is required for both types of exclusion.

**Fact:** Underride

> Proposition 21⁄2 allows a community to reduce its levy limit by passing an underride. When an underride is passed, the levy limit for the year is calculated by subtracting the amount of the underride. The underride results in a permanent decrease in the levy limit of a community because it reduces the base upon which levy limits are cal- culated for future years.

### B6. Thirty-Fifth Anniversary Report of the Division of Local Mandates

- Type: agency document
- Issuing body: Office of the State Auditor
- Date: December 2016
- URL: https://www.mass.gov/files/documents/2017/09/07/122016-thirty-fifth-anniversary-report-of-the-division-of-local-mandates.pdf
- Accessed: 2026-12-28
- Pinpoint: Background section and section 32.1
- File: b-dlm35.txt

The text of St. 1980, c. 580 was not opened (see Not found).

**Fact:** Adopted by voters at the November 1980 election

> Responding to a series of substantial annual property tax increases levied by city and town governments, the citizens of Massachusetts voted in the November 1980 general election to approve a property tax limit initiative known as Proposition 2½.

**Fact:** Chapter 580 of the Acts of 1980

> The Local Mandate Law was adopted as part of the property tax limit initiative petition known as Proposition 2½ at the November 1980 general election. St. 1980, c. 580, § 2.

### B7. Proposition 2 1/2 Override and Underride Votes (DLS Databank report)

- Type: agency document
- Issuing body: Department of Revenue, Division of Local Services (DLS)
- Date: data current as of 2026-12-28
- URL: https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.OverrideUnderride
- Accessed: 2026-12-28
- Pinpoint: Report table; columns as quoted; page 1 of the table
- File: b-dls-votes.txt

Holds every override and underride vote by municipality and fiscal year, with filters. Only page 1 of the table was fetched (Abington through part of the letter A). The town filter also lists Brockton, Wellesley, Cheshire, Ashfield, Buckland, Charlemont, Colrain, Hawley, Heath, Plainfield and Shelburne (Boston is not listed); their rows are on later pages, not fetched. Debt and capital exclusion votes are separate reports.

**Fact:** Columns

> | DOR Code | Municipality | Fiscal Year | Vote Date | Win / Loss | Yes Votes | No Votes | Vote Type | Department | Description | Amount

**Fact:** Abington, FY2027 school override passed on May 16, 2026 (yes 1,307, no 1,209), $1,622,114

> | 001 | Abington | 2027 | 5/16/2026 | WIN | 1,307 | 1,209 | Override | SCHOOL | School Dept Funding | 1,622,114

**Fact:** Abington, FY1992 school override failed

> | 001 | Abington | 1992 | 8/1/1991 | LOSS | 1,372 | 1,411 | Override | SCHOOL | Fund School Department Budget | 324,752

**Fact:** Adams, FY1992 override for its regional school assessment failed

> | 004 | Adams | 1992 | 5/6/1991 | LOSS | 516 | 1,585 | Override | SCHOOL | Fund Towns Share Of Reg.School Assess. | 275,000

### B8. Division of Local Services Municipal Databank (index of open data)

- Type: agency document
- Issuing body: Department of Revenue, Division of Local Services (DLS)
- Date: as accessed
- URL: https://www.mass.gov/info-details/division-of-local-services-municipal-databank
- Accessed: 2026-12-28
- Pinpoint: Databank Reports list
- File: b-mass-databank.txt

Levy limit by town: the Databank says it holds excess and override capacity by community; the dashboard is at https://www.mass.gov/info-details/trends-in-excess-levy-capacity (embedded visualization, no town file extracted). No levy limit figures for the example towns were collected.

**Fact:** What the Proposition 2 1/2 reports hold, including excess and override capacity by community

> Proposition 2 ½ analytics showing ballot question results for all types of Proposition 2 ½ ballot measures as well as the amount of debt that has been excluded from the levy. Historical amount of excess and override capacity available by community.

#### B: 3. Charter schools

### B9. General Laws chapter 71, section 89: Commonwealth and Horace Mann charter schools

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter71/Section89
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 71, s. 89
- File: b-gl-71-89.txt

Chapter 137 of 2026, section 65, amends subsection (mm) only and adds (nn) (rulemaking); no funding change.

**Fact:** Commonwealth charter school: independent of a school committee

> (c) A commonwealth charter school shall be a public school, operated under a charter granted by the board, which operates independently of a school committee and is managed by a board of trustees.

**Fact:** Horace Mann charter school: approved by school committee and union

> A Horace Mann charter school shall be a public school or part of a public school operated under a charter approved by the school committee and the local collective bargaining unit in the district in which the school is located; provided that all charters shall be granted by the board of elementary and secondary education.

**Fact:** Horace Mann funding comes from the district appropriation

> Following the appropriation of the district's operating budget for the fiscal year, the amount approved by the local appropriating authority for the operation of each Horace Mann charter school shall be available for expenditure by the board of trustees of the school for any lawful purpose without further approval by the superintendent or the school committee.

**Fact:** Cap: 9 per cent of net school spending; 18 per cent in qualifying districts

> (2) In any fiscal year, no public school district's total charter school tuition payment to commonwealth charter schools shall exceed 9 per cent of the district's net school spending; provided, however, that a public school district's total charter tuition payment to commonwealth charter schools shall not exceed 18 per cent of the district's net school spending if the school district qualifies under paragraph (3).

**Fact:** 18 per cent applies to the lowest 10 per cent of districts on student performance

> (3) In any fiscal year, if the board determines based on student performance data collected pursuant to section 1I, said district is in the lowest 10 per cent of all statewide student performance scores released in the 2 consecutive school years before the date the charter school application is submitted, the school district's total charter school tuition payment to commonwealth charter schools may exceed 9 per cent of the district's net school spending but shall not exceed 18 per cent.

**Fact:** Tuition is paid by the Commonwealth and calculated per sending district

> (ff) Commonwealth charter schools shall be funded as follows: the commonwealth shall pay a tuition amount to the charter school, which shall be the sum of the tuition amounts calculated separately for each district sending students to the charter school.

**Fact:** Tuition is deducted from the sending district's state school aid

> The state treasurer is hereby authorized and directed to deduct a district's total charter school tuition amount, as calculated herein, from the total state school aid, as defined in section 2 of said chapter 70, of the district in which the student resides prior to the distribution of said aid.

**Fact:** Facilities component reimbursed; at least $1,088 per pupil from FY2023 (but see B12: $1,288 for FY2027)

> The department shall, subject to appropriation, provide funding to charter schools for a portion of the per pupil facilities needs component included in the charter tuition amount and shall reimburse the sending school districts for said costs. In fiscal year 2023 and thereafter, such funding shall not be less than $1,088 per pupil.

**Fact:** Reimbursement of tuition increases, subject to appropriation

> (gg) Any district whose total charter school tuition amount is greater than its total charter school tuition amount for the previous year shall be reimbursed by the commonwealth in accordance with this paragraph and subject to appropriation; provided, however, that no funds for said reimbursements shall be deducted from funds distributed pursuant to chapter 70.

**Fact:** Reimbursement tiers

> The district's reimbursement shall be 100 per cent of the increase in the year in which the increase occurs, 60 per cent of the increase in the year following the increase and 40 per cent

### B10. Charter School Finance and Enrollment (department page)

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education (DESE)
- Date: as accessed
- URL: https://www.doe.mass.edu/charter/finance/default.html
- Accessed: 2026-12-28
- Pinpoint: Page introduction
- File: b-dese-charter.txt

**Fact:** Plain summary

> Charter schools are funded by tuition charges assessed against the school districts where the students reside. The state provides partial reimbursement to the sending districts for the tuition costs incurred.

### B11. Preliminary FY2027 Commonwealth Charter School Tuition, District Summary (December update, quarter 2)

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education (DESE), Office of School Finance
- Date: data as of December 11, 2026; posted December 18, 2026
- URL: https://www.doe.mass.edu/charter/finance/tuition/fy2027/q2-preliminary-distsum.xlsx
- Accessed: 2026-12-28
- Pinpoint: Sheet "Q2 District Summary"; "Reconciliation Notes"
- File: b-charter-fy27q2-distsum.txt

Read columns: E foundation tuition, H annual district tuition, K reimbursement to district, L net cost. Brockton also has direct state tuition (column O, $2,511,072 rounded). The same workbook keeps the July 9, 2026 projection (statewide total reimbursement $200,402,605).

**Fact:** Status: preliminary annual calculation

> Table Title | District Summary - December Update Fiscal Year | Fiscal Year 2027 Reporting Period | Quarter 2 (Q2) Status | Preliminary annual calculation

**Fact:** Column order for the rows below

> LEA code | DOR code | District | Reported enrollment (FTE) | Current-year local foundation tuition, before prior-year adjustments ($) | Current-year local transportation tuition ($) | Current-year local facilities tuition ($) | DESE-calculated annual district tuition, including prior-year adjustments ($) | Allocated local facilities reimbursement ($) | Allocated 100/60/40 transition reimbursement ($) | Calculated annual reimbursement to district ($) | Calculated annual net district cost ($) | Combined local/state facilities tuition ($) | FTE eligible for direct state tuition | Direct state tuition incl. facilities and prior-year adjustments ($) | Facilities included in direct state tuition ($) | Allocated transition reimbursement ($; repeated) | Total state funding attributed to district ($) | Full state funding requirement attributed to district ($) | Prior-year local tuition adjustment ($) | Prior-year direct state tuition adjustment ($) | Total prior-year tuition adjustment ($)

**Fact:** Statewide: 46,533 full-time equivalent (FTE) pupils; reimbursement $200,402,604

> 9999 | STATE TOTAL | 46533 | 1059292377.0518452 | 7464154 | 59478143 | 1126063350.0518451 | 59478143 | 136945943.05184519 | 196424086.05184507 | 929639263.99999964 | 59717325 | 185.71340289657201 | 3978517.94815489 | 239182 | 136945943.05184519 | 200402603.99999994 | 216708912.59791514 | -171324 | -25206 | -196530

**Fact:** Brockton

> 44 | 44 | BROCKTON | 1754 | 31689221.736611288 | 0 | 2096644 | 33785865.736611292 | 2096644 | 1404022.0002529258 | 3500666.0002529258 | 30285199.736358367 | 2251410 | 120.2169832089396 | 2511072.263388711 | 154766 | 1404022.0002529258 | 6011738.2636416368 | 6520167.2451288421 | 0 | 0 | 0

**Fact:** Boston

> 35 | 35 | BOSTON | 10128 | 303384392 | 0 | 12912561 | 316296953 | 12912561 | 40611039.563173808 | 53523600.563173808 | 262773352.4368262 | 12912561 | 0 | 0 | 0 | 40611039.563173808 | 53523600.563173808 | 56103397.600000001 | 0 | 0 | 0

**Fact:** Abington

> 1 | 1 | ABINGTON | 58 | 1077633 | 0 | 74683 | 1152316 | 74683 | 173806.2 | 248489.2 | 903826.8 | 74683 | 0 | 0 | 0 | 173806.2 | 248489.2 | 248489.2 | 0 | 0 | 0

**Fact:** Wellesley (no enrollment; small negative net from an adjustment)

> 317 | 317 | WELLESLEY | 0 | 0 | 0 | 0 | 0 | 0 | 2784.2598689690967 | 2784.2598689690967 | -2784.2598689690967 | 0 | 0 | 0 | 0 | 2784.2598689690967 | 2784.2598689690967 | 10715.2 | 0 | 0 | 0

**Fact:** Hoosac Valley regional district

> 603 | 702 | HOOSAC VALLEY | 68 | 1329468 | 0 | 87584 | 1417052 | 87584 | 116705.36446311376 | 204289.36446311377 | 1212762.6355368863 | 87584 | 0 | 0 | 0 | 116705.36446311376 | 204289.36446311377 | 224403.6 | 0 | 0 | 0

**Fact:** Mohawk Trail regional district

> 717 | 734 | MOHAWK TRAIL | 26 | 708262 | 0 | 33488 | 741750 | 33488 | 149380.658163202 | 182868.658163202 | 558881.341836798 | 33488 | 0 | 0 | 0 | 149380.658163202 | 182868.658163202 | 209630.40000000002 | 0 | 0 | 0

**Fact:** Town of Adams as a district: zero

> 4 | 4 | ADAMS | 0 | 0 | 0 |

**Fact:** Town of Cheshire as a district: zero

> 58 | 58 | CHESHIRE | 0 | 0 | 0 |

**Fact:** These are annual calculations, not payments

> DESE-calculated annual total tuition describes the full-year tuition calculation as of December 11, 2026. It is not an amount received to date, an individual DOR payment, or an invoice.

### B12. FY2027 budget: item 7061-9010, charter tuition reimbursement

- Type: public act
- Issuing body: Massachusetts General Court
- Date: chapter 137 of the Acts of 2026, enacted
- URL: https://malegislature.gov/Budget/FY2027/FinalBudget
- Accessed: 2026-12-28
- Pinpoint: Section 2, item 7061-9010
- File: m-st2026-c137.txt

**Fact:** FY2027 facilities component $1,288; 100 per cent of the eligible obligation; appropriation $200,402,605

> 7061-9010 For fiscal year 2027 reimbursements to certain cities, towns and regional school districts of charter school tuition and the per-pupil capital facilities component included in the charter school tuition amount for commonwealth charter schools, as calculated under subsections (ff) and (gg) of section 89 of chapter 71 of the General Laws; provided, that notwithstanding said subsection (ff) of said section 89 of said chapter 71 or any other general or special law to the contrary, the per-pupil capital facilities component of the commonwealth charter school tuition rate for fiscal year 2027 shall be $1,288; provided further, that under section 25 of chapter 132 of the acts of 2019, the department shall provide under this appropriation not less than 100 per cent of the total eligible state obligation in fiscal year 2027; and provided further, that if the amount appropriated is insufficient to fully fund all reimbursements required by said section 89 of said chapter 71, the department shall fund the reimbursements in accordance with the following priorities: (i) the payment of the first year tuition for students previously enrolled in a private or parochial school or students who are homeschooled; (ii) the payment of tuition for siblings where required by subsection (i) of said section 89 of said chapter 71; (iii) the per-pupil capital facilities component; (iv) the 100 per cent increase reimbursement; and (v) the remaining increase reimbursements, beginning with the most recent year.................... $200,402,605

#### B: 4. School choice

### B13. General Laws chapter 76, section 12B: inter-district school choice

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter76/Section12B
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 76, s. 12B
- File: b-gl-76-12b.txt

**Fact:** Statewide limit: two per cent of public school students from FY1997

> State school choice limit'', in fiscal year nineteen hundred and ninety-four, one percent of the total number of students attending public schools in the commonwealth; in fiscal year nineteen hundred and ninety-five, one and one-half percent of the total number of students attending public schools in the commonwealth; in fiscal year nineteen hundred and ninety-six, one and three-quarters percent of the total number of students attending public schools in the commonwealth; in fiscal year nineteen hundred and ninety-seven and thereafter, two percent of the total number of students attending public schools in the commonwealth; provided, however, that students enrolled under the program for the elimination of racial imbalance as provided in section twelve A shall not be counted toward these limits.

**Fact:** Any child may attend; receiving district paid by the Commonwealth

> (b) Notwithstanding the provisions of section twelve, or any other special or general law to the contrary, any child may attend a public school, in a city or town where he does not reside; provided, however, that the receiving district shall be paid by the commonwealth a tuition rate as established in subsection (f).

**Fact:** A district may opt out by school committee resolution

> provided, however, that this obligation to enroll non-resident students shall not apply to a district for a school year in which its school committee, prior to June first, after a public hearing, adopts a resolution withdrawing from said obligation, for the school year beginning the following September.

**Fact:** Tuition: 75 per cent of per pupil spending, not more than $5,000; special education at cost

> (f) For each student enrolling in a receiving district, there shall be a school choice tuition amount. Said tuition amount shall be equal to seventy-five percent of the actual per pupil spending amount in the receiving district for such education as is required by such non-resident student, but not more than five thousand dollars; provided, however, that for special education students whose tuition amount shall remain the expense per student for such type of education as is required by such non-resident student.

**Fact:** Deducted from the sending district's state aid

> The state treasurer is hereby authorized and directed to deduct said school choice tuition amount from the total education aid, as defined in chapter seventy, of said student's sending district, prior to the distribution of said aid and to deposit said aid in the School Choice Tuition Trust Fund established by section twelve C.

### B14. FY2026 Final Inter-District School Choice Tuition (second copy of the amount)

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education (DESE)
- Date: June 29, 2026 (actual, FY2026)
- URL: https://www.doe.mass.edu/finance/schoolchoice/choice2026.html
- Accessed: 2026-12-28
- Pinpoint: Whole notice
- File: b-dese-choice2026.txt

The FY2027 final tuition is not yet published.

**Fact:** FY2026: 17,728.5 FTE, $153,874,692

> This year there were 17,728.5 full-time equivalent students participating, including 13,572.6 school choice students and 4,156 students enrolled in one of the two Commonwealth Virtual Schools (CMVS), with total tuition amounting to $153,874,692.

**Fact:** $5,000 a student, plus special education increment

> The regular day school choice tuition rate is $5,000 per student for school districts and $13,291 per student for each Commonwealth Virtual Schools CMVS, and an additional $75 per student administrative fee. An incremental cost is also added to the tuition for each special education student reflecting the additional cost of the services that they are receiving. This amount is determined by using the same methodology for specific services that is used for the special education circuit breaker program.

#### B: 5. School buildings

### B15. General Laws chapter 70B, section 7: limit on grants approved

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70B/Section7
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 70B, s. 7
- File: b-gl-70b-7.txt

No official dollar figure for the FY2027 limit was found.

**Fact:** Yearly limit: $1.2 billion for FY2023, then growth at the lower of sales tax growth or 6.5 per cent

> There shall be a limit on the estimated amount of grants approved by the authority during a fiscal year. For fiscal year 2023, the limit shall be $1,200,000,000; provided, however, that grant amounts relating to the authority's accelerated repair program shall not count against the limit set forth in this section. For each fiscal year thereafter, the limit shall be the limit for the previous fiscal year plus the lower of: (i) the rate of growth in the dedicated sales tax revenue amount as defined in subsection (a) of section 35BB of chapter 10; or (ii) 6.5 per cent.

### B16. General Laws chapter 70B, section 10: facilities grant formula

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70B/Section10
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 70B, s. 10
- File: b-gl-70b-10.txt

**Fact:** No grant percentage above 80

> The grant percentage for approved school projects shall be calculated based on the following formula, but no grant percentage shall be greater than 80 per cent.

**Fact:** Base of 31 points plus income, wealth, poverty and incentive points

> (a) The percentage the commonwealth shall pay towards an approved school facilities project shall be determined by the following formula: Base Percentage (A) |m+ Community Income Factor (B1) |m+ Community Property Wealth Factor (B2) |m+ Community Poverty Factor (B3) |m+ Incentive Percentage (C). (A) Base Percentage = 31 percentage points.

**Fact:** Incentive points capped at 18

> provided, however, that no individual category of incentive points shall exceed 6 additional points; and provided further, that no district shall receive more than 18 incentive percentage points.

### B17. Reimbursement Rate Calculation

- Type: agency document
- Issuing body: Massachusetts School Building Authority (MSBA)
- Date: posted 2026/08 (upload path)
- URL: https://www.massschoolbuildings.org/wp-content/uploads/2026/08/Reimbursement-Rate-Calculation-UPDATE-with-changes-.pdf
- Accessed: 2026-12-28
- Pinpoint: PDF p. 1
- File: b-msba-rate.txt

**Fact:** Plain statement of the formula base

> The statutory formula starts all districts at a Base Rate of 31 percentage reimbursement points.

### B18. General Laws chapter 10, section 35BB: School Modernization and Reconstruction Trust Fund

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleII/Chapter10/Section35BB
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 10, s. 35BB
- File: b-gl-10-35bb.txt

**Fact:** Dedicated amount: 1 per cent of sales and use receipts (meals excluded)

> ''Dedicated sales tax revenue amount'', all moneys received by the commonwealth equal to 1 per cent of the receipts from sales, as defined by chapter 64H, and 1 per cent of the sales price of purchases, as defined by chapter 64I, from that portion of the taxes imposed under said chapters 64H and 64I as excises upon the sale and use at retail of tangible property or of services, and upon the storage, use or other consumption of tangible property or of services, including interest thereon or penalties, but not including any portion of the taxes that constitute special receipts within the meaning of subsection (b1/2) of section 10 of chapter 152 of the acts of 1997 or within the meaning of subsection (b1/2) of said section 10 of said chapter 152 or any portion of the taxes imposed on the sale of meals as defined in paragraph (h) of section 6 of said chapter 64H.

**Fact:** Credited to the fund and paid to the authority without further appropriation

> Amounts in the fund shall be held by the state treasurer or his designee, as trustee and not on account of the commonwealth, exclusively for the purposes of the authority, and the state treasurer shall disburse amounts in the fund to the authority, without further appropriation, upon the request from time to time of the executive director of the authority.

### B19. About the MSBA

- Type: agency document
- Issuing body: Massachusetts School Building Authority
- Date: as accessed
- URL: https://www.massschoolbuildings.org/about-us/
- Accessed: 2026-12-28
- Pinpoint: Page body
- File: b-msba-about.txt

**Fact:** One penny of the 6.25 per cent sales tax

> The MSBA, which has a dedicated revenue stream of one penny of the state’s 6.25-percent sales tax,

**Fact:** The program is competitive and the cap was raised in the FY2024 budget

> the legislature approved in the Commonwealth FY24 Budget, the second increase in the MSBA program by increasing the cap for approved Core Program projects to $1.2 billion effective July 1, 2022. This cap can be increased annually up to 6.5%, depending on the growth of the sales tax.

**Fact:** Grants are not an entitlement

> The MSBA’s grant program for school building construction and renovation projects is a non-entitlement competitive program.

Also: chapter 137 of 2026 carries a sales tax transfer to the MSBA of $1,284.3 million in its FY2027 revenue table (file `m-st2026-c137.txt`).

#### B: 6. Teachers' pensions

### B20. General Laws chapter 32, section 22C: Commonwealth's Pension Liability Fund; funding schedule

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIV/Chapter32/Section22C
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 32, s. 22C
- File: b-gl-32-22c.txt

The page prints both the text effective until July 1, 2026 (FY2024 to 2026) and the amended text. The $5,130,518,640 is the whole Commonwealth schedule (state employees, teachers, Boston teachers and other items), not teachers alone.

**Fact:** Transferred from the General Fund each year without further appropriation

> (1) In each fiscal year, there shall be transferred from the General Fund by the comptroller, without further appropriation, to the Commonwealth's Pension Liability Fund the amount necessary to fully fund the system as determined by the schedule set forth in this section,

**Fact:** Statutory deadline: unfunded liability to zero by June 30, 2040

> Said funding schedule, and any future updates thereto, shall be designed to reduce the unfunded actuarial liability attributable to the commonwealth's pension liability as of January first, nineteen hundred and eighty-seven to zero by June 30, 2040

**Fact:** FY2027 to FY2029 amounts, as amended by St. 2026, c. 137, s. 28, effective July 1, 2026

> appropriations or transfers made to the Commonwealth's Pension Liability Fund in fiscal years 2027 to 2029, inclusive, shall be made in accordance with the following funding schedule: (i) $5,130,518,640 in fiscal year 2027; (ii) $5,335,739,386 in fiscal year 2028; and (iii) $5,549,168,961 in fiscal year 2029.

### B21. Massachusetts Teachers' Retirement System: Schedules of Nonemployer Allocations and Collective Pension Amounts, fiscal year ended June 30, 2025

- Type: agency document
- Issuing body: Massachusetts Teachers' Retirement System (MTRS)
- Date: posted 2026/08
- URL: https://mtrs.state.ma.us/wp-content/uploads/2026/08/gasb68Report_FY2026.pdf
- Accessed: 2026-12-28
- Pinpoint: Notes 1 and 3 (PDF pp. 7-8)
- File: b-mtrs-gasb.txt

This supports: districts make no employer pension contribution for MTRS members. Boston teachers belong to the Boston system; the Commonwealth schedule includes them (B23).

**Fact:** The Commonwealth is legally responsible for all contributions and benefits

> The Commonwealth is a nonemployer contributing entity and is legally responsible for all contributions and future benefit requirements of the MTRS.

**Fact:** Who is covered (Boston teachers are not)

> The MTRS covers certified teachers in cities (except Boston), towns, regional school districts, charter schools, educational collaboratives, and Quincy College.

**Fact:** Members fund the annuity portion

> The annuity portion of the MTRS retirement allowance is funded by employees, who contribute a percentage of their regular compensation.

**Fact:** Member rates

> 1996 to present…………………………………… 9% of regular compensation 7/1/2001 to present……………………………. 11% of regular compensation (for teachers hired after 7/1/01 and those accepting provisions of Chapter 114 of the Acts of 2000)

**Fact:** The Commonwealth makes all employer contributions for member employers

> The Commonwealth is a nonemployer contributing entity and is required by statute to make all actuarially determined employer contributions on behalf of the member employers. Therefore, these employers are considered to be in a special funding situation

### B22. Report of the Stabilization Fund and Long-Term Liability Financing Task Force (SD 3644)

- Type: agency document
- Issuing body: Executive Office for Administration and Finance; task force established by St. 2024, c. 214
- Date: January 28, 2026
- URL: https://malegislature.gov/Bills/194/SD3644.pdf
- Accessed: 2026-12-28
- Pinpoint: Pension Liability Fund sections (PDF pp. 8-9 and near the end)
- File: b-sd3644.txt

This is the only primary statement found for the date under the new (2026) schedule.

**Fact:** Current forecast: paid off by FY2038 against the statutory FY2040

> The state is statutorily required to amortize its unfunded accrued actuarial pension liability by FY 2040. Annually, a pre-budget transfer is made to the Pension Liability Fund, based on a triennial schedule submitted to the Legislature by the Executive Office for Administration & Finance. The Task Force’s review of the state’s progress in funding this outstanding liability demonstrated that significant progress has been made. This is reflected in current forecasts projecting amortization of the liability by FY 2038 (based on the most recently adopted triennial pension schedule) compared to the required FY 2040.

### B23. Commonwealth Actuarial Valuation Report, January 1, 2025 (describes the superseded schedule)

- Type: agency document
- Issuing body: Public Employee Retirement Administration Commission (PERAC)
- Date: 2025
- URL: https://www.mass.gov/doc/commonwealth-valuation-report-2025/download
- Accessed: 2026-12-28
- Pinpoint: Executive Summary A (PDF p. 5)
- File: b-perac-cw2025.txt

**Fact:** What the Commonwealth schedule contains, including teachers and Boston teachers

> The provisions of Chapter 32, Section 22C mandate the establishment of a funding schedule for the Commonwealth of Massachusetts’ pension obligation. The SRS, TRS, liabilities for Boston teachers, and State reimbursements to local systems to reflect COLAs granted from 1982 through 1996 (determined on an actuarial basis) have been the components of the Commonwealth schedule.

**Fact:** The 2023 schedule ran to FY36; superseded in 2026

> The Commonwealth’s current funding schedule was filed in January 2023 and was based on the results of the January 1, 2022 Commonwealth Actuarial Valuation. The FY26 appropriation under the schedule is $4.933 billion. The total appropriation under the schedule increases 9.63% each year until FY28. Beginning in FY29, the remaining UAL is amortized on a 4.0% annual increasing basis to FY36.

#### B: 7. Vocational and agricultural schools

### B24. General Laws chapter 74, section 7: admission of non-resident pupils

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter74/Section7
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 74, s. 7
- File: b-gl-74-7.txt

**Fact:** Residents of towns without the program may attend elsewhere with the commissioner's approval

> Residents of towns in the commonwealth not maintaining approved independent distributive occupations, industrial, agricultural, vocational home economics and allied health occupations training schools offering the type of education desired, or children placed in such a town by the commissioner of children and families or by the trustees of the Massachusetts training schools, may, upon the approval of the commissioner under the direction of the state board, be admitted to a school in another town.

### B25. General Laws chapter 74, section 7C: non-resident tuition

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter74/Section7C
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 74, s. 7C
- File: b-gl-74-7c.txt

**Fact:** Home town pays tuition fixed by the commissioner

> Notwithstanding the provisions of section twenty-seven C of chapter twenty-nine, or of any other general or special law to the contrary, a town where a person resides who is admitted to the school of another town under section seven shall pay a tuition fee to be fixed by the commissioner under the direction of the state board, and in default of payment shall be liable therefor in contract to such other town.

**Fact:** Regional and independent vocational schools set tuition with commissioner approval

> If an approved vocational school established by a regional school district or a public independent vocational school accepts a student who resides in a town, other than a member town of said district, which does not maintain such a vocational school, the town in which such student resides shall pay a tuition fee to be fixed by the regional district school committee or by the board of trustees of a public independent vocational school and approved by the commissioner under the direction of the state board;

### B26. General Laws chapter 74, section 8A: transportation of non-resident students

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter74/Section8A
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 74, s. 8A
- File: b-gl-74-8a.txt

**Fact:** Sending municipality provides transportation and is reimbursed, subject to appropriation

> A municipality, wherein a person resides who is admitted to a day school in another municipality under section 7, shall, through its school committee, when necessary, provide for the transportation of such person, and shall, subject to appropriation, be entitled to state reimbursement to the full extent of the amount so expended;

### B27. FY27 Non-Resident Vocational Tuition Rates

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education (DESE), Office of District and School Finance
- Date: FY2027 (school year 2026-2027)
- URL: https://www.doe.mass.edu/ccte/policies/admissions/fy2027-trates.xlsx
- Accessed: 2026-12-28
- Pinpoint: Sheet "listing"; columns LEA, District, FY26, FY27, Change, % Change
- File: b-ch74-fy27-trates.txt

Which of these serve the example districts was not checked here (part D). Vocational and county agricultural schools have their own chapter 70 foundation budgets (B28).

**Fact:** Columns

> LEA | District | FY26 | FY27 | Change | % Change

**Fact:** Southeastern Regional Vocational Technical

> 0872 | Southeastern Regional Vocational Technical | 17543.310884690003 | 18274.706972860029 | 731.39608817002591 | 4.1690881098636473E-2

**Fact:** South Shore Regional Vocational Technical

> 0873 | South Shore Regional Vocational Technical | 20867.541639612449 | 22559 | 1691.4583603875508 | 8.1056905964269801E-2

**Fact:** Northern Berkshire Regional Vocational Technical

> 0851 | Northern Berkshire Regional Vocational Technical | 20502.294679461527 | 22157.160349569727 | 1654.8656701082 | 8.0716119633476233E-2

**Fact:** Norfolk County Agricultural (a county school)

> 0915 | Norfolk County Agricultural | 27540 | 29540 | 2000 | 7.2621641249092234E-2

### B28. General Laws chapter 70, section 3 (foundation budgets for vocational and county agricultural schools)

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter70/Section3
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 70, s. 3, first sentence
- File: m-gl-ch70-s3.txt

**Fact:** Regional, independent vocational and county schools each have a foundation budget

> There shall be a foundation budget for the school district in each municipality, regional school district, independent vocational school and vocational school and agricultural school operated by a county.

2025-26 admissions rule change: the department's page refers to amended 603 CMR 4.03 admissions requirements. Nothing on it changes tuition or aid; left out.

#### B: 8. Educational collaboratives

### B29. General Laws chapter 40, section 4E: education collaboratives

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleVII/Chapter40/Section4E
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 40, s. 4E
- File: b-gl-40-4e.txt

**Fact:** Formed by agreement of school committees and charter boards

> (b) Two or more school committees of cities, towns and regional school districts and boards of trustees of charter schools may enter into a written agreement to provide shared programs and services, including instructional, administrative, facility, community or any other services; provided that a primary purpose of such programs and services shall be to complement the educational programs of member school committees and charter schools in a cost-effective manner.

**Fact:** Agreement sets financial terms and a surplus limit

> (3) the financial terms and conditions of membership of the education collaborative, including a limit on the amount of cumulative surplus revenue that may be held by the collaborative at the end of a fiscal year;

**Fact:** Money goes into an education collaborative fund

> The board of directors of the education collaborative shall establish and manage a fund, to be known as an education collaborative fund, and each such fund shall be designated by an appropriate name. All monies contributed by the member cities or towns and charter schools and all grants or gifts from the federal government, state government, charitable foundations, private corporations or any other source shall be paid to the board of directors of the education collaborative and deposited in

### B30. Massachusetts Education Collaboratives (department page)

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education (DESE)
- Date: page updated November 10, 2025
- URL: https://www.doe.mass.edu/edcollaboratives/
- Accessed: 2026-12-28
- Pinpoint: About section
- File: b-dese-collab.txt

**Fact:** Plain description

> Formed through an agreement among two or more local school committees and/or charter school boards under the provisions of Chapter 40, Section 4E, education collaboratives provide programming that supplements and strengthens the programs and services offered by local school committees and charter school boards.

#### B: 9. Surtax ("Fair Share") money

Constitutional text: part C.

### B31. General Laws chapter 29, section 2BBBBBB: Education and Transportation Fund; income surtax revenues

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIII/Chapter29/Section2BBBBBB
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 29, s. 2BBBBBB
- File: b-gl-29-2bbbbbb.txt

The page also prints the pre-July 2025 text ($250,000,000).

**Fact:** Transportation amount $550,000,000 a year from July 1, 2025 (as amended by St. 2025, c. 9)

> the amount of $550,000,000 for each fiscal year.

**Fact:** Fund and permitted uses

> (b) There shall be established and set up on the books of the commonwealth a separate fund known as the Education and Transportation Fund. The fund shall be credited with: (i) income surtax revenue, not including the dedicated transportation income surtax revenue amount; (ii) appropriations or other money authorized or transferred by the general court and specifically designated to be credited to the fund; (iii) funds from public and private sources, including, but not limited to, gifts, grants and donations; and (iv) any interest earned on the assets of the fund. Amounts credited to the fund shall be expended, subject to appropriation, for quality public education and affordable public colleges and universities and for the repair and maintenance of roads, bridges and public transportation.

**Fact:** Yearly spending threshold

> (f) Annual expenditures from the fund shall not exceed that year's spending threshold, less the dedicated transportation income surtax revenue amount. Each year's spending threshold shall be equal to the prior year spending threshold plus an adjustment factor

### B32. General Laws chapter 10, section 35RRR: Student Opportunity Act Investment Fund

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleII/Chapter10/Section35RRR
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 10, s. 35RRR
- File: b-gl-10-35rrr.txt

**Fact:** Fund and purpose

> There shall be established and set up on the books of the commonwealth a separate fund known as the Student Opportunity Act Investment Fund. The fund shall be credited with: (i) appropriations or other money authorized or transferred by the general court and specifically designated to be credited to the fund; (ii) funds from public and private sources, including, but not limited to gifts, grants and donations; and (iii) any interest earned on such money. Amounts credited to the fund shall be expended, subject to appropriation, for the implementation of chapter 132 of the acts of 2019.

### B33. FY2027 budget: chapter 70 item and section 2F surtax summary

- Type: public act
- Issuing body: Massachusetts General Court
- Date: chapter 137 of the Acts of 2026, enacted
- URL: https://malegislature.gov/Budget/FY2027/FinalBudget
- Accessed: 2026-12-28
- Pinpoint: Section 2, item 7061-0008; section 2F
- File: m-st2026-c137.txt

Section 2F mixes early education, K-12 and higher education rows; no official "K-12 total" was found. Do not add one without saying which rows are counted.

**Fact:** Chapter 70 appropriation $7,658,399,506

> 7061-0008 For school aid to cities, towns, regional school districts, counties maintaining agricultural schools, independent vocational schools and independent agricultural and technical schools to be distributed under chapters 70 and 76 of the General Laws and section 3.......................................... $7,658,399,506

**Fact:** Fund split of item 7061-0008: 7.64 per cent Education and Transportation Fund, 7.42 per cent Student Opportunity Act Investment Fund

> General Fund....................... 84.48% Education and Transportation Fund... 7.64% Student Opportunity Act Investment Fund 7.42% Education Fund...................... 0.46%

**Fact:** What section 2F summarizes

> SECTION 2F. Pursuant to section 6D of chapter 29 of the General Laws, as amended by section 21, the following table summarizes appropriations made in other sections funded by receipts from the income surtax pursuant to subsection (d) of section 4 of chapter 62.

**Fact:** School meals from surtax: $180,000,000

> 1596-2422 | School Meals | $180,000,000 | 100.00% | $180,000,000

**Fact:** School transportation reimbursements from surtax: $58,415,894

> 1596-2451 | School Transportation Reimbursements | $58,415,894 | 100.00% | $58,415,894

**Fact:** Green school works $2,000,000

> 1596-2424 | Green Schoolworks | $2,000,000 | 100.00% | $2,000,000

**Fact:** Mental health supports $2,000,000 (birth through higher education)

> 1596-2436 | Mental Health Supports and Wraparounds | $2,000,000 | 100.00% | $2,000,000

**Fact:** Advanced placement $2,250,320

> 7035-0035 | Advanced Placement Math and Science Programs | $2,250,320 | 100.00% | $2,250,320

**Fact:** Preschool partnership $15,500,000 (early education)

> 3000-6025 | Commonwealth Preschool Partnership Initiative | $15,500,000 | 100.00% | $15,500,000

**Fact:** Chapter 70 from surtax: $585,460,363

> 7061-0008 | Chapter 70 | $7,658,399,506 | 7.64% | $585,460,363

**Fact:** Total surtax appropriations $2,150,000,000 plus $550,000,000 transportation dedication

> 7100-4002 | Community College SUCCESS Fund | $14,000,000 | 100.00% | $14,000,000 | - | - | Total | | | $2,150,000,000 | $550,000,000

### B34. FY2026 supplemental budget: surtax surplus spending, including K-12 items

- Type: public act
- Issuing body: Massachusetts General Court
- Date: chapter 101 of the Acts of 2026, approved June 12, 2026 (FY2026 act)
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2026/Chapter101
- Accessed: 2026-12-28
- Pinpoint: Section 2A
- File: b-st2026-c101.txt

This is surplus money appropriated in FY2026, some of it for FY2027 uses; it is not part of the FY2027 general appropriations act. The act also prints a "7061-9813 Rural School Aid $4,000,000" row in an earlier table; do not count rural aid twice without checking. No FY2027 supplemental surtax act was found.

**Fact:** Section 2A spends from the surtax capital fund or the Transitional Escrow Fund

> SECTION 2A. To provide for certain unanticipated obligations of the commonwealth, to provide for an alteration of purpose for current appropriations and to meet certain requirements of law, the sums set forth in this section are hereby appropriated from the Education and Transportation Innovation and Capital Fund established in section 2DDDDDD of chapter 29 of the General Laws or the Transitional Escrow Fund established in section 16 of chapter 76 of the acts of 2021

**Fact:** Special education reserve $152,000,000

> 1596-2604 For a reserve to support reimbursements to school districts and direct payments to service providers for special education instructional and transportation costs pursuant to section 5A of chapter 71B of the General Laws and item 7061-0012 of section 2 of the general appropriations act; provided, that reimbursements shall be made in the fiscal year ending on June 30, 2027 for costs incurred in the fiscal year ending on June 30, 2026; and provided further, that funds may be transferred from this item to said item 7061-0012 and expended subject to the conditions specified in said item 7061-0012 in the general appropriations act for the fiscal year ending on June 30, 2027 ..................................................................$152,000,000

**Fact:** Regionalization and shared services $16,500,000

> 1596-2624 For a grant program to support the long-term fiscal health of school districts through shared services and regionalization; provided, that grants shall be awarded to school districts for: (i) study, planning and implementation of school district regionalization; (ii) study, planning and implementation of shared services among school districts; and (iii) technical assistance relative to the repurposing of existing school facilities that are no longer needed as a result of regionalization; provided further, that such grants shall prioritize school districts: (a) with significant and sustained enrollment decline as defined by the department of elementary and secondary education; (b) where existing school space is underutilized; and (c) where the regionalization or shared services proposal will produce significant expansion of available academic resources and supports as a result of cost savings or economies of scale; provided further, that funds distributed from this item shall not be considered chapter 70 aid for the calculation of the minimum required local contribution for the upcoming fiscal year; provided further, that not less than $1,000,000 shall be expended for the department of elementary and secondary education to create and maintain a public toolkit on school district regionalization; provided further, that the toolkit shall include, but not be limited to: (1) information on resources available to school districts to study, plan and implement regionalization and shared services; (2) information on how to apply for grants that promote regionalization and shared services, including those funded by this item; (3) best practices for regionalization and shared services implementation among school districts; (4) case studies of successful regionalization and shared services initiatives in the commonwealth, including the resources utilized to complete the initiatives; (5) contact information for staff at the department dedicated to assisting school districts with implementing regionalization and shared services; and (6) a list and contact information for recommended and high-quality entities and resources to assist school districts in implementing regionalization and shared services; provided further, that the toolkit shall be made public not later than 180 days prior to any notice of grant opportunity or similarly named advertisement for grant proposals being issued from funds in this item; provided further, that not later than 120 days prior to any notice of grant opportunity or similarly named advertisement for grant proposals being issued from funds in this item, the department shall submit a report to the joint committee on education and the senate and house committees on ways and means detailing a plan for equitably advertising the grant opportunity and provisions made to assist districts in need of technical assistance in order to competitively apply for the grant opportunity; provided further, that annually, not later than November 30, any district receiving funds from this item shall submit a report to the department of elementary and secondary education outlining progress the district has made in studying, planning or implementing regionalization or shared services; and provided further, that annually, not later than December 31, the department shall submit a report to the board of elementary and secondary education, the senate and house committees on ways and means and the joint committee on education detailing the calculation and planned distribution of funds to school districts under this item and the department’s progress with implementing the toolkit and grant outlined in this item and measuring the success of ongoing or completed school district regionalization and shared services efforts .................................................... $16,500,000

**Fact:** Rural school aid for FY2027, $4,000,000

> 1596-9813 For rural school aid to eligible towns and regional school districts, excluding vocational schools, independent agricultural, technical schools and charter schools for the fiscal year ending June 30, 2027; provided, that a school district shall be eligible for rural school aid if a school district has a student density of not more than 35 students per square mile and an average annual per capita income of not more than the average annual per capita income for the commonwealth for the same period; and provided further, that rural school aid shall be allocated equitably in the following order of priority: (i) school districts serving less than 11 students per square mile; (ii) school districts serving not more than 21 students per square mile; and (iii) school districts serving not more than 35 students per square mile ...................$4,000,000

**Fact:** Early literacy $20,000,000

> 1596-2437 Early Literacy...................................................................................................................................... $20,000,000

**Fact:** High dosage tutoring $20,000,000

> 1596-2515 High Dosage Tutoring .......................................................................................................................... $20,000,000

**Fact:** Green school works $25,000,000

> 1596-2424 Green Schoolworks ............................................................................................................................ $25,000,000

**Fact:** Approved

> Approved, June 12, 2026.

#### B: 10. Receivership

### B35. General Laws chapter 69, section 1K: chronically underperforming districts

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter69/Section1K
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 69, s. 1K
- File: b-gl-69-1k.txt

Section 1J covers individual schools; not quoted.

**Fact:** Eligibility: lowest 10 per cent

> (a) A district shall be deemed eligible for designation as chronically underperforming upon a determination by the board of elementary and secondary education, pursuant to regulations adopted by the board, that a school district, other than a single school district, has scored in the lowest 10 per cent statewide when compared to other districts of the same grade levels based on a single measure developed by the department that takes into account student achievement data collected pursuant to 1I, and, beginning on July 1, 2011, improvement over time in student academic achievement.

**Fact:** Receiver holds the powers of superintendent and school committee

> Following such a declaration, the board shall designate a receiver for the district with all the powers of the superintendent and school committee.

**Fact:** No more than 2.5 per cent of districts

> Not more than 2.5 per cent of the total number of school districts may be designated as chronically underperforming at any given time.

**Fact:** Receiver may reallocate the existing budget

> (2) reallocate the uses of the existing budget of the district;

**Fact:** A municipality failing its chapter 70 fiscal duties can trigger designation

> (k) If a municipality has failed to fulfill its fiscal responsibilities pursuant to chapter 70, the commissioner may declare the school district as chronically underperforming, subject to the approval of the board.

### B36. Current Chronically Underperforming Districts

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education (DESE)
- Date: as accessed (includes a November 5, 2026 entry)
- URL: https://www.doe.mass.edu/level5/districts/level5districts.html
- Accessed: 2026-12-28
- Pinpoint: Southbridge and Lawrence sections
- File: b-dese-level5-current.txt

**Fact:** Southbridge: in receivership since January 26, 2016

> The Board of Elementary and Secondary Education placed Southbridge Public Schools in chronically underperforming status on January 26, 2016.

**Fact:** Southbridge: receiver appointed, effective January 26, 2026

> On January 29, 2026, Commissioner Martinez appointed William Metzger as Receiver for the district, effective January 26, 2026.

**Fact:** Lawrence: designated November 2011

> The Board of Elementary and Secondary Education placed the Lawrence School District in Chronically Underperforming in November 2011, the first district in the state to be designated chronically underperforming.

**Fact:** Lawrence: new receiver, January 2026

> On January 23, 2026, Commissioner Martinez announced that Dr. Lauren Woo will become the Receiver for the district, replacing the Lawrence Alliance for Education, effective January 29th, 2026.

**Fact:** Lawrence: plan renewed for three years on November 5, 2026

> On November 5, 2026, the Lawrence Turnaround Plan was renewed for a three year term.

### B37. Formerly Chronically Underperforming District: Holyoke Public Schools

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education (DESE)
- Date: as accessed
- URL: https://www.doe.mass.edu/level5/districts/holyoke.html
- Accessed: 2026-12-28
- Pinpoint: Page body
- File: b-dese-holyoke.txt

**Fact:** Holyoke exited on July 1, 2025

> On June 24, 2025, Interim Commissioner Tutwiler announced that the Holyoke Public Schools will officially exit chronically underperforming status on July 1, 2025.

#### B: 11. METCO (Metropolitan Council for Educational Opportunity)

### B38. FY2027 budget, item 7010-0012

- Type: public act
- Issuing body: Massachusetts General Court
- Date: chapter 137 of the Acts of 2026, enacted
- URL: https://malegislature.gov/Budget/FY2027/FinalBudget
- Accessed: 2026-12-28
- Pinpoint: Section 2, item 7010-0012
- File: m-st2026-c137.txt

**Fact:** Grants for the racial imbalance program, including METCO

> 7010-0012 For grants to cities, towns and regional school districts for payments of certain costs and related expenses for the program to eliminate racial imbalance established under section 12A of chapter 76 of the General Laws; provided, that funds shall be made available for payment for services rendered by the Metropolitan Council for Educational Opportunity (METCO), Inc. and Springfield public schools;

**Fact:** Amount $30,908,286

> shall not revert to the General Fund but shall be available until December 31, 2027.................. $30,908,286

Federal funds: not gathered here (the site uses NCES revenue shares).

#### B: 12. Reform history

### B51. The State Auditor's Report on School Finance Reform in Massachusetts

- Type: agency document
- Issuing body: Office of the State Auditor, Division of Local Mandates
- Date: 1997
- URL: https://www.mass.gov/files/documents/2016/08/os/199708-school-finance-reform-mass-c71s32of1993.pdf
- Accessed: 2026-12-28
- Pinpoint: Introduction, pp. 1-3 and notes 1-2; Section 1
- File: b-auditor1997.txt

Text extraction from a scan has OCR errors; quote with care.

**Fact:** 1978 litigation and the Act's backdrop

> While this challenge was originally filed in 1978, the case was twice informally placed on hold to allow for implementation and evaluation of legislative attempts to equalize educational resources across the state

**Fact:** Signed June 18, 1993

> On June 18, 1993, three days after the McDuffy decision was issued, the ERA was signed into law.

**Fact:** St. 1993, c. 71; section 32 rewrote chapter 70

> The ERA became law by St. 1993, c. 71. Section 32 of the Act rewrote Chapter 70 of the General Laws, the primary law governing state aid for public elementary and secondary education.

**Fact:** 1978 and 1985 laws

> St. 1978, c. 367, s. 70C rewrote the then-existing version of Chapter 70 of the General Laws “. . . to promote the equalization of educational opportunity [and] to reduce the reliance upon the local property tax in financing public schools . . .“ Seven years later, St. 1985, c. 188, s. 12 provided Equal Educational Opportunity Grants

**Fact:** Foundation budget and required local contribution created

> For the first time in Massachusetts, the law sets an annual “Foundation Budget” for each school district, to define an adequate level of school spending to be supported by a combination of state and local appropriations. Also for the first time, state law determines the annual minimum amount of local appropriations to be made for school support.

**Fact:** Goal year 2000

> The overall goal is that each school system will be spending at least its adequate Foundation Budget amount by the year 2000, through a fair mix of state and local resources.

### B52. Building on 20 Years of Massachusetts Education Reform

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education (DESE)
- Date: November 2014
- URL: https://www.doe.mass.edu/commissioner/BuildingOnReform.pdf
- Accessed: 2026-12-28
- Pinpoint: PDF pp. 4-6
- File: b-reform20.txt

**Fact:** Proposition 2 1/2 and the pre-1993 crisis

> Massachusetts had historically relied very heavily on the property tax as the main source of school funding, even among communities with little property wealth. Given the adoption of Proposition 2-1/2 ten years earlier, however, local communities were severely limited in their ability to provide resources to improve the identified poor conditions in the schools.

**Fact:** Seven-year phase-in completed in 2000

> once all districts reached foundation levels of spending after the seven-year phase-in was completed in 2000.

### B53. Chapter 139 of the Acts of 2006, FY2007 budget: new local contribution and aid method

- Type: public act
- Issuing body: Massachusetts General Court
- Date: approved July 8, 2006
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2006/Chapter139
- Accessed: 2026-12-28
- Pinpoint: Section 3, chapter 70 paragraphs
- File: b-st2006-c139.txt

The act works by reference to "house bill 2" (the governor's budget) and does not use the words "combined effort yield"; the current statutory term is in chapter 70 (part A). For one year only by its terms ("For fiscal year 2007").

**Fact:** FY2007 target local share 59 per cent, maximum 82.5 per cent of foundation

> Target local contribution shall be defined and calculated as in said house bill 2; provided, that the statewide target local share, as so defined, shall be 59%; provided further, that the maximum target local contribution shall be 82.5 percent of a municipality’s foundation budget.

**Fact:** Preliminary contribution and municipal revenue growth factor

> Preliminary local contribution shall be the municipality’s fiscal year 2006 minimum required local contribution increased or decreased by the municipal revenue growth factor.

**Fact:** Approved

> Approved July 8, 2006.

### B54. Foundation Budget Review Commission, final report

- Type: agency document
- Issuing body: Foundation Budget Review Commission (created by St. 2014, c. 165, ss. 124 and 278; see B52)
- Date: October 30, 2015
- URL: https://www.doe.mass.edu/finance/chapter70/FBRC-Report.docx
- Accessed: 2026-12-28
- Pinpoint: Overview and Findings
- File: b-fbrc.txt

Recommendations (health care, special education, English learners, low-income students): read the saved file before summarizing.

**Fact:** Health insurance and special education assumptions were out of date

> The Education Reform Act of 1993 established the foundation budget to ensure adequate funding for all students in Massachusetts. Since then, some of the assumptions contained in the formula for calculating the foundation budget have become outdated.

**Fact:** The two largest gaps

> In particular, the actual costs of health insurance and special education have far surpassed the assumptions built into the formula

### B55. Chapter 132 of the Acts of 2019 (Student Opportunity Act)

- Type: public act
- Issuing body: Massachusetts General Court
- Date: approved November 26, 2019
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2019/Chapter132
- Accessed: 2026-12-28
- Pinpoint: ss. 6, 16, 25, 30 and approval line
- File: b-st2019-c132.txt

Part A covers the formula changes. Current law is quoted from the General Laws, not from this act.

**Fact:** Replaced sections 2 and 3 of chapter 70

> SECTION 6. Chapter 70 of the General Laws is hereby amended by striking out sections 2 and 3, as appearing in the 2018 Official Edition, and inserting in place thereof the following 2 sections:-

**Fact:** New school building limit provision

> SECTION 16. Chapter 70B of the General Laws is hereby amended by striking out section 7, as appearing in the 2018 Official Edition, and inserting in place thereof the following section:-

**Fact:** Charter reimbursement phase-in to 100 per cent by FY2023

> shall be made in accordance with the following funding schedule: (i) not less than 75 per cent of the total eligible state obligation in fiscal year 2021; (ii) not less than 90 per cent of the total eligible state obligation in fiscal year 2022; and (iii) not less than 100 per cent of the total eligible state obligation in fiscal year 2023.

**Fact:** Phase-in deadline for the new foundation amounts

> SECTION 30. Notwithstanding any general or special law to the contrary, the foundation and increment amounts set forth in section 6 of this act shall be fully incorporated in the general appropriations act not later than

**Fact:** Approved

> Approved, November 26, 2019.

### B56. Chapter 227 of the Acts of 2000 (charter schools)

- Type: public act
- Issuing body: Massachusetts General Court
- Date: approved August 10, 2000
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2000/Chapter227
- Accessed: 2026-12-28
- Pinpoint: ss. 2 and 7
- File: b-st2000-c227.txt

Whether the 9 per cent was new in 2000 was not checked. Include on a timeline only for the cap.

**Fact:** Cap of 120 charter schools and 9 per cent of net school spending

> Not more than 120 charter schools shall be allowed to operate in the commonwealth at any time. In any fiscal year, no public school district's total charter school tuition payment to commonwealth charter schools shall exceed 9 per cent of said district's net school spending;

**Fact:** Approved

> Approved August 10, 2000.

### B57. Chapter 12 of the Acts of 2010, An Act Relative to the Achievement Gap

- Type: public act
- Issuing body: Massachusetts General Court
- Date: approved January 19, 2010
- URL: https://malegislature.gov/Laws/SessionLaws/Acts/2010/Chapter12
- Accessed: 2026-12-28
- Pinpoint: Amended s. 89(i)(2)-(3); section 9
- File: b-st2010-c12.txt

**Fact:** District charter tuition cap may reach 18 per cent in the lowest 10 per cent

> (3) In any fiscal year, if the board determines based on student performance data collected pursuant to section 1I, said district is in the lowest 10 per cent of all statewide student performance scores released in the 2 consecutive school years before the date the charter school application is submitted, the school district’s total charter school tuition payment to commonwealth charter schools may exceed 9 per cent of the district’s net school spending but shall not exceed 18 per cent.

**Fact:** Step-up starting at 12 per cent in FY2011

> SECTION 9. For the school districts in which net school spending on charter school tuition does not exceed 18 per cent as set forth in subsection (i) of section 89 of chapter 71, the following shall apply: (1) in fiscal year 2011, a public school district’s total charter school tuition payment to commonwealth charter schools shall be limited to 12 per cent of the district’s net school spending;

**Fact:** Approved

> Approved, January 19, 2010.

#### B: 13. November 2026 ballot and what to watch

### B60. Initiative petition 25-17 (House No. 5006): limiting state tax collection growth

- Type: bill
- Issuing body: Secretary of the Commonwealth transmittal; General Court
- Date: January 2026
- URL: https://malegislature.gov/Bills/194/H5006.pdf
- Accessed: 2026-12-28
- Pinpoint: PDF pp. 1-2
- File: b-h5006.txt

**Fact:** Official title of the measure

> An Act relative to limiting state tax collection growth and returning surpluses to taxpayers.

**Fact:** Would count surtax revenue under chapter 62F

> including, for purposes of any calculation under this chapter beginning after June 30, 2027, income surtax revenues collected and deposited into the Education and Transportation Fund

### B61. Attorney General letter on petition 26-07 (gives the question number)

- Type: agency document
- Issuing body: Office of the Attorney General
- Date: September 2, 2026
- URL: https://www.mass.gov/doc/declination-letter-for-26-07-initiative-petition-for-a-law-relative-to-limiting-state-tax-collection-growth-and-returning-surpluses-to-taxpayers/download
- Accessed: 2026-12-28
- Pinpoint: PDF p. 1
- File: b-ago-q5.txt

**Certified result: not obtained from any official source** (see Not found). Do not state whether Question 5 passed.

**Fact:** Petition 25-17 is Question 5

> In 2025, this Office certified Initiative Petition 25-17, which will appear as Question 5 on the November 2026 ballot.

### B62. FY2027 budget, outside section 111: first Foundation Budget Review Commission report

- Type: public act
- Issuing body: Massachusetts General Court
- Date: chapter 137 of the Acts of 2026, enacted
- URL: https://malegislature.gov/Budget/FY2027/FinalBudget
- Accessed: 2026-12-28
- Pinpoint: Section 111
- File: m-st2026-c137.txt

Part A covers the commission (section 64). No pending chapter 70 bill was collected; bills of the 194th General Court lapse with the session.

**Fact:** Report due October 31, 2028, using the department's local contribution study

> SECTION 111. Not later than October 31, 2028, the foundation budget review commission shall file its first report pursuant to section 4 of chapter 70 of the General Laws, inserted by section 64; provided, however, that prior to filing the first report, the commission shall review recommendations and utilize data from the local contribution study completed by the department of elementary and secondary education pursuant to item 7010-0005 of section 2 of chapter 9 of the acts of 2025.

**Fact:** May also review rural, charter, out-of-district special education and transportation costs

> The review may include other school finance programs not included in the foundation budget including, but not limited to: (i) aid to rural schools; (ii) charter school costs; (iii) out-of-district special education costs; and (iv) municipal school district transportation costs, including road mileage and geographic area.

### B63. General Laws chapter 29, section 7H: governor's budget deadline

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current text as of access
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIII/Chapter29/Section7H
- Accessed: 2026-12-28
- Pinpoint: G.L. c. 29, s. 7H
- File: b-gl-29-7h.txt

The General Court assembles on the first Wednesday of January (constitution, part C): January 6, 2027. The exact FY2028 date depends on which clause applies; no official FY2028 date was found.

**Fact:** Within 3 weeks after the General Court convenes; 8 weeks for a new governor's first year

> The governor shall submit to the general court annually, within 3 weeks after the general court convenes in regular session, an operating budget for the commonwealth. In the first year of the term of office of a governor who has not served in the preceding year, the governor shall recommend the budget within 8 weeks after the convening of the general court.

#### B: Not found

- **Certified result of Question 5 and of any other November 2026 question, and effective dates.** https://www.sec.state.ma.us/divisions/elections/research-and-statistics/2026-information-for-voters/2026-ballot-question5.htm : the site answered the robots.txt request with a redirect to a "Loading" script page. Not retried, not fetched. Searches gave only press totals, which are not used here.
- **Text of St. 1993, c. 71 and St. 1980, c. 580.** malegislature.gov has no session laws that old (404). State Library copy: https://archives.lib.state.ma.us/entities/archivalmaterial/4de9c883-29f3-4f7c-9a77-0ee3c5feb716 (1993 act). The library returned 429 after my request for a bitstream address that does not exist, so the script now skips the host. My mistake; not retried.
- **McDuffy and Hancock on static.case.law** (https://static.case.law/mass/415/cases/0545-01.json and /mass/443/cases/0428-01.json): the script returned DISALLOWED (robots.txt). The brief and CLAUDE.md allow static.case.law for opinions, but the script does not; main session to decide. Part C covers the cases.
- **1948 and 1966 chapter 70 acts.** No primary source. The one official statement found (B1) says 1965. Searched twice (school aid history; 1948 and 1966 formula).
- **FY2027 dollar limit of the MSBA program.** Statute gives the method only (B15). One guessed Capital Planning report address returned 404.
- **Levy limit and excess capacity by town.** A DLS export address found by search returned 404; reports are interactive (B8).
- **Full-funding date from a PERAC memo or the new schedule filing.** Only the task force report (B22).
- **State House News Service article on the new pension schedule:** DISALLOWED by robots.txt. Not used.
- **Official FY2028 budget date; FY2027 final school choice tuition; pending chapter 70 bills.**

#### B: Needed from the owner

- Open the Secretary of the Commonwealth's 2026 results page in your browser: certified Question 5 result and effective date; confirm no other question touched school finance.
- Optional: St. 1993, c. 71 and St. 1980, c. 580 from the State Library (link above); approval date of c. 71 is otherwise June 18, 1993 from the State Auditor (B51).
- Optional: DLS override report pages for Brockton, Wellesley, Cheshire and the Mohawk Trail towns (B7).

#### B: Conflicts

1. **Pension payoff date.** Statute: June 30, 2040 (B20, legal deadline). January 2025 valuation: 2023 schedule to FY36 (B23, superseded). January 2026 task force: FY2038 under the current schedule (B22). A search summary (lead only, not used) mentioned FY2039.
2. **Charter facilities amount.** G.L. c. 71, s. 89(ff) says not less than $1,088; item 7061-9010 sets $1,288 for FY2027 notwithstanding (B9, B12).
3. **Charter reimbursement.** Preliminary December calculation $200,402,604 against a "full requirement" of $216,708,913 in the same total row (B11, columns R and S), while item 7061-9010 and St. 2019, c. 132, s. 25 require not less than 100 per cent of the eligible obligation (B12, B55). Check what column S measures before saying the reimbursement is prorated.
4. **Original chapter 70 date.** Caller's lead: 1948 and 1966. B1 says 1965. 1948 is the year of the school building aid act (chapter 645, named in G.L. c. 70B, s. 6), not shown to be chapter 70.
5. **Surtax transportation amount.** $250,000,000 until July 1, 2025, then $550,000,000 (B31).

## Part C. Constitution and courts

Built December 28, 2026 by a source researcher.

#### C: Retrieval notes

- **static.case.law was not used.** The shared script (`dl/get.py`) returned DISALLOWED (robots.txt is `Disallow: /`) for the McDuffy, Hancock and Doe files, and the task limits downloads to that script. The owner's standing rule was applied to this site in earlier states; the script has no exception for it. Nothing was fetched from it another way.
- Hancock and Doe were read in the court's own slip opinions from other government sites: Hancock from nces.ed.gov (linked by a Department of Elementary and Secondary Education page), Doe from www.mass.gov. A slip opinion says it is superseded by the bound Official Reports. Page numbers below are slip pages.
- **McDuffy** was read later by the main session (C21), in the owner's Chrome.
- Also not used: www.sec.state.ma.us and massteacher.org (robots.txt redirects), www.masslive.com (robots.txt), www.fairschoolfinance.com (certificate error). Justia, CourtListener and other third-party opinion reprints were not requested.

### C1. Constitution of the Commonwealth of Massachusetts

- Type: constitution
- Issuing body: Massachusetts General Court (official web text)
- Date: current text as served
- URL: https://malegislature.gov/Laws/Constitution (accessed December 28, 2026)
- Pinpoint: as stated on each quote
- File: c-constitution.txt

**Fact:** The education clause. (Part the Second, Chapter V, Section II)

> Wisdom, and knowledge, as well as virtue, diffused generally among the body of the people, being necessary for the preservation of their rights and liberties; and as these depend on spreading the opportunities and advantages of education in the various parts of the country, and among the different orders of the people, it shall be the duty of legislatures and magistrates, in all future periods of this commonwealth, to cherish the interests of literature and the sciences, and all seminaries of them; especially the university at Cambridge, public schools and grammar schools in the towns; to encourage private societies and public institutions, rewards and immunities, for the promotion of agriculture, arts, sciences, commerce, trades, manufactures, and a natural history of the country; to countenance and inculcate the principles of humanity and general benevolence, public and private charity, industry and frugality, honesty and punctuality in their dealings; sincerity, good humor, and all social affections, and generous sentiments among the people.

**Fact:** The surtax amendment is Article CXXI. It added a paragraph to Article XLIV: 4 percent on taxable income above $1,000,000, adjusted yearly, for education and transportation, subject to appropriation, for tax years from January 1, 2023.

> Article CXXI. Article XLIV of the Massachusetts Constitution is hereby amended by adding the following paragraph at the end thereof:- To provide the resources for quality public education and affordable public colleges and universities, and for the repair and maintenance of roads, bridges and public transportation, all revenues received in accordance with this paragraph shall be expended, subject to appropriation, only for these purposes. In addition to the taxes on income otherwise authorized under this Article, there shall be an additional tax of 4 percent on that portion of annual taxable income in excess of $1,000,000 (one million dollars) reported on any return related to those taxes. To ensure that this additional tax continues to apply only to the commonwealth’s highest income taxpayers, this $1,000,000 (one million dollars) income level shall be adjusted annually to reflect any increases in the cost of living by the same method used for federal income tax brackets. This paragraph shall apply to all tax years beginning on or after January 1, 2023.

**Fact:** Current text of the limit on public money for private schools (Article XVIII, section 2, as last replaced by Article CIII).

> Article CIII. Article XLVI of the Articles of Amendment to the Constitution of the Commonwealth is hereby amended by striking out section 2 and inserting in place thereof the following section:- Section 2. No grant, appropriation or use of public money or property or loan of credit shall be made or authorized by the Commonwealth or any political subdivision thereof for the purpose of founding, maintaining or aiding any infirmary, hospital, institution, primary or secondary school, or charitable or religious undertaking which is not publicly owned and under the exclusive control, order and supervision of public officers or public agents authorized by the Commonwealth or federal authority or both, except that appropriations may be made for the maintenance and support of the Soldiers' Home in Massachusetts and for free public libraries in any city or town and to carry out legal obligations, if any, already entered into; and no such grant, appropriation or use of public money or property or loan of public credit shall be made or authorized for the purpose of founding, maintaining or aiding any church, religious denomination or society.

**Fact:** Higher education is excepted from that limit. (Article CIII)

> Nothing herein contained shall be construed to prevent the Commonwealth from making grants-in-aid to private higher educational institutions or to students or parents or guardians of students attending such institutions.

**Fact:** History: Article XLVI (ratified 1917) replaced the original Article XVIII; its section 2 also required public school money to be spent only in public schools under local superintendence. Article CIII struck that section 2 and substituted the text above. (Article XLVI, superseded section 2)

> Section 2. All moneys raised by taxation in the towns and cities for the support of public schools, and all moneys which may be appropriated by the commonwealth for the support of common schools shall be applied to, and expended in, no other schools than those which are conducted according to law, under the order and superintendence of the authorities of the town or city in which the money is expended; and no grant, appropriation or use of public money or property or loan of public credit shall be made or authorized by the commonwealth or any political division thereof for the purpose of founding, maintaining or aiding any other school or institution of learning, whether under public control or otherwise, wherein any denominational doctrine is inculcated, or any other school, or any college, infirmary, hospital, institution, or educational, charitable or religious undertaking which is not publicly owned and under the exclusive control, order and superintendence of public officers or public agents authorized by the commonwealth or federal authority or both

**Fact:** The original 1821 Article XVIII is marked superseded.

> All moneys raised by taxation in the towns and cities for the support of public schools, and all moneys which may be appropriated by the state for the support of common schools, shall be applied to, and expended in, no other schools than those which are conducted according to law, under the order and superintendence of the authorities of the town or city in which the money is to be expended; and such moneys shall never be appropriated to any religious sect for the maintenance exclusively of its own schools.] [Superseded by Amendments, Arts.XLVI, XCVI and CIII.

**Fact:** Initiative limit that the 2018 surtax case turned on: subjects must be related or mutually dependent (Article XLVIII, as amended).

> which are related or which are mutually dependent, it may then be filed with the secretary of the commonwealth

### C2. General Laws chapter 29, section 27C (the local mandate law)

- Type: statute
- Issuing body: Massachusetts General Court
- Date: current General Laws page
- URL: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIII/Chapter29/Section27C (accessed December 28, 2026)
- Pinpoint: subsections (a), (h), (i)
- File: c-gl-ch29-s27c.txt

**Fact:** A law imposing a direct service or cost obligation on a city or town takes effect there only if accepted, unless the state pays. (subsection (a))

> (a) Any law taking effect on or after January 1, 1981 imposing any direct service or cost obligation upon any city or town shall be effective in any city or town only if such law is accepted by vote or by the appropriation of money for such purposes, in the case of a city by the city council in accordance with its charter, and in the case of a town by a town meeting, unless the general court, at the same session in which such law is enacted, provides, by general law and by appropriation, for the assumption by the commonwealth of such cost, exclusive of incidental local administration expenses and unless the general court provides by appropriation in each successive year for such assumption.

**Fact:** It covers regional school districts and educational collaboratives. (subsection (h))

> (h) This section shall apply to regional school districts and educational collaboratives organized under section 4E of chapter 40, to the same extent as it applies to cities and towns. A regional school district may accept a law, rule or regulation by vote of its school committee and an educational collaborative by vote of its board of directors.

**Fact:** It does not apply to costs resulting from court decisions. (subsection (i))

> (i) This section shall not apply to any costs to cities and towns or exemptions to local taxation resulting from a decision of any court of competent jurisdiction, or to any law, rule or regulation enacted or promulgated as a direct result of such a decision.

### C3. Hellman v. Department of Elementary and Secondary Education, No. 25-1417

- Type: court opinion
- Issuing body: U.S. Court of Appeals for the First Circuit
- Date: March 20, 2026 (errata issued separately)
- URL: https://www.ca1.uscourts.gov/sites/ca1/files/opnfiles/25-1417P-01A.pdf (accessed December 28, 2026)
- Pinpoint: slip pages 7 and 27-29
- File: c-hellman-ca1.txt

Ruling: the court affirmed dismissal of parents' federal challenge to a state rule that gives private school students their publicly funded special education services only at public or neutral sites. Reported as 171 F.4th 69 in search results only; that citation was not seen on a fetched page. Author and panel vote: not recorded here. It is a second official copy of part of Article XVIII, section 2 (with ellipses).

**Fact:** The court quoted the current anti-aid text.

> constitutional provision reads: "No grant, appropriation or use of public money . . . shall be made or authorized by the Commonwealth or any political subdivision thereof for the purpose of founding, maintaining or aiding any . . . primary or secondary school . . . which is not publicly owned." Mass. Const. amend. art. XVIII, § 2.

**Fact:** Holding on the rule.

> Regulation allows Massachusetts to extend special education services to all students while complying with its constitution. Accordingly, we affirm the district court's decision to dismiss this claim.

**Fact:** It relied on a 1981 state ruling that public funding of private special education placements did not violate the Anti-Aid Amendment.

> Commonwealth v. Sch. Comm. of Springfield, 417 N.E.2d 408, 418 (Mass. 1981) (holding that this scheme does not violate the Anti-Aid Amendment because it "does not, in any way, support the on-going maintenance of private schools by lessening the financial burden of those who have elected a private school education").

### C4. Docket No. 26-97, Hellman v. Craven

- Type: court docket
- Issuing body: Supreme Court of the United States
- Date: entries through December 14, 2026
- URL: https://www.supremecourt.gov/docket/docketfiles/html/public/26-97.html (accessed December 28, 2026)
- Pinpoint: Proceedings and Orders
- File: c-scotus-26-97.txt

**Fact:** The Supreme Court denied review of C3 on December 14, 2026.

> Dec 14 2026 | Petition DENIED.

### C5. Massachusetts 4% Surtax on Taxable Income

- Type: agency document
- Issuing body: Department of Revenue
- Date: page as served December 28, 2026
- URL: https://www.mass.gov/info-details/massachusetts-4-surtax-on-taxable-income (accessed December 28, 2026)
- Pinpoint: "What Is the 4% Surtax?" and "Calculating Income"
- File: c-dor-surtax.txt

Second official copy of the rate, the starting threshold and the yearly adjustment in Article CXXI. The page does not reprint the article.

**Fact:** Rate and threshold.

> As of tax year 2023, personal income taxpayers must pay an additional 4% (4% surtax) on taxable income over the surtax threshold. In tax year 2023 it was $1,000,000, but it has increased annually for inflation

**Fact:** Threshold by tax year: 2026 $1,107,750; 2025 $1,083,150; 2024 $1,053,750; 2023 $1,000,000.

> The surtax threshold for: Tax year 2026 is $1,107,750 Tax year 2025 is $1,083,150 Tax year 2024 is $1,053,750 Tax year 2023 is $1,000,000.

### C6. Report of the Superior Court judge in the remedy phase of McDuffy (the Hancock case), Botsford, J.

- Type: court report (trial judge to the Supreme Judicial Court; recommendations, not a ruling of that court)
- Issuing body: Superior Court; published by the Department of Elementary and Secondary Education
- Date: April 26, 2004
- URL: https://www.doe.mass.edu/finance/chapter70/McDuffy-report.docx (index: https://www.doe.mass.edu/finance/chapter70/McDuffy.html) (accessed December 28, 2026)
- Pinpoint: Sections I to III and conclusion; footnotes
- File: c-botsford.txt

**Fact:** McDuffy came from two suits (begun 1978 and 1989) by 16 and 9 students in 20 cities and towns.

> The two original McDuffy cases were brought by sixteen and nine students, respectively, in a total of twenty different cities and towns of the Commonwealth. They sought a declaration that the Commonwealth had not fulfilled its duty to give them the education that was required by Part II, c. 5, § 2, of the Massachusetts Constitution, and that the Commonwealth’s entire school financing scheme violated that provision as well as arts. 1 and 10 of the Massachusetts Declaration of Rights.

**Fact:** McDuffy came to the full court on agreed facts.

> In December 1992, a single justice reserved and reported both cases without decision to the full court on an agreed record consisting of 546 stipulations of agreed facts and a joint appendix containing six volumes of documents.

**Fact:** McDuffy was decided June 15, 1993.

> The court issued its decision in McDuffy on June 15, 1993.

**Fact:** McDuffy holding, quoted by the judge (415 Mass. at 606).

> “. . . What emerges from this review is that the words [“duty” and “cherish” in c. 5, § 2] are not merely aspirational or hortatory, but obligatory. What emerges also is that the Commonwealth has a duty to provide an education for all its children, rich and poor, in every city and town of the Commonwealth at the public school level, and that this duty is designed not only to serve the interests of the children, but more fundamentally, to prepare them to participate as free citizens in a free State to meet the needs and interests of a republican government, namely the Commonwealth of Massachusetts.

**Fact:** McDuffy on state and local responsibility.

> “This duty lies squarely on the executive (magistrates) and legislative (Legislatures) branches of this Commonwealth. That local control and fiscal support has been placed in greater or lesser measure through our history on local governments does not dilute the validity of this conclusion. While it is clearly within the power of the Commonwealth to delegate some of the implementation of the duty to local governments, such power does not include a right to abdicate the obligation imposed on magistrates and Legislatures placed on them by the Constitution.”

**Fact:** McDuffy did not require equal spending, and found that the constitutional duty was not met in less affluent communities.

> “We need not conclude that equal expenditure per pupil is mandated or required, although it is clear that financial disparities exist in regard to education in the various communities. It is also clear, however, that fiscal support, or the lack of it, has a significant impact on the quality of education each child may receive. Additionally, the record shows clearly that, while the present statutory and financial schemes purport to provide equal educational opportunity in the public schools for every child, rich or poor, the reality is that children in the less affluent communities (or in the less affluent parts of them) are not receiving their constitutional entitlement of education as intended and mandated by the framers of the Constitution.

**Fact:** McDuffy struck down no statute and left the specifics to the other branches.

> It declined to find any legislative provision for school funding unconstitutional. Rather, it set out guidelines concerning the capabilities that an educated child must have, and “presume[d] . . . that the Commonwealth will fulfil its responsibility with respect to defining the specifics and the appropriate means to provide the constitutionally-required education.”

**Fact:** The guidelines: seven capabilities.

> An educated child must possess ‘at least the seven following capabilities: (i) sufficient oral and written communication skills to enable students to function in a complex and rapidly changing civilization; (ii) sufficient knowledge of economic, social, and political systems to enable students to make informed choices; (iii) sufficient understanding of governmental processes to enable the student to understand the issues that affect his or her community, state, and nation; (iv) sufficient self-knowledge and knowledge of his or her mental and physical wellness; (v) sufficient grounding in the arts to enable each student to appreciate his or her cultural and historical heritage; (vi) sufficient training or preparation for advanced training in either academic or vocational fields so as to enable each child to choose and pursue life work intelligently; and (vii) sufficient level of academic or vocational skills to enable public school students to compete favorably with their counterparts in surrounding states, in academics or in the job market.’

**Fact:** McDuffy left the task to the Governor and Legislature.

> “Thus, we leave it to the magistrates and the Legislatures to define the precise nature of the task which they face in fulfilling their constitutional duty to educate our children today, and in the future.”

**Fact:** McDuffy order.

> “These cases are remanded to the county court for entry of a judgment declaring that the provisions of Part II, c. 5, § 2, of the Massachusetts Constitution impose an enforceable duty on the magistrates [executive] and Legislatures [Legislature] of this Commonwealth to provide education in the public schools for the children there enrolled, whether they be rich or poor and without regard to the fiscal capacity of the community or district in which such children live. It shall be declared also that the constitutional duty is not being currently fulfilled by the Commonwealth. Additionally, while local governments may be required, in part, to support public schools, it is the responsibility of the Commonwealth to take such steps as may be required in each instance effectively to devise a plan and sources of funds sufficient to meet the constitutional mandate. No present statutory enactment is to be declared unconstitutional, but the single justice may, in his or her discretion, retain jurisdiction to determine whether, within a reasonable time, appropriate legislative action has been taken.”

**Fact:** The Education Reform Act was signed three days later and the plaintiffs did not then seek more relief.

> Three days after the McDuffy decision was issued, the Governor signed into law as an emergency act St. 1993, c. 71, which rewrote many of the major statutes governing the State’s role in public school education. This legislation, known as the Education Reform Act, is described below. Presumably as a result of its passage, the McDuffy plaintiffs did not pursue at that time any requests for additional or remedial relief.

**Fact:** The plaintiffs returned in late 1999; a single justice sent the case to the Superior Court for findings and recommendations in June 2002.

> Six years later, in late 1999, the plaintiffs filed a motion for further relief with the single justice. Following his consideration and resolution of various motions on issues relating to remedy and discovery, the single justice entered an order of reference on June 29, 2002, to the Superior Court.

**Fact:** Focus districts: Brockton, Lowell, Springfield and Winchendon. Comparison districts included Wellesley.

> The nineteen plaintiffs attend schools in nineteen different school districts. In light of this large number, the decision was made to proceed to trial by focusing the factual evidence on a group of districts fewer than the total, and the plaintiffs ultimately selected four: Brockton, Lowell, Springfield, and Winchendon (referred to collectively hereafter as “the focus districts” or “the four focus districts”). In addition, the plaintiffs offered limited amounts of evidence concerning essentially three other districts - - Brookline, Concord/Carlisle and Wellesley - - all of which had been presented as “comparison districts” in the original McDuffy proceedings. See McDuffy, 415 Mass. at 555. The defendants were offered the opportunity to select one or more different school districts on which to present factual evidence for other comparison purposes, but they chose not to do so.

**Fact:** Recommendation: order the state to find the actual cost in the focus districts, measures to improve district capacity, and then implement the changes.

> Translated into this case, the relief would be an order directing the State defendants to: (1) ascertain the actual cost of providing the level of education in each of the focus school districts that permits all children in the district’s public schools the opportunity to acquire the capabilities outlined in McDuffy -- a directive that means, at present, the actual cost of implementing all seven of the Massachusetts curriculum frameworks in a manner appropriate for all the school district’s children; (2) determine the costs associated with measures, to be carried out by the department working with the local school district administrations, that will provide meaningful improvement in the capacity of these local districts to carry out an effective implementation of the necessary educational program; and (3) implement whatever funding and administrative changes result from the determinations made in (1) and (2).

**Fact:** Recommendation: the court should keep jurisdiction.

> Further, I recommend that the court give a definite, but limited, period of time for the defendants to carry out this order and report back to the court with a plan and timetable for implementation, perhaps six months. I also recommend, as in New York, that the court continue to retain jurisdiction over the case to allow the court, or a single justice, or a judge of the Superior Court, to monitor the remedial process and provide whatever direction may be appropriate.

**Fact:** The lead McDuffy plaintiff was a Brockton student. (footnote)

> It is of some interest that the lead plaintiff in the McDuffy case, Jami McDuffy, was a student in the Brockton, Massachusetts, school system when the case was filed, and at least at the time the remedy trial began in 2003, was herself a teacher in the Brockton school system.

### C7. The State Constitutional Mandate for Education: The McDuffy and Hancock Decisions, Rhoda E. Schneider, General Counsel

- Type: agency document (article by the agency counsel; not a ruling)
- Issuing body: Department of Elementary and Secondary Education
- Date: last updated September 27, 2007
- URL: https://www.doe.mass.edu/lawsregs/litigation/mcduffy-hancock.html (accessed December 28, 2026)
- Pinpoint: "McDuffy" and "Hancock" sections
- File: c-dese-mcduffy-hancock.txt

**Fact:** McDuffy: 415 Mass. 545, 615 N.E.2d 516, June 1993; complaint begun 1978, amended 1990, for students in property-poor communities.

> In June 1993, the Massachusetts Supreme Judicial Court issued its decision in McDuffy v. Secretary of the Executive Office of Education, 415 Mass. 545, 615 N.E.2d 516 (1993). The decision established the state constitutional standards against which education reform efforts in Massachusetts would be judged. The complaint, which was initiated in 1978 and amended in 1990, was brought on behalf of students in certain property-poor communities who alleged that the school finance system violated the education clause of the Massachusetts Constitution.

**Fact:** McDuffy ordered no equalized spending.

> The plaintiffs did not request, and the court did not order, equalized spending on public education. Instead, the court left it to the legislative and executive branches of state government to devise a remedy that would meet the constitutional duty.

**Fact:** CONFLICT: this page calls the Chief Justice's Hancock opinion the majority opinion. The opinion itself (C9) shows she wrote for three Justices.

> Chief Justice Margaret Marshall, in the court's majority opinion, wrote:

### C8. The State Auditor’s Report on School Finance Reform in Massachusetts

- Type: agency document
- Issuing body: Office of the State Auditor, Division of Local Mandates
- Date: file path dated August 1997
- URL: https://www.mass.gov/files/documents/2016/08/os/199708-school-finance-reform-mass-c71s32of1993.pdf (accessed December 28, 2026)
- Pinpoint: report pages 1-2, 39-40
- File: c-auditor-1997.txt

The text is scanned: spellings such as "McDuffi" are extraction errors.

**Fact:** Filed 1978; twice held while the Legislature acted on equalization.

> While this challenge was originally filed in 1978, the case was twice informally placed on hold to allow for implementation and evaluation of legislative attempts to equalize educational resources across the state 2.

**Fact:** Date of signing: June 18, 1993, three days after McDuffy.

> On June 18, 1993, three days after the McDuffy decision was issued, the ERA was signed into law.

**Fact:** The Legislature enacted the 1993 act notwithstanding the local mandate law (C2).

> G. L. c. 29, s. 27C, the Local Mandate Law, generally provides that the Commonwealth shall assume the cost of state—mandated expenses. Nonetheless, the General court is free to override or suspend its application, and did so by including language to that effect in Section 67 of the ERA.

**Fact:** Funding after McDuffy: over $1 billion in added state and local money through 1997.

> investment of over $1 billion in additional state and local resources through 1997.

**Fact:** 1993 and 1996 per-pupil spending in McDuffy comparison districts (first value valuation ratio, then 1993, 1996, difference): includes Wellesley and Brockton.

> Brookline 308.40 $7,772 $8,242 $ 470 6 % Concord 336.91 $7,512 $8,033 $ 521 7% Wellesley 416.68 $7,334 $7,289 $ (45) (1%) State Average 100.00 $5,241 $5,944 S 703 13 % Lowell 30.70 $4,682 $5,604 $ 922 20 % Brockton 34.73 $4,090 $5,524 $ 1,434 35 % Leicester 50.23 $3,988 $5,144 $ 1,156 29 % Winchendon 31.05 $3,717 $4,754 $ 1,037 28 %

### C9. Hancock v. Commissioner of Education, 443 Mass. 428 (2005), SJC-09267, slip opinion

- Type: court opinion
- Issuing body: Supreme Judicial Court
- Date: argued October 4, 2004; decided February 15, 2005
- URL: https://nces.ed.gov/edfin/pdf/lawsuits/Hancock_v_Driscoll_MA.pdf (accessed December 28, 2026)
- Pinpoint: slip pages as noted
- File: c-hancock-slip.txt

**Vote and line-up.** Seven Justices sat. Five voted to deny relief and end the case; two dissented.

| Writing | Author | Joined by | Position |
|---|---|---|---|
| Order "By the Court" | unsigned | majority | Motion for further relief denied; jurisdiction ended |
| Concurrence (lead opinion; a plurality) | Marshall, C.J. | Spina, Cordy | Reaffirmed McDuffy; no present violation |
| Concurrence | Cowin, J. | Sosman | No violation; would overrule McDuffy in significant respects |
| Dissent | Greaney, J. (single justice who had supervised the case) | Ireland | Violation in the focus districts; would order a cost study |
| Dissent | Ireland, J. | Greaney | Violation; would order the judge's cost determinations |

**The majority agreed only on the order.** No reasoning in the Chief Justice's opinion had four votes as a writing. The case is cited by later courts as "Marshall, C.J., concurring" (C10).

**Dismissed or not decided.** Nothing was dismissed on a motion to dismiss; the motion for further relief was denied and the whole case disposed of. The trial evidence covered four districts; the other plaintiffs' claims were not tried separately (C6, footnote; C9 slip p. 21), and the order disposed of the case "in its entirety." Equal protection was not before the court (slip p. 41).

**Fact:** Plaintiffs included students in Brockton, Springfield and Winchendon. (slip p. 1, footnote 1)

> Public school students in certain cities and towns of the Commonwealth, including Brockton, Springfield, and Winchendon.

**Fact:** MAJORITY: the whole of the court's order. (slip p. 2)

> BY THE COURT. This matter is before the court on reservation and report by a single justice. A full description of the procedural background of the matter is set forth in the concurring opinion of the Chief Justice. A majority of the Justices decline to adopt the conclusion of the specially assigned judge of the Superior Court that the Commonwealth presently is not meeting its obligations under Part II, c. 5, § 2, of the Massachusetts Constitution, and reject her recommendation for further judicial action at this time. The plaintiffs' motion for further relief is therefore denied, and the single justice's ongoing jurisdiction shall be terminated. By this action, the court disposes of the case in its entirety. So ordered.

**Fact:** PLURALITY: who wrote the lead opinion. (slip p. 3)

> MARSHALL, C.J. (concurring, with whom Spina and Cordy, JJ., join).

**Fact:** The single justice's question to the full court. (slip p. 22)

> The question, as framed by the single justice, is "whether, within a reasonable time, appropriate legislative action has been taken to provide public school students with the education required under the Massachusetts Constitution." Put another way, the single justice asked whether, notwithstanding the considerable changes in public education that have occurred since 1993, the Commonwealth remains in violation of the education clause.

**Fact:** PLURALITY: McDuffy described. (slip p. 4)

> where the Commonwealth had delegated the responsibility for public school education to local communities, and its system of funding primary and secondary public education relied all but exclusively on local property taxes.

**Fact:** PLURALITY: the act came three days after McDuffy, enacted by emergency preamble June 18, 1993. (slip p. 4)

> Three days after McDuffy issued, the omnibus Education Reform Act of 1993 (act), long under consideration in the Legislature, became law. See St. 1993, 71, enacted by emergency preamble on June 18, 1993.

**Fact:** PLURALITY: accepted the trial judge's findings but held the shortcomings were not the McDuffy kind. (slip p. 6)

> I accord great deference to the Superior Court judge's thoughtful and detailed findings of fact. I accept those findings, and share the judge's concern that sharp disparities in the educational opportunities, and the performance, of some Massachusetts public school students persist. The public education system we review today, however, is not the public education system reviewed in McDuffy. Its shortcomings, while significant in the focus districts, do not constitute the egregious, Statewide abandonment of the constitutional duty identified in that case.

**Fact:** PLURALITY: conclusion on the constitutional charge. (slip p. 8)

> I cannot conclude that the Commonwealth currently is not meeting its constitutional charge to "cherish the interests of . . . public schools." Part II, c. 5, § 2.

**Fact:** PLURALITY: McDuffy is not abandoned. (slip p. 8)

> I interject some words of caution. I do not retreat from the court's holding in McDuffy.

**Fact:** PLURALITY, describing the split: two other Justices agreed on the result for different reasons and would overrule McDuffy in significant respects. (slip p. 8)

> Two other Justices are in accord, although for different reasons, that under McDuffy the Commonwealth presently is meeting its constitutional obligation to educate. Post at (Cowin, J., concurring, with whom Sosman, J., joins). Whereas Justice Spina, Justice Cordy, and I would affirm McDuffy, they would overrule it in significant respects.

**Fact:** PLURALITY: future challenges remain possible. (slip p. 9)

> Nothing I say today would insulate the Commonwealth from a successful challenge under the education clause in different circumstances.

**Fact:** PLURALITY: the test applied. (slip p. 10)

> they have not shown that the defendants are acting in an arbitrary, nonresponsive, or irrational way to meet the constitutional mandate.

**Fact:** PLURALITY: what the clause requires of the Governor and Legislature. (slip p. 36)

> The education clause mandates that the Governor and the Legislature have a plan to educate all public school children and provide the resources to establish and maintain that plan. See McDuffy, supra at 621. At the same time, the education clause leaves the details of education policymaking to the Governor and the Legislature.

**Fact:** PLURALITY: rejected a cost study as rife with policy choices. (slip p. 45)

> Second, the study the dissenting Justices would order is rife with policy choices that are properly the Legislature's domain.

**Fact:** PLURALITY: a study would lead to orders on appropriations. (slip p. 46)

> Finally, and most significantly, the study would not be a final order, but a starting point for what inevitably must mean judicial directives concerning appropriations.

**Fact:** PLURALITY: spending change after 1993 (from the trial findings). (slip p. 24)

> In sheer dollars, the total amount annually spent on kindergarten to grade twelve education rose from approximately $3.6 billion in fiscal year (FY) 1993, prior to passage of the act, to $10.1 billion in FY 2002.

**Fact:** PLURALITY: net school spending in the focus districts, 1993 to 2003. (slip p. 25)

> The judge found that, between 1993 and 2003, annual net school spending nearly doubled in Springfield (from $126.2 million to $236.4 million), and more than doubled in Brockton (from nearly $56 million to $143.5 million), Lowell (from $61 million to $136 million), and Winchendon (from approximately $5.78 million to almost $14 million).

**Fact:** PLURALITY: the judge had found the foundation budget formula structurally flawed. (slip p. 33)

> The judge reasoned that "a very important and independent cause" of poor student performance in the focus districts was that the foundation budget formula, on which all Massachusetts public schools depend, is structurally flawed because it fails to account for the true costs of: special education, aligning school districts with the curriculum frameworks, providing adequate teacher salaries (which comprise the "largest category of expenditure" in a school district's budget), and educating students who are bilingual or of limited English proficiency.

**Fact:** COWIN concurrence (with Sosman): concurred in the result. (slip p. 49)

> COWIN, J. (concurring, with whom Sosman, J., joins). I concur in the decision by the court today because the plaintiffs have not demonstrated that the Commonwealth has violated Part II, c. 5, § 2, of the Massachusetts Constitution, the "education clause."

**Fact:** COWIN concurrence: McDuffy read too much into the clause. (slip p. 52)

> I believe the McDuffy opinion read too much into the education clause, and that the Chief Justice's concurring opinion erroneously endorses that aspect of the decision.

**Fact:** COWIN concurrence: McDuffy guidelines should be rejected. (slip p. 53)

> Therefore, I believe that if McDuffy is to stand at all, its overreaching "guidelines" should be rejected

**Fact:** COWIN concurrence: courts may not order unappropriated spending. (slip p. 56)

> Where, as here, the remedy for an alleged deprivation would require a court to order the Commonwealth to spend money that the Legislature has not appropriated, judicial intervention is not permitted.

**Fact:** GREANEY dissent (with Ireland). (slip p. 65)

> GREANEY, J. (dissenting, with whom Ireland, J., joins).

**Fact:** GREANEY dissent: would order the cost study. (slip p. 74)

> I would adopt the judge's recommendation that we order the department promptly to conduct a study to assess the actual costs of effective implementation of the educational programs intended to provide an adequate education in the four focus districts.

**Fact:** GREANEY dissent: the remedy involved no appropriation order. (slip p. 82)

> But the remedy I propose has nothing to do with orders for the appropriation of money.

**Fact:** GREANEY dissent: called the result a plurality result. (slip p. 77)

> The plurality result reached today both undermines protections guaranteed to the students in the focus districts (and in other districts where the obligations of the education clause are not being fulfilled) and ignores

**Fact:** GREANEY dissent: on McDuffy's vote. (slip p. 78)

> The McDuffy court unanimously held that children in the Commonwealth are constitutionally entitled to an education that is reasonably calculated to provide them with the seven capabilities

**Fact:** A footnote in the Greaney dissent records a separate McDuffy opinion by Justice O'Connor, concurring in part and dissenting in part (CONFLICT in wording with "unanimously" above). (slip p. 78, footnote)

> Justice O'Connor dissented to express his view that the record failed to establish that the Commonwealth was not providing a public education in keeping with those guidelines. See McDuffy v. Secretary of the Executive Office of Educ., 415 Mass. 545, 621 (1993) (O'Connnor, J., concurring in part and dissenting in part).

**Fact:** IRELAND dissent (with Greaney). (slip p. 84)

> IRELAND, J. (dissenting, with whom Greaney, J., joins).

**Fact:** IRELAND dissent: would order only the cost determinations, within six months. (slip p. 91)

> I would impose only the remedies ordered by the judge that require the defendants, within six months, to determine the actual costs associated with (1) implementing all seven of the curriculum frameworks that the Commonwealth chose as a way to implement the McDuffy capabilities, and (2) measures that would provide assistance to districts effectively to implement the Commonwealth's educational program.

### C10. Doe No. 1 v. Secretary of Education, 479 Mass. 375 (2018), SJC-12275, slip opinion

- Type: court opinion
- Issuing body: Supreme Judicial Court
- Date: argued October 2, 2017; decided April 24, 2018
- URL: https://www.mass.gov/files/documents/2018/04/24/12275.pdf (accessed December 28, 2026)
- Pinpoint: slip pages as noted
- File: c-doe-slip.txt

**Ruling.** Unanimous on the panel listed (Gants, C.J., Lenk, Lowy, Budd, Cypher and Kafker; no separate opinion appears), opinion by Budd, J. The court affirmed dismissal of a suit by five Boston students against the charter school cap, on the education clause and on equal protection. It ordered no change. The slip opinion does not print the Official Reports page; "479 Mass. 375" was seen in a later party filing (C14).

**Fact:** Panel. (slip p. 1)

> Present: Gants, C.J., Lenk, Lowy, Budd, Cypher, & Kafker, JJ.

**Fact:** Background: how the cap works. (slip p. 9)

> The net school spending cap limits the amount of school district money that must be set aside for commonwealth charter schools (and therefore limits the amount of commonwealth charter school seats in a district).

**Fact:** The statute limits net school spending on Commonwealth charter tuition: 9 percent for most districts. (slip p. 10)

> For most school districts in the Commonwealth, the statute limits net school spending to nine per cent of total public education spending.

**Fact:** The court agreed that the education clause imposes a duty of adequacy. (slip p. 21)

> We agree with the plaintiffs that the education clause imposes an affirmative duty on the Commonwealth to provide a

**Fact:** Continuation of the sentence above on the next slip page. (slip p. 22)

> enrolled that qualifies as constitutionally "adequate."

**Fact:** Why the education claim failed. (slip p. 22)

> they have failed to state a claim under the education clause

**Fact:** What a plaintiff had to plead. (slip p. 23)

> To allege that the Commonwealth has failed to fulfil its duty to educate, plaintiffs must plead sufficient facts that, accepted as true, demonstrate that the Commonwealth's extant public education plan does not provide reasonable assurance of an opportunity for an adequate education to "all of its children, rich and poor, in every city and town," McDuffy, 415 Mass. at 606, over a reasonable period of time, or is otherwise "arbitrary, nonresponsive, or irrational."

**Fact:** The complaint did not meet it. (slip p. 24)

> have not alleged any facts to support a claim that the Commonwealth's public education plan does not provide reasonable assurance of improvements for their schools' performance over a reasonable period of time.

**Fact:** No right to attend charter schools; the requested remedy was not available. (slip p. 26)

> Furthermore, even if the plaintiffs had successfully stated a claim under the education clause, the specific relief that they seek would not be available. The education clause provides a right for all the Commonwealth's children to receive an adequate education, not a right to attend charter schools.

**Fact:** A statewide failure was not required to state a claim. (slip p. 24, footnote 25)

> We disagree with the motion judge that this language implies the need for a "Statewide abandonment" of the education clause duty in order to state an education clause claim. If the Commonwealth's public education plan were to abandon students attending schools in a particular city or town, those students may seek recourse under the clause.

**Fact:** Equal protection: rational basis review applied. (slip p. 31)

> Where the charter school cap statute "neither burdens a fundamental right nor targets a suspect class," it is subject to rational basis review.

**Fact:** Equal protection: the cap had a rational basis in allocating funds among all students. (slip p. 33)

> The cap is an effort to allocate education funding among all the Commonwealth's students attending these two types of publicly funded schools.

**Fact:** Result. (slip p. 37)

> Conclusion. For the reasons stated above, we conclude that the plaintiffs failed to state a claim that G. L. c. 71, § 89 (i), violates the education clause or equal protection rights embodied in the Massachusetts Constitution. The judgment of the Superior Court is affirmed.

### C11. Massachusetts (school finance litigation summary)

- Type: secondary
- Issuing body: Harvard Law School Youth Law Lab (ylab)
- Date: undated; page footer 2024
- URL: https://ylab.law.harvard.edu/massachusetts/ (accessed December 28, 2026)
- Pinpoint: "Hancock v. Driscoll" and "Mussotte v. Peyser"
- File: c-ylab.txt

**Fact:** Hancock vote described as 5-2.

> On February 15, 2005, the High Court rejected Judge Botsford’s recommendations and ruled in favor of the defendants. Although the 5-2 ruling reaffirmed McDuffy,

**Fact:** Mussotte filing: June 2019, Suffolk Superior Court, 13 parents and two advocacy groups.

> In June, 2019, 13 parents filed a complaint in Suffolk County Superior Court on behalf of their children, along with two advocacy groups, arguing that state education officials are failing to meet their constitutional requirement to provide all Massachusetts students with an adequate education. Mussotte v. Peyser.

**Fact:** Mussotte claims.

> Plaintiffs alleged violations of the state constitution’s education adequacy clause, as well as violations of equal protection of the laws based on income, race and national origin.

**Fact:** Mussotte end: plaintiffs agreed in January 2020 to drop the suit after the Student Opportunity Act. CONFLICT: the page dates the signing to "November 26th, 2020"; the act is chapter 132 of the Acts of 2019.

> In January of 2020, the Plaintiffs agreed to drop the lawsuit in response to Governor Baker’s education funding legislation, the Student Opportunity Act (“SOA”, which was signed into law November 26th, 2020.

### C12. Big Win for Massachusetts Students as Lawmakers Commit to Boost School Funding by $1.5 Billion

- Type: secondary (advocacy)
- Issuing body: Education Law Center
- Date: undated on the extracted text
- URL: https://edlawcenter.org/major-victory-in-massachusetts-legislature-enacts-law-calling-for-1-5-billion-increase-in-school-funding/ (accessed December 28, 2026)
- Pinpoint: body
- File: c-elc.txt

**Fact:** Mussotte: June 2019, parents in seven low-wealth districts.

> In June 2019, parents in seven low-wealth school districts a filed a school funding lawsuit, Mussotte v. Peyser, to prompt legislative action. The lawsuit claimed that persistent underfunding deprived children of their right to an adequate education under the Massachusetts Constitution.

### C13. 2019 Year in Review

- Type: secondary (plaintiffs’ counsel)
- Issuing body: Lawyers for Civil Rights
- Date: November 2019
- URL: https://lawyersforcivilrights.org/wp-content/uploads/2019/11/2019-Annual-Report-DIGITAL.pdf (accessed December 28, 2026)
- Pinpoint: school funding pages
- File: c-lcr-2019.txt

CONFLICT: this report says Mussotte was pending before the Supreme Judicial Court; C11 puts the filing in Suffolk Superior Court. Both can be true if the case was moved or refiled, but no source opened says so. The docket is needed.

**Fact:** Court where the case stood in late 2019.

> The case is currently pending before the Supreme Judicial Court

**Fact:** Plaintiffs’ communities named.

> Plaintiffs are students and families from communities such as Chelsea, Springfield, and Fall River.

### C14. Batchelor v. Department of Elementary and Secondary Education, complaint for declaratory and injunctive relief

- Type: court filing (party pleading; allegations, not findings)
- Issuing body: plaintiffs’ counsel; copy posted by Lawyers for Civil Rights
- Date: stamped filed May 20, 2026, Suffolk Superior Court
- URL: https://lawyersforcivilrights.org/wp-content/uploads/2026/05/As-Filed-2026.05.20-MA-Deseg-Complaint-FINAL.pdf (accessed December 28, 2026)
- Pinpoint: introduction and prayer for relief
- File: c-batchelor-complaint.txt

A segregation and adequacy suit, not a challenge to the chapter 70 formula. The docket number is blank on this copy. No later step was found.

**Fact:** Claim.

> 1. The Massachusetts Constitution guarantees schoolchildren the right to an adequate education and to equal protection under the law. The Commonwealth’s current educational system violates both guarantees by maintaining racially segregated school districts characterized by concentrated poverty that deny Black and Latino students an adequate and equal education and undermine the State’s civic and economic future.

**Fact:** Remedies pointed to include transportation and facilities funding.

> From investing in inter-district magnet and regional schools, to meaningful voluntary cross-district transfer opportunities, to improved transportation, to leveraging construction and facilities funding to incentivize integration, the Commonwealth has available to it a variety of strategies to rectify school segregation and its resulting harms.

**Fact:** Relief asked: a remedial plan addressing districting and residency rules.

> D. Order Defendants to prepare and submit to the Court and to Plaintiffs a detailed remedial plan to eliminate the unconstitutional effects of the challenged districting and residency rules with measurable and enforceable benchmarks, implementation timelines, periodic reporting requirements, and mechanisms for judicial oversight;

**Fact:** Doe citation as printed by a party.

> Doe v. Sec’y of Educ., 479 Mass. 375, 387 n.23

### C15. Public School Students File Landmark Education Lawsuit Against Massachusetts

- Type: secondary (plaintiffs’ counsel)
- Issuing body: Lawyers for Civil Rights
- Date: page on the May 2026 filing
- URL: https://lawyersforcivilrights.org/our-impact/education/landmark-education-lawsuit-against-massachusetts/ (accessed December 28, 2026)
- Pinpoint: body
- File: c-lcr-batchelor.txt

**Fact:** Plaintiffs.

> The plaintiffs include nine students and four community organizations from segregated school districts across the state, including Springfield, Holyoke, Boston, Lawrence, Brockton, Lynn, and Worcester. The community organizations include Essex County Community Organization, Worcester Interfaith, YWCA of Central Massachusetts, and Out Now.

**Fact:** Court and caption.

> The case, Batchelor, et al. v. Massachusetts Department of Elementary and Secondary Education, et al. was filed in the Suffolk County Superior Court.

### C16. Current Developments in Municipal Law 2018, Book 2: Massachusetts court cases (includes Caplan v. Town of Acton, 479 Mass. 69 (2018))

- Type: agency publication reprinting a court opinion (the reprint carries publisher headnotes; quote only opinion text)
- Issuing body: Department of Revenue, Division of Local Services
- Date: 2018
- URL: https://www.mass.gov/doc/book-2-massachusetts-court-cases-1/download (accessed December 28, 2026)
- Pinpoint: Caplan opinion, Official Reports pages shown in brackets
- File: c-dls-cases-2018.txt

**Caplan.** George Caplan v. Town of Acton, Supreme Judicial Court, March 9, 2018. The court held that public grants to a church had to be judged under the three-factor anti-aid test rather than being barred outright, and ruled for the plaintiffs in part on a preliminary injunction. It was about historic preservation money, not schools; its use here is its statement of earlier school rulings. Vote and author were not confirmed from the text (a search result says Gants, C.J., wrote and Cypher, J., dissented).

**Bloom v. School Committee of Springfield, 376 Mass. 35 (1978)**, **Commonwealth v. School Committee of Springfield, 382 Mass. 665 (1981)** and the Opinions of the Justices were not opened; they appear here only as Caplan describes them.

**Fact:** Bloom (1978): a law requiring school committees to lend textbooks to private school students was unconstitutional.

> in Bloom, 376 Mass. at 42, we declared unconstitutional a statute requiring public school committees to lend textbooks to children attending private schools because we could infer from this statutory scheme no other purpose than to aid private schools “in carrying out their essential

**Fact:** Advisory opinions on private school aid, as listed.

> See also Opinion of the Justices, 401 Mass. 1201, 1202, 514 N.E.2d 353 (1987) (tax deduction for expenditures on tuition, textbooks, and school transportation); Opinion of the Justices, 357 Mass. 846, 847-848, 259 N.E.2d 564 (1970) (vouchers for private school students); Opinion of the Justices, 357 Mass. 836, 837- 838, 258 N.E.2d 779 (1970)

**Fact:** Why the 1917 convention rewrote the limit.

> Faced with this uncertainty, delegates to the Constitutional Convention of 1917 sought “to tighten the prohibition of public support for religious education” and “to protect State and municipal treasuries from the growing pressure of interest groups in search of private appropriations.” Springfield, 382 Mass. at 673.

### C17. Significant Litigation in FY 2005 (Holden v. Wachusett Regional School District Committee, 445 Mass. 656 (2005))

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education
- Date: FY 2005 report
- URL: https://www.doe.mass.edu/lawsregs/litigation/fy05report.html (accessed December 28, 2026)
- Pinpoint: items 1 and 2
- File: c-dese-lit-fy05.txt

Holden tested how the 1993 finance system applies inside a regional district. The opinion was not opened. Month, vote and holding below are the department's description.

**Fact:** Unanimous decision upholding the Commissioner’s power over regional agreement amendments.

> In December 2005, the Massachusetts Supreme Judicial Court issued a unanimous decision upholding the Commissioner's authority to approve or disapprove amendments to regional school district agreements.

**Fact:** The dispute: the amendment would have raised the poorest town’s share of spending above the required minimum.

> The proposed amendment to the regional agreement had been adopted by four of the five member towns. It would have required the fifth and poorest town, Rutland, to pay far more than its per student share of the excess amount that the regional school committee voted to spend each year. The Commissioner declined to approve the proposed amendment, stating that it was contrary to the intent of the regional school district statute and school finance system under the Education Reform Act, it created an unreasonable and unjustifiable burden on a minority of member towns, and it was arithmetically ambiguous.

### C18. Massachusetts Supreme Judicial Court invalidates millionaire’s tax ballot question as unconstitutional (Anderson v. Attorney General, SJC-12422)

- Type: secondary
- Issuing body: Ernst & Young, Tax News Update
- Date: June 2018
- URL: https://taxnews.ey.com/news/2018-1268-massachusetts-supreme-judicial-court-invalidates-millionaires-tax-ballot-question-as-unconstitutional (accessed December 28, 2026)
- Pinpoint: body and footnote 1
- File: c-ey-anderson.txt

The opinion was not opened. The Official Reports citation (479 Mass. 780) was seen only in search results.

**Fact:** Holding: the 2018 initiative for a 4 percent tax over $1 million, earmarked to education and transportation, should not have been certified.

> On June 18, 2018, the Massachusetts Supreme Judicial Court (SJC) decided Anderson v. Attorney General,1 invalidating Initiative Petition 15-17 (IP 15-17), which was scheduled for the November 2018 ballot and, if approved by voters, would have amended the state constitution to allow an additional 4% tax on income over $1 million. According to IP 15-17, this additional revenue would be designated for transportation and education, "subject to appropriation" by the Massachusetts Legislature.

**Fact:** Line-up.

> The SJC's opinion was written by Justice Gaziano, joined by Justices Lowy, Cypher and Kafker. Justice Lenk wrote a concurring opinion. Justice Budd wrote a dissenting opinion joined by Chief Justice Gants.

### C19. SJC approves millionaire tax ballot summary (Anderson v. Attorney General, 2022)

- Type: secondary (news)
- Issuing body: CommonWealth Beacon, Shira Schoenberg
- Date: June 22, 2022
- URL: https://commonwealthbeacon.org/politics/sjc-approves-millionaire-tax-ballot-summary/ (accessed December 28, 2026)
- Pinpoint: body
- File: c-cwb-anderson.txt

The opinion was not opened; no official copy was found.

**Fact:** Unanimous ruling, written by Justice Lowy, that the ballot summary of the legislative amendment was fair.

> In a 16-page decision written by Justice David Lowy, the court decided unanimously that the language is not unfair and misleading, so it can appear on the ballot and informational materials.

### C20. Significant Litigation in FY 2007 (charter grant standing)

- Type: agency document
- Issuing body: Department of Elementary and Secondary Education
- Date: FY 2007 report
- URL: https://www.doe.mass.edu/lawsregs/litigation/fy07report.html (accessed December 28, 2026)
- Pinpoint: item 1
- File: c-dese-lit-fy07.txt

**Fact:** 2007: school committees lacked standing to challenge Commonwealth charter grants.

> Three school committees challenged the decision of the Board of Education in 2004 to grant a charter to the Advanced Math and Science Academy (AMSA) Charter School. In March 2007, the Supreme Judicial Court rejected all of the plaintiffs' legal claims. The court held that school committees lack standing to challenge the grant of Commonwealth charters and affirmed the broad discretion of the Board of Education under the charter school statute, Mass. Gen. Laws c. 71, § 89.


### C21. McDuffy v. Secretary of the Executive Office of Education, 415 Mass. 545 (1993)

- Issuing body: Supreme Judicial Court of Massachusetts
- Date: June 15, 1993
- URL: https://static.case.law/mass/415/cases/0545-01.json (accessed December 28, 2026, in the owner's Chrome with permission)
- File: c-mcduffy.txt
- Pinpoint: Opinion of the court, Liacos, C.J.; separate opinion, O'Connor, J.

**Fact:** Five Justices sat.

> Suffolk. February 2, 1993. June 15, 1993. Present: Liacos. C.J.. Abrams. Nolan. O’Connor. & Greaney. JJ

**Fact:** Who sued and what they asked for.

> In this case, sixteen students of the Commonwealth’s public schools in sixteen different towns and cities of the Commonwealth sued the Board of Education, the Commissioner of Education, the Secretary of the Executive Office of Education, and the Treasurer and Receiver General, seeking a declaration of rights under G. L. c. 231A (1990 ed.) that the Commonwealth has failed to fulfil its duty to provide them an education as mandated by the Constitution. The plaintiffs claim that the State’s school-financing system effectively denies them the opportunity to receive an adequate education in the public schools in their communities. This denial of the opportunity for an adequate education, the plaintiffs claim, violates both Part II, c. 5, § 2, and arts. 1 and 10 of the Declaration of Rights of the Massachusetts Constitution.

**Fact:** The first suit was filed in May 1978.

> Initially, suit was commenced in May, 1978, under the caption Webby vs. Dukakis, by the filing of a complaint and a motion for class certification in the Supreme Judicial Court for the county of Suffolk.

**Fact:** Equal spending per pupil not required.

> We need not conclude that equal expenditure per pupil is mandated or required, although it is clear that financial disparities exist in regard to education in the various communities. It is also clear, however, that fiscal support, or the lack of it, has a significant impact on the quality of education each child may receive.

**Fact:** Wellesley was a comparison district.

> The parties have stipulated that students in the plaintiffs’ districts are offered “significantly fewer educational opportunities and lower educational quality than” students in the schools in the “comparison” districts of Brookline, Concord, and Wellesley.

**Fact:** The state had failed to meet its duty.

> It is clear that c. 5, § 2, obligates the Commonwealth to educate all its children. The bleak portrait of the plaintiffs’ schools and those they typify, painted in large part by the defendants’ own statements and about which no lack of consensus has been shown, leads us to conclude that the Commonwealth has failed to fulfil its obligation.

**Fact:** The seven capabilities, as guidelines.

> As has been done by the courts of some of our sister States, we shall articulate broad guidelines and assume that the Commonwealth will fulfil its duty to remedy the constitutional violations that we have identified. The guidelines set forth by the Supreme Court of Kentucky fairly reflect our view of the matter and are consistent with the judicial pronouncements found in other decisions. An educated child must possess “at least the seven following capabilities: (i) sufficient oral and written communication skills to enable students to function in a complex and rapidly changing civilization; (ii) sufficient knowledge of economic, social, and political systems to enable students to make informed choices; (iii) sufficient understanding of governmental processes to enable the student to understand the issues that affect his or her community, state, and nation; (iv) sufficient self-knowledge and knowledge of his or her mental and physical wellness; (v) sufficient grounding in the arts to enable each student to appreciate his or her cultural and historical heritage; (vi) sufficient training or preparation for advanced training in either academic or vocational fields so as to enable each child to choose and pursue life work intelligently; and (vii) sufficient level of academic or vocational skills to enable public school students to compete favorably with their counterparts in surrounding states, in academics or in the job market.”

**Fact:** Specifics left to the other branches.

> Thus, we leave it to the magistrates and the Legislatures to define the precise nature of the task which they face in fulfilling their constitutional duty to educate our children today, and in the future.

**Fact:** The order.

> impose an enforceable duty on the magistrates and Legislatures of this Commonwealth to provide education in the public schools for the children there enrolled, whether they be rich or poor and without regard to the fiscal capacity of the community or district in which such children live. It shall be declared also that the constitutional duty is not being currently fulfilled by the Commonwealth. Additionally, while local governments may be required, in part, to support public schools, it is the responsibility of the Commonwealth to take such steps as may be required in each instance effectively to devise a plan and sources of funds sufficient to meet the constitutional mandate. No present statutory enactment is to be declared unconstitutional, but the single justice may, in his or her discretion, retain jurisdiction to determine whether, within a reasonable time, appropriate legislative action has been taken.

**Fact:** Equal protection not decided.

> In the view we take of Part II, c. 5, § 2, we need not decide the equal protection issue.

**Fact:** Justice O'Connor dissented from the finding of failure.

> I do not agree, however, that the record establishes that the Commonwealth has failed to provide public education in keeping with those guidelines. Therefore, I do not agree that the plaintiffs have proved that the defendants have violated the plaintiffs’ constitutional entitlement to an education.

#### C: The rulings, one by one

- **McDuffy v. Secretary of the Executive Office of Education**, 415 Mass. 545, Supreme Judicial Court, June 15, 1993 (C6, C7). Author: Liacos, C.J. (C9, Ireland dissent footnote). Vote: one partial dissent (O'Connor, J.); the full line-up was not seen. Held: the education clause imposed an enforceable duty that the Commonwealth was not then meeting. Ordered: a declaration and remand; a single justice could keep jurisdiction. Declined: to declare any statute unconstitutional or to require equal spending. Afterward: the Education Reform Act was signed June 18, 1993, with a foundation budget phased in over seven years (C8, C9). The act had been in the works before the decision (C7); the sources differ in how much weight they give the case (compare C9, Marshall and Greaney).
- **Hancock v. Commissioner of Education**, 443 Mass. 428, February 15, 2005 (C9). 5-2 on the order only; 3-2-2 on reasons. Ordered: nothing beyond ending the case. Funding afterward: no source opened ties a later funding change to Hancock. The next large formula law was the 2019 act (other parts of the packet).
- **Doe No. 1 v. Secretary of Education**, 479 Mass. 375, April 24, 2018 (C10). Cap upheld against dismissal-stage challenge. No funding change ordered.
- **Mussotte v. Peyser**, filed June 2019, not 2018 (C11, C12). No ruling found; plaintiffs agreed in January 2020 to drop it after the Student Opportunity Act (C11, secondary).
- **Batchelor v. Department of Elementary and Secondary Education**, filed May 20, 2026 (C14, C15). Pending as far as found; no docket number or later step seen.
- **Hellman v. Department of Elementary and Secondary Education**, First Circuit, March 20, 2026; review denied December 14, 2026 (C3, C4). Concerns where special education services are delivered, not how schools are funded.

#### C: Not found

| Wanted | Tried |
|---|---|
| McDuffy opinion, 415 Mass. 545 | https://static.case.law/mass/415/cases/0545-01.json (DISALLOWED). NCES lawsuit index (lists Hancock only for Massachusetts). No mass.gov or doe.mass.edu copy found in two searches |
| Bound text of Hancock and Doe | https://static.case.law/mass/443/cases/0428-01.json and /mass/479/cases/0375-01.json (DISALLOWED); slip opinions used instead |
| Anderson v. Attorney General, 2018 (SJC-12422) and 2022 (SJC-13257) opinions | https://www.mass.gov/files/documents/2018/06/18/12422.pdf (404); two searches |
| Full list of McDuffy plaintiffs' towns | Only Brockton confirmed (C6). C8 names Lowell, Brockton, Leicester and Winchendon as the poorer comparison districts |
| "Webby v. Dever" | No such case found. A search result (not a source) says Roburn Webby of Brockton was lead plaintiff in the 1978 suit that became McDuffy; no case of that name was verified |
| Any ruling on a city failing to meet net school spending, or on Proposition 2 1/2 and school budgets | Two searches and the DESE litigation reports. Leads only, not opened: School Committee of Boston v. City of Boston, 383 Mass. 693; Superintendent of Schools of Leominster v. Mayor of Leominster, 386 Mass. 114 |
| Ruling on charter funding after Doe | DESE litigation page (reports FY 2005-2007 only), searches. FY 2007 report: the court held in 2007 that school committees lacked standing to challenge a charter grant (below) |
| Any other suit on school funding filed 2019 to December 2026 | Searches: "lawsuit Massachusetts school funding 2024 2025 2026 complaint Superior Court students segregation special education funding adequacy filed"; "lawsuit 2025 2026 charter school tuition reimbursement OR special education circuit breaker OR Chapter 70 lawsuit Superior Court town sued state school aid"; docket search for Batchelor. Found only Batchelor and Hellman. Federal grant suits against the U.S. Department of Education were not examined |

#### C: Needed from the owner

1. A decision on static.case.law: add an exception to `dl/get.py` under the standing rule, or open these by hand: https://static.case.law/mass/415/cases/0545-01.json (McDuffy; read before writing any McDuffy text), and /mass/443/cases/0428-01.json, /mass/479/cases/0375-01.json (bound text of Hancock and Doe). Also the older rulings if wanted: 376 Mass. 35, 382 Mass. 665, 445 Mass. 656.
2. Mussotte docket: Supreme Judicial Court for Suffolk County and Suffolk Superior Court, filed June 2019 (a search result, not a source, gives SJ-2019-0244).
3. Batchelor docket: Suffolk Superior Court, filed May 20, 2026 (masscourts.org).
4. Anderson 2018 and 2022 opinions, if either will be cited on the page.

#### C: Conflicts

1. Hancock: the department calls the Chief Justice's opinion the majority opinion (C7); the opinion shows three votes (C9). Follow the opinion.
2. McDuffy vote: "unanimously held" (C9, Greaney) beside Justice O'Connor's partial dissent (C9, footnote).
3. Mussotte forum: Supreme Judicial Court (C13) and Suffolk Superior Court (C11).
4. Mussotte year: the assignment said 2018; sources say June 2019.
5. Student Opportunity Act signing year: C11 says 2020; the act is 2019, chapter 132.

#### C: Case table

"Affected funding law" is the researcher's view, not a source.

| Case | Citation | Year | One-line holding | Majority or plurality | Affected funding law? | Official link |
|---|---|---|---|---|---|---|
| McDuffy v. Secretary | 415 Mass. 545 | 1993 | Enforceable duty to educate; not being met | Majority of four; one partial dissent (C21) | Yes | none reached; https://static.case.law/mass/415/cases/0545-01.json |
| Hancock v. Commissioner | 443 Mass. 428 | 2005 | No further relief; case ended | Majority on the order only; reasons are a plurality | Yes: ended court supervision | https://nces.ed.gov/edfin/pdf/lawsuits/Hancock_v_Driscoll_MA.pdf |
| Doe No. 1 v. Secretary | 479 Mass. 375 | 2018 | Charter cap survived education and equal protection claims | Unanimous panel of six | Left it unchanged | https://www.mass.gov/files/documents/2018/04/24/12275.pdf |
| Anderson v. Attorney General | SJC-12422 | 2018 | 2018 surtax initiative improperly certified (secondary) | Majority, with concurrence and dissent | Yes: kept it off the ballot; the Legislature's own amendment followed | none reached |
| Anderson v. Attorney General | SJC-13257 | 2022 | Ballot summary was fair (secondary) | Unanimous | No | none found |
| Bloom v. School Committee of Springfield | 376 Mass. 35 | 1978 | Textbook loans to private school students unconstitutional (as described in Caplan) | not verified | Limit on spending | not opened |
| Commonwealth v. School Committee of Springfield | 382 Mass. 665 | 1981 | Funding private special education placements did not violate anti-aid (as described in Hellman) | not verified | Limit on spending | not opened |
| Caplan v. Town of Acton | 479 Mass. 69 | 2018 | Three-factor test governs grants to churches | not verified | No (not a school case) | https://www.mass.gov/doc/book-2-massachusetts-court-cases-1/download |
| Holden v. Wachusett RSD | 445 Mass. 656 | 2005 | Commissioner could refuse a regional assessment amendment (as described by DESE) | Unanimous (per DESE) | Regional assessments | not opened |
| Hellman v. DESE | No. 25-1417 (1st Cir.) | 2026 | Off-site special education rule upheld | not recorded | No | https://www.ca1.uscourts.gov/sites/ca1/files/opnfiles/25-1417P-01A.pdf |

## Part D. District data

Workbook rows written out as sentences by `dl/make_d.py`. The numbers are the Department of Elementary and Secondary Education's (DESE); the labels are its column names, shortened. `rebuild.py` recomputes the formula from the statute and matches.

### D1. FY 2027 complete formula spreadsheet: foundation budgets (July 2026)

- Type: agency document (primary), DESE
- URL: https://www.doe.mass.edu/finance/chapter70/fy2027/chapter-2027.xlsm
- Accessed: 2026-12-28
- File: d-found27.txt

**Fact:** Brockton foundation enrollment FY27

> Brockton foundation enrollment FY27: preschool 536; half-day kindergarten 0; full-day kindergarten 1,233; elementary 6,654; middle 3,692; high school 4,227; vocational 500; assumed in-district special education 657; assumed tuitioned-out special education 158; English learners PK-5 2,745; English learners 6-8 1,065; English learners high school 1,358; low-income 12,509; total foundation enrollment 16,574; wage adjustment factor 1.000; low-income percentage 77.51; low-income group 11.

**Fact:** Brockton foundation budget FY27

> Brockton foundation budget FY27: administration 12,864,310.11; instructional leadership 22,893,367.41; classroom and specialist teachers 159,862,007.51; other teaching services 21,383,274.50; professional development 6,986,520.60; instructional materials 12,970,527.13; guidance and psychological 11,130,842.48; pupil services 21,180,375.28; operations and maintenance 23,420,250.94; employee benefits and fixed charges 54,037,524.10; special education tuition 6,206,379.04; total foundation budget 352,935,379.10.

**Fact:** Boston foundation enrollment FY27

> Boston foundation enrollment FY27: preschool 3,011; half-day kindergarten 0; full-day kindergarten 3,977; elementary 20,230; middle 12,119; high school 16,300; vocational 1,843; assumed in-district special education 2,197; assumed tuitioned-out special education 526; English learners PK-5 9,563; English learners 6-8 2,658; English learners high school 4,084; low-income 40,930; total foundation enrollment 55,975; wage adjustment factor 1.086; low-income percentage 74.23; low-income group 11.

**Fact:** Boston foundation budget FY27

> Boston foundation budget FY27: administration 46,708,901.83; instructional leadership 82,781,487.68; classroom and specialist teachers 578,846,759.52; other teaching services 77,037,754.46; professional development 25,141,173.73; instructional materials 44,372,193.54; guidance and psychological 40,391,764.97; pupil services 76,886,252.77; operations and maintenance 85,540,356.85; employee benefits and fixed charges 180,211,787.83; special education tuition 20,661,742.88; total foundation budget 1,258,580,176.06.

**Fact:** Wellesley foundation enrollment FY27

> Wellesley foundation enrollment FY27: preschool 28; half-day kindergarten 0; full-day kindergarten 260; elementary 1,457; middle 929; high school 1,255; vocational 0; assumed in-district special education 156; assumed tuitioned-out special education 39; English learners PK-5 81; English learners 6-8 22; English learners high school 19; low-income 355; total foundation enrollment 3,915; wage adjustment factor 1.065; low-income percentage 9.14; low-income group 2.

**Fact:** Wellesley foundation budget FY27

> Wellesley foundation budget FY27: administration 2,709,611.08; instructional leadership 3,676,798.81; classroom and specialist teachers 20,339,010.95; other teaching services 5,042,194.11; professional development 811,148.22; instructional materials 2,726,543.58; guidance and psychological 1,970,828.54; pupil services 1,646,942.94; operations and maintenance 5,321,273.03; employee benefits and fixed charges 9,125,116.01; special education tuition 1,531,954.32; total foundation budget 54,901,421.59.

**Fact:** Abington foundation enrollment FY27

> Abington foundation enrollment FY27: preschool 21; half-day kindergarten 0; full-day kindergarten 163; elementary 904; middle 523; high school 593; vocational 5; assumed in-district special education 87; assumed tuitioned-out special education 22; English learners PK-5 154; English learners 6-8 35; English learners high school 55; low-income 770; total foundation enrollment 2,199; wage adjustment factor 1.031; low-income percentage 35.80; low-income group 6.

**Fact:** Abington foundation budget FY27

> Abington foundation budget FY27: administration 1,546,171.88; instructional leadership 2,282,460.65; classroom and specialist teachers 13,596,636.62; other teaching services 2,819,804.58; professional development 566,911.57; instructional materials 1,543,804.93; guidance and psychological 1,182,757.19; pupil services 1,346,592.24; operations and maintenance 2,960,449.28; employee benefits and fixed charges 5,637,955.96; special education tuition 864,179.36; total foundation budget 34,347,724.26.

**Fact:** Mohawk Trail foundation enrollment FY27

> Mohawk Trail foundation enrollment FY27: preschool 71; half-day kindergarten 0; full-day kindergarten 42; elementary 263; middle 223; high school 171; vocational 0; assumed in-district special education 28; assumed tuitioned-out special education 7; English learners PK-5 1; English learners 6-8 3; English learners high school 0; low-income 356; total foundation enrollment 735; wage adjustment factor 1.000; low-income percentage 48.01; low-income group 9.

**Fact:** Mohawk Trail foundation budget FY27

> Mohawk Trail foundation budget FY27: administration 503,170.03; instructional leadership 803,025.06; classroom and specialist teachers 5,000,684.15; other teaching services 883,497.25; professional development 216,707.55; instructional materials 497,743.54; guidance and psychological 407,185.94; pupil services 590,820.72; operations and maintenance 926,447.42; employee benefits and fixed charges 2,004,783.75; special education tuition 274,966.16; total foundation budget 12,109,031.57.

**Fact:** Hoosac Valley foundation enrollment FY27

> Hoosac Valley foundation enrollment FY27: preschool 69; half-day kindergarten 0; full-day kindergarten 73; elementary 430; middle 298; high school 285; vocational 0; assumed in-district special education 43; assumed tuitioned-out special education 11; English learners PK-5 6; English learners 6-8 3; English learners high school 4; low-income 638; total foundation enrollment 1,121; wage adjustment factor 1.000; low-income percentage 61.97; low-income group 10.

**Fact:** Hoosac Valley foundation budget FY27

> Hoosac Valley foundation budget FY27: administration 786,341.52; instructional leadership 1,300,335.35; classroom and specialist teachers 8,409,481.48; other teaching services 1,354,487.62; professional development 365,733.61; instructional materials 774,155.41; guidance and psychological 651,464.49; pupil services 1,060,147.27; operations and maintenance 1,414,720.26; employee benefits and fixed charges 3,188,256.74; special education tuition 432,089.68; total foundation budget 19,737,213.43.

### D2. FY 2027 complete formula spreadsheet: required local contributions

- Type: agency document (primary), DESE
- URL: https://www.doe.mass.edu/finance/chapter70/fy2027/chapter-2027.xlsm
- Accessed: 2026-12-28
- File: d-local27.txt

**Fact:** Statewide

> Statewide: uniform property percentage 0.330978 percent; uniform income percentage 1.589878 percent.

**Fact:** Brockton (city or town) FY27

> Brockton (city or town) FY27: combined effort yield percent of foundation 23.6; 2024 equalized valuation 13,372,827,900; local effort from property 44,261,180; 2023 income 2,866,626,000; local effort from income 45,575,868; combined effort yield 89,837,048; FY27 foundation budget, all districts 379,913,843; maximum local contribution 313,428,921; target local contribution 89,837,048; target local share percent 23.65; FY26 required local contribution 67,105,015; municipal revenue growth factor 0.0312; preliminary contribution 69,198,691; preliminary contribution percent 18.21; shortfall from target in points 5.44; increment rate 0.01; increment toward target 671,050; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 69,869,741; required contribution percent of foundation 18.39.

**Fact:** Boston (city or town) FY27

> Boston (city or town) FY27: combined effort yield percent of foundation 118.7; 2024 equalized valuation 239,989,139,200; local effort from property 794,312,359; 2023 income 43,968,185,000; local effort from income 699,040,686; combined effort yield 1,493,353,044; FY27 foundation budget, all districts 1,258,580,176; maximum local contribution 1,038,328,645; target local contribution 1,038,328,645; target local share percent 82.50; FY26 required local contribution 1,007,222,540; municipal revenue growth factor 0.0583; preliminary contribution 1,065,943,614; preliminary contribution percent 84.69; shortfall from target in points 0.00; increment rate 0.00; increment toward target 0; excess effort 27,614,969; 175 percent rule increment 0; FY27 required local contribution 1,038,328,645; required contribution percent of foundation 82.50.

**Fact:** Wellesley (city or town) FY27

> Wellesley (city or town) FY27: combined effort yield percent of foundation 300.5; 2024 equalized valuation 18,013,343,600; local effort from property 59,620,287; 2023 income 6,636,726,000; local effort from income 105,515,875; combined effort yield 165,136,162; FY27 foundation budget, all districts 54,947,674; maximum local contribution 45,331,831; target local contribution 45,331,831; target local share percent 82.50; FY26 required local contribution 44,079,016; municipal revenue growth factor 0.0396; preliminary contribution 45,824,545; preliminary contribution percent 83.40; shortfall from target in points 0.00; increment rate 0.00; increment toward target 0; excess effort 492,714; 175 percent rule increment 0; FY27 required local contribution 45,331,831; required contribution percent of foundation 82.50.

**Fact:** Abington (city or town) FY27

> Abington (city or town) FY27: combined effort yield percent of foundation 64.2; 2024 equalized valuation 3,278,516,900; local effort from property 10,851,185; 2023 income 788,241,000; local effort from income 12,532,074; combined effort yield 23,383,258; FY27 foundation budget, all districts 36,401,115; maximum local contribution 30,030,920; target local contribution 23,383,258; target local share percent 64.24; FY26 required local contribution 20,067,162; municipal revenue growth factor 0.0414; preliminary contribution 20,897,943; preliminary contribution percent 57.41; shortfall from target in points 6.83; increment rate 0.01; increment toward target 200,672; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 21,098,615; required contribution percent of foundation 57.96.

**Fact:** Adams (city or town) FY27

> Adams (city or town) FY27: combined effort yield percent of foundation 35.9; 2024 equalized valuation 787,768,000; local effort from property 2,607,342; 2023 income 232,991,000; local effort from income 3,704,274; combined effort yield 6,311,616; FY27 foundation budget, all districts 17,589,051; maximum local contribution 14,510,967; target local contribution 6,311,616; target local share percent 35.88; FY26 required local contribution 5,220,463; municipal revenue growth factor 0.0456; preliminary contribution 5,458,516; preliminary contribution percent 31.03; shortfall from target in points 4.85; increment rate 0.01; increment toward target 52,205; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 5,510,721; required contribution percent of foundation 31.33.

**Fact:** Cheshire (city or town) FY27

> Cheshire (city or town) FY27: combined effort yield percent of foundation 53.2; 2024 equalized valuation 447,945,500; local effort from property 1,482,603; 2023 income 124,084,000; local effort from income 1,972,785; combined effort yield 3,455,388; FY27 foundation budget, all districts 6,494,519; maximum local contribution 5,357,978; target local contribution 3,455,388; target local share percent 53.20; FY26 required local contribution 3,000,872; municipal revenue growth factor 0.0373; preliminary contribution 3,112,805; preliminary contribution percent 47.93; shortfall from target in points 5.27; increment rate 0.01; increment toward target 30,009; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 3,142,814; required contribution percent of foundation 48.39.

**Fact:** Ashfield (city or town) FY27

> Ashfield (city or town) FY27: combined effort yield percent of foundation 92.3; 2024 equalized valuation 400,637,000; local effort from property 1,326,022; 2023 income 61,341,000; local effort from income 975,247; combined effort yield 2,301,269; FY27 foundation budget, all districts 2,492,187; maximum local contribution 2,056,054; target local contribution 2,056,054; target local share percent 82.50; FY26 required local contribution 1,826,488; municipal revenue growth factor 0.0589; preliminary contribution 1,934,068; preliminary contribution percent 77.61; shortfall from target in points 4.89; increment rate 0.01; increment toward target 18,265; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 1,952,333; required contribution percent of foundation 78.34.

**Fact:** Buckland (city or town) FY27

> Buckland (city or town) FY27: combined effort yield percent of foundation 59.5; 2024 equalized valuation 301,585,500; local effort from property 998,183; 2023 income 51,044,553; local effort from income 811,546; combined effort yield 1,809,729; FY27 foundation budget, all districts 3,040,978; maximum local contribution 2,508,807; target local contribution 1,809,729; target local share percent 59.51; FY26 required local contribution 1,655,138; municipal revenue growth factor 0.0457; preliminary contribution 1,730,778; preliminary contribution percent 56.92; shortfall from target in points 2.59; increment rate 0.01; increment toward target 16,551; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 1,747,329; required contribution percent of foundation 57.46.

**Fact:** Charlemont (city or town) FY27

> Charlemont (city or town) FY27: combined effort yield percent of foundation 69.6; 2024 equalized valuation 193,884,300; local effort from property 641,715; 2023 income 46,162,000; local effort from income 733,920; combined effort yield 1,375,635; FY27 foundation budget, all districts 1,975,956; maximum local contribution 1,630,164; target local contribution 1,375,635; target local share percent 69.62; FY26 required local contribution 1,110,753; municipal revenue growth factor 0.0535; preliminary contribution 1,170,178; preliminary contribution percent 59.22; shortfall from target in points 10.40; increment rate 0.02; increment toward target 22,215; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 1,192,393; required contribution percent of foundation 60.35.

**Fact:** Colrain (city or town) FY27

> Colrain (city or town) FY27: combined effort yield percent of foundation 53.5; 2024 equalized valuation 226,340,100; local effort from property 749,137; 2023 income 58,102,000; local effort from income 923,751; combined effort yield 1,672,888; FY27 foundation budget, all districts 3,126,531; maximum local contribution 2,579,388; target local contribution 1,672,888; target local share percent 53.51; FY26 required local contribution 1,534,423; municipal revenue growth factor 0.0385; preliminary contribution 1,593,498; preliminary contribution percent 50.97; shortfall from target in points 2.54; increment rate 0.01; increment toward target 15,344; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 1,608,842; required contribution percent of foundation 51.46.

**Fact:** Hawley (city or town) FY27

> Hawley (city or town) FY27: combined effort yield percent of foundation 78.2; 2024 equalized valuation 65,414,600; local effort from property 216,508; 2023 income 8,096,000; local effort from income 128,717; combined effort yield 345,225; FY27 foundation budget, all districts 441,413; maximum local contribution 364,166; target local contribution 345,225; target local share percent 78.21; FY26 required local contribution 293,350; municipal revenue growth factor 0.0366; preliminary contribution 304,087; preliminary contribution percent 68.89; shortfall from target in points 9.32; increment rate 0.02; increment toward target 5,867; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 309,954; required contribution percent of foundation 70.22.

**Fact:** Heath (city or town) FY27

> Heath (city or town) FY27: combined effort yield percent of foundation 37.6; 2024 equalized valuation 125,842,500; local effort from property 416,512; 2023 income 11,093,000; local effort from income 176,365; combined effort yield 592,877; FY27 foundation budget, all districts 1,576,890; maximum local contribution 1,300,934; target local contribution 592,877; target local share percent 37.60; FY26 required local contribution 534,178; municipal revenue growth factor 0.0360; preliminary contribution 553,408; preliminary contribution percent 35.09; shortfall from target in points 2.51; increment rate 0.01; increment toward target 5,342; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 558,750; required contribution percent of foundation 35.43.

**Fact:** Plainfield (city or town) FY27

> Plainfield (city or town) FY27: combined effort yield percent of foundation 60.8; 2024 equalized valuation 126,683,300; local effort from property 419,294; 2023 income 19,678,000; local effort from income 312,856; combined effort yield 732,151; FY27 foundation budget, all districts 1,204,454; maximum local contribution 993,675; target local contribution 732,151; target local share percent 60.79; FY26 required local contribution 705,196; municipal revenue growth factor 0.0790; preliminary contribution 760,906; preliminary contribution percent 63.17; shortfall from target in points 0.00; increment rate 0.00; increment toward target 0; excess effort 28,755; 175 percent rule increment 0; FY27 required local contribution 732,151; required contribution percent of foundation 60.79.

**Fact:** Shelburne (city or town) FY27

> Shelburne (city or town) FY27: combined effort yield percent of foundation 82.7; 2024 equalized valuation 355,710,200; local effort from property 1,177,324; 2023 income 52,991,526; local effort from income 842,501; combined effort yield 2,019,825; FY27 foundation budget, all districts 2,443,326; maximum local contribution 2,015,744; target local contribution 2,015,744; target local share percent 82.50; FY26 required local contribution 1,885,293; municipal revenue growth factor 0.0335; preliminary contribution 1,948,450; preliminary contribution percent 79.75; shortfall from target in points 2.75; increment rate 0.01; increment toward target 18,853; excess effort 0; 175 percent rule increment 0; FY27 required local contribution 1,967,303; required contribution percent of foundation 80.52.

### D3. FY 2027 complete formula spreadsheet: aid, state totals and parameters

- Type: agency document (primary), DESE
- URL: https://www.doe.mass.edu/finance/chapter70/fy2027/chapter-2027.xlsm
- Accessed: 2026-12-28
- File: d-aid27.txt

**Fact:** Brockton aid

> Brockton aid: chapter 70 aid FY26 282,074,317; foundation budget FY27 352,935,379; required contribution FY27 64,908,147; foundation aid 288,027,232; foundation aid increase 5,952,915; foundation enrollment FY27 16,574; minimum aid at $160 per pupil 2,651,840; added aid to reach minimum 0; chapter 70 aid FY27 288,027,232; aid percent of foundation 81.61; required net school spending FY27 352,935,379; change in aid 5,952,915.

**Fact:** Boston aid

> Boston aid: chapter 70 aid FY26 245,309,561; foundation budget FY27 1,258,580,176; required contribution FY27 1,038,328,645; foundation aid 220,251,531; foundation aid increase 0; foundation enrollment FY27 55,975; minimum aid at $160 per pupil 8,956,000; added aid to reach minimum 8,956,000; chapter 70 aid FY27 254,265,561; aid percent of foundation 20.20; required net school spending FY27 1,292,594,206; change in aid 8,956,000.

**Fact:** Wellesley aid

> Wellesley aid: chapter 70 aid FY26 10,942,336; foundation budget FY27 54,901,422; required contribution FY27 45,293,673; foundation aid 9,607,749; foundation aid increase 0; foundation enrollment FY27 3,915; minimum aid at $160 per pupil 626,400; added aid to reach minimum 626,400; chapter 70 aid FY27 11,568,736; aid percent of foundation 21.07; required net school spending FY27 56,862,409; change in aid 626,400.

**Fact:** Abington aid

> Abington aid: chapter 70 aid FY26 14,812,278; foundation budget FY27 34,347,724; required contribution FY27 19,908,440; foundation aid 14,439,284; foundation aid increase 0; foundation enrollment FY27 2,199; minimum aid at $160 per pupil 351,840; added aid to reach minimum 351,840; chapter 70 aid FY27 15,164,118; aid percent of foundation 44.15; required net school spending FY27 35,072,558; change in aid 351,840.

**Fact:** Mohawk Trail aid

> Mohawk Trail aid: chapter 70 aid FY26 6,372,134; foundation budget FY27 12,109,032; required contribution FY27 7,588,302; foundation aid 4,520,730; foundation aid increase 0; foundation enrollment FY27 735; minimum aid at $160 per pupil 117,600; added aid to reach minimum 117,600; chapter 70 aid FY27 6,489,734; aid percent of foundation 53.59; required net school spending FY27 14,078,036; change in aid 117,600.

**Fact:** Hoosac Valley aid

> Hoosac Valley aid: chapter 70 aid FY26 12,259,184; foundation budget FY27 19,737,213; required contribution FY27 7,102,142; foundation aid 12,635,071; foundation aid increase 375,887; foundation enrollment FY27 1,121; minimum aid at $160 per pupil 179,360; added aid to reach minimum 0; chapter 70 aid FY27 12,635,071; aid percent of foundation 64.02; required net school spending FY27 19,737,213; change in aid 375,887.

**Fact:** State Enrollment

> State Enrollment: FY26 905,307; FY27 890,681.

**Fact:** State Foundation budget

> State Foundation budget: FY26 15,314,834,159; FY27 15,831,160,082.

**Fact:** State Required district contribution

> State Required district contribution: FY26 8,377,180,548; FY27 8,736,702,268.

**Fact:** State Chapter 70 aid

> State Chapter 70 aid: FY26 7,361,864,552; FY27 7,658,399,506.

**Fact:** State Required net school spending (NSS)

> State Required net school spending (NSS): FY26 15,739,045,100; FY27 16,395,101,774.

**Fact:** State Target aid share

> State Target aid share: FY26 0.4100; FY27 0.4100.

**Fact:** State C70 % of foundation

> State C70 % of foundation: FY26 0.4807; FY27 0.4838.

**Fact:** State Required NSS % of foundation

> State Required NSS % of foundation: FY26 1.0277; FY27 1.0356.

**Fact:** Parameters

> Parameters: FY26 C70 including Devens 7,361,864,552.

**Fact:** Parameters

> Parameters: FY27 foundation aid increase 197,154,283.

**Fact:** Parameters

> Parameters: Minimum per pupil aid increase 99,594,350.

**Fact:** Parameters

> Parameters: Min aid adjustment increase 24,925.

**Fact:** Parameters

> Parameters: Non-op reduction 238,604.

**Fact:** Parameters

> Parameters: FY27 Chapter 70 7,658,090,948.

**Fact:** Parameters

> Parameters: Devens 308,558.

**Fact:** Parameters

> Parameters: Change in C70 Appropriation 296,534,954.

**Fact:** Parameters

> Parameters: Percent Change 0.0403.

**Fact:** Parameters

> Parameters: N of Foundation Aid Districts 62.

**Fact:** Parameters

> Parameters: N of Operating Districts with an Aid Increase 319.

**Fact:** Parameters

> Parameters: Total C70 Including Devens 7,658,399,506.

### D4. FY 2027 complete formula spreadsheet: regional district members

- Type: agency document (primary), DESE
- URL: https://www.doe.mass.edu/finance/chapter70/fy2027/chapter-2027.xlsm
- Accessed: 2026-12-28
- File: d-regional27.txt

**Fact:** Hoosac Valley, member Adams

> Hoosac Valley, member Adams: foundation enrollment 815.3; foundation budget 14,354,337; required contribution 4,497,272.

**Fact:** Hoosac Valley, member Cheshire

> Hoosac Valley, member Cheshire: foundation enrollment 305.7; foundation budget 5,382,876; required contribution 2,604,870.

**Fact:** Hawlemont, member Charlemont

> Hawlemont, member Charlemont: foundation enrollment 69.4; foundation budget 1,153,047; required contribution 695,808.

**Fact:** Hawlemont, member Hawley

> Hawlemont, member Hawley: foundation enrollment 9.6; foundation budget 160,145; required contribution 112,452.

**Fact:** Mohawk Trail, member Ashfield

> Mohawk Trail, member Ashfield: foundation enrollment 131.7; foundation budget 2,170,190; required contribution 1,700,087.

**Fact:** Mohawk Trail, member Buckland

> Mohawk Trail, member Buckland: foundation enrollment 150.8; foundation budget 2,484,710; required contribution 1,427,701.

**Fact:** Mohawk Trail, member Charlemont

> Mohawk Trail, member Charlemont: foundation enrollment 31.5; foundation budget 518,958; required contribution 313,166.

**Fact:** Mohawk Trail, member Colrain

> Mohawk Trail, member Colrain: foundation enrollment 148.9; foundation budget 2,453,258; required contribution 1,262,391.

**Fact:** Mohawk Trail, member Hawley

> Mohawk Trail, member Hawley: foundation enrollment 10.5; foundation budget 172,986; required contribution 121,468.

**Fact:** Mohawk Trail, member Heath

> Mohawk Trail, member Heath: foundation enrollment 68.7; foundation budget 1,132,273; required contribution 397,370.

**Fact:** Mohawk Trail, member Plainfield

> Mohawk Trail, member Plainfield: foundation enrollment 60.1; foundation budget 990,739; required contribution 602,159.

**Fact:** Mohawk Trail, member Shelburne

> Mohawk Trail, member Shelburne: foundation enrollment 132.7; foundation budget 2,185,916; required contribution 1,760,043.

**Fact:** Franklin County, member Buckland

> Franklin County, member Buckland: foundation enrollment 23.0; foundation budget 538,221; required contribution 309,259.

**Fact:** Franklin County, member Colrain

> Franklin County, member Colrain: foundation enrollment 28.0; foundation budget 655,225; required contribution 337,164.

**Fact:** Franklin County, member Heath

> Franklin County, member Heath: foundation enrollment 19.0; foundation budget 444,617; required contribution 156,038.

**Fact:** Franklin County, member Shelburne

> Franklin County, member Shelburne: foundation enrollment 11.0; foundation budget 257,410; required contribution 207,260.

**Fact:** Northern Berkshire, member Adams

> Northern Berkshire, member Adams: foundation enrollment 136.0; foundation budget 3,216,667; required contribution 1,007,795.

**Fact:** Northern Berkshire, member Cheshire

> Northern Berkshire, member Cheshire: foundation enrollment 47.0; foundation budget 1,111,642; required contribution 537,944.

**Fact:** Southeastern, member Brockton

> Southeastern, member Brockton: foundation enrollment 1,136.7; foundation budget 26,974,711; required contribution 4,960,953.

**Fact:** South Shore, member Abington

> South Shore, member Abington: foundation enrollment 94.0; foundation budget 2,053,391; required contribution 1,190,175.

**Fact:** Norfolk County, member Wellesley

> Norfolk County, member Wellesley: foundation enrollment 2.0; foundation budget 46,253; required contribution 38,158.

### D5. Chapter 70 District Profile workbook: net school spending

- Type: agency document (primary), DESE
- URL: https://www.doe.mass.edu/finance/chapter70/profile.xlsx
- Accessed: 2026-12-28
- File: d-spending.txt

**Fact:** Brockton net school spending

> Brockton net school spending: FY24 required 295,646,848, actual 289,073,973; FY25 required 321,491,912, actual 307,566,022; FY26 required 358,646,736, budgeted 351,050,738.

**Fact:** Boston net school spending

> Boston net school spending: FY24 required 1,111,185,851, actual 1,515,403,720; FY25 required 1,182,075,543, actual 1,629,284,358; FY26 required 1,252,532,101, budgeted 1,669,053,924.

**Fact:** Wellesley net school spending

> Wellesley net school spending: FY24 required 53,340,471, actual 108,971,307; FY25 required 54,537,874, actual 109,802,848; FY26 required 55,002,556, budgeted 116,193,655.

**Fact:** Abington net school spending

> Abington net school spending: FY24 required 31,287,579, actual 35,096,907; FY25 required 32,236,385, actual 36,623,077; FY26 required 33,612,890, budgeted 38,802,069.

**Fact:** Mohawk Trail net school spending

> Mohawk Trail net school spending: FY24 required 13,085,807, actual 18,256,655; FY25 required 13,524,402, actual 19,273,813; FY26 required 13,760,775, budgeted 19,537,920.

**Fact:** Hoosac Valley net school spending

> Hoosac Valley net school spending: FY24 required 17,400,552, actual 19,374,215; FY25 required 18,240,973, actual 20,351,060; FY26 required 19,020,586, budgeted 21,285,380.

### D6. Chapter 70 District Profile workbook: aid history

- Type: agency document (primary), DESE
- URL: https://www.doe.mass.edu/finance/chapter70/profile.xlsx
- Accessed: 2026-12-28
- File: d-history.txt

**Fact:** State FY1993

> State FY1993: foundation enrollment 809,496; foundation budget 4,514,508,999; required local contribution 2,998,407,122; chapter 70 aid 1,288,777,773.

**Fact:** State FY1994

> State FY1994: foundation enrollment 820,455; foundation budget 4,571,643,823; required local contribution 2,993,487,998; chapter 70 aid 1,432,831,982.

**Fact:** State FY2000

> State FY2000: foundation enrollment 936,372; foundation budget 6,053,537,060; required local contribution 3,660,622,941; chapter 70 aid 2,803,332,954.

**Fact:** State FY2007

> State FY2007: foundation enrollment 951,287; foundation budget 8,014,672,861; required local contribution 4,876,428,772; chapter 70 aid 3,505,192,039.

**Fact:** State FY2019

> State FY2019: foundation enrollment 941,411; foundation budget 10,777,588,551; required local contribution 6,246,842,886; chapter 70 aid 4,906,614,766.

**Fact:** State FY2020

> State FY2020: foundation enrollment 939,683; foundation budget 11,359,048,512; required local contribution 6,513,607,368; chapter 70 aid 5,175,694,094.

**Fact:** State FY2021

> State FY2021: foundation enrollment 938,085; foundation budget 11,626,531,095; required local contribution 6,705,321,561; chapter 70 aid 5,283,343,073.

**Fact:** State FY2022

> State FY2022: foundation enrollment 907,506; foundation budget 11,926,225,792; required local contribution 6,827,673,657; chapter 70 aid 5,502,959,667.

**Fact:** State FY2023

> State FY2023: foundation enrollment 903,751; foundation budget 12,890,335,881; required local contribution 7,166,744,291; chapter 70 aid 5,997,901,329.

**Fact:** State FY2024

> State FY2024: foundation enrollment 905,106; foundation budget 13,963,389,872; required local contribution 7,566,302,116; chapter 70 aid 6,592,314,528.

**Fact:** State FY2025

> State FY2025: foundation enrollment 905,572; foundation budget 14,535,103,400; required local contribution 7,972,055,321; chapter 70 aid 6,901,610,127.

**Fact:** State FY2026

> State FY2026: foundation enrollment 905,307; foundation budget 15,314,834,159; required local contribution 8,377,180,548; chapter 70 aid 7,361,555,994.

**Fact:** Brockton FY1993

> Brockton FY1993: foundation enrollment 13,641; foundation budget 78,835,005; required local contribution 19,187,320; chapter 70 aid 36,607,534.

**Fact:** Brockton FY1994

> Brockton FY1994: foundation enrollment 13,288; foundation budget 77,625,297; required local contribution 18,363,952; chapter 70 aid 41,027,599.

**Fact:** Brockton FY2000

> Brockton FY2000: foundation enrollment 16,390; foundation budget 113,989,422; required local contribution 23,430,011; chapter 70 aid 92,108,653.

**Fact:** Brockton FY2007

> Brockton FY2007: foundation enrollment 16,029; foundation budget 148,050,711; required local contribution 30,752,545; chapter 70 aid 117,298,166.

**Fact:** Brockton FY2019

> Brockton FY2019: foundation enrollment 17,828; foundation budget 219,005,794; required local contribution 43,627,822; chapter 70 aid 178,296,402.

**Fact:** Brockton FY2020

> Brockton FY2020: foundation enrollment 17,723; foundation budget 232,535,452; required local contribution 46,034,943; chapter 70 aid 186,500,509.

**Fact:** Brockton FY2021

> Brockton FY2021: foundation enrollment 17,491; foundation budget 237,304,379; required local contribution 48,074,759; chapter 70 aid 189,236,745.

**Fact:** Brockton FY2022

> Brockton FY2022: foundation enrollment 17,092; foundation budget 261,944,927; required local contribution 49,559,396; chapter 70 aid 212,385,531.

**Fact:** Brockton FY2023

> Brockton FY2023: foundation enrollment 16,975; foundation budget 276,250,953; required local contribution 52,190,600; chapter 70 aid 224,060,353.

**Fact:** Brockton FY2024

> Brockton FY2024: foundation enrollment 16,619; foundation budget 295,646,848; required local contribution 54,579,267; chapter 70 aid 241,067,581.

**Fact:** Brockton FY2025

> Brockton FY2025: foundation enrollment 16,775; foundation budget 314,919,037; required local contribution 58,428,285; chapter 70 aid 256,490,752.

**Fact:** Brockton FY2026

> Brockton FY2026: foundation enrollment 17,203; foundation budget 344,720,845; required local contribution 62,646,528; chapter 70 aid 282,074,317.

**Fact:** Abington FY1993

> Abington FY1993: foundation enrollment 2,108; foundation budget 10,515,173; required local contribution 5,922,855; chapter 70 aid 3,498,619.

**Fact:** Abington FY1994

> Abington FY1994: foundation enrollment 2,174; foundation budget 11,060,540; required local contribution 5,833,271; chapter 70 aid 3,851,079.

**Fact:** Abington FY2000

> Abington FY2000: foundation enrollment 2,211; foundation budget 12,483,902; required local contribution 7,750,879; chapter 70 aid 5,753,672.

**Fact:** Abington FY2007

> Abington FY2007: foundation enrollment 2,312; foundation budget 17,243,088; required local contribution 10,835,090; chapter 70 aid 7,152,781.

**Fact:** Abington FY2019

> Abington FY2019: foundation enrollment 2,024; foundation budget 21,515,960; required local contribution 13,701,008; chapter 70 aid 7,816,931.

**Fact:** Abington FY2020

> Abington FY2020: foundation enrollment 2,105; foundation budget 23,388,477; required local contribution 14,463,601; chapter 70 aid 8,933,994.

**Fact:** Abington FY2021

> Abington FY2021: foundation enrollment 2,197; foundation budget 25,332,547; required local contribution 15,287,069; chapter 70 aid 10,045,478.

**Fact:** Abington FY2022

> Abington FY2022: foundation enrollment 2,193; foundation budget 26,529,796; required local contribution 15,771,170; chapter 70 aid 10,858,340.

**Fact:** Abington FY2023

> Abington FY2023: foundation enrollment 2,238; foundation budget 29,563,171; required local contribution 16,599,047; chapter 70 aid 12,964,124.

**Fact:** Abington FY2024

> Abington FY2024: foundation enrollment 2,206; foundation budget 31,287,579; required local contribution 17,104,459; chapter 70 aid 14,183,120.

**Fact:** Abington FY2025

> Abington FY2025: foundation enrollment 2,202; foundation budget 32,236,385; required local contribution 17,754,107; chapter 70 aid 14,482,278.

**Fact:** Abington FY2026

> Abington FY2026: foundation enrollment 2,200; foundation budget 33,501,031; required local contribution 18,800,612; chapter 70 aid 14,812,278.

### D7. Chapter 70 Trends workbook: aid by type

- Type: agency document (primary), DESE
- URL: https://www.doe.mass.edu/finance/chapter70/keyfactors.xlsx
- Accessed: 2026-12-28
- File: d-aidtype.txt

**Fact:** State FY2019 aid by type

> State FY2019 aid by type: foundation aid increase 147,686,900; minimum aid increase 12,627,464; minimum aid adjustment 0; chapter 70 aid 4,906,614,766.

**Fact:** State FY2020 aid by type

> State FY2020 aid by type: foundation aid increase 256,012,384; minimum aid increase 11,538,684; minimum aid adjustment 0; chapter 70 aid 5,175,694,094.

**Fact:** State FY2021 aid by type

> State FY2021 aid by type: foundation aid increase 106,795,442; minimum aid increase 0; minimum aid adjustment 0; chapter 70 aid 5,283,343,073.

**Fact:** State FY2022 aid by type

> State FY2022 aid by type: foundation aid increase 199,286,644; minimum aid increase 16,714,836; minimum aid adjustment 3,553,119; chapter 70 aid 5,502,959,667.

**Fact:** State FY2023 aid by type

> State FY2023 aid by type: foundation aid increase 475,998,886; minimum aid increase 18,924,166; minimum aid adjustment 57,584; chapter 70 aid 5,997,901,329.

**Fact:** State FY2024 aid by type

> State FY2024 aid by type: foundation aid increase 578,140,836; minimum aid increase 15,647,010; minimum aid adjustment 248,400; chapter 70 aid 6,592,314,528.

**Fact:** State FY2025 aid by type

> State FY2025 aid by type: foundation aid increase 258,239,391; minimum aid increase 50,672,684; minimum aid adjustment 0; chapter 70 aid 6,901,610,127.

**Fact:** State FY2026 aid by type

> State FY2026 aid by type: foundation aid increase 383,329,581; minimum aid increase 76,715,317; minimum aid adjustment 0; chapter 70 aid 7,361,555,994.

### D8. Statewide counts (calculated by the Atlas from D1 to D5)

- Type: calculation, `research/massachusetts/dl/make_d.py`

- Operating districts: 319. Foundation aid above FY26 aid: 62. Of those, 19 rise by less than $160 a student on foundation aid alone and are topped up.
- Operating districts whose foundation aid is at or below FY26 aid, so the whole increase is minimum aid: 257; 576,528 of 890,143 students.
- Cities and towns with a foundation budget: 350. Preliminary contribution above target (cut to target): 87. 1 percent added: 152. 2 percent added: 60.
- Cities and towns with a target at the 82.5 percent cap: 193. Combined effort yield at or above 175 percent of foundation: 51; the 175 percent rule raised the requirement in 13.
- FY25 net school spending, 304 operating districts with a reported figure: median 130.0 percent of the requirement; below 100 percent in 17; 120 percent or more in 187.
- Required net school spending statewide FY27: 16,395,101,774.

## Part Z. Added 2026-12-30 (open questions)

### Z1. WBUR, Question 5 loses

- Type: news; secondary
- Date: November 5, 2026
- URL: https://www.wbur.org/news/2026/11/05/massachusetts-question-5-tax-rebates (accessed 2026-12-30)
- File: z-wbur-q5.txt

**Fact:** Voters rejected Question 5.

> with 52% of voters rejecting the initiative

### Z2. Lawyers for Civil Rights, statement on the state's motion

- Type: party statement; secondary
- Date: November 2026
- URL: https://lawyersforcivilrights.org/our-impact/education/statement-on-states-motion-to-dismiss-education-lawsuit/ (accessed 2026-12-30)
- File: z-lcr-motion.txt

**Fact:** The state moved to dismiss part of the case.

> the Commonwealth’s motion seeks dismissal of Plaintiffs’ claims under the Massachusetts Constitution’s equal protection clause
