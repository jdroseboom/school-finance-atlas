# Alabama source packet

Built 2026-12-27 by the main session (part S) and three `source-researcher` runs (parts A, B, C).

## Retrieval notes

- The Legislature's site shows Code and constitution text only through a script service, which refused an automated request (403). Part S was read in the owner's own browser, with permission. Section 16-13-31.1 and constitution section 259 did not load.
- static.case.law disallows all agents in robots.txt. It was used for opinions under the owner's standing rule in `CLAUDE.md`.
- Not used: www.rsa-al.gov, law.justia.com, www.courtlistener.com, al.com and alabamareflector.com (refused); arc-sos.state.al.us and encyclopediaofalabama.org (robots.txt); lsa.alabama.gov, budget.alabama.gov and dcm.alabama.gov (no secure connection).
- Workbook rows are quoted as the extraction saved them: values without number formatting. In two-year rows the first value is fiscal year (FY) 2027 and the second FY 2026.

## Cautions

1. **The law controls.** Part S is current text. "Needed from the owner" lists in parts A and B are answered by part S, except Code 40-9-21, 40-7-25.2 and 40-7-25.3 and constitution 269.04, 269.05, 269.07 and 213.
2. **Act 2026-380** is the FY 2027 Education Trust Fund act; Act 2025-270 is FY 2026. Rule 290-2-1-.01 (A1) still says FY 2026 for the divisors but prints the FY 2027 act's.
3. **RAISE floor:** the FY 2027 act holds to FY 2026 amounts (A3). Rule .06(1)(g) states only the FY 2026 version.
4. **Charter weight:** Code 16-13-364(b)(5) requires local revenue above 10 mills (S19). Both appropriations acts use the report card grade (A3, A4).
5. **Principal, assistant principal and counselor factors:** Code minimums (S11) are higher than the factors in the act, rule and workbook (A3, A1, A16).
6. **FY 2027 totals:** use the December district workbook (A16), not the May state workbook (A14).
7. **RAISE money:** $58,000,000 (trust fund) plus $133,000,000 (RAISE Fund) is $191,000,000 for FY 2027. The transfers of $375,000,000 and $399,150,000 are deposits into the fund, not yearly spending.
8. **Education Trust Fund totals** differ by what is counted (B9 table). $10.9 billion and $12.4 billion mix FY 2026 and FY 2027 money.
9. **Required 10 mills is not actual tax yield.** No source gives actual school tax revenue by district. Do not use county collections (B17) as school yields.
10. **Courts:** see "Court cautions" in `claims.md`. The 1997 judgment to use is the one modified on rehearing (C4). The 2002 opinion did not review the 1993 liability order (C7).
11. **Dates of failed section 256 amendments:** 2004 and 2012 (D3). B35 says 2002, which is wrong.
12. **The lid, Classes II and IV:** the Legislature's web page for section 217 prints "1 percent" for both. It drops the fractions (rechecked in the live page 2026-12-27). The text as ratified is 1 1/2 and 1 1/4 percent (D4), and the tax guide agrees (B10). Do not quote S2 for these two.
13. **Statements by the school boards association** (C14 to C17, C20) are secondary, from an interested party.

## Verification

`check-quotes.mjs` was run on each part and on the joined packet. `rebuild-check.py` rebuilds FY 2027 Foundation Program costs for 154 systems.

# Part S: the law itself

Read December 27, 2026 on the Legislature's Code and Constitution pages in the owner's own Chrome, with the owner's permission. The current Code shows amendments through the acts named in each history line.

### S1. Constitution of Alabama of 2022, section 256, education policy

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=256
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** Policy and no recognized right

> It is the policy of the state of Alabama to foster and promote the education of its citizens in a manner and extent consistent with its available resources, and the willingness and ability of the individual student, but nothing in this Constitution shall be construed as creating or recognizing any right to education or training at public expense, nor as limiting the authority and duty of the legislature in furthering or providing for education.

### S2. Constitution, section 217, property classes and the limit on total taxes

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=217
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** Classes

> Class I. All property of utilities used in the business of such utilities.

**Fact:** Class II

> Class II. All property not otherwise classified.

**Fact:** Class III

> Class III. All agricultural, forest and single-family owner-occupied residential property, and historic buildings and sites.

**Fact:** Class IV

> Class IV. All private passenger automobiles and motor trucks of the type commonly known as “pickups” or “pickup trucks” owned and operated by an individual for personal or private use and not for hire, rent or compensation.

**Fact:** Ratio, Class I

> Class I. 30 per centum.

**Fact:** Ratio, Class II

> Class II. 20 per centum.

**Fact:** Ratio, Class III

> Class III. 10 per centum.

**Fact:** Ratio, Class IV

> Class IV. 15 per centum.

**Fact:** Three steps to raise a rate

> provided, that the proposed increase to be made pursuant to this subsection shall have been (1) proposed by the governing body of the taxing authority after a public hearing on such proposal, (2) thereafter approved by an act of the legislature, and (3) subsequently approved by a majority vote of the qualified electors residing in the taxing authority who vote on the proposal at a special election called and held in accordance with the law governing special elections.

**Fact:** Limit does not apply to three cities

> Except as otherwise provided in this Constitution, including any amendment thereto whenever adopted with respect to taxable property located in the city of Mountain Brook, the city of Vestavia Hills, or the city of Huntsville,

**Fact:** Limit, Class I

> with respect to any item of taxable property described as Class I property shall never exceed 2 percent of the fair and reasonable market value of such taxable property in any one ad valorem tax year

**Fact:** Limit, Class II

> with respect to any item of Class II property shall never exceed 1 percent of the fair and reasonable market value of such taxable property in any one ad valorem tax year

**Fact:** Limit, Class III

> with respect to any item of Class III property shall never exceed 1 percent of the fair and reasonable market value of such taxable property in any one ad valorem tax year

**Fact:** Limit, Class IV

> with respect to any item of Class IV property shall never exceed 1 percent of the fair and reasonable market value of such taxable property in any one ad valorem tax year

**Fact:** What happens above the limit

> such amount of taxes shall be reduced by subtracting that amount of tax due that is in excess of the amount of tax otherwise permissible under the Constitution.

**Fact:** The cut is shared among taxing authorities

> the amount of tax to be subtracted with respect to each authority levying and collecting any ad valorem property tax shall be in the same proportion to the total amount of tax to be subtracted that the total number of mills on each dollar of taxable property situated in the taxing authority levied by such taxing authority bears to the total number of mills

**Fact:** Current use

> be assessed at the ratio of assessed value to the current use value of such taxable property and not the fair and reasonable market value of such property.

### S3. Constitution, section 260, state school tax and use of school taxes

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=260
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** Thirty cents on each $100 (3 mills)

> a special annual tax of thirty cents on each one hundred dollars of taxable property in this state, which the legislature shall levy, shall be applied to the support and furtherance of education

**Fact:** State limit

> to levy in any one year a greater rate of state taxation for all purposes, including schools, than sixty-five cents on each one hundred dollars' worth of taxable property

### S4. Constitution, sections 269, 269.01 and 269.02, local school taxes by vote

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=269
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** One mill by three-fifths vote

> The several counties in this state shall have power to levy and collect a special tax not exceeding ten cents on each one hundred dollars of taxable property in such counties, for the support and furtherance of education in such manner as may be authorized by the legislature; provided, that the rate of such tax, the time it is to continue, and the purpose thereof, shall have been first submitted to a vote of the qualified electors of the county, and voted for by three-fifths of those voting at such election

### S5. Constitution, section 269.01, countywide three mills

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=269.01
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** Up to 3 mills, majority vote

> The several counties in the state shall have power to levy and collect a special county tax not exceeding thirty cents on each one hundred dollars worth of taxable property in such counties in addition to that now authorized or that may hereafter be authorized for public school purposes

**Fact:** Vote

> provided, that the rate of such tax, the time it is to continue and the purpose thereof shall have been first submitted to the vote of the qualified electors of the county, and voted for by a majority of those voting at such election.

### S6. Constitution, section 269.02, district three mills

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=269.02
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** Up to 3 mills per district

> The several school districts of any county in the state shall have power to levy and collect a special district tax not exceeding thirty cents on each one hundred dollars worth of taxable property in such district for public school purposes

**Fact:** Condition

> provided further, that no district tax shall be voted or collected except in such counties as are levying and collecting not less than a three-mill special county school tax.

### S7. Constitution, section 269.08, minimum school property tax

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=269.08
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** Automatic tax that brings each district to 10 mills

> in each school district of the state, in addition to all other taxes, a special ad valorem school property tax at a rate equal to the difference between ten dollars on each one thousand dollars of taxable property in such district and the sum of the rates per thousand of all the ad valorem property taxes described in Section (b) hereof otherwise levied and collected for general public school purposes in such school district

**Fact:** Start

> for the ad valorem tax year commencing October 1, 2006, and for each ad valorem tax year thereafter

**Fact:** County commission levies it

> The County Commission or other like governing body of each county in the State is hereby directed to compute and determine annually the rate or rates of, and to levy and collect in and for the benefit of each school district within such county, the additional ad valorem property tax authorized hereby

### S8. Constitution, section 211.02, income tax for teacher salaries

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=211.02
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** Use of the income tax

> The residue shall be placed in the state treasury to the credit of the Alabama special education trust fund to be used for the payment of public school teachers salaries only.

### S9. Constitution, section 260.02, Education Trust Fund Rainy Day Account

- Type: constitution
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/constitution?section=260.02
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-constitution.txt

**Fact:** Withdrawal limit

> the amount withdrawn from the Education Trust Fund Rainy Day Account in a fiscal year may not exceed six and one-half percent of the previous fiscal year’s Education Trust Fund appropriations

**Fact:** Repayment

> The Legislature must replenish the accounts within six (6) years after withdrawal of any funds from the Education Trust Fund Rainy Day Account

### S10. Code section 16-13-231, purposes and plan of apportionment

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-231
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1995, No. 95-314, p. 634, §2; Act 2000-757, p. 1724, §1; Act 2006-251, p. 454, §1; Act 2011-235, p. 423, §1; Act 2012-482, p. 1332, §§2, 3; Act 2015-430, p. 1368, §1; Act 2021-166, §1.)

**Fact:** Ten mills equivalent, from any tax

> The appropriate local governing body must insure that the local board of education within its jurisdiction is receiving an amount of local tax receipts equivalent to ten mills of school tax as computed from the most current assessed valuation of property which comprises the school tax district or districts of the local board of education.

**Fact:** County boards: any tax source

> In determining compliance for a county board of education, tax revenues provided to the county board of education from the county, from whatever tax source derived, shall be considered.

**Fact:** City boards: any tax source

> In determining compliance for a city board of education, tax revenues provided to the city board of education by the county and the city, from whatever tax source derived, shall be considered.

**Fact:** Five allowable costs

> the Legislature, based on the recommendation of the State Board of Education, shall proceed to find the following allowable costs for each local board of education: Teachers’ salaries, fringe benefits, classroom instructional support, student growth, and other current expense.

**Fact:** Salaries

> The number of teacher units allowed in Section 16-13-232 for each local board of education shall be multiplied by the amount or amounts per teacher unit, which amounts shall be based on the average salaries for each major classification required by the operation of the State Minimum Salary Schedule

**Fact:** Fringe

> The fringe benefits allowances shall include amounts for the employer’s contribution for teachers’ retirement, health insurance, Social Security, Medicare, unemployment compensation, personal leave, and sick leave.

**Fact:** Classroom support

> The Foundation Program allowance for classroom instructional support shall be determined by multiplying a uniform amount times the number of teacher units allowed in Section 16-13-232. The uniform amount shall include allowances for library enhancement, classroom materials and supplies, professional development, and technology.

**Fact:** Textbooks per pupil

> shall also include an allowance for textbooks which shall be determined on a per pupil basis.

**Fact:** Other current expense

> The Foundation Program allowance for other current expense shall be determined by multiplying a uniform amount by the number of earned units.

**Fact:** Growth

> The Foundation Program allowance for student growth shall be determined by multiplying the combined allowances in paragraphs a. through d. on a per student basis by the net year over year growth of average daily membership for non-virtual students for the two preceding school years.

**Fact:** Virtual growth

> The net student growth attributable to full-time virtual students shall be funded at a rate determined by the State Department of Education based on the average cost to districts of educating a full-time virtual student beginning in fiscal year 2022.

**Fact:** Phase-in, 1995-96

> For the 1995-96 fiscal year, the equivalent of five mills of local school tax district ad valorem tax

**Fact:** Phase-in, 1996-97

> For the 1996-97 fiscal year, the equivalent of seven and one-half mills of local school tax district ad valorem tax

**Fact:** Phase-in, 1997-98

> For the 1997-98 fiscal year, the equivalent of ten mills of local school tax district ad valorem tax

**Fact:** State share is cost less local effort

> the state allocation from the Education Trust Fund is calculated by subtracting the local effort required by this section from the total cost. Although the cost of the Foundation Program is calculated for each school, the one sum allocation for each local board of education shall flow monthly to the local board of education.

**Fact:** How a board spends it

> The local board of education shall allocate state and local Foundation Program funds to each school in an equitable manner, based on the needs of the students and the schools, as reflected in the current year’s actual student populations

**Fact:** Salary money stays salary money

> the total funds calculated in the total cost of the Foundation Program for teachers’ salaries shall be expended for salaries within the instructional program.

### S11. Code section 16-13-232, units and divisors

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-232
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1995, No. 95-314, p. 634, §3; Act 2005-309, 1st Sp. Sess., p. 624, §1; Act 2007-284, p. 509, §1; Act 2010-556, p. 1129, §1; Act 2011-264, p. 484, §1; Act 2021-166, §1.)

**Fact:** Membership count

> in average daily membership as provided for in subsection (b), during the first 20 scholastic days following Labor Day of the preceding school year in the public schools.

**Fact:** Meaning of membership

> Average daily membership is defined as the average number of students enrolled on a daily basis.

**Fact:** Support units

> Instructional support units shall be earned for principals, assistant principals, counselors, and librarians, and shall be added to a school’s teacher units to determine total units earned for each school.

**Fact:** A principal for every school

> every school shall earn one full-time principal unit beginning with the fiscal year 2008-2009.

**Fact:** Statutory principal factors

> An instructional support unit earned for a principal shall be increased by a factor of .7 for high schools, unit schools, and area vocational centers; .6 for middle schools; and .5 for elementary schools.

**Fact:** Factors may not be lower

> shall be recommended to the Governor and the Legislature annually by the State Board of Education, but shall not be less than the factors established above.

**Fact:** Special education is inside the divisor

> The grade level divisors for each fiscal year shall be weighted for each grade to provide funding for special education and vocational education.

**Fact:** 1995 divisor, K-3

> one teacher unit shall be allowed for each 16 pupils in average daily membership in kindergarten through third grade

**Fact:** Divisors may not be higher than 1995-96

> but shall not be higher than the divisors established for the 1995-1996 school year.

### S12. Code section 16-13-238, penalty for low local support

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-238
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1995, No. 95-314, p. 634, §9.)

**Fact:** Reduction

> the Foundation Program Fund allocation for the local board of education, as the case may be, shall be reduced by an amount equal to the difference between the amount of tax support actually provided and the amount of tax support required by law.

### S13. Code section 16-13-237, no duty beyond the pro rata share

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-237
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1995, No. 95-314, p. 634, §8.)

**Fact:** County and city

> the Legislature expressly so declares that it does not require, any county to provide funding to any city board of education beyond the city board of education’s pro rata share of any countywide tax.

### S14. Code section 16-13-31, dividing countywide taxes

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-31
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (School Code 1927, §247; Code 1940, T. 52, §201; Acts 1982, 2nd Ex. Sess., No. 82-778, p. 282, §1; Acts 1995, No. 95-314, p. 634, §19.)

**Fact:** Split by Foundation Program cost

> shall apportion county-wide taxes collected for the purposes of participating in the Foundation Program to each local board of education in the county on the basis of the total calculated costs of the Foundation Program for those local boards of education within the county.

**Fact:** Other plan by agreement

> shall be used unless the local boards of education in a county sign a mutual agreement and secure the approval of the State Superintendent of Education to use some other plan involving desirable special adjustments.

### S15. Code section 16-13-233, transportation

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-233
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1995, No. 95-314, p. 634, §4.)

**Fact:** Two-mile rule

> no allowance shall be made for transporting pupils who live less than two miles from the school they are attending unless such pupils can be shown to be disabled and require transportation.

**Fact:** Fleet renewal money

> The depreciation funding included in the transportation allowance shall be set aside in a restricted fund by the local boards of education for fleet renewal only and shall not be used for operating costs.

### S16. Code section 16-13-234, Public School Fund and hold harmless

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-234
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1995, No. 95-314, p. 634, §5; Act 98-376, p. 706, §1; Act 2011-163, p. 295, §1.)

**Fact:** Capital purchase design

> be made to all school systems, require a variable matching with local funds based on yield per mill per average daily membership of district property tax, and guarantee the same amount per student in each system for capital purchases from the total of state and matching local funds.

**Fact:** Uses

> shall be available to the local boards of education for capital outlay, including the planning, construction, reconstruction, enlargement, improvement, repair or renovation of public school facilities, for the purchase of land for public school facilities, for debt payments related to public school facilities, for insuring public school facilities, and for the acquisition and/or purchase of education technology and equipment.

**Fact:** 1995 hold harmless ended

> However, this hold harmless allowance shall terminate not later than September 30, 2002.

### S17. Code section 16-13-361, RAISE definitions

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-361
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2025-257, §1.)

**Fact:** Base funding factor

> calculated by dividing the total state and local cost of the Foundation Program by the average daily membership for the immediately preceding fiscal year, using the Foundation Program State Allocation report for the enacted Education Trust Fund appropriations act.

**Fact:** Weighted allocation

> Additional funding from the RAISE Fund for each qualifying student, the value of which shall be calculated by multiplying the percentage for each weighted allocation by the base funding factor.

**Fact:** Direct certification

> A process conducted by the state and local educational agencies (LEAs) to certify eligible children for free meals without the need for household applications.

### S18. Code section 16-13-362, RAISE Fund

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-362
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2025-257, §1.)

**Fact:** Depends on appropriation

> is subject to and shall be allocated only in accordance with funding as provided by the Legislature in the annual Education Trust Fund appropriations act or other legislative act

**Fact:** Money stays in the fund

> All funds allocated to the RAISE Fund shall remain in the fund and not revert or be expended for any other purpose other than those set out in this article.

**Fact:** Conditions

> The LEA ensures that all funds received from the RAISE Fund are used to serve the student groups that generated the funds under Section 16-13-364.

### S19. Code section 16-13-364, weighted allocations

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-364
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2025-257, §1.)

**Fact:** Weights set each year

> Subject to available funding for the RAISE Fund for any fiscal year of the state, the RAISE Fund weighted allocations for each qualifying student group shall be established in the annual Education Trust Fund appropriations act for that fiscal year

**Fact:** May grow to a ceiling

> The weighted percentages established in this subsection may grow over time, as funding allows and determined necessary, but not to exceed the maximum weighted percentages established in this section.

**Fact:** Ceiling, poverty

> A student who is identified through direct certification shall generate weighted allocations for poverty up to 20 percent.

**Fact:** Ceiling, tier I

> The weighted allocation for a Tier I is within a range of up to 25 percent.

**Fact:** Ceiling, tier II

> The weighted allocation for a Tier II is within a range of up to 50 percent.

**Fact:** Ceiling, tier III

> The weighted allocation for a Tier III is within a range of up to 150 percent.

**Fact:** Ceiling, English learners

> A student who is identified as an English Language Learner (ELL) shall generate a weighted allocation of up to 15 percent. A student shall generate an additional weighted allocation for concentrated ELL within a range of up to five percent

**Fact:** Ceiling, gifted

> An LEA shall generate a gifted student weighted allocation within a range of up to five percent, with an assumption that five percent of its ADM is made up of gifted students.

**Fact:** Charter weight and its condition

> A student at a public charter school shall generate a weighted allocation within a range of up to 10 percent. This weighted allocation shall only be allocated to charter schools that are physically located in a county or city school system that receives local funding from all revenue sources exceeding the value of 10 mills of ad valorem taxes for that county or city school system.

**Fact:** Weights stack

> A student shall generate funding for each weight for which that student qualifies.

**Fact:** Flexibility

> Flexibility shall include the ability for LEAs to combine or shift funding across student groups that generated the funds to best serve students with the greatest need

**Fact:** Data year

> are based on data collected for an LEA during the immediately preceding school year

### S20. Code sections 16-13-365 to 16-13-367, RAISE reports and review

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-365
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2025-257, §1.)

**Fact:** Plans due

> The report required by this section must be submitted to the department by November 1, 2026, and each November 1 thereafter

### S21. Code section 16-13-366, RAISE Act Review Committee

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-366
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2025-257, §1.)

**Fact:** Created by 2028

> By January 1, 2028, the Legislature shall establish the RAISE Act Review Committee to review the overall progress of the RAISE Act and make recommendations for continuous improvement.

### S22. Code section 16-13-367, RAISE Act Accountability and Implementation Board

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-13-367
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2025-257, §1.)

**Fact:** Created by July 2028

> By July 1, 2028, the Legislature shall establish the RAISE Act Accountability and Implementation Board

**Fact:** Hearings

> By July 1, 2033, at the end of a five-year period, the department shall identify LEAs, or individual schools under the jurisdiction of the LEA, that have not made adequate progress

**Fact:** Corrective action

> Corrective action may include, but not be limited to, the loss of autonomy to make budgeting decisions with RAISE Fund allocations

### S23. Code section 29-9-2, Education Trust Fund definitions

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=29-9-2
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2011-3, p. 90, §2; Act 2022-358, §1; Act 2023-390, §1.)

**Fact:** Education Trust Fund

> An account in the State Treasury into which are deposited certain revenues paid to the State of Alabama that are earmarked or set aside for appropriation for public educational purposes.

**Fact:** Fiscal year

> The fiscal year of the State of Alabama that begins on October 1 and ends on September 30.

**Fact:** Secondary spending limit

> 106 percent of the Education Trust Fund Base Appropriations for the fiscal year ending September 30, 2026; and 105.75 percent of the Education Trust Fund Base Appropriations for the fiscal year ending September 30, 2027 and each fiscal year thereafter.

### S24. Code section 29-9-3, appropriation cap

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=29-9-3
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2011-3, p. 90, §3; Act 2015-538, 2nd Sp. Sess., p. 1924, §1; Act 2022-358, §1; Act 2023-390, §1.)

**Fact:** Lesser of two limits

> appropriations from the Education Trust Fund shall not exceed the fiscal year appropriation cap, or the secondary spending limit, whichever is less.

**Fact:** How the cap is built

> multiplied by the average annual percent of change in the recurring revenues deposited into the Education Trust Fund for the 15 most recently completed fiscal years preceding the date on which the fiscal year appropriation cap is calculated, excluding the highest and lowest years from the calculation.

### S25. Code section 29-9-4, reserve funds

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=29-9-4
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2011-3, p. 90, §4; Act 2015-538, 2nd Sp. Sess., p. 1924, §1; Act 2018-544, §1; Act 2022-139, §1; Act 2022-358, §1; Act 2023-390, §1.)

**Fact:** Educational Opportunities Reserve Fund

> There is created in the State Treasury the Educational Opportunities Reserve Fund into which monies shall be deposited as provided in this chapter and as appropriated by the Legislature.

**Fact:** Advancement and Technology Fund

> Fifty percent of the excess revenues remaining after those transferred in subdivision (1) shall be transferred to the Education Trust Fund Advancement and Technology Fund each year, not to exceed one billion dollars ($1,000,000,000) in any fiscal year.

### S26. Code section 40-8-1, property classes

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=40-8-1
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1935, No. 194, p. 256; Code 1940, T. 51, §17; Acts 1961, Ex. Sess., No. 153, p. 2101; Acts 1967, No. 502, p. 1215; Acts 1971, 3rd Ex. Sess., No. 166, p. 4416, §1; Acts 1973, No. 1216, p. 2062; Acts 1978, 2nd Ex. Sess., No. 46, p. 1724, §2; Acts 1988, 1st Ex. Sess., No. 88-824, p. 265, §3; Acts 1989, No. 89-639, p. 1249; Acts 1991, No. 91-694, p. 1340, §5; Act 99-399, p. 663, §1; Act 2009-508, p. 937, §1; Act 2011-544, p. 996, §2; Act 2011-710, p. 2192, §1.)

**Fact:** Class III

> CLASS III. All agricultural, forest, and residential property, and historic buildings and sites, 10 percent.

### S27. Code section 40-8-3, state property tax

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=40-8-3
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1935, No. 194, p. 256; Code 1940, T. 51, §19; Acts 1975, No. 1187, p. 2319, §1.)

**Fact:** Three mills for schools

> For the maintenance of the public schools of this state, $.30 on each $100 of the assessed value of taxable property.

### S28. Code section 40-12-4, county sales and other taxes for schools

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=40-12-4
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Acts 1969, Ex. Sess., No. 34, p. 85; Acts 1969, No. 688, p. 1226; Acts 1988, No. 88-336, p. 512, §1; Acts 1989, No. 89-691, p. 1358, §3; Acts 1995, No. 95-314, p. 634, §51; Act 2018-150, §1.)

**Fact:** County may levy, vote optional

> the governing body of each of the several counties in this state is hereby authorized by ordinance to levy and provide for the assessment and collection of franchise, excise and privilege license taxes with respect to privileges or receipts from privileges exercised in such county

**Fact:** Vote

> Such governing body may, in its discretion, submit the question of levying any such tax to a vote of the qualified electors of the county.

**Fact:** Division

> In all counties having more than one local board of education, revenues collected under the provisions of this section shall be distributed within such county on the same basis of the total calculated costs for the Foundation Program

### S29. Code section 16-6F-9, charter schools as local educational agencies

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-6F-9
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2015-3, §9.)

**Fact:** Start-up

> A start-up public charter school shall function as a local educational agency (LEA).

**Fact:** Conversion

> A conversion public charter school shall remain a part of the LEA in which the non-charter public school existed prior to its conversion to a public charter school.

### S30. Code section 16-6F-10, charter school funding

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-6F-10
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2015-3, p. 18, §10; Act 2022-371, §1(b)(3); Act 2023-420, §1.)

**Fact:** State money

> a public charter school shall receive the same amount of state funds, including funds earmarked for the Foundation Program transportation, school nurses, technology coordinators, and other line items that may be included in the appropriation for the Foundation Program Fund which, for the then-current fiscal year, would have otherwise been allocated on behalf of each public charter school student to the local school system where the student resides.

**Fact:** Local money

> a public charter school shall receive the same amount of local tax revenue, that, for the then-current fiscal year, would have otherwise been allocated on behalf of each public charter school student to the local non-charter public school of each student’s residence, excluding those funds already earmarked

**Fact:** Cap for start-ups

> The maximum annual local tax allocation forwarded to a start-up public charter school from a local school system, for each student, shall not exceed the per student portion of the state required 10 mill ad valorem match.

**Fact:** First-year enrollment

> start-up public charter schools shall be provided Foundation Program funding by inclusion of anticipated enrollment as provided in the approved charter application.

### S31. Code section 16-6J-3, CHOOSE Act credit

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-6J-3
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2024-21, §3.)

**Fact:** Income limit through 2026

> For the years beginning on January 1, 2025, and January 1, 2026, the credit shall be available to the parent of an eligible student whose family had an adjusted gross income not exceeding 300 percent of the federal poverty level for the preceding tax year.

**Fact:** From 2027

> For the years beginning on or after January 1, 2027, the credit shall be available to any parent of an eligible student.

**Fact:** $7,000

> the annual amount of the credit shall be seven thousand dollars ($7,000) or the actual cost of the qualifying educational expenses, whichever is less.

**Fact:** $2,000

> the annual amount of the credit shall be two thousand dollars ($2,000) or the actual cost of the qualifying educational expenses, whichever is less, provided that the aggregate amount of all credits awarded to a parent for such students shall not exceed four thousand dollars ($4,000).

### S32. Code section 16-6J-8, CHOOSE Act Fund

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-6J-8
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2024-21, §8; Act 2025-402, §1.)

**Fact:** FY 2026

> the Legislature shall appropriate not less than one hundred million dollars ($100,000,000) to the fund for the fiscal year ending September 30, 2026.

**Fact:** FY 2027 on

> the Commissioner of Revenue shall deposit an amount of gross income tax receipts into the CHOOSE Act Fund by June 1 of each year for parents of eligible students whose family had an adjustable gross income not exceeding 300 percent of the federal poverty level for the preceding tax year, but not to exceed one hundred fifty million dollars ($150,000,000).

### S33. Code section 16-6D-8, Accountability Act transfer credit

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-6D-8
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2013-64, p. 112, §8; Act 2013-265, p. 894, §1; Act 2023-418, §1.)

**Fact:** Credit

> an Alabama income tax credit is made available to the parent of a student enrolled in or assigned to attend a priority school to help offset the cost of transferring the student to a qualifying public school or nonpublic school of the parent’s choice. The income tax credit shall be an amount equal to 80 percent of the average annual state cost of attendance for a public K-12 student

### S34. Code section 16-6D-9, Accountability Act scholarship credit

- Type: statute
- Issuing body: Alabama Legislature
- URL: https://alaleg.gov/code-of-alabama?section=16-6D-9
- Accessed: 2026-12-27 (through the owner's own browser)
- File: s-code.txt
- History: (Act 2013-64, p. 112, §9; Act 2013-265, p. 894, §§1, 3; Act 2015-434, p. 1382, §1; Act 2022-390, §1; Act 2023-418, §1.)

**Fact:** Cap

> shall not exceed forty million dollars ($40,000,000) annually, based on the calendar year. If the cumulative amount of tax credits issued exceeds 90 percent of the set cap for three out of four consecutive years, there shall be an automatic increase of ten million dollars ($10,000,000) until the cumulative amount of tax credits issued reaches sixty million dollars ($60,000,000).

# Part A: formula and current figures

## Retrieval notes

- Fiscal year (FY) 2027 means October 1, 2026 through September 30, 2027.
- Acts are quoted as enrolled text. They are not current Code. Extracted acts print line numbers; quotes are split at page breaks. Struck and inserted words can run together.
- The quoted workbook rows are the extraction as saved. In two-year rows the first value (column N or L) is FY 2027 and the second (V or U) is FY 2026, except in a-wb-state26.txt, where they are FY 2026 and FY 2025.
- arc-sos.state.al.us (Secretary of State act search) disallows all agents in robots.txt. One search-input page there was requested in the same command that read robots.txt, before the rule had been seen. Nothing from it is used, the saved copy was deleted, and no other page was requested.
- alaleg.gov returned 404 (not a refusal) for two paths tried for 2021 Senate Bill (S.B.) 9.

## Cautions

1. Rule 290-2-1-.01 is revised for FY 2027 but still says FY 2026 for the grade divisors, salary schedule and flexibility. Its printed divisors (19.34 in grades 7-8) are the FY 2027 act's; the FY 2026 act used 19.70 (A1, A3, A4).
1. The floor against older programs has a different base year each year: FY 2025 amounts in the FY 2026 act, FY 2026 amounts in the FY 2027 act. Rule 290-2-1-.06(1)(g), in the FY 2027 revision, still states only the FY 2026 version (A4, A3, A1).
1. Charter weight: the RAISE Act limits it to charters in systems with local revenue above 10 mills; the FY 2026 and FY 2027 appropriations acts instead condition it on the report card grade of the school system (B, C, D or F). The rule states neither (A2, A3, A4, A1).
1. The FY 2027 State Allocation workbook (May 2026, version 1) and the Allocation by District workbook (December 2026, version 3) do not agree. District rows sum to $5,900,257,280 total Foundation Program and 716,227.25 average daily membership (ADM); the state file shows $5,901,777,974 and 716,565.25. The variables block also differs: Oce Adjustment1 is -9,000,000 in the state file and -67,066,469 in the district file (the same number as Trans Adjustment1) (A14, A16).
1. FY 2026 RAISE PDF: the text extraction swaps the Poverty and Special Education cells. The page image shows Poverty first, then Special Education. The FY 2027 rows extract in printed order.

### A1. Alabama Administrative Code chapter 290-2-1, Apportionment of Funds

- Type: agency document (State Board rule)
- Issuing body: Alabama State Board of Education
- Date: revised November 14, 2026
- URL: https://admincode.legislature.state.al.us/ (chapter 290-2-1, PDF download; redirects to admincode.alaleg.gov)
- Accessed: 2026-12-27
- Pinpoint: r. 290-2-1-.01, -.03, -.04, -.05, -.06
- File: rule-290-2-1.txt

**Fact:** Effective date and governing acts

> 290-2-1-.01 Regulations of the State Board of Education pertaining to the
> annual apportionment of the foundation program funds effective
> October 1, 2026. The cost of the foundation program shall be
> determined, and the allotments made in accordance with the
> provisions of Ala. Acts 95-314, 95-313, 2021-166, 2026-380, and as
> hereinafter provided:

**Fact:** Five cost categories

> (1) Cost of the Foundation Program. The cost of the foundation
> program shall be computed in five categories for each local board
> of education. The five categories are salaries for foundation
> program units, fringe benefits for foundation program salaries,
> classroom instructional support for foundation program, other
> current expense, and student growth. The total of the cost in the
> five categories calculated as defined herein is the cost of the
> foundation program.

**Fact:** Teacher and instructional support units, 187 day contracts

> (a) Salaries for Foundation Program Units. Teacher units and
> instructional support units shall be used to calculate the
> cost of salaries for foundation program units for 187 day
> contracts.

**Fact:** Grade divisors and the special education and career technical weights (text still says FY2026)

> 1. Foundation program weighted grade divisors are
> established for kindergarten through grade 12. The grade
> divisors include an adjustment for weighting special
> education and career and technical education to reflect
> increased programmatic costs. The adjustment for special
> education reflects 5% average daily membership (ADM)
> weighted 2.5 in all grades. The adjustment for career
> and technical education reflects 7.4% ADM weighted 1.4 in
> grades seven and eight and 16.5% ADM weighted 2.0 in
> grades nine through twelve. Foundation program

**Fact:** How teacher units are calculated; which year's membership counts

> (i) Teacher units are calculated by dividing the
> grade ADM by the grade divisor and summing over all
> grades in the school. The ADM by grade is the
> average number of students enrolled on a daily basis
> for the first 20 scholastic days following Labor Day
> of the preceding school year.

**Fact:** Instructional support units: principals, assistant principals, counselors, librarians, career technical education (CTE), unit extensions

> (ii) Instructional support units are calculated in
> the classifications of principal, assistant
> principal, counselor, and librarian as recommended in
> the accreditation standards for elementary schools,
> middle schools, and secondary schools, according to
> the Cognia standards. Elementary and middle schools
> with an ADM of 300-499.99 will earn an assistant
> principal unit of 0.5 and 1.0, respectively.
> (iii) A principal unit and a counselor unit shall be
> calculated for each state approved career technical
> education center (CTE center). A local board that
> does not operate a CTE center shall receive a pro
> rata portion of a unit allocation to provide system-
> wide supervision of career technical education as
> determined by the students enrolled in career
> technical education courses in grades 9-12.
> (iv) Principal units shall be extended by .45 for
> secondary schools and CTE centers, by .31 for
> elementary schools, and by .35 for middle schools for
> salary calculations. Assistant principal units shall
> be extended by .10 for elementary schools, middle
> schools, and secondary schools for salary
> calculations. Counselor units shall be extended by .
> 03 for secondary schools and CTE centers for salary
> calculations.
> (v) The total of teacher units, instructional support
> units, and CTE center units shall constitute the

> foundation program units at each school in the
> foundation program cost calculations.

**Fact:** Salary matrix converts units to dollars (text still says FY2026)

> 2. Units shall be converted to dollars in the cost
> calculations through the use of a salary matrix (state
> minimum salary schedule) as specified in the FY2026
> Education Trust Fund (ETF) appropriations act.
> (i) The state minimum salary schedule gives
> consideration to experience, certification, and the
> degree level at which a certificated employee is
> employed for a standard 187 day contract. The degree
> levels are Bachelor’s, Master’s, Sixth-year Program,
> Doctoral, and non-degree.

**Fact:** Units are spread over matrix cells by the school's actual staff

> (ii) A percentage of each year’s foundation program
> units shall be calculated at each cell of the state
> minimum salary schedule. The percentage is the actual
> number of state and local certificated personnel
> employed by a school in each cell divided by the
> total number of state and local certificated
> personnel employed by the same school in the prior

> year. The product of units, percentage by cell, and
> state minimum salary amount for the cell summed over
> all cells is the foundation program salary cost for
> each school.

**Fact:** Fringe benefits

> (b) Fringe Benefits for Foundation Program Salaries. Fringe
> benefits costs shall be computed on salaries for foundation
> program units at rates established in the ETF appropriations
> act or as otherwise required by state or federal law. Fringe
> benefits are computed for FICA, Medicare, health insurance
> (PEEHIP), matching retirement, unemployment compensation, and
> leave (sick and personal). The total of fringe benefits in the
> categories listed for all foundation program units at a school
> shall be the fringe benefits costs on foundation program units
> at each school.

**Fact:** Classroom instructional support

> (c) Classroom Instructional Support for the Foundation
> Program. Classroom instructional support costs are calculated
> for all foundation program units in the category of classroom
> materials and supplies, technology, professional development,
> and library enhancement at a rate per unit and for textbooks
> or digital resources at a rate per ADM, specified in the ETF
> appropriations act. 100% of funds allocated for classroom
> materials and supplies shall be used for in classroom
> expenses. Funds for classroom materials and supplies shall not
> be used to maintain, repair, or replace technology equipment
> or devices, or other instructional material that is mandated
> by the State Department of Education, and is used in the
> classroom to provide instruction for students.

**Fact:** Other current expense (OCE)

> (d) Other Current Expense for Foundation Program Units. Other
> Current Expense (OCE) cost shall be calculated as a fixed
> amount multiplied times the number of foundation program
> units. OCE may be used to pay salaries and fringe benefits for
> support personnel.

**Fact:** Student growth and full-time virtual students

> (e) Foundation Program Allowance for Student Growth. The
> Foundation Program allowance for student growth shall be
> determined by multiplying the combined allowance in paragraphs
> a. through d. (salaries, benefits, classroom instructional
> support, and other current expenses) on a per ADM basis times
> the net year over year growth of ADM for non-virtual students
> for the two preceding school years. The net ADM growth
> attributable to full-time virtual students shall be funded at
> a rate determined by the State Department of Education based
> on the average cost to districts of educating a full-time
> virtual student beginning in fiscal year 2022.

**Fact:** Total and allotment; required local effort of 10 district mills

> (f) Total Local Board Foundation Program Funds. The sum of the
> calculated foundation program costs (salaries, fringe
> benefits, classroom instructional support, other current
> expenses, and student growth) for a local board is the total
> foundation program funds for the local board in FY2027.

> (2) Allotment of the Foundation Program Cost. The local board
> foundation program cost from (1)(f) above less the required local
> effort shall be the foundation program allotment for each local
> board from the ETF to be allocated to local boards on a monthly
> basis in twelve installments. The required local effort for each
> local board for its share of the cost of the foundation program
> shall be the equivalent of 10 district mills of ad valorem tax.

**Fact:** Conditions on spending Foundation Program funds

> (3) Requirements for Expending Foundation Program Funds. In
> expending foundation program funds, each local board shall meet
> the following conditions:
> (a) provide a school year of at least 180 full instructional
> days, or the hourly equivalents thereof;
> (b) provide the equivalent of at least 10 district mills of
> local ad valorem tax support;
> (c) adopt a salary schedule for certificated personnel that
> reflects at least 100% of the state minimum salary schedule
> per cell as well as 100% of the state minimum salary schedule
> adjusted for extended contracts for career and technical
> education personnel;
> (d) meet federally mandated maintenance of effort
> requirements;
> (e) spend all calculated salaries for foundation program units
> for instructional salaries;
> (f) continue operations at all career and technical education
> centers in existence in FY95 and pay a pro rata share of the
> cost of any CTE center providing service to more than one
> school system;
> (g) distribute foundation program allocated funds based on
> current year student population and programs needed to serve
> the current year students;
> (h) provide an hourly rate of not less than $15 per hour for
> all full time employees on a salary schedule.

**Fact:** Penalties

> (5) Penalties. Penalties shall be imposed against local boards
> for:
> (a) Failure to operate schools the minimum 180 full
> instructional-day term, or hourly equivalent thereof, pursuant
> to Ala. Acts 2011-235 or 2015-430;

> (b) Deficit spending pursuant to Ala. Code § 16-13-144 (1975),
> however, the State Superintendent may waive all or part of the
> penalty if the school system has made a substantial effort to
> remove the deficit and agrees to develop an approved financial
> plan; and,

**Fact:** Flexibility (text says FY2026)

> (6) Flexibility. For FY2026, local boards of education may
> exercise flexibility among line item expenditures, according to
> the provisions of Section 10 of the Education Trust Fund Budget
> approved in Alabama Legislative Act No. 2026-380.

**Fact:** Transportation: who is counted

> (1) Calculations for the average daily number of transported
> pupils shall include only the transportation of children who live
> two miles or more from a school center; provided, however, that
> the transportation of disabled pupils living any distance from a
> school shall be included if transported at public expense.

**Fact:** Transportation: prior-year count and operating allocation

> (e) The count of transported pupils for any year shall be
> based upon reports of transported pupils for the previous
> year, subject to the provisions of these regulations.
> (2) Calculation of Operating Allocation. The operating allocation
> for transportation shall be calculated as follows:
> (a) Local boards must report transportation data to the State
> Department of Education on an annual basis. Data reported
> shall include route number, bus number, chassis model year,
> type route, number of students transported one way, loaded
> miles one way, and system number if transporting for another
> system.
> (b) The operating cost per local board is determined from the
> financial statement non-salary operating cost, route reports
> for fuel calculations, eligible buses and staffing
> requirements; personnel reports for salaries and benefits, and
> full-time transportation counts for PEEHIP calculations.

**Fact:** Fleet renewal and total transportation allowance

> (3) Calculation of Fleet Renewal Allocation. Fleet renewal
> allocations are based on a 10-year depreciation schedule. Buses
> used on daily qualify for fleet renewal. New buses ordered on bids
> awarded before November 1 will be counted towards the fleet
> renewal allocation.
> (4) The Annual Transportation Allowance. The total transportation
> allocation for each local board is the sum of the operating
> allocation and the fleet renewal allocation. The amount of the
> annual transportation allowance resulting from the depreciation of
> school buses shall be set aside for fleet renewal for new bus
> purchases or for servicing a debt resulting from new bus
> purchases. Debt obligations for bus purchases must be approved by
> the State Superintendent if the school system does not have a one-
> month general fund balance. Fleet renewal funds may not be used
> for operating cost and may be carried over to future years.

**Fact:** Public School Fund (capital purchase): basis

> 290-2-1-.04 Annual Apportionment Of Public School Funds.
> The Public-School Fund (PSF) shall be apportioned each year to
> provide funds for capital improvements of public-school facilities
> in accordance with Ala. Acts 95-314, 2013-264, and as hereinafter
> provided:
> (1) Capital Improvement Funds. The PSF shall be apportioned on
> the basis of a distribution method that uses the ability of
> the local board to raise local revenues, has a variable
> matching scale and guarantees each local board will receive
> the same amount per pupil (ADM) in matched funds.

**Fact:** Public School Fund: ability measure and year

> (a) The ability of the local board shall be defined as
> the yield of one mill of district ad valorem tax per
> pupil based on the prior year’s financial data and prior
> year’s first 20 scholastic days following Labor Day ADM.

**Fact:** Public School Fund: guaranteed yield, formula and local match

> (b) The allotment of PSF funds for capital improvements
> shall be on the basis of a guaranteed tax yield
> calculation matched to 2 times the maximum yield per mill
> per ADM. The number of mills guaranteed will depend on
> the amount of PSF available after the set aside in (1)
> above.
> 1. If Z is the number of guaranteed mills, M is the
> maximum yield per mill over all local boards, Y is
> the yield per mill per ADM for a local board, and A
> is the prior year first 20 scholastic days following
> Labor Day ADM, the local board shall receive (Z*(2M-
> Y)* A) state PSF funds and must match with (Z*Y*A)
> local funds. The local matching funds may be used as
> debt service. PSF Capital Improvement Funds may be
> used to service a debt for capital improvements.

**Fact:** At-risk rule (the fund-allocation formula still in the rule)

> (1) At-Risk Allotment. For each school the number of free and
> reduced-price lunch eligible students at the end of the first
> 20 days of attendance following Labor Day is divided by the
> first 20 days ADM following Labor Day. The number of students
> scoring in levels 1 or 2 (not proficient), is divided by the
> numbered tested for the grades in the school that are included
> in the State approved assessment testing program. The two
> quotients computed are averaged and the result is multiplied
> by the total ADM for the school to identify the number of
> students for every school. Schools with no grades tested on
> the State approved assessment are assigned 0 for the number
> scoring in levels 1 or 2. The total from all schools within a
> local school system is used to compute the system at-risk
> allocation. The system at-risk allocation must be used in
> accordance with the at-risk plan submitted by the local board
> to the State Superintendent. Funds are restricted for use at
> schools within a system that were used to generate at-risk
> funds unless provisions are included in the system at-risk
> plan and approved by the State Superintendent.

**Fact:** RAISE Act rule: cost, five categories, addition to the Foundation Program

> (1) Cost of the RAISE Act. The cost of the RAISE Act shall be
> computed in five student categories for each local board of
> education. The five categories are students in poverty, special
> education students, English language learners, charter school
> students, and gifted students. The weighted allocation of each
> category shall be a percentage of the Base Funding Factor. Local
> Education Agencies (LEAs) will receive weighted allocations for
> each qualifying student in each student group. The total of the
> cost in the five categories as defined herein is the cost of the
> RAISE Act program. The RAISE Act funds are in addition to the
> Foundation Program funding.

**Fact:** Base Funding Factor definition and FY 2027 amount

> (a) Base Funding Factor. Calculated by dividing the total
> state and local cost of the Foundation Program by the average
> daily membership (ADM) for the immediately preceding fiscal
> year, using the Foundation Program State Allocation report.
> The Base Funding Factor for FY 2027 is $7,829 per student.

**Fact:** Weights in the rule

> (b) Poverty. Students identified as direct certification in
> the official Fall attendance collection. The weighted
> allocation is 2.75% for each identified student.
> (c) Special Education. For FY 2027, the allocation will be
> calculated using the official Fall attendance collection.
> Students identified for special education services shall
> generate a weight based on the identified exceptionality.
> Three tiers shall be established in the annual Education Trust
> Fund Appropriations Act based on the additional resources
> required to support students in each special education tier.
> 1. Tier I students include exceptionalities of specific
> learning disability, speech/language impairment, and
> other health impairment. The weighted allocation is 2.5%
> for each student.
> 2. Tier II students include exceptionalities of autism
> spectrum disorder, intellectual disability, developmental
> disability, and multiple disabilities. The weighted
> allocation is 10% for each student.
> 3. Tier III students include exceptionalities of
> emotional disturbance or disability, hearing impairment,
> orthopedic impairment, visual impairment, deaf-blindness,
> and traumatic brain injury. The weighted allocation is
> 75% for each student.
> (d) English Language Learner (ELL). Students identified in the
> official Fall attendance collection shall generate a weighted
> allocation of 7% for each student, unless the LEA has a
> concentrated ELL student population.
> Concentrated ELL – LEAs with an ELL student population over 9%
> of ADM shall generate a higher weighted allocation of 10% for
> each student.
> (e) Charter School Student. Students at public charter schools
> shall generate a weighted allocation of 2% for each student in
> the official Fall attendance collection for the charter
> school.
> (f) Gifted Students. The number of gifted students in an LEA
> shall be calculated as 5% of ADM in the official Fall
> attendance collection. The calculated number of gifted
> students shall generate a weighted allocation of 4.75%.

**Fact:** Floor as printed in the FY 2027 revision

> (g) For FY 2026, if any LEA has a poverty, ELL, or gifted
> student group whose calculated weighted allocation
> consolidated into the RAISE Fund is less than the FY 2025
> allocation for Local Boards At-Risk, ELL Grant, Gifted
> Students Program then the LEA shall receive the same amount of
> funding as they did in Fiscal Year 2025.
> (h) Total Local Board RAISE Act Funds. The sum of the
> calculated weighted allocation for each category (1) (b-f) for
> a local board is the total RAISE Act funds for the local board
> in FY 2027.

**Fact:** Monthly allotment, conditions, flexibility

> (2) Allotment of the RAISE Act Cost. The local board RAISE Act
> funds from (1)(h) above shall be allocated to local boards on a
> monthly basis in 12 installments.
> (3) Requirements to Receive RAISE Act Funds. In order to
> receive RAISE Act funds, local boards of education are required to
> furnish information and file reports and records required by the
> State Board.
> (a) Local boards of education are required to provide
> attendance data, student data, and other information necessary
> to calculate the cost of the RAISE Act funds and other state
> funds. The State Superintendent shall establish procedures for
> collecting this information.
> (b) The LEA ensures that all funds received from the RAISE
> Fund are used to serve the student groups that generated the
> funds under Ala. Code § 16-13-364 (1975).
> (c) LEAs with conversion charter schools shall allocate to the
> conversion charter school operator all weighted allocations
> generated by the students at the conversion charter school.
> (4) Flexibility. For FY 2027, local boards of education may
> exercise flexibility between student groups up to 10% of the
> weighted allocation for the student category. Flexibility greater
> than 10% will require approval by the State Superintendent of
> Education.

### A2. Renewing Alabama's Investment in Student Excellence (RAISE) Act, S.B. 305 of the 2025 Regular Session, Act 2025-257

- Type: public act (enrolled text)
- Issuing body: Alabama Legislature
- Date: 2025
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2025RS/SB305-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Sections 1 (Code §§ 16-13-360 to 16-13-368 as added) and 2
- File: sb305-enr.txt
- Note: Act number from ALSDE (A5, A6). Effective June 1, 2025. Not current Code.

**Fact:** § 16-13-360, short title

> §16-13-360
> This act shall be known and may be cited as the

**Fact:** § 16-13-361, definitions of concentrated English learners and direct certification

> (5) CONCENTRATED ENGLISH LANGUAGE LEARNERS. A large
> percentage of students in a local education agency having been
> identified as English Language Learners as defined in this

> act.
> (6) DEPARTMENT. The State Department of Education.
> (7) DIRECT CERTIFICATION. A process conducted by the
> state and local educational agencies (LEAs) to certify
> eligible children for free meals without the need for
> household applications. If changes in the direct certification
> process occur, the department may recommend alternative
> measures that could be utilized in its place.

**Fact:** § 16-13-361, weighted allocation

> (20) WEIGHTED ALLOCATION. Additional funding from the
> RAISE Fund for each qualifying student, the value of which
> shall be calculated by multiplying the percentage for each
> weighted allocation by the base funding factor.

**Fact:** § 16-13-362(a), the RAISE Fund

> (a) There is established a fund in the State Treasury
> for the public schools of this state which shall be known as
> the Renewing Alabama's Investment in Student Excellence
> (RAISE) Fund. The fund shall be used to provide additional
> funding for public schools for the purpose of addressing the
> educational needs of the student population and improving
> student outcomes as provided in this article. The fund shall
> be comprised of all funds appropriated from the Education
> Trust Fund or allocated by the Legislature from other funds
> for the purposes of this act. The Legislature shall

**Fact:** § 16-13-362(b), distribution subject to annual appropriations

> (b) The fund shall be administered and distributed in
> accordance with this act and the provisions of the annual
> Education Trust Fund appropriations act. The additional
> funding appropriated pursuant to this act is subject to and
> shall be allocated only in accordance with funding as provided
> by the Legislature in the annual Education Trust Fund
> appropriations act or other legislative act and shall be
> budgeted and allotted in accordance with Sections 41-4-80
> through 41-4-96 and Sections 41-19-1 through 41-19-12. Any
> monetary interest that accrues to the RAISE Fund shall be
> retained in the fund from year to year and shall be subject
> only to this act.

**Fact:** § 16-13-362(c), eligibility conditions

> (c) Any LEA as defined in this act shall be eligible to
> receive an allocation from the RAISE Fund, subject to the
> following conditions:
> (1) The LEA provides the data required in Section
> 16-13-363.
> (2) The LEA provides the accountability plan and
> reports required in Section 16-13-365.
> (3) The LEA ensures that all funds received from the
> RAISE Fund are used to serve the student groups that generated
> the funds under Section 16-13-364.
> (4) The LEA submits the unified application, including
> data and accountability reports through the unified
> application for the 2028-2029 school year and thereafter, as
> required in Section 16-13-368.

**Fact:** § 16-13-363(a)-(c), implementation and annual guide

> (a) The department shall implement this act commencing
> with the 2025-2026 school year contingent upon funding being
> appropriated by the Legislature for such purpose.
> (b) The funding described in this act shall be
> allocated in accordance with this act and rules adopted by the
> state board.
> (c) On or before July 1, 2025, and each June 1
> thereafter until the unified application created pursuant to
> Section 16-13-368 is implemented, the department shall create
> and publish a RAISE Act guide outlining the department's
> procedures for administering this act. At a minimum, the RAISE
> Act guide shall:
> (1) Identify the data the department must receive from

> each LEA for purposes of administering this act; and
> (2) Explain how and when the data identified in
> subdivision (1) shall be submitted to the department.

**Fact:** § 16-13-363(d)-(f), professional learning series

> (d) The department shall create or procure, and make
> available no later than January 1, 2027, and at no cost to
> participants, a professional learning series on the RAISE Act.
> The series must include, at a minimum, an overview of the
> RAISE Act, its logistics and data, the investments that will
> increase student achievement of the student group generating
> weighted allocations through the RAISE Fund, and how to budget
> the additional funding provided by the RAISE Fund for the
> specific purposes outlined in the annual Education Trust Fund
> appropriations act. LEA employees that are involved in
> budgeting at the school and system level, such as
> superintendents, assistant superintendents, chief school
> finance officers, other school business officers, and
> principals of schools, including leaders from public charter
> schools, shall be required to participate in the RAISE Act
> professional learning series. The department shall also make
> the professional learning series on the RAISE Act available to
> education leaders, LEA employees, and other interested
> stakeholders.
> (e) A professional learning series created or procured
> pursuant to this section may be provided to participants
> virtually or in person at the discretion of the department.
> The department shall make all instructional materials used as
> part of the series publicly available on the department's
> website.

> (f) Beginning in the 2028-2029 school year, the
> professional learning series on the RAISE Act shall be
> incorporated into the professional learning series on the
> unified application created in Section 16-13-368.

**Fact:** § 16-13-364(a), weights set in each appropriations act; flexibility

> (a)(1) DETERMINING THE ANNUAL COST OF THE RAISE
> PROGRAM. Subject to available funding for the RAISE Fund for
> any fiscal year of the state, the RAISE Fund weighted
> allocations for each qualifying student group shall be
> established in the annual Education Trust Fund appropriations
> act for that fiscal year and shall include weights for:
> a. Poverty;
> b. Special education;
> c. English Language Learners;
> d. Charter school students;
> e. Gifted students; and
> f. Other student groups as deemed necessary.
> (2) The amount of funds determined necessary and
> available to provide the weighted allocations shall be
> appropriated from the RAISE Fund by the Legislature in the
> annual Education Trust Fund appropriations act.
> (3) The weighted percentages established in this
> subsection may grow over time, as funding allows and
> determined necessary, but not to exceed the maximum weighted
> percentages established in this section.
> (4) The weighted allocation for each qualifying student
> shall be calculated by multiplying the percentage for each
> weighted allocation by the base funding factor. LEAs will

> receive weighted allocations for each qualifying student in
> each student group.
> (5) It is the intent of the Legislature that LEAs are
> given flexibility in spending decisions when serving the needs
> of the student groups that generated the funds. Flexibility
> shall include the ability for LEAs to combine or shift funding
> across student groups that generated the funds to best serve
> students with the greatest need, while meeting federal
> maintenance of effort requirements under the Individuals with
> Disabilities Education Act 20 U.S.C. § 1400 et seq. LEAs with
> conversion charter schools shall allocate to the conversion
> charter school operator all weighted allocations generated by
> the students at the conversion charter school.

**Fact:** § 16-13-364(b), statutory ranges for each weight

> (b) The weighted allocations for each qualifying
> student shall be established as follows:
> (1) A student who is identified through direct
> certification shall generate weighted allocations for poverty
> up to 20 percent.
> (2) A student who is identified for special education
> services under the Individuals with Disabilities Education Act
> 20 U.S.C. § 1400 et seq. shall generate a weight based on any
> exceptionality identified in their Individual Education Plan
> (IEP). Three tiers shall be established in the annual
> Education Trust Fund appropriations act, with input from the
> department, based on the additional resources required to
> support students in each special education tier. A student
> shall generate a weighted allocation for each tier as follows:
> a. The weighted allocation for a Tier I is within a

> range of up to 25 percent.
> b. The weighted allocation for a Tier II is within a
> range of up to 50 percent.
> c. The weighted allocation for a Tier III is within a
> range of up to 150 percent.
> (3) A student who is identified as an English Language
> Learner (ELL) shall generate a weighted allocation of up to 15
> percent. A student shall generate an additional weighted
> allocation for concentrated ELL within a range of up to five
> percent if the students' LEA has a percentage of ELL students
> enrolled that is at or above the level specified in the
> Education Trust Fund appropriations act.
> (4) An LEA shall generate a gifted student weighted
> allocation within a range of up to five percent, with an
> assumption that five percent of its ADM is made up of gifted
> students. The LEA may use these funds for any gifted or
> enrichment program for students who give evidence of high
> achievement capability.
> (5) A student at a public charter school shall generate
> a weighted allocation within a range of up to 10 percent. This
> weighted allocation shall only be allocated to charter schools
> that are physically located in a county or city school system
> that receives local funding from all revenue sources exceeding
> the value of 10 mills of ad valorem taxes for that county or
> city school system.

**Fact:** § 16-13-364(c)-(e), stacking, data year, special education priority

> (c) A student shall generate funding for each weight
> for which that student qualifies.
> (d) Funding allocations made pursuant to this section

> are based on data collected for an LEA during the immediately
> preceding school year and reported to the department pursuant
> to Section 16-13-363.
> (e) When making future funding decisions, priority
> shall be given to the special education weight in order to
> meet the federal maintenance of effort requirements under the
> Individuals with Disabilities Education Act 20 U.S.C. § 1400
> et seq.

**Fact:** § 16-13-365(a)-(b), accountability plans

> (a) Each LEA shall produce an accountability plan and
> report that:
> (1) Establishes goals for the achievement of qualifying
> students in weighted categories. These goals shall be in
> alignment with the student achievement goals established in
> Alabama's plan under the Every Student Succeeds Act (ESSA) or
> its successors, and guidance provided by the department;
> (2) Describes the LEA's planned expenditures at the
> system and school level for student groups receiving weighted
> allocations through the RAISE Fund; and
> (3) Provides an analysis on the previous years progress
> on student groups receiving weighted allocations through the
> RAISE Fund and any needed revisions to spending. This will
> begin for the Fiscal Year 2027 budget.
> (b) The report required by this section must be
> submitted to the department by November 1, 2026, and each
> November 1 thereafter until the unified application created
> pursuant to Section 16-13-368 is implemented. Beginning no
> later than the 2028-2029 school year, the report shall be

> submitted using the unified application created pursuant to
> Section 16-13-368. Prior to the unified application becoming
> available, the department shall provide an accountability plan
> and report format for LEAs to submit information outlined in
> this section.

**Fact:** § 16-13-365(c), report card reporting

> (c) The department shall add a section to the
> department's Education Report Card website established
> pursuant to Chapter 6C of Title 16, Code of Alabama 1975,
> where additional funding for each student group that receives
> a weighted allocation through the RAISE Fund is reported
> alongside the academic outcomes of students from those groups
> on state summative assessments. This section shall be added to
> the department's Education Report Cards for the state, every
> LEA, and every school. The following should be reported:
> (1) Academic outcomes shall be disaggregated by each
> student group that receives a weighted allocation through the
> RAISE Act and include both academic achievement and growth on
> state summative assessments.
> (2) Total and per-pupil funding disaggregated by each
> student group that receives a weighted allocation through the
> RAISE Act.

**Fact:** § 16-13-366, RAISE Act Review Committee

> (a) By January 1, 2028, the Legislature shall establish
> the RAISE Act Review Committee to review the overall progress
> of the RAISE Act and make recommendations for continuous
> improvement.
> (b) The committee shall be led by the Chair of the
> Senate Finance and Taxation Education Committee and the Chair

> of the House Ways and Means Education Committee.
> (c) The membership of the committee shall include the
> following:
> (1) The Governor, or his or her designee.
> (2) The State Superintendent of Education, or his or
> her designee.
> (3) The Director of Finance, or his or her designee.
> (4) The Chair of the Senate Finance and Taxation
> Education Committee.
> (5) The Chair of the House Ways and Means Education
> Committee.
> (6) The Chair of the Senate Education Policy Committee.
> (7) The Chair of the House Education Policy Committee.
> (8) One member of the Senate, appointed by the
> President Pro Tempore of the Senate.
> (9) One member of the Senate, appointed by the Minority
> Leader of the Senate.
> (10) One member of the House of Representatives,
> appointed by the Speaker of the House of Representatives.
> (11) One member of the House of Representatives,
> appointed by the Minority Leader of the House of
> Representatives.
> (d) The RAISE Act Review Committee shall meet at least
> one time per year before November 1 and shall regularly review
> the RAISE base funding factor and weighted allocations, review
> the academic data from each student group targeted through
> weighted allocations at the state and LEA levels to determine
> the effectiveness of the RAISE program, and identify any

> needed revisions for continuous improvement to the RAISE Act.
> (e) The RAISE Act Review Committee shall prepare an
> annual report on the RAISE Act and shall provide the report,
> on or before November 1 of each year, to the Governor, the
> State Board of Education, the Senate Finance and Taxation
> Education Committee, the House Ways and Means Education
> Committee, the Senate Education Policy Committee, and the
> House Education Policy Committee, and the public. The report
> must include a review of academic achievement and growth data
> from each student group targeted through weighted allocations
> at the state and LEA levels and recommendations on needed
> revisions to the RAISE Act. ACES may provide research and
> analysis to support the work of the committee.

**Fact:** § 16-13-367(a)-(c), Accountability and Implementation Board

> (a) By July 1, 2028, the Legislature shall establish
> the RAISE Act Accountability and Implementation Board to
> establish a hearing process to monitor the progress of LEAs
> and schools to ensure that RAISE Act funds are spent
> effectively and hold them accountable for results.
> (b) The RAISE Act Accountability and Implementation
> Board shall be led by the Chair of the Senate Finance and
> Taxation Education Committee and the Chair of the House Ways
> and Means Education Committee.
> (c) The membership of the RAISE Act Accountability and
> Implementation Board shall include the following:
> (1) The Governor, or his or her designee.
> (2) The State Superintendent of Education.
> (3) The Chair of the Senate Finance and Taxation

> Education Committee.
> (4) The Chair of the House Ways and Means Education
> Committee.
> (5) The Chair of the Senate Education Policy Committee.
> (6) The Chair of the House Education Policy Committee.
> (7) One member with school turnaround experience and/or
> education policy experience appointed by the President Pro
> Tempore of the Senate.
> (8) One member with school turnaround experience and/or
> education policy experience appointed by the Minority Leader
> of the Senate.
> (9) One member with school turnaround experience and/or
> education policy experience appointed by the Speaker of the
> House of Representatives.
> (10) One member with school turnaround experience
> and/or education policy experience appointed by the Minority
> Leader of the House of Representatives.
> (11) Two members of the Office of School Improvement
> team appointed by the State Superintendent.
> (12) One member with experience in the charter school
> sector appointed by the Governor.
> (13) Two members with school turnaround experience
> and/or education policy experience appointed by the Governor.

**Fact:** § 16-13-367(d)-(h), monitoring, hearings, corrective action

> (d) If a member no longer meets the qualifications for
> the member's position on the board, then the member's position
> on the board is vacated and replaced by the appropriate
> appointing authority.
> (e) With the support of the department, the board shall

> annually monitor progress of LEAs and schools, and review and
> provide feedback on accountability plan and reports submitted
> pursuant to Section 16-13-365.
> (f) By July 1, 2030, the department shall propose a
> hearing process to determine if RAISE Act funds are being used
> by LEAs to adequately improve student outcomes for student
> groups identified in this act. The hearing proposal shall
> include the process, timeline, and metrics used to determine
> adequate progress of LEAs. The RAISE Act Accountability and
> Implementation Board shall approve or amend the proposed
> hearing process.
> (g) By July 1, 2033, at the end of a five-year period,
> the department shall identify LEAs, or individual schools
> under the jurisdiction of the LEA, that have not made adequate
> progress in reaching the goals of achievement established
> pursuant to Section 16-13-365, and shall recommend them for a
> hearing before the RAISE Act Accountability and Implementation
> Board. The RAISE Act Accountability and Implementation Board
> shall approve or amend the department's list of recommended
> LEAs. With the support of the department, the RAISE Act
> Accountability and Implementation Board shall then hold the
> hearings.
> (h) Following any hearings, the department shall
> recommend corrective action for LEAs or individual schools
> under the jurisdiction of the LEAs. The RAISE Act
> Accountability and Implementation Board shall approve or amend
> any proposed corrective action. Corrective action may include,
> but not be limited to, the loss of autonomy to make budgeting

> decisions with RAISE Fund allocations; state academic
> intervention; and/or other relevant academic interventions,
> such as those included in the Alabama Numeracy Act in Section
> 16-6H-12.

**Fact:** § 16-13-368, unified application and audit

> (a) The department shall develop, with the support of
> an external partner with expertise in streamlining state and
> federal funding, a unified application that aligns policy
> priorities, planning, and budgeting in one application. The
> unified application shall streamline applications and
> reporting for all state and federal funding programs away from
> multiple plans, applications, budgets, and reports into a
> single application. The unified application shall be
> operational for the 2028-2029 budget cycle.
> (b) In implementing the unified application, the
> department shall do all of the following:
> (1) Set state priorities for funding that focus on
> achieving key improvements for students and student outcomes.
> (2) Align grants to support each spending priority,
> maximize dollars leveraged for student outcomes, and eliminate
> redundancies.
> (3) Design an application process that meets state and
> federal compliance requirements and ensures spending is
> aligned with state priorities.
> (4) Support LEAs to build a strong plan for student
> learning and federal grant spending and articulate adequate
> achievement and growth goals for students.
> (5) Review applications against a set of criteria for

> plan approval and discretionary awards.
> (6) Approve and allocate funding that supports a clear
> set of plans to support student achievement.
> (c) As part of the development of the unified
> application, the State Superintendent, with the support of an
> external partner, shall conduct an audit to identify
> out-of-date, unnecessary, or otherwise burdensome state laws,
> regulations, reporting requirements, and processes that apply
> to public schools. The audit shall include considerations and
> recommendations from school and system leaders, educators,
> advocates, and families. The State Superintendent shall file a
> report with the Governor, Legislature, and the public by
> November 1, 2026, outlining the findings of the review and
> recommendations for corrective actions, including executive
> orders, statutory changes, or regulatory reforms to empower
> schools, reduce bureaucracy, and improve student achievement.
> (d) Beginning June 1, 2025, the department shall
> complete the following actions:
> (1) Hire an external partner to support the audit and
> development of the uniform application.
> (2) Launch the audit established in subsection (c) and
> the development of the uniform application.
> (e) During the 2027-2028 school year, the department
> shall complete the following actions:
> (1) Complete the development of the unified application
> no later than February 2028, to allow LEAs to be able to use
> the unified application for strategic and financial planning
> for the 2028-2029 school year.

> (2) Develop and launch professional learning about the
> unified application no later than February 2028.
> (f) LEAs shall use the unified application to plan
> their system's budget beginning with the 2028-2029 school

**Fact:** Section 2, effective date

> Section 2. This act shall become effective on June 1,
> 2025.

### A3. Education Trust Fund appropriations act for FY 2027, House Bill (H.B.) 238 of the 2026 Regular Session, Act 2026-380

- Type: public act (enrolled text)
- Issuing body: Alabama Legislature
- Date: 2026; effective October 1, 2026
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB238-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Section 3, item 14 (Local Boards of Education) and item 15; Sections 11, 12, 25
- File: hb238-enr.txt
- Note: Act number from ALSDE (A5) and the legislative comparison sheet. This is the source for every FY 2027 rate.

**Fact:** Fiscal year the act covers

> To make appropriations for the support, maintenance and
> development of public education in Alabama, for debt service,
> and for capital outlay for the fiscal year ending September
> 30, 2027.

**Fact:** Foundation Program line and $15 hourly floor

> (a) Foundation Program 4,980,632,098 966,148,885 5,946,780,983
> These funds shall be allocated to each LEA with the requirement that each step
> of each salary schedule for each class and type of employee provides an hourly
> rate of not less than $15 per hour, based upon the number of contract days and
> number of hours per day required by the job description for that class and
> type of employee.

**Fact:** Transportation line, leave rate, bus replacement plan

> (b) Transportation Program 586,223,642 586,223,642
> The rate per day for two personal days and five sick days for transportation
> personnel shall be $50. The State Department of Education shall develop a plan
> to fund and replace school buses that have been in service for more than ten
> years. The plan shall take into consideration the age and mileage of eligible
> buses and the number of eligible buses that run morning and afternoon routes.
> The Department shall provide a copy of the plan to the Chair of the House Ways
> and Means-Education Committee, the Chair of the Senate Committee on Finance
> and Taxation-Education, the Finance Director, and the Legislative Fiscal
> Officer by the 5th legislative day of the 2027 Regular Session.

**Fact:** Public School Fund $215,000,000 and waiver language

> (c) Endowment Interest Program-Public
> School Fund, Estimated
> 532,864 532,864
> (d) Public School Fund, Estimated 215,000,000 215,000,000
> Notwithstanding Section 16-13-234, Code of Alabama 1975, the local boards of
> education shall request waivers to spend Public School Funds appropriated in
> this Act, after the payment of pledged debt service or obligated capital
> projects, for other operating expenses.

**Fact:** School nurses line and allocation basis

> (f) School Nurses Program 96,448,015 96,448,015

> To be distributed so that each school system shall receive one nurse and an
> additional nurse or fractions of a nursing allocation based upon the average
> daily membership during the first 20 scholastic days after Labor Day of the
> preceding school year. It is the intent of the Legislature to provide funding
> to allow each school to have a school nurse by fiscal year 2029. The School
> Nurses Program shall use the following salary matrix to determine nursing
> salaries, based on 187 contract days, with school nurses paid based upon their
> years of public-school nurse experience and highest degree earned. The pay of
> any part-time employee shall conform to the pro-rata share of the following
> matrix:

**Fact:** Technology line (district technology director)

> (g) Information Technology Services
> Program
> 23,779,178 23,779,178
> The above appropriation shall be expended by local school systems towards the
> position of a District Technology Director that meets the job description and
> qualifications established by Section 16-22-20, Code of Alabama 1975.

**Fact:** Career technical operations and maintenance; start-up charter schools

> (h) Career Tech Operations and
> Maintenance
> 10,000,000 10,000,000
> (i) Start-up Charter Schools 2,000,000 2,000,000
> The above appropriation includes funds for start-up and/or conversion of
> public charter schools which shall be funded at Foundation Program cost per
> unit in the same manner as other public K-12 schools.

**Fact:** Math and science teacher program (the comparison sheet calls it the TEAMS Salary Matrix)

> (j) Math and Science Teacher Program 81,000,000 81,000,000

> To be distributed to school systems based on the provisions of Article 15
> of Chapter 13 of Title 16 of the Code of Alabama 1975. The Math and Science
> Teacher Program shall use the following salary matrix to determine the
> salaries of qualified math and science teachers, based on 189 contract days.
> In addition to the following salaries, qualified math and science teachers
> employed in hard-to-staff schools shall receive an additional $5,000 stipend.

**Fact:** Parental leave

> (k) Parental Leave 9,600,000 9,600,000
> The Alabama State Department of Education will reimburse each LEA for each day
> of approved leave pursuant to Code of Alabama 1975, §41-22-6, based on the
> daily substitute teacher rate specified in the annual education budget.

**Fact:** RAISE line: Education Trust Fund, other funds, total

> (l) RAISE Act Program 58,000,000 133,000,000 191,000,000

**Fact:** RAISE floor (FY 2026 base year) and Base Funding Factor

> To be distributed to school systems pursuant to Section 16-13-362, Code of
> Alabama 1975. In fiscal year 2027, if any LEA has a poverty, English language
> learner, or gifted student group whose calculated weighted allocation below is
> less than the LEA’s allocation through the relevant grant programs
> consolidated into the RAISE Fund (Local Boards At-Risk, English Learners Grant
> Program, Gifted Students Program), then they shall receive the same amount of
> funding as they did in fiscal year 2026. The RAISE Act Program allocations to
> school systems for fiscal year 2027 shall be based on a Base Funding Factor of
> $7,829 per student and the following weights:

**Fact:** Weights: poverty and special education

> Student Group: Weighted Allocation:
> Students in Poverty 2.75%

**Fact:** Weights: special education tier 3 exceptionalities, English learners, gifted, charter

> Orthopedic Impairment, Visual
> Impairment, Deaf-Blindness,
> Traumatic Brain Injury
> English Language Learners 7% with 10% for concentrated (over
> 9% ADM)
> Gifted Students 4.75% (5% ADM)
> Charter School Students attending
> an eligible charter school
> physically located in school
> system with a B, C, D, or F grade
> on the latest Alabama Education
> Report Card pursuant to Chapter
> 6C, Title 16, Code of Alabama

> 2%

**Fact:** Special education teacher stipend

> (m) Special Education Teacher Stipend 7,904,000 7,904,000
> The above appropriation includes funds to pay salary supplements of $1,200 and
> related benefit costs for each classroom Special Education Teacher, including
> the Alabama Institute for Deaf and Blind and the Youth Services School
> District.

**Fact:** Sources of funds for Local Boards of Education

> (1) ETF 5,716,636,933
> (2) ETF-Transfer 139,000,000
> (3) Federal and Local Funds 966,148,885
> (4) Public School Fund, Estimated 215,532,864
> (5) RAISE Fund 133,000,000

**Fact:** Local Boards total

> Trust Fund Total Education, State Board of Local
> Boards of Education
> 5,855,636,933 Page 33
> Other Funds 1,314,681,749 Total
> 7,170,318,682

**Fact:** Grade divisors for 2026-2027 and flexibility in unit placement

> Foundation Program calculations for fiscal year 2026-2027 are based on the funding
> divisors set forth below. Units earned under the Foundation Program shall be
> employed as regular classroom teachers and assigned by the local board of education.
> The divisors listed below shall not serve to prescribe pupil-teacher ratios. It is
> the intent of the Legislature that local boards of education have flexibility in
> determining where reductions are made. Any reductions made using flexibility of
> state units must comply with federal comparability and supplanting guidelines. Each
> district will submit an application for approval by the State Superintendent as to
> the unit allocation adjustments requested.
> Grades K-3: 14.25

**Fact:** Grade divisors, continued

> Grades K-3: 14.25
> Grades 4-6: 20.06
> Grades 7-8: 19.34
> Grades 9-12: 17.95

**Fact:** Salary matrix, 187 contract days (all rows)

> The Foundation Program shall use the following salary matrix to determine the cost
> of instructional salaries, based on 187 contract days, and any part-time contract
> shall conform to the pro-rata share of the following matrix:
> Years
> Experience
> BS MS 6Y DO ND
> 0 48,552 52,913 57,055 61,195 48,552
> 1 48,552 52,913 57,055 61,195 48,552
> 2 48,552 52,913 57,055 61,195 48,552
> 3 50,609 58,200 62,755 67,317 50,609
> 4 50,609 58,200 62,755 67,317 50,609
> 5 50,609 58,200 62,755 67,317 50,609

> 6 52,828 60,750 65,522 70,259 52,828
> 7 52,828 60,750 65,522 70,259 52,828
> 8 52,828 60,750 65,522 70,259 52,828
> 9 54,424 62,586 67,501 72,382 54,424
> 10 54,966 63,211 68,175 73,105 54,966
> 11 55,517 63,843 68,857 73,835 55,517
> 12 56,072 64,482 69,545 74,574 56,072
> 13 56,633 65,125 70,242 75,319 56,633
> 14 57,199 65,777 70,943 76,073 57,199
> 15 57,771 66,436 71,653 76,834 57,771

> 16 58,349 67,099 72,369 77,602 58,349
> 17 58,932 67,770 73,094 78,378 58,932
> 18 59,522 68,448 73,825 79,161 59,522
> 19 60,116 69,132 74,564 79,952 60,116
> 20 60,718 69,824 75,308 80,753 60,718
> 21 61,325 70,522 76,062 81,561 61,325
> 22 61,938 71,228 76,821 82,376 61,938
> 23 62,557 71,939 77,590 83,199 62,557
> 24 63,183 72,659 78,366 84,031 63,183
> 25 63,815 73,385 79,149 84,872 63,815

> 26 64,452 74,119 79,941 85,720 64,452
> 27 65,098 74,860 80,741 86,578 65,098
> 28 65,749 75,609 81,547 87,443 65,749
> 29 66,407 76,365 82,363 88,318 66,407
> 30 67,070 77,129 83,187 89,202 67,070
> 31 67,741 77,900 84,019 90,092 67,741
> 32 68,419 78,679 84,859 90,994 68,419
> 33 69,102 79,466 85,708 91,905 69,102
> 34 69,793 80,260 86,565 92,824 69,793
> 35 70,492 81,063 87,430 93,751 70,492

**Fact:** No 1% salary appropriation; leave rate, retirement rates, health insurance rate

> Notwithstanding Section 16-13-231.1(d), Code of Alabama 1975, there shall not be an
> appropriation for the 1% over the total cost of instructional salaries for the
> Foundation Program as calculated by the State Minimum Salary Schedule for the fiscal
> year beginning October 1, 2026. For "Fringe Benefits" the rate per day for two
> personal days and five sick days (for units earned in the Foundation Program) shall
> be $120. The Teachers' Retirement System employer rate shall be 14.66% of salaries
> for Tier I members and 13.70% of salaries for Tier II members. The Public Education
> Employees' Health Insurance Program (PEEHIP) rate shall be $1,048 per month for each
> full-time employee. As funds are appropriated, the appropriation herein shall
> include funds to pay for substitute support employees for each day a support
> employee is absent.

**Fact:** Classroom instructional support rates

> For "Classroom Instructional Support," the uniform amounts used in determining the
> Foundation Program allowance for classroom instructional support shall be: (1)
> textbooks or digital resources at $100.00 per pupil in average daily membership
> during the first 20 scholastic days after Labor Day of the preceding school year;
> (2) classroom materials and supplies at $1,000.00 per unit earned in the Foundation
> Program; (3) technology at $500.00 per unit earned in the Foundation Program; (4)
> professional development at $100.00 per unit earned in the Foundation Program; and
> (5) library enhancement at $157.72 per unit earned in the Foundation Program. 100%
> of funds allocated for classroom materials and supplies shall be used for

> in-classroom expenses. Funds for classroom materials and supplies shall not be used
> to maintain, repair, or replace technology equipment or devices, or other
> instructional material that is mandated by the State Department of Education, and is
> used in the classroom to provide instruction to students. Funds allocated for

**Fact:** Instructional support unit extensions and local budgeting

> instructional support units to meet Advanced Education standards may be used for
> principals, assistant principals, counselors, and librarians as calculated by the
> State Department of Education and assigned to the schools where such units are
> earned. An instructional support unit earned for a principal shall be increased by
> .31 for elementary schools, .35 for middle schools, and .45 for secondary schools
> and unit schools. For assistant principals, an instructional support unit earned
> shall be 0.5 FTE for elementary schools with an ADM of 300-499.99 and 1.0 FTE for
> middle schools with an ADM of 300-499.99. An instructional support unit earned for a
> counselor shall be increased by .03 for secondary schools and unit schools. The
> budgeting and expenditure of funds in the Foundation Program at the local level
> shall be determined and made by the local board of education in accordance with
> rules and regulations of the State Board of Education and all laws governing such
> school budgets and expenditures.

**Fact:** Section 11 flexibility; Section 12 redirecting other current expense

> Section 11. Local boards of education may exercise
> flexibility among line item expenditures, not to create a
> reduction of earned teacher units and/or local board of
> education support personnel.
> Section 12. The State Superintendent of Education may
> approve a request by a local board of education for
> redirecting Other Current Expense funds designated for
> pass-through calculations to their local Child Nutrition
> Program if the redirected funds do not prevent the Child
> Nutrition Program of that local board of education from
> maintaining a one-month fund balance.

**Fact:** Section 25, effective date

> Section 25. This act shall become effective on October
> 1, 2026.

Smaller lines that sit under the State Department of Education (item 15), FY 2027.

**Fact:** Numeracy Act

> a. Alabama Numeracy Act 114,000,000

**Fact:** Alabama Reading Initiative

> (4) Alabama Reading Initiative -
> Operations and Maintenance
> 151,950,000

**Fact:** K-3 reading coaches

> a. K-3 Reading Coaches 36,800,000

**Fact:** High needs special education grants

> (13) High Needs Special Education
> Grant Program
> 14,000,000
> To provide grants to school districts for services for students or groups of
> students for special education and related services that are unduly
> expensive, extraordinary and/or beyond routine.

**Fact:** Department at-risk line (a different line from the former Local Boards At-Risk allocation)

> (15) Local School and School System
> Academic and Financial
> Improvement Program (At-Risk)
> 5,608,367

### A4. Education Trust Fund appropriations act for FY 2026, S.B. 112 of the 2025 Regular Session, Act 2025-270

- Type: public act (enrolled text)
- Issuing body: Alabama Legislature
- Date: 2025
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2025RS/SB112-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Section 3, item 14 (Local Boards of Education) and item 15
- File: a-sb112-enr.txt
- Note: Act number from the fiscal note (A10) and A6. Source for every FY 2026 rate.

**Fact:** Foundation Program line

> (a) Foundation Program 4,783,327,848 914,359,036 5,697,686,884

**Fact:** Transportation line

> (b) Transportation Program 478,530,921 478,530,921

**Fact:** Public School Fund line

> (d) Public School Fund, Estimated 215,000,000 215,000,000
> Notwithstanding Section 16-13-234, Code of Alabama 1975, the local boards of
> education shall request waivers to spend Public School Funds appropriated in
> this Act, after the payment of pledged debt service or obligated capital
> projects, for other operating expenses.

**Fact:** School nurses line

> (f) School Nurses Program 89,556,877 89,556,877

**Fact:** Career technical operations and maintenance; current units (start-up charters)

> (h) Career Tech Operations and
> Maintenance
> 10,000,000 10,000,000
> (i) Current Units 2,000,000 2,000,000
> The above appropriation includes funds for start-up and/or conversion of
> public charter schools which shall be funded at Foundation Program cost per
> unit in the same manner as other public K-12 schools.

**Fact:** Math and science teacher program

> (j) Math and Science Teacher Program 72,000,000 72,000,000

**Fact:** Parental leave

> (k) Parental Leave 9,600,000 9,600,000

**Fact:** RAISE line

> (l) RAISE Act Program 58,000,000 108,000,000 166,000,000

**Fact:** RAISE floor (FY 2025 base year) and Base Funding Factor

> To be distributed to school systems based on the provisions of House Bill 533
> or Senate Bill 305 of the 2025 Regular Session of the Legislature or similar
> act of the legislature. In Fiscal Year 2026, if any LEA has a poverty, English
> language learner, or gifted student group whose calculated weighted allocation
> below is less than the LEA’s allocation through the relevant grant programs
> consolidated into the RAISE Fund (Local Boards At-Risk, English Learners Grant
> Program, Gifted Students Program), then they shall receive the same amount of
> funding as they did in Fiscal Year 2025. The RAISE Act Program allocations to
> school systems for fiscal year 2026 shall be based a Base Funding Factor of
> $7,547 per student and the following weights:

**Fact:** FY 2026 weights: poverty and special education tiers 1 and 2

> Student Group: Weighted Allocation:
> Students in Poverty 2.25%
> Special Education:
> Tier 1: Specific Learning
> Disability, Speech/Language
> Impairment, Other Health
> Impairment
> 2%
> Tier 2: Autism Spectrum Disorder,
> Intellectual Disability,
> Developmental Disability, Multiple
> Disabilities
> 10%

**Fact:** FY 2026 weights: special education tier 3

> Tier 3: Emotional Disturbance or
> Disability, Hearing Impairment,
> Orthopedic Impairment, Visual
> Impairment, Deaf-Blindness,
> Traumatic Brain Injury
> 75%

**Fact:** FY 2026 weights: English learners, gifted, charter condition

> English Language Learners 7% with 10% for concentrated (over
> 9% ADM)
> Gifted Students 4.5% (5% ADM)
> Charter School Students attending
> an eligible charter school
> physically located in school
> system with a B, C, D, or F grade
> on the latest Alabama Education
> Report Card pursuant to Chapter
> 6C, Title 16, Code of Alabama

> 2%

**Fact:** Special education teacher stipend

> (m) Special Education Teacher Stipend 7,904,000 7,904,000
> The above appropriation includes funds to pay salary supplements of $1,200 and
> related benefit costs for each classroom Special Education Teacher, including
> the Alabama Institute for Deaf and Blind and the Youth Services School
> District.

**Fact:** FY 2026 grade divisors

> Grades K-3: 14.25
> Grades 4-6: 20.06
> Grades 7-8: 19.70
> Grades 9-12: 17.95

**Fact:** FY 2026 leave, retirement and health insurance rates

> be $120. The Teachers' Retirement System employer rate shall be 14.57% of salaries
> for Tier I members and 13.61% of salaries for Tier II members. The Public Education
> Employees' Health Insurance Program (PEEHIP) rate shall be $904 per month for each
> full-time employee. As funds are appropriated, the appropriation herein shall

**Fact:** FY 2026 Numeracy Act

> a. Alabama Numeracy Act 95,000,000

**Fact:** FY 2026 Alabama Reading Initiative

> (4) Alabama Reading Initiative -
> Operations and Maintenance
> 151,950,000

**Fact:** FY 2026 K-3 reading coaches

> a. K-3 Reading Coaches 36,800,000

**Fact:** FY 2026 high needs special education grants

> (13) High Needs Special Education
> Grant Program
> 14,000,000

**Fact:** FY 2026 Department at-risk line

> Improvement Program (At-Risk)
> 5,558,367

### A5. Updated RAISE Act Guide and FY 2027 Allocations (memorandum FY26-3027, revised)

- Type: agency document
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: May 28, 2026
- URL: https://www.alabamaachieves.org/memos/fy26-3027-updated-raise-act-guide-and-fy-2027-allocations/
- Accessed: 2026-12-27
- Pinpoint: pages 1-3
- File: alsde-raise-memo-2026-05-28.txt

**Fact:** Act numbers, codification, what counts as the guide

> Act 2025-257 established the Renewing Alabama’s Investment in Student Excellence
> (RAISE) Act. The RAISE Act established a process to provide additional funding for public
> K-12 schools to address the educational needs of specific student populations and improve
> their outcomes. The RAISE Act has been codified in §16-13-360 to §16-13-368 of the Code
> of Alabama (1975). This memorandum as well as memorandum FY25-3034 and all
> future memoranda on this topic serve as the Alabama State Department of
> Education’s RAISE Act Guide.

**Fact:** Data year and appropriations act

> Utilizing the official October 2025 student data collection, school systems will receive
> funding based on weighted allocations for each qualifying student. The qualifying student
> categories and the percentage multipliers are established annually as part of the Education
> Trust Fund (ETF) appropriations. The FY 2027 ETF appropriations are in Act 2026-380.
> These RAISE Act funds are in addition to the Foundation Program funding.

**Fact:** Flexibility and no carryover

> The RAISE Act allows flexibility across student groups in order to best serve students with
> the greatest needs. To collect information for reporting purposes, the Department has
> created a Flexibility Form to be used if your school system chooses to flex 10% or more of
> the funds between categories. The Flexibility Form will be sent through DocuSign as part of
> the normal Budget process. Due to the flexibility option, RAISE Act funds will not be eligible
> for carryover.

**Fact:** Accountability plan due date and Department form

> The RAISE Act also requires Local Education Agencies (LEAs) to submit a RAISE Act
> Accountability Plan and Report to the Department on or before November 1, 2026. This
> Plan and Report must establish goals for the achievement of the student groups receiving
> weighted allocations through the RAISE Fund that are in alignment with the student
> achievement goals established in Alabama’s plan under the Every Student Succeeds
> Act (ESSA) or its successors and any previous guidance provided by the Department. The
> Plan and Report must also describe the LEA’s planned expenditures at the system and
> school level for the student groups receiving weighted allocations through the RAISE Fund
> and provide an analysis on the previous year’s progress of those student groups. The
> Department will provide a RAISE Act Accountability Plan and Report Form to LEAs to use
> in compliance with this section on or before October 1, 2026.

### A6. RAISE Act Preliminary Guidance and Fiscal Year (FY) 2026 Allocations (memorandum FY25-3034)

- Type: agency document
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: June 10, 2025
- URL: https://www.alabamaachieves.org/wp-content/uploads/2025/06/StateSuperIn_Memos_20250611_FY25-3034-RAISE-Act-Preliminary-Guidance-and-Fiscal-Year-2026-Allocations_v1.0.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 1-2
- File: a-3034.txt

**Fact:** Data year and source of weights

> Utilizing the official October 2024 student data collection, school systems will receive funding
> based on weighted allocations for each qualifying student. The qualifying student categories
> and the percentage multipliers are established in Act 2025-270 as part of the Education Trust
> Fund (ETF) appropriations. These RAISE Act funds are in addition to the Foundation Program
> funding.

**Fact:** Gifted, ELL and At-Risk line items not funded in FY 2026

> As you plan your FY 2026 budget, please note that At-Risk, Gifted, and ELL allocations
> historically funded through specific line items in the ETF appropriation have not been funded
> for the current year. If your school system intends to continue programs previously funded
> through these ETF line items (fund sources 1410, 1275, and 1252), those expenditures should
> be budgeted in the RAISE Act program fund source or another appropriate fund source.

### A7. RAISE Act Allocations, Fund Source 1140, FY 2027 (attachment to A5)

- Type: agency document
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: May 28, 2026
- URL: https://www.alabamaachieves.org/memos/fy26-3027-updated-raise-act-guide-and-fy-2027-allocations/
- Accessed: 2026-12-27
- Pinpoint: district table rows
- File: a-raise27-rows.txt
- Note: Columns: code | system | poverty | special education | ELL (English language learners) | gifted | charter | total | tier I | tier II | tier III. A "0 1,952,905" cell is charter 0 and the total. Each row was checked: the categories add to the printed total.

**Fact:** Column headings

> Code System Poverty | Education ELL Gifted Charter Total  | Tier I Tier II Tier III

**Fact:** FY 2027 row, Blount County

> 005  | Blount County  | 808,227  | 654,309  | 351,287  | 139,082  | 0 1,952,905  | 181,046  | 232,521  | 240,742

**Fact:** FY 2027 row, Choctaw County

> 012  | Choctaw County  | 173,530  | 65,764  | 2,192  | 18,222  | 0 259,708  | 15,658  | 38,362  | 11,744

**Fact:** FY 2027 row, Perry County

> 053  | Perry County  | 148,555  | 54,217  | 0 14,131  | 0 216,903  | 17,420  | 25,053  | 11,744

**Fact:** FY 2027 row, Birmingham City

> 114  | Birmingham City  | 3,548,533  | 1,235,416  | 1,597,899  | 370,390  | 0 6,752,238  | 357,002  | 631,800  | 246,614

**Fact:** FY 2027 row, Mountain Brook City

> 175  | Mountain Brook City  | 23,898  | 248,571  | 3,836  | 82,557  | 0 358,862  | 88,859  | 89,251  | 70,461

**Fact:** FY 2027 row, Russellville City

> 189  | Russellville City  | 362,992  | 157,951  | 734,360  | 47,228  | 0 1,302,531  | 40,124  | 88,468  | 29,359

Arithmetic from the saved rows (not a quote): 155 rows add to $190,543,862, against the $191,000,000 appropriation line.

### A8. RAISE Act Allocations, Fund Source 1140, FY 2026 (attachment to A6)

- Type: agency document
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: June 10, 2025
- URL: same PDF as A6
- Accessed: 2026-12-27
- Pinpoint: district table rows, pages 3-7
- File: a-raise26-rows.txt
- Note: In the extracted text the first two money cells are swapped. Read each row as: poverty = second number, special education = first number, then ELL, gifted, charter, total, tiers I-III. Verified against the page image and the tier sums.

**Fact:** FY 2026 row, Blount County

> 005  | Blount County  | $ 549,724 | 640,174 | $ 342,332 | $ 124,153 | $ - | $ 1,656,383 | $ 136,148 | $ 232,448 | $ 181,128 | $

**Fact:** FY 2026 row, Choctaw County

> 012  | Choctaw County  | $ 75,470 | 131,261 | $ 2,641 | $ 16,473 | $ - | $ 225,845 | $ 12,830 | $ 39,999 | $ 22,641 | $

**Fact:** FY 2026 row, Perry County

> 053  | Perry County  | $ 25,509 | 119,205 | $ - | $ 13,108 | $ - | $ 157,822 | $ 10,415 | $ 15,094 | $ - | $

**Fact:** FY 2026 row, Birmingham City

> 114  | Birmingham City  | $ 1,180,427 | 2,805,220 | $ 1,543,362 | $ 334,297 | $ - | $ 5,863,306 | $ 269,126 | $ 599,987 | $ 311,314 | $

**Fact:** FY 2026 row, Mountain Brook City

> 175  | Mountain Brook City  | $ 213,279 | 20,092 | $ 4,755 | $ 74,057 | $ - | $ 312,183 | $ 75,923 | $ 80,753 | $ 56,603 | $

**Fact:** FY 2026 row, Russellville City

> 189  | Russellville City  | $ 136,147 | 260,655 | $ 701,116 | $ 43,046 | $ - | $ 1,140,964 | $ 28,980 | $ 84,526 | $ 22,641 | $

Arithmetic (not a quote): 153 rows add to $164,024,728, against the $166,000,000 appropriation line.

### A9. Transfer into the RAISE Fund for FY 2025, S.B. 111 of the 2025 Regular Session, Act 2025-260

- Type: public act (enrolled text)
- Issuing body: Alabama Legislature
- Date: 2025
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2025RS/SB111-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Sections 1-3
- File: a-sb111-enr.txt
- Note: Act number from the enacted fiscal note, https://alaleg.gov/files/pdf/SearchableInstruments/2025RS/FiscalNotes/FN-XDSD5E7-5.pdf (file a-fn-sb111.txt).

**Fact:** $375,000,000 one-time transfer

> Section 1. Notwithstanding Section 29-9-4, Code of
> Alabama 1975, during the fiscal year ending September 30,
> 2025, $375,000,000 is transferred from the Educational
> Opportunities Reserve Fund to the Renewing Alabama's
> Investment in Student Excellence (RAISE) Fund established by
> House Bill 533 or Senate Bill 305 of the 2025 Regular Session,
> or other act of the Legislature, to provide initial funding to
> implement the RAISE Act. The provisions of this section are
> only effective if House Bill 533 or Senate Bill 305 of the
> 2025 Regular Session is enacted.

### A10. Fiscal note, S.B. 112 as enacted

- Type: agency document (Legislative Services Agency)
- Issuing body: Legislative Services Agency
- Date: July 9, 2025
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2025RS/FiscalNotes/FN-L5VBNAW-5.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1
- File: a-fn-sb112.txt

**Fact:** S.B. 112 is Act 2025-270

> Senate Bill 112 (Act 2025-270) as enacted appropriates $9,891,823,803 from the Education
> Trust Fund (ETF) to various state agencies, entities, institutions, and public schools for the
> support, maintenance, and development of public education in Alabama for the fiscal year
> ending September 30, 2026.

### A11. Fiscal note, S.B. 111 as enacted

- Type: agency document (Legislative Services Agency)
- Issuing body: Legislative Services Agency
- Date: July 9, 2025
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2025RS/FiscalNotes/FN-XDSD5E7-5.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1
- File: a-fn-sb111.txt

**Fact:** S.B. 111 is Act 2025-260

> Senate Bill 111 (Act 2025-260) as enacted makes the following transfers from the Educational
> Opportunities Reserve Fund during the 2025 fiscal year:

### A12. Transfer into the RAISE Fund for FY 2026, H.B. 237 of the 2026 Regular Session

- Type: public act (enrolled text)
- Issuing body: Alabama Legislature
- Date: 2026
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB237-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Sections 1-3
- File: a-hb237-enr.txt
- Note: Act number not seen. The enrolled file does not show the Governor's signature.

**Fact:** $399,150,000 one-time transfer

> Section 1. Notwithstanding Section 29-9-4, Code of
> Alabama 1975, during the fiscal year ending September 30, 2026,
> $399,150,000 is transferred from the Educational Opportunities
> Reserve Fund to the Renewing Alabama's Investment in Student
> Excellence (RAISE) Fund established in Section 16-13-362, Code
> of Alabama 1975, to be available for appropriation and used to
> provide for the continuation and expansion of the Renewing
> Alabama's Investment in Student Excellence (RAISE) Act pursuant
> to Article 16, Chapter 13, of Title 16, Code of Alabama 1975.

### A13. Legislative Budget Fact Book 2026: Education, K-12 Foundation Program/Local Boards

- Type: agency document (Legislative Services Agency)
- Issuing body: Legislative Services Agency, Fiscal Division
- Date: 2026 edition (figures as of FY 2026)
- URL: https://alaleg.gov/files/pdf/lsa/Fiscal/BudgetFactBook/2026-BFB.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 36-37
- File: budget-fact-book-2026.txt

**Fact:** FY 2026 money by fund

> Education – K-12 Foundation Program/Local Boards
> FY 2026 Appropriation Total % Of Total
> State Funds
> Education Trust Fund 5,404,983,366 79.80
> Public School Fund (estimated) 215,532,864 3.18
> Education Trust Fund Transfer – Math & Science
> Teacher Program 72,000,000 1.06
> Education Trust Fund Transfer – Raise Act Program 58,000,000 0.86
> RAISE Fund 108,000,000 1.60
> Total State Funds 5,858,516,230 86.50
> Federal and Local 914,359,036 13.50
> Total Appropriation 6,772,875,266 100.00

**Fact:** FY 2026 required mills and statewide value of one mill

> Mills of District Ad Valorem Tax equivalent required 10.00
> Statewide value of one mill (per the FY 2026 Foundation
> Program) $88,169,636

### A14. FY 2027 State Allocation workbook (state totals), version 1

- Type: agency document (workbook)
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: May 2026 (file name 2026518)
- URL: https://www.alabamaachieves.org/wp-content/uploads/2026/05/RD_FIN_FR_2026518_FY2027StateAllocation_v1.xlsx
- Accessed: 2026-12-27
- Pinpoint: sheet "FY 2027 State Allocation", rows 5-93
- File: a-wb-state27.txt

**Fact:** Variables block

> 4 D=Variables
> 5 D=Grade Divisors | P=Instructional Support
> 6 D=Gr K | N=14.25 | V=Teacher Materials | Y=1000
> 7 D=Gr 1 | N=14.25 | V=Technology | Y=500
> 8 D=Gr 2 | N=14.25 | P=Library Enhancements | Y=157.72
> 9 D=Gr 3 | N=14.25 | P=Professional Development | Y=100
> 10 D=Gr 4 | N=20.059999999999999 | V=Textbooks | Y=100
> 11 D=Gr 5 | N=20.059999999999999 | V=Common Purchase | Y=0
> 12 D=Gr 6 | N=20.059999999999999 | V=Transportation
> 13 D=Gr 7 | N=19.34 | V=Fleet Renewal | Y=7581
> 14 D=Gr 8 | N=19.34 | V=Trans Leave Rate | Y=50
> 15 D=Gr 9 | N=17.95 | V=Trans Adjustment1 | Y=-67066469
> 16 D=Gr 10 | N=17.95 | V=Trans Adjustment2 | Y=83209353
> 17 D=Gr 11 | N=17.95 | V=Trans Adjustment3 | Y=2768085
> 18 D=Gr 12 | N=17.95 | V=Local Match
> 19 D=Fringe Benefits | V=Foundation Program | Y=10
> 20 D=Peehip | N=1048 | V=PSF | Y=215000000
> 21 D=TRS Tier 1 | N=0.14660000000000001 | V=PSF Adjustment | Y=0
> 22 D=TRS Tier 2 | N=0.13700000000000001
> 23 D=FICA | N=6.2E-2 | P=Elementary Principal
> 24 D=Medicare | N=1.4500000000000001E-2 | V=Elementary Principal | Y=0.31
> 25 D=Unemployment Comp | N=1.25E-3 | P=Middle Principal | Y=0.35
> 26 D=Sick Days | N=5 | P=Secondary Principal | Y=0.45
> 27 D=Personal Days | N=2 | V=Unit Principal | Y=0.45
> 28 D=Amended Leave Rate | P=Elementary Asst Principal | Y=0.1
> 29 D=Certified Leave Rate | N=120 | P=Middle Asst Principal | Y=0.1
> 30 D=OCE | P=Secondary Asst Principal | Y=0.1
> 31 D=OCE TRS Rate | N=0.14184262993709834 | P=Unit Asst Principal | Y=0.1
> 32 D=Oce Adjustment1 | N=-9000000 | P=Elementary Counselor | Y=0.1
> 33 D=Oce Adjustment2 | N=85928387 | P=Middle Counselor | Y=0
> 34 D=Other | V=Secondary Counselor | Y=0.03
> 35 D=Contract Days FP | N=187 | V=Unit Counselor | Y=0.03
> 36 D=Contract Days Support | N=182 | P=Career Tech Counselor | Y=0.03
> 37 D=Contract Days Transportation | N=182 | P=Career Tech Director | Y=0.45
> 38 D=Pay Raise % Support | N=0.02 | Y=
> 39 D=Pay Raise % Transportation | N=0.02
> 40 D=(Foundation) <3 | N=0.02
> 41 D=<6 | N=0.02
> 42 D=<9 | N=0.02
> 43 D=<12 | N=0.02
> 44 D=<15 | N=0.02
> 45 D=<18 | N=0.02
> 46 D=<21 | N=0.02
> 47 D=<24 | N=0.02
> 48 D=<27 | N=0.02
> 49 D=27 + | N=0.02

**Fact:** State totals, FY 2027 (L) and FY 2026 (U)

> 50 A=STATE TOTALS | L=FY 2027 | U=FY 2026 | X=Change
> 51 A=Total ADM | L=716565.25000000023 | U=721814.32 | X=-5249.0699999997159
> 52 A=Foundation Program Units
> 53 A=  Teachers | L=41680.239999999983 | U=41921.649999999994 | X=-241.41000000001077
> 54 A=  Principals | L=1364 | U=1365 | X=-1
> 55 A=  Assistant Principals | L=1012.5 | U=1013.5 | X=-1
> 56 A=  Counselors | L=1427.5 | U=1445 | X=-17.5
> 57 A=  Librarians | L=1366 | U=1368.5 | X=-2.5
> 58 A=  Career Tech Directors | L=242.5 | U=242.5 | X=0
> 59 A=  Career Tech Counselors | L=75 | U=75 | X=0
> 60 A=Total Units | L=47167.739999999983 | U=47431.149999999994 | X=-263.41000000001077
> 61 A=Foundation Program (State and Local Funds)
> 62 A=  Salaries | L=3010436005 | U=2971981136 | X=38454869
> 63 A=  Fringe Benefits | L=1293066686 | U=1204896616 | X=88170070
> 64 A=  Other Current Expense | I=( | J=30330 | K=/unit) | L=1430575978 | O=( | Q=27254 | S=/unit) | U=1292684772 | X=137891206
> 65 A=  Classroom Instructional Support
> 66 A=    Student Materials | J=($1000/unit) | L=47167740 | O=($1000/unit) | U=47431150 | X=-263410
> 67 A=    Technology | J=($500/unit) | L=23583870 | O=($500/unit) | U=23715575 | X=-131705
> 68 A=    Library Enhancement | J=($157.72/unit) | L=7439286 | O=($157.72/unit) | U=7480842 | X=-41556
> 69 A=    Professional Development | J=($100/unit) | L=4716774 | O=($100/unit) | U=4743115 | X=-26341
> 70 A=    Textbooks | J=($100/adm) | L=71534850 | O=($100/adm) | U=72061152 | X=-526302
> 71 A=    Common Purchase | J=($0/unit) | L=0 | O=($0/unit) | U=0 | X=0
> 72 A=   Student Growth | L=13256785 | U=26189976 | X=-12933191
> 73 A=Total Foundation Program | L=5901777974 | U=5651184334 | X=250593640
> 74 A=State Funds
> 75 A=  Foundation Program ETF | L=4966792224 | U=4769487974 | X=197304250
> 76 A=  School Nurses Program | L=96448015 | U=89556877 | X=6891138
> 77 A=  Salaries - 1% per Act 97-238 | L=0 | U=0 | X=0
> 78 A=  Technology Director | L=23779178 | U=23312920 | X=466258
> 79 A=  Transportation Operations | L=532118047 | U=424592107 | X=107525940
> 80 A=  Fleet Renewal | I=( | J=7581 | K=/bus) | L=54105597 | O=( | R=7581 | T=/bus) | U=53938815 | X=166782
> 81 A=  Current Units | L=2000000 | U=2000000 | X=0
> 82 A=  At Risk | L=0 | U=0 | X=0
> 83 A=  Board Of Adjustment | L=50000 | O=  | U=750800 | X=-700800
> 84 A=  Career Tech O and M | L=10000000 | U=10000000 | X=0
> 85 A=ETF Subtotal | L=5685293061 | O=  | U=5373639493 | X=311653568
> 86 A=  Capital Purchase | L=215000000 | O=  | U=215000000 | X=0
> 87 A=  Debt Service | L=532864 | O=  | U=532864 | X=0
> 88 A=PSF Subtotal | L=215532864 | O=  | U=215532864 | X=0
> 89 A=Total State Funds | L=5900825925 | U=5589172357 | X=311653568
> 90 A=Local Funds
> 91 A=Foundation Program | H=(10 Mills) | L=934985750 | O=(10 Mills) | U=881696360 | X=53289390
> 92 A=Capital Purchase | H=(0.333446 Mills) | L=31163135 | O=(0.370349 Mills) | U=32662676 | X=-1499541
> 93 A=Total Local Funds | L=966148885 | U=914359036 | X=51789849

### A15. FY 2026 State Allocation workbook (state totals)

- Type: agency document (workbook)
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: June 2025 (file name 202564)
- URL: https://www.alabamaachieves.org/wp-content/uploads/2025/06/RD_FIN_FR_202564_FY-2026-State-Allocation_v1.0.xlsx
- Accessed: 2026-12-27
- Pinpoint: rows 5-93
- File: a-wb-state26.txt
- Note: Here L is FY 2026 and U is FY 2025.

**Fact:** FY 2026 rates

> 19 D=Fringe Benefits | V=Foundation Program | Y=10
> 20 D=Peehip | N=904 | V=PSF | Y=215000000
> 21 D=TRS Tier 1 | N=0.1457 | V=PSF Adjustment | Y=0
> 22 D=TRS Tier 2 | N=0.1361
> 23 D=FICA | N=6.2E-2 | P=Elementary Principal
> 24 D=Medicare | N=1.4500000000000001E-2 | V=Elementary Principal | Y=0.31
> 25 D=Unemployment Comp | N=1.25E-3 | P=Middle Principal | Y=0.35
> 26 D=Sick Days | N=5 | P=Secondary Principal | Y=0.45
> 27 D=Personal Days | N=2 | V=Unit Principal | Y=0.45
> 28 D=Amended Leave Rate | P=Elementary Asst Principal | Y=0.1
> 29 D=Certified Leave Rate | N=120 | P=Middle Asst Principal | Y=0.1
> 30 D=OCE | P=Secondary Asst Principal | Y=0.1
> 31 D=OCE TRS Rate | N=0.14128978395061728 | P=Unit Asst Principal | Y=0.1
> 32 D=Oce Adjustment1 | N=-9340148 | P=Elementary Counselor | Y=0.1
> 33 D=Oce Adjustment2 | N=71991510 | P=Middle Counselor | Y=0

**Fact:** State totals, FY 2026 and FY 2025

> 50 A=STATE TOTALS | L=FY 2026 | U=FY 2025 | X=Change
> 51 A=Total ADM | L=721814.32 | U=720468.44999999984 | X=1345.8700000001118
> 52 A=Foundation Program Units
> 53 A=  Teachers | L=41921.649999999994 | U=41831.800000000025 | X=89.849999999969441
> 54 A=  Principals | L=1365 | U=1359 | X=6
> 55 A=  Assistant Principals | L=1013.5 | U=1013 | X=0.5
> 56 A=  Counselors | L=1445 | U=1448 | X=-3
> 57 A=  Librarians | L=1368.5 | U=1369 | X=-0.5
> 58 A=  Career Tech Directors | L=242.5 | U=241.5 | X=1
> 59 A=  Career Tech Counselors | L=75 | U=73 | X=2
> 60 A=Total Units | L=47431.149999999994 | U=47335.300000000025 | X=95.849999999969441
> 61 A=Foundation Program (State and Local Funds)
> 62 A=  Salaries | L=2971981136 | U=2955405038 | X=16576098
> 63 A=  Fringe Benefits | L=1204896616 | U=1111733025 | X=93163591
> 64 A=  Other Current Expense | I=( | J=27254 | K=/unit) | L=1292684772 | O=( | Q=25225 | S=/unit) | U=1194020087 | X=98664685
> 65 A=  Classroom Instructional Support
> 66 A=    Student Materials | J=($1000/unit) | L=47431150 | O=($900/unit) | U=42601770 | X=4829380
> 67 A=    Technology | J=($500/unit) | L=23715575 | O=($500/unit) | U=23667650 | X=47925
> 68 A=    Library Enhancement | J=($157.72/unit) | L=7480842 | O=($157.72/unit) | U=7465703 | X=15139
> 69 A=    Professional Development | J=($100/unit) | L=4743115 | O=($100/unit) | U=4733530 | X=9585
> 70 A=    Textbooks | J=($100/adm) | L=72061152 | O=($100/adm) | U=71924810 | X=136342
> 71 A=    Common Purchase | J=($0/unit) | L=0 | O=($100/unit) | U=4733530 | X=-4733530
> 72 A=   Student Growth | L=26189976 | U=21285358 | X=4904618
> 73 A=Total Foundation Program | L=5651184334 | U=5437570501 | X=213613833
> 74 A=State Funds
> 75 A=  Foundation Program ETF | L=4769487974 | U=4640763761 | X=128724213
> 76 A=  School Nurses Program | L=89556877 | U=89556877 | X=0
> 77 A=  Salaries - 1% per Act 97-238 | L=0 | U=0 | X=0
> 78 A=  Technology Director | L=23312920 | U=22724474 | X=588446
> 79 A=  Transportation Operations | L=424592107 | U=385850572 | X=38741535
> 80 A=  Fleet Renewal | I=( | J=7581 | K=/bus) | L=53938815 | O=( | R=7581 | T=/bus) | U=52771341 | X=1167474
> 81 A=  Current Units | L=2000000 | U=2000000 | X=0
> 82 A=  At Risk | L=0 | U=21217734 | X=-21217734
> 83 A=  Board Of Adjustment | L=750800 | O=  | U=750800 | X=0
> 84 A=  Career Tech O and M | L=10000000 | U=8000000 | X=2000000
> 85 A=ETF Subtotal | L=5373639493 | O=  | U=5223635559 | X=150003934
> 86 A=  Capital Purchase | L=215000000 | O=  | U=215000000 | X=0
> 87 A=  Debt Service | L=532864 | O=  | U=532864 | X=0
> 88 A=PSF Subtotal | L=215532864 | O=  | U=215532864 | X=0
> 89 A=Total State Funds | L=5589172357 | U=5439168423 | X=150003934
> 90 A=Local Funds
> 91 A=Foundation Program | H=(10 Mills) | L=881696360 | O=(10 Mills) | U=796806740 | X=84889620
> 92 A=Capital Purchase | H=(0.370349 Mills) | L=32662676 | O=(0.436227 Mills) | U=34749481 | X=-2086805
> 93 A=Total Local Funds | L=914359036 | U=831556221 | X=82802815

### A16. FY 2027 Allocation by District workbook, version 3

- Type: agency document (workbook)
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: December 11, 2026
- URL: https://www.alabamaachieves.org/wp-content/uploads/2026/12/RD_FIN_FR_20261211_FY2027AllocationbyDistrict_v3.xlsx
- Accessed: 2026-12-27
- Pinpoint: variables block and the six district blocks
- File: a-wb-districts27.txt
- Note: N is FY 2027, V is FY 2026.

**Fact:** Variables block

> 4 C=Variables
> 5 C=Grade Divisors | R=Instructional Support
> 6 C=Gr K | P=14.25 | W=Teacher Materials | Z=1000
> 7 C=Gr 1 | P=14.25 | W=Technology | Z=500
> 8 C=Gr 2 | P=14.25 | R=Library Enhancements | Z=157.72
> 9 C=Gr 3 | P=14.25 | R=Professional Development | Z=100
> 10 C=Gr 4 | P=20.059999999999999 | W=Textbooks | Z=100
> 11 C=Gr 5 | P=20.059999999999999 | W=Common Purchase | Z=0
> 12 C=Gr 6 | P=20.059999999999999 | W=Transportation
> 13 C=Gr 7 | P=19.34 | W=Fleet Renewal | Z=7581
> 14 C=Gr 8 | P=19.34 | W=Trans Leave Rate | Z=50
> 15 C=Gr 9 | P=17.95 | W=Trans Adjustment1 | Z=-67066469
> 16 C=Gr 10 | P=17.95 | W=Trans Adjustment2 | Z=83209353
> 17 C=Gr 11 | P=17.95 | W=Trans Adjustment3 | Z=2768085
> 18 C=Gr 12 | P=17.95 | W=Local Match
> 19 C=Fringe Benefits | W=Foundation Program | Z=10
> 20 C=Peehip | P=1048 | W=PSF | Z=215000000
> 21 C=TRS Tier 1 | P=0.14660000000000001 | W=PSF Adjustment | Z=0
> 22 C=TRS Tier 2 | P=0.13700000000000001
> 23 C=FICA | P=6.2E-2 | R=Extension Increase
> 24 C=Medicare | P=1.4500000000000001E-2 | W=Elementary Principal | Z=0.31
> 25 C=Unemployment Comp | P=1.25E-3 | R=Middle Principal | Z=0.35
> 26 C=Sick Days | P=5 | R=Secondary Principal | Z=0.45
> 27 C=Personal Days | P=2 | W=Unit Principal | Z=0.45
> 28 C=Amended Leave Rate | R=Elementary Asst Principal | Z=0.1
> 29 C=Certified Leave Rate | P=120 | R=Middle Asst Principal | Z=0.1
> 30 C=OCE | R=Secondary Asst Principal | Z=0.1
> 31 C=OCE TRS Rate | P=0.14184262993709834 | R=Unit Asst Principal | Z=0.1
> 32 C=Oce Adjustment1 | P=-67066469 | R=Elementary Counselor | Z=0.1
> 33 C=Oce Adjustment2 | P=85928387 | R=Middle Counselor | Z=0
> 34 C=Other | W=Secondary Counselor | Z=0.03
> 35 C=Contract Days FP | P=187 | W=Unit Counselor | Z=0.03
> 36 C=Contract Days Support | P=182 | R=Career Tech Counselor | Z=0.03
> 37 C=Contract Days Transportation | P=182 | R=Career Tech Director | Z=0.45
> 38 C=Pay Raise % Support | P=0.02
> 39 C=Pay Raise % Transportation | P=0.02
> 40 C=(Foundation) <3 | P=0.02
> 41 C=<6 | P=0.02
> 42 C=<9 | P=0.02
> 43 C=<12 | P=0.02
> 44 C=<15 | P=0.02
> 45 C=<18 | P=0.02
> 46 C=<21 | P=0.02
> 47 C=<24 | P=0.02
> 48 C=<27 | P=0.02
> 49 C=27 + | P=0.02

**Fact:** 005 Blount County: full block

> 226 A=005 Blount County | N=FY 2027 | V=FY 2026 | Y=Change
> 227 A=System ADM | N=7255.5999999999995 | V=7311.4 | Y=-55.800000000000182
> 228 A=Foundation Program Units
> 229 A=  Teachers | N=424.31 | V=427.16 | Y=-2.8500000000000227
> 230 A=  Principals | N=14 | V=14 | Y=0
> 231 A=  Assistant Principals | N=10 | V=10 | Y=0
> 232 A=  Counselors | N=15 | V=15 | Y=0
> 233 A=  Librarians | N=14 | V=14 | Y=0
> 234 A=  Career Tech Directors | N=3 | V=3 | Y=0
> 235 A=  Career Tech Counselors | N=1 | V=1 | Y=0
> 236 A=Total Units | N=481.31 | V=484.16 | Y=-2.8500000000000227
> 237 A=Foundation Program (State and Local Funds)
> 238 A=  Salaries | N=30998661 | V=30601611 | Y=397050
> 239 A=  Fringe Benefits | N=13267512 | V=12364174 | Y=903338
> 240 A=  Other Current Expense | I=( | J=30330 | L=/unit) | N=14597912 | Q=( | S=27254 | U=/unit) | V=13270258 | Y=1327654
> 241 A=  Classroom Instructional Support
> 242 A=    Student Materials | K=($1000/unit) | N=481310 | Q=($1000/unit) | V=484160 | Y=-2850
> 243 A=    Technology | K=($500/unit) | N=240655 | Q=($500/unit) | V=242080 | Y=-1425
> 244 A=    Library Enhancement | K=($157.72/unit) | N=75913 | Q=($157.72/unit) | V=76361 | Y=-448
> 245 A=    Professional Development | K=($100/unit) | N=48131 | Q=($100/unit) | V=48416 | Y=-285
> 246 A=    Textbooks | K=($100/adm) | N=725560 | Q=($100/adm) | V=731140 | Y=-5580
> 247 A=    Common Purchase | K=($0/unit) | N=0 | Q=($0/unit) | V=0 | Y=0
> 248 A=    Student Growth | N=0 | V=0 | Y=0
> 249 A=Total Foundation Program | N=60435654 | V=57818200 | Y=2617454
> 250 A=State Funds
> 251 A=  Foundation Program ETF | N=54710514 | V=52270130 | Y=2440384
> 252 A=  School Nurses Program | N=928021 | V=864745 | Y=63276
> 253 A=  Salaries - 1% per Act 97-238 | N=0 | V=0 | Y=0
> 254 A=  Technology Director | N=74212 | V=71683 | Y=2529
> 255 A=Transportation
> 256 A=    Transportation Operations | N=6415381 | V=5120731 | Y=1294650
> 257 A=    Fleet Renewal | H=( | K=7581 | M=/bus) | N=758100 | Q=( | T=7581 | U=/bus) | V=758100 | Y=0
> 258 A=  Current Units | N=0 | V=0 | Y=0
> 259 A=  Capital Purchase | N=2304903 | V=2304278 | Y=625
> 260 A=  At Risk | N=0 | V=0 | Y=0
> 261 A=  Career Tech O and M | N=94521 | V=95548 | Y=-1027
> 262 A=Total State Funds | N=65285652 | V=61485215 | Y=3800437
> 263 A=Local Funds
> 264 A=  Foundation Program | H=(10 Mills) | N=5725140 | Q=(10 Mills) | V=5548070 | Y=177070
> 265 A=  Capital Purchase | H=(0.333446 Mills) | N=191129 | Q=(0.370349 Mills) | V=205791 | Y=-14662
> 266 A=Total Local Funds | N=5916269 | V=5753861 | Y=162408
> 267 A=Monthly Allocation = (Foundation Program - EFT, School Nurse, High Hopes, 1% Salaries, Tech Coor, Transporation, At-Risk, and Preschool)
> 268 A=11 months   | N=5240519 | V=4923782 | Y=316737
> 269 A=12th month   | N=5240519 | V=4923787 | Y=316732

**Fact:** 012 Choctaw County: full block

> 534 A=012 Choctaw County | N=FY 2027 | V=FY 2026 | Y=Change
> 535 A=System ADM | N=934.85 | V=970.09999999999991 | Y=-35.249999999999886
> 536 A=Foundation Program Units
> 537 A=  Teachers | N=54.629999999999995 | V=56.58 | Y=-1.9500000000000028
> 538 A=  Principals | N=4 | V=4 | Y=0
> 539 A=  Assistant Principals | N=0 | V=0 | Y=0
> 540 A=  Counselors | N=2 | V=2 | Y=0
> 541 A=  Librarians | N=3 | V=3 | Y=0
> 542 A=  Career Tech Directors | N=0.5 | V=0.5 | Y=0
> 543 A=  Career Tech Counselors | N=0 | V=0 | Y=0
> 544 A=Total Units | N=64.13 | V=66.08 | Y=-1.9500000000000028
> 545 A=Foundation Program (State and Local Funds)
> 546 A=  Salaries | N=4223465 | V=4271991 | Y=-48526
> 547 A=  Fringe Benefits | N=1780295 | V=1699625 | Y=80670
> 548 A=  Other Current Expense | I=( | J=30330 | L=/unit) | N=1945035 | Q=( | S=27254 | U=/unit) | V=1800940 | Y=144095
> 549 A=  Classroom Instructional Support
> 550 A=    Student Materials | K=($1000/unit) | N=64130 | Q=($1000/unit) | V=66080 | Y=-1950
> 551 A=    Technology | K=($500/unit) | N=32065 | Q=($500/unit) | V=33040 | Y=-975
> 552 A=    Library Enhancement | K=($157.72/unit) | N=10114 | Q=($157.72/unit) | V=10422 | Y=-308
> 553 A=    Professional Development | K=($100/unit) | N=6413 | Q=($100/unit) | V=6608 | Y=-195
> 554 A=    Textbooks | K=($100/adm) | N=93485 | Q=($100/adm) | V=97010 | Y=-3525
> 555 A=    Common Purchase | K=($0/unit) | N=0 | Q=($0/unit) | V=0 | Y=0
> 556 A=    Student Growth | N=0 | V=35848 | Y=-35848
> 557 A=Total Foundation Program | N=8155002 | V=8021564 | Y=133438
> 558 A=State Funds
> 559 A=  Foundation Program ETF | N=4303922 | V=4175954 | Y=127968
> 560 A=  School Nurses Program | N=185332 | V=179242 | Y=6090
> 561 A=  Salaries - 1% per Act 97-238 | N=0 | V=0 | Y=0
> 562 A=  Technology Director | N=74212 | V=71683 | Y=2529
> 563 A=Transportation
> 564 A=    Transportation Operations | N=1979657 | V=1526914 | Y=452743
> 565 A=    Fleet Renewal | H=( | K=7581 | M=/bus) | N=166782 | Q=( | T=7581 | U=/bus) | V=212268 | Y=-45486
> 566 A=  Current Units | N=0 | V=0 | Y=0
> 567 A=  Capital Purchase | N=192529 | V=190909 | Y=1620
> 568 A=  At Risk | N=0 | V=0 | Y=0
> 569 A=  Career Tech O and M | N=19692 | V=23887 | Y=-4195
> 570 A=Total State Funds | N=6922126 | V=6380857 | Y=541269
> 571 A=Local Funds
> 572 A=  Foundation Program | H=(10 Mills) | N=3851080 | Q=(10 Mills) | V=3845610 | Y=5470
> 573 A=  Capital Purchase | H=(0.333446 Mills) | N=128429 | Q=(0.370349 Mills) | V=142273 | Y=-13844
> 574 A=Total Local Funds | N=3979509 | V=3987883 | Y=-8374
> 575 A=Monthly Allocation = (Foundation Program - EFT, School Nurse, High Hopes, 1% Salaries, Tech Coor, Transporation, At-Risk, and Preschool)
> 576 A=11 months   | N=559158 | V=513838 | Y=45320
> 577 A=12th month   | N=559167 | V=513843 | Y=45324

**Fact:** 053 Perry County: full block

> 2338 A=053 Perry County | N=FY 2027 | V=FY 2026 | Y=Change
> 2339 A=System ADM | N=731.05 | V=771.95 | Y=-40.900000000000091
> 2340 A=Foundation Program Units
> 2341 A=  Teachers | N=42.489999999999995 | V=44.430000000000007 | Y=-1.9400000000000119
> 2342 A=  Principals | N=2 | V=2 | Y=0
> 2343 A=  Assistant Principals | N=1 | V=1 | Y=0
> 2344 A=  Counselors | N=2 | V=2 | Y=0
> 2345 A=  Librarians | N=2 | V=2 | Y=0
> 2346 A=  Career Tech Directors | N=1.75 | V=1.75 | Y=0
> 2347 A=  Career Tech Counselors | N=0 | V=0 | Y=0
> 2348 A=Total Units | N=51.239999999999995 | V=53.180000000000007 | Y=-1.9400000000000119
> 2349 A=Foundation Program (State and Local Funds)
> 2350 A=  Salaries | N=3511796 | V=3535465 | Y=-23669
> 2351 A=  Fringe Benefits | N=1468739 | V=1404787 | Y=63952
> 2352 A=  Other Current Expense | I=( | J=30330 | L=/unit) | N=1554086 | Q=( | S=27254 | U=/unit) | V=1449363 | Y=104723
> 2353 A=  Classroom Instructional Support
> 2354 A=    Student Materials | K=($1000/unit) | N=51240 | Q=($1000/unit) | V=53180 | Y=-1940
> 2355 A=    Technology | K=($500/unit) | N=25620 | Q=($500/unit) | V=26590 | Y=-970
> 2356 A=    Library Enhancement | K=($157.72/unit) | N=8082 | Q=($157.72/unit) | V=8388 | Y=-306
> 2357 A=    Professional Development | K=($100/unit) | N=5124 | Q=($100/unit) | V=5318 | Y=-194
> 2358 A=    Textbooks | K=($100/adm) | N=73105 | Q=($100/adm) | V=77195 | Y=-4090
> 2359 A=    Common Purchase | K=($0/unit) | N=0 | Q=($0/unit) | V=0 | Y=0
> 2360 A=    Student Growth | N=0 | V=0 | Y=0
> 2361 A=Total Foundation Program | N=6697792 | V=6560286 | Y=137506
> 2362 A=State Funds
> 2363 A=  Foundation Program ETF | N=5704142 | V=5566636 | Y=137506
> 2364 A=  School Nurses Program | N=161385 | V=157822 | Y=3563
> 2365 A=  Salaries - 1% per Act 97-238 | N=0 | V=0 | Y=0
> 2366 A=  Technology Director | N=74213 | V=71683 | Y=2530
> 2367 A=Transportation
> 2368 A=    Transportation Operations | N=1435130 | V=1135202 | Y=299928
> 2369 A=    Fleet Renewal | H=( | K=7581 | M=/bus) | N=174363 | Q=( | T=7581 | U=/bus) | V=174363 | Y=0
> 2370 A=  Current Units | N=0 | V=0 | Y=0
> 2371 A=  Capital Purchase | N=217675 | V=228156 | Y=-10481
> 2372 A=  At Risk | N=0 | V=0 | Y=0
> 2373 A=  Career Tech O and M | N=11815 | V=11944 | Y=-129
> 2374 A=Total State Funds | N=7778723 | V=7345806 | Y=432917
> 2375 A=Local Funds
> 2376 A=  Foundation Program | H=(10 Mills) | N=993650 | Q=(10 Mills) | V=993650 | Y=0
> 2377 A=  Capital Purchase | H=(0.333446 Mills) | N=33152 | Q=(0.370349 Mills) | V=36880 | Y=-3728
> 2378 A=Total Local Funds | N=1026802 | V=1030530 | Y=-3728
> 2379 A=Monthly Allocation = (Foundation Program - EFT, School Nurse, High Hopes, 1% Salaries, Tech Coor, Transporation, At-Risk, and Preschool)
> 2380 A=11 months   | N=629102 | V=592142 | Y=36960
> 2381 A=12th month   | N=629111 | V=592144 | Y=36967

**Fact:** 114 Birmingham City: full block

> 3438 A=114 Birmingham City | N=FY 2027 | V=FY 2026 | Y=Change
> 3439 A=System ADM | N=19204.600000000002 | V=19686.849999999999 | Y=-482.24999999999636
> 3440 A=Foundation Program Units
> 3441 A=  Teachers | N=1124.9500000000003 | V=1151.99 | Y=-27.039999999999736
> 3442 A=  Principals | N=43 | V=43 | Y=0
> 3443 A=  Assistant Principals | N=25.5 | V=27 | Y=-1.5
> 3444 A=  Counselors | N=37.5 | V=38.5 | Y=-1
> 3445 A=  Librarians | N=41.5 | V=41.5 | Y=0
> 3446 A=  Career Tech Directors | N=3 | V=3 | Y=0
> 3447 A=  Career Tech Counselors | N=0 | V=0 | Y=0
> 3448 A=Total Units | N=1275.4500000000003 | V=1304.99 | Y=-29.539999999999736
> 3449 A=Foundation Program (State and Local Funds)
> 3450 A=  Salaries | N=82475536 | V=82716737 | Y=-241201
> 3451 A=  Fringe Benefits | N=35244024 | V=33368280 | Y=1875744
> 3452 A=  Other Current Expense | I=( | J=30330 | L=/unit) | N=38683814 | Q=( | S=27254 | U=/unit) | V=35571099 | Y=3112715
> 3453 A=  Classroom Instructional Support
> 3454 A=    Student Materials | K=($1000/unit) | N=1275450 | Q=($1000/unit) | V=1304990 | Y=-29540
> 3455 A=    Technology | K=($500/unit) | N=637725 | Q=($500/unit) | V=652495 | Y=-14770
> 3456 A=    Library Enhancement | K=($157.72/unit) | N=201165 | Q=($157.72/unit) | V=205822 | Y=-4657
> 3457 A=    Professional Development | K=($100/unit) | N=127545 | Q=($100/unit) | V=130499 | Y=-2954
> 3458 A=    Textbooks | K=($100/adm) | N=1920460 | Q=($100/adm) | V=1968685 | Y=-48225
> 3459 A=    Common Purchase | K=($0/unit) | N=0 | Q=($0/unit) | V=0 | Y=0
> 3460 A=    Student Growth | N=0 | V=351690 | Y=-351690
> 3461 A=Total Foundation Program | N=160565719 | V=156270297 | Y=4295422
> 3462 A=State Funds
> 3463 A=  Foundation Program ETF | N=115230029 | V=120148347 | Y=-4918318
> 3464 A=  School Nurses Program | N=2332031 | V=2202547 | Y=129484
> 3465 A=  Salaries - 1% per Act 97-238 | N=0 | V=0 | Y=0
> 3466 A=  Technology Director | N=74213 | V=71683 | Y=2530
> 3467 A=Transportation
> 3468 A=    Transportation Operations | N=7589013 | V=6333335 | Y=1255678
> 3469 A=    Fleet Renewal | H=( | K=7581 | M=/bus) | N=553413 | Q=( | T=7581 | U=/bus) | V=560994 | Y=-7581
> 3470 A=  Current Units | N=0 | V=0 | Y=0
> 3471 A=  Capital Purchase | N=5096605 | V=5425342 | Y=-328737
> 3472 A=  At Risk | N=0 | V=0 | Y=0
> 3473 A=  Career Tech O and M | N=263872 | V=270721 | Y=-6849
> 3474 A=Total State Funds | N=131139176 | V=135012969 | Y=-3873793
> 3475 A=Local Funds
> 3476 A=  Foundation Program | H=(10 Mills) | N=45335690 | Q=(10 Mills) | V=36121950 | Y=9213740
> 3477 A=  Capital Purchase | H=(0.333446 Mills) | N=1511273 | Q=(0.370349 Mills) | V=1334255 | Y=177018
> 3478 A=Total Local Funds | N=46846963 | V=37456205 | Y=9390758
> 3479 A=Monthly Allocation = (Foundation Program - EFT, School Nurse, High Hopes, 1% Salaries, Tech Coor, Transporation, At-Risk, and Preschool)
> 3480 A=11 months   | N=10481558 | V=10776408 | Y=-294850
> 3481 A=12th month   | N=10481561 | V=10776418 | Y=-294857

**Fact:** 175 Mountain Brook City: full block

> 4846 A=175 Mountain Brook City | N=FY 2027 | V=FY 2026 | Y=Change
> 4847 A=System ADM | N=4381.9500000000007 | V=4361.25 | Y=20.700000000000728
> 4848 A=Foundation Program Units
> 4849 A=  Teachers | N=254.12 | V=252.03000000000003 | Y=2.089999999999975
> 4850 A=  Principals | N=6 | V=6 | Y=0
> 4851 A=  Assistant Principals | N=5.5 | V=5.5 | Y=0
> 4852 A=  Counselors | N=8.5 | V=8.5 | Y=0
> 4853 A=  Librarians | N=7 | V=7 | Y=0
> 4854 A=  Career Tech Directors | N=0.75 | V=0.75 | Y=0
> 4855 A=  Career Tech Counselors | N=0 | V=0 | Y=0
> 4856 A=Total Units | N=281.87 | V=279.78000000000003 | Y=2.089999999999975
> 4857 A=Foundation Program (State and Local Funds)
> 4858 A=  Salaries | N=18496865 | V=18015478 | Y=481387
> 4859 A=  Fringe Benefits | N=7844140 | V=7218822 | Y=625318
> 4860 A=  Other Current Expense | I=( | J=30330 | L=/unit) | N=8548989 | Q=( | S=27254 | U=/unit) | V=7625102 | Y=923887
> 4861 A=  Classroom Instructional Support
> 4862 A=    Student Materials | K=($1000/unit) | N=281870 | Q=($1000/unit) | V=279780 | Y=2090
> 4863 A=    Technology | K=($500/unit) | N=140935 | Q=($500/unit) | V=139890 | Y=1045
> 4864 A=    Library Enhancement | K=($157.72/unit) | N=44456 | Q=($157.72/unit) | V=44128 | Y=328
> 4865 A=    Professional Development | K=($100/unit) | N=28187 | Q=($100/unit) | V=27978 | Y=209
> 4866 A=    Textbooks | K=($100/adm) | N=438195 | Q=($100/adm) | V=436125 | Y=2070
> 4867 A=    Common Purchase | K=($0/unit) | N=0 | Q=($0/unit) | V=0 | Y=0
> 4868 A=    Student Growth | N=162060.299999999 | V=284522 | Y=-122461.700000001
> 4869 A=Total Foundation Program | N=35985697.299999997 | V=34071825 | Y=1913872.2999999989
> 4870 A=State Funds
> 4871 A=  Foundation Program ETF | N=26803447.299999997 | V=25131015 | Y=1672432
> 4872 A=  School Nurses Program | N=590367 | V=545830 | Y=44537
> 4873 A=  Salaries - 1% per Act 97-238 | N=0 | V=0 | Y=0
> 4874 A=  Technology Director | N=74213 | V=71684 | Y=2529
> 4875 A=Transportation
> 4876 A=    Transportation Operations | N=223007 | V=166824 | Y=56183
> 4877 A=    Fleet Renewal | H=( | K=7581 | M=/bus) | N=30324 | Q=( | T=7581 | U=/bus) | V=30324 | Y=0
> 4878 A=  Current Units | N=0 | V=0 | Y=0
> 4879 A=  Capital Purchase | N=1200321 | V=1166391 | Y=33930
> 4880 A=  At Risk | N=0 | V=0 | Y=0
> 4881 A=  Career Tech O and M | N=27569 | V=27868 | Y=-299
> 4882 A=Total State Funds | N=28949248.299999997 | V=27139936 | Y=1809312
> 4883 A=Local Funds
> 4884 A=  Foundation Program | H=(10 Mills) | N=9182250 | Q=(10 Mills) | V=8940810 | Y=241440
> 4885 A=  Capital Purchase | H=(0.333446 Mills) | N=306840 | Q=(0.370349 Mills) | V=331113 | Y=-24273
> 4886 A=Total Local Funds | N=9489090 | V=9271923 | Y=217167
> 4887 A=Monthly Allocation = (Foundation Program - EFT, School Nurse, High Hopes, 1% Salaries, Tech Coor, Transporation, At-Risk, and Preschool)
> 4888 A=11 months   | N=2310113 | V=2162139 | Y=147974
> 4889 A=12th month   | N=2310115 | V=2162148 | Y=147967

**Fact:** 189 Russellville City: full block

> 5462 A=189 Russellville City | N=FY 2027 | V=FY 2026 | Y=Change
> 5463 A=System ADM | N=2490.3999999999996 | V=2535 | Y=-44.600000000000364
> 5464 A=Foundation Program Units
> 5465 A=  Teachers | N=145.46 | V=147.39000000000001 | Y=-1.9300000000000068
> 5466 A=  Principals | N=4 | V=4 | Y=0
> 5467 A=  Assistant Principals | N=3 | V=3.5 | Y=-0.5
> 5468 A=  Counselors | N=5 | V=5.5 | Y=-0.5
> 5469 A=  Librarians | N=4 | V=4 | Y=0
> 5470 A=  Career Tech Directors | N=1 | V=1 | Y=0
> 5471 A=  Career Tech Counselors | N=1 | V=1 | Y=0
> 5472 A=Total Units | N=163.46 | V=166.39000000000001 | Y=-2.9300000000000068
> 5473 A=Foundation Program (State and Local Funds)
> 5474 A=  Salaries | N=10421319 | V=10615362 | Y=-194043
> 5475 A=  Fringe Benefits | N=4478236 | V=4264584 | Y=213652
> 5476 A=  Other Current Expense | I=( | J=30330 | L=/unit) | N=4957667 | Q=( | S=27254 | U=/unit) | V=4534780 | Y=422887
> 5477 A=  Classroom Instructional Support
> 5478 A=    Student Materials | K=($1000/unit) | N=163460 | Q=($1000/unit) | V=166390 | Y=-2930
> 5479 A=    Technology | K=($500/unit) | N=81730 | Q=($500/unit) | V=83195 | Y=-1465
> 5480 A=    Library Enhancement | K=($157.72/unit) | N=25780 | Q=($157.72/unit) | V=26243 | Y=-463
> 5481 A=    Professional Development | K=($100/unit) | N=16346 | Q=($100/unit) | V=16639 | Y=-293
> 5482 A=    Textbooks | K=($100/adm) | N=249040 | Q=($100/adm) | V=253500 | Y=-4460
> 5483 A=    Common Purchase | K=($0/unit) | N=0 | Q=($0/unit) | V=0 | Y=0
> 5484 A=    Student Growth | N=0 | V=152449 | Y=-152449
> 5485 A=Total Foundation Program | N=20393578 | V=20113142 | Y=280436
> 5486 A=State Funds
> 5487 A=  Foundation Program ETF | N=19279888 | V=19029462 | Y=250426
> 5488 A=  School Nurses Program | N=368109 | V=348410 | Y=19699
> 5489 A=  Salaries - 1% per Act 97-238 | N=0 | V=0 | Y=0
> 5490 A=  Technology Director | N=74213 | V=71684 | Y=2529
> 5491 A=Transportation
> 5492 A=    Transportation Operations | N=1593436 | V=1263733 | Y=329703
> 5493 A=    Fleet Renewal | H=( | K=7581 | M=/bus) | N=174363 | Q=( | T=7581 | U=/bus) | V=174363 | Y=0
> 5494 A=  Current Units | N=0 | V=0 | Y=0
> 5495 A=  Capital Purchase | N=818880 | V=829882 | Y=-11002
> 5496 A=  At Risk | N=0 | V=0 | Y=0
> 5497 A=  Career Tech O and M | N=47261 | V=43793 | Y=3468
> 5498 A=Total State Funds | N=22356150 | V=21761327 | Y=594823
> 5499 A=Local Funds
> 5500 A=  Foundation Program | H=(10 Mills) | N=1113690 | Q=(10 Mills) | V=1083680 | Y=30010
> 5501 A=  Capital Purchase | H=(0.333446 Mills) | N=37369 | Q=(0.370349 Mills) | V=40370 | Y=-3001
> 5502 A=Total Local Funds | N=1151059 | V=1124050 | Y=27009
> 5503 A=Monthly Allocation = (Foundation Program - EFT, School Nurse, High Hopes, 1% Salaries, Tech Coor, Transporation, At-Risk, and Preschool)
> 5504 A=11 months   | N=1790834 | V=1740637 | Y=50197
> 5505 A=12th month   | N=1790835 | V=1740645 | Y=50190

### A17. Average daily membership by system and school, 2019-20, 2025-26 and 2026-27

- Type: agency document (workbooks)
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: file names: 2025-26 dated 2025-12-4; 2026-27 dated 2026-11-9
- URL: https://www.alabamaachieves.org/wp-content/uploads/2021/06/2019-2020-Fall-ADM-Report-by-System-School.xlsx ; https://www.alabamaachieves.org/wp-content/uploads/2025/12/RD_FR_2025124_SY2025-2026ADMReport_v1.xlsx ; https://www.alabamaachieves.org/wp-content/uploads/2026/11/RD_FR_2026119_2026-2027ADMReport_v1.xlsx
- Accessed: 2026-12-27
- Pinpoint: system rows and State Total; columns E-Q are grades K-12, T is the K-12 total
- File: a-wb-adm.txt

**Fact:** 2019-20 membership

> 1 A=State of Alabama
> 2 B=Department of Education
> 3 B=ADM By System and School
> 4 C=School Year 2019-2020
> 5 A=System Name | E=0K | F=01 | G=02 | H=03 | I=04 | J=05 | K=06 | L=07 | M=08 | N=09 | O=10 | P=11 | Q=12 | T=K12
> 6 A=001 Autauga County | E=660.95 | F=665.65 | G=643.05 | H=674.80 | I=670.90 | J=771.10 | K=782.15 | L=685.75 | M=717.60 | N=744.75 | O=679.00 | P=624.10 | Q=656.75 | T=8976.55
> 76 A=005 Blount County | E=585.90 | F=598.95 | G=628.10 | H=615.90 | I=551.35 | J=563.40 | K=608.90 | L=618.00 | M=560.75 | N=612.75 | O=556.10 | P=518.95 | Q=512.15 | T=7531.20
> 152 A=012 Choctaw County | E=83.55 | F=86.00 | G=90.10 | H=85.70 | I=80.50 | J=93.90 | K=92.00 | L=96.80 | M=79.95 | N=103.90 | O=86.80 | P=94.10 | Q=103.00 | T=1176.30
> 765 A=053 Perry County | E=63.70 | F=68.60 | G=72.00 | H=97.90 | I=77.45 | J=106.00 | K=99.50 | L=106.35 | M=74.85 | N=83.60 | O=112.90 | P=88.35 | Q=87.95 | T=1139.15
> 1027 A=114 Birmingham City | E=1846.55 | F=2212.00 | G=1993.95 | H=1856.55 | I=1877.25 | J=1894.55 | K=1714.10 | L=1626.20 | M=1534.45 | N=1566.65 | O=1469.80 | P=1266.85 | Q=1186.35 | T=22045.25
> 1318 A=175 Mountain Brook City | E=348.00 | F=322.80 | G=325.00 | H=322.10 | I=325.00 | J=322.75 | K=313.00 | L=318.00 | M=330.05 | N=348.90 | O=323.45 | P=367.00 | Q=353.80 | T=4319.85
> 1405 A=189 Russellville City | E=200.40 | F=206.25 | G=210.95 | H=199.05 | I=194.40 | J=193.80 | K=181.30 | L=185.60 | M=220.85 | N=159.80 | O=161.00 | P=192.85 | Q=177.35 | T=2483.60
> 1516 A=State Total | E=55946.40 | F=59786.55 | G=55059.55 | H=54949.65 | I=55709.25 | J=57794.10 | K=58916.05 | L=58320.50 | M=56192.40 | N=57851.75 | O=54599.60 | P=51742.15 | Q=50855.15 | T=727723.10

**Fact:** 2025-26 membership (sets FY 2027)

> 1 A=ADM By System and School School Year 2025-2026
> 2 A=State of Alabama
> 3 B=Department of Education
> 4 B=ADM By System and School
> 5 C=School Year 2025-2026
> 6 A=System Name | E=0K | F=01 | G=02 | H=03 | I=04 | J=05 | K=06 | L=07 | M=08 | N=09 | O=10 | P=11 | Q=12 | T=K12
> 79 A=005 Blount County | E=543 | F=631.35 | G=567.35 | H=607.15 | I=571.4 | J=521.4 | K=512.54999999999995 | L=535.75 | M=589.85 | N=603.95000000000005 | O=528.45000000000005 | P=517.85 | Q=525.54999999999995 | T=7255.6
> 152 A=012 Choctaw County | E=79.05 | F=87.3 | G=73.650000000000006 | H=64.45 | I=80 | J=83.05 | K=61.8 | L=63.05 | M=76.95 | N=62.7 | O=59 | P=67.849999999999994 | Q=76 | T=934.85
> 776 A=053 Perry County | E=62.45 | F=54 | G=39 | H=53 | I=52.4 | J=59.9 | K=39.25 | L=40.75 | M=47.1 | N=66.7 | O=58.5 | P=81 | Q=77 | T=731.05
> 1039 A=114 Birmingham City | E=1541.05 | F=1625.85 | G=1639 | H=1636.25 | I=1621.05 | J=1585.15 | K=1376.55 | L=1409.95 | M=1400.3 | N=1378.65 | O=1364.8 | P=1333.25 | Q=1292.75 | T=19204.599999999999
> 1351 A=175 Mountain Brook City | E=343.8 | F=323 | G=296 | H=349 | I=327 | J=373 | K=373 | L=335 | M=336.1 | N=336 | O=315.85000000000002 | P=335.2 | Q=339 | T=4381.95
> 1441 A=189 Russellville City | E=213.05 | F=191.4 | G=213.3 | H=178.9 | I=183 | J=184.9 | K=184.75 | L=195.15 | M=197 | N=217 | O=181.95 | P=171 | Q=179 | T=2490.4
> 1581 A=State Total | E=55321.8 | F=56317.1 | G=55028.5 | H=55978.65 | I=56068.2 | J=54226.7 | K=53537.55 | L=53940.55 | M=54719.25 | N=56384.9 | O=55423.05 | P=54066.6 | Q=53345.4 | T=714358.25

**Fact:** 2026-27 membership

> 1 A=ADM By System and School
> 2 A=State of Alabama
> 3 B=Department of Education
> 4 B=ADM By System and School
> 5 C=School Year 2026-2027
> 6 A=System Name | E=0K | F=01 | G=02 | H=03 | I=04 | J=05 | K=06 | L=07 | M=08 | N=09 | O=10 | P=11 | Q=12 | T=K12
> 81 A=005 Blount County | E=514.9 | F=591.29999999999995 | G=558.4 | H=557 | I=572.54999999999995 | J=558.35 | K=514.95000000000005 | L=513.29999999999995 | M=533.25 | N=575.20000000000005 | O=554.29999999999995 | P=496.9 | Q=486.65 | T=7027.05
> 154 A=012 Choctaw County | E=70.849999999999994 | F=79.25 | G=81.849999999999994 | H=68.849999999999994 | I=62.45 | J=68.7 | K=79 | L=55.85 | M=55.45 | N=63 | O=48 | P=59 | Q=65.7 | T=857.95
> 778 A=053 Perry County | E=60.65 | F=67.7 | G=54 | H=39 | I=54 | J=52.05 | K=63 | L=38 | M=44 | N=54.4 | O=74.349999999999994 | P=52 | Q=78 | T=731.15
> 1039 A=114 Birmingham City | E=1364 | F=1515.2 | G=1584.4 | H=1581.8 | I=1579.5 | J=1585.5 | K=1335.15 | L=1355.4 | M=1349.95 | N=1430.85 | O=1304.6500000000001 | P=1287.3 | Q=1297.75 | T=18571.45
> 1351 A=175 Mountain Brook City | E=361 | F=315 | G=323.64999999999998 | H=291 | I=353 | J=325 | K=377 | L=366 | M=333 | N=327.14999999999998 | O=332 | P=313.64999999999998 | Q=345 | T=4362.45
> 1443 A=189 Russellville City | E=192.7 | F=198.75 | G=186.2 | H=195.5 | I=175 | J=187.8 | K=187.85 | L=183.7 | M=195.25 | N=198.5 | O=213.55 | P=189.95 | Q=181.65 | T=2486.4
> 1585 A=State Total | E=52547.7 | F=56099.15 | G=54089.93 | H=53988.05 | I=54626.15 | J=55369.05 | K=53691.8 | L=53520.4 | M=53483.3 | N=55264.9 | O=54135.5 | P=52768.05 | Q=52657.9 | T=702241.88

### A18. A Guide to State Allocation Calculations 2023-2024

- Type: agency document
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: 2023
- URL: https://www.alabamaachieves.org/wp-content/uploads/2023/10/LEAFIS_2023103_State-Guide-to-Allocations-2023-24_V1.0.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 4, 7, 17, 23-24, 26, 30-31
- File: a-guide-2023.txt
- Note: Explains method. Its rates and dollar amounts are FY 2024 and superseded.

**Fact:** Definition of system ADM and the year used

> "System ADM" (Average Daily Membership) represents the
> total, average daily enrollment for your system during the
> first twenty days after Labor Day of the school year as
> reported to the State Department of Education (SDE) by your
> system. This ADM information is collected from your district's
> student database by school.
> Note:
> ACT NO: 2005-309 passed by the Alabama Legislature changed the way systems
> will report their average daily enrollment. Under this Act, ADM will be based
> upon the average number of students enrolled on a daily basis during the first 20
> scholastic days following Labor Day of the preceding school year.

**Fact:** Student growth: how the amount is computed

> Student Growth is calculated for systems with a growing ADM.
> The ADM growth from the prior year to the current year for
> each LEA is calculated. The most recent state-wide gross
> Foundation Program cost per ADM is calculate. These two
> calculations are multiplied to determine a dollar amount for
> growth ADM for each eligible LEA. This is the fully funded
> rate and is paid to the LEA in the next fiscal year.

**Fact:** Transportation operations method

> Funding will be largely based on the size of a school system's
> transportation operation. Each system will earn personnel
> positions based on the number of buses running morning and
> afternoon routes plus a 20% spare allowance. Salary amounts
> for the earned positions will be determined from each
> system's salary schedule as submitted on the LEAPS report.
> However, in order to fund salaries at a more equitable level,
> salaries for each position will not be allowed to exceed a
> maximum amount determined by position. If a system earns a
> position, but the position is vacant, funding will be based on
> minimum salaries established for each position. Applicable
> benefit costs and PEEHIP will be calculated on these salary
> amounts utilizing projected rates for the next fiscal year.

**Fact:** Fleet renewal definition

> This is the amount of money to be used to update your school
> . bus fleet.
> Fleet Renewal budget requests are made to the legislature
> based on the average price of a Type C (Standard) 72-
> passenger bus with a 10-year depreciation schedule. Final
> allocations are based on an approved amount established by
> the legislature that is multiplied by the number of eligible
> route buses that are 10 years or less in age that run morning
> and afternoon routes. All fleet renewal funds must be spent
> for new bus purchases or debt payments for new buses.

**Fact:** Capital purchase definition

> This amount represents the annual estimated total of the
> statewide 3.0 mills of ad valorem earmarked for education.
> These funds shall be used for costs related to capital
> improvements of public school facilities. This appropriation
> of Public School Funds is contained in the ETF budget and is
> allocated using a formula based on a system's ability to raise
> local revenues. This formula has a variable matching scale
> and guarantees that each local board will receive the same
> amount per pupil (ADM) in matched funds. In order to
> receive funds from this appropriation, the LEA must develop
> and maintain a comprehensive, long-range Capital Plan
> addressing the facility, educational technology and
> equipment needs of the local board of education.

**Fact:** 10-mill local match: how it is measured

> Local Funds-Foundation Program
> This is the amount of local funds required by your system to
> set aside as a "match" to receive state foundation funds. The
> amount for your local match is determined by the assessed
> value of one local district mill of property tax (as reported on
> your Supplemental II Report which is a part of your annual
> Financial Statement) multiplied by 10.

**Fact:** Capital purchase local match

> Local Match-Capital Purchase
> This is the amount of local funds required to match the
> Capital Purchase allocation for your school system. The
> required local matching funds are based on the value of 1
> mill of district ad valorem tax per ADM in your school system
> in relation to the school system with the highest value of 1
> mill of district ad valorem tax per ADM. This local matching
> amount may be made by local expenditures for capital
> improvements or debt service payments for capital
> improvements.

### A19. FY 2027 Countywide Tax Distribution letters

- Type: agency document
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: October 5, 2026
- URL: https://www.alabamaachieves.org/wp-content/uploads/2026/10/RD_FR_2026108_FY2027CountywideTaxDist_v1.pdf
- Accessed: 2026-12-27
- Pinpoint: letters for Blount, Franklin and Jefferson counties
- File: countywide-tax-fy27.txt
- Note: The Jefferson table includes a charter school (805 i3 Academy).

**Fact:** Rule for splitting countywide taxes; fiscal year October 1 to September 30

> The Code of Alabama ,1975, §16-13-31, provides that receipts from countywide taxes collected for
> the purpose of participating in the Foundation Program shall be distributed to local boards of
> education within the county, based on their total Foundation Program calculated costs. Unless I
> have approved an alternative distribution plan, the percentages given for each school system
> identified below should be used in distributing receipts from countywide taxes for the fiscal year
> October 1, 2026, through September 30, 2027.

**Fact:** Blount County split

> 005 Blount County 0.8434970
> 178 Oneonta City 0.1565030
> Total 1.0000000

**Fact:** Franklin County split (Russellville City)

> 030 Franklin County 0.5776793
> 189 Russellville City 0.4223207
> Total 1.0000000

**Fact:** Jefferson County split (Birmingham, Mountain Brook)

> 037 Jefferson County 0.3581229
> 113 Bessemer City 0.0318122
> 114 Birmingham City 0.2145750
> 137 Fairfield City 0.0131357
> 157 Homewood City 0.0485923
> 158 Hoover City 0.1093075
> 167 Leeds City 0.0211315
> 171 Midfield City 0.0102881
> 175 Mountain Brook City 0.0481750
> 197 Tarrant City 0.0124857
> 202 Vestavia Hills City 0.0710425
> 205 Trussville City 0.0494836
> 805 i3 Academy 0.0118480
> Total 1.0000000

### A20. K-12 Education Funding Overview (Legislative Fiscal Officer presentation)

- Type: agency document (Legislative Services Agency)
- Issuing body: Legislative Services Agency, Fiscal Division
- Date: May 21, 2024
- URL: https://alaleg.gov/files/pdf/lsa/Fiscal/Presentations/K-12-Education-Funding.pdf
- Accessed: 2026-12-27
- Pinpoint: slides 6, 8, 9, 17, 18, 20
- File: a-lfo.txt

**Fact:** Adoption and implementation

>  The Foundation Program was adopted in 1995
>  Response to the “Equity Funding Lawsuit”
>  Implementation began with the 1995-96 school

**Fact:** Constitutional 10 mills (section number as the slide gives it)

>  Section 269.08, of the Constitution of Alabama
> of 2022 requires each school district in the
> state to levy and collect at least 10 mills of
> local property taxes from taxpayers.

**Fact:** Property value alone determines the split

>  Affluence is determined solely by the value
> of property in each school system’s
> boundaries.

**Fact:** OCE

>  OCE was created to provide state financial support
> for non-certified personnel (school secretaries,
> custodians, cafeteria workers, and teacher aides).
>  It also includes funds to pay utilities, operations,
> maintenance, and substitute teachers.
>  It is funding for costs other than teacher units and
> for current operations (not debt or capital outlay).
>  Though it has specific, intended funding purposes,
> its annual calculation is not governed by a set
> formula, nor does it appear as a line item in the
> budget.
>  OCE allotments are annually calculated based on
> an allocation “per earned unit.”
>  The allocation changes annually based on funds

**Fact:** Local units

>  “Local Unit” is the term used to describe
> any teachers employed by a school system
> above the allocation determined through
> the divisor system.
>  Most of these local units are assigned in
> middle and high school because the
> divisors are much higher in these upper
> grades, resulting in fewer specialty
> teachers.
>  All costs related to a local unit are paid by
> the local school system.

**Fact:** Weighted units are inside the divisors

>  It is arbitrarily assumed that 5% of the population
> needs Special Education services and that they
> require 2 ½ times the instructional assistance
> provided to other students.
>  For Career Technical Education, the weight is 7.4%
> of students multiplied by 1.4 in grades 7-8 and
> 16.5% of students multiplied by 2.0 in grades 9-12.
>  The “weights” are assumed to be included in the
> divisor calculations, and no additional teachers are
> allocated regardless of the number of students,
> programs, or services offered in these areas.

### A21. Charter school amendments, H.B. 363 of the 2023 Regular Session (amending Code § 16-6F-9 among others)

- Type: public act (enrolled text)
- Issuing body: Alabama Legislature
- Date: 2023
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2023RS/HB363-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: funding subdivisions b-f
- File: a-hb363-enr.txt
- Note: Act number not seen. Enrolled text only; not current Code. The extraction runs struck and inserted words together; check the page before quoting.

**Fact:** State funds follow the student

> b. For each of its students, a public charter school
> shall receive the same amount of state funds, including funds
> earmarked for the Foundation Program transportation, school
> nurses, technology coordinators, and other line items that may
> be included in the appropriation for the Foundation Program
> Fund, that, for the then-current fiscal year, would have
> otherwise been allocated on behalf of each public charter
> school student to the local school system where the student
> resides. This amount shall reflect the status of each student
> according to grade level, economic disadvantage, limited
> English proficiency, and special education needs.

**Fact:** Local tax revenue follows the student

> c. For each of its students, a public charter school
> shall receive the same amount of local tax revenue, that, for
> the then-current fiscal year, would have otherwise been
> allocated on behalf of each public charter school student to
> the local non-charter public school of each student's
> residence, excluding those funds already earmarked through a
> vote of the local school board for debt service, capital
> expenditures, or transportation. As necessary, the department
> shall promulgate processes and procedures to determine the
> specific local revenue allocations according to the Foundation
> Program for each public charter school.

**Fact:** Payment and exclusions

> to conversion public charter schools by the local school
> system on the same schedule as funds are forwarded to local
> school systems by the department. The local funds described in
> paragraph c. shall be forwarded on a quarterly basis to the
> public charter school by the local educational agency of the
> student's residence, notwithstanding the oversight fee
> reductions pursuant to Section 16-6F-6. Additionally, any
> local revenues restricted, earmarked, or committed by
> statutory provision, constitutional provision, or board
> covenant pledged or imposed by formal action of the local
> board of education or other authorizing body of government,
> shall be excluded by the local educational agency of the
> student's residence when determining the amount of funds to be
> forwarded by the agency to the public charter school.
> e. The maximum annual local tax allocation forwarded to
> a start-up public charter school from a local school system
> shall, for each student, not exceed the per student portion of
> the state required 10 mill ad valorem match.

### A22. Financial Reports (index page for state funding)

- Type: agency document (web page)
- Issuing body: Alabama State Department of Education (ALSDE)
- Date: undated
- URL: https://www.alabamaachieves.org/reports-data/financial-reports/
- Accessed: 2026-12-27
- Pinpoint: Foundation Reports list
- File: a-finreports.txt
- Note: The page has no definitions of unit, OCE or fleet renewal. Its ADM entry is a heading.

**Fact:** FY 2027 reports posted

> FY 2027 LEA Units by School
> FY 2027 State Allocation
> FY 2027 Supplemental School
> FY 2027 Allocation by District
> FY 2027 Supplemental District
> FY 2027 Summary of Teacher Type
> FY 2027 Countywide Tax Distribution

## Table source for smaller lines (amounts quoted in A3, A4)

| Line | FY 2026 (Act 2025-270) | FY 2027 (Act 2026-380) |
|---|---|---|
| School nurses | $89,556,877 | $96,448,015 |
| Technology coordinators (Information Technology Services) | $23,312,920 (A13) | $23,779,178 |
| Career tech operations and maintenance | $10,000,000 | $10,000,000 |
| Math and science teachers (TEAMS matrix) | $72,000,000 | $81,000,000 |
| Special education teacher stipend | $7,904,000 | $7,904,000 |
| Department at-risk program | $5,558,367 | $5,608,367 |
| Parental leave | $9,600,000 | $9,600,000 |
| Start-up charter schools (FY 2026 label: Current Units) | $2,000,000 | $2,000,000 |
| High needs special education grants | $14,000,000 | $14,000,000 |
| Alabama Numeracy Act | $95,000,000 | $114,000,000 |
| Alabama Reading Initiative | $151,950,000 | $151,950,000 |
| K-3 reading coaches (within the Reading Initiative) | $36,800,000 | $36,800,000 |

## Not found

- **Acts 95-313 and 95-314 (1995) and Act 2021-166.** Tried: alaleg.gov enrolled paths for 2021 S.B. 9 (two, both 404); the Secretary of State's Legislative Acts page, whose search is on arc-sos.state.al.us, which disallows all agents; two web searches, which gave no official copy. The secondary and reprint results were not opened. Student growth is quoted from the rule (A1) and the Department guide (A18) instead.
- **Which year's tax yield sets the 10-mill share.** A18 says the value of one district mill as reported on the Supplemental II Report in the annual financial statement, without naming the year. Rule .04 names the prior year for capital purchase only. Searched the rule, the guide, the Budget Fact Book and two web searches.
- **How charter students are handled in a district's 10-mill computation.** Charter rows in the workbook (A16 source file) show 0 local funds; A21 caps the local amount sent to a start-up charter at the per-student 10-mill match. No source opened states more.
- **Department glossary definitions of unit, OCE and fleet renewal.** The State and Federal Glossary of Terms pages are report-card glossaries (a-state-gloss.txt, a-gloss.txt). Definitions are quoted from A1, A18 and A20.
- **Amounts of any floor payment.** Neither allocation table shows which districts received the floor amount rather than the weighted amount.
- **H.B. 237 (2026) act number.**

## Needed from the owner

- Code of Alabama §§ 16-13-231, 16-13-231.1, 16-13-232, 16-13-234, 16-13-238 (Foundation Program, growth, local effort, penalty).
- §§ 16-13-31 (countywide tax split), 16-13-360 to 16-13-368 (RAISE as codified), 16-6F-9 (charter funding), 16-22-20 (technology director), Article 15 of chapter 13 (math and science teachers).
- Constitution of Alabama of 2022, section 269.08 (the number A20 gives for the 10-mill requirement; owner/TO-SAVE.md lists 256 and 217 only).

## Conflicts

1. Rule FY labels and divisors: rule says FY2026 with 19.34; FY 2026 act says 19.70; FY 2027 act says 19.34.
2. RAISE floor: rule .06(1)(g) gives FY 2025 amounts "For FY 2026"; FY 2027 act holds to FY 2026 amounts.
3. Charter weight condition: RAISE Act (10 mills) against both appropriations acts (report card grade).
4. FY 2027 state totals: May state workbook against December district workbook (see Cautions).
5. Rule 290-2-1-.06 history cites Acts 2025-257 and 2025-270 as authority; its text cites 2025-257 and 2026-380.

# Part B: revenue, property tax and reform history

# Part B: revenue, property tax and reform history

Gathered 2026-12-27. Law text that is already in part S is not repeated: see part S for Code 16-13-31, 16-13-230 to 239, 16-13-360 to 368, 16-6F-9, 16-6F-10, 16-6J-1 to 4 and 8, 16-6D-8, 16-6D-9, 29-9-2 to 4, 40-7-25.1, 40-8-1, 40-8-3, 40-9-19, 40-12-4 and Constitution 211.02, 214 to 217, 256, 260, 260.02, 269, 269.01, 269.02 and 269.08. Arithmetic marked "computed" is mine, not the source's. PDF extracts keep the page layout, so some quotes are short.

## 1. Revenue (NCES) and Shanker profile


### B1. Revenues and Expenditures for Public Elementary and Secondary Education: FY 2024 (NCES 2026-008)

- Type: agency document
- Issuing body: National Center for Education Statistics
- Date: April 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-27
- Pinpoint: Tables 1, 2 and 4
- File: b-nces24.txt


**Fact:** Table 1 units and columns (dollars in thousands)

> Table 1. Source of revenues and type of expenditures for public elementary and secondary education, by state or jurisdiction: FY 2024
> Revenues [in thousands of dollars] Expenditures [in thousands of dollars]
> State or jurisdiction Total Local1 State Federal2 Total Total current3 Capital outlay4 Other5


**Fact:** Alabama, FY 2024: total $13,032,714 thousand; local $4,035,876; state $6,845,424; federal $2,151,415

> Alabama 13,032,714 4,035,876 6,845,424 2,151,415 12,079,924 10,229,476 1,507,108 343,340


**Fact:** Table 2 is total revenues per pupil, adjusted to FY 2024 dollars

> Table 2. Amounts and percentage changes of inflation-adjusted total revenues per pupil, by year and state or jurisdiction:
> FY 2022 through FY 2024


**Fact:** Alabama revenue per pupil: FY 2022 $15,831; FY 2023 $16,259; FY 2024 $17,408

> Alabama 15,831 16,259 2.7 17,408 7.1 5


**Fact:** NCES's reason for the FY 2024 increase

> 5 In Alabama for FY 24, the increase in revenue can be attributed to an increase in the state allocation for reading and math programs.


**Fact:** Table 4: FY 2024 membership 748,650; current spending per pupil $13,664

> Alabama 748,650 13,664 7,460 5,350 1,105 633 417 778 1,435 636 346 854 0


**Fact:** Alabama's NCES fiscal year

> Alabama and Washington, DC runs from October 1 through September 30,


Computed from Table 1, in whole dollars (source is in thousands):

| Source | Amount | Share | Per student (amount / 748,650) |
|---|---|---|---|
| State | $6,845,424,000 | 52.5% | $9,144 |
| Local | $4,035,876,000 | 31.0% | $5,391 |
| Federal | $2,151,415,000 | 16.5% | $2,874 |
| Total | $13,032,714,000 | 100% | $17,408 |

Latest report: the newest First Look I used is FY 2024. Hawaii's research (2026-12-23) found no FY 2025 edition.

**Shanker / Rutgers profile URL** (secondary; returned HTTP 200, content not read): https://schoolfinancedata.org/sites/default/files/data/profiles26_al.pdf


## 2. Education Trust Fund (ETF)


### B2. A Legislator's Guide to Alabama's Taxes, 2025

- Type: agency document
- Issuing body: Legislative Services Agency, Fiscal Division
- Date: February 2025
- URL: https://alaleg.gov/files/pdf/lsa/Fiscal/TaxGuide/2025_Tax_Guide.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pages 5, 14-18, 66-67, 118-119, 138-143, 148-151
- File: b-tg2025.txt
- Note: Section numbers are those of the 2022 constitution. No 2026 edition at the parallel address (404). Its distribution lists control over summaries.


**Fact:** ETF receipts by tax, FY 2021 to FY 2024: income tax

> Income Tax 5,643,876,383 7,182,568,354 7,032,093,931 7,267,128,927


**Fact:** Sales tax and use tax lines

> Mobile Telecomm Tax 7,854,607 Sales Tax 2,320,781,188 2,479,655,623 2,592,614,517 2,543,942,368
> Store Licenses 114,194 113,521 113,769 121,944
> Unclassified 4,630 - 43,234 Use Tax 189,176,846 224,561,280 240,194,523 236,328,040


**Fact:** Utility tax line

> Utility Tax 379,592,951 406,487,071 421,950,643 425,813,175


**Fact:** Income tax earmark: homestead reimbursement first, the rest to the ETF only for teachers' salaries

> After deducting cost of collection and current year refunds:
> 1. That portion of revenues necessary to reimburse the Property Tax Relief Fund for state homestead ad valorem tax
> exemptions is deposited into the State General Fund, the State Soldiers' Relief Fund, and the Public-School Fund.
> 2. The balance is deposited into the Education Trust Fund solely for the payment of public-school teachers' salaries.


**Fact:** Use tax: remote use tax 75/25, other remainder 53/47 (General Fund/ETF)

> a. Remote use tax amounts, 75% to the State General Fund and 25% to the Education Trust Fund;
> b. Beginning October 1, 2015, any remaining amounts, 53% to the State General Fund and 47% to the
> Education Trust Fund.
> 4.


**Fact:** Utility taxes

> 1. After deducting the cost of collection, $14.6 million of the Utility Gross Receipts Tax is deposited into the Special
> Mental Health Fund.
> 2. The remainder of the Utility Gross Receipts Tax and all of the Utility Service Use Tax is deposited into the
> Education Trust Fund.


**Fact:** Sales tax debt service goes to the Public School and College Authority

> 7. Amounts for debt service is distributed to the Alabama Public School and College Authority.


### B3. Alabama State Tax Collections, 2025

- Type: secondary
- Issuing body: Public Affairs Research Council of Alabama (PARCA)
- Date: October 2026 upload
- URL: https://parcalabama.org/wp-content/uploads/2026/10/Alabama-State-Tax-Collections-2025.pdf
- Accessed: 2026-12-27
- Pinpoint: 'The Education Trust Fund'
- File: b-parca-tax.txt


**Fact:** Share of income and sales/use taxes

> The ETF1 receives the receipts of state sales and use tax, income tax, plus a handful
> of other revenue streams, as shown below. Income taxes, as well as sales and use
> taxes, comprise 96% of these sources.


### B4. Legislative Budget Fact Book 2026

- Type: agency document
- Issuing body: Legislative Services Agency, Fiscal Division
- Date: 2026 (figures as of October 31, 2025)
- URL: https://alaleg.gov/files/pdf/lsa/Fiscal/BudgetFactBook/2026-BFB.pdf
- Accessed: 2026-12-27
- Pinpoint: Proration pp. 2-3; Rainy Day p. 5; Rolling Reserve pp. 5-7; receipts p. 19
- File: budget-fact-book-2026.txt


**Fact:** Proration clause (constitution section 213)

> Section 213 of the Constitution of Alabama of 2022 provides that no warrants shall be drawn on
> the State Treasury unless sufficient revenues are available. In such instances, any expenditure
> from any funds that have insufficient revenue shall be prorated so that only available revenues


**Fact:** ETF Rainy Day Account: 6.5 percent; balance $756,436,441 on September 30, 2025

> Section 260.02 of the Constitution of Alabama of 2022 reestablished the ETF Rainy Day Account
> within the Alabama Trust Fund. The maximum amount available for withdrawal equals 6.5% of
> the ETF appropriations and transfers for the prior fiscal year less any amounts previously
> withdrawn that have not been repaid. The Legislature must replenish the Account with six years
> after withdrawal. Available fund balance on September 30, 2025: $756,436,441.


**Fact:** Rolling Reserve Act cap: lesser of the two limits

> The Rolling Reserve Act (as last amended by Act 2023-390) establishes the maximum amount
> that may be appropriated from the Education Trust Fund (ETF) in any fiscal year as the lesser of
> the Fiscal Year Appropriation Cap or the secondary spending limit.


**Fact:** Cap built on last completed year's recurring revenue and a 15-year trimmed average

> cap is calculated by taking the sum of total recurring revenues deposited into the ETF in the last
> completed fiscal year preceding the calculation year and adjusting this amount up or down by the
> following:
> 1. The average annual percentage change in recurring revenues for the 15 most recently
> completed fiscal years preceding the date on which the calculation is made, excluding
> the highest and the lowest years from the calculation.


**Fact:** Secondary spending limit: 106.0 percent (FY 2026), 105.75 percent (FY 2027 on)

> The secondary spending limit equals 106.0 percent of Education Trust Fund Base Appropriations
> for the fiscal year ending September 30, 2026, and 105.75 percent for the fiscal year ending
> September 30, 2027, and each fiscal year thereafter.


**Fact:** Budget Stabilization Fund

> An amount up to 1% of the previous year’s ETF appropriations shall be transferred to the ETF
> Budget Stabilization Fund annually until the Fund reaches 10% of the previous year’s
> appropriations from the ETF. Any monetary interest that accrues to this Fund will be retained by
> the Fund. Funds in the Budget Stabilization Fund may be used only to prevent proration in the
> Education Trust Fund.


**Fact:** Advancement and Technology Fund: half of remaining excess, up to $1 billion

> 50% of the excess revenues remaining after the transfer into the ETF Budget Stabilization Fund
> shall be transferred to the ETF Advancement and Technology Fund, not to exceed one billion
> dollars in any fiscal year. Any amount of the available balance in the fund may be appropriated by
> and through an independent supplemental appropriation act and used for the following
> nonrecurring expenses:


**Fact:** Educational Opportunities Reserve Fund: 20 percent

> 20% of the excess revenues remaining after the transfer into the ETF Budget Stabilization Fund
> shall be transferred to the Educational Opportunities Reserve Fund. Amounts in the Educational
> Opportunities Reserve Fund may be withdrawn by and through an independent supplemental
> appropriation act to provide one-time funding for the following purposes only:


**Fact:** ETF actual receipts and expenditures, FY 2024 and FY 2025

> 2024 $10,660,548,592 2.20% $11,316,853,158 1.32%
> 2025 $10,926,214,619 2.49% $11,637,483,706 2.83%


Reserve accounts and the cap statute: see part S (S9, S23 to S25).


### B5. Education Trust Fund comparison sheet for FY 2027, H.B. 238 (Act 2026-380)

- Type: agency document
- Issuing body: Legislative Services Agency
- Date: 2026
- URL: Saved in the repository's source-text/ by the main session; URL not recorded in the file
- Accessed: 2026-12-27
- Pinpoint: Pages 21-22
- File: etf-fy27-comparison.txt
- Note: A comparison sheet, not the act.


**Fact:** Columns are FY 2026 budgeted, governor, House, enacted. Grand total ETF: $9,909,416,539 (FY 2026) and $10,479,207,990 (FY 2027 enacted)

> 653 GRAND TOTAL ETF 9,909,416,539 10,479,207,990 10,479,207,990 10,479,207,990


**Fact:** The grand total is the budget act ($10,461,075,259) plus private schools ($1,832,572) and Tuskegee ($16,300,159, H.B. 240)

> 650 ETF APPRO. (BUDGET BILL) 9,891,823,803 10,461,075,259 10,461,075,259 10,461,075,259 651 ETF APPRO. (PRIVATE SCHOOLS) 1,776,157 1,832,572 1,832,572 1,832,572 652 ETF APPRO. (STATE RELATED SCHOOL) 15,816,579 16,300,159 16,300,159 16,300,159


### B6. FY 2026 supplemental appropriation, H.B. 235, enrolled

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: 2026 Regular Session
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB235-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Title; sections 1 and 6
- File: b-HB235.txt
- Note: Act number not printed on the enrolled copy.


**Fact:** $419,717,091 from the ETF for FY 2026

> To make supplemental appropriations for the fiscal
> year ending September 30, 2026, from the Education Trust Fund
> to various agencies and entities in a total amount of
> $419,717,091


**Fact:** $25,000,000 for bus fleet renewal or bus debt

> Education for fleet renewal, $25,000,000. This appropriation
> shall be distributed according to the fleet renewal guidelines
> to be used for the purchase of school buses or the retirement
> of school bus debt.


### B7. FY 2026 Advancement and Technology Fund appropriation, H.B. 236, enrolled

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: 2026 Regular Session
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB236-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Title
- File: b-HB236.txt
- Note: Part A or the May 2026 Department memo may give the act number (search result: Act 2026-600, not verified).


**Fact:** $275,100,000 higher education; $570,000,000 and $4,900,000 K-12; $150,000,000 career-tech matching grants (computed total $1,000,000,000)

> To make supplemental appropriations from the Education
> Trust Fund Advancement and Technology Fund for the fiscal year
> ending September 30, 2026, to the public institutions of
> higher education in the amount of $275,100,000; to the
> Department of Education to be allocated to the local boards of
> education and other entities, in the amount of $570,000,000;
> to the Department of Education to be allocated to local boards
> of education, in the amount of $4,900,000; and to the
> Department of Education to be allocated to the local boards of
> education for matching grants for career and technical
> education, in the amount of $150,000,000.


### B8. Transfer from the Educational Opportunities Reserve Fund, H.B. 237, enrolled

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: 2026 Regular Session
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB237-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Title
- File: b-HB237.txt


**Fact:** $500,000,000: $399,150,000 to the RAISE Fund and $100,850,000 to CHEER

> To transfer $500,000,000 from the Educational
> Opportunities Reserve Fund for the fiscal year ending September
> 30, 2026, as follows: $399,150,000 to the Renewing Alabama's
> Investment in Student Excellence (RAISE) Fund; and $100,850,000
> to the College and Higher Education Excellence and Results
> (CHEER) Fund.


### B9. Budget Watch: Tracking the 2027 Education Trust Fund Budget

- Type: secondary
- Issuing body: A+ Education Partnership
- Date: April 2026
- URL: https://aplusala.org/blog/2026/04/02/budget-watch-tracking-the-2027-education-trust-fund-budget/
- Accessed: 2026-12-27
- Pinpoint: April 9 entry
- File: b-aplus.txt


**Fact:** Signed April 9, 2026; the four parts of the package

> On April 9, 2026, Governor Ivey signed the FY 2026-2027 Education Budget Package into law. This includes the $10.5 billion Education Trust Fund Budget, $419.7 million FY 2026 Supplemental Budget, $1 billion Advancement and Technology Fund, and $500 million from the Education Opportunities Reserve Fund.


**Reconciliation of the reported totals (computed; only B9 names the four parts, and it does not print a sum):**

| Figure | What it covers |
|---|---|
| $10,461,075,259 | H.B. 238 budget act alone, FY 2027 |
| $10,479,207,990 ("$10.48 billion") | H.B. 238 plus private schools and Tuskegee |
| $10,898,925,081 ("$10.9 billion") | $10,479,207,990 plus the FY 2026 supplemental $419,717,091 |
| $11,898,925,081 | plus the $1,000,000,000 Advancement and Technology Fund act (FY 2026 money) |
| $12,398,925,081 ("$12.4 billion") | plus the $500,000,000 reserve transfer |

The $10.9 billion and $12.4 billion readings are matches by arithmetic, not statements in a primary source. The last three rows mix FY 2026 and FY 2027 money. FY 2026 original ETF: $9,909,416,539 (B5).


## 3. Property tax


Classes, the lid, voter approval of higher rates, school millage amendments, the state levy and homestead statute: see part S (S2 to S8, S26, S27). Below is what the law text does not give.


### B10. Legislator's Guide to Alabama's Taxes, 2025: ad valorem tax

- Type: agency document
- Issuing body: Legislative Services Agency
- Date: February 2025
- URL: https://alaleg.gov/files/pdf/lsa/Fiscal/TaxGuide/2025_Tax_Guide.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pages 14-18 (printed 13-17) and legislative history pp. 148-151
- File: b-tg2025.txt


**Fact:** Class table with maximum tax as percent of market value and in mills

> I All property of utilities 30% 2.00% 66.7
> II All property not otherwise classified 20% 1.50% 75
> III
> All agricultural, forest and single-family,
> owner-occupied residential property,
> including owner-occupied residential
> manufactured homes, located on land owned
> by the manufactured homeowner, and
> historical buildings and sites
> 10% 1.00% 100
> IV
> All private passenger automobiles and motor
> trucks of the type commonly known as
> “pickup trucks” used for personal use 15% 1.25% 83.3


**Fact:** State rate 6.5 mills; 7 percent cap

> State levy of 6.5 mills per dollar of assessed value. (A mill is 1/1000


**Fact:** Cities outside the lid

> 6 Total (including state and all applicable local levies) payable per taxpayer per property. The cities of Mountain Brook, Vestavia Hills
> and Huntsville are exempted from the ceiling by Section 217 “Lid Bill.” Other cities may be exempted by constitutional amendment.


**Fact:** Where the 6.5 mills go: 3 to the Public School Fund

> 1. 3 mills to the Public School Fund
> 2. 2.5 mills to the State General Fund


**Fact:** State ad valorem collections (all 6.5 mills), FY 2024

> 2024 547,996,908 12.04


**Fact:** The five school levies, their sections, and how each election starts

> Mills Constitutional Authorization Implementation Status
> 1 – Countywide Section 269 Section 16-13-160. Upon petition of at least 200
> qualified electors to the county commission, an election
> is held and a 3/5 approval required.
> 3 – Countywide Section 269.01 Section 16-13-180. Upon petition of at least 200
> qualified electors to the county commission an election
> is held.
> 3 – District Section 269.02 Section 16-13-180. Upon the request of county or city
> board of education to the county commission, an
> election is held.
> 5 – Countywide Section 269.04 Because of conflicting language in the Section, it is
> recommended that both a petition of 200 electors and a
> request by the local board of education be made to the
> county commission for an election.
> 3 – District Section 269.05 Lacking implementation language in the Section, the
> procedures for Section 269.02 (above) should be
> followed.


**Fact:** Other ways to add millage: section 217, local amendment, general amendment

> • Local governments may levy additional mills for schools or other purposes
> o under the provisions of Section 217 (“Lid Bill”) outlined under Constitutional Authority,
> o by local constitutional amendment, or
> o by general constitutional amendment.
> o A general constitutional amendment requires passage of a legislative act by 3/5 votes of both houses and
> statewide approval of voters.
> o A local constitutional amendment requires passage of a legislative act by 3/5 votes of both houses with no
> dissenting votes cast and approval of the Local Constitutional Amendment Commission with subsequent
> approval only by voters in the affected area. If there is a dissenting vote, then statewide approval is required.


**Fact:** Countywide and district school revenue

> • Countywide school mill revenues are distributed to local school districts on the basis of the total calculated costs
> of the Foundation Program for those local school districts.
> • District school mill revenues are distributed directly to the district school system.


**Fact:** History: 1971, Amendment 325 (now section 217), 1.5 percent limit

> Acts 1971, 3rd Ex. Sess., No. 116, p. 4339, (Constitutional Amendment No. 325, now appearing as Section 217 of the
> Official Recompilation of the Constitution of Alabama of 1901.)


**Fact:** History: 2000, Amendment 669 (section 269.07)

> Acts 2000, No. 242, p. 386 (Constitutional Amendment No. 669, now appearing as Section 269.07 of the Official
> Recompilation of the Constitution of Alabama of 1901.)
> Removed the requirement that at least a 3 mill county school tax must be levied before a 3 mill district school tax may
> be levied under Amendment No. 3.


**Fact:** History: 2005, Amendment 778 (section 269.08), 10 mills from October 1, 2006

> Acts 2005, 1st Ex. Sess., No. 215, p. 423 (Constitutional Amendment No. 778, now appearing as Section 269.08 of the
> Official Recompilation of the Constitution of Alabama of 1901.)
> Proposed a constitutional amendment to require 10 mills of ad valorem tax in each public school district (no longer “or
> equivalent”) beginning October 1, 2006.


**Fact:** History: 2024, Act 2024-344

> Limited the assessed value of Class II and Class III properties for ad valorem tax purposes to not more than a seven
> percent increase in the assessed value of the property from the previous year's assessed value until the fiscal year
> beginning October 1, 2027, with exceptions..


Old and new section numbers seen: Amendment 325 to section 217; Amendment 373 (1978) is the current lid (the guide cites section 217, proposed by Act 1978-6); Amendment 669 to section 269.07; Amendment 778 to section 269.08. The guide writes these as 1901 recompilation numbers that carry into 2022.


### B11. Property Tax Assessment; Homestead Exemptions; Current Use (three pages)

- Type: agency document
- Issuing body: Alabama Department of Revenue
- Date: undated web pages
- URL: https://www.revenue.alabama.gov/property-tax/homestead-exemptions/ ; .../property-tax-assessment/ ; .../current-use/
- Accessed: 2026-12-27
- Pinpoint: Tables
- File: b-homestead-exemptions.txt, b-current-use.txt, b-property-tax-assessment.txt


**Fact:** Assessed value formula

> Appraised Value x Property Classification = Assessed Value


**Fact:** State homestead exemptions

> | Not age 65 or older | Not more than $4,000 | Not more than 160 acres | None
>  | Age 65 and over | No maximum amount | Not more than 160 acres | None
>  | Permanent & Total Disability Regardless of Age | No maximum amount | Not more than 160 acres | None
>  | Blind, Regardless of Age | No maximum amount | Not more than 160 acres | None


**Fact:** County homestead exemptions, including which reach county school tax

> County Homestead Exemptions
>  | Eligibility | Assessed Value Limitation | Land Area Limitation | County School Tax Collected | Income Limitation
>  | Not age 65 or older | *Not more than $2,000 | Not more than 160 acres | Yes | None
>  | Age 65 and over | *Not more than $2,000 | Not more than 160 acres | Yes | Adjusted Gross Income of $12,000 or more (State Tax Return)
>  | Age 65 and over | Not more than $5,000 | Not more than 160 acres | No | Adjusted Gross Income of $12,000 or more (State Tax Return)
>  | Age 65 and over | No maximum amount | Not more than 160 acres | No | Not more than $12,000 (Combined Taxable Income-Federal Tax Return)
>  | Permanent & Total Disability Regardless of Age | No maximum amount | Not more than 160 acres | No | None
>  | Blind, Regardless of Age | Not more than $5,000 | Not more than 160 acres | No | None
> *The Counties, Municipalities, or other taxing authority may grant a Homestead Exemption up to $4,000 in assessed value.


**Fact:** Current use dates from a 1978 act

> In 1978, the legislature passed an act enabling the valuation of farm and timberland at its current use value instead of market value.


**Fact:** Current use definition

> Current use value – The value of eligible taxable property based on the use being made of that property on October 1 of any taxable year; provided, that no consideration shall be taken of the prospective value such property might have if it were put to some other possible use.


**Fact:** 1982 formula

> In 1982, the legislature amended Title 40-7-25.1 to include a definite formula for the calculation of current use values.


**Fact:** Rollback: three years of back tax on conversion

> The calculation of additional taxes is for the three years preceding the tax year beginning on the October 1 following the conversion of the property.


### B12. H.B. 73 of the 2024 Regular Session (7 percent assessment cap), enrolled; Act 2024-344

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: passed May 8, 2024
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2024RS/HB73-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Section 1(b) to (d)
- File: b-cap.txt
- Note: Act text, not current Code. Act number from B10 and B13.


**Fact:** 7 percent limit on Class III and Class II

> (b)(1) Class III properties, as defined in Section
> 40-8-1, Code of Alabama 1975, shall be limited to not more
> than a seven percent increase in the assessed value of the
> property from the previous year's assessed value.
> (2) Class II properties, as defined in Section 40-8-1,
> Code of Alabama 1975, shall be limited to not more than a
> seven percent increase in the assessed value of the property
> from the previous year's assessed value.
> (c)


**Fact:** Exceptions: never assessed, additions and new construction

> (c) The limitations provided for in subsection (b)
> shall not apply to:
> (1) Real property that has never been assessed.
> (2) Additions or improvements to real property,
> including new construction. This shall not include repairs to


**Fact:** Exceptions: change of class or ownership, tax increment district

> (3) Change to the classification of the property.
> (4) Change in ownership of the property, except for any
> of the following:
> a. Transfers between spouse or family members for no or
> nominal consideration, including upon death of owner.
> b. Transfers due to redemption after foreclosure of a
> mortgage, tax sale, or tax lien.
> (5) Property located in a tax increment district
> created pursuant to Chapter 99 of Title 11.


**Fact:** Effective dates and sunset

> (d) The limitations provided for in subsection (b)
> shall be effective October 1, 2024 and shall continue through
> the fiscal year beginning October 1, 2027.


### B13. 7% Cap Information, HB73 (Act 2024-344)

- Type: agency document
- Issuing body: Alabama Department of Revenue
- Date: undated web page
- URL: https://www.revenue.alabama.gov/property-tax/7-cap-information-hb73-act-2024-344/
- Accessed: 2026-12-27
- Pinpoint: 'Do the cap limitations sunset?'
- File: b-7-cap-information-hb73-act-2024-344.txt


**Fact:** First tax collections affected

> The base year for implementing this change was effective October 1, 2024, for tax collections beginning October 1, 2025.


**Fact:** Sunset

> The limitations will continue through the fiscal year beginning October 1, 2027.


I found no enacted 2026 property tax change to the cap or to school millage. A search result showed H.B. 167 of 2026 (introduced, would tie the cap to inflation); I did not open it or check its status.


## 4. Millage and tax yields, six example districts


### B14. Millage Rates by County, October 2026

- Type: agency document
- Issuing body: Alabama Department of Revenue, Property Tax Division
- Date: final dated 11.16.26 in the file name
- URL: https://www.revenue.alabama.gov/wp-content/uploads/2026/11/MILLS26-Final-11.16.26.pdf
- Accessed: 2026-12-27
- Pinpoint: County pages
- File: b-mills26.txt
- Note: Extraction runs labels and figures onto separate lines on a few pages; check the PDF page.


**Fact:** Blount County school levies (Oneonta is district 3)

> SCHOOL
> COUNTY WIDE 6.0
> DISTRICT 1 - COUNTY (1 MILL - SEC. 269.08) DISTRICT 2 - COUNTY (1 MILL - SEC. 269.08) 4.0
> 4.0
> DISTRICT 3 - ONEONTA 3.0
> TOTAL SCHOOL
> DISTRICT 1 10.0
> DISTRICT 2 10.0
> DISTRICT 3 9.0


**Fact:** Choctaw County school levies: 1.0 + 5.0 (section 269.08) + 4.0 = 10.0

> SCHOOL
> COUNTY WIDE 1.0
> COUNTY WIDE (SEC. 269.08) 5.0
> DISTRICT 4.0
> TOTAL SCHOOL 10.0


**Fact:** Perry County: 15.0 school mills, plus a county levy line marked education 2.7 mills

> SPECIAL GENERAL - EDUCATION 2.7 MILLS 9.0
> TOTAL COUNTY 25.5
> SCHOOL
> COUNTY WIDE 10.0
> DISTRICT 1 - ALL 5.0
> TOTAL SCHOOL
> DISTRICT 1 15.0


**Fact:** Russellville (district 3): county wide 5.5 + district 4.5 = 10.0

> SCHOOL
> COUNTY WIDE 5.5
> DISTRICT 6 - COUNTY 4.5
> DISTRICT 7 - COUNTY 4.5
> DISTRICT 3 - RUSSELLVILLE 4.5
> TOTAL SCHOOL
> DISTRICT 6 10.0
> DISTRICT 7 10.0
> DISTRICT 3 10.0


**Fact:** Russellville city: 23.6 mills, of which education 7.8

> RUSSELLVILLE (EDUCATION 7.8 MILLS) 23.6


**Fact:** Jefferson County school levies: Mountain Brook (district 17) 42.3; Birmingham (districts 30-39, 54, 63, 65) 24.0

> SCHOOL
> COUNTY WIDE 8.2
> DISTRICT (ALL EX BELOW) 21.9
> DISTRICT 12 - HOMEWOOD 15.1
> DISTRICT 17 - MT BROOK 34.1
> DISTRICT 18 - TARRANT 11.2
> DISTRICT 20 - VESTAVIA HILLS 15.1
> DISTRICT 30 - 39, 43, 54, 63, 65 - BHAM 15.8
> DISTRICT 52 - BESSEMER 5.4
> DISTRICT 55 - FAIRFIELD 5.8
> DISTRICT 58 - MIDFIELD 16.5
> DISTRICT 23, 66 - HOOVER 13.9
> TOTAL SCHOOL
> DISTRICT (ALL EX BELOW) 30.1
> DISTRICT 12 23.3
> DISTRICT 17 42.3
> DISTRICT 18 19.4
> DISTRICT 20 23.3
> DISTRICT 30 - 39, 54, 63, 65 24.0
> DISTRICT 52 13.6
> DISTRICT 55 14.0
> DISTRICT 58 24.7
> DISTRICT 23, 66 22.1


**Fact:** Jefferson municipal rates: Mountain Brook 46.7

> MOUNTAIN BROOK 46.7


**Fact:** Birmingham city (Jefferson part): 28.5, education 9.8

> BIRMINGHAM (EDUCATION 9.8 MILLS) 28.5


**Fact:** Shelby County, part of which lies in Birmingham: 16.0 school mills there

> SCHOOL
> COUNTY WIDE 16.0
> DISTRICT 2 - COUNTY (OUTSIDE HOOVER,
> BIRMINGHAM & VESTAVIA HILLS) 14.0
> DISTRICT 2 - COUNTY (INSIDE HOOVER) DISTRICT 2 - COUNTY (INSIDE BHAM, VESTAVIA HILLS) 6.0
> 0.0
> TOTAL SCHOOL
> DISTRICT 2 OUTSIDE 30.0
> DISTRICT 2 INSIDE HOOVER 22.0
> DISTRICT 2 INSIDE BHAM, VESTAVIA 16.0


**Fact:** Birmingham city (Shelby part): 36.2, education 7.7

> BIRMINGHAM (EDUCATION 7.7 MILLS) 36.2


Municipal "education" mills are inside city rates and are not in the school totals. How much of them reaches the school board is not stated.


### B15. FY 2027 Allocation by District workbook, version 3 (local funds rows)

- Type: agency document
- Issuing body: Alabama State Department of Education
- Date: December 11, 2026
- URL: Workbook saved at research/alabama/dl/RD_FIN_FR_20261211_FY2027AllocationbyDistrict_v3.xlsx; part A (A16) records the URL
- Accessed: 2026-12-27
- Pinpoint: Sheet 'FY 2027 Allocation by District', 'Local Funds' rows
- File: b-local-rows.txt
- Note: Rows extracted by script: column letter=value. 10-mill figures are the required local share, not actual collections.


**Fact:** District 005: required 10 mills (FY 2027 in column N, FY 2026 in column V) and capital purchase match

> 005 A=  Foundation Program | H=(10 Mills) | N=5725140 | Q=(10 Mills) | V=5548070 | Y=177070
> 005 A=  Capital Purchase | H=(0.333446 Mills) | N=191129 | Q=(0.370349 Mills) | V=205791 | Y=-14662
> 005 A=Total Local Funds


**Fact:** District 012: required 10 mills (FY 2027 in column N, FY 2026 in column V) and capital purchase match

> 012 A=  Foundation Program | H=(10 Mills) | N=3851080 | Q=(10 Mills) | V=3845610 | Y=5470
> 012 A=  Capital Purchase | H=(0.333446 Mills) | N=128429 | Q=(0.370349 Mills) | V=142273 | Y=-13844
> 012 A=Total Local Funds


**Fact:** District 053: required 10 mills (FY 2027 in column N, FY 2026 in column V) and capital purchase match

> 053 A=  Foundation Program | H=(10 Mills) | N=993650 | Q=(10 Mills) | V=993650 | Y=0
> 053 A=  Capital Purchase | H=(0.333446 Mills) | N=33152 | Q=(0.370349 Mills) | V=36880 | Y=-3728
> 053 A=Total Local Funds


**Fact:** District 114: required 10 mills (FY 2027 in column N, FY 2026 in column V) and capital purchase match

> 114 A=  Foundation Program | H=(10 Mills) | N=45335690 | Q=(10 Mills) | V=36121950 | Y=9213740
> 114 A=  Capital Purchase | H=(0.333446 Mills) | N=1511273 | Q=(0.370349 Mills) | V=1334255 | Y=177018
> 114 A=Total Local Funds


**Fact:** District 175: required 10 mills (FY 2027 in column N, FY 2026 in column V) and capital purchase match

> 175 A=  Foundation Program | H=(10 Mills) | N=9182250 | Q=(10 Mills) | V=8940810 | Y=241440
> 175 A=  Capital Purchase | H=(0.333446 Mills) | N=306840 | Q=(0.370349 Mills) | V=331113 | Y=-24273
> 175 A=Total Local Funds


**Fact:** District 189: required 10 mills (FY 2027 in column N, FY 2026 in column V) and capital purchase match

> 189 A=  Foundation Program | H=(10 Mills) | N=1113690 | Q=(10 Mills) | V=1083680 | Y=30010
> 189 A=  Capital Purchase | H=(0.333446 Mills) | N=37369 | Q=(0.370349 Mills) | V=40370 | Y=-3001
> 189 A=Total Local Funds


Computed: one mill = the 10-mill line / 10. FY 2027: Blount $572,514; Choctaw $385,108; Perry $99,365; Birmingham $4,533,569; Mountain Brook $918,225; Russellville $111,369. Per student figures need the ADM in part A (A17).


### B16. FY 2027 Countywide Tax Distribution letters

- Type: agency document
- Issuing body: Alabama State Department of Education
- Date: October 5, 2026
- URL: Saved in source-text/; part A (A19) records the URL
- Accessed: 2026-12-27
- Pinpoint: One letter per county
- File: countywide-tax-fy27.txt


**Fact:** Franklin County split, Russellville 42.23207 percent

> 030 Franklin County 0.5776793
> 189 Russellville City 0.4223207


**Fact:** Blount split

> 005 Blount County 0.8434970
> 178 Oneonta City 0.1565030


**Fact:** Jefferson letter: Birmingham 0.2145750

> 037 Jefferson County 0.3581229
> 113 Bessemer City 0.0318122
> 114 Birmingham City 0.2145750


**Fact:** Jefferson letter: Mountain Brook 0.0481750

> 175 Mountain Brook City 0.0481750


**Fact:** Shelby letter: Birmingham 0.0003861

> 114 Birmingham City 0.0003861


### B17. 2025 Annual Report: property values and collections by county

- Type: agency document
- Issuing body: Alabama Department of Revenue
- Date: December 2025
- URL: https://www.revenue.alabama.gov/wp-content/uploads/2025/12/2025-ALDOR-Annual-Report.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pages 28-31; October 1, 2023 lien date, collected from October 1, 2024
- File: b-dor25.txt
- Note: County totals only. 'School' includes city systems in the county; it is not a district yield.


**Fact:** Column order for collections

> NET COLLECTIONS AFTER ALL EXEMPTIONS
> (Real, business personal, and motor vehicle)
> October 1, 2023 lien date; October 1, 2024 collection date
> County State County School Municipal Total


**Fact:** Blount: State, County, School, Municipal, Total net collections

> Blount $4,091,408 $14,586,454 $3,547,476 $2,196,602 $24,421,939


**Fact:** Choctaw: State, County, School, Municipal, Total net collections

> Choctaw $2,391,101 $3,862,450 $4,375,208 $149,443 $10,778,202


**Fact:** Franklin: State, County, School, Municipal, Total net collections

> Franklin $2,322,880 $6,241,217 $4,134,868 $3,158,141 $15,857,106


**Fact:** Jefferson: State, County, School, Municipal, Total net collections

> Jefferson $89,716,069 $204,335,824 $382,401,684 $367,580,924 $1,044,034,501


**Fact:** Perry: State, County, School, Municipal, Total net collections

> Perry $691,843 $2,668,574 $1,790,310 $241,375 $5,392,101


**Fact:** Shelby: State, County, School, Municipal, Total net collections

> Shelby $32,793,190 $41,464,150 $159,758,871 $59,227,425 $293,243,637


**Fact:** Statewide totals

> Total* $592,998,273 $1,220,272,039 $1,862,886,057 $951,522,847 $4,627,679,216


Caution: for Blount, the School figure ($3,547,476) is far below 10 mills on the county's school assessed value and the County figure is higher than its county levy suggests. Some school levies may be reported under County. Do not use these as school tax yields without the Department's explanation. I found no Department of Education or Revenue file giving actual yield by school district.


## 5. Local sales taxes, buildings, retirement, charter schools, CHOOSE, Accountability Act


Local sales tax authority: see part S (S28, Code 40-12-4). I found no official statewide figure for local sales tax revenue going to schools.


### B18. Annual apportionment of Public School Funds, Ala. Admin. Code r. 290-2-1-.04

- Type: agency document
- Issuing body: State Board of Education
- Date: revised November 14, 2026
- URL: https://admincode.alaleg.gov/ (chapter 290-2-1 PDF)
- Accessed: 2026-12-27
- Pinpoint: 290-2-1-.04(1)
- File: rule-290-2-1.txt


**Fact:** Public School Fund is apportioned for capital improvements

> The Public-School Fund (PSF) shall be apportioned each year to
> provide funds for capital improvements of public-school facilities
> in accordance with Ala. Acts 95-314, 2013-264, and as hereinafter
> provided:


**Fact:** Equalized local match

> (1) Capital Improvement Funds. The PSF shall be apportioned on
> the basis of a distribution method that uses the ability of
> the local board to raise local revenues, has a variable
> matching scale and guarantees each local board will receive
> the same amount per pupil (ADM) in matched funds.


### B19. A Guide to State Allocation Calculations 2023-2024: capital purchase

- Type: agency document
- Issuing body: Alabama State Department of Education
- Date: 2023-2024
- URL: Saved in source-text/; part A (A18) records the URL
- Accessed: 2026-12-27
- Pinpoint: p. 26
- File: a-guide-2023.txt


**Fact:** Capital purchase is the statewide 3 mills

> This amount represents the annual estimated total of the
> statewide 3.0 mills of ad valorem earmarked for education.
> These funds shall be used for costs related to capital
> improvements of public school facilities. This appropriation
> of Public School Funds is contained in the ETF budget and is
> allocated using a formula based on a system's ability to raise
> local revenues.


### B20. FY 2027 Education Trust Fund act, H.B. 238, enrolled (Act 2026-380)

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: effective October 1, 2026
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB238-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Section 3: items 5, 14, 44; fringe rates
- File: hb238-enr.txt
- Note: Act number from the comparison sheet and task brief.


**Fact:** Public School Fund estimate, $215,000,000

> (d) Public School Fund, Estimated 215,000,000 215,000,000
> Notwithstanding Section 16-13-234, Code of Alabama 1975, the local boards of
> education shall request waivers to spend Public School Funds appropriated in
> this Act, after the payment of pledged debt service or obligated capital
> projects, for other operating expenses.


**Fact:** TRS employer rates and PEEHIP rate, FY 2027

> The Teachers' Retirement System employer rate shall be 14.66% of salaries
> for Tier I members and 13.70% of salaries for Tier II members. The Public Education
> Employees' Health Insurance Program (PEEHIP) rate shall be $1,048 per month for each
> full-time employee.


**Fact:** One-time retiree bonus, $32,900,000

> total of $32,900,000 from the Education Trust Fund to the
> Teachers' Retirement System for a one-time longevity bonus for
> retirees of the Teachers' Retirement System.


**Fact:** Start-up and conversion charter line, $2,000,000

> (i) Start-up Charter Schools 2,000,000 2,000,000
> The above appropriation includes funds for start-up and/or conversion of
> public charter schools which shall be funded at Foundation Program cost per
> unit in the same manner as other public K-12 schools.


**Fact:** RAISE line: ETF column $58,000,000, other $133,000,000, total $191,000,000

> (l) RAISE Act Program 58,000,000 133,000,000 191,000,000


**Fact:** CHOOSE: ETF $86,250,000, other $150,000,000, total $236,250,000

> (a) Education Savings Account Program 86,250,000 150,000,000 236,250,000
> SOURCE OF FUNDS:
> (1) ETF 1,250,000
> (2) ETF-Transfer 85,000,000
> (3) CHOOSE Act Fund, Estimated 150,000,000


### B21. FY 2026 retirement and insurance rates, Budget Fact Book 2026

- Type: agency document
- Issuing body: Legislative Services Agency
- Date: 2026
- URL: https://alaleg.gov/files/pdf/lsa/Fiscal/BudgetFactBook/2026-BFB.pdf
- Accessed: 2026-12-27
- Pinpoint: p. 37
- File: budget-fact-book-2026.txt


**Fact:** FY 2026: TRS Tier I 14.57%, Tier II 13.61%; PEEHIP $904 a month

> Teachers’ Retirement System
> Tier I 14.57%
> Tier II 13.61%
> FICA (Social Security) 6.20%
> PEEHIP $904 per month


### B22. PSCA bond bill, S.B. 242 of 2020

- Type: secondary
- Issuing body: Alabama Political Reporter
- Date: May 5, 2020
- URL: https://www.alreporter.com/2020/05/05/alabama-senate-passes-1-25-billion-bond-issue-to-build-school-buildings/
- Accessed: 2026-12-27
- Pinpoint: article
- File: b-psca-alr.txt
- Note: The enrolled bill returned 404 at the usual address. Search results report $1.25 billion and Act 2020-167; neither is verified from a primary source.


**Fact:** Sponsor

> SB242 is sponsored by Senate Finance and Tax Education Committee Chairman Arthur Orr (R-Decatur)


**Fact:** Senate vote

> The Senate voted 29 to 0 for passage of the legislation.


**Fact:** Headline amount

> Alabama Senate passes $1.25 billion bond issue to build school buildings


### B23. Memorandum FY23-3047: changes in the Alabama School Choice and Student Opportunity Act (Act 2023-420)

- Type: agency document
- Issuing body: State Superintendent of Education
- Date: August 28, 2023
- URL: https://www.alabamaachieves.org/wp-content/uploads/2024/03/StateSuperIn_Memos_20230829_FY23-3047-Changes-in-Alabama-School-Choice-and-Student-Opportunity-Act_V1.0.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 1-2
- File: b-chartermemo.txt
- Note: Current law: part S (S29, S30). Act amendments: part A (A21).


**Fact:** Conversion charter funding

> A conversion public charter school shall be funded at the same level as the school was funded prior
> to its conversion to a conversion charter school. All federal, state, and local dollars allocated to support
> the conversion public charter school shall be directly appropriated by the local school board to the
> conversion charter school operator.


### B24. The Evolution of School Choice Policies in Alabama

- Type: secondary
- Issuing body: PARCA
- Date: 2026
- URL: https://parcalabama.org/wp-content/uploads/2026/10/The-Evolution-of-School-Choice-Policies-in-Alabama-3.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pp. 13-18
- File: b-parca-evo.txt


**Fact:** Charter local money

> • Local Funding and Facilities — Charter schools receive state public funding on a
> per-student basis. Certain restricted or earmarked local revenues are excluded,
> and local tax allocations to start-up charter schools are capped at the per-
> student portion of the state-required 10-mill ad valorem match.47


**Fact:** 2015 act

> Public charter schools were authorized in Alabama through the Alabama School
> Choice and Student Opportunity Act (2015)


**Fact:** Accountability Act scholarships, 2013 to 2025

> • Donations — From 2013 to 2025, individuals and corporations contributed nearly
> $292 million to SGOs. A donor’s contribution to SGOs is counted as a tax credit
> toward the donor’s state income taxes owed.24
> • Scholarships Awarded — Over the same period, approximately $252 million was
> used to fund 43,026 scholarships (see Table 2).25


**Fact:** Accountability Act income limits

> • Income Requirements — Household income for new scholarship recipients
> cannot exceed 250% federal poverty level (FPL) in the calendar year prior to
> receiving the scholarship. [27][28][29] Continuing recipients or those who have
> previously received a scholarship, may continue participating until their
> household income exceeds 350% FPL or the student reaches age 19. [30][31]


### B25. FY 2026 supplemental, H.B. 235: charter grants

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: 2026
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/HB235-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: section 1 and section 7
- File: b-HB235.txt


**Fact:** Conversion charter grant flexibility

> Section 7. In addition to other authorized uses,
> conversion charter schools receiving grant funds under Act
> 2024-428 shall be allowed to use the funds as needed.


**Fact:** Charter school grants line

> Career Readiness Grants; $10,000,000 shall be used for Charter
> School Grants which shall be distributed to the several
> existing conversion and start-up charter schools on a per
> pupil basis


### B26. CHOOSE Act, H.B. 129 of 2024, enrolled (Act 2024-21)

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: signed March 7, 2024
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2024RS/HB129-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: Sections 3 and 8
- File: b-choose.txt
- Note: As enacted; current text is in part S (S31, S32).


**Fact:** Income limit for 2025 and 2026

> (b)(1) For the years beginning on January 1, 2025, and
> January 1, 2026, the credit shall be available to the parent
> of an eligible student whose family had an adjusted gross
> income not exceeding 300 percent of the federal poverty
> level for the preceding tax year. The credit shall be
> awarded in an amount specified in subsection (c) and subject
> to the priorities specified in subsection (d).


**Fact:** Open to all from 2027

> (2) For the years beginning on or after January 1,
> 2027, the credit shall be available to any parent of an
> eligible student. The credit shall be awarded in an amount
> specified in subsection (c) and subject to the priorities
> specified in subsection (d).


**Fact:** $7,000

> be $7,000 or the actual cost of the qualifying educational
> expenses, whichever is less.


**Fact:** $2,000, $4,000 per family

> be $2,000 or the actual cost of the qualifying educational
> expenses, whichever is less; provided that the aggregate
> amount of all credits awarded to a parent for such students
> shall not exceed $4,000.


**Fact:** Not less than $100 million from FY 2026

> Notwithstanding any
> other provisions of law to the contrary, the Legislature
> shall appropriate not less than $100 million to this fund
> beginning with appropriations made for the fiscal year
> ending September 30, 2026, and continuing annually
> thereafter.


### B27. Governor's announcement of the CHOOSE Act signing

- Type: agency document
- Issuing body: Office of the Governor
- Date: March 7, 2024
- URL: https://governor.alabama.gov/newsroom/2024/03/governor-ivey-signs-the-choose-act-into-law/
- Accessed: 2026-12-27
- Pinpoint: first paragraph
- File: b-choosesign.txt


**Fact:** Signing

> MONTGOMERY – Governor Kay Ivey on Thursday signed the CHOOSE Act (House Bill 129) into law.


### B28. FY 2025 appropriations for CHOOSE: H.B. 145 (budget) and H.B. 144 (FY 2024 supplemental), enrolled

- Type: public act (enrolled bills)
- Issuing body: Alabama Legislature
- Date: 2024
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2024RS/HB145-enr.pdf ; .../HB144-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: HB145 Revenue item; HB144 item (5)
- File: b-HB145.txt, b-HB144.txt


**Fact:** FY 2025: $50,000,000 from the CHOOSE Act Fund

> (a) Education Savings Account Program 50,000,000 50,000,000
> SOURCE OF FUNDS:
> (1) CHOOSE Act Fund, Estimated 50,000,000


**Fact:** FY 2024 supplemental: $50,000,000 into the fund, $1,000,000 administration

> (5) To the Alabama Department of Revenue, $51,000,000.
> Of this amount, $50,000,000 shall be distributed to the CHOOSE
> Act Fund established by Act 2024-21 of the 2024 Regular
> Session of the Legislature for the purpose of funding
> Education Savings Accounts; and $1,000,000 shall be used for
> Education Savings Account administration.


### B29. FY 2025 supplemental S.B. 113; transfer S.B. 111; FY 2026 budget S.B. 112

- Type: public act (enrolled bills)
- Issuing body: Alabama Legislature
- Date: 2025
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2025RS/SB113-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: SB113 item (7); SB111 title; SB112 CHOOSE line and section 19
- File: b-SB113.txt, a-sb111-enr.txt, a-sb112-enr.txt, b-HB235.txt


**Fact:** FY 2025 supplemental: $50,000,000, estimated, to the CHOOSE fund

> (7) To the Alabama Department of Revenue, $50,513,000,
> estimated. Of this amount, $50,000,000, estimated, shall be
> distributed to the CHOOSE Act Fund established by Act 2024-21
> of the 2024 Regular Session of the Legislature for the purpose
> of funding Education Savings Accounts; and $513,000 shall be
> used for the Education Savings Account administration.


**Fact:** Up to $80,000,000 transfer for FY 2025

> up to $80,000,000 to the Creating Hope and Opportunity for Our
> Students' Education (CHOOSE) Act Fund.


**Fact:** FY 2026 budget act: Education Savings Account line

> (a) Education Savings Account Program 101,250,000 101,250,000


**Fact:** Up to $35,000,000 to repay the reserve for the SB111 transfer

> total of $38,000,000 from the Education Trust Fund for the
> following: (1) up to $35,000,000 to the Educational
> Opportunities Reserve Fund as necessary to reimburse for the
> transfer to the CHOOSE Act Fund pursuant to SB111


**Fact:** FY 2026 supplemental: another $100,000,000 from the CHOOSE Act Fund

> total of $100,000,000 from the CHOOSE Act Fund to the
> Department of Revenue for the fiscal year ending September 30,


CHOOSE money by year (computed from the lines above; "fund" lines and transfers into the fund can be the same dollars, so do not add them without tracing):
FY 2024 supplemental $50,000,000 into the fund; FY 2025 budget $50,000,000 plus supplemental $50,000,000 estimated and up to $80,000,000 transfer; FY 2026 budget line (above) plus $100,000,000 supplemental; FY 2027 $236,250,000.


### B30. 2025 Annual Report: CHOOSE Act

- Type: agency document
- Issuing body: Alabama Department of Revenue
- Date: December 2025
- URL: https://www.revenue.alabama.gov/wp-content/uploads/2025/12/2025-ALDOR-Annual-Report.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pages 38-39
- File: b-dor25.txt


**Fact:** Applications

> Number of Family Applications 22,167
> Number of Student Applicants Represented 36,873


**Fact:** Tentative awards 2025-26: 23,230 students, $123,935,000 (home education 7,225, $11,900,000; schools 16,005, $112,035,000)

> 7,225 $11,900,000
> Homeschool Education Program Students
> *Capped at $4,000/family
> Participating School Students 16,005 $112,035,000
> Total 23,230 $123,935,000


### B31. The CHOOSE Act and Public-School Funding

- Type: secondary
- Issuing body: PARCA
- Date: late 2026
- URL: https://parcalabama.org/the-choose-act-and-public-school-funding/
- Accessed: 2026-12-27
- Pinpoint: article
- File: b-parca-choose.txt


**Fact:** Awards 2025-26 and 2026-27

> Alabama’s CHOOSE Act is growing fast. The program awarded $100 million in Education Savings Accounts (ESAs) to 19,000 students in 2025–26, and an estimated $174 million to 34,000 students in 2026–27.


**Fact:** 2027-28: income limit ends; FY 2027 money

> Bigger growth is coming. Starting in 2027–28, the income cap of 300% of the federal poverty level goes away, and the only limit will be the money set aside. The FY2027 budget sets aside $236 million, about 2% of state K–12 spending.


**Fact:** Prior public enrollment

> As of September 30, 2026, only 14% of approved students had attended public school before applying. About 61% of activated ESAs went to private schools and 38% to home education.


### B32. Governor signs S.B. 342 (athletic eligibility of CHOOSE students)

- Type: agency document
- Issuing body: Office of the Governor
- Date: April 2026
- URL: https://governor.alabama.gov/newsroom/2026/04/governor-ivey-signs-the-let-the-kids-play-act-to-protect-choose-act-student-athletes/
- Accessed: 2026-12-27
- Pinpoint: article
- File: b-lkp.txt


**Fact:** The one 2026 amendment to the CHOOSE Act I found

> MONTGOMERY – Governor Kay Ivey on Tuesday signed Senate Bill 342, the Let the Kids Play! Act, into law, legislation designed to reinforce existing state law and prevent discrimination against students participating in athletics while benefiting from the CHOOSE Act.


### B33. Alabama Accountability Act of 2013, H.B. 84, Act 2013-64

- Type: public act (scanned)
- Issuing body: Alabama Legislature, posted by the Department of Revenue
- Date: 2013
- URL: https://www.revenue.alabama.gov/wp-content/uploads/2022/05/Act2013-64.pdf
- Accessed: 2026-12-27
- Pinpoint: Section 8
- File: b-act2013-64.txt
- Note: Scan with OCR errors. Amended the same session by Act 2013-265 (https://www.revenue.alabama.gov/wp-content/uploads/2022/05/Act2013-265.pdf).


**Fact:** Transfer credit: 80 percent of average state cost of attendance

> equal to 80 percent of the average annual state cost of
> attendance for a public K—12 student


### B34. S.B. 263 of the 2023 Regular Session, enrolled

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: passed May 31, 2023
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2023RS/SB263-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: amended 16-6D-9
- File: b-sb263.txt
- Note: Struck and new words run together: the old cap $30,000,000 is struck, $40,000,000 is new. Act number not printed. Current law: part S (S34).


**Fact:** Cap raised from $30 million to $40 million, stepping to $60 million

> (5) The cumulative amount of tax credits issued
> pursuant to subdivision (2) and subdivision (3) shall not
> exceed thirty million dollars ($30,000,000) forty million
> dollars ($40,000,000) annually, based on the calendar year. If
> the cumulative amount of tax credits issued exceeds 90 percent
> of the set cap for three out of four consecutive years, there
> will be an automatic increase of ten million dollars
> ($10,000,000) until the cumulative amount of tax credits
> issued reaches sixty million dollars ($60,000,000).


2022: Act 2022-390 raised the share of tax liability a donor may offset from 50 to 100 percent (Department instructions, https://www.revenue.alabama.gov/wp-content/uploads/2023/02/22fschbcinstr.pdf). 2015: Act 2015-434 (name seen in search results only, not opened).


## 6. Reform history


### B35. PARCA analysis of the Constitution of 2022 and statewide amendments

- Type: secondary
- Issuing body: PARCA
- Date: October 2022
- URL: https://parcalabama.org/wp-content/uploads/2022/10/PARCA-Analysis-of-Constitution-of-2022-and-Proposed-Statewide-Amendments.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pp. 12-13
- File: b-parca-const.txt
- Note: Redirects to a /2026/10/ upload path.


**Fact:** 1901 text

> The original 1901 Constitution said: "Separate schools shall be provided for white and
> colored children, and no child of either race shall be permitted to attend a school of
> the other race."


**Fact:** Amendment 111 after Brown

> Alabamians passed Amendment 111, which sought to preserve segregation by
> eliminating the 1901 Constitution's requirement that the Legislature "establish,
> organize, and maintain a liberal system of public schools throughout the state for the
> benefit of the children thereof." Instead, Amendment 111 stated explicitly that there
> was not a right to education at the public expense and that parents could choose to
> send children to schools "provided for their own race."


**Fact:** Failed removals

> In 2002 and 2012, amendments that would have removed school segregation
> references failed.


**Fact:** 2022 recompilation removes segregation language, keeps no-right clause

> The discrimination lawsuit was ultimately dismissed. The Alabama Constitution of
> 2022 will finally remove the reference to segregated schools but maintains the
> current language: "nothing in this Constitution shall be construed as creating or
> recognizing any right to education or training at public expense, nor as limiting the
> authority and duty of the legislature."


PARCA dates the first failed attempt to 2002. Check that year against another source before use. Current section 256: part S (S1). Amendment 111 text and the court holdings on it: part C.


### B36. Joint Legislative Study Commission on Modernizing K-12 School Education Funding Report

- Type: agency document (legislative commission report, copy hosted by A+)
- Issuing body: Alabama Legislature
- Date: February 13, 2025
- URL: https://aplusala.org/wp-content/uploads/2026/08/Joint-Legislative-Study-Commission-on-K-12-School-Funding-Report-2.13.25-FINAL.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pp. 4-5, 10
- File: b-commission.txt


**Fact:** 1935 Minimum Program

> The original version of Alabama’s school funding system was passed in 1935, then known as the Alabama Minimum
> Foundation Program. This formula provided state aid to schools to fund teacher units.


**Fact:** 1995 Foundation Program in response to litigation

> version of the Foundation Program was passed in 1995 in response to litigation,
> 11 creating the current system of personnel
> unit calculations, supplemental funding for additional education needs, and the 10 mill local property tax requirement.


**Fact:** Commission created in 2024 by HJR215 and SJR61

> In the 2024 Regular Session, the Alabama Legislature enacted House Joint Resolution 215 (HJR215) and Senate Joint
> Resolution 61 (SJR61) establishing a joint legislative commission to evaluate and recommend potential next steps to
> implement a modernized approach to K-12 school funding.1


**Fact:** Report due date

> The commission’s findings are to be presented to state leaders by February 1, 2025.


**Fact:** Conclusion

> The commission concludes that adopting either a student-weighted funding formula or a hybrid funding formula will
> modernize Alabama’s approach to education funding.


**Fact:** SJR61 is Act 2024-128

> 1 Legislature to Study Modernizing K-12 Education School Funding, Act #2024-128, SJR61,


Acts 95-313 and 95-314 (1995): the rule cites both as statutory authority (B18). I did not open either act.


### B37. RAISE Act, S.B. 305 of 2025, enrolled (Act 2025-257)

- Type: public act (enrolled bill)
- Issuing body: Alabama Legislature
- Date: 2025
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2025RS/SB305-enr.pdf
- Accessed: 2026-12-27
- Pinpoint: certification page
- File: sb305-enr.txt
- Note: Text of the act: part A (A2) and part S.


**Fact:** Senate April 10, House April 24, 2025; sponsor Orr

> Senate 10-Apr-25
> I hereby certify that the within Act originated in and passed
> the Senate, as amended.
> Patrick Harris,
> Secretary.
> House of Representatives
> Passed: 24-Apr-25
> By: Senator Orr


### B38. Gov. Ivey highlights legislative wins

- Type: secondary
- Issuing body: Alabama Political Reporter
- Date: May 6, 2025
- URL: https://www.alreporter.com/2025/05/06/gov-ivey-highlights-legislative-wins-pushes-to-relocate-space-command-hq-to-huntsville/
- Accessed: 2026-12-27
- Pinpoint: article
- File: b-alr-sign.txt


**Fact:** Signing: the article is dated May 6 and describes a Monday speech (May 5) given after signing that morning

> Shifting to legislative updates, Ivey told the crowd she had signed the state’s budget and education trust fund bills, including the SB305, or the RAISE Act, in the morning prior to her speech.


Short chronology from the sources above and part S: 1901 section 256; 1933 income tax (section 211.01); 1935 Minimum Program and Act 1935-194 (3 mill levy); 1956 Amendment 111 and Act 1956-82 (state 3 mills, now section 260); 1971 Amendment 325; 1978 lid amendment; 1995 Foundation Program; 2000 Amendment 669; 2005 Amendment 778 (effective October 1, 2006); 2011 Rolling Reserve Act (Act 2011-3); 2013 Accountability Act; 2015 charter act; 2023 Acts 2023-390 and 2023-420; 2024 CHOOSE and the 7 percent cap; 2025 RAISE.


### B39. Legislative history: Rolling Reserve Act, 2011

- Type: agency document
- Issuing body: Legislative Services Agency
- Date: February 2025
- URL: https://alaleg.gov/files/pdf/lsa/Fiscal/TaxGuide/2025_Tax_Guide.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pp. 151-153; also income tax and sales tax sections
- File: b-tg2025.txt


**Fact:** Act 2011-3

> Established the Education Trust Fund Rolling Reserve Act. Provided that on or before November 15 of each fiscal year,
> any excess of revenues in the preceding fiscal year above the preceding fiscal year’s appropriation cap shall be


**Fact:** Act 1935-194 levied the 3 mill tax

> Levied the 3 mill tax specified by Section 260 of the Constitution of Alabama of 1901, plus 1 mill for needy Confederate
> soldiers and sailors and their widows, and 2.5 mills for general state purposes;


## 7. What to watch


### B40. Alabama Legislature home page

- Type: agency document
- Issuing body: Alabama Legislature
- Date: read December 27, 2026
- URL: https://alaleg.gov/
- Accessed: 2026-12-27
- Pinpoint: session banner
- File: b-legislature-home.txt
- Note: The sentence is in the page's markup.


**Fact:** Organizational session January 12, 2027; regular session February 2, 2027

> The 2027 Organizational Session will convene on January 12, 2027, the 2027 Regular Session will convene on February 2, 2027


### B41. RAISE Act Report: Initial Audit and Recommendations

- Type: agency document
- Issuing body: State Superintendent of Education
- Date: November 1, 2026
- URL: https://alabamaachieves.org/wp-content/uploads/2026/11/RD_2026112_RaiseActReportNov2026_v1.pdf
- Accessed: 2026-12-27
- Pinpoint: cover, executive summary
- File: b-raisereport.txt
- Note: This is the section 16-13-368(c) regulatory audit, not the Review Committee's annual report.


**Fact:** Filed under 16-13-368(c)

> Filed pursuant to Ala. Code §16-13-368(c), (1975)
> the Renewing Alabama’s Investment in Student Excellence (RAISE) Act


**Fact:** Twelve recommendations

> there are 12 recommendations for further action


RAISE Review Committee duties and the November 1 annual report: see part S (S21). I found no published committee report.


### B42. Fair Ballot Commission statement, Statewide Amendment 2 (county school system consolidation), Act 2026-378

- Type: agency document
- Issuing body: Alabama Secretary of State
- Date: 2026
- URL: https://www.sos.alabama.gov/sites/default/files/2026-08/FBCStatewideAmendment-2.pdf
- Accessed: 2026-12-27
- Pinpoint: pp. 1-2
- File: b-fbc2.txt


**Fact:** Act 2026-378

> Proposed by Act No. 2026-378 (House Bill 380, 2026 Regular Legislative Session)


**Fact:** Effect

> If approved, this amendment would allow two or more neighboring county boards of education to
> agree to merge their county school systems into one multi-county school system by formal
> resolution of the affected county school boards.


### B43. Alabama voters approve four constitutional amendments

- Type: secondary
- Issuing body: Alabama Political Reporter
- Date: November 5, 2026
- URL: https://www.alreporter.com/2026/11/05/alabama-voters-approve-four-constitutional-amendments
- Accessed: 2026-12-27
- Pinpoint: Amendment 2
- File: b-alr-ballot.txt
- Note: Unofficial returns. Amendments 3 and 4 concern school prayer, the pledge and the anthem; none changes school finance formulas.


**Fact:** Amendment 2 passed, 50.9 percent

> Amendment 2 passed with 50.9 percent of the vote. It received 759,239 votes in favor and 731,880 against.


### B44. Governor's FY 2027 budget release

- Type: agency document
- Issuing body: Office of the Governor
- Date: January 2026
- URL: https://governor.alabama.gov/newsroom/2026/01/governor-ivey-proposes-strong-conservative-budgets/
- Accessed: 2026-12-27
- Pinpoint: article
- File: b-govbud.txt
- Note: Context only; the governor's term ends in January 2027.


**Fact:** Final proposal

> “I am especially proud that my final Education Trust Fund proposal is the largest ever in our state’s history.


Watch list (from the sources above):
- February 2, 2027: regular session (B40).
- The 7 percent assessment cap runs through the fiscal year beginning October 1, 2027 (B12, B13).
- CHOOSE income limit ends for tax years from January 1, 2027 (B26, B31; part S S31).
- Secondary spending limit at 105.75 percent from FY 2027 (B4).
- RAISE Review Committee annual report, due November 1 (part S S21).
- 2026 special session: a May 2026 session on redistricting appeared in search results only. I found no 2026 special session act on schools or taxes, but did not check an official act list.
- Prefiled 2027 school finance bills: none found; alaleg.gov bill lists need the blocked script service.

## Not found
- Actual school tax yield or local revenue by school district (searched Department and Revenue sites; only county totals in B17).
- Official statewide local sales tax revenue for schools.
- Text of Acts 95-313, 95-314 and 2015-3 (S.B. 45 returned 404), 2015-434, 2022-390, 2023-390.
- PSCA bond act text (2020RS/SB242-enr.pdf returned 404). No 2025 or 2026 bond act seen in searches. dcm.alabama.gov failed the certificate check and was not used.
- RAISE floor vote counts. alabamareflector.com refused (403) and was not used further; al.com refused (403); encyclopediaofalabama.org disallows AI crawlers; arc-sos.state.al.us disallows all crawlers. Search summaries of the first two were seen but not used.
- Governor's own RAISE signing release.
- 2026 edition of the tax guide (404).
- CHOOSE official participation count for 2026-27 (only PARCA, B31).

## Needed from the owner
Code and constitution sections listed in part S are done. Also wanted, if the page uses them:
- Code 40-9-21 (principal residence exemption), 40-7-25.2 and 40-7-25.3 (current use), 16-6D-4.
- Constitution 269.04, 269.05, 269.07 (other school levies), 213 (proration).
- Official act number and text for the 2025 to 2026 PSCA or capital acts, if any.

## Conflicts
- ETF totals differ by what is counted (table in section 2).
- Tax guide says Code 16-13-23 requires the 10-mill local amount; the Foundation Program sections are 16-13-231 and following (part S). Likely a typo; use part S.
- Rainy Day wording: guide history says up to 6 percent for the 2002 account; current account is 6.5 percent (B4). Different accounts.
- Blount County collections in B17 do not fit its levies.
- PARCA's "2002" for the first failed section 256 amendment should be checked.
- RAISE line in the comparison sheet shows $58,000,000 ETF; the act shows $191,000,000 total (B20).

# Part C: court cases

Researched 2026-12-27. Opinions were read on static.case.law (owner's standing rule; not flagged for recheck), alnd.uscourts.gov and acis.alabama.gov. Page numbers come from the reporter page marks in the saved HCAP text, or from PDF pages where marked. Circuit court matters that have no published opinion rest on the Alabama Association of School Boards (AASB) Court Report and are labeled secondary.

## 1. The equity litigation

Trial court: Alabama Coalition for Equity, Inc. v. Hunt, No. CV-90-883, consolidated with Harper v. Hunt, No. CV-91-117 (Montgomery County Circuit Court; Judge Eugene Reese, later Judge Sarah M. Greenhaw).

### C1. Opinion of the Justices No. 338, 624 So. 2d 107 (Ala. 1993), with the liability order as appendix (via Harvard Caselaw Access Project)

- Type: court opinion (advisory opinion of the Justices; appendix is the circuit court order)
- Issuing body: Justices of the Supreme Court of Alabama; Montgomery County Circuit Court
- Date: Advisory opinion April 27, 1993; order headed "Filed April 1, 1993"
- URL: https://static.case.law/so2d/624/html/0107-01.html
- Accessed: 2026-12-27
- Pinpoint: 624 So. 2d at 108-110 (advisory opinion), 110-167 (liability order)
- File: c-oj338-624so2d107.txt
- Docket: No. 338; trial court CV-90-883-R and CV-91-117-R
- Vote: an advisory opinion signed by individual Justices (the Chief Justice and seven Justices, per C4). It is not a judgment of the Court.

**Fact:** The question asked (whether the Legislature had to comply with the circuit court order)

> With those principles firmly in our minds, we now express our opinion on your request, that is, whether the Legislature is required to comply with the order of the circuit court in the consolidated cases. Our opinion is that the order has the force of law unless modified by the trial court, until it is modified or reversed on appeal, and the Legislature, like other branches of government, must comply with it.

(at page 109)

> Your inquiry, as we understand it, is whether the Legislature is required to follow the order of the Circuit Court of Montgomery County in the consolidated cases referenced above. Our answer, based upon the principles set out herein, is yes.

(at page 110)

**Fact:** The Justices stated that advisory opinions do not bind

> It is also instructive to note that advisory opinions are not binding precedents as are decisions on appeal to this Court.

(at page 109)

**Fact:** Liability order: what was found

> Pursuant to the findings of fact and conclusions of law which follow, the Court finds and determines that the plaintiffs are entitled to a declaratory judgment that the present system of public schools in Alabama violates the constitutional mandate of art. XIV, § 256, and the provisions of art. I §§ 1, 6,13 and 22 of the Alabama Constitution, because the system of public schools fails to provide equitable and adequate educational opportunities to all schoolchildren and, with respect to children with disabilities ages three through 21, fails to provide appropriate instruction and special services in violation of Ala.Code (1975) §§ 16-39-3 and 16-39A-2 (hereinafter “Ala. Code”).

(at page 110)

**Fact:** Liability order: the earlier ruling on Amendment 111 (August 13, 1991)

> In its order, this Court declared that Amendment 111, § 256 was void ab initio in its entirety. The Court declared in the same order that § 256 of the Alabama constitution is in effect to the extent that it provides: “The legislature shall establish, organize, and maintain a liberal system of public schools throughout the state for the benefit of the children thereof between the ages of seven and twenty-one years.” The Court further held that the second and third sentences of § 256 of the Alabama constitution are with out force and effect because they violate the equal protection guarantee of the fourteenth amendment. This order was subsequently certified as a final order, and was not appealed by defendant.

(at page 111)

**Fact:** Liability order: special education funding method held irrational

> The total enrollment method of funding special education is based entirely on the total number of students in regular and special education. Because the funds available per special education pupil are not tied to the cost of educating those pupils, the system penalizes school systems which try to serve all children with disabilities. As the number of special education students increases, the money per pupil decreases. The Court concludes that such a scheme is irrational and has no relationship to the public interest in appropriately educating students with disabilities.

(at page 164)

> The Court rules that the total enrollment method of funding special education is irrational and arbitrary in violation of the due process clause of the Alabama constitution.

(at page 164)

**Fact:** Liability order: decree paragraph 1 (the right declared)

> Therefore, it is ORDERED, ADJUDGED and DECREED as follows: 1. That, pursuant to Ala. Const. art. I, §§ 1, 6, 13 and 22 and art. XIV, § 256, Alabama school-age children, including children with disabilities, have and enjoy a constitutional right to attend school in a liberal system of public schools, established, organized and maintained by the state, which shall provide all such schoolchildren with substantially equitable and adequate educational opportunities;

(at page 165)

**Fact:** Liability order: decree paragraphs 3 to 6 (violation, injunction, next step)

> 3. That, pursuant to Ala.Code § 16-39-3 and 16-39A-2, Alabama schoolchildren with disabilities aged 3-21 have the right to appropriate instruction and special services; 4. That the present system of public schools in Alabama violates the aforestated constitutional and statutory rights of plaintiffs; 5. That the state officers69 charged by law with responsibility for the Alabama public school system, are hereby enjoined to establish, organize and maintain a system of public schools, that provides equitable and adequate educational opportunities to all school-age children, including children with disabilities, throughout the state in accordance with the constitutional mandates of Ala. Const. art. XIV, § 256; art. I, §§ 1, 6, 13 and 22; and to provide appropriate instruction and special services to children with disabilities aged three through twenty-one pursuant to Ala.Code §§ 16-39-3 and 16-39A-2; 6. That this matter is set for status conference on 9th day of June, 1993, at 8:30 a.m. for the purpose of establishing the procedures and timetable for determination of an appropriate remedy in this ease.

(at page 166)

### C2. Remedy Order of December 3, 1993, reproduced as appendix to Chief Justice Hooper's dissent in Ex parte James, 713 So. 2d 869 (via Harvard Caselaw Access Project)

- Type: court opinion (circuit court order reproduced in an appellate dissent)
- Issuing body: Montgomery County Circuit Court
- Date: December 3, 1993
- URL: https://static.case.law/so2d/713/html/0869-01.html
- Accessed: 2026-12-27
- Pinpoint: 713 So. 2d at 923-935; Section X (funding) at 933-934
- File: c-exparte-james-713so2d869.txt
- Note: the October 1993 order was a preliminary approval; see C3. The text reproduced is the December 3, 1993 order.

**Fact:** The order to implement

> “The defendants, acting through appropriate State officers, officials, commissions and agencies are hereby ordered to implement the following plan to remedy the Constitutional and statutory deficiencies in the system of public education in the State of Alabama.

(at page 923)

**Fact:** Funding principle

> “The system of public education in the State of Alabama shall be funded sufficiently to enable all public schools to fully achieve constitutional and statutory standards of educational equity and adequacy, including all components of this Court Order. The quality of a child’s education shall not be dependent upon where the child lives and attends school.

(at page 933)

**Fact:** Foundation program, six-year phase-in, uniform local tax effort

> “The State shall establish a foundation program that shall operate to assure all children an adequately funded education. Sufficient funding to provide an adequate education shall be phased in through the foundation program over a period not to exceed six years from the entry of this Court’s order. “School funding, both among school systems and among schools within school systems, shall be equitable. The funding system shall minimize educational disadvantages due to social or economic deprivation. “The foundation program shall require a uniform local tax effort equalized by the State so that every school child shall receive an adequately funded educational opportunity regardless of factors such as local indifference, low aspirations, or other conditions unrelated to educational need.

(at page 933)

> “Locally collected taxes used as a means of financing public education shall be levied in school taxing districts that are co-extensive with entire local school systems. “Authorization for local school system taxes (rates permitted, kinds of taxes authorized, etc.) shall be uniform, so that all school systems have equal access to their respective tax bases, and sufficient taxing authority to participate fully in the State funding system developed for the public education system.

(at page 933)

**Fact:** Pupil unit and weights

> “The funding system shall direct relatively greater resources to children with measurably greater needs. In order to do this, the system shall use the pupil, rather than the teacher unit, as the unit for measuring the funding needs of local school systems and allocating funds to address those needs. “A weighting system shall be developed for special education, at-risk, vocational education, and other students whose education is demonstrably more expensive, that reflects the additional cost of providing those students with an adequate education.

(at page 933)

**Fact:** Hold-harmless floor

> “The funding system shall not result in any local school system receiving less combined state and local revenue on a per student basis' than was received in the fiscal year ending September 30, 1993,** [fn. **: This provision excludes special appropriations for catastrophic events such as floods and major fires.] provided thát this paragraph shall have no force and effect after September 30, 1994, unless the State has fully implemented a funding system which complies with all provisions of this Order.

(at page 934)

**Fact:** Transportation and facilities outside the foundation program

> “Children shall have adequate, safe and efficient public transportation. Transportation shall be funded as an item separate and apart from other operational expenditures and outside the foundation program taking into account the costs of efficiently managed services. The allocation to each school system must be based on an efficiency determination using actual operating costs of each school district (including costs of bus purchases), density of pupil population, the number of pupils transported, and the other requirements set forth in this Order. The State shall pay the full cost as determined by the allocation formula.

(at page 934)

> “Funds shall be provided outside the foundation program that will eliminate identified deficiencies in school facilities within five (5) years of the Court’s approval of the plan to remedy its deficiencies.

(at page 934)

### C3. Pinto v. Alabama Coalition for Equity, 662 So. 2d 894 (Ala. 1995) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Alabama
- Date: May 19, 1995
- URL: https://static.case.law/so2d/662/html/0894-01.html
- Accessed: 2026-12-27
- Pinpoint: 662 So. 2d at 896-900
- File: c-pinto-662so2d894.txt
- Docket: 1931030, 1931031, 1931141, 1931142, 1931149, 1931150
- Question: whether parents, students and taxpayers could intervene in the remedy phase
- Vote: per curiam. Almon, Shores, Kennedy, Ingram and Cook concur; Maddox concurs specially; Houston concurs in the result.

**Fact:** Liability order certified final, not appealed (June 9, 1993)

> On June 9, 1993, these parties jointly moved the trial court to certify the liability-phase order as a final judgment, pursuant to Ala.R.Civ.P. 54(b). On that day, the trial court made that order final; it also granted the motions for substitution, realignment, and certification. Additionally, the court ordered the defendants to develop, in cooperation with the plaintiffs and with Dr. J. Wayne Flynt, a court-appointed “facilitator,” a “single comprehensive Remedy Plan for the purpose of ensuring full and complete compliance with” the liability-phase judgment. No appeal was taken from that judgment.

(at page 897)

**Fact:** Remedy plan: preliminary approval October 22, 1993; modified form approved December 3, 1993

> On October 1, 1993, defendants Folsom, deGraffenried, Clark, and James White, Sr.,1 submitted a proposed “Remedy Plan” for the court’s consideration. On October 22, 1993, the court issued an order incorporating the Remedy Plan with “preliminar[y] approv[al] subject to notice to the class and subclass

(at page 897)

> Meanwhile, on December 3,1993, the court had issued an order in which it formally approved a modified form of the Remedy Plan.

(at page 897)

**Fact:** Holding: intervention in the remedy phase only; liability not reopened

> Thus, we hold that Pinto and Anderton are entitled to intervene in the remedy phase of this unique litigation, as a matter of right, pursuant to Rule 24(a). That this holding does not extend to the liability phase, however, cannot be overemphasized. In other words, the intervenors will not be permitted to reopen or relitigate the question of the constitutionality of the educational system, which issue was adjudicated by an order dated March 31, 1993, and made final on June 9, 1993, pursuant to Rule 54(b), Ala. R.Civ.P. To the extent that the trial court’s judgment in cases 1931030, 1931031, 1931149, and 1931150 denied intervention in the remedy phase, that judgment is reversed and the cause is remanded for further proceedings.

(at page 900)

### C4. Ex parte James (Alabama Coalition for Equity, Inc. v. James), 713 So. 2d 869 (Ala. 1997), with judgment modified on rehearing (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Alabama
- Date: January 10, 1997; rehearing overruled and judgment modified December 3, 1997
- URL: https://static.case.law/so2d/713/html/0869-01.html
- Accessed: 2026-12-27
- Pinpoint: 713 So. 2d at 878-886 (main opinion), 887 (Almon), 889 (Maddox), 894-895 (Houston), 899-900 (Hooper on vote count), 935 (rehearing)
- File: c-exparte-james-713so2d869.txt
- Docket: 1950030, 1950031, 1950240, 1950241, 1950408, 1950409, 1950917
- Questions: whether the trial court had power to decide and to remedy (separation of powers, justiciability); recusal; whether the Remedy Plan was appealable
- Vote, January 10: main opinion by Cook, joined by Shores, Kennedy and Ingram; Almon concurs specially; Maddox concurs in part and dissents in part; Houston concurs in the result in part and dissents in part; Hooper, C.J., dissents; Butts recused
- Vote, rehearing December 3: opinion by Cook; Maddox, Almon, Shores, Houston, Kennedy and See concur; Hooper, C.J., concurs specially; Butts recused
- Note: at 871 this opinion calls the 1993 advisory opinion "No. 333"; the opinion itself is No. 338.

**Fact:** The liability holding was not before the Court

> Because the Liability Phase was never appealed, we are here presented with no issue as to the correctness of that holding. The only issue that we may consider is whether the trial court — in addressing the merits of this dispute — violated the separation of powers doctrine of our constitution. If it did, then it had no subject matter jurisdiction and the judgment was void.

(at page 878)

**Fact:** Court rejected the separation-of-powers bar to a remedy, without reviewing this plan

> For these reasons, we reject the proposition that the separation of powers principle, which applies in every jurisdiction that has considered the constitutionality of its public education system, prohibits the judiciary of this State from fashioning a remedy for constitutional violations of the nature involved in this case. For the following reasons, however, we have considered only the trial court’s power to devise a remedy plan in general and not this Remedy Plan in particular.

(at page 881)

**Fact:** The Remedy Plan could not be certified as a final judgment

> In short, Rule 54(b) cannot make the Remedy Plan in toto a final and appealable judgment.

(at page 874)

**Fact:** The legislature has primary responsibility

> Second, and even more fundamentally, it is the legislature that bears the “primary responsibility” for devising a constitutionally valid public school system. McDuffy v. Secretary of the Exec. Office of Educ., 415 Mass. 545, 619 n.92, 615 N.E.2d 516, 554 n.92 (1993) (quoting Edgewood Indep. School Dist. v. Kirby, 111 S.W.2d 391, 399 (Tex.1989)) (emphasis added). Although the judiciary is not without the power to enforce judgments designed to remedy constitutional defects in the educational system, the judiciary should exercise this power only in the event the legislature fails or refuses to take appropriate action.

(at page 882)

**Fact:** January 10 disposition of the Remedy Plan (later modified)

> We hasten to add that we do not disapprove of the Remedy Plan challenged in this case, only of the timing of its attempted implementation. The implementation thereof was premature. Consequently, we vacate the October 6, 1995, judgment of the trial court to the extent that it concerns the implementation of the Remedy Plan. This cause is remanded with directions to stay the action — while retaining jurisdiction — for one year from the date of this Court’s certificate of judgment. If, at the end of that time, the coordinate branches of government have not formulated an educational system that complies with the Liability Phase, the trial court may entér an order implementing a remedy. This Court is prepared to consider any such remedy should it be called upon to do so under conditions consistent with those explained above.

(at page 882)

**Fact:** January 10 judgment as printed

> In summary, the petitions for permission to appeal (cases 1950030 and 1950031) are granted. In cases 1950030, 1950031, 1950240, 1950241, 1950408, and 1950409 the judgment is affirmed in part and vacated in part, and the cause is remanded with directions to stay all proceedings in the action for one year, with the court’s retaining jurisdiction to implement its Remedy Plan if necessary. The petition for the writ of prohibition (case 1950917) is denied.

(at page 886)

**Fact:** Almon: no opinion on the merits of the Remedy Plan

> I also agree that the implementation of any remedy by a court should be deferred until the Legislature has had an adequate opportunity to address the matters set out in the Liability Order. I write specially to emphasize that I express no opinion as to the merits of the Remedy Plan or as to the proper scope of any remedy order that may ultimately be entered. Although the Liability Order declaring a right to equitable and adequate funding became final without an appeal, I would look closely at the scope of any remedy order that required “adequate” funding of education and proposed judicial oversight of such a requirement.

(at page 887)

**Fact:** Which part commanded a majority, as described by the Chief Justice in dissent

> I point out that the main opinion is in reality a combined majority opinion and plurality opinion. As to the liability order, there exists a majority. As for the remedy order, there appears to 'be a plurality.

(at page 899)

> That leaves only four votes to remand to the trial court with directions that that court retain jurisdiction for one year. Therefore, the declaratory judgment of the trial court as to liability has a majority of votes and must be complied with by the Legislature.

(at page 900)

**Fact:** Rehearing, December 3, 1997: the controlling judgment

> On Applications for Rehearing COOK, Justice. The applications for rehearing are overruled. The judgment in the Liability Phase is affirmed. The judgment in the Remedy Phase is vacated and the cause is remanded with directions to the trial court to retain jurisdiction. The parties may petition the trial court to reopen the case if within a reasonable time the coordinate branches of government have not formulated an educational system that' complies with the judgment in the Liability Phase. APPLICATIONS FOR REHEARING OVERRULED; JUDGMENT OF JANUARY 10,1997, MODIFIED.

(at page 935)

### C5. James v. Alabama Coalition for Equity, Inc., 713 So. 2d 937 (Ala. 1997) (attorney fees) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Alabama
- Date: December 12, 1997
- URL: https://static.case.law/so2d/713/html/0937-01.html
- Accessed: 2026-12-27
- Pinpoint: 713 So. 2d at 940-941, 953
- File: c-james-v-ace-713so2d937.txt
- Docket: 1960327, 1960328, 1960470 to 1960473, 1960489, 1960490
- Question: whether the plaintiffs could have interim attorney fees for the liability phase
- Vote: opinion by Cook; Almon, Shores and Kennedy concur; See concurs in the result; Hooper, C.J., and Maddox and Houston concur in the result but dissent from the rationale. Four of the seven who voted concurred in the rationale.

**Fact:** Result and the amounts awarded

> They are appeals and cross appeals from a judgment of the Montgomery County Circuit Court awarding to the Alabama Coalition for Equity, Inc. (“ACE”), the Alabama Disabilities Advocacy Program (“ADAP”), and Mary Harper, the original plaintiffs in this action (collectively the “plaintiffs-cross appellants”), interim attorney fees, that is, fees for their efforts that culminated in the order entered in the Liability Phase. We affirm.

(at page 940)

> On November 19, 1996, the Honorable Sarah M. (Sally) Greenhaw, judge of the Montgomery County Circuit Court, entered an order awarding fees in the amounts of $1,800,000; $1,564,375; and $235,360 to ACE, Harper, and ADAP, respectively (the “Greenhaw Fee Order”).

(at page 941)

### C6. Siegelman v. Alabama Association of School Boards, 819 So. 2d 568 (Ala. 2001) (proration) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Alabama
- Date: June 29, 2001
- URL: https://static.case.law/so2d/819/html/0568-01.html
- Accessed: 2026-12-27
- Pinpoint: 819 So. 2d at 570-571, 583
- File: c-siegelman-819so2d568.txt
- Docket: 1000951 and 13 consolidated appeals
- Question: whether the Governor's 6.2 percent proration of the Education Trust Fund could be enjoined as to K-12 programs or salaries
- Vote: opinion by Woodall; Houston, See, Lyons, Brown, Johnstone, Harwood and Stuart concur; Moore, C.J., concurs in the result

**Fact:** The proration

> proration of all original and supplemental appropriations from the Education Trust Fund for fiscal year 2001 in the amount of 6.2%.

(at page 569)

**Fact:** The trial court had relied on a constitutional right to block proration

> On February 22, 2001, following a hearing, the trial court entered an order holding that the Constitution of Alabama guarantees “an equitable and adequate education to every child in Alabama,” and that the implementation of the Governor’s February 2, 2001, proration order would be inconsistent with that guarantee.

(at page 572)

**Fact:** Holding on the salary directive

> In short, the trial court erred in its construction of the 1995 directive and in enjoining the Executive Parties on the basis of that construction. The April 6 order is, therefore, reversed.

(at page 583)

**Fact:** Disposition

> In summary, the appeals in cases no. 1000951, 1000952, 1000953, 1000954, 1000959, 1000995, and 1000998 are dismissed, and the February injunction is vacated. In cases no. 1001233, 1001234, 1001239, 1001240, 1001241, 1001270, and 1001300, the order is reversed insofar as it granted injunctive relief, and the April injunction is dissolved. Further, in cases no. 1001233, 1001234, 1001239, 1001240, and 1001241, to the extent it denied injunctive relief, the order is affirmed.

(at page 583)

### C7. Ex parte James (Alabama Coalition for Equity, Inc. v. James), 836 So. 2d 813 (Ala. 2002) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Alabama
- Date: May 31, 2002
- URL: https://static.case.law/so2d/836/html/0813-01.html
- Accessed: 2026-12-27
- Pinpoint: 836 So. 2d at 815-820 (per curiam), 820-822 (Houston), following pages (Woodall, Moore, Johnstone)
- File: c-ace-v-james-836so2d813.txt
- Docket: 1950030, 1950031, 1950240, 1950241, 1950408, 1950409
- Question: whether the courts should go on with the Equity Funding Case
- Vote: per curiam. See, Brown, Harwood and Stuart concur; Houston concurs specially ("I concur"); Woodall concurs in the result; Moore, C.J., concurs in the result in part and dissents in part; Johnstone dissents; Lyons recused. The per curiam opinion therefore has five of eight participating Justices.

**Fact:** How the case came back: June 29, 2001 order on finality of the liability order

> On December 3, 1997, we remanded cases 1950030, 1950031, 1950240, 1950241, 1950408, and 1950409 to the trial court with directions that that court retain jurisdiction. In order that the question of this Court’s subject-matter jurisdiction over those cases may be addressed, that remand order is ex mero motu vacated to the limited extent of requiring the parties to present briefs directed to the issue whether the order in the liability phase entered on March 31, 1993, declaring that Alabama’s public education system violated 'Ala. Const. art. I, §§ 1, 6, 13, and 22 ... and art. XIV, § 256 ...' was a final, appealable order.

(at page 820)

**Fact:** Holding

> Compelled by the weight of this command and a concern for judicial restraint, we hold (1) that this Court’s review of the merits of the still pending cases commonly and collectively known in this State, and hereinafter referred to, as the “Equity Funding Case,” 1 has reached its end, and (2) that, because the duty to fund Alabama’s public schools is a duty that — for over 125 years2 — the people of this State have rested squarely upon the shoulders of the Legislature, it is the Legislature, not the courts, from which any further redress should be sought. Accordingly, we hold that the Equity Funding Case is due to be dismissed.

(at page 815)

**Fact:** The Court declined to review the liability order

> However, the Liability Order having been purportedly made “final” by the trial court pursuant to Rule 54(b), Ala. R. Civ. P., and never appealed, this Court has, rightly or wrongly, so far refused to review the merits of the Liability Order. Given our ultimate holding in this opinion, we deem it judicially imprudent now — after issuing four decisions in this case over the past nine years — to test the bounds of judicial restraint in such a manner.

(at page 816)

**Fact:** Why no remedy from the bench

> Like the issues surrounding the Liability Order, the issue of the proper remedy in this case raises concerns for judicial restraint, albeit of a different type. With regard to the remedy, our concern is not that this Court should refrain from potentially harming the public’s confidence in the “reasonable certainty, stability, and consistency” of decisions of the judicial branch, but rather that the pronouncement of a specific remedy “from the bench” would necessarily represent an exercise of the power of that branch of government charged by the people of the State of Alabama with the sole duty to administer state funds to public schools: the Alabama Legislature.

(at page 817)

**Fact:** The Court's own summary of 1997 and the conclusion

> While the plurality in Ex parte James opined that, in the abstract, the judiciary had the authority to implement a remedy, it did not attempt this task (which may have proven illustrative, because its concrete, rather than abstract, form would have proven its legislative nature) and instead admitted that “the legislature ... bears the ‘primary responsibility’ for devising a constitutionally valid public school system.” Id. at 882 (quoting McDuffy v. Secretary of the Exec. Office of Educ., 415 Mass. 545, 619 n. 92, 615 N.E.2d 516, 554 n. 92 (1993) (quoting Edgewood Indep. School Dist. v. Kirby, 777 S.W.2d 391, 399 (Tex.1989))). Accordingly, the opinion vacated the trial court’s remedy plan and directed the Legislature to formulate a constitutional education system within one year. Id. at 882. Almost a year later, on rehearing, a majority of the Court modified that opinion to allow the Legislature an undefined and open-ended “reasonable time” within which to formulate such an education system, and the case was remanded to the trial court, which would retain jurisdiction. Id. at 935. Continuing the descent from the abstract to the concrete, we now recognize that any specific remedy that the judiciary could impose would, in order to be effective, necessarily involve a usurpation of that power entrusted exclusively to the Legislature.6 Accordingly, compelled by the authorities discussed above — primarily by our duty under § 43 of the Alabama Constitution of 1901 — we complete our judicially prudent retreat from this province of the legislative branch in order that we may remain obedient to the command of the people of the State of Alabama that we “never exercise the legislative and executive powers, or either of them; to the end that it may be a government of laws and hot of men.” Ala. Const.1901, § 43 (emphasis added). CASES DISMISSED.

(at page 819)

**Fact:** Footnote 6: what the Legislature enacted while the case was pending, including the 1995 Foundation Program act

> We note that the Legislature has not been inactive with respect to education while this litigation has been proceeding. See Ala.Code 1975, § 16-6A-2 et seq. (the Educational Reform Act of 1994); Ala.Code 1975, § 16-6B-1 et seq. (the Education Accountability Act of 1995); and Ala.Code 1975, § 16-13-230 et seq. (the Foundation Program Act of 1995).

(at page 820)

**Fact:** Houston: would have set aside the liability order only if the State had asked

> If the State of Alabama had requested that this Court set aside the Liability Order in this litigation, I would have voted to do so for the following reasons.

(at page 820)

> However, because the majority of this Court is now doing what I said had to be done in my special writing concurring in the result in part and dissenting in part in Ex parte James, supra, I am merely raising my concerns about the lack of subject-matter jurisdiction of the trial court as to all or part of the Liability Order, and I am concurring with the majority of this Court in dismissing these cases.

(at page 821)

**Fact:** Moore, not the Court, would have vacated

> I concur in the result in part and dissent in part. I not only agree that this case should be dismissed, but I would go further and say that it should be vacated. As I explain in this special writing, the trial court never had subject-matter jurisdiction over the original complaints. Therefore, the circuit court’s every act — from the first day — was illegal and is void. I cannot concur with the rationale of the majority opinion because the “Liability Order,” which was not a legal order in the first place, could never be final.

(at page 841)

> I would vacate all judgments heretofore entered in these cases and then dismiss them.

(at page 842)

**Fact:** Johnstone dissent: no appellate jurisdiction

> I respectfully dissent from the decision of this Court purporting to dismiss these cases. We lack appellate jurisdiction to review these cases, to enter any order affecting these cases, and to express any rationale for any such order.

(at page 873)

**What the 2002 opinion does not say:** the per curiam text quoted above dismisses the cases and declines to review the liability order. No sentence of the per curiam opinion vacating or affirming the liability order was found in the saved text. This is a statement about the text searched ("vacat"), not a holding.

## 2. Federal cases on property tax and school funding

### C8. Weissinger v. Boswell, 330 F. Supp. 615 (M.D. Ala. 1971) (via Harvard Caselaw Access Project, which abbreviates it "Lee v. Boswell")

- Type: court opinion
- Issuing body: U.S. District Court, M.D. Ala. (three-judge court)
- Date: June 29, 1971
- URL: https://static.case.law/f-supp/330/html/0615-01.html
- Accessed: 2026-12-27
- Pinpoint: 330 F. Supp. at 617-625
- File: c-weissinger-330fsupp615.txt
- Docket: not shown in the saved text or the HCAP metadata
- Vote: per curiam (Godbold, Grooms, Johnson); no dissent printed
- Plaintiffs included public school children and corporate taxpayers

**Fact:** The question

> The crucial question presented in the case is whether the Due Process and Equal Protection Clauses of the Fourteenth Amendment require the State of Alabama to assess all property within the state at a uniform ratio for ad valorem tax purposes.

(at page 617)

**Fact:** Holding: assessment ratios varying by place were unconstitutional

> Being unable to find any legitimate state objective to be served by the vast disparity which presently exists in Alabama’s ad valorem tax program, this Court is forced to conclude that the variation in percentages, as between geographical areas of the state, results in the arbitrary classification of taxable property and therefore violates the Due Process and Equal Protection Clauses of the Fourteenth Amendment.

(at page 624)

**Fact:** Order: one year to equalize

> The Court is aware of the impact of the present decision upon the tax structure of the state and its subdivisions, since the type of discriminatory treatment here involved is deep-seated and of long standing. For these reasons, the Court will give defendant a reasonable period of time, up to one year from the date of this opinion and order, to bring assessments throughout the state into conformity with the mandate of this opinion. It is so ordered.

(at page 625)

### C9. Knight v. Alabama, 476 F.3d 1219 (11th Cir. 2007) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: U.S. Court of Appeals, 11th Circuit
- Date: January 31, 2007
- URL: https://static.case.law/f3d/476/html/1219-01.html
- Accessed: 2026-12-27
- Pinpoint: 476 F.3d at 1220-1229
- File: c-knight-476f3d1219.txt
- Docket: No. 05-11527
- Vote: opinion by Hill; before Edmondson, C.J., and Hill and Kravitch; no dissent printed

**Fact:** Question and relief sought

> Instead, plaintiffs request an injunction ordering Alabama to fund adequately its system of lower education, and to do so by developing an entirely new method of public school finance in the state.

(at page 1223)

**Fact:** The court on the tax limits

> Plaintiffs allege that Alabama’s tax policies seriously limit the ability of both the State and its counties to raise revenue from property taxes and, therefore, fund its K-12 schools. No one disputes that this is so. Plaintiffs also allege that these constitutionally enshrined tax policies were adopted for segregative purposes and with discriminatory intent. The district court has so held. The trouble is that neither of these contentions advance the plaintiffs’ claim — asserted in its motion for additional relief — that these tax policies may be challenged under Fordice as policies that perpetuate segregation in Alabama’s system of higher education. They may not.

(at page 1226)

**Fact:** Holding

> We conclude that even if underfunding of Alabama’s K-12 schools were related to segregation in its colleges and universities, this relationship is too attenuated and rests on too many unpredictable premises to entitle plaintiffs to relief under Fordice.

(at page 1228)

**Fact:** Disposition

> Because the district court correctly rejected plaintiffs’ newly raised claim that Alabama’s tax policies have a continuing segregative effect on its system of higher education, we hold that the judgment of the district court is AFFIRMED.

(at page 1231)

### C10. Lynch v. Alabama, No. 5:08-cv-00450-CLS (N.D. Ala. 2011), Corrected Memorandum of Opinion (Doc. 296)

- Type: court opinion (court's own copy)
- Issuing body: U.S. District Court, N.D. Ala. (Judge C. Lynwood Smith, Jr.)
- Date: Entered November 7, 2011, nunc pro tunc October 21, 2011
- URL: https://www.alnd.uscourts.gov/sites/alnd/files/opinions/08-cv-00450%20Memorandum%20of%20Opinion.pdf
- Accessed: 2026-12-27
- Pinpoint: Conclusions, opinion pages 793-798 (PDF pages 824-829)
- File: c-lynch-ndala-2011.txt
- Docket: 5:08-cv-00450-CLS (captioned "08-S-450-NE")
- PDF page numbers below; printed lines of footnote numbers may be interleaved in the text

**Fact:** Conclusion on the property tax provisions

> Like it or not, Supreme Court precedent compels a conclusion that the property tax scheme embedded in Alabama’s 1901 Constitution and subsequent amendments does not offend the Fourteenth Amendment’s Equal Protection Clause. The inability of plaintiffs to prove both that the challenged constitutional provisions are the product of a racially-discriminatory intent, and that the provisions produce a racially- disproportionate effect, mandates the application of a “rational basis” standard of judicial review. That lenient test produces, as it nearly always does, a ruling in favor of defendants.

(at PDF page 827)

**Fact:** The court's statement about the school system (not a holding of liability)

> None of this is meant to say, however, that the court is satisfied as to either the quality or equality of public education in this State. Alabama continues to be plagued by an inadequately-funded public school system — one that hinders the upward notion that plaintiffs’ claims would result in the destruction of local control over the schools, and lead to the creation of a centralized public school system similar to that of the Soviet Union). Case 5:08-cv-00450-CLS Document 296-1 Filed 11/07/11 Page 378 of 425 mobility of her citizens, black and white alike, especially in rural counties.

(at PDF page 827)

### C11. I.L. v. Alabama, 739 F.3d 1273 (11th Cir. 2014) (appeal of Lynch) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: U.S. Court of Appeals, 11th Circuit
- Date: January 10, 2014
- URL: https://static.case.law/f3d/739/html/1273-01.html
- Accessed: 2026-12-27
- Pinpoint: 739 F.3d at 1276-1289
- File: c-il-739f3d1273.txt
- Docket: No. 11-15464
- Vote: opinion by Jordan; before Jordan, Anderson and Hornby (D.J.); no dissent printed

**Fact:** The question and result

> This appeal primarily concerns a Fourteenth Amendment challenge to various sections of the Alabama Constitution that are central to the State’s system of ad valorem property taxation. The plaintiffs, black and white children attending public schools in Sumter and Lawrence Counties, filed suit in federal district court, asserting that these provisions are “rooted in [the State’s] historic racially discriminatory policies,” D.E. 31 at 16, and cripple the ability of certain rural, nearly all-black public school systems in Alabama to raise revenues. According to the plaintiffs, the counties in Alabama’s so-called “Black Belt” — a poor, largely agricultural region with a significant African-American population — have been disadvantaged under the current tax system because of “extremely low under-valuation of farm and timber land.” Appellants’ Br. at 39. The plaintiffs further allege that Alabama’s constitutional limitations on millage rates restrict the ability of those in the “Black Belt” to raise property taxes and adequately fund public schools. See id. at 45. The district court, following a bench trial, issued an 804-page order concluding that the plaintiffs had failed to show that the challenged provisions were unconstitutional. The plaintiffs then filed this appeal. After reviewing the briefs and the extensive record, and with the benefit of oral argument, we affirm in part, and remand with instructions to dismiss without prejudice in part for lack of standing.

(at page 1276)

**Fact:** District court findings on intent and impact, as reported

> The district court found that four of the challenged provisions in the Alabama Constitution (Sections 214, 215, and 216 of Article XI and Section 269 of Article XIV) were “enacted with a racially discriminatory intent,” but that two later amendments to another provision of the Alabama Constitution (Amendments 325 and 373 to Section 217 of Article XI) were primarily motivated by financial considerations. See D.E. 296-1 at 775-76. The district court further found that, on a statewide basis, “Alabama’s black citizens and black public school students [were] not disparately impacted by the challenged provisions.” Id. at 779.

(at page 1278)

**Fact:** Millage caps: no standing

> Because we conclude that the plaintiffs lack standing to challenge the millage cap provisions (Sections 214, 215, and 216 of Article XI and Section 269 of Article XIV), the remainder of our discussion focuses solely on Amendments 325 and 373 to Section 217.

(at page 1282)

**Fact:** Classification system (Amendments 325 and 373): merits and disposition

> Here, because the requested remedy would not redress the alleged injury, the plaintiffs lack standing to challenge the constitutional millage cap provisions despite the district court’s finding that they were enacted with discriminatory intent. The plaintiffs’ challenges to these provisions are therefore dismissed without prejudice.

(at page 1288)

> The plaintiffs’ challenges to the State’s property classification system (as set forth in Amendments 325 and 373 to Section 217) are not similarly barred, yet these claims fail because we cannot say that the district court clearly erred in finding that this system

(at page 1288)

**Fact:** The district court's reason for the 1970s amendments, as reported (link to Weissinger)

> After weighing the evidence, the district court was persuaded that the Amendments “were a reaction to the increases in property appraisals and assessments mandated by the Weissinger decision

(at page 1287)

**Fact:** Disposition line

> Affirmed in Part, Vacated in Part, and Remanded With Instructions to Dismiss in Part.

(at page 1288)

## 3. The Alabama Accountability Act and tax credits

### C12. Magee v. Boyd, 175 So. 3d 79 (Ala. 2015) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Alabama
- Date: March 2, 2015
- URL: https://static.case.law/so3d/175/html/0079-01.html
- Accessed: 2026-12-27
- Pinpoint: 175 So. 3d at 88-93, 142-143
- File: c-magee-175so3d79.txt
- Docket: 1130987, 1131020, 1131021
- Questions: whether the Alabama Accountability Act of 2013 was validly passed and whether its tax credits were unconstitutional appropriations or aid to religious schools
- Vote: opinion by Bolin. In 1130987 and 1131021: Moore, C.J., Stuart, Parker, Main and Wise concur; Shaw and Bryan concur in part and concur in the result; Murdock dissents. In 1131020 (denial of intervention): all concur.

**Fact:** Procedural holdings and appropriation holdings

> The plaintiffs challenged the constitu- ■ tionality of the AAA on several grounds. Following the enactment of the AAA on February 28, 2013, no subsequent act of the legislature rendered any of the plaintiffs’ procedural challenges moot. The plaintiffs’ procedural challenges to the AAA did not fall into the realm of nonjus-ticiable political questions implicating separation-of-powers concerns. Instead, the plaintiffs’ allegations of procedural infirmities in the enactment process of the AAA did not implicate a lack of respect due the legislative branch of government, but acknowledged the constitutional responsibility of this Court as the final arbiter of State constitutional disputes. In addressing the merits of the plaintiffs’ constitutional challenges, we hold as follows: (1) that the AAA did not violate the original-purpose requirement of the Alabama Constitution because the substitute bill did not change the general purpose of the HB 84, the original bill; (2) that the AAA did not violate the three-readings requirement of the Alabama Constitution because the substitute bill was germane to and not inconsistent with the general purpose of the original bill so that the substitute bill did not have to be read three times on three different days; (3) that the AAA did not violate the single-subject requirements of the Alabama Constitution simply because the legislature embraced education reform and accountability through making school-flexibility contracts available to underachieving schools and providing tax credits for parents whose children attend failing schools and the AAA did not violate the single-subject requirements by including the tax-credit programs because the tax-credit programs do not involve an appropriation; (4) that the AAA did not violate the prohibition against appropriating money to non-State charitable or educational institutions because “appropriations” are directly related to moneys in the State treasury because it is those public funds that would ultimately satisfy the particular appropriation, whereas the tax-credit programs did not involve moneys that are ever collected by the State or available to the legislature for appropriation; (5) that the AAA also did not violate the prohibí tion against appropriating money to non-State charitable or educational institutions because the refundable tax credits in Section 8 of the AAA are made to the parents of students transferring from a failing school and are not paid to a non-State charitable or educational institution, and, likewise, Section 9 of the AAA does not involve a payment to a non-State charitable or educational institution because the taxpayer receives a tax credit for donations to a scholarship-granting organization; (6) that the AAA does not violate the constitutional requirement that all net proceeds from the State income tax be used for the payment of public-school-teacher salaries because the Section 9 tax-credit program is a tax credit and therefore does not involve funds that actually enter the State treasury; (7) that the AAA does not violate the constitutional prohibition against creating new debt because the tax credits are determined on a yearly basis and paid only from that amount of sales-tax revenue necessary to cover the income-tax credits for that tax year; (8) that the AAA does not violate the constitutional prohibition against appropriating money raised for public schools to the support of religious schools because the AAA does not involve appropriations and because the AAA is neutral with respect to religion, and any governmental assistance to religious schools will flow only through the private choice of the students’ parents; (9) that the AAA does not violate the constitutional prohibition against the State’s advancing religion because the AAA is neutral with respect to religion and any perceived or incidental advancement of religion is from the private choices of individual parents about their children’s education; and (10) that the circuit court did not exceed its discretion in denying the scholarship parents’ post-judgment motion to intervene because, among other things, they were adequately represented by the existing parties.

(at page 142)

**Fact:** Disposition

> Based on the foregoing, the judgment of the circuit court is affirmed in part and reversed in part and the case is remanded for proceedings consistent with this opinion. The order denying the scholarship parents’ motion to intervene is affirmed.

(at page 143)

**Fact:** The tax credits at issue: failing-school credit

> Section 16-6D-8(a)(l)(formerly a part of Section 8) of the AAA provides a refundable Alabama income-tax credit “to the parent of a student enrolled in or assigned to attend a failing school to help offset the cost of transferring the student to a nonfailing public school or nonpublic school of the parent’s choice.”

(at page 119)

### C13. C.M. v. Bentley, 13 F. Supp. 3d 1188 (M.D. Ala. 2014) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: U.S. District Court, M.D. Ala. (Chief Judge Watkins)
- Date: April 8, 2014
- URL: https://static.case.law/f-supp-3d/13/html/1188-01.html
- Accessed: 2026-12-27
- Pinpoint: 13 F. Supp. 3d at 1191 and the ordering paragraph
- File: c-cm-v-bentley-13fsupp3d1188.txt
- Docket: 2:13-CV-591-WKW
- Not on the task list. Federal equal protection challenge to the same act. Appellate history was not checked.

**Fact:** Question

> Plaintiffs C.M., A.Q., S.G., R.A., J.S., J.R., L.M., and K.R., all minors suing by and through next friends, bring this action against Defendants Governor Robert J. Bentley, State Superintendent of Education Dr. Thomas R. Bice, State Commissioner of Revenue Julie P. Magee, and State Comptroller Thomas L. White, Jr., for declaratory and injunctive relief. In a facial challenge, Plaintiffs allege that the Alabama Accountability Act (“the AAA”) violates their right to equal protection under the Fourteenth Amendment.

(at page 1191)

**Fact:** Order

> it is ORDERED that Defendants’ motion to dismiss (Doc. # 26) is GRANTED.

(at page 1215)

## 4. Charter schools and countywide tax money (2025-2026)

Same case: the AASB February 2026 report describes the dismissal of the September 2025 suit (same style and number, 03-CV-2025-901464). No circuit court order was opened; both entries below are secondary.

### C14. Empower Schools of Alabama v. Mackey, AASB Court Report, February 2026 (dismissal)

- Type: secondary
- Issuing body: Alabama Association of School Boards (AASB)
- Date: February 2026
- URL: https://alabamaschoolboards.org/_assets/documents/Court%20Report/February-2026-Court-Report.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1
- File: c-aasb-court-report-feb-26.txt
- Court and number: Circuit Court of Montgomery County, 03-CV-2025-901464
- Plaintiffs: "several Alabama charter schools". The names, the number (news accounts say 11) and whether any are Montgomery schools were not verified.
- AASB represents school boards, which have an interest opposed to the plaintiffs.

**Fact:** Dismissal and grounds

> Reported earlier in Court Report (October 2025), several Alabama charter schools sued the State Superintendent, arguing they were entitled to receive countywide local tax revenues in the same manner as traditional public-school systems and should be included in the annual countywide tax distribution letters sent to county commissioners. Following a hearing held in December 2025, the trial court dismissed the case in favor of the State Superintendent in mid-February 2026. The circuit court held that funding for charter schools is governed by the Alabama charter school law, which grants the State Superintendent the discretionary authority to determine how charter schools receive their portion of local tax revenue. Because the State Superintendent allocates the full 10 mill Foundation Program benefit to charter schools, the Court did not see the need for charter schools to also receive a share of the countywide taxes, nor did the Court find the State Superintendent acted arbitrarily by excluding charter schools from the commissioner distribution letters because one charter school does receive a share of countywide taxes under a settlement. The Court expressed charter schools were not disadvantaged by not receiving a share of countywide taxes since they are guaranteed the equivalent value of 10 mills. The Court also highlighted how certain plaintiffs were precluded from seeking relief under the doctrine of laches. The Court dismissed the charter schools’ claims on the grounds of immunity, lack of a justiciable controversy, and mootness. Requests for mandamus, declaratory judgment, constructive trust, and injunctive relief all failed because the Court determined that the plaintiffs had not demonstrated a legal entitlement to the remedies sought.

(at page 1)

### C15. Empower Schools of Alabama v. Mackey, AASB Court Report, October 2025 (temporary block denied)

- Type: secondary
- Issuing body: AASB
- Date: October 2025
- URL: https://alabamaschoolboards.org/_assets/documents/October%202025%20Court%20Report.pdf
- Accessed: 2026-12-27
- Pinpoint: countywide tax distributions item
- File: c-aasb-court-report-oct-25.txt

**Fact:** Claim and ruling on temporary relief

> In early September, a group of charter schools sued the State Superintendent, asserting they were not included on the annual countywide tax distribution letters sent to county revenue commissioners for the distribution of countywide taxes to school systems located in each county. The plaintiffs claimed they were excluded from the distribution lists, despite fulfilling all legal requirements and providing necessary enrollment data, and this exclusion resulted in a loss of funding for the students they educate. Among the remedies the plaintiffs sought were compelling the State Superintendent to include them as local educational agencies on the distribution letters, the establishment of a constructive trust to hold their share of funds, and a temporary restraining order and permanent injunction to prevent further financial harm.

(at page 4)

> Following a hearing in mid-September, the Court denied the plaintiff’s request for a temporary restraining order and preliminary injunction. The Court found the plaintiffs failed to demonstrate they would suffer immediate and irreparable harm because they had not previously received countywide tax revenue nor relied on it. The Court expressed that the plaintiffs would not experience budget shortfalls, and it considered the harm local public schools would endure and the cuts that would result if their allocation was reduced. Because the plaintiffs did not meet their burden, the Court denied their request.

(at page 4)

**Appeal:** none found. The AASB Court Reports for March through December 2026 do not mention the case, which is not proof that no appeal was filed.

## 5. Other suits, 2024-2026

### C16. Kay Ivey v. Alabama High School Athletic Association (CHOOSE Act athletic eligibility), AASB Court Report, June 2026

- Type: secondary
- Issuing body: AASB
- Date: June 2026; suit number 03-CV-2025-000373
- URL: https://alabamaschoolboards.org/_assets/documents/Court%20Report/June%202026%20Court%20Report.pdf
- Accessed: 2026-12-27
- Pinpoint: matter of interest item
- File: c-aasb-court-report-june-2026.txt
- Not a funding suit. It is the only CHOOSE Act case found.

**Fact:** Ended in settlement

> Reported earlier in Court Report, the legal challenge involving whether the Alabama High School Athletic Association (AHSAA) could limit athletic participation of students using the CHOOSE Act ended in a settlement rather than a court ruling. The lawsuit was brought by Governor Ivey, Speaker Ledbetter, and a parent whose son was a CHOOSE Act participant. Rather than litigating the merits, the parties reached a settlement specific to the named student.

(at page 5)

### C17. City of Tuscaloosa v. Vernon Barnett (Simplified Sellers Use Tax), AASB Court Report, February 2026

- Type: secondary
- Issuing body: AASB
- Date: February 2026; suit number 03-CV-2025-901301
- URL: https://alabamaschoolboards.org/_assets/documents/Court%20Report/February-2026-Court-Report.pdf
- Accessed: 2026-12-27
- Pinpoint: Simplified Sellers Use Tax item
- File: c-aasb-court-report-feb-26.txt
- Local school systems were among the plaintiffs. It concerns the online sales tax that schools share in.

**Fact:** Claim and dismissal without prejudice

> Reported previously in Court Report (January 2026), multiple local school systems were among the plaintiffs suing the Alabama Department of Revenue’s Commissioner, arguing that Alabama’s Simplified Sellers Use Tax (SSUT) program is unlawful. Under the SSUT program, remote merchants are permitted to opt into collecting a flat 8% sales tax rather than paying traditional state and local sales taxes, which the plaintiffs argued diverted millions of tax dollars away from public schools in Alabama. Following a virtual hearing held in mid-January 2026, the judge appointed a mediator in the case. However, the plaintiffs later asked the court to dismiss the lawsuit, expecting this issue to be taken up by the Alabama Legislature. The circuit judge ultimately dismissed the case without prejudice, meaning the plaintiffs can re-file again in the future.

(at page 1)

### Search record for part 5 (not a source)

Searched 2026-12-27:

- AASB Court Report issues August 2025 through December 2026 that were linked on the two index pages read (keywords: charter, CHOOSE, countywide, adequacy, special education, RAISE, millage, sales tax, ad valorem, school tax).
- Web searches, 2024-2026 wording: CHOOSE Act challenge (two searches); school funding adequacy, special education funding, RAISE Act suits (one); charter countywide tax suit, dismissal and appeal (four); school property tax, simplified sellers use tax and millage rulings (one).
- Result: apart from C14 to C17, no filed suit on school funding adequacy, special education funding, the CHOOSE Act's validity, the RAISE Act or school property tax was found.
- Not searched: Montgomery or other circuit court dockets (Alacourt), federal district court dockets, and the Alabama Supreme Court's pending docket. A page should say "none found in the sources searched", not "none exists".
- Lead, unverified (search summaries only): a Huntsville school board member said in 2025 and 2026 that she plans to sue over the CHOOSE Act. No filing was found.

## 6. Other rulings on who gets local school tax money

### C18. Gulf Shores City Board of Education v. Mackey, No. 1210353 (Ala. December 22, 2022) (slip opinion, court copy)

- Type: court opinion
- Issuing body: Supreme Court of Alabama
- Date: December 22, 2022
- URL: https://acis.alabama.gov/displaydocs.cfm?event=6I70KYVP3&no=1127167
- Accessed: 2026-12-27
- Pinpoint: slip opinion pages 26-27, 36; PDF pages below
- File: c-gulfshores-v-mackey-2022.txt
- Appeal from Montgomery Circuit Court, CV-21-900953
- Not on static.case.law; "subject to formal revision" notice. Southern Reporter citation not seen on a page fetched.
- Vote: opinion by Bolin; Wise, Sellers and Mendheim concur; Parker, C.J., and Mitchell concur in part and concur in the result; Shaw, Bryan and Stewart concur in the result. Only four of nine join the whole main opinion; check the special writings before calling any line of reasoning the Court's holding.

**Fact:** County sales tax earmarked by local act is not shared with the new city board

> We conclude that tax proceeds collected pursuant to the local-tax act may not be distributed to the Gulf Shores Board pursuant to § 40-12- 4 and § 16-13-31(b).

(at PDF page 26)

**Fact:** Countywide tax does not violate the district-tax principle

> Because the local-tax act levies a tax that is allocated 1210353 on a countywide basis to support services that are provided countywide, the principle set forth in Garrett that prohibits the levy of special taxes on the citizens of a definite locality to be expended in some other locality has not been violated, and Walker's constitutional claim therefore fails. Accordingly, the circuit court's order dismissing Walker's constitutional claim is due to be affirmed.

(at PDF page 35)

**Fact:** Disposition and vote

> We affirm the circuit court's judgment dismissing the plaintiffs' claims. AFFIRMED. Wise, Sellers, and Mendheim, JJ., concur. Parker, C.J., and Mitchell, J., concur in part and concur in the result, with opinions. Shaw, Bryan, and Stewart, JJ., concur in the result.

(at PDF page 36)

**Fact:** Chief Justice Parker on the scope of his concurrence

> I agree with the main opinion except its omission to address Kelly Walker's claim that the local-tax act, §§ 45-2-244.071 - .077, Ala. Code 1975, violates § 105

(at PDF page 37)

### C19. Garrett v. Colbert County Board of Education, 255 Ala. 86, 50 So. 2d 275 (1950) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Alabama
- Date: December 14, 1950; rehearing denied January 25, 1951
- URL: https://static.case.law/ala/255/html/0086-01.html
- Accessed: 2026-12-27
- Pinpoint: 255 Ala. at 89-93
- File: c-garrett-255ala86.txt
- Docket: 8 Div. 587
- Vote: opinion by Foster; see the saved text for the concurrences

**Fact:** The split at issue (75 percent county board, 25 percent two city boards by population)

> “Seventy-five per cent of -the revenue arising from said taxes under this act shall be allocated and paid over to the County Board of Education of Colbert County. “The remaining twenty-five per cent of said revenue shall be divided between the Board of Education of the City of Tuscumbia and the Board of Education of the City of Sheffield as follows: “The Board of Education of the City of Tuscumbia shall receive such portion and percentage thereof as the population of the City of Tuscumbia bears to the combined population of the said cities computed according to the last or any subsequent Federal census. “The Board of Education of the City of Sheffield shall receive such portion and percentage thereof as the population of the City of Sheffield bears to the combined population of the said cities computed according to the last or any subsequent Federal census.” (Section 9.) “All such revenue arising from, the levy herein made and distributed to the Board of Education of the City of Tuscumbia shall be used exclusively for public school purposes in said City and solely for the maintenance and operation of public schools and the construction and improvement of public school buildings in said City. “All such revenue arising from the levy herein made and distributed to the Board of Education of the City of Sheffield shall be used exclusively for public school purposes in said City and solely for the maintenance and operation of public schools and the construction and improvement of public school buildings in said City of Sheffield.

(at page 89)

**Fact:** A countywide tax may be split by the legislature

> We do not think that principle here serves to strike down Act No. 485 on account of the apportionment feature of it. The tax is a county wide one, having the county as the unit. It is not a tax on one district to be applied to another. It is paid by persons in the two cities and outside the two cities, all alike and for one fund.

(at page 94)

**Fact:** Disposition

> The decree of the trial court is thus modified and, as modified, it is affirmed. Modified and affirmed.

(at page 95)

### C20. Attorney General Opinion 2025-033 (excess required local effort), as summarized in AASB Court Report, August 2025

- Type: secondary
- Issuing body: AASB, summarizing the Alabama Attorney General
- Date: AG opinion May 13, 2025
- URL: https://alabamaschoolboards.org/_assets/documents/Court%20Report/Summer%202025%20Court%20Report.pdf
- Accessed: 2026-12-27
- Pinpoint: State Department, Excess of Tax Receipts item
- File: c-aasb-court-report-aug-25.txt
- Not a court ruling. Flagged for the formula sections: it bears on whether excess 10-mill money is recaptured. Get the opinion itself before use.

**Fact:** No charge-back of excess local effort

> This opinion addressed whether the State Department can “charge back” excess funds to a local school board when the tax receipts the board receives from the required local effort exceed the board’s Foundation Program amount, and if the State Department can use those excess funds to cover shortfalls in other school systems. In 2023, a city school board’s required local effort exceeded the cost of the board’s Foundation Program amount that fiscal year by $4.6 million, due to the city’s high property values and relatively low student count. Here, the Attorney General’s Office concluded that there was no constitutional or statutory authority for the State Department or State Superintendent to redirect excess funds from the required ten mills from one school system to another. Furthermore, the state’s constitution prohibits the use of funds levied in one district for another and mandates that special school taxes levied in a district be used exclusively for that same district. Ala. Const. art XIV, § 269.03 (amend. 3). Given that, the State Department of Education may not “charge back” a local school board for the excess in future years. When a school system collects more in the required local effort than the school system’s Foundation Fund Program allocation, then the school system is permitted to keep the excess.

(at page 7)

## Proposal: pop-ups and timeline (owner chooses)

Pop-ups (five, plus one optional):

1. Alabama Coalition for Equity v. Hunt, liability order, 1993 (C1): the only ruling that declared the school system unconstitutional.
2. Ex parte James, 1997 (C4): affirmed liability and, on rehearing, vacated the remedy order; the page is easy to get wrong without it.
3. Ex parte James, 2002 (C7): dismissed the whole litigation and named the Legislature as the forum for any further redress.
4. I.L. v. Alabama, 2014, with Lynch in the same pop-up (C11, C10): the federal test of the property tax limits that shape the local share.
5. Magee v. Boyd, 2015 (C12): the ruling on the tax-credit scholarships the page covers next to the CHOOSE Act.
6. Optional: Weissinger v. Boswell, 1971 (C8): background to the assessment classes and the lid, which I.L. reports the amendments reacted to.

Timeline only:

- Opinion of the Justices No. 338 (1993): advisory, folds into pop-up 1.
- Remedy order (1993): later vacated; covered in pop-ups 1 and 2.
- Pinto (1995): intervention only.
- James v. ACE (December 1997): attorney fees.
- Siegelman (2001): proration; it is what brought the case back in 2002.
- Knight (2007): higher education desegregation; a step toward Lynch.
- C.M. v. Bentley (2014): federal dismissal, secondary to Magee.
- Empower Schools v. Mackey (2026): circuit court, secondary source only; mention in the charter passage.
- Gulf Shores (2022) and Garrett (1950): better cited in the local sales tax passage than given pop-ups.

## Not found

- Empower Schools v. Mackey: the complaint, the September 2025 and February 2026 orders, plaintiff names, any notice of appeal. Tried web searches and AASB reports. Alacourt dockets are not a free public source and were not tried.
- Barnett v. Jones (Ala. 2021), on a Morgan County local act dividing Simplified Sellers Use Tax money between school boards: seen only in search results; not on the static.case.law route used, and no court copy link was found. Possible addition to part 6.
- Dale County Board of Education v. Daleville City Board of Education (county three-mill tax): seen only in a search result; citation not obtained.
- www.courtlistener.com: robots.txt request returned 403. Not used.
- law.justia.com: not requested (brief).
- publicportal-api.alappeals.gov: one document fetched from a search link proved to be an unrelated workers' compensation opinion; not used.
- A source stating what changed in funding because of Weissinger, Knight, Lynch, I.L., Magee or Gulf Shores was not found in the opinions quoted. For the equity cases, the only funding statements seen are in the opinions themselves (C6 on proration; C7 on dismissal). Knight reports that remedial plans were proposed and none implemented; quote below.

### C21. Knight v. Alabama, on what followed the liability order (same opinion as C9)

- Type: court opinion
- Issuing body: U.S. Court of Appeals, 11th Circuit
- Date: January 31, 2007
- URL: https://static.case.law/f3d/476/html/1219-01.html
- Accessed: 2026-12-27
- Pinpoint: 476 F.3d at 1222-1223
- File: c-knight-476f3d1219.txt

**Fact:** No remedial plan was implemented

> Over the course of the next decade, remedial plans were proposed but none was implemented. Although there was much ado, it turned out to be about nothing much.

(at page 1225)

## Needed from the owner

- Nothing is required for the opinions above. Optional: the February 2026 dismissal order in 03-CV-2025-901464 (and any notice of appeal) from the circuit clerk, and Attorney General Opinion 2025-033.

## Conflicts

- Date of the liability order: the copy appended to Opinion of the Justices No. 338 is headed "Filed April 1, 1993"; the 1995, 1997 and 2002 opinions say March 31, 1993. Certified final June 9, 1993.
- Opinion of the Justices number: No. 338 in the opinion itself; "No. 333" once in Ex parte James (713 So. 2d at 871).
- Remedy order date: the task list says October 1993. October 22, 1993 was preliminary approval; the final, modified order is December 3, 1993 (C3). Judge Greenhaw re-entered final judgment on it October 6, 1995 (C4).
- The 2002 per curiam calls the 1997 main opinion a plurality and says it "vacated the trial court's remedy plan and directed the Legislature ... within one year", later changed on rehearing to a "reasonable time". The rehearing text itself (C4) says "reasonable time" and "vacated".
- The 2002 per curiam says the case was dismissed; Johnstone's dissent says the Court had no jurisdiction left to do it (C7).
- Charter schools: news accounts in search results called the case pending; the AASB February 2026 report says it was dismissed in mid-February 2026. The news accounts seen predate that.

# Part D: late additions by the main session

### D1. Fiscal note, H.B. 237 as enacted (Act 2026-418)

- Type: agency document
- Issuing body: Legislative Services Agency
- Date: July 8, 2026
- URL: https://alaleg.gov/files/pdf/SearchableInstruments/2026RS/FiscalNotes/FN-3PUTGEZ-4.pdf
- Accessed: 2026-12-27
- Pinpoint: page 1
- File: d-fn-hb237.txt

**Fact:** Act number and amount

> House Bill 237 (Act 2026-418) as enacted transfers $399,150,000 from the Education
> Opportunities Reserve (EOR) Fund for fiscal year 2026 to the Renewing Alabama's Investments
> in Student Excellence (RAISE) Fund.

### D2. 2026 Regular Legislative Session Enactments

- Type: secondary
- Issuing body: Alabama Association of School Boards (AASB)
- Date: April 24, 2026
- URL: https://www.alabamaschoolboards.org/_assets/documents/Advocate%20for%20Schools/Advocate%20for%20Schools%20Enactments%204.24.26.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 1 and 6
- File: d-aasb-enactments-2026.txt

**Fact:** RAISE Fund balance

> This transfer brings the RAISE Act Fund balance to $666 million for future years.

**Fact:** Pay raise

> Pay Raise (2%) / Retiree One-time Bonus - Provides for a 2% pay raise for all public education
> employees in FY27, beginning October 1, 2026

**Fact:** Charter school finance authority (Act 2026-585, S.B. 62)

> Charter School Finance Authority - Establishes the Alabama Charter School Finance Authority for
> the purpose of financing projects, including acquisition and construction of charter schools.
> S.62 (Orr)
> Effective October 1, 2026

### D3. School Segregation in Alabama

- Type: secondary
- Issuing body: Equal Justice Initiative
- Date: undated web page
- URL: https://eji.org/news/history-racial-injustice-school-segregation-in-alabama/
- Accessed: 2026-12-27
- Pinpoint: third paragraph
- File: d-eji.txt

**Fact:** Failed amendments, 2004 and 2012

> Efforts in 2004 and 2012 to remove Section 256 failed when a majority of Alabama voters supported keeping the segregationist language in the constitution.

### D4. Lynch v. Alabama, Appendix I-4: section 217 as ratified November 20, 1978

- Type: court opinion (appendix reprinting the constitution)
- Issuing body: U.S. District Court, N.D. Ala.
- Date: November 7, 2011
- URL: https://www.alnd.uscourts.gov/sites/alnd/files/opinions/08-cv-00450%20Memorandum%20of%20Opinion.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pages 54-55, 229 and 844
- File: c-lynch-ndala-2011.txt

**Fact:** Class II limit

> II property shall never exceed 1 ½ percent of the fair and reasonable market value of such taxable

**Fact:** Class IV limit

> shall never exceed 1 1/4 percent of the fair and reasonable market value fo such taxable property in

**Fact:** Limits as the court stated them

> 1.25% (0.0125)

## Part Z. Added 2026-12-30 (open questions)

### Z1. Senate Bill 242 of 2020, enrolled

- Type: act (line numbers removed from the saved text)
- Date: May 2020
- URL: https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2020RS/PrintFiles/SB242-Enr.pdf (accessed 2026-12-30)
- File: z-sb242-2020-enr.txt

**Fact:** The act authorized $1,250,000,000 in bonds.

> The Authority is hereby authorized to sell and issue its Bonds in the aggregate principal amount of $1,250,000,000

**Fact:** $912,125,000 was for K-12 schools.

> Nine hundred twelve million one hundred twenty-five thousand dollars ($912,125,000) to be allocated and expended on behalf of the k-12 public schools in this state

### Z2. AASB, laws enacted in the 2020 session

- Type: secondary
- Date: May 2020
- URL: https://www.alabamaschoolboards.org/images/newsletters/pdf/advocate-for-schools-enactments-2020.pdf (accessed 2026-12-30)
- File: z-aasb-enactments-2020.txt

**Fact:** S.B. 242 took effect May 18, 2020. The list gives it as Act 2020-167.

> S.242 (Orr) Effective May 18, 2020
