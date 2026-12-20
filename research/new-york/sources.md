# New York source packet

State: New York (NY)
Packet compiled: 2026-12-20 (all sources accessed that day)
Compiled by: three source-researcher runs (Part A, formula and current figures; Part B, local revenue and reform legislation; Part C, constitution and court cases). No page text is drafted here.

## How these sources were retrieved (all parts)

- Plain requests only: no browser headers, proxies or fetch services. www.nycourts.gov, www.budget.ny.gov and www.oms.nysed.gov/faru refuse plain requests and were not used. The legislation.nysenate.gov API needs a key and was not used.
- **Statutes and bills:** nysenate.gov. The pages print no session-law history line.
- **Court opinions:** Harvard Caselaw Access Project (static.case.law). Pinpoints are reporter pages.
- **Maisto 2021 and 2023 (C21, C22):** the Third Department's own decisions host, decisions.courts.state.ny.us, which answers plain requests. Pinpoints are slip-opinion pages.
- `File:` names the text in `research/new-york/source-text/` that each quote was checked against.

## Cautions for drafting (all parts)

- **The statute controls over the handbook.** The 2026-27 State Aid Handbook mislabels a year and misprints the charter transitional rate (see the Part A conflicts).
- **Total school aid for 2026-27** is $39 billion, $39.1 billion or $39.6 billion, depending on what is counted (A21, A23, A24). Name the measure each time.
- **Gap Elimination Adjustment start.** Education Law 3602(17) as now printed starts with 2011-12 (B34). The Third Department says the 2010-11 budget introduced it (C20, C21). Attribute each.
- **Foundation Aid phase-in.** The schedule changed several times (B29, B19, C15, C20). Do not give one extension length. Full funding: 2023-24 (B19, B29).
- **NYSER settlement.** The Governor's release, Education Law Center and the Clearinghouse differ on whether the case was discontinued or put on hold (C23 to C25). The stipulation was not opened.
- **Party statements.** The history of Foundation Aid in C18 reports what the complaint alleged.
- **NCES.** New York's finance data exclude prekindergarten programs (B43).
- **OCR slips** in HCAP text are kept in quotes; never carry one onto the page.
- The cautions and "Not found / conflicts" lists inside each part also apply.

## Verification

- **Quotes:** `node scripts/sources/check-quotes.mjs research/new-york/sources.md`. Result on 2026-12-20: 534 checked, 0 missing (Part A 205, Part B 168, Part C 161).
- **Court page numbers:** `check-pages.py`, with its file filter changed to this packet's court files. 143 quotes start on the page cited, 12 could not be tested. 6 print as differing: four are footnotes or text beside them, which HCAP prints at the end of the opinion, and two start before the first page marker. The cited pages stand.
- **2026 budget bill:** Parts A and B named different prints. The Senate page shows S.9006-C as the active print, signed May 28, 2026 as chapter 56; B33 was corrected.

---

# New York source packet, Part A: the formula and current figures

Researcher: source-researcher (Part A). Accessed 2026-12-20. No page text is drafted here.

## How these sources were retrieved

- Plain requests only (curl, no browser headers, proxies or fetch services). Statute text is the nysenate.gov display of the Consolidated Laws; bill text is the nysenate.gov bill page; agency documents are PDFs or pages from stateaid.nysed.gov, nyassembly.gov, assembly.state.ny.us and osc.ny.gov. The legislation.nysenate.gov API was not used. www.budget.ny.gov was not requested (listed under "Not found / conflicts").
- `File:` names the text in `research/new-york/source-text/` that each quote was checked against. Files for this part start with `a-`.
- Where a quotation is from an enrolled bill, the page prints new matter in capitals and struck matter in [brackets]; the final in-force wording is in the section A1 to A8 statute quotes.

## Which text applies to 2026-27

- The nysenate.gov page for Education Law section 3602 shows "Viewing most recent revision (from 2026-10-02)". It already contains the 2026-27 amendments (chapter 56 of the laws of 2026, effective July 1, 2026), so paragraph g of subdivision 4, paragraph kk of subdivision 1 and the 0.6 ELL weight are in force for 2026-27.
- Year-specific language in the section: CPI deemed 2.8 percent for 2024-25 (subd. 4(a)(1)); state sharing ratio cap 0.91 for 2024-25 and 0.93 for 2025-26 and later (subd. 3(g)); ELL weight 0.50 through 2024-25, 0.53 in 2025-26, 0.6 in 2026-27 and after (subd. 1(s)); minimum increase of 2 percent in 2025-26 (subd. 4(f)) and in 2026-27 (subd. 4(g)).

## Cautions

- **Statute files are web copies.** The nysenate.gov text carries `*` and `NB` markers (for example "NB Effective July 1, 2026" after subd. 4(g)). The page does not print the session-law history line.
- **Handbook typos.** The 2026-27 State Aid Handbook contains printing errors, listed under "Not found / conflicts".
- **Two total-school-aid figures.** Official sources give $39 billion, $39.1 billion and $39.6 billion for 2026-27, each defined differently; see A21, A23 and A24 and the conflicts list.


### A1. Education Law section 3602, subdivision 1 (definitions that feed total foundation aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-10-02
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602(1)(c), (h), (j), (n), (o), (q), (r), (s), (w), (x), (kk)
- File: a-edn-3602.txt

**Fact:** 3602(1)(c): actual valuation and selected actual valuation

> c. "Actual valuation" shall mean the valuation of taxable real property in a school district obtained by taking the assessed valuation of taxable real property within such district as it appears upon the assessment roll of the town, city, village, or county in which such property is located, for the calendar year two years prior to the calendar year in which the base year commenced, after revision as provided by law, plus any assessed valuation that was exempted from taxation pursuant to the class one reassessment exemption authorized by section four hundred eighty-five-u of the real property tax law or the residential revaluation exemption authorized by section four hundred eighty-five-v of such law as added by chapter five hundred sixty of the laws of two thousand twenty-one, and dividing it by the state equalization rate as determined by the commissioner of taxation and finance, for the assessment roll of such town, city, village, or county completed during such preceding calendar year. The actual valuation of a central high school district shall be the sum of such valuations of its component districts. Such actual valuation shall include any actual valuation equivalent of payments in lieu of taxes determined pursuant to section four hundred eighty-five of the real property tax law. "Selected actual valuation" shall mean the lesser of actual valuation calculated for aid payable in the current year or the two-year average of the actual valuation calculated for aid payable in the current year and the actual valuation calculated for aid payable in the base year.

**Fact:** 3602(1)(h): adjusted gross income, three-year lag, lottery-prize exclusion, selected adjusted gross income

> h. "Adjusted gross income" shall mean the adjusted gross income of a school district for the calendar year three years prior to the calendar year in which the current year commences. The income data shall be computed in accordance with regulations adopted by the commissioner of taxation and finance based upon personal income tax returns for the calendar year three years prior to the calendar year in which the current school year commences, as reported to the commissioner by September of the base year, including the results of the permanent computerized statewide school district address match and income verification system. Commencing with calendar year two thousand twenty-two, New York state lottery and video lottery gaming individual prizes in excess of one million dollars that when aggregated exceeds twenty-five percent of a district's adjusted gross income shall be excluded from such district's adjusted gross income for the year. The commissioner of taxation and finance shall determine the amount of this exclusion based on the annual report of New York state lottery and video lottery gaming individual prizes in excess of one million dollars produced by the gaming commission pursuant to paragraph three of subdivision c of section sixteen hundred four of the tax law. The adjusted gross income of the city school district of the city of New York shall be the sum of the adjusted gross income of the boroughs of the city. The adjusted gross income of a central high school district shall equal the sum of the adjusted gross income of each of its component school districts. "Selected adjusted gross income" shall mean the lesser of adjusted gross income calculated for aid payable in the current year or the two-year average of the adjusted gross income calculated for aid payable in the current year and the adjusted gross income calculated for aid payable in the base year.

**Fact:** 3602(1)(j): total foundation aid base (2007-08 components, then prior-year total foundation aid from 2008-09)

> j. "Total foundation aid base" for the purposes of this section (i) for aid payable in the two thousand seven--two thousand eight school year, the total foundation aid base shall equal the total amount a district was eligible to receive in the base year for (1) flex aid in an amount equal to the sum of

**Fact:** 3602(1)(j)(ii): foundation aid base from 2008-09 onward

> (ii) For aid payable in the two thousand eight--two thousand nine school year and thereafter, the total foundation aid base shall equal the total amount a district was eligible to receive in the base year pursuant to subdivision four of this section.

**Fact:** 3602(1)(o): English language learner count

> o. "English language learner count" shall mean the number of pupils served in the base year in programs for pupils who are English language learners approved by the commissioner pursuant to the provisions of this chapter and in accordance with regulations adopted for such purpose.

**Fact:** 3602(1)(q): poverty count, 65 percent weights, economically disadvantaged and SAIPE counts

> q. "Poverty count" shall mean the sum of the product of the economically disadvantaged student count multiplied by sixty-five percent, plus the product of the SAIPE count multiplied by sixty-five percent, where: (i) "Economically disadvantaged student count" shall mean the product of the public school enrollment of the school district on the date enrollment was counted in accordance with this subdivision for the base year multiplied by the three-year average economically disadvantaged rate; and (ii) "SAIPE count" shall mean the product of the public school enrollment of the school district on the date enrollment was counted in accordance with this subdivision for the base year multiplied by the three-year average small area income and poverty estimate rate. (iii) "Three-year average small area income and poverty estimate rate"

**Fact:** 3602(1)(q)(iv): economically disadvantaged count and three-year average rate

> (iv) (1) "Economically disadvantaged count" shall be equal to the unduplicated count of all children registered to receive educational services in grades kindergarten through twelve, including children in ungraded programs who participate in, or whose family participates in, economic assistance programs, such as the free or reduced-price lunch programs, Social Security Insurance, Supplemental Nutrition Assistance Program, Foster Care, Refugee Assistance (cash or medical assistance), Earned Income Tax Credit (EITC), Home Energy Assistance Program (HEAP), Safety Net Assistance (SNA), Bureau of Indian Affairs (BIA), or Temporary Assistance for Needy Families (TANF). (2) "Economically disadvantaged rate" shall mean the quotient arrived at when dividing the economically disadvantaged count by public enrollment as computed pursuant to subparagraph one of paragraph n of this subdivision. (3) "Three-year average economically disadvantaged rate" shall equal the quotient of: (i) the sum of the economically disadvantaged count for the school year prior to the base year, plus such number for the school year two years prior to the base year, plus such number for the school year three years prior to the base year; divided by (ii) the sum of enrollment as computed pursuant to subparagraph one of paragraph n of this subdivision for the school year prior to the base year, plus such number for the school year two years prior to the base year, plus such number for the school year three years prior to the base year, rounded to four decimals.

**Fact:** 3602(1)(r): sparsity count and factor

> r. "Sparsity count", for districts operating a kindergarten through grade twelve school program, shall mean the product of (i) the base year public school enrollment of the district and (ii) the sparsity factor, which shall mean the quotient, computed to three decimals without rounding, of the positive remainder of twenty-five minus the enrollment per square mile divided by fifty and nine tenths, but not less than zero.

**Fact:** 3602(1)(r): enrollment per square mile

> Enrollment per square mile shall be the quotient, computed to two decimals without rounding, of the public school enrollment of the school district on the date enrollment was counted in accordance with this subdivision for the base year divided by the square miles of the district, as determined by the commissioner.

**Fact:** 3602(1)(s): extraordinary needs count, with ELL weight by year (0.50, 0.53, 0.6)

> s. "Extraordinary needs count" shall mean the sum of (i) the product of the English language learner count multiplied by the ELL weight, (ii) the poverty count, (iii) the homeless and foster count, plus (iv) the sparsity count, provided that the 'ELL weight' shall be five tenths (0.50) for the two thousand twenty-four--two thousand twenty-five school year and prior, fifty-three hundredths (0.53) in the two thousand twenty-five--two thousand twenty-six school year, and six tenths (0.6) in the two thousand twenty-six--two thousand twenty-seven school year and thereafter.

**Fact:** 3602(1)(w): extraordinary needs percent

> w. "Extraordinary needs percent" shall mean the quotient of the extraordinary needs count for the base year, calculated pursuant to paragraph s of this subdivision, divided by the public school district enrollment for the base year, calculated pursuant to subparagraph two of paragraph n of this subdivision.

**Fact:** 3602(1)(x): enrollment index

> x. "Enrollment index" shall be computed by dividing the public school enrollment for the current year by public school enrollment for the base year, both as defined in paragraph n of this subdivision, with the result carried to three places without rounding.

**Fact:** 3602(1)(hh): consumer price index used to adjust the foundation amount

> hh. "Consumer price index" shall mean the quotient of: (i) the average of the national consumer price indexes determined by the United States department of labor for the twelve-month period preceding January first of the current year minus the average of the national consumer price indexes determined by the United States department of labor for the twelve-month period preceding January first of the prior year, divided by (ii) the average of the national consumer price indexes determined by the United States department of labor for the twelve-month period preceding January first of the prior year, with the result expressed as a decimal to three places.

**Fact:** 3602(1)(i)(4): weighted foundation pupils with disabilities, weight 1.41 and 0.5 for declassified pupils

> (4) "Weighted foundation pupils with disabilities" shall mean the sum of (i) the full-time equivalent enrollment, as defined in the regulations of the commissioner, of pupils with disabilities who have been determined by a school district committee on special education to require any of the following types and levels of programs or services specified in this subparagraph, and who receive such programs and services from the school district of attendance, multiplied by a special services weighting based on an analysis of costs of special education and general education in successful school districts, provided that the weighting for the two thousand seven--two thousand eight school year and thereafter shall be one and forty-one hundredths (1.41): (A) placement for sixty per centum or more of the school day in a special class, or (B) home or hospital instruction for a period of more than sixty days, or (C) special services or programs for more than sixty per centum of the school day, or (D) placement for twenty per centum or more of the school week in a resource room or to require special services or programs including related services for twenty per centum or more of the school week, or in the case of pupils in grades seven through twelve or a multi-level middle school program as defined by the commissioner or in the case of pupils in grades four through six in an elementary school operating on a period basis, the equivalent of five periods per week, but not less than the equivalent of one hundred eighty minutes in a resource room or in other special services or programs including related services, or (E) at least two hours per week of direct or indirect consultant teacher services, in accordance with regulations of the commissioner adopted for such purpose, plus (ii) the full time equivalent enrollment of declassification pupils multiplied by a declassification weighting of five-tenths (0.5).

**Fact:** 3602(1)(kk): homeless and foster count, 0.12 weight each, three-year averages (added by the 2026 act)

> kk. "Homeless and foster count" shall mean the sum of (i) the product of twelve hundredths (0.12) multiplied by the three-year average of students experiencing homelessness plus (ii) the product of twelve hundredths (0.12) multiplied by the three-year average of foster students, where:

**Fact:** 3602(1)(kk)(2), (4): three-year averages divided by three

> (2) the "three-year average of students experiencing homelessness" shall be equal to the quotient of (i) the unduplicated count of students experiencing homelessness for the school year prior to the base year, plus such number for the school year two years prior to the base year, plus such number for the school year three years prior to the base year, divided by (ii) three, rounded to the nearest whole number;

**Fact:** 3602(1)(jj): small city school districts defined by the 2014-15 listing

> jj. "Small city school districts" shall mean any school districts that were designated as small city school districts or central school districts whose boundaries include a portion of a small city for the school aid computer listing produced by the commissioner in support of the enacted budget for the two thousand fourteen--two thousand fifteen school year and entitled "SA141-5".


### A2. Education Law section 3602, subdivision 2 (pupil counts)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-10-02
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602(2)(g), (h)
- File: a-edn-3602.txt

**Fact:** 3602(2)(g): total aidable foundation pupil units (ADM times enrollment index, summer 12 percent, weighted foundation pupils with disabilities); either current or two-year average

> g. Computation of total aidable foundation pupil units. Total aidable foundation pupil units shall be the sum of (1) the district's average daily membership computed pursuant to this section for the year prior to the base year multiplied by the enrollment index computed pursuant to this section for the base year plus (2) the product of the average daily membership of summer session pupils and twelve percent plus (3) the year prior to the base year weighted foundation pupils with disabilities. For the purposes of computing total foundation aid a district may use either total aidable foundation pupil units for the current aid year or the average of total foundation aidable pupil units for the current aid year and the prior aid year, using current aid year definitions of total aidable foundation pupil units for both years.

**Fact:** 3602(2)(h)(1): total wealth foundation pupil units

> h. Computation of total wealth foundation pupil units. (1) Total wealth foundation pupil units shall mean the sum of (i) average daily membership for the year prior to the base year as computed in this section, plus (ii) the full-time equivalent enrollment of resident pupils attending public school elsewhere, less the full-time equivalent enrollment of nonresident pupils, plus (iii) the full-time equivalent enrollment of resident pupils attending full-time in board of cooperative educational services (not otherwise specifically included).


### A3. Education Law section 3602, subdivision 3 (aid ratios)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-10-02
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602(3)(a)(2), (b)(2), (c)(2), (d), (e), (f), (g)
- File: a-edn-3602.txt

**Fact:** 3602(3)(a)(2): pupil wealth ratio for total foundation aid

> (2) "Pupil wealth ratio for total foundation aid" shall mean the number computed to three decimals without rounding obtained when the selected actual valuation of a school district divided by the total wealth pupil units is divided by the statewide average selected actual valuation per total wealth pupil unit as computed by the commissioner in accordance with the provisions of this section. Such statewide average selected actual valuation per total wealth pupil unit shall be established each year by the commissioner using the selected actual valuation computed under paragraph c of subdivision one of this section. Such statewide average shall be transmitted to the school districts. Such statewide average shall be rounded to the nearest hundredth and shall include the selected actual valuation and total wealth pupil units of all school districts eligible for aid pursuant to this section except central high school districts. For the purposes of calculating such statewide average the data for the city school district of the city of New York shall be citywide data.

**Fact:** 3602(3)(b)(2): alternate pupil wealth ratio for total foundation aid (income)

> (2) "Alternate pupil wealth ratio for total foundation aid" shall mean the number computed to three decimals without rounding obtained when the selected adjusted gross income of a school district for the calendar year two years prior to the calendar year in which the base year began divided by the total wealth pupil units of such district is divided by the statewide selected adjusted gross income per total wealth pupil unit.

**Fact:** 3602(3)(c): combined wealth ratio, 50 percent property and 50 percent income

> c. (1) "Combined wealth ratio" shall mean the number computed to three decimals without rounding obtained when fifty per centum of the pupil wealth ratio is added to fifty per centum of the alternate pupil wealth ratio. (2) "Combined wealth ratio for total foundation aid" shall mean the number computed to three decimals without rounding obtained when fifty per centum of the pupil wealth ratio for total foundation aid is added to fifty per centum of the alternate pupil wealth ratio for total foundation aid.

**Fact:** 3602(3)(d): income wealth index

> d. "Income wealth index" shall mean the number computed to three decimals without rounding obtained when the adjusted gross income of a school district for the calendar year two years prior to the calendar year in which the base year began divided by the total wealth foundation pupil units of such district is divided by the statewide adjusted gross income per total wealth foundation pupil units.

**Fact:** 3602(3)(d): income wealth index, central high school and New York City treatment

> The adjusted gross income of a central high school district shall equal the sum of the adjusted gross income of each of its component school districts.

**Fact:** 3602(3)(e)(3)-(5): building aid ratio (51 percent), low income wealth ratio (1.263 times state sharing ratio)

> (3) The resident weighted average daily attendance wealth ratio shall mean the actual valuation per resident pupil of the school district divided by such state average actual valuation per pupil, carried to three decimal places without rounding. (4) The building aid ratio shall be computed by subtracting from one the product obtained by multiplying the resident weighted average daily attendance wealth ratio by fifty-one percent. Such aid ratio shall be expressed as a decimal carried to three places without rounding, but shall not be less than zero. (5) The additional building aid ratio for low income wealth school districts shall be the product obtained by multiplying the state sharing ratio by one and two hundred sixty-three thousandths (1.263).

**Fact:** 3602(3)(f): BOCES aid ratio, eight mills, floor 36 percent, cap 90 percent

> f. The board of cooperative educational services aid ratio shall equal the greater of: (1) an amount equal to one minus the quotient expressed as a decimal to three places without rounding of eight mills divided by the tax rate of the local district computed upon the actual valuation of taxable property, as determined pursuant to subdivision one of this section, expressed in mills to the nearest tenth as determined by the commissioner, provided, however, that where services are provided to a school district which is included within a central high school district or to a central high school district, such amount shall equal one minus the quotient expressed as a decimal to three places without rounding of three mills divided by the tax rates, expressed in mills to the nearest tenth, of such districts, as determined by the commissioner or (2) an amount computed by subtracting from one the product obtained by multiplying the resident weighted average daily attendance wealth ratio by fifty-one percent. Such aid ratio shall be expressed as a decimal carried to three places without rounding but shall not be less than thirty-six percent and shall not be greater than ninety percent.

**Fact:** 3602(3)(g): state sharing ratio, tiers (1.37 and 1.23; 1 and 0.616 for foundation aid; 0.80 and 0.39; 0.51 and 0.173), 105 percent for high need districts

> g. Computation of the state sharing ratio. The state sharing ratio shall be the higher of: (1) a value computed by subtracting from one and thirty-seven hundredths the product obtained by multiplying the combined wealth ratio by one and twenty-three hundredths; or (2) a value computed by subtracting from one the product obtained by multiplying the combined wealth ratio by sixty-four hundredths, provided however, that for the purpose of computing the state sharing ratio for total foundation aid, the tier two value shall be computed by subtracting from one the product obtained when multiplying the combined wealth ratio by six hundred sixteen thousandths (0.616) and such values shall be computed using the combined wealth ratio for total foundation aid in place of the combined wealth ratio; or (3) a value computed by subtracting from eighty hundredths the product obtained by multiplying the combined wealth ratio by thirty-nine hundredths; or (4) a value computed by subtracting from fifty-one hundredths the product obtained by multiplying the combined wealth ratio by twenty-two hundredths, provided, however, that for the purpose of computing the state sharing ratio for total foundation aid, the tier four value shall be computed by subtracting from fifty-one hundredths the product obtained by multiplying the combined wealth ratio by one hundred seventy-three thousandths and such values shall be computed using the combined wealth ratio for total foundation aid in place of the combined wealth ratio, and, for high need school districts, as determined pursuant to clause (c) of subparagraph two of paragraph c of subdivision six of this section for the school aid computer listing produced by the commissioner in support of the enacted budget for the two thousand seven--two thousand eight school year and entitled "SA0708", such values shall be multiplied by one hundred five percent.

**Fact:** 3602(3)(g): closing paragraph, maximum 0.90 generally, 0.91 for 2024-25, 0.93 from 2025-26

> Such result shall be expressed as a decimal carried to three places without rounding, but shall not be greater than ninety hundredths nor less than zero, provided, however, that for the purpose of computing the state sharing ratio for total foundation aid in the two thousand twenty-four--two thousand twenty-five school year, such result shall not be greater than ninety-one hundredths (0.91), and that for the purpose of computing the state sharing ratio for total foundation aid in the two thousand twenty-five--two thousand twenty-six school year and thereafter, such result shall not be greater than ninety-three hundredths (0.93).


### A4. Education Law section 3602, subdivision 4 (total foundation aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-10-02
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602(4) (opening paragraph), (4)(a)(1)-(5), (4)(b)-(g)
- File: a-edn-3602.txt
- Note: The section prints no dollar figure for the foundation amount. The statute defines it as the average per pupil cost of general education in successful districts, adjusted yearly by the consumer price index; the dollar values come from A18 and A19. The statute prints no 2026-27 phase-in: phase-in language no longer appears in subdivision 4.

**Fact:** 3602(4) opening: eligibility, total aidable foundation pupil units times selected foundation aid, $500 floor, New York City citywide

> 4. Total foundation aid. In addition to any other apportionment pursuant to this chapter, a school district, other than a special act school district as defined in subdivision eight of section four thousand one of this chapter, shall be eligible for total foundation aid equal to the product of total aidable foundation pupil units multiplied by the district's selected foundation aid, which shall be the greater of five hundred dollars ($500) or foundation formula aid. Total aidable foundation pupil units shall be calculated pursuant to paragraph g of subdivision two of this section. For the purposes of calculating aid pursuant to this subdivision, aid for the city school district of the city of New York shall be calculated on a citywide basis.

**Fact:** 3602(4)(a): foundation formula aid equals foundation amount x regional cost index x pupil need index minus expected minimum local contribution

> a. Foundation formula aid. Foundation formula aid shall equal the remainder when the expected minimum local contribution is subtracted from the product of the foundation amount, the regional cost index, and the pupil need index, or: (foundation amount x regional cost index x pupil need index)- expected minimum local contribution.

**Fact:** 3602(4)(a)(1): foundation amount, annual CPI adjustment, 2024-25 CPI deemed 2.8 percent

> (1) The foundation amount shall reflect the average per pupil cost of general education instruction in successful school districts, as determined by a statistical analysis of the costs of special education and general education in successful school districts, provided that the foundation amount shall be adjusted annually to reflect the percentage increase in the consumer price index as defined by paragraph hh of subdivision one of this section, provided that for the two thousand twenty-four--two thousand twenty-five school year, the percentage increase in the consumer price index shall be deemed to be two and eight-tenths percent (0.028).

**Fact:** 3602(4)(a)(2): regional cost index table (nine regions) and Westchester 1.351 from 2025-26

> (2) The regional cost index shall reflect an analysis of labor market costs based on median salaries in professional occupations that require similar credentials to those of positions in the education field, but not including those occupations in the education field, provided that the regional cost indices for the two thousand seven--two thousand eight school year and thereafter shall be as follows: Labor Force Region Index Capital District 1.124 Southern Tier 1.045 Western New York 1.091 Hudson Valley 1.314 Long Island/NYC 1.425 Finger Lakes 1.141 Central New York 1.103 Mohawk Valley 1.000 North Country 1.000 Provided that in the two thousand twenty-five--two thousand twenty-six school year and thereafter, the regional cost index for Westchester county shall be 1.351.

**Fact:** 3602(4)(a)(3): pupil need index, one plus the extraordinary needs percent, between 1 and 2

> (3) The pupil need index shall equal the sum of one plus the extraordinary needs percent, provided, however, that the pupil need index shall not be less than one nor more than two. The extraordinary needs percent shall be calculated pursuant to paragraph w of subdivision one of this section.

**Fact:** 3602(4)(a)(4): expected minimum local contribution, lesser of the tax-rate measure and the state-sharing measure; local tax factor; income wealth index bounded 0.65 to 2.0

> (4) The expected minimum local contribution shall equal the lesser of (i) the product of (A) the quotient arrived at when the selected actual valuation is divided by total wealth foundation pupil units, multiplied by (B) the product of the local tax factor, multiplied by the income wealth index, or (ii) the product of (A) the product of the foundation amount, the regional cost index, and the pupil need index, multiplied by (B) the positive difference, if any, of one minus the state sharing ratio for total foundation aid. The local tax factor shall be established by May first of each year by determining the product, computed to four decimal places without rounding, of ninety percent multiplied by the quotient of the sum of the statewide average tax rate as computed by the commissioner for the current year in accordance with the provisions of paragraph e of subdivision one of section thirty-six hundred nine-e of this part plus the statewide average tax rate computed by the commissioner for the base year in accordance with such provisions plus the statewide average tax rate computed by the commissioner for the year prior to the base year in accordance with such provisions, divided by three. The income wealth index shall be calculated pursuant to paragraph d of subdivision three of this section, provided, however, that for the purposes of computing the expected minimum local contribution the income wealth index shall not be less than sixty-five percent (0.65) and shall not be more than two hundred percent (2.0). The selected actual valuation shall be calculated pursuant to paragraph c of subdivision one of this section. Total wealth foundation pupil units shall be calculated pursuant to paragraph h of subdivision two of this section.

**Fact:** 3602(4)(a)(5): total foundation aid defined

> (5) For the purposes of this subdivision, "total foundation aid" shall be equal to the product of the total aidable foundation pupil units multiplied by the district's selected foundation aid.

**Fact:** 3602(4)(b): increase over the foundation aid base is a state grant for general use

> b. Notwithstanding any other provision of law to the contrary, for the two thousand seven--two thousand eight school year and thereafter, the additional amount payable to each school district pursuant to this subdivision in the current year as total foundation aid, after deducting the total foundation aid base, shall be deemed a state grant in aid identified by the commissioner for general use for purposes of section seventeen hundred eighteen of this chapter.

**Fact:** 3602(4)(c): public excess cost aid set-aside from foundation aid (2006-07 baseline times CPI growth; 54.1 percent deemed for 2024-25)

> c. Public excess cost aid setaside. Each school district shall set aside from its total foundation aid computed for the current year pursuant to this subdivision an amount equal to the product of: (i) the difference between the amount the school district was eligible to receive in the two thousand six--two thousand seven school year pursuant to or in lieu of paragraph six of subdivision nineteen of this section as such paragraph existed on June thirtieth, two thousand seven, minus the amount such district was eligible to receive pursuant to or in lieu of paragraph five of subdivision nineteen of this section as such paragraph existed on June thirtieth, two thousand seven, in such school year, and (ii) the sum of one and the percentage increase in the consumer price index for the current year over such consumer price index for the two thousand six--two thousand seven school year, as defined by paragraph hh of subdivision one of this section, provided that the percentage increase in the consumer price index for the two thousand twenty-four--two thousand twenty-five school year over such consumer price index for the two thousand six--two thousand seven school year shall be deemed to be fifty-four and one-tenth percent (0.541). Notwithstanding any other provision of law to the contrary, the public excess cost aid setaside shall be paid pursuant to section thirty-six hundred nine-b of this part.

**Fact:** 3602(4)(d): New York City may use foundation aid for afterschool programs through 2028-29

> d. For the two thousand fourteen--two thousand fifteen through two thousand twenty-eight--two thousand twenty-nine school years a city school district of a city having a population of one million or more may use amounts apportioned pursuant to this subdivision for afterschool programs.

**Fact:** 3602(4)(f): 2025-26 payable foundation aid: greater of total foundation aid or 1.02 times the foundation aid base

> f. Foundation aid payable in the two thousand twenty-five--two thousand twenty-six school year. Notwithstanding any provision of law to the contrary, foundation aid payable in the two thousand twenty-five--two thousand twenty-six school year shall equal the greater of total foundation aid or the product of one and two hundredths (1.02) multiplied by the foundation aid base.

**Fact:** 3602(4)(g): 2026-27 payable foundation aid: same 1.02 floor (added by the 2026 act, effective July 1, 2026)

> * g. Foundation aid payable in the two thousand twenty-six--two thousand twenty-seven school year. Notwithstanding any provision of law to the contrary, foundation aid payable in the two thousand twenty-six--two thousand twenty-seven school year shall equal the greater of total foundation aid or the product of one and two hundredths (1.02) multiplied by the foundation aid base. * NB Effective July 1, 2026


### A5. Education Law section 3602, subdivisions 5 and 5-a (public excess cost aids for students with disabilities)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-10-02
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602(5), (5)(a), (5-a)(g)-(h)
- File: a-edn-3602.txt

**Fact:** 3602(5): public high cost excess cost aid; threshold is the lesser of $10,000 or four times expense per pupil; aid is excess cost aid ratio times the cost above three times expense per pupil

> 5. Public high cost excess cost aid. A school district having a pupil with a disability of school age for whom the cost, as approved by the commissioner, of appropriate special services or programs exceeds the lesser of ten thousand dollars or four times the expense per pupil without limits shall be entitled to an additional apportionment for each such child computed by multiplying the district's excess cost aid ratio by the amount by which such cost exceeds three times the district's expense per pupil without limits.

**Fact:** 3602(5)(a): expense per pupil bounds ($2,000 floor; greater of $7,110 or the statewide average); excess cost aid ratio (1 minus 51 percent of combined wealth ratio, minimum 25 percent)

> (1) Expense per pupil for the purposes of this subdivision shall be not less than two thousand dollars and not more than the greater of seven thousand one hundred ten dollars or the statewide average of such expense per pupil. Such statewide average expense per pupil shall be computed and rounded to the nearest fifty dollars by the commissioner using the expense and pupils as estimated by school districts or as determined by the commissioner for use in determining the expense per pupil of the district pursuant to paragraph f of subdivision one of this section for all districts eligible for aid pursuant to this section. For the purposes of calculating such statewide expense per pupil, the data for the city school district of the city of New York shall be city-wide data. (2) The excess cost aid ratio shall be computed by subtracting from one the product obtained by multiplying fifty-one per centum by the combined wealth ratio. This aid ratio shall be expressed as a decimal carried to three places without rounding, but not less than twenty-five percent.

**Fact:** 3602(5-a)(g)-(h): supplemental public excess cost aid, 91 percent formula and later frozen base amounts

> g. Supplemental public excess cost aid shall equal the product of ninety-one hundredths and the positive difference, if any, of: (1) the difference of the total supplemental excess cost amount minus the supplemental public excess cost aid base, minus (2) the positive difference of the district's total foundation aid minus the product of one hundred three percent and the total foundation aid base. h. Notwithstanding section thirty-six hundred nine-a of this part, the apportionment provided for in this subdivision shall be paid pursuant to section thirty-six hundred nine-b of this part. For the two thousand eight--two thousand nine school year, each school district shall be entitled to an apportionment equal to the product of fifteen percent and the additional apportionment computed pursuant to this subdivision for the two thousand seven--two thousand eight school year. For the two thousand nine--two thousand ten school year and thereafter each school district shall be entitled to an apportionment equal to the amount set forth for such school district as "SUPPLEMENTAL PUB EXCESS COST" under the heading "2008-09 BASE YEAR AIDS" in the school aid computer listing produced by the commissioner in support of the budget for the two thousand nine--two thousand ten school year and entitled "SA0910".


### A6. Education Law section 3602, subdivision 6 (building aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-10-02
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602(6) (opening), (6)(a)(1)-(3), (6)(b)(1)-(2), (6)(c)(2), (6-a) to (6-i)
- File: a-edn-3602.txt
- Note: Subdivision 6 runs to about 1,900 lines of the saved text (assumed amortization, final cost reports, special cases). Only the core calculation is quoted.

**Fact:** 3602(6) opening: base is approved capital outlay and debt service; five-year capital facilities plan required

> 6. Apportionment for capital outlays and debt service for school building purposes. Any apportionment to a school district pursuant to this subdivision shall be based upon base year approved expenditures for capital outlays incurred prior to July first, two thousand one from its general fund, capital fund or reserved funds and current year approved expenditures for debt service

**Fact:** 3602(6) opening: capital outlays incurred on or after July 1, 2002 are aidable as debt service under assumed amortization

> Approved expenditures for capital outlays from a school district's general fund, capital fund or reserved funds that are incurred on or after July first, two thousand two, and are not aidable pursuant to subdivision six-f of this section, shall be aidable as debt service under an assumed amortization established pursuant to paragraphs e and j of this subdivision.

**Fact:** 3602(6)(a)(1): cost allowance, per pupil allowance up to $6,375, labor and materials index, grade-level factors

> (1) For new construction and the purchase of existing structures, the cost allowances shall be based upon the rated capacity of the building or addition and a basic per pupil allowance of up to six thousand three hundred seventy-five dollars adjusted monthly by a statewide index reflecting changes in the cost of labor and materials since July first, nineteen hundred ninety-two, established by the commissioner of labor, modified by an annual county or multi-county labor market composite wage rate, established by the commissioner of labor in consultation with the commissioner, for July first of the base year, commencing July first, nineteen hundred ninety-seven for general construction contracts awarded on or after July first, nineteen hundred ninety-eight, indexed to the median of such county or multi-county rates, but not less than one. Such base allowance shall apply to a building or an addition housing grades prekindergarten through six and shall be adjusted for a building or an addition housing grades seven through nine by a factor of one and four-tenths, for a building or an addition housing grades seven through twelve by a factor of one and five-tenths, for a building or addition housing special education programs by a factor of two, except that where such building or addition is connected to, or such space is located within, a public school facility housing programs for nondisabled pupils, as approved by the commissioner, a factor of three shall be used.

**Fact:** 3602(6)(a)(2): incidental costs up to 20 percent (K-6) and 25 percent (7-12, special education)

> (2) Where a school district has expenditures for site purchase, grading or improvement of the site, original furnishings, equipment, machinery or apparatus, or professional fees, or other incidental costs, the cost allowances for new construction and the purchase of existing structures may be increased by the actual expenditures for such purposes but by not more than the product of the applicable cost allowance established pursuant to subparagraph one of this paragraph and twenty per centum for school buildings or additions housing grades prekindergarten through six and by not more than the product of such cost allowance and twenty-five per centum for school buildings or additions housing grades seven through twelve and by not more than the product of such cost allowance and twenty-five per centum for school buildings or additions housing special education programs as approved by the commissioner.

**Fact:** 3602(6)(b)(1): aid equals approved expenditures (assumed amortization, leases, debt service) times the aid ratio

> b. (1) The apportionment for school building purposes to any district shall be determined by adding the amount of its current year approved expenditures for lease or other annual payments under the provisions of section four hundred three-b, subdivision eight of section twenty-five hundred three, or subdivision six of section twenty-five hundred fifty-four of this chapter, other than payments under a lease-purchase agreement or an equivalent agreement, plus the amount of its current year approved expenditures under an assumed amortization for capital outlays for school building purposes from its general fund, capital fund or from a reserve fund to the amount of its current year approved expenditures for debt service for such purposes and multiplying the sum by its aid ratio.

**Fact:** 3602(6)(b)(2)(ii): additional apportionment for projects approved on or after July 1, 1998; enhanced ratio is the building aid ratio plus one-tenth, capped at 0.98 (high need) or 0.95

> (ii) Apportionment. The apportionment pursuant to this subparagraph shall equal the product of such eligible approved expenses determined in accordance with the provisions of clause (i) of this subparagraph and this section and the incentive decimal computed for use in the year in which the project was approved. The incentive decimal shall equal the positive remainder resulting when the district's building aid ratio selected pursuant to paragraph c of this subdivision is subtracted from the enhanced building aid ratio. The enhanced building aid ratio shall equal the sum of the building aid ratio selected for use in the current year pursuant to paragraph c of this subdivision and one-tenth, computed to three decimals without rounding, but not more than (a) ninety-eight hundredths for a high need school district, as defined pursuant to regulations of the commissioner, for all school building projects approved by the voters of the school district or by the board of education of a city school district in a city with more than one hundred twenty-five thousand inhabitants, and/or the chancellor in a city school district in a city having a population of one million or more, on or after July first, two thousand five, or (b) ninety-five hundredths for any other school building project or school district, nor less than one-tenth.

**Fact:** 3602(6)(c)(2)(b)-(c): projects approved on or after July 1, 2000 use the greater of the current building aid ratio or the 1999-2000 ratio minus one-tenth; high need supplemental ratio (5 percent, capped at 0.98)

> (b) For aid payable in the school years two thousand--two thousand one and thereafter for all school building projects approved by the voters of the school district or by the board of education of a city school district in a city with more than one hundred twenty-five thousand inhabitants, and/or the chancellor in a city school district in a city having a population of one million or more, on or after July first, two thousand, any school district shall compute aid under the provisions of this subdivision using the sum of the high-need supplemental building aid ratio, if any, computed pursuant to clause (c) of this subparagraph and the greater of (i) the building aid ratio computed for use in the current year; or (ii) a building aid ratio equal to the difference of the aid ratio that was used or that would have been used to compute an apportionment pursuant to this subdivision in the nineteen hundred ninety-nine--two thousand school year as such aid ratio is computed by the commissioner based on data on file with the department on or before July first of the third school year following the school year in which aid is first payable, less one-tenth; or (iii) for all such school building projects approved by the voters of the school district or by the board of education of a city school district in a city with more than one hundred twenty-five thousand inhabitants, and/or the chancellor in a city school district in a city having a population of one million or more, on or after July first, two thousand and on or before June thirtieth, two thousand four, for any school district for which the pupil wealth ratio is greater than two and five-tenths in the school year in which such school building project was approved by the voters of the school district or by the board of education of a city school district in a city with more than one hundred twenty-five thousand inhabitants, and/or the chancellor in a city school district in a city having a population of one million or more and for which the alternate pupil wealth ratio is less than eighty-five hundredths in such school year, and for all such school building projects approved by the voters of the school district or by the board of education of a city school district in a city with more than one hundred twenty-five thousand inhabitants, and/or the chancellor in a city school district in a city having a population of one million or more, on or after July first, two thousand five and on or before June thirtieth, two thousand eight, for any school district for which the pupil wealth ratio was greater than two and five-tenths in the two thousand--two thousand one school year and for which the alternate pupil wealth ratio was less than eighty-five hundredths in the two thousand--two thousand one school year, the additional building aid ratio; provided that, school districts who are eligible for aid under paragraph f of subdivision fourteen of this section may compute aid under the provisions of this subdivision using the difference of the highest of the aid ratios so computed for the reorganized district or the highest of the aid ratios so computed for any of the individual school districts which existed prior to the date of the reorganized school district less one-tenth. (c) For aid payable in the school years two thousand five--two thousand six and thereafter for all school building projects approved by the voters of the school district or by the board of education of a city school district in a city with more than one hundred twenty-five thousand inhabitants, and/or the chancellor in city school district in a city having a population of one million or more, on or after July first, two thousand five, high need school districts, as defined pursuant to regulations of the commissioner, may compute aid under the provisions of this subdivision using the high-need supplemental building aid ratio, which shall be the lesser of (A) the product, computed to three decimals without rounding, of the greater of the building aid ratios computed pursuant to subclauses i, ii and iii of clause (b) of this subparagraph multiplied by five percent, or (B) the positive remainder of ninety-eight one-hundredths less the greater of the building aid ratios computed pursuant to subclauses i, ii and iii of clause (b) of this subparagraph.

**Fact:** 3602(6-g): charter school facilities aid, New York City only, six-tenths of approved lease expenses

> 6-g. Charter schools facilities aid. a. The city school district of the city of New York, upon documenting that it has incurred total aggregate expenses of forty million dollars or more pursuant to subparagraph five of paragraph (e) of subdivision three of section twenty-eight hundred fifty-three of this chapter, shall be eligible for an apportionment pursuant to this subdivision for its annual approved expenditures for the lease of space for charter schools incurred in the base year in accordance with paragraph (e) of subdivision three of section twenty-eight hundred fifty-three of this chapter. b. The apportionment shall equal the product of (1) the sum of: for aid payable for expenses incurred pursuant to subparagraph five of paragraph (e) of subdivision three of section twenty-eight hundred fifty-three of this chapter where the charter school prevails on appeal, the annual approved expenses incurred by the city school district pursuant to such subparagraph five multiplied by (2) six-tenths.


### A7. Education Law section 3602, subdivision 7 (transportation aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-10-02
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602(7)(a), (b)(2), (e)
- File: a-edn-3602.txt

**Fact:** 3602(7)(a): lesser of 90 percent or the state share of approved transportation expense; state share not under 6.5 percent; three alternative aid ratios (1.263 x state sharing ratio; 1.01 minus 46 percent of the wealth ratio; the enrollment version, which excludes cities of more than one million)

> 7. Apportionment for pupil transportation. a. In addition to the foregoing apportionment, there shall be apportioned to any school district for pupil transportation, the lesser of ninety per centum or the state share of its approved transportation expense for the base year. The state share shall equal the sum of the transportation sparsity adjustment and the transportation aid ratio, but not less than six and one-half percent. The transportation aid ratio shall equal the greater of (i) the product of one and two hundred sixty-three thousandths multiplied by the state sharing ratio, (ii) an aid ratio computed by subtracting from one and one hundredth the product computed to three decimals without rounding obtained by multiplying the resident weighted average daily attendance wealth ratio by forty-six percent, where such aid ratio shall be expressed as a decimal carried to three places without rounding or (iii) excluding cities with a population of more than one million, an aid ratio computed by subtracting from one and one hundredth the product computed to three decimal places without rounding obtained by multiplying the number computed to three decimals without rounding obtained when the quotient of actual valuation of a school district, as defined in paragraph c of subdivision one of this section, divided by the sum of the resident public school district enrollment, the resident nonpublic school district enrollment and the additional public school enrollment of the school district for the year prior to the base year is divided by the statewide average actual valuation per the sum of such total resident public school district enrollment, nonpublic school district enrollment and additional public school enrollment of all school districts eligible for an apportionment pursuant to this section except central high school districts as computed by the commissioner using the latest single year actual valuation computed under paragraph c of subdivision one of this section, by forty-six percent, where such ratio shall be expressed as a decimal carried to three decimal places without rounding. The computation of such statewide average shall include the actual valuation of all school districts eligible for an apportionment pursuant to this section except central high school districts. The transportation sparsity adjustment shall equal the quotient of: the positive remainder of twenty-one minus the district's public school enrollment for the year prior to the base year per square mile, divided by three hundred seventeen and eighty-eight hundredths. Approved transportation expense shall be the sum of the approved transportation operating expense and the approved transportation capital, debt service and lease expense of the district. Approved transportation expense shall not be aidable pursuant to section nineteen hundred fifty of this chapter.

**Fact:** 3602(7)(b)(2): New York City public service transportation costs paid to the MTA are not approved expense

> (2) Notwithstanding any inconsistent provisions of this article, in computing the apportionment payable to a school district in a city with a population in excess of one million inhabitants pursuant to this subdivision, approved transportation expense for public service transportation shall not include any expenditures to the New York City Metropolitan Transportation Authority for public service transportation nor shall such expense be included in approved operating expense.

**Fact:** 3602(7)(e): capital, debt service and lease expense aided on a five-year assumed amortization (eight years for zero-emission buses)

> Such assumed amortization shall be for a period of five years, and for the two thousand twenty-two--two thousand twenty-three school year and thereafter such assumed amortization for zero-emission school buses as defined in section thirty-six hundred thirty-eight of this article and related costs pursuant to paragraph f of subdivision two of section thirty-six hundred twenty-three-a of this article shall be for a period of eight years, and shall commence twelve months after the school district enters into a purchase contract


### A8. Education Law section 3602, other subdivisions (kindergarten, special services, employment preparation, academic enhancement, transfers, high tax, shared services, charter transitional aid, reorganization)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-10-02
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602(9), (10), (11), (12), (14)(d), (15), (16), (18), (20), (41)
- File: a-edn-3602.txt

**Fact:** 3602(9): full-day kindergarten conversion aid for districts that had half-day or no kindergarten in 1996-97 and the base year

> a. For aid payable in the two thousand seven--two thousand eight school year and thereafter, school districts which provided any half-day kindergarten programs or had no kindergarten programs in the nineteen hundred ninety-six--ninety-seven school year and in the base year, and which have not received an apportionment pursuant to this paragraph in any prior school year, shall be eligible for aid equal to the product of the district's selected foundation aid calculated pursuant to subdivision four of this section multiplied by the positive difference resulting when the full day kindergarten enrollment of children attending programs in the district in the base year is subtracted from such enrollment in the current year.

**Fact:** 3602(10)(a): special services aid goes to cities over 125,000 and non-components of BOCES

> 10. Special services aid for large city school districts and other school districts which were not components of a board of cooperative educational services in the base year. a. The city school districts of those cities having populations in excess of one hundred twenty-five thousand and any other school district which was not a component of a board of cooperative educational services in the base year shall be entitled to an apportionment under the provisions of this section.

**Fact:** 3602(10)(b)(1): career education aid, $4,100 per weighted pupil from 2025-26, grades nine to twelve, aid ratio 1 minus 59 percent of combined wealth ratio, minimum 36 percent

> b. (1) Aid for career education. There shall be apportioned to such city school districts and other school districts which were not components of a board of cooperative educational services in the base year for pupils in selected grades in attendance in career education programs as such programs are defined by the commissioner, subject for the purposes of this paragraph to the approval of the director of the budget, an amount for each such pupil to be computed by multiplying the career education aid ratio by three thousand nine hundred dollars for aid payable in the two thousand twenty-four--two thousand twenty-five school year and prior and four thousand one hundred dollars thereafter. Such aid will be payable for weighted pupils attending career education programs operated by the school district and for weighted pupils for whom such school district contracts with boards of cooperative educational services to attend career education programs operated by a board of cooperative educational services. Weighted pupils for the purposes of this paragraph shall mean the sum of the attendance of students in selected grades in career education sequences in trade, industrial, technical, agricultural or health programs plus the product of sixteen hundredths multiplied by the attendance of students in selected grades in career education sequences in business and marketing as defined by the commissioner in regulations. The career education aid ratio shall be computed by subtracting from one the product obtained by multiplying fifty-nine percent by the combined wealth ratio. This aid ratio shall be expressed as a decimal carried to three places without rounding, but not less than thirty-six percent. For purposes of this subparagraph, "selected grades" shall be grades ten through twelve for aid payable in the two thousand twenty-four--two thousand twenty-five school year and prior, and shall be grades nine through twelve for aid payable in the two thousand twenty-five--two thousand twenty-six school year and thereafter.

**Fact:** 3602(10)(c): computer administration aid, $62.30 per enrolled pupil, ratio 1 minus 51 percent of combined wealth ratio, minimum 30 percent

> c. Computer administration aid for large city school districts and any other school district which was not a component of a board of cooperative educational services in the base year. The city school districts of those cities having populations in excess of one hundred twenty-five thousand inhabitants and any other school district which was not a component of a board of cooperative educational services in the base year shall be eligible for an apportionment in accordance with the provisions of this subdivision. Such districts shall be entitled to an additional apportionment computed by multiplying the lesser of (1) expenses for approved computer services in the base year or (2) the maximum allowable expense equal to the product of sixty-two dollars and thirty cents and the enrollment of pupils attending the public schools of such district in the base year, by the computer expenses aid ratio. The computer expenses aid ratio shall be computed by subtracting from one the product obtained by multiplying fifty-one per centum by the combined wealth ratio. This aid ratio shall be expressed as a decimal carried to three places without rounding, but shall not be less than thirty per centum.

**Fact:** 3602(10)(d): academic improvement aid, $100 plus $1,000 over the lesser of one or the combined wealth ratio

> d. Aid for academic improvement. There shall be apportioned to such city school districts and other school districts which were not components of a board of cooperative educational services in the base year, an amount per pupil for each pupil eligible for aid pursuant to paragraph b of this subdivision to be computed by multiplying the career education aid ratio computed pursuant to such paragraph b of this subdivision by the sum of (1) one hundred dollars plus (2) the quotient of one thousand dollars divided by the lesser of one or the combined wealth ratio. Aid for academic improvement shall be unrestricted general aid available to support any academic programs of the school district.

**Fact:** 3602(11)(c)-(e): employment preparation education aid; ceiling is statewide average expense per pupil divided by 1,000; aid ratio 1 minus 40 percent of pupil wealth ratio, minimum 40 percent

> c. Employment preparation education aid ceiling. The employment preparation education aid ceiling for the purposes of this subdivision shall be the statewide average expense per pupil, as computed pursuant to subdivision five of this section for aid payable in the current year, divided by one thousand. Such result shall be computed to two decimals without rounding. d. Employment preparation education aid ratio. The employment preparation education aid ratio for the purposes of this subdivision shall be determined by subtracting from one the product of the pupil wealth ratio and forty per centum. The aid ratio shall be expressed as a decimal to three places without rounding but shall not be less than forty per centum. In the case of a BOCES, such aid ratio shall be determined by computing a pupil wealth ratio for the BOCES using the aggregate actual valuation and total wealth pupil units for all component districts of such BOCES, but shall not be less than the greater of forty per centum or the product of eighty-five per centum and the highest such aid ratio determined for a component school district of such BOCES. e. Employment preparation education apportionment. In addition to any other aid payable under this section, the apportionment pursuant to this subdivision shall be the product obtained when the employment preparation education hours are multiplied by the aid per contact hour which shall equal the product of the employment preparation program aid ceiling and the employment preparation education aid ratio computed to two decimals, rounded, as calculated based on data on file with the commissioner on May fifteenth of the base year.

**Fact:** 3602(12)(i): academic enhancement aid fixed at the "ACADEMIC ENHANCEMENT" amounts of the 2020-21 listing through 2026-27

> i. For the two thousand twenty-one--two thousand twenty-two school year through the two thousand twenty-six--two thousand twenty-seven school year, each school district shall be entitled to an apportionment equal to the amount set forth for such school district as "ACADEMIC ENHANCEMENT" under the heading "2020-21 ESTIMATED AIDS" in the school aid computer listing produced by the commissioner in support of the budget for the two thousand twenty--two thousand twenty-one school year and entitled "SA202-1", and such apportionment shall be deemed to satisfy the state obligation to provide an apportionment pursuant to subdivision eight of section thirty-six hundred forty-one of this article.

**Fact:** 3602(14)(d)(7): reorganization incentive operating aid, 40 percent for five years then reduced four points a year, total capped at 95 percent of approved operating expense

> (7) such reorganized district shall be entitled to an apportionment equal to an additional percent of the apportionment computed in accordance with the provisions of paragraph d-1 of this subdivision; but in no case shall the sum of such apportionment under this paragraph plus the total operating aid base as defined in this subdivision be more than a total of ninety-five per centum of the year prior to the base year approved operating expense; for a period of five years beginning with the first school year of operation as a reorganized district such additional percent shall be forty percent; and thereafter such additional forty percent apportionment to such district shall be reduced by four percentage points each year

**Fact:** 3602(15)(b)-(e): urban-suburban transfer aid, per excess transfer pupil

> c. In addition to any other aid computed under this section, such school district shall be eligible to receive, for each excess transfer pupil, an amount equal to the selected foundation aid for such district computed pursuant to subdivision four of this section. d. For the purposes of computing transportation aid pursuant to subdivision seven of this section, the approved cost of the transportation of pupils in a voluntary interdistrict transfer program approved by the commissioner shall be used in computing approved transportation expense. e. In addition to any other aid computed under this section, such school district shall be eligible to receive an amount equal to the per pupil aid differential multiplied by the transfer pupil count.

**Fact:** 3602(16): high tax aid, 2013-14 through 2026-27, greater of the 2008-09 amount or the 2013-14 amount

> Each school district shall be eligible to receive a high tax aid apportionment in the two thousand thirteen--two thousand fourteen through two thousand twenty-six--two thousand twenty-seven school year equal to the greater of (1) the amount set forth for such school district as "HIGH TAX AID" under the heading "2008-09 BASE YEAR AIDS" in the school aid computer listing produced by the commissioner in support of the budget for the two thousand nine--two thousand ten school year and entitled "SA0910" or (2) the amount set forth for such school district as "HIGH TAX AID" under the heading "2013-14 ESTIMATED AIDS" in the school aid computer listing produced by the commissioner in support of the executive budget for the 2013-14 fiscal year and entitled "BT131-4".

**Fact:** 3602(16)(a): high tax aid eligibility tests (tier 1: income wealth index under 2.5, above average expense, tax effort above 3.2 percent; tier 2: tax effort above 5 percent; tier 3)

> (4) "Tier 1 eligible school district" shall mean any school district in which (i) the income wealth index, as computed pursuant to paragraph d of subdivision three of this section, is less than two and one-half, and (ii) the expense per pupil, as computed pursuant to paragraph f of subdivision one of this section, is greater than the statewide average expense per pupil as computed pursuant to subdivision five of this section, and (iii) the tax effort ratio is greater than three and two-tenths percent (0.032). For the two thousand eight--two thousand nine school year, for the purpose of computing aid pursuant to this subdivision, the statewide average expense per pupil shall be ten thousand six hundred fifty dollars. (5) "Tier 2 eligible school district" shall mean any school district in which the tax effort ratio is greater than five percent. (6) "Tier 3 eligible school district" shall mean any school district in which (i) the quotient of (a) the actual valuation of the school district divided by its total wealth pupil units computed pursuant to subparagraph one of paragraph a of subdivision three of this section, divided by (b) the adjusted gross income of a school district divided by its total wealth pupil units computed pursuant to subparagraph one of paragraph b of subdivision three of this section, is greater than four and sixty-two hundredths (4.62), (ii) the combined wealth ratio computed pursuant to subparagraph one of paragraph c of subdivision three of this section is less than six, and (iii) the regional cost index determined pursuant to subparagraph two of paragraph a of subdivision four of this section is greater than one and three-tenths (1.3).

**Fact:** 3602(16)(b)-(d): original tier 1, 2 and 3 high tax aid formulas ($450 times state sharing ratio; 0.181 factor; $52)

> b. Tier 1 high tax aid apportionment. For any tier 1 eligible school district, the tier 1 high tax aid apportionment shall be the greater of (1) the product of the public school district enrollment of the district in the base year, as computed pursuant to subparagraph two of paragraph n of subdivision one of this section, multiplied by the product of four hundred fifty dollars multiplied by the state sharing ratio, or (2) one hundred thousand dollars. c. Tier 2 high tax aid apportionment. For any tier 2 eligible school district, the tier 2 high tax aid apportionment shall be the product of (i) the public school district enrollment of the district in the base year, as computed pursuant to subparagraph two of paragraph n of subdivision one of this section, multiplied by (ii) one hundred eighty-one thousandths (0.181) multiplied by (iii) the positive difference, if any, of the expense per pupil, as computed pursuant to paragraph f of subdivision one of this section, less ten thousand six hundred sixty dollars, multiplied by (iv) an aid ratio computed by subtracting from one the product obtained by multiplying the alternate pupil wealth ratio computed pursuant to subparagraph one of paragraph b of subdivision three of this section by sixty percent, provided, however, that such aid ratio shall not be less than zero nor greater than one, multiplied by (v) the regional cost index. d. Tier 3 high tax aid apportionment. For any tier 3 eligible school district, the tier 3 high tax aid apportionment shall be the product of (i) the public school district enrollment of the district in the base year, as computed pursuant to subparagraph two of paragraph n of subdivision one of this section, multiplied by (ii) fifty-two dollars, multiplied by (iii) the regional cost index.

**Fact:** 3602(18): allocable growth amount apportionment, statutory growth benchmark tied to personal income

> 18. Allocable growth amount apportionment. Such amount shall be apportioned for a school year pursuant to a chapter of the laws of New York enacted for the state fiscal year in which such school year commences, and shall be allocated to purposes including but not limited to competitive grant awards made pursuant to subdivisions five and six of section thirty-six hundred forty-one of this article, the foundation aid phase-in amount or other foundation aid increase allocated pursuant to subdivision four of this section and the gap elimination adjustment restoration amount apportioned pursuant to subdivision seventeen of this section. In the event that a chapter of the laws of New York enacted for the state fiscal year in which such school year commences is not enacted, the allocations in support of subdivisions five and six of section thirty-six hundred forty-one of this article shall equal the allocations in support of such awards in the base year, and the apportionments pursuant to subdivisions four and seventeen of this section for the current year shall equal the apportionments for such subdivisions four and seventeen for the base year.

**Fact:** 3602(20): shared services aid for non-components of BOCES, capped at $25,000,000

> 20. Shared services aid for school districts which are not components of a board of cooperative educational services supervisory district, including large city school districts. Commencing with aid payable in the nineteen hundred ninety-eight--ninety-nine school year, school districts which are not components of a board of cooperative educational services supervisory district, including city school districts of those cities having populations in excess of one hundred twenty-five thousand inhabitants that participate in, or provide, shared services for the purpose of instructional support service as authorized by subdivision eight-c of section nineteen hundred fifty of this chapter shall be eligible for an additional apportionment in accordance with the provisions of this paragraph. Within the amount appropriated for such purpose, such districts shall be entitled to an additional apportionment for their expenses incurred in the base year from their participation in or provision of such shared services, in an amount equal to the amount that would be payable for such expenses if the services were aidable shared services under subdivision five of section nineteen hundred fifty of this chapter; provided that in computing such aid for such city school districts the tax rate shall be determined in the manner prescribed in subparagraph seven of paragraph a of subdivision thirty-one-a of this section. Such apportionment shall be paid in accordance with section thirty-six hundred nine-a of this chapter. In the event the appropriation for purposes of this subdivision in any year is insufficient to pay all claims received pursuant to this subdivision, the commissioner shall determine the percentage of the total claims submitted that is represented by each district's claim on file with the commissioner at the time of creation of each data file or fiscal report required by subdivision twenty-one of section three hundred five of this chapter and shall pay such claims based on such prorated basis among all districts filing such claims until the appropriation is exhausted, provided that such prorated apportionment computed and payable as of September one of the school year immediately following the school year for which such aid is claimed shall be deemed final and not subject to change. For aid payable in the nineteen hundred ninety-eight--ninety-nine school year, the aid payable pursuant to this subdivision shall not exceed three million, five hundred thousand dollars ($3,500,000); for the nineteen hundred ninety-nine--two thousand school year the aid payable pursuant to this subdivision shall not exceed ten million dollars ($10,000,000); for the two thousand--two thousand one school year the aid payable pursuant to this subdivision shall not exceed fifteen million dollars ($15,000,000); and for the two thousand one--two thousand two school year and thereafter the aid payable pursuant to this subdivision shall not exceed twenty-five million dollars ($25,000,000).

**Fact:** 3602(41) opening: transitional aid for charter school payments, New York City excluded; tier 1 (80 percent of basic tuition x one-year increase, two-percent threshold)

> 41. Transitional aid for charter school payments. In addition to any other apportionment under this section, for the two thousand seven--two thousand eight school year and thereafter, a school district other than a city school district in a city having a population of one million or more shall be eligible for an apportionment in an amount equal to the greater of the sum of paragraphs (a), (b), and (c), or paragraph (e) of this subdivision. (a) the product of (i) the product of eighty percent multiplied by the charter school basic tuition computed for such school district for the base year pursuant to section twenty-eight hundred fifty-six of this chapter, multiplied by (ii) the positive difference, if any, of the number of resident pupils enrolled in the charter school in the base year less the number of resident pupils enrolled in a charter school in the year prior to the base year, provided, however, that a school district shall be eligible for an apportionment pursuant to this paragraph only if the number of its resident pupils enrolled in charter schools in the base year exceeds two percent of the total resident public school district enrollment of such school district in the base year or the total general fund payments made by such district to charter schools in the base year for resident pupils enrolled in charter schools exceeds two percent of total general fund expenditures of such district in the base year, plus

**Fact:** 3602(41)(b)-(c): tiers 2 and 3 at 60 percent and 40 percent of basic tuition

> (b) the product of (i) the product of sixty percent multiplied by the charter school basic tuition computed for such school district for the base year pursuant to section twenty-eight hundred fifty-six of this chapter, multiplied by (ii) the positive difference, if any, of the number of resident pupils enrolled in the charter school in the year prior to the base year less the number of resident pupils enrolled in a charter school in the year two years prior to the base year, provided, however, that a school district shall be eligible for an apportionment pursuant to this paragraph only if the number of its resident pupils enrolled in charter schools in the year prior to the base year exceeds two percent of the total resident public school district enrollment of such school district in the year prior to the base year or the total general fund payments made by such district to charter schools in the year prior to the base year for resident pupils enrolled in charter schools exceeds two percent of the total general fund expenditures of such district in the year prior to the base year, plus (c) the product of (i) the product of forty percent multiplied by the charter school basic tuition

**Fact:** 3602(41)(e): tier 4, pupils above 20 percent of resident enrollment times 0.8 times basic tuition; not for cities of 125,000 or more (2020 census)

> (e) For school districts other than city school districts of cities having populations of one hundred twenty-five thousand or more as of the two thousand twenty decennial census, the product of eligible pupils multiplied by eight-tenths (0.8) and further multiplied by charter school basic tuition for the base year as defined pursuant to section twenty-eight hundred fifty-six of this chapter. For purposes of this paragraph, eligible pupils shall be equal to the positive difference, if any, of the number of resident pupils enrolled in a charter school in the base year less the product of two-tenths (0.2) multiplied by total resident public school district enrollment in the base year.


### A9. Education Law section 3602-e, subdivision 10 (universal prekindergarten apportionment)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 73
- Date: Most recent revision shown: 2026-07-03
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602-E
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 3602-e(10)(a)-(b), (16)
- File: a-edn-3602-E.txt
- Note: Subdivisions 9, 10, 11, 18, 19 and 20 were repealed and replaced by the 2026 act (see A17). The older grant-based amounts no longer appear in this text.

**Fact:** 3602-e(10): apportionment is the sum of the four-year-old and three-year-old apportionments from 2026-27

> 10. Universal prekindergarten apportionment. School districts shall receive a universal prekindergarten apportionment, in the two thousand twenty-six--two thousand twenty-seven school year and thereafter, equal to the sum of the four-year-old apportionment and the three-year-old apportionment.

**Fact:** 3602-e(10)(a)(1): aid per four-year-old pupil is the greatest of selected foundation aid, $10,000, or the district 2025-26 per-pupil maximum

> (1) "Aid per four-year-old prekindergarten pupil" shall equal the greater of (A) the school district's selected foundation aid for the current year projection as of the final electronic data file prepared by the commissioner pursuant to paragraph b of subdivision twenty-one of section three hundred five of this chapter prior to July first of the current year, calculated pursuant to subdivision four of section thirty-six hundred two of this part, (B) ten thousand dollars, or (C) the amount set forth for such school district as "2025-26 4YO MAX UPK AID" on the school aid computer listing produced by the commissioner in support of the executive budget for the two thousand twenty-six--two thousand twenty-seven fiscal year and entitled "BT262-7" divided by the amount set forth as "2025-26 4YO MAX FTE" on such listing.

**Fact:** 3602-e(10)(a)(2): half-day four-year-olds count at five-tenths through 2027-28

> (2) "Four-year-old prekindergarten pupils served" shall mean the sum of (i) the unduplicated count of all eligible four-year-old children registered to receive educational services in a full-day program, as registered on the date prior to November first that is specified by the commissioner as the enrollment reporting date for the school district, as reported to the commissioner plus (ii) for the two thousand twenty-six--two thousand twenty-seven school year through the two thousand twenty-seven--two thousand twenty-eight school year, the product of five tenths multiplied by the unduplicated count of eligible four-year-old children registered to receive educational services in a half-day program, as registered on such date and reported to the commissioner.

**Fact:** 3602-e(10)(b): three-year-old apportionment, maintenance-of-effort percentage

> b. The three-year-old apportionment shall equal the lesser of (i) the product of the three-year-old maximum apportionment and the three-year-old maintenance of effort percentage or (ii) total actual grant expenditures incurred by the school district as approved by the commissioner. (1) "Three-year-old maximum apportionment" shall equal the greater of the three-year-old maximum apportionment from the base year or the amount set forth for such school district as "2025-26 3YO MAX UPK AID" on the school aid computer listing produced by the commissioner in support of the executive budget for the two thousand twenty-six--two thousand twenty-seven fiscal year and entitled "BT262-7." (2) "Three-year-old maintenance of effort percentage" shall equal the quotient of three-year-old students served divided by the maximum eligible three-year-old students, but shall not exceed one hundred percent.


### A10. Education Law section 1950, subdivision 5 (BOCES aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 40
- Date: Most recent revision shown: 2026-11-27
- URL: https://www.nysenate.gov/legislation/laws/EDN/1950
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 1950(5)(a)-(b)
- File: a-edn-1950.txt

**Fact:** 1950(5)(a): BOCES aid is approved cost of services times the sharing ratio (greater of the eight-mill ratio or the district aid ratio, 36 to 90 percent)

> 5. a. Upon application by a board of cooperative educational services, there shall be apportioned and paid from state funds to each board of cooperative educational services an amount which shall be the product of the approved cost of services actually incurred during the base year multiplied by the sharing ratio for cooperative educational services aid which shall equal the greater of: (i) an amount equal to one minus the quotient expressed as a decimal to three places without rounding of eight mills divided by the tax rate of the local district computed upon the actual valuation of taxable property, as determined pursuant to subdivision one of section thirty-six hundred two of this chapter and notwithstanding section three thousand six hundred three, expressed in mills to the nearest tenth as determined by the commissioner, provided, however, that where services are provided to a school district which is included within a central high school district or to a central high school district, such amount shall equal one minus the quotient expressed as a decimal to three places without rounding of three mills divided by the tax rates, expressed in mills to the nearest tenth, of such districts, as determined by the commissioner or (ii) the aid ratio of each school district for the current year, which shall be such component school district's board of cooperative educational services aid ratio and which shall be not less than thirty-six percent converted to decimals and shall be not more than ninety percent converted to decimals.

**Fact:** 1950(5)(b): salary ceiling per BOCES employee: $30,000 through 2025-26, $40,000 in 2026-27, $50,000 in 2027-28, $60,000 from 2028-29

> except that that part of the salary paid any teacher, supervisor or other employee of the board of cooperative educational services which is, (i) for aid payable in the two thousand twenty-five--two thousand twenty-six school year and prior school years in excess of thirty thousand dollars, (ii) for aid payable in the two thousand twenty-six--two thousand twenty-seven school year in excess of forty thousand dollars, (iii) for aid payable in the two thousand twenty-seven--two thousand twenty-eight school year in excess of fifty thousand dollars, and (iv) for aid payable in the two thousand twenty-eight--two thousand twenty-nine school year and thereafter, in excess of sixty thousand dollars, shall not be such an approved expense,


### A11. Education Law section 4405, subdivision 3 (excess cost aid for students in state schools and approved private placements)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 89
- Date: Most recent revision shown: 2024-11-29
- URL: https://www.nysenate.gov/legislation/laws/EDN/4405
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 4405(3)(a)-(b), (d)
- File: a-edn-4405.txt
- Note: Paragraph (a) refers to "the excess cost aid ratio defined in subdivision seven of this section". The saved page ends at subdivision 6 and prints no subdivision 7, so the private excess cost aid ratio is not quoted from the statute here; the ratio comes from the handbook (A18) and the Assembly run (A20). See "Not found / conflicts".

**Fact:** 4405(3)(a): aid equals excess cost times the excess cost aid ratio

> a. In addition to any other apportionments under the provisions of this chapter, there shall be apportioned to each applicable school district for each child with a disability in attendance in a state school under the provisions of paragraph d of subdivision two of section forty-four hundred one of this article or an approved program under the provisions of paragraphs e, f, g, h, i and l of such subdivision two, the product of such attendance, computed in accordance with regulations of the commissioner, and the excess cost aid: an amount computed by multiplying the excess cost, as defined in subdivision six of section forty-four hundred one of this article by the excess cost aid ratio defined in subdivision seven of this section.

**Fact:** 4405(3)(b): taper aid ratio, one minus the combined wealth ratio divided by 0.75

> The taper aid ratio shall equal the quotient, computed to three decimals without rounding, resulting when the positive remainder of one minus the combined wealth ratio, as defined in subdivision three of section thirty-six hundred two of this chapter is divided by seventy-five one-hundredths. Such aid ratio shall not be less than zero nor more than one.

**Fact:** 4405(2): transportation of children with disabilities is aided under subdivision 7 of section 3602

> 2. Transportation expense. The transportation expense of each child with a disability shall be aidable in accordance with subdivision seven of section thirty-six hundred two of this chapter


### A12. Education Law section 701 (textbook aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 15
- Date: Most recent revision shown: 2014-09-22
- URL: https://www.nysenate.gov/legislation/laws/EDN/701
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 701(6)
- File: a-edn-701.txt

**Fact:** 701(6): aid equals base-year textbook cost, capped at the textbook factor ($43.25 from 2007-08) plus a lottery grant per K-12 pupil

> 6. The commissioner, in addition to the annual apportionment of public monies pursuant to other articles of this chapter, shall apportion to each school district an amount equal to the cost of the textbooks purchased and loaned by the district pursuant to this section in the base year, but in no case shall the aid apportioned to the district exceed the product of the textbook factor plus a minimum lottery grant, determined pursuant to subdivision four of section ninety-two-c of the state finance law, and the sum of the enrollments in grades kindergarten through twelve in the base year calculated pursuant to subparagraphs four, five, and six of paragraph n of subdivision one of section thirty-six hundred two of this chapter. Aid payable pursuant to this section shall be deemed final and not subject to change after April thirtieth of the school year for which payment was due. For aid payable in the two thousand seven--two thousand eight school year and thereafter, the textbook factor shall equal forty-three dollars and twenty-five cents.


### A13. Education Law section 711 (library materials aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 15-A
- Date: Most recent revision shown: 2023-10-27
- URL: https://www.nysenate.gov/legislation/laws/EDN/711
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 711(3)-(4)
- File: a-edn-711.txt

**Fact:** 711(3)-(4): library materials factor $6.25 from 2007-08; aid equals base-year cost capped at factor times enrollment

> For aid payable in the two thousand seven--two thousand eight school year and thereafter, the library materials factor shall be six dollars and twenty-five cents.

**Fact:** 711(4): aid is the base-year cost, capped at the factor times enrollment

> 4. Commencing July first, nineteen hundred ninety eight, the commissioner, in addition to the annual apportionment of public monies pursuant to other articles of this chapter, shall apportion to each school district an amount equal to the cost of the school library materials purchased by the district pursuant to this section in the base year, but in no case shall the aid apportioned to the district exceed the product of the library materials factor and the sum of public school district enrollment, nonpublic school enrollment, and additional public enrollment as defined in subparagraphs two, three, and six of paragraph n of subdivision one of section thirty-six hundred two of this chapter. Aid payable pursuant to this section shall be deemed final and not subject to change after April thirtieth of the school year for which payment was due.


### A14. Education Law section 751 (computer software aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 16
- Date: Most recent revision shown: 2014-09-22
- URL: https://www.nysenate.gov/legislation/laws/EDN/751
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 751(4)
- File: a-edn-751.txt

**Fact:** 751(4): aid is base-year software cost capped at the software factor ($14.98 from 2002-03) times enrollment

> The commissioner, in addition to the annual apportionment of public monies pursuant to other articles of this chapter, shall apportion to each school district an amount equal to the cost of the software programs purchased by the district pursuant to this section in the base year, but in no case shall the aid apportioned to the district exceed the product of the software factor and the sum of public school district enrollment, nonpublic school enrollment, and additional public enrollment as defined in subparagraphs two, three, and six of paragraph n of subdivision one of section thirty-six hundred two of this chapter. For aid payable in the nineteen hundred ninety-seven--ninety-eight and nineteen hundred ninety-eight--ninety-nine school years, the software factor shall equal four dollars and fifty-eight cents. For aid payable in the nineteen hundred ninety-nine--two thousand school year, the software factor shall equal seven dollars and fifty-five cents. For aid payable in the two thousand--two thousand one school year, the software factor shall equal fourteen dollars and ninety-eight cents.


### A15. Education Law section 753 (instructional computer hardware and technology aid)

- Type: statute
- Issuer: New York State Senate (nysenate.gov), Consolidated Laws, Education Law, Article 16
- Date: Most recent revision shown in the saved page
- URL: https://www.nysenate.gov/legislation/laws/EDN/753
- Accessed: 2026-12-20
- Pinpoint: Educ. Law 753
- File: a-edn-753.txt

**Fact:** 753: aid is the lesser of base-year expense or the technology factor ($24.20) times enrollment times the building aid ratio

> The apportionment shall equal the lesser of such approved expense in the base year or, the product of (i) the technology factor, (ii) the sum of the public school district enrollment and the nonpublic school enrollment in the base year as defined in subparagraphs two and three of paragraph n of subdivision one of section thirty-six hundred two of this chapter, and (iii) the building aid ratio, as defined in subdivision four of section thirty-six hundred two of this chapter. For aid payable in the two thousand seven--two thousand eight school year and thereafter, the technology factor shall be twenty-four dollars and twenty cents.


### A16. S.3006-C / A.3006-C (2025), Education, Labor and Family Assistance Article VII bill: Chapter 56 of the Laws of 2025, Part A

- Type: public act (enrolled bill text)
- Issuer: New York State Legislature, bill page at nysenate.gov
- Date: Signed May 9, 2025 as chapter 56 (bill page action line); amendments effective July 1, 2025 per section 28 of Part A
- URL: https://www.nysenate.gov/legislation/bills/2025/S3006/amendment/C
- Accessed: 2026-12-20
- Pinpoint: Part A, sections 2 to 10-e and 13, 14, 28 (the 3602 amendments)
- File: a-bill-s3006c-2025-elfa.txt
- Note: The saved text is the nysenate.gov bill page. New matter is printed in capitals and struck matter in [brackets]; line breaks inside words print as "- ". The section numbers below are the bill section numbers inside Part A.

**Fact:** Bill page: signing date and chapter number

> May 09, 2025 | signed chap.56

**Fact:** Part A section 2 and 3: poverty count now uses the economically disadvantaged student count and the SAIPE count at 65 percent each (replaces the free and reduced price lunch and 2000 census counts)

> § 2. Paragraph p of subdivision 1 of section 3602 of the education law is REPEALED. § 3. The opening paragraph and subparagraphs (i) and (ii) of paragraph q of subdivision 1 of section 3602 of the education law, as amended by section 16 of part YYY of chapter 59 of the laws of 2017, are amended to read as follows: "Poverty count" shall mean the sum of the product of the [lunch] ECONOMICALLY DISADVANTAGED STUDENT count multiplied by sixty-five percent, plus the product of the [census] SAIPE count multiplied by sixty-five percent, where: (i) ["Lunch] "ECONOMICALLY DISADVANTAGED STUDENT count" shall mean the product of the public school enrollment of the school district on the date enrollment was counted in accordance with this subdivision for the base year multiplied by the three-year average [free and reduced price lunch percent] ECONOMICALLY DISADVANTAGED RATE; and (ii) ["Census] "SAIPE count" shall mean the product of the public school enrollment of the school district on the date enrollment was counted in accordance with this subdivision for the base year multiplied by the [census 2000 poverty] THREE-YEAR AVERAGE SMALL AREA INCOME AND POVERTY ESTIMATE rate.

**Fact:** Part A section 4-a: ELL weight 0.53 for 2025-26

> § 4-a. Paragraph s of subdivision 1 of section 3602 of the education law, as amended by section 8 of part A of chapter 56 of the laws of 2022, is amended to read as follows: s. "Extraordinary needs count" shall mean the sum of the product of the English language learner count multiplied by [fifty percent] THE ELL WEIGHT, plus, the poverty count and the sparsity count, PROVIDED THAT THE 'ELL WEIGHT' SHALL BE FIVE TENTHS (0.50) FOR THE TWO THOUSAND TWEN- TY-FOUR--TWO THOUSAND TWENTY-FIVE SCHOOL YEAR AND PRIOR, AND SHALL BE EQUAL TO FIFTY-THREE HUNDREDTHS (0.53) IN THE TWO THOUSAND TWENTY-FIVE- -TWO THOUSAND TWENTY-SIX SCHOOL YEAR AND THEREAFTER.

**Fact:** Part A sections 8 and 9: tier two state sharing ratio uses 0.616 for foundation aid; maximum state sharing ratio 0.93 from 2025-26

> § 8. Subparagraph 2 of paragraph g of subdivision 3 of section 3602 of the education law, as amended by section 13 of part B of chapter 57 of the laws of 2008, is amended to read as follows: (2) a value computed by subtracting from one the product obtained by multiplying the combined wealth ratio by sixty-four hundredths, PROVIDED HOWEVER, THAT FOR THE PURPOSE OF COMPUTING THE STATE SHARING RATIO FOR TOTAL FOUNDATION AID, THE TIER TWO VALUE SHALL BE COMPUTED BY SUBTRACT- ING FROM ONE THE PRODUCT OBTAINED WHEN MULTIPLYING THE COMBINED WEALTH RATIO BY SIX HUNDRED TWENTY-EIGHT THOUSANDTHS (0.628) AND SUCH VALUES SHALL BE COMPUTED USING THE COMBINED WEALTH RATIO FOR TOTAL FOUNDATION AID IN PLACE OF THE COMBINED WEALTH RATIO; or § 9. The closing paragraph of paragraph g of subdivision 3 of section 3602 of the education law, as amended by section 8 of part A of chapter 56 of the laws of 2024, is amended to read as follows: S. 3006 8 A. 3006 Such result shall be expressed as a decimal carried to three places without rounding, but shall not be greater than ninety hundredths nor less than zero, provided, however, that for the purpose of computing the state sharing ratio for total foundation aid in the two thousand twen- ty-four--two thousand twenty-five school year[ and thereafter], such result shall not be greater than ninety-one hundredths (0.91), AND THAT FOR THE PURPOSE OF COMPUTING THE STATE SHARING RATIO FOR TOTAL FOUNDA- TION AID IN THE TWO THOUSAND TWENTY-FIVE--TWO THOUSAND TWENTY-SIX SCHOOL YEAR AND THEREAFTER, SUCH RESULT SHALL NOT BE GREATER THAN NINETY-THREE HUNDREDTHS (0.93).

**Fact:** Part A section 10: new paragraph f, 2025-26 foundation aid payable is the greater of total foundation aid or 1.02 times the foundation aid base

> § 10. Subdivision 4 of section 3602 of the education law is amended by adding a new paragraph f to read as follows: F. FOUNDATION AID PAYABLE IN THE TWO THOUSAND TWENTY-FIVE--TWO THOU- SAND TWENTY-SIX SCHOOL YEAR. NOTWITHSTANDING ANY PROVISION OF LAW TO THE CONTRARY, FOUNDATION AID PAYABLE IN THE TWO THOUSAND TWENTY-FIVE--TWO THOUSAND TWENTY-SIX SCHOOL YEAR SHALL EQUAL THE GREATER OF TOTAL FOUNDA- TION AID OR THE PRODUCT OF ONE AND TWO HUNDREDTHS (1.02) MULTIPLIED BY THE FOUNDATION AID BASE.

**Fact:** Part A section 10-a: regional cost index amended (Westchester 1.351 from 2025-26)

> PROVIDED THAT IN THE TWO THOUSAND TWENTY-FIVE--TWO THOUSAND TWENTY- SIX SCHOOL YEAR AND THEREAFTER, THE REGIONAL COST INDEX FOR WESTCHESTER COUNTY SHALL BE 1.351.

**Fact:** Part A section 10-b: BOCES salary ceiling $40,000 for 2026-27 aid, $50,000 for 2027-28, $60,000 after

> § 10-b. Paragraph b of subdivision 5 of section 1950 of the education law, as amended by chapter 130 of the laws of 2022, is amended to read as follows: b. The cost of services herein referred to shall be the amount allo- cated to each component school district by the board of cooperative educational services to defray expenses of such board, including approved expenses from the testing of potable water systems of occupied school buildings under the board's jurisdiction as required pursuant to section eleven hundred ten of the public health law provided that such expenses for testing of potable water systems are not reimbursable from another state or federal source, except that that part of the salary paid any teacher, supervisor or other employee of the board of cooper- ative educational services which is, (I) FOR AID PAYABLE IN THE TWO THOUSAND TWENTY-FIVE--TWO THOUSAND TWENTY-SIX SCHOOL YEAR AND PRIOR SCHOOL YEARS in excess of thirty thousand dollars, (II) FOR AID PAYABLE IN THE TWO THOUSAND TWENTY-SIX--TWO THOUSAND TWENTY-SEVEN SCHOOL YEAR IN EXCESS OF FORTY THOUSAND DOLLARS, (III) FOR AID PAYABLE IN THE TWO THOU- SAND TWENTY-SEVEN--TWO THOUSAND TWENTY-EIGHT SCHOOL YEAR IN EXCESS OF FIFTY THOUSAND DOLLARS, AND (IV) FOR AID PAYABLE IN THE TWO THOUSAND TWENTY-EIGHT--TWO THOUSAND TWENTY-NINE SCHOOL YEAR AND THEREAFTER, IN EXCESS OF SIXTY THOUSAND DOLLARS, shall not be such an approved expense,

**Fact:** Part A section 10-d: charter school transitional aid, new paragraph (e) (tier 4)

> § 10-d. The opening paragraph of subdivision 41 of section 3602 of the education law, as amended by section 20 of part B of chapter 57 of the laws of 2008, is amended and a new paragraph (e) is added to read as follows:

**Fact:** Part A section 28: sections 1 to 10-e, 12 to 15, 17, 21 and 25 take effect July 1, 2025

> § 28. This act shall take effect immediately, and shall be deemed to have been in full force and effect on and after April 1, 2025, provided, however, that: 1. Sections one, two, three, four, five, six, seven, eight, nine, ten, twelve, thirteen, fourteen, fifteen, seventeen, twenty-one and twenty- five of this act shall take effect July 1, 2025;


### A17. S.9006-C / A.10006-C (2026), Education, Labor and Family Assistance Article VII bill: Chapter 56 of the Laws of 2026, Part A

- Type: public act (enrolled bill text)
- Issuer: New York State Legislature, bill page at nysenate.gov
- Date: Signed May 28, 2026 as chapter 56 (bill page action line); Part A amendments to section 3602 effective July 1, 2026
- URL: https://www.nysenate.gov/legislation/bills/2025/S9006/amendment/C
- Accessed: 2026-12-20
- Pinpoint: Part A, sections 2, 2-a, 2-b, 4, 5, 6, 7, 8, 27
- File: a-bill-s9006c-2026-elfa.txt
- Note: Same format notes as A16. The 2026 act is bill S.9006-C in the 2025-26 legislative session.

**Fact:** Bill page: signing date and chapter number

> May 28, 2026 | signed chap.56

**Fact:** Part A section 2: new paragraph g, 2026-27 foundation aid payable is the greater of total foundation aid or 1.02 times the foundation aid base

> § 2. Subdivision 4 of section 3602 of the education law is amended by adding a new paragraph g to read as follows: G. FOUNDATION AID PAYABLE IN THE TWO THOUSAND TWENTY-SIX--TWO THOUSAND TWENTY-SEVEN SCHOOL YEAR. NOTWITHSTANDING ANY PROVISION OF LAW TO THE CONTRARY, FOUNDATION AID PAYABLE IN THE TWO THOUSAND TWENTY-SIX--TWO THOUSAND TWENTY-SEVEN SCHOOL YEAR SHALL EQUAL THE GREATER OF TOTAL FOUN- DATION AID OR THE PRODUCT OF ONE AND ONE HUNDREDTH (1.01) MULTIPLIED BY THE FOUNDATION AID BASE.

**Fact:** Part A section 2-a: new paragraph kk, homeless and foster count

> § 2-a. Subdivision 1 of section 3602 of the education law is amended by adding a new paragraph kk to read as follows: KK. "HOMELESS AND FOSTER COUNT" SHALL MEAN THE SUM OF (I) THE PRODUCT OF TWELVE HUNDREDTHS (0.12) MULTIPLIED BY THE THREE-YEAR AVERAGE OF STUDENTS EXPERIENCING HOMELESSNESS PLUS (II) THE PRODUCT OF TWELVE HUNDREDTHS (0.12) MULTIPLIED BY THE THREE-YEAR AVERAGE OF FOSTER STUDENTS, WHERE:

**Fact:** Part A section 2-b: extraordinary needs count adds the homeless and foster count; ELL weight 0.6 for 2026-27

> § 2-b. Paragraph s of subdivision 1 of section 3602 of the education law, as amended by section 4-a of part A of chapter 56 of the laws of 2025, is amended to read as follows: s. "Extraordinary needs count" shall mean the sum of (I) the product of the English language learner count multiplied by the ELL weight, [plus,] (II) the poverty count [and], (III) THE HOMELESS AND FOSTER COUNT, PLUS (IV) the sparsity count, provided that the 'ELL weight' shall be five tenths (0.50) for the two thousand twenty-four--two thou- sand twenty-five school year and prior, [and shall be equal to] fifty- three hundredths (0.53) in the two thousand twenty-five--two thousand twenty-six school year, AND SIX TENTHS (0.6) IN THE TWO THOUSAND TWEN- TY-SIX--TWO THOUSAND TWENTY-SEVEN SCHOOL YEAR and thereafter.

**Fact:** Part A section 5: universal prekindergarten apportionment replaced (repeals subdivisions 9, 10, 11, 18, 19, 20 of section 3602-e and adds new 10, 11, 18)

> § 5. Subdivisions 9, 10, 11, 18, 19, and 20 of section 3602-e of the education law are REPEALED and two new subdivisions 10 and 11 are added to read as follows: 10. UNIVERSAL PREKINDERGARTEN APPORTIONMENT. SCHOOL DISTRICTS SHALL RECEIVE A UNIVERSAL PREKINDERGARTEN APPORTIONMENT, IN THE TWO THOUSAND TWENTY-SIX--TWO THOUSAND TWENTY-SEVEN SCHOOL YEAR AND THEREAFTER, EQUAL TO THE SUM OF THE FOUR-YEAR-OLD APPORTIONMENT AND THE THREE-YEAR-OLD APPORTIONMENT.

**Fact:** Part A section 7: section 3602-ee (statewide universal full-day prekindergarten) repealed

> § 7. Section 3602-ee of the education law is REPEALED.

**Fact:** Part A section 8: academic enhancement aid extended to 2026-27

> § 8. Paragraph i of subdivision 12 of section 3602 of the education law, as amended by section 13 of part A of chapter 56 of the laws of 2025, is amended to read as follows: i. For the two thousand twenty-one--two thousand twenty-two school year through the two thousand [twenty-five] TWENTY-SIX--two thousand [twenty-six] TWENTY-SEVEN school year,

**Fact:** Part A section 9: high tax aid text amended to run through 2026-27 (opening paragraph of subdivision 16)

> § 9. The opening paragraph of subdivision 16 of section 3602 of the education law, as amended by section 14 of part A of chapter 56 of the laws of 2025, is amended to read as follows:

**Fact:** Part A section 27: effective dates (sections 1, 2, 2-a, 2-b, 4 to 9, 13, 20 and 24 effective July 1, 2026)

> § 27. This act shall take effect immediately and shall be deemed to have been in full force and effect on and after April 1, 2026; provided, however, that: 1. Sections one, two, four, five, six, seven, eight, nine, thirteen, twenty and twenty-four of this act shall take effect July 1, 2026;

**Fact:** Bill title: scope of the 2026 education article VII bill

> Enacts into law major components of legislation necessary to implement the state education, labor, housing and family assistance budget for the 2026-2027 state fiscal year


### A18. 2026-27 State Aid Handbook: Formula Aids and Entitlements for School Districts

- Type: agency document
- Issuer: New York State Education Department, Office of Fiscal Analysis and Research / State Aid
- Date: 2026-27 school year (reflects the 2026-27 enacted budget; posted on stateaid.nysed.gov)
- URL: https://stateaid.nysed.gov/publications/handbooks/Handbook_2627.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pages 4 to 5 (introduction, selected changes), 6 to 14 (Foundation Aid), 15 to 80 (other aids), 80 (Appendix D)
- File: a-nysed-handbook-2026-27.txt
- Note: The handbook states current year = 2026-27, base year = 2025-26, year prior to the base year = 2024-25. Dollar figures marked "Estimated Total" are NYSED estimates for the enacted budget run.

**Fact:** Intro: sources of school revenue; Big Five education revenue comes from the municipal budget under constitutional tax limits

> Financial support for public schools comes from three sources: the federal government (averaging less than five percent), State formula aids and grants (averaging approximately forty percent), and revenues raised locally (averaging more than fifty-five percent). State Aid for public schools comes primarily from the State General Fund wherein the major revenue source is state taxes (e.g., income and sales). Of the balance of state support for public schools, approximately less than 10 percent comes from STAR and the balance comes from a Special Revenue Fund account supported by State lottery, video lottery terminal, commercial gaming receipts, mobile sports wagering, and cannabis revenues.0F 1 In contrast, the major sources of local revenues for education are the tax levied on real properties within the boundaries of each school district, and non-property tax revenues. For the State's five largest cities, commonly referred to as the Big Five (NYC, Rochester, Buffalo, Yonkers, and Syracuse), constitutional tax limits require that education revenues come from the total municipal budget as opposed to taxes levied by the school system.

**Fact:** Selected changes, Foundation Aid: $27.39 billion, $1.03 billion increase, 2 percent due minimum, new foster and homeless weights at 0.12, ELL weight 0.53 to 0.6

> Foundation Aid ($27.39 billion) The Enacted Budget provides a $1.03 billion increase for 2026-27 Foundation Aid, including a 2% due minimum increase for all school districts. The Enacted Budget includes updates to the extraordinary needs count in the Foundation Aid formula. New weightings are added to support students in foster care and students experiencing homelessness. These additional counts are based on a three-year average of each count weighted at 0.12. Additionally, the English Language Learner weighting is increased from 0.53 to 0.6.

**Fact:** Selected changes, UPK: $1.63 billion; full-day UPK for all 4-year-olds by 2028-29; single UPK aid stream

> Universal Prekindergarten Aid ($1.63 billion) All school districts must offer full-day Universal Prekindergarten to all 4-year-olds by the 2028- 2029 school year. It consolidates all grant programs for four-year-olds into a single UPK aid stream. The per-number of 4-year-old slots eligible for UPK aid.

**Fact:** Foundation Aid: 2026-27 estimated total $27,386.0 million, about 70.2 percent of General Support for Public Schools

> A. FOUNDATION AID [NYSEL §3602 (2 and 4), and §211-d] (2026-27 Estimated Total = $27,386.0 Million) Foundation Aid, first enacted in 2007-08, is the largest unrestricted aid category supporting public school district expenditures in New York State. This year it represents approximately 70.2 percent of the General Support for Public Schools received by districts statewide.

**Fact:** Foundation Aid: components of the adjusted foundation amount

> AFA = Foundation Amount × CPI change × Regional Cost Index (RCI) × Pupil Need Index (PNI)

**Fact:** Foundation Aid: foundation amount, CPI change and result for the 2026-27 aid year (printed in the handbook as "2025-26 aid year"; see conflicts)

> For the 2025-26 aid year, the AFA before districts’ RCI or PNI is applied = $8,273 × 1.027 = $8,496.

**Fact:** Foundation Aid: extraordinary needs count components with weights (0.65, 0.6, 0.12, sparsity)

> EN Count = Economically Disadvantaged Count (EDC) + Small Area Income Poverty Estimate (SAIPE) Poverty Count + English Language Learner Count + Homeless Count + Foster Count+ Sparsity Count EDC = 2022-23 + 2023-24 +2024-25 pupils identified as economically disadvantaged 2022-23 + 2023-24 +2024-25 K-12 public school enrollment × base year K-12 public enrollment × 0.65 SAIPE Count = 2022 + 2023 +2024 estimated number of relevant children aged 5 to 17 years old in poverty 2022 + 2023 +2024 estimated population of children aged 5 to 17 years old × base year K-12 public enrollment × 0.65 English Language Learner (ELL) Count = base year enrollment of pupils who speak a language other than English at home and demonstrate English language proficiency below the “Commanding (Proficient)” level, weighted at .6. base year ELL enrollment × 0.6 Homeless Count = 2022-23 + 2023-24 +2024-25 pupils identified as homeless) × 0.12 3 Foster Count = 2022-23 + 2023-24 +2024-25 pupils identified as in foster care) × 0.12 3 Sparsity Count: For school districts operating a K-12 program

**Fact:** Foundation Aid: local tax factor for 2026-27 is 0.0134 (90 percent of the three-year average tax rate)

> Local Tax Factor (LTF): For the 2026-27 aid year, the LTF is 0.0134. The local tax factor is 90% of the three year average tax rate.

**Fact:** Foundation Aid: income wealth index bounds and statewide average AGI per TWFPU ($391,500)

> Income Wealth Index (IWI): IWI (min = 0.65, max = 2.00) = 2023 Adjusted Gross Income AGI / 2024-25 TWFPU $391,500 The IWI divisor is the statewide average AGI per TWFPU, defined as the 2023 State total AGI divided by 2024-25 State total TWFPU.

**Fact:** Foundation Aid: state sharing ratio tiers, maximum 0.930, 1.05 multiplier for high need districts

> Foundation Aid State Sharing Ratio (FASSR) = the greatest of the four following ratios determines the portion of the state contribution (max = 0.930) 1.37 − (1.23 × FACWR) 1.00 − (0.616 × FACWR) 0.80 − (0.39 × FACWR) 0.51 − (0.173 × FACWR) For high need/resource-capacity districts, the Foundation Aid State Sharing Ratio is multiplied by 1.05.

**Fact:** Foundation Aid: combined wealth ratio statewide averages ($959,800 property per TWPU, $296,800 income per TWPU)

> Foundation Aid Combined Wealth Ratio (FACWR) = District Selected AV/2024-25 TWPU FACWR = 0.5 × $959,800 District Selected AGI/ 2024-25 TWPU + 0.5 × $296,800

**Fact:** Foundation Aid: total foundation aid is the adjusted foundation amount less the expected local contribution, minimum $500, times TAFPU

> IV. TOTAL FOUNDATION AID Total Foundation Aid is calculated as shown above. The Adjusted Foundation Amount is reduced by the Expected Minimum Local Contribution, with a minimum of $500. This figure is multiplied by Total Aidable Foundation Pupil Units.

**Fact:** Foundation Aid: payable aid is the greater of the 2 percent due minimum increase over the foundation aid base or total foundation aid

> 2. PAYABLE FOUNDATION AID CALCULATION FOR THE 2025-26 SCHOOL YEAR Total Foundation Aid Payable = Calculated Foundation Aid subject to a minimum increase over the Foundation Aid Base Foundation Aid Base (FAB) = 2025-26 Foundation Aid Payable. 2% Due Minimum Increase = Product of 1.02 and the 2025-26 Foundation Aid Base. 2026-27 Foundation Aid Payable: Foundation Aid for the 2026-27 school year is equal to the greater of: (A) The 2% Due Minimum Increase or (B) Total Foundation Aid.

**Fact:** Foundation Aid: Contracts for Excellence, thirteen districts including New York City ($1,357,744,006)

> Thirteen districts must submit Contracts for Excellence in the 2026-27 school year in the following amounts: • Albany $24,144,168 • Newburgh $26,149,276 • Amsterdam $10,178,397 • Rochester $67,881,929 • Binghamton $10,675,245 • Schenectady $31,622,293 • Buffalo $57,581,923 • Syracuse $63,565,553 • Elmira $12,965,415 • Utica $32,575,602 • Geneva $8,571,873 • Yonkers $46,430,129 • New York City $1,357,744,006

**Fact:** Foundation Aid set-asides: magnet schools (21 districts), New York City attendance improvement and dropout prevention ($50.5 million), teacher support for the Big Five

> New York City Set-aside for Attendance Improvement/Dropout Prevention (AIDP): The New York City School District must set aside $50.5 million from Foundation Aid, the same amount from the base year, for programs and services related to attendance improvement and dropout prevention. Teacher Support Set-aside: The Big 5 City School districts are required to set aside additional funds for the purpose of teacher support. • New York City School District: $62,707,000; • Buffalo City School District: $1,741,000; • Rochester City School District: $1,076,000; • Yonkers City School District: $1,147,000; and • Syracuse City School District: $809,000.

**Fact:** Appendix D: Foundation Aid was partially funded until 2023-24, the final year of a three-year phase-in

> Since its origin in 2007-08 and until the 2023-24 school year, the third and final year of a 3-year phase-in to fully fund Foundation Aid, Total Foundation Aid was considered partially funded.

**Fact:** Appendix D: foundation amounts, CPI change and adjusted amount, 2024-25 to 2026-27

> 2024-25 7,821 1.028 8,040 N/A 2025-26 8,040 1.029 8,273 N/A 2026-27 8,273 1.027 8,496 N/A

**Fact:** Appendix E: public excess cost set-aside, 1 + CPI since 2006-07 (1.6060 for 2025-26, 1.6540 for 2026-27)

> 2025-26: 1.6060 2012-13: 1.1520 2019-20: 1.2860 2026-27: 1.6540

**Fact:** Other aid, building aid: 2026-27 estimated total $3,600.9 million

> C. BUILDING AID (EXCLUDING REORGANIZATION INCENTIVE BUILDING AID) [NYSEL §3602(6) (6-a) (6-b) (6-c) (6-e) (6-f)] (2026-27 Estimated Total = $3,600.9 Million) Building Aid is available for expenditures incurred in construction of new buildings, additions, alterations, or modernization of district-owned buildings, for purchase of existing structures for school purposes, and for lease and installment purchase payments under certain circumstances.

**Fact:** Other aid, building aid: cost allowance, regional cost adjustment, incidental cost allowance

> A maximum construction cost allowance for each building project is computed by multiplying a pupil construction cost allowance figure, adjusted for regional cost differences, by the assigned pupil capacity for the building. • The pupil construction cost allowance is adjusted monthly, based upon an index which reflects changes in cost of labor and materials. The index available for the calendar month in which the construction contract is signed for a specific project is the index used. The actual construction cost allowance is the lesser of the computed maximum or the actual construction costs. • Regional Cost Adjustment: For approved building projects with a general construction contract awarded on or after July 1, 1998, the construction cost allowance will be adjusted by a factor reflecting regional differences in labor market composite wage rates established by the Commissioner of Labor each year. The adjustment will result in increased cost allowances for school districts in high cost areas of the State. Since the index cannot be less than one, the adjustment cannot be negative for districts in other areas of the State. In calculating Building Aid, actual costs claimed for aid may not exceed the cost allowance. • The maximum incidental cost allowance is 20 percent of the maximum construction cost allowance for K-6 buildings, 25 percent of construction cost allowance for Grades 7-12 buildings, and for special education space. The actual incidental cost allowance is the lesser of the computed maximum or actual incidental costs.

**Fact:** Other aid, building aid: assumed amortization method since 2002-03

> Chapter 383 of the Laws of 2001 established a new method of apportioning Building Aid beginning in 2002-03. Previously, State Aid partially reimbursed districts for their actual approved debt service expenditures for approved projects based on the actual amortization schedules associated with their borrowings.

**Fact:** Other aid, reorganization incentive operating aid: $4.3 million

> 1. REORGANIZATION INCENTIVE OPERATING AID [NYSEL §3602(14) (d) and (d-1)] (2026-27 Estimated Total = $4.3 Million)

**Fact:** Other aid, reorganization incentive building aid: $5.6 million; 30 percent of building aid, capped at 95 percent (98 percent for high need)

> 2. REORGANIZATION INCENTIVE BUILDING AID [NYSEL §3602(14)] (2026-27 Estimated Total = $5.6 Million) Incentive Building Aid 30 percent of the Building Aid otherwise paid on an approved building project. Aid is paid on projects signed within 10 years from the effective date of reorganization. The sum of regular Building Aid (including the 10 percent Incentive Aid) and Incentive Building Aid may not exceed 95 percent of approved building expenditures, or 98 percent for districts eligible for the high needs Supplemental Building Aid Ratio.

**Fact:** Other aid, transportation aid: $2,770.5 million including summer transportation aid

> F. AID TO DISTRICTS FOR PUPIL TRANSPORTATION [NYSEL §3602(7)] 1. TRANSPORTATION AID (NON-CAPITAL ONLY) [NYSEL §3602(7)] (2026-27 Estimated Total = $2,770.5 Million including Summer Transportation Aid)

**Fact:** Other aid, transportation aid formula and the three sharing ratios; New York City may not use ratio 3

> The formula for calculating Transportation Aid is: Approved Transportation Expenditures × (Selected Sharing Ratio + Sparsity Factor) Districts may select the highest of the following three sharing ratios for use in the formula: 1. Sharing Ratio 1 = 1.263 × Selected State Sharing Ratio5F 6 2. Sharing Ratio 2 = 1.01 − �0.460 × 3. Sharing Ratio 3 = 1.01 − �0.460 × 2023 AV 2024-25 ⁄ RPNE $1,127,600 (State Average)� The New York City School District may not use Sharing Ratio 3.

**Fact:** Other aid, transportation: floor of 6.5 percent and cap of 90 percent

> The sum of the Selected Sharing Ratio and the sparsity factor cannot be less than 6.5 percent and cannot exceed 90 percent.

**Fact:** Other aid, transportation capital: $134.2 million

> 2. AID ON TRANSPORTATION CAPITAL EXPENDITURES [NYSEL §3602(7)] (2026-27 Estimated Total = $134.2 Million)

**Fact:** Other aid, special services aid for the Big Five and non-components of BOCES: $312.1 million

> G. SPECIAL SERVICES AID FOR FIVE LARGE CITY SCHOOL DISTRICTS AND NON-COMPONENTS OF BOCES [NYSEL §3602(10)] (2026-27 Estimated Total = $312.1 Million) These special aids are provided to the five large city school districts (Buffalo, Rochester, Syracuse, Yonkers, and New York City), and any other school district that was not a component of a Board of Cooperative Educational Services (BOCES) in the base year, in lieu of aid payable to other school districts for career education and administrative uses of technology purchased as shared services and aided through BOCES. A school district receiving aid under this category may not claim BOCES Aid for similar services/purchases.

**Fact:** Other aid, career education aid formula: $4,100 x aid ratio x weighted career education pupils; $207.4 million

> (2026-27 Estimated Aid = $207.4 Million) The city school districts having a population in excess of one hundred twenty-five thousand (New York City, Buffalo, Rochester, Syracuse, Yonkers) and any other school district that was not a component of a BOCES in the base year are entitled to aid for certain career education pupils in grades 9-12. The aid per pupil equals the Career Education Aid Ratio multiplied by $4,100. The formula for calculating Career Education Aid is: $4,100 × Career Education Aid Ratio × 2025-26 Weighted Career Education Pupils Weighted pupils are defined as the sum of the attendance of students in grades 9-12 in Career Education sequences in trade, industrial, technical, agricultural or health programs plus 0.16 multiplied by the attendance of students in grades 9-12 in Career Education sequences in business and marketing. The aid ratio is obtained as follows: 1.000 − (CWR × 0.59)(minimum aid ratio = 0.360)

**Fact:** Other aid, computer administration aid: $33.5 million; $62.30 per pupil; minimum ratio 0.300

> (2026-27 Estimated Aid = $33.5 Million) The large city school districts and any other school district that was not a component of a BOCES in the base year are entitled to aid for approved expenditures for data processing pursuant to regulations of the Commissioner. The formula for this aid is: Aid Ratio × [the lesser of: (a) ($62.30 × K-12 Enrollment in the base year) 𝐎𝐎𝐎𝐎 (b) base year expenditures] The aid ratio equals: 1.000 − (CWR × 0.51) (minimum aid ratio = 0.300)

**Fact:** Other aid, academic improvement aid: $71.2 million

> 3. ACADEMIC IMPROVEMENT AID [NYSEL §3602(10)(d)] (2026-27 Estimated Aid = $71.2 Million)

**Fact:** Other aid, instructional computer hardware aid: $34.5 million

> 1. INSTRUCTIONAL COMPUTER HARDWARE AND TECHNOLOGY EQUIPMENT AID [NYSEL §753 and §754] (2026-27 Estimated Aid = $34.5 Million)

**Fact:** Other aid, urban-suburban transfer aid: $9.6 million

> I. URBAN-SUBURBAN TRANSFER AID [NYSEL §3602(15)] (2026-27 Estimated Total = $9.6 Million)

**Fact:** Other aid, charter school transitional aid: $76.0 million; excludes New York City; Big Five ineligible for tier 4

> 1. TRANSITIONAL AID FOR CHARTER SCHOOL PAYMENTS [NYSEL §3602(41)] (2026-27 Estimated Total = $76.0 Million)

**Fact:** Other aid, charter transitional aid tiers: handbook prints tier 3 at 0.60 where the statute says forty percent (see conflicts)

> Tier 3 Transitional Aid = (2023-24 Resident Pupils Enrolled in Charter Schools − 2022-23 Resident Pupils Enrolled in Charter Schools) × 0.60 × 2025-26 Basic Charter School Tuition

**Fact:** Other aid, charter transitional aid tier 4 and exclusion of New York City and the Big Five

> Tier 4 Transitional Aid = (2025-26 Charter School Enrollment− 0.20 × 2025-26 Resident Public Enrollment) × (0.80 × 2025-26 Charter School Basic Tuition) Tier 4 eligible pupils are the number of charter pupils exceeding 20 percent of resident public enrollment. The aid is equal to the number of Tier 4 eligible pupils multiplied by 80 percent of the district’s charter school basic tuition. Charter School Tuition amounts for each district: https://stateaid.nysed.gov/charter/. For purposes of this aid calculation, the number of pupils enrolled in a charter school does not include pupils enrolled in a charter school chartered by the Board of Education of the school district. Section §3602 (41) specifically precludes New York City from receiving any charter school transitional aid. Additionally, the Big 5 City School Districts are ineligible for Tier 4 aid.

**Fact:** Other aid, supplemental basic tuition for charter schools: $195.0 million

> 2. APPORTIONMENT FOR SUPPLEMENTAL BASIC TUITION [NYSEL §2856(1)(d)] (2026-27 Estimated Total = $195.0 Million)

**Fact:** Other aid, charter school facilities aid, New York City only: $177.0 million

> 3. CHARTER SCHOOL FACILITIES AID (NEW YORK CITY ONLY) [NYSEL §3602 (6-g)] (2026-27 Estimated Total = $177.0 Million)

**Fact:** Other aid, private excess cost aid: $544.5 million; formula with ratio 1 minus 0.15 x combined wealth ratio, minimum 0.50

> 2. PRIVATE EXCESS COST AID FOR PUPILS IN APPROVED PRIVATE SCHOOL PLACEMENTS OR IN STATE OPERATED SCHOOLS [NYSEL §4405(3)] (2026-27 Estimated Total = $544.5 Million)

**Fact:** Other aid, private excess cost formula

> The formula for generating Private Excess Cost Aid is: • Approved Tuition Paid − Basic Contribution = Aidable Excess Cost • Aidable Excess Cost × Private Excess Cost Aid Ratio × FTE of each pupil in the base year = Private Excess Cost Aid per pupil • − (Combined Wealth Ratio × 0.15) = Private Excess Cost Ratio (min. ratio = 0.50) • Total Aid = the sum of aid for all pupils

**Fact:** Other aid, public high cost excess cost aid: $645.0 million; threshold lesser of $10,000 or four times approved operating expenditure per pupil; ratio 1 minus 0.51 x combined wealth ratio, minimum 0.25

> 3. PUBLIC HIGH COST EXCESS COST AID [NYSEL §3602(5)] (2026-27 Estimated Total = $645.0 Million) A school district having a resident student with a disability for whom special education costs, as approved by a Committee on Special Education, exceed the lesser of 1) $10,000 or 2) four times the 2024-25 Approved Operating Expenditure per pupil, may receive an additional amount of aid defined as High Cost Aid. The district must file FTE and cost data with the Education Department via STAC (System for Tracking and Accounting for Children) for payment of High Cost Aid. Public High Cost Excess Cost aid is distributed to school districts pursuant to the 3609-b excess cost aid payment schedule. The formula for computing High Cost Aid for each eligible pupil is: �Annualized Educational Cost − �3 × 2024-25 AOE TAPU��× Excess Cost Aid Ratio × 2025-26 FTE Enrollment of each High Cost Student Excess Cost Aid Ratio = 1.000 − (CWR × 0.51) (Minimum Ratio = .25)

**Fact:** Other aid, public excess cost set-aside from foundation aid: $3,664.8 million; formula

> 4. PUBLIC EXCESS COST SETASIDE [NYSEL §3602(4.c)] (2026-27 Estimated Total = $3,664.8 Million) Each district must set aside a portion of its current year Foundation Aid to support the education of students with disabilities. The purpose of the Public Excess Cost Aid Set-aside is to ensure that school districts meet federal maintenance of effort requirements regarding spending for students with disabilities. Public Excess Cost Aid Set-aside = (2006-07 Total Public Excess Cost Aid − 2006-07 High Cost Aid) × (1 + % increase in the Consumer Price Index (CPI) since 2006-07)

**Fact:** Other aid, BOCES aid: $1,499.6 million; BOCES services aid $1,280.2 million

> L. BOCES AID [NYSEL §1950(5)] (2026-27 Estimated Total = $1,499.6 Million) School districts that are components of a Board of Cooperative Educational Services (BOCES) are eligible for BOCES Aid. BOCES receive State Aid on behalf of their components for approved service costs, administrative expenditures, facility rental, and construction costs. BOCES may provide services on a cooperative basis upon the request of two or more component school districts with the approval of the Commissioner of Education. BOCES Aid is calculated based on the central administrative expenditures of the BOCES, expenditures of aidable shared services, and expenditures for construction or rental of BOCES facilities. For aid purposes, BOCES activities are divided into the following general program or service areas: GEN PROGRAM OR SERVICE CODE PROGRAM OR SERVICE 001 BOCES Administration 002 BOCES Capital and Rent 100 Career and Technical Education 200 Special Education Services for Pupils with Disabilities1 300 Itinerant Services 400A General Instruction: Summer School 400B General Instruction: All Other 500A Instructional Support: Technology Services 500B Instructional Support: Staff Development 500C Instructional Support: Other 600 Other Services 700 Operation and Maintenance of BOCES Facilities and Other Internal Services2 1. BOCES SERVICES AID (2026-27 Estimated Total = $1,280.2 Million) BOCES Services Aid provides reimbursement for base year service costs in the areas of career education, itinerant teacher services, general instruction, instructional support, and other miscellaneous services as approved by the Commissioner.

**Fact:** Other aid, BOCES services aid: salary ceiling $40,000 rising to $60,000 for 2028-29; ratio is the higher of the millage ratio or 1 minus 0.51 x wealth ratio (0.36 to 0.90)

> An employee's annualized salary is aidable up to $40,000. Note this is up from $30,000 in prior years and will grow annually until maxing out at $60,000 for aid payable in 2028-29 and thereafter.

**Fact:** Other aid, BOCES administrative and facilities aid: $219.4 million

> 2. BOCES ADMINISTRATIVE AID (2026-27 Estimated Total = $219.4 Million) ($130.1 Million for Administrative Aid and $89.3 Million for Facilities Aid)

**Fact:** Other aid, BOCES due-save-harmless aid: $0.0 million in 2026-27

> 3. BOCES DUE-SAVE-HARMLESS AID (2026-27 Estimated Total = $0.0 Million)

**Fact:** Other aid, textbook aid: $161.2 million including $41.5 million from lottery

> M. TEXTBOOK AID [NYSEL §701] (2026-27 Estimated Total = $161.2 Million, Including $41.5 Million from Lottery)

**Fact:** Other aid, library materials aid: $17.4 million

> N. LIBRARY MATERIALS AID [NYSEL §711] (2026-27 Estimated Total = $17.4 Million)

**Fact:** Other aid, full-day kindergarten conversion aid: $3.2 million

> O. AID FOR CONVERSION TO FULL-DAY KINDERGARTEN PROGRAMS [NYSEL §3602(9)] (2026-27 Estimated Total = $3.2 Million)

**Fact:** Other aid, preschool special education (section 4410): printed as "$1265 Billion" (see conflicts)

> 1. PRESCHOOL SPECIAL EDUCATION [NYSEL §4410] (2026-27 Estimated Total = $1265 Billion)

**Fact:** Other aid, universal prekindergarten: $1,501.3 million; consolidates all state-funded pre-K grants; per pupil funding with no limit on 4-year-old slots

> 2. UNIVERSAL PREKINDERGARTEN [NYSEL §3602-e] (2026-27 Estimated Total = $1,501.3 Million) The 2026-27 Enacted Budget consolidates all state funded prekindergarten grant programs for districts into a single UPK aid stream. The maximum grant amounts for 4-year-olds are replaced with per pupil funding amount with no limit on the number of 4-year-old slots eligible for UPK aid.

**Fact:** Other aid, UPK aid per 4-year-old: greater of selected foundation aid, $10,000, or 2025-26 average aid per pupil; half-day pupils at 0.5

> The aid per 4-year-old prekindergarten pupil is the greater of (a), (b), or (c): (a) The school district’s selected foundation aid for the current year projection, frozen prior to the start of the school year (b) $10,000 (c) The school district’s average aid per pupil for 4-year-olds in 2025-26 The 4-year old prekindergarten pupils served is counted as of BEDS day with half- day students weighted at 0.5.

**Fact:** Other aid, high tax aid: $223.3 million; greater of 2008-09 or 2013-14 amount

> Q. HIGH TAX AID [NYSEL §3602 (16)] (2026-27 Estimated Total = $223.3 Million) High Tax Aid for 2026-27 is equal to the greater of the 2008-09 High Tax Aid amount displayed on the 2009-10 Enacted Budget computer run labeled SA0910 or the 2013-14 High Tax Aid amount displayed on the 2013-14 Executive Budget computer run labeled BT1314.

**Fact:** Other aid, employment preparation education aid formula

> The formula for generating aid is: current year Instruction Hours × $20.40 × EPE Aid Ratio (minimum aid ratio = 0.400)

**Fact:** Other aid, STAR-related aid payable to districts: $1,295.0 million

> S. STATE AID PAYABLE TO SCHOOL DISTRICTS IMPACTED BY SCHOOL TAX SAVINGS UNDER THE SCHOOL TAX RELIEF EXEMPTION (STAR) PROGRAM [Section §1306-a and b of the Real Property Tax Law, NYSEL §3609-e] (2026-27 Estimated Total = $1,295.0 Million)

**Fact:** Other aid, supplemental public excess cost aid: $4.3 million, fixed at the 2008-09 amount

> 1. SUPPLEMENTAL PUBLIC EXCESS COST AID FOR PUPILS IN PUBLIC SCHOOL AND BOCES PLACEMENTS (SPEC) [NYSEL §3602(5-a)] (2026-27 Total = $4.3 Million) Supplemental Public Excess Cost Aid for 2026-27 equals the 2008-09 SPEC amount set forth in the computer run for the 2009-10 enacted budget (SA0910). SPEC is distributed to school districts pursuant to the §3609-b Excess Cost Aid payment schedule.

**Fact:** Other aid, computer software aid: $41.7 million; $14.98 per pupil

> 2. AID FOR COMPUTER SOFTWARE PURCHASES [NYSEL §751 and §752] (2026-27 Estimated Aid = $41.7 Million) Each public school district may claim a maximum apportionment of Computer Software Aid equal to the product of $14.98 multiplied by the number of pupils attending schools within the public school district’s boundaries and enrolled during the base year in grades K- 12 in a public school district or nonpublic school. Aid is equal to the lesser of the maximum apportionment or the actual expenditures incurred by the school district for software purchases during the base year

**Fact:** Other aid, academic enhancement (subdivision 12 and other grants): $28.3 million to seven districts (the handbook prints this block under the heading that follows it)

> [NYSEL §3602 (12) and Other Grants] (2026-27 Estimated Aid = $28.3 Million) Seven districts receive aid for supplemental programs to enhance student achievement: • Albany $1.25 million • Central Islip $2.5 million • Hempstead $2.5 million • New York City $1.2 million11F 12 • Syracuse $2.3 million • Wyandanch $1.0 million • Yonkers $17.5 million

**Fact:** Selected changes, UPK for 3-year-olds: methodology kept; more New York City 3-year-old slots eligible

> Universal Prekindergarten for 3-year-olds retains its established methodology. However, the Enacted Budget expanded the number of 3-year-old slots eligible for aid within the New York City School District.


### A19. 2025-26 State Aid Handbook: Formula Aids and Entitlements for School Districts

- Type: agency document
- Issuer: New York State Education Department, Office of Fiscal Analysis and Research / State Aid
- Date: 2025-26 school year (year-earlier comparison)
- URL: https://stateaid.nysed.gov/publications/handbooks/Handbook_2526.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF page 5 (selected changes), Foundation Aid section, Appendix D
- File: a-nysed-handbook-2025-26.txt

**Fact:** 2025-26 selected changes: Foundation Aid $26.36 billion; SAIPE and economically disadvantaged counts; ELL 0.5 to 0.53; maximum sharing ratio 91 to 93 percent; Westchester RCI 1.351

> Foundation Aid ($26.36 billion) The Enacted Budget provides a $1.43 billion increase for 2025-26 Foundation Aid, including a 2% due minimum increase for all school districts. The Enacted Budget makes several updates to the Foundation Aid formula. The 2000 census poverty count is replaced with the Small Area Income and Poverty Estimates (SAIPE) count. The free and reduced price lunch count is replaced with the economically disadvantaged count. The English Language Learner weight is increased from 0.5 to 0.53. The maximum state sharing ratio is increased from 91% to 93%, which will direct additional aid to the neediest districts in the state. Additionally, the Regional Cost Index for Westchester County is updated from 1.314 to 1.351.

**Fact:** 2025-26 selected changes: BOCES salary ceiling $30,000 to $40,000 (2026-27 aid), $50,000, $60,000

> BOCES Aid The Enacted Budget increases the portion of BOCES employees’ salaries that are eligible for aid from $30,000 to $40,000 for 2025-26 expenses and aid payable in the 2026-27 school year, to $50,000 for aid payable in 2027-28, and $60,000 for aid payable in 2028-29 and thereafter.

**Fact:** 2025-26 selected changes: career education aid includes grade 9; multiplier $3,900 to $4,100

> Special Services Aids For the Big Five and other non-components of BOCES, the weighted career education pupil count will include 9th grade pupils in the calculation of Career Education Aid and Academic Improvement Aid. Additionally, the multiplier used in calculating these aids will increase from $3,900 to $4,100. These changes will affect aid beginning in the 2025-26 school year.

**Fact:** 2025-26 selected changes: charter school transitional aid tier 4 (more than 20 percent of resident enrollment)

> Charter School Transitional Aid The Enacted Budget creates a new tier for Charter School Transitional Aid. A district is eligible for tier 4 aid if the number of its charter pupils exceeds twenty percent of its resident public enrollment. The aid is equal to the number of charter pupils beyond 20% of total district enrollment, multiplied by 80 percent of the district’s charter school basic tuition. The big 5 city school districts are ineligible for Tier 4 Transitional Aid. Charter School Transitional Aid is the greater of the sum of tiers 1 through 3, or tier 4 aid.

**Fact:** Foundation Aid 2025-26: estimated total $26,356.0 million

> A. FOUNDATION AID [NYSEL §3602 (2 and 4), and §211-d] (2025-26 Estimated Total = $26,356.0 Million) Foundation Aid, first enacted in 2007-08, is the largest unrestricted aid category supporting public school district expenditures in New York State. This year it represents approximately 71.0 percent of the total State Aid received by districts statewide.

**Fact:** Foundation Aid 2025-26: foundation amount $8,040, CPI change 1.029, result $8,273

> For the 2025-26 aid year, the AFA before districts’ RCI or PNI is applied = $8,040 × 1.029 × 1.0 = $8,273.

**Fact:** Foundation Aid 2025-26: local tax factor 0.0140

> Local Tax Factor (LTF): For the 2025-26 aid year, the LTF is 0.0140.

**Fact:** Foundation Aid history: phase-in factors and minimum and maximum increases

> Historically, payable Foundation Aid has been calculated with phase-in factors and minimum and maximum aid increases.

**Fact:** Year-earlier building aid total (2025-26)

> (2025-26 Estimated Total = $3,445.9 Million)

**Fact:** Year-earlier transportation aid total (2025-26), including summer

> (2025-26 Estimated Total = $2,563.1 Million

**Fact:** Year-earlier BOCES aid total (2025-26)

> (2025-26 Estimated Total = $1,336.1 Million)

**Fact:** Year-earlier public high cost excess cost aid (2025-26)

> (2025-26 Estimated Total = $639.6 Million)

**Fact:** Year-earlier public excess cost set-aside (2025-26)

> (2025-26 Estimated Total = $3,558.5 Million)

**Fact:** Year-earlier private excess cost aid (2025-26)

> (2025-26 Estimated Total = $521.5 Million)

**Fact:** Year-earlier high tax aid (2025-26)

> (2025-26 Estimated Total = $223.3 Million)

**Fact:** Year-earlier special services aid for the Big Five (2025-26)

> (2025-26 Estimated Total = $304.9 Million)

**Fact:** Year-earlier charter school transitional aid (2025-26)

> (2025-26 Estimated Total = $84.4 Million)


### A20. 2026-27 State Aid Projections: Preliminary Estimate of 2025-26 and 2026-27 State Aids (enacted budget school aid run description)

- Type: agency document (posted by the Assembly)
- Issuer: New York State Assembly 2026-2027 State Budget site, School Aid link (formula description with district tables)
- Date: 2026-27 enacted budget
- URL: https://assembly.state.ny.us/2026budget/2026_bills/enacted/2026_school_aid.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pages 1 to 9 (formula descriptions for 2025-26 and 2026-27)
- File: a-assembly-school-aid-2026-27.txt
- Note: The district tables in this 88-page PDF are not text; only the formula description pages were read. Statewide dollar totals are not printed in the extracted text.

**Fact:** 2026-27 foundation aid: basic foundation amount $8,273 times CPI 1.027, times RCI and PNI, less expected local contribution; weights 1.41, 0.12, 0.50; $500 minimum; local factor 0.0134

> Foundation Aid: The 2026-27 Foundation Aid is equal to the greater of: Total Foundation Aid or the product of 1.02 multiplied by the 2025-26 Foundation Aid base. Total Foundation Aid is equal to the product of Total Aidable Foundation Pupil Units (TAFPU) multiplied by the district's Selected Foundation Aid. Selected Foundation Aid is the greater of $500 or Formula Foundation Aid or Alternate Foundation Aid. Formula Foundation Aid is the positive result of (a) the district- adjusted foundation amount which is the basic foundation amount for 2026-27 ($8,273) multiplied by the consumer price index (1.027) multiplied by a Regional Cost Index (RCI) multiplied by a Pupil Need Index (PNI) less (b) an expected minimum local contribution. Alternate Foundation Aid is the result of the State Sharing Ratio (SSR) for Foundation Aid multiplied by the district-adjusted foundation amount. The Selected TAFPU is based on Average Daily Membership (ADM) including dual enrollment plus additional weightings for: students with disabilities (including dual enrolled SWD) at 1.41, summer school at 0.12 and declassification pupils at 0.50. The PNI is 1 plus the Extraordinary Needs percent (based on economic disadvantage, SAIPE, English language learners, Homeless and Foster Students, and sparsity) and ranges between 1 and 2. The expected minimum local contribution is the product of Selected Actual Value per 2024-25 Total Wealth Foundation Pupil Units (TWFPU) and 0.0134 multiplied by the Income Wealth Index (which ranges from 0.65 to 2.0). TWFPU is based on ADM and eliminates additional weightings. The SSR for Foundation Aid is the highest of the following formulas. For high need/resource-capacity districts, the SSR is multiplied by 1.05. It is not less than zero nor more than 0.93:

**Fact:** 2025-26 foundation aid: basic foundation amount $8,040 times CPI 1.029

> Formula Foundation Aid is the positive result of (a) the district- adjusted foundation amount which is the basic foundation amount for 2025-26 ($8,040) multiplied by the consumer price index (1.029)

**Fact:** 2026-27 universal prekindergarten aid is the sum of the 4-year-old and 3-year-old apportionments

> Universal Pre-Kindergarten: The 2026-27 Projected Universal Prekindergarten Aid is the sum of the 4-year-old apportionment and the 3-year-old apportionment.

**Fact:** 2026-27 private excess cost ratio: 1 minus 0.15 x combined wealth ratio, minimum 0.5

> Private Excess Cost: Private Excess Cost Aid is for public school students attending private schools for students with disabilities. Net tuition expenditure is multiplied by the Aid Ratio (1 - (0.15 * CWR), with a 0.5 minimum).

**Fact:** 2026-27 charter school transitional aid tiers: 80, 60 and 40 percent

> Tier 1 Aid equals the product of 80 percent of the 2025-26 charter school total basic tuition, multiplied by the increase in the number of resident pupils enrolled in a charter school between the 2024-25 and 2025-26 school years. Tier 2 Aid equals the product of 60 percent of the 2025-26 charter school total basic tuition, multiplied by the increase in the number of resident pupils enrolled in a charter school between the 2023-24 and 2024-25 school years. Tier 3 Aid equals the product of 40 percent of the 2025-26 charter school total basic tuition, multiplied by the increase in the number of resident pupils enrolled in a charter school between the 2022-23 and 2023-24 school years.


### A21. Assembly Announces SFY 2026-2027 Budget Includes $39 Billion in School Aid

- Type: agency document (press release)
- Issuer: New York State Assembly, Speaker's Press Office
- Date: May 27, 2026
- URL: https://www.nyassembly.gov/Press/?sec=story&story=118371
- Accessed: 2026-12-20
- Pinpoint: Paragraph 1 and paragraph 4
- File: a-assembly-press-2026-27.txt

**Fact:** Enacted 2026-27 school aid $39 billion, up $1.7 billion; Foundation Aid $27.4 billion, up $1 billion

> announced the State Fiscal Year (SFY) 2026-2027 Enacted Budget provides $39 billion in school aid, a $1.7 billion increase from School Year (SY) 2025-26, and $27.4 billion for Foundation Aid, a $1 billion increase over SY 2025-26.

**Fact:** Foundation Aid formula changes: new factor for foster care and housing instability, ELL weight, 2 percent minimum increase

> This Foundation Aid increase includes a new factor to capture students in foster care or experiencing housing instability, as well as an increase to the English Language Learner weight. It also provides a 2 percent minimum year-over-year increase to Foundation Aid.

**Fact:** Universal pre-K: full-day for 4-year-olds by fall 2028, single program

> The enacted budget expands Universal Pre-K (UPK) to support full-day instruction for 4-year-old children by fall 2028, as well as consolidating UPK and Statewide Universal Full Day Pre-K into a single program. Additionally, it will provide funding for an increased number of 3-year-old children in prekindergarten in New York City.


### A22. New York State Senate Majority Invests in High Quality Education and Expanded Opportunities for Students in the SFY 2026-27 Budget

- Type: agency document (press release)
- Issuer: New York State Senate, press release of Senator Lea Webb
- Date: July 22, 2026
- URL: https://www.nysenate.gov/newsroom/press-releases/2026/lea-webb/new-york-state-senate-majority-invests-high-quality-education
- Accessed: 2026-12-20
- Pinpoint: Paragraphs 3 and 4
- File: a-senate-press-2026-27.txt

**Fact:** Enacted budget: total school aid $39 billion including $27.4 billion Foundation Aid; UPK up $561 million to $1.6 billion, $10,000 minimum per 4-year-old

> The budget significantly expands Universal Pre-Kindergarten funding by $561 million, bringing total UPK funding to $1.6 billion and increasing the minimum per-pupil reimbursement rate for four-year-olds to $10,000 per child. It also requires school districts to provide programming to all eligible four-year-olds by the 2028-29 school year, getting New York closer toward the goal of universal pre-kindergarten access.

**Fact:** Enacted budget: total school aid $39 billion statewide, $27.4 billion Foundation Aid

> Total school aid funding will reach $39 billion statewide, including $27.4 billion in Foundation Aid.


### A23. New York State Assembly Mid-Year Update, November 2026 (Education, School Year 2026-27 and 2027-28)

- Type: agency document
- Issuer: New York State Assembly Ways and Means Committee staff
- Date: November 2026
- URL: https://nyassembly.gov/write/upload/postings/2026/pdfs/20261104_0119697.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pages 39 to 41 (report pages 31 to 33), Table 14
- File: a-assembly-midyear-2026-11.txt

**Fact:** 2026-27 General Support for Public Schools $39.6 billion; $39.1 billion through formulas; about $1.85 billion year-over-year; $321.3 million non-computerized; $130 million UPK expansion

> The 2026-27 Enacted Education Budget provides a total of $39.6 billion in General Support for Public Schools. Of this amount, $39.1 billion is allocated through computerized school aid formulas. This amount reflects a year-to-year increase of approximately $1.85 billion from School Year (SY) 2025-26. The remaining General Support for Public Schools included in the 2026-27 Enacted Education Budget was $321.3 million for non-computerized aids, and $130 million for Universal Prekindergarten (UPK) expansion.

**Fact:** Foundation Aid $27.4 billion; up $1.0 billion; weight 0.12 for foster and housing-unstable students; ELL 0.53 to 0.60; 2.0 percent minimum

> Foundation Aid remains the largest component of school aid at a total of $27.4 billion. The Foundation Aid formula was developed to consider the various needs of individual districts with low fiscal capacity and a concentration of high-need students. SFY 2026-27 increased Foundation Aid by $1.0 billion over the 2025-26 SY. The Enacted Education Budget provided for changes to the Foundation Aid formula, which included updating the Pupil Needs Index by adding a weight (0.12) for students in foster care and students experiencing housing instability. The Enacted Budget also increased the English Language Learner Factor of the Pupil Needs Index from 0.53 to 0.60, and provided a 2.0 percent year-over-year minimum increase to all school districts.

**Fact:** Reimbursable aids $10.2 billion in 2026-27, up $216.3 million (2.2 percent); BOCES salary $30,000 to $40,000; UPK minimum $10,000, $480.6 million increase

> Reimbursable Aids for SY 2026-27 totaled approximately $10.2 billion, an increase of $216.3 million or 2.2 percent over SY 2025-26. The BOCES salary amount eligible for reimbursement increased from $30,000 to $40,000 in SY 2026-27, the first year of a three-year plan to increase reimbursable salaries to $60,000. The 2026-27 Enacted Education Budget also provided for a significant expansion in Universal Prekindergarten (UPK). The Enacted Budget consolidates the UPK and Statewide Universal Full Day Prekindergarten programs by providing a minimum of $10,000 per 4-year-old UPK pupil to districts. This change, as well as an increase to the number of state-funded 3-year-old students in New York City required a $480.6 million increase from the 2025-26 SY. The Enacted budget also provided $130 million for expansion of UPK programs.

**Fact:** School aid growth benchmarked to the Personal Income Growth Index; Legislature has traditionally overridden the cap

> School Aid increases are statutorily benchmarked to a ten-year average of the Personal Income Growth Index (PIGI), a measure of personal income growth in New York State. The SY 2027-28 PIGI is 4.9 percent, or an increase of approximately $1.9 billion. Statutorily, this amount must support Foundation Aid, Reimbursable Aids, and the payment of certain grants. However, the Legislature has traditionally overridden this cap, if necessary, to provide appropriate levels of school aid funding.

**Fact:** Table 14: reimbursable aids 2025-26 and 2026-27 (dollars)

> Reimbursable Aids 8,080,339,330 6,722,147,766 8,134,245,844 8,719,330,560 9,008,587,860 9,428,358,324 10,015,778,884 10,232,049,329 10,608,082,875

**Fact:** Assembly projection for 2027-28: school aid from $39.6 billion to $41.3 billion; Foundation Aid about $28.6 billion

> the Assembly estimates a $1.2 billion or 4.4 percent increase in Foundation Aid, for a total of approximately $28.6 billion.


### A24. Report on the Enacted Budget and Financial Plan, State Fiscal Year 2027

- Type: agency document
- Issuer: Office of the New York State Comptroller, Office of Budget and Policy Analysis
- Date: July 2026
- URL: https://www.osc.ny.gov/files/reports/pdf/enacted-budget-and-financial-plan-report-1.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF page 13, "Education" and Figure 8
- File: a-osc-enacted-2027-report.txt
- Note: Figures are on the state fiscal year basis (April 1, 2026 to March 31, 2027) and cover state operating funds, so they differ from the school-year figures in A18, A21 and A23.

**Fact:** SFY 2027 School Aid, state operating funds: $39.1 billion, up $2.0 billion (5.4 percent); growth cap tied to PIGI

> Total School Aid SOF spending for SFY 2027 is projected to be $39.1 billion, an increase of $2.0 billion (5.4 percent) from SFY 2026. School Aid growth is subject to an annual growth cap relating to State personal income (the “Personal Income Growth Index” or PIGI), but DOB indicates that School Aid increases have exceeded the PIGI almost every year since its inception in SFY 2012.

**Fact:** Figure 8: total school aid, SOF, SFY 2026 and SFY 2027 (millions of dollars)

> Total SOF 37,114 39,100 5.4% 40,748 4.2% 42,385 4.0% 43,819 3.4%

**Fact:** Formula changes in the SFY 2027 enacted budget; 2 percent minimum increase

> For the second year in a row, the Enacted Budget contains significant changes to the Foundation Aid formula, including: • A new weighting for homeless children and foster youth; and • An increase to the weighting for English Language Learners. The Enacted Budget also provides a minimum 2 percent increase year-over-year for every school district


### A25. New York School Finance Profile, 2022-23 school year (published 2026)

- Type: secondary
- Issuer: Albert Shanker Institute, University of Miami School of Education and Human Development, Rutgers Graduate School of Education (School Finance Indicators Database), via schoolfinancedata.org
- Date: Published 2026 (data for the 2022-23 school year)
- URL: https://schoolfinancedata.org/sites/default/files/data/profiles26_ny.pdf
- Accessed: 2026-12-20
- Pinpoint: Page 1 (summary, fiscal effort, statewide adequacy, equal opportunity)
- File: a-shanker-profile-ny-2026.txt
- Note: Address taken from the download list on https://schoolfinancedata.org/profiles (the list links "profiles26_ny.pdf" among the state files). Secondary source: scores are the research team's weighted measures; the notes on page 2 say New York results should be read with particular caution.

**Fact:** Overall score 82 of 100, ranked 5th of 47

> New York scores 82 out of 100, which ranks 5th out of the 47 states with possible ratings.

**Fact:** Fiscal effort: 3.71 percent of gross state product versus 3.13 percent U.S. average

> New York effort 3.71% U.S. average effort 3.13%

**Fact:** Equal opportunity gap -150.6 points, ranked 47th of 47

> NY’s opportunity gap of -150.6 points is ranked #47 out of 47 (#1=most equal).

**Fact:** Share of revenue from state sources 39.5 percent versus 44.7 percent; enrollment 2,532,888

> Percent revenue from state sources 39.5 44.7

**Fact:** Caution on New York results

> We also recommend that New York results be interpreted with particular caution (see SID users’ guide for more information).


### A26. NYS Assembly 2026-2027 Budget Information, Enacted Budget page

- Type: agency document
- Issuer: New York State Assembly
- Date: Page as displayed 2026-12-20
- URL: https://assembly.state.ny.us/2026budget/?sec=enacted
- Accessed: 2026-12-20
- Pinpoint: Enacted Budget list
- File: a-assembly-enacted-budget-page-2026.txt

**Fact:** The enacted education article VII bill is A10006-C/S9006-C

> Education, Labor and Family Assistance (ELFA) (A10006-C/S9006-C)


---

## Summary tables (built from the quotes above; no new facts)

### Statewide figures

| Measure | 2026-27 | 2025-26 | Source |
|---|---|---|---|
| Foundation Aid, NYSED estimated total | $27,386.0 million | $26,356.0 million | A18, A19 |
| Foundation Aid change | $1.03 billion increase | $1.43 billion increase | A18, A19 |
| Foundation amount, CPI change, adjusted amount before RCI and PNI | $8,273 x 1.027 = $8,496 | $8,040 x 1.029 = $8,273 | A18 Appendix D, A19, A20 |
| Local tax factor | 0.0134 | 0.0140 | A18, A19 |
| Statewide average AGI per TWFPU (income wealth index divisor) | $391,500 | not collected | A18 |
| Total school aid, press releases | $39 billion, up $1.7 billion | not stated as a total | A21, A22 |
| General Support for Public Schools (Assembly mid-year) | $39.6 billion, of which $39.1 billion through computerized formulas | not stated; increase "approximately $1.85 billion" | A23 |
| Total School Aid, state operating funds, state fiscal year (OSC) | $39,100 million (SFY 2027) | $37,114 million (SFY 2026) | A24 |
| Reimbursable aids (Assembly Table 14) | $10,232,049,329 | $10,015,778,884 | A23 |
| Building aid (NYSED estimate) | $3,600.9 million | $3,445.9 million | A18, A19 |
| Transportation aid including summer | $2,770.5 million | $2,563.1 million | A18, A19 |
| BOCES aid | $1,499.6 million | $1,336.1 million | A18, A19 |
| Public high cost excess cost aid | $645.0 million | $639.6 million | A18, A19 |
| Public excess cost set-aside inside Foundation Aid | $3,664.8 million | $3,558.5 million | A18, A19 |
| Private excess cost aid | $544.5 million | $521.5 million | A18, A19 |
| Special services aid, Big Five and non-components | $312.1 million | $304.9 million | A18, A19 |
| High tax aid | $223.3 million | $223.3 million | A18, A19 |
| Charter school transitional aid | $76.0 million | $84.4 million | A18, A19 |
| Universal prekindergarten | $1,501.3 million in the handbook section; $1.63 billion in the handbook summary | not collected | A18 |

### The other aids (trigger, calculation, subdivision, funded for 2026-27)

| Aid | Trigger | Calculation | Code | 2026-27 |
|---|---|---|---|---|
| Building aid | Approved capital outlay and debt service on approved projects | Approved expenditures (assumed amortization) x building aid ratio (1 - 0.51 x wealth ratio, not below 0); extra up to 0.1 for projects approved from July 1, 1998; caps 0.98 high need, 0.95 other | 3602(3)(e), (6) | Funded, $3,600.9M (A6, A18) |
| Transportation aid | Approved transportation expense | Lesser of 90 percent or state share; state share = highest of three ratios plus sparsity adjustment, not below 6.5 percent | 3602(7) | Funded, $2,770.5M plus $134.2M capital (A7, A18) |
| Public high cost excess cost aid | Student with disability whose cost exceeds the lesser of $10,000 or four times expense per pupil | Excess cost aid ratio (1 - 0.51 x combined wealth ratio, minimum 0.25) x cost above three times expense per pupil | 3602(5) | Funded, $645.0M (A5, A18) |
| Public excess cost set-aside | Every district | Part of foundation aid set aside: 2006-07 base x (1 + CPI growth) | 3602(4)(c) | In force, $3,664.8M (A4, A18) |
| Supplemental public excess cost aid | Frozen formula | Fixed at 2008-09 amounts | 3602(5-a) | Funded, $4.3M (A5, A18) |
| Private excess cost aid | Student placed in approved private or state school | Tuition above a basic contribution x (1 - 0.15 x combined wealth ratio, minimum 0.50) | Educ. Law 4405(3) | Funded, $544.5M (A11, A18, A20) |
| High tax aid | Fixed list of districts | Greater of 2008-09 or 2013-14 amount | 3602(16) | Funded through 2026-27 by statute, $223.3M (A8, A17, A18) |
| Academic enhancement aid | Fixed list | 2020-21 "ACADEMIC ENHANCEMENT" amounts | 3602(12)(i) | Funded through 2026-27 by statute (A8, A17); handbook block $28.3M (A18) |
| Full-day kindergarten conversion | District had half-day or no kindergarten in 1996-97 and base year | Selected foundation aid x increase in full-day enrollment; once per district unless waiver | 3602(9) | Funded, $3.2M (A8, A18) |
| Charter school transitional aid | Charter enrollment above 2 percent of resident enrollment, or payments above 2 percent of general fund; tier 4 above 20 percent | Tiers 1 to 3 at 80, 60, 40 percent of basic tuition x enrollment growth; tier 4 at 80 percent x pupils above 20 percent; greater of tiers 1-3 or tier 4; New York City excluded | 3602(41) | Funded, $76.0M (A8, A18) |
| Charter school facilities aid | New York City charter school leases | 60 percent of approved lease expense | 3602(6-g) | Funded, $177.0M (A6, A18) |
| BOCES aid | District is a BOCES component | BOCES approved cost x higher of eight-mill ratio or 1 - 0.51 x wealth ratio (36 to 90 percent); salary ceiling $40,000 in 2026-27 | Educ. Law 1950(5); 3602(3)(f) | Funded, $1,499.6M (A3, A10, A18) |
| Special services aid | City over 125,000 (the Big Five) or non-component of BOCES | Career education ($4,100 x ratio, grades 9-12), computer administration ($62.30 per pupil), academic improvement ($100 + $1,000/ratio) | 3602(10) | Funded, $312.1M (A8, A18) |
| Textbook aid | Every district | Base-year cost up to $43.25 plus lottery grant per K-12 pupil | Educ. Law 701(6) | Funded, $161.2M (A12, A18) |
| Library materials aid | Every district | Base-year cost up to $6.25 per pupil | Educ. Law 711 | Funded, $17.4M (A13, A18) |
| Software aid | Every district | Base-year cost up to $14.98 per pupil | Educ. Law 751 | Funded, $41.7M (A14, A18) |
| Hardware and technology aid | Every district | Lesser of cost or $24.20 x enrollment x building aid ratio | Educ. Law 753 | Funded, $34.5M (A15, A18) |
| Universal prekindergarten | Districts serving 4-year-olds (mandatory full-day by 2028-29) and 3-year-olds | 4-year-olds: greater of selected foundation aid, $10,000 or 2025-26 average x pupils served; 3-year-olds: prior maximum x maintenance of effort | 3602-e(10) | Funded, $1,501.3M plus $130M expansion (A9, A18, A23) |
| Employment preparation education | District or BOCES serving adults without diploma | Contact hours x aid per hour (statewide average expense per pupil / 1,000, $20.40 in 2026-27) x ratio (minimum 0.40) | 3602(11) | Funded, $96.0M (A8, A18) |
| Reorganization incentive operating aid | Districts that merge | Up to 40 percent of the total foundation aid base for five years, then tapered; total capped at 95 percent of operating expense | 3602(14)(d) | Funded, $4.3M (A8, A18) |
| Reorganization incentive building aid | Districts that merge | Extra share of building aid (30 percent in the handbook) | 3602(14) | Funded, $5.6M (A18) |
| Urban-suburban transfer aid | Voluntary transfer program | Selected foundation aid per excess transfer pupil plus per-pupil differential | 3602(15) | Funded, $9.6M (A8, A18) |
| Shared services aid for non-components | Non-BOCES districts sharing services | As BOCES shared services aid, capped at $25,000,000 | 3602(20) | Statute still in force (A8); no 2026-27 amount found in the handbook text read |
| STAR-related aid | School tax savings under STAR | Reimbursement of exemption savings | RPTL 1306-a; Educ. Law 3609-e | $1,295.0M (A18); treated in Part B |

### Formula differences for New York City and the Big Five

- New York City aid is computed on a citywide basis, not by borough: 3602(4) opening (A4); statewide averages use citywide data, 3602(3)(a)-(b), (d) (A3); adjusted gross income of the city is the sum of the boroughs, 3602(1)(h) (A1).
- High need or resource-capacity districts (a 2007-08 list) multiply the state sharing ratio by 105 percent: 3602(3)(g) (A3, A18).
- Transportation: the third alternative ratio excludes cities of more than one million; Metropolitan Transportation Authority public service transportation costs are not approved expense: 3602(7) (A7, A18).
- Special services aid (career education, computer administration, academic improvement) goes to cities over 125,000, which are the Big Five, and non-components of BOCES: 3602(10) (A8, A18).
- Charter school transitional aid excludes New York City, and the Big Five cannot receive tier 4: 3602(41) (A8, A18). Charter school facilities aid is New York City only: 3602(6-g) (A6).
- Foundation aid set-asides: New York City attendance improvement and dropout prevention ($50.5 million); teacher support set-asides for all five; magnet school set-asides for 21 districts; Contracts for Excellence for 13 districts, including all five (A18). New York City may use foundation aid for afterschool programs through 2028-29: 3602(4)(d) (A4).
- Local revenue: for the Big Five, education revenue comes from the total municipal budget because of constitutional tax limits (A18 introduction). The tax-side detail is Part B.

### Changes to the formula by the two most recent budgets

| Act | Chapter and part | Changes (section of Part A) | Effective |
|---|---|---|---|
| 2025 ELFA, S.3006-C/A.3006-C | Chapter 56 of the Laws of 2025, Part A | Poverty count: economically disadvantaged and SAIPE counts replace lunch and 2000 census counts (sections 2 to 7); ELL weight 0.53 (4-a); tier two ratio 0.616 and maximum sharing ratio 0.93 (8, 9); 1.02 minimum for 2025-26 (10); Westchester regional cost index 1.351 (10-a); BOCES salary ceiling (10-b); career education grade 9 and $4,100 (10-c); charter tier 4 (10-d) | July 1, 2025 (section 28); signed May 9, 2025 |
| 2026 ELFA, S.9006-C/A.10006-C | Chapter 56 of the Laws of 2026, Part A | 1.02 minimum for 2026-27 (2); homeless and foster count at 0.12 each (2-a); ELL weight 0.6 and homeless and foster count added to the extraordinary needs count (2-b); universal prekindergarten rewritten, section 3602-ee repealed (5, 7); academic enhancement and high tax aid extended to 2026-27 (8, 9) | July 1, 2026 (section 27); signed May 28, 2026 |

---

## Not found / conflicts

**Blocked, not requested.** www.budget.ny.gov resets connections and was not requested. These addresses appeared in search results and the owner can open them by hand: https://www.budget.ny.gov/pubs/archive/fy27/ex/local/school/2627schoolaid.pdf (executive budget description of school aid, which is the proposal, not the enacted law); https://www.budget.ny.gov/pubs/archive/fy27/en/fy27fp-en-myu.pdf (Division of the Budget enacted financial plan mid-year update, the source of the state's own school-year total); https://www.budget.ny.gov/pubs/archive/fy27/ex/artvii/elfa-memo.pdf (executive memorandum in support of the education article VII bill). No figure in this packet comes from these.

**Not found.**
- A single statewide 2026-27 total printed in an official NYSED document. The 2026-27 handbook gives each aid category but no grand total in the text read. The $39 billion, $39.1 billion and $39.6 billion figures come from the Assembly, Senate and Comptroller (A21 to A24).
- The 2025-26 total school aid figure and 2025-26 universal prekindergarten, employment preparation, library and software totals. Only the categories listed in the first table were collected for the year-earlier column.
- Foundation Aid totals and rules for 2022-23, 2023-24 and 2024-25 as enacted. The current statute no longer prints the 2023-24 and 2024-25 minimum-increase text (it shows only the 2024-25 deemed CPI of 2.8 percent and the 0.91 sharing ratio cap). The 2024 act (chapter 56 of the laws of 2024) was not read.
- A dollar figure for the foundation amount in the statute. Section 3602(4)(a)(1) defines it by method only; the dollars come from A18 Appendix D, A19 and A20.
- Subdivision 7 of Education Law 4405, which 4405(3)(a) cites for the excess cost aid ratio. The saved page ends at subdivision 6. The private excess cost ratio is from A18 and A20 only.
- The session-law text of chapter 56 of the laws of 2025 and of 2026 as printed by the state. The Part A section numbers come from the bill pages (A16, A17), which show "signed chap.56" for both years. The two chapters carry the same number in different years; the bill pages and the "chapter 56 of the laws of 2025" citations inside the 2026 bill agree with this, but the session-law volumes were not opened.
- 3602 subdivisions 6-a to 6-f and 6-h to 6-i (building aid for joint facilities, metal detectors, building condition surveys, water testing, energy) were not read in full. Subdivisions 17 (gap elimination adjustment) and 19 (pandemic adjustment) were not read beyond their headings; subdivision 19 is limited to 2020-21.
- Whether subdivision 20 shared services aid has a 2026-27 appropriation; the handbook text read has no section for it.
- The statute's dollar figure for academic enhancement aid by district (it points to a 2020-21 data file, "SA202-1").

**Conflicts and printing errors in the sources.**
- The 2026-27 handbook prints "For the 2025-26 aid year, the AFA before districts' RCI or PNI is applied = $8,273 x 1.027 = $8,496." and a heading "PAYABLE FOUNDATION AID CALCULATION FOR THE 2025-26 SCHOOL YEAR" over text that describes 2026-27. Its Appendix D and the Assembly run (A20) put 2026-27 at $8,273 x 1.027 = $8,496, and the 2025-26 handbook (A19) puts 2025-26 at $8,040 x 1.029 = $8,273. Treat $8,496 as the 2026-27 figure.
- The handbook prints preschool special education as "$1265 Billion" (A18). The 2025-26 handbook prints "$1.092 Billion" for a similar line. The amount is not used here.
- Universal prekindergarten: $1.63 billion in the handbook summary, $1,501.3 million in the handbook section, $1.6 billion in the Senate release (A22), "$1.5 billion" plus a separate $130 million in the Assembly update (A23). The sources count the $130 million expansion differently.
- Charter school transitional aid tier 3: the statute (A8) and the Assembly run (A20) say 40 percent of basic tuition; the handbook formula (A18) prints 0.60 for tier 3. The statute controls.
- Total school aid increase: $1.7 billion (Assembly release, A21) against "approximately $1.85 billion" (Assembly mid-year, A23). The two documents appear to measure different bases.
- Foundation Aid share: 70.2 percent of "General Support for Public Schools" in the 2026-27 handbook against 71.0 percent of "total State Aid" in the 2025-26 handbook. The denominators differ.
- The 2026-27 handbook says the Foundation Aid increase is $1.03 billion; the Assembly and Senate releases say "$1 billion" or "1.0 billion". Rounding only.
- The 2026-27 handbook section on academic enhancement prints the seven-district $28.3 million list above the heading "W. ACADEMIC ENHANCEMENT" (A18); which heading it belongs to is unclear from the text. The statute (A8) is clear that subdivision 12 aid is a fixed per-district amount through 2026-27.
- The Shanker profile (A25) covers 2022-23 data and is secondary; its own notes advise caution with New York results.

---

# New York source packet, Part B: local revenue and reform legislation

Researcher: source-researcher (Part B). Accessed 2026-12-20. No page text is drafted here. Parts A (formula and current figures) and C (court cases) are separate files.

## How these sources were retrieved

- Plain `curl` requests only, with curl's default user agent: no browser headers, proxies, archives or fetch services. A first request with a custom user agent string was answered by a Cloudflare challenge page at nysenate.gov; it was repeated with the default agent and returned the statute text. No challenge page was solved or bypassed.
- Statutes are the nysenate.gov Open Legislation text displayed on 2026-12-20. These pages print the text but not a session-law history line; enacting chapters are therefore sourced separately (B6, B7, B8, B27, B28).
- Blocked sites were not requested or worked around: www.budget.ny.gov (connection resets, per the caller's test), www.nycourts.gov, www.oms.nysed.gov/faru. The legislation.nysenate.gov API was not used. Bill pages on www.nysenate.gov were opened as ordinary web pages.
- PDF pinpoints are PDF page numbers (the page counter in the saved text). For the Rockefeller report, the printed page is the PDF page minus 2.
- `File:` names the text in `research/new-york/source-text/` that each quote was checked against. Files whose names end in `-excerpt.txt` hold a header naming their source URL and a copy of the relevant passage taken from the page.

## Cautions for drafting

- **Two fiscal calendars.** The school-year 2026-27 tax cap row in the Comptroller table is the fiscal year beginning July 1, 2026 (B9). The statute defines the school-district inflation factor on a January-first basis (B3); the factor is the 1.0200 ceiling under either (see conflicts).
- **Struck language.** The Part NNN excerpt (B7) prints deleted words in square brackets. Those words are not law.
- **Secondary and one-house sources.** B29 (Rockefeller Institute) and B45 (USAFacts) are secondary. B38 is the Assembly one-house budget proposal, not enacted law.
- **NYC cap status.** The Education Law cap (2023-a) excludes any city school district of 125,000 or more; the General Municipal Law cap (3-c) excludes New York City and its counties but covers Buffalo, Rochester, Syracuse and Yonkers as cities (B4, B5).

# 1. How school districts raise local revenue

### B1. Education Law 2022, vote on school district budgets

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/2022
- Accessed: 2026-12-20
- Pinpoint: Education Law § 2022, subds. 1, 4, 5
- File: b-edn-2022.txt

**Fact:** § 2022(1) — Budget vote in common, union free, central and central high school districts, third Tuesday in May

> the election of trustees or members of the board of education, and the vote upon the appropriation of the necessary funds to meet the estimated expenditures, in any common school district, union free school district, central school district or central high school district shall be held at the annual meeting and election on the third Tuesday in May,

**Fact:** § 2022(1) — Budget hearing and proposed budget; which district types the section covers

> The sole trustee, board of trustees or board of education of every common, union free, central or central high school district and every city school district to which this article applies shall hold a budget hearing not less than seven nor more than fourteen days prior to the annual meeting and election or special district meeting at which a school budget vote will occur, and shall prepare and present to the voters at such budget hearing a proposed school district budget for the ensuing school year.

**Fact:** § 2022(4) — A budget may go to voters no more than twice

> Notwithstanding any other provision of law to the contrary, the school district budget for any school year, or any part of such budget or any propositions involving the expenditure of money for such school year shall not be submitted for a vote of the qualified voters more than twice.

**Fact:** § 2022(5) — After a second failure the board levies a tax under the contingency-budget sections

> If the qualified voters fail to approve the proposed school district budget upon resubmission or upon a determination not to resubmit for a second vote pursuant to subdivision four of this section, the sole trustee, trustees or board of education, after applying thereto the public school moneys and other moneys received or to be received for that purpose, shall levy a tax for the sum necessary for teachers' salaries and other ordinary contingent expenses in accordance with the provisions of this subdivision and sections two thousand twenty-three and two thousand twenty-three-a of this article.

### B2. Education Law 2023, contingency budget

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/2023
- Accessed: 2026-12-20
- Pinpoint: Education Law § 2023, subd. 1
- File: b-edn-2023.txt

**Fact:** § 2023(1) — Contingency budget and tax levy when voters do not approve a budget

> If the qualified voters shall neglect or refuse to vote the sum estimated necessary for teachers' salaries, after applying thereto the public school moneys, and other moneys received or to be received for that purpose, or if they shall neglect or refuse to vote the sum estimated necessary for ordinary contingent expenses, including the purchase of library books and other instructional materials associated with a library and expenses incurred for interschool athletics, field trips and other extracurricular activities and the expenses for cafeteria or restaurant services, the sole trustee, board of trustees, or board of education shall adopt a contingency budget including such expenses and shall levy a tax, subject to the restrictions as set forth in subdivision four of this section and subdivision eight of section two thousand twenty-three-a of this part, for the same, in like manner as if the same had been voted by the qualified voters, subject to the limitations contained in subdivisions three and four of this section.

### B12. Education Law 2, subdivision 16, city school district

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/2
- Accessed: 2026-12-20
- Pinpoint: Education Law § 2(16)(a)
- File: b-edn-2.txt

**Fact:** § 2(16)(a) — Definition of a city school district (by condition on January 1, 1950)

> 16. City school district. a. The following school districts are hereby designated and declared to be city school districts: (1) Any school district coterminous with a city on January first, nineteen hundred fifty; (2) any school district part of which was without and part of which was within a city on January first, nineteen hundred fifty, and which then contained the whole or the greater portion of the children of the city between birth and eighteen years of age, as shown by the school census; and (3) any school district wholly within, but not coterminous with, a city on January first, nineteen hundred fifty, and which then contained the greater portion of the children of the city between birth and eighteen years of age, as shown by the school census.

### B13. Education Law 2501, application of article 51 (small city districts)

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/2501
- Accessed: 2026-12-20
- Pinpoint: Education Law § 2501
- File: b-edn-2501.txt

**Fact:** § 2501 — Article 51 applies to city school districts of cities under 125,000

> This article shall apply to the school district of each city which according to the latest federal census has less than one hundred twenty-five thousand inhabitants.

### B14. Education Law 1801, central school districts

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/1801
- Accessed: 2026-12-20
- Pinpoint: Education Law § 1801, subd. 1
- File: b-edn-1801.txt

**Fact:** § 1801(1) — Commissioner lays out central school districts

> The commissioner of education is hereby authorized and empowered to lay out central school districts for the establishment of central schools to give instruction in elementary or elementary and high school subjects and to fix, determine and define the boundaries of said districts as hereinafter provided.

### B15. Education Law 1701, union free school district boards

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/1701
- Accessed: 2026-12-20
- Pinpoint: Education Law § 1701
- File: b-edn-1701.txt

**Fact:** § 1701 — Board of each union free school district is a body corporate

> The board of education of each union free school district is hereby created a body corporate and it shall, at its first meeting and at each annual meeting thereafter, elect one of its members president.

# 2. The property tax levy cap

### B3. Education Law 2023-a, limitations upon school district tax levies

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20 (nysenate.gov shows "most recent revision (from 2019-04-19)")
- URL: https://www.nysenate.gov/legislation/laws/EDN/2023-A
- Accessed: 2026-12-20
- Pinpoint: Education Law § 2023-a, subds. 1, 2, 2-a, 3, 6, 7, 8, 9
- File: b-edn-2023-a.txt

**Fact:** § 2023-a(1) — The cap applies to school districts except city districts of cities of 125,000 or more

> Unless otherwise provided by law, the amount of taxes that may be levied by or on behalf of any school district, other than a city school district of a city with one hundred twenty-five thousand inhabitants or more, shall not exceed the tax levy limit established pursuant to this section, not including any tax levy necessary to support the expenditures pursuant to subparagraphs (i) through (iv) of paragraph i of subdivision two of this section.

**Fact:** § 2023-a(2)(h) — "School district" as used in the cap

> "School district" means a common school district, union free school district, central school district, central high school district or a city school district in a city with less than one hundred twenty-five thousand inhabitants.

**Fact:** § 2023-a(2)(a) — Allowable levy growth factor: lesser of 1.02 or 1 plus inflation, never below 1

> "Allowable levy growth factor" shall be the lesser of: (i) one and two one-hundredths; or (ii) the sum of one plus the inflation factor; provided, however, that in no case shall the levy growth factor be less than one.

**Fact:** § 2023-a(2)(f) — Inflation factor (school districts)

> "Inflation factor" means the quotient of: (i) the average of the national consumer price indexes determined by the United States department of labor for the twelve-month period preceding January first of the current year minus the average of the national consumer price indexes determined by the United States department of labor for the twelve-month period preceding January first of the prior year, divided by: (ii) the average of the national consumer price indexes determined by the United States department of labor for the twelve-month period preceding January first of the prior year, with the result expressed as a decimal to four places.

**Fact:** § 2023-a(2)(b) — Available carryover, up to 1.5 percent

> "Available carryover" means the amount by which the tax levy for the prior school year was below the applicable tax levy limit for such school year, if any, but no more than an amount that equals one and one-half percent of the tax levy limit for such school year.

**Fact:** § 2023-a(2)(i) — Exclusions from the tax levy limit

> "Tax levy limit" means the amount of taxes a school district is authorized to levy pursuant to this section, provided, however, that the tax levy limit shall not include the following: (i) a tax levy necessary for expenditures resulting from court orders or judgments against the school district arising out of tort actions for any amount that exceeds five percent of the total tax levied in the prior school year; (ii) in years in which the system average actuarial contribution rate of the New York state and local employees' retirement system, as defined by paragraph ten of subdivision a of section nineteen-a of the retirement and social security law, increases by more than two percentage points from the previous year, a tax levy necessary for expenditures for the coming fiscal year for school district employer contributions to the New York state and local employees' retirement system caused by growth in the system average actuarial contribution rate minus two percentage points; (iii) in years in which the normal contribution rate of the New York state teachers' retirement system, as defined by paragraph a of subdivision two of section five hundred seventeen of this chapter, increases by more than two percentage points from the previous year, a tax levy necessary for expenditures for the coming fiscal year for school district employer contributions to the New York state teachers' retirement system caused by growth in the normal contribution rate minus two percentage points; and (iv) a capital tax levy.

**Fact:** § 2023-a(2-a)(c) — Tax base growth factor equals one plus a positive quantity change factor; none if negative

> c. After determining the quantity change factor for a school district, the commissioner of taxation and finance shall proceed as follows: (i) If the quantity change factor is negative, the commissioner of taxation and finance shall not determine a tax base growth factor for the school district. (ii) If the quantity change factor is positive, the commissioner of taxation and finance shall determine a tax base growth factor for the school district which is equal to one plus the quantity change factor.

**Fact:** § 2023-a(3)(a) — Computation of the tax levy limit

> a. Each school district shall calculate the tax levy limit for each school year which shall be determined as follows: (1) Ascertain the total amount of taxes levied for the prior school year. (2) Multiply the result by the tax base growth factor, if any. (3) Add any payments in lieu of taxes that were receivable in the prior school year. (4) Subtract the tax levy necessary to support the expenditures pursuant to subparagraphs (i) and (iv) of paragraph i of subdivision two of this section for the prior school year, if any. (5) Multiply the result by the allowable levy growth factor. (6) Subtract any payments in lieu of taxes receivable in the coming fiscal year. (7) Add the available carryover, if any.

**Fact:** § 2023-a(3)(b) — Filing of the data by March 1

> b. On or before March first of each year, any school district subject to the provisions of this section shall submit to the state comptroller, the commissioner, and the commissioner of taxation and finance, in a form and manner prescribed by the state comptroller, any information necessary for the calculation of the tax levy limit; and the school district's determination of the tax levy limit pursuant to this section shall be subject to review by the commissioner and the commissioner of taxation and finance.

**Fact:** § 2023-a(6)(a) — Override: 60 percent of votes cast

> 6. (a) Notwithstanding any other provision of law to the contrary, in the event the trustee, trustees or board of education of a school district that is subject to the provisions of this section proposes a budget that will require a tax levy that exceeds the tax levy limit for the corresponding school year, not including any levy necessary to support the expenditures pursuant to subparagraphs (i) through (iv) of paragraph i of subdivision two of this section, then such budget shall be approved if sixty percent of the votes cast thereon are in the affirmative.

**Fact:** § 2023-a(6)(b) — Ballot statement required

> (b) Where the trustee, trustees or board of education proposes a budget subject to the requirements of paragraph (a) of this subdivision, the ballot for such budget shall include the following statement in substantially the same form: "Adoption of this budget requires a tax levy increase of which exceeds the statutory tax levy increase limit of for this school fiscal year and therefore exceeds the state tax cap and must be approved by sixty percent of the qualified voters present and voting."

**Fact:** § 2023-a(7) — If the budget fails: adopt a final budget or resubmit; a second defeat forces a final budget

> 7. In the event that the original proposed budget is not approved by the voters, the sole trustee, trustees or board of education may adopt a final budget pursuant to subdivision eight of this section or resubmit to the voters the original or a revised budget at a special district meeting in accordance with subdivision three of section two thousand seven of this part. Upon one defeat of such resubmitted budget, the sole trustee, trustees or board of education shall adopt a final budget pursuant to subdivision eight of this section.

**Fact:** § 2023-a(8) — After a failed resubmission the levy may be no greater than the prior year's

> 8. Notwithstanding any other provision of law to the contrary, if the qualified voters fail to approve the proposed school district budget upon resubmission or upon a determination not to resubmit for a second vote pursuant to subdivision seven of this section, the sole trustee, trustees or board of education shall levy a tax no greater than the tax that was levied for the prior school year.

**Fact:** § 2023-a(9) — Separate propositions that would exceed the cap also need 60 percent

> 9. Nothing in this section shall preclude the trustee, trustees, or board of education of a school district, in their discretion, from submitting additional items of expenditures to the voters for approval as separate propositions or the voters from submitting propositions pursuant to sections two thousand eight and two thousand thirty-five of this part; provided however, except in the case of a proposition submitted for any expenditure contained within subparagraphs (i) through (iv) of paragraph i of subdivision two of this section, if any proposition, or propositions collectively that are subject to a vote on the same date, would require an expenditure of money that would require a tax levy and would result in the tax levy limit being exceeded for the corresponding school year then such proposition shall be approved if sixty percent of the votes cast thereon are in the affirmative.

### B4. General Municipal Law 3-c, limit upon real property tax levies by local governments

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/GMU/3-C
- Accessed: 2026-12-20
- Pinpoint: General Municipal Law § 3-c, subds. 1, 2(e), 2(h), 3(a), 5
- File: b-gmu-3-c.txt

**Fact:** § 3-c(1) — Applies to local governments other than the City of New York and its counties

> 1. Unless otherwise provided by law, the amount of real property taxes that may be levied by or on behalf of any local government, other than the city of New York and the counties contained therein, shall not exceed the tax levy limit established pursuant to this section.

**Fact:** § 3-c(2)(e) — "Local government" includes cities, but not New York City

> (e) "Local government" means a county, city, town, village, fire district, or special district including but not limited to a district created pursuant to article twelve or twelve-A, or governed by article thirteen of the town law, or created pursuant to article five-A, five-B or five-D of the county law, chapter five hundred sixteen of the laws of nineteen hundred twenty-eight, or chapter two hundred seventy-three of the laws of nineteen hundred thirty-nine, and shall include town improvements provided pursuant to articles three-A and twelve-C of the town law but shall not include the city of New York or the counties contained therein.

**Fact:** § 3-c(2)(h) — "Taxes" include charges for municipal or school district purposes

> (h) "Tax" or "taxes" shall include (i) a charge imposed upon real property by or on behalf of a county, city, town, village or school district for municipal or school district purposes, and (ii) special ad valorem levies and special assessments as defined in subdivisions fourteen and fifteen of section one hundred two of the real property tax law.

**Fact:** § 3-c(3)(a) — No budget above the limit; levy for fiscal years beginning in 2012

> 3. (a) Subject to the provisions of subdivision five of this section, beginning with the fiscal year that begins in two thousand twelve, no local government shall adopt a budget that requires a tax levy that is greater than the tax levy limit for the coming fiscal year. Provided however the tax levy limit shall not prohibit a levy necessary to support the expenditures pursuant to subparagraphs (i) through (iv) of paragraph (g) of subdivision two of this section.

**Fact:** § 3-c(5) — Override by local law passed by 60 percent of the governing body

> 5. A local government may adopt a budget that requires a tax levy that is greater than the tax levy limit for the coming fiscal year, not including any levy necessary to support the expenditures pursuant to subparagraphs (i) through (iv) of paragraph g of subdivision two of this section, only if the governing body of such local government first enacts, by a vote of sixty percent of the total voting power of such body, a local law to override such limit for such coming fiscal year only, or in the case of a district or fire district, a resolution, approved by a vote of sixty percent of the total voting power of such body, to override such limit for such coming fiscal year only.

### B5. OSC, Property Tax Cap: Summary of the Legislation

- Type: agency document
- Issuer: Office of the New York State Comptroller, Division of Local Government and School Accountability
- Date: undated (file path dated 2019-02)
- URL: https://www.osc.ny.gov/sites/default/files/local-government/documents/pdf/2019-02/legislationsummary.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pp. 1-2
- File: b-osc-tax-cap-summary.txt
- Note: Linked from the Comptroller's school district tax cap page.

**Fact:** PDF p. 1 — Chapter 97 of 2011 and the Big Five exclusion

> Chapter 97 of the Laws of 2011 established a tax levy limit (generally referred to as the tax cap) that affects all local governments (including counties, cities, towns, villages and fire districts) and school districts in New York State except New York City and the “Big Five” dependent city school districts (New York City, Yonkers, Buffalo, Rochester, and Syracuse).1

**Fact:** PDF p. 1 — Footnote 1 — The four cities other than New York City are subject through their own levy

> 1 The cities of Yonkers, Buffalo, Rochester and Syracuse, each levy a property tax on behalf of their dependent school districts. These cities are subject to the legislation.

**Fact:** PDF p. 2 — How school districts override and what follows a defeat

> School districts may override the tax levy limit by presenting to the voters a budget that requires a tax levy that exceeds the statutory limit. However, that budget must be approved by a 60 percent of the votes cast. If that budget does not pass, the school board may adopt a final budget with no growth in the tax levy from the prior year or resubmit the original or a revised budget. If a resubmitted budget is defeated, the district must adopt a final budget with a tax levy that is no greater than the levy of the prior year. Districts may also pass separate referenda on individual programs which, if they cause the levy to go over the cap, would each need to receive a 60 percent vote to pass.

### B6. Laws of New York, 2011, chapter 97, part A (property tax levy limit)

- Type: public act
- Issuer: New York State Legislature (copy posted by the Office of the State Comptroller)
- Date: Became law June 24, 2011
- URL: https://www.osc.ny.gov/sites/default/files/local-government/documents/pdf/2019-02/parta-chapter97.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pp. 1-2 (title and approval line), p. 20-21 (section 13, effective date and sunset)
- File: b-osc-parta-chapter97.txt
- Note: This is the 2011 text. The sunset language quoted in section 13 was later amended (B7).

**Fact:** PDF p. 1 — Title of Part A

> AN ACT to amend the general municipal law and the education law, in relation to establishing limits upon school district and local government tax levies; and providing for the repeal of such provisions upon expiration thereof (Part A);

**Fact:** PDF p. 2 — Approval date

> Became a law June 24, 2011, with the approval of the Governor.

**Fact:** PDF p. 20 — Section 13 (2011 text) — Cap sections apply to 2012-13 school budgets and later; sunset tied to rent-regulation emergency

> § 13. This act shall take effect immediately; provided, however, that sections two through eleven of this act shall take effect July 1, 2011 and shall first apply to school

**Fact:** PDF p. 21 — Section 13 (2011 text) — Original minimum life to June 15, 2016

> provided, further, that this act shall remain in full force and effect at a minimum until and including June 15, 2016 and shall remain in effect thereafter only so long as the public emergency requiring the regulation and control of residential rents and evictions

### B7. Laws of New York, 2019, chapter 59 (S.1509-C / A.2009-C), part NNN

- Type: public act (bill text as printed on the Senate site)
- Issuer: New York State Legislature (nysenate.gov, Senate Bill S1509C, 2019-2020 session)
- Date: Signed April 12, 2019 as chapter 59 (see B8)
- URL: https://www.nysenate.gov/legislation/bills/2019/S1509/amendment/C
- Accessed: 2026-12-20
- Pinpoint: Part NNN, section 1
- File: b-ch59-2019-part-nnn-excerpt.txt
- Note: Excerpt copied from the bill page. Matter in square brackets is deleted. The bill page does not itself print the chapter number; B8 is the official listing that gives it.

**Fact:** Print convention — bracketed matter is old law omitted

> EXPLANATION--Matter in ITALICS (underscored) is new; matter in brackets [ ] is old law to be omitted.

**Fact:** Part NNN § 1 — Amends section 13 of part A of chapter 97 of 2011

> Section 13 of part A of chapter 97 of the laws of 2011, amending the general municipal law and the education law relating to establishing limits upon school district and local government tax levies, as amended by section 18 of part A of chapter 20 of the laws of 2015, is amended to read as follows:

**Fact:** Part NNN § 1 — The rent-regulation sunset language is placed in brackets (struck)

> § 13. This act shall take effect immediately[; provided, however, that sections two through eleven of this act shall take effect July 1, 2011

**Fact:** Part NNN § 1 — Closing bracket of the struck language, ending the dependence on the rent laws

> provided, further, that this act shall remain in full force and effect at a minimum until and including June 15, 2020 and shall remain in effect thereafter only so long as the public emergency requir- ing the regulation and control of residential rents and evictions and all such laws providing for such regulation and control continue as provided in subdivision 3 of section 1 of the local emergency rent control act, sections 26-501, 26-502 and 26-520 of the administrative code of the city of New York, section 17 of chapter 576 of the laws of 1974 and subdivision 2 of section 1 of chapter 274 of the laws of 1946 constituting the emergency housing rent control law, and section 10 of chapter 555 of the laws of 1982, amending the general business law and the administrative code of the city of New York relating to conversions of residential property to cooperative or condominium ownership in the city of New York as such laws are continued by chapter 93 of the laws of 2011 and as such sections are amended from time to time].

**Fact:** Part NNN § 2 — Effective immediately

> § 2. This act shall take effect immediately.

### B8. NYS Tax Department, 2019 property tax-related legislation

- Type: agency document
- Issuer: New York State Department of Taxation and Finance
- Date: updated listing, accessed 2026-12-20
- URL: https://www.tax.ny.gov/research/property/legal/legis/19bills.htm
- Accessed: 2026-12-20
- Pinpoint: Budget bills table, first row
- File: b-tax-2019-legislation.txt

**Fact:** Chapter 59 of 2019 makes the Property Tax Cap permanent (Parts I, J, AA, LL, MM, OO, PP, QQ, RR, SS, TT and NNN); signed April 12

> Includes several STAR related provisions, equalization related provisions, RPT admin. efficiency provisions, mobile home park reporting changes, co-op info sharing, energy exemp. amds. on State properties, and also makes the Property Tax Cap permanent (see Parts I, J, AA, LL, MM, OO, PP, QQ, RR, SS, TT and NNN) | S.1509-c | Budget Bill | Passed Senate 3/31 | Signed 4/12 Ch. 59

### B9. OSC, Inflation and Allowable Levy Growth Factors (December 2026)

- Type: agency document
- Issuer: Office of the New York State Comptroller, Division of Local Government and School Accountability
- Date: December 2026
- URL: https://www.osc.ny.gov/files/local-government/property-tax-cap/pdf/inflation-and-allowable-levy-growth-factors.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF p. 1
- File: b-osc-levy-growth-factors.txt
- Note: Current factors. The "Jul 1 - Jun 30" row is the row for fiscal years beginning July 1, the school-district fiscal year. Columns are by calendar year in which the fiscal year begins.

**Fact:** PDF p. 1 — Column headings and the January 1 - December 31 row (2024 to 2027)

> Jan 1 - Dec 31 2024 Inflation Factor 6.26% 2024 Allowable Levy Growth Factor 1.0200 2025 Inflation Factor 3.30% 2025 Allowable Levy Growth Factor 1.0200 2026 Inflation Factor 2.64% 2026 Allowable Levy Growth Factor 1.0200 2027 Inflation Factor 3.13%1 2027 Allowable Levy Growth Factor 1.0200

**Fact:** PDF p. 1 — Row for fiscal years beginning July 1: 2026 inflation 2.63%, allowable levy growth factor 1.0200; 2027 not yet published

> Jul 1 - Jun 30 4.12% 1.0200 2.95% 1.0200 2.63%1 1.0200 Coming January 2027

**Fact:** PDF p. 1 — Footnote 1 — October 2025 CPI not available

> 1 The calculation excludes October 2025 since there was no CPI data available from the U.S. Bureau of Labor Statistics.

**Fact:** PDF p. 1 — Rule for the allowable levy growth factor

> As defined in law, the allowable levy growth factor is the lesser of one plus the inflation factor or one and two-one-hundredths. For periods where the inflation factor is less than 2 percent, the allowable levy growth factor is equal to one plus the inflation factor.

**Fact:** PDF p. 1 — Publication date

> osc.ny.gov • Division of Local Government and School Accountability • December 2026

### B10a. OSC, What is the Real Property Tax Cap?

- Type: agency document
- Issuer: Office of the New York State Comptroller
- Date: accessed 2026-12-20
- URL: https://www.osc.ny.gov/local-government/property-tax-cap/what-real-property-tax-cap
- Accessed: 2026-12-20
- Pinpoint: web page
- File: b-osc-what-is-cap.txt

**Fact:** What the cap limits

> With some exceptions, the State’s Property Tax Cap limits the amount local governments and most school districts can increase the tax levy (the total amount of property taxes billed) to the lower of two percent or the rate of inflation. (Individual property tax bills are based on various factors, and they may increase more than two percent.)

**Fact:** Who must report; New York City excluded; overrides

> Local governments, libraries, schools (except New York City) and fire districts must report to OSC: the information necessary to calculate their tax levy limit; and whether they plan to stay within the Tax Cap. Local government boards must pass a local law or resolution by at least a 60 percent vote to override the Tax Cap. Voters in school districts can override the cap with a 60% vote.

### B10b. OSC, Real Property Tax Cap Information - Glossary

- Type: agency document
- Issuer: Office of the New York State Comptroller
- Date: accessed 2026-12-20
- URL: https://www.osc.ny.gov/local-government/property-tax-cap/real-property-tax-cap-information-glossary
- Accessed: 2026-12-20
- Pinpoint: web page
- File: b-osc-cap-glossary.txt

**Fact:** Levy limit override defined

> Levy Limit Override - A local government can override the levy limit by enacting a local law (by a 60 percent vote of the governing body, or in the case of school districts, 60 percent popular vote) allowing raising taxes more than the allowable levy growth factor.

**Fact:** Carryover defined

> Carryover – See “Carryover”. Carryover - Amount by which the tax levy for the prior fiscal year was below the tax levy limit for that year, but not more than 1.5% of that limit. (Starts in second year of limit.

### B11. OSC, Increase in Planned Tax Cap Overrides Suggests Growing Fiscal Pressure

- Type: agency document
- Issuer: Office of the New York State Comptroller
- Date: August 2026
- URL: https://www.osc.ny.gov/files/local-government/publications/pdf/planned-tax-cap-overrides.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF p. 1
- File: b-osc-planned-cap-overrides.txt

**Fact:** PDF p. 1 — Cap enacted 2011; override thresholds; New York City not subject

> The tax cap, enacted in 2011, generally restricts the growth of property tax levies for municipalities, school districts and fire districts to the lesser of 2 percent or the rate of inflation, with certain exceptions.4 Municipalities can pass a local law and fire districts can pass a local resolution to override the tax cap, which requires approval by at least 60 percent of their respective governing boards. School districts have a higher threshold, as overrides require a ballot proposition indicating that the budget includes a tax levy that exceeds the tax cap, and at least 60 percent voter approval of the district’s proposed budget.

**Fact:** PDF p. 1 — New York City excluded from the report because not subject to the cap

> New York City is excluded from this report because it is not subject to the tax cap.

**Fact:** PDF p. 1 — School districts reporting a slight increase in planned overrides

> Even school districts, for whom overrides are more difficult, are reporting a slight increase.

# 3. The Big Five city districts

### B16. Education Law 2576, annual estimate

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20 (two versions of subdivision 5 are printed: until June 30, 2028 and from June 30, 2028)
- URL: https://www.nysenate.gov/legislation/laws/EDN/2576
- Accessed: 2026-12-20
- Pinpoint: Education Law § 2576, subds. 1, 2, 4, 5, 5-a, 5-b
- File: b-edn-2576.txt

**Fact:** § 2576(1) — Boards of education in cities under 1 million file an estimate like other city departments

> The board of education in each city having a population of less than one million shall prepare annually an itemized estimate for the current or ensuing fiscal year of such sum of money as it may deem necessary for the purposes stated in this section, after crediting thereto the amount anticipated in the next apportionment of school funds from the state and the estimated amount to be received from all other sources. Such itemized estimate in such cities shall be filed at such times and in such manner as city departments or officers are required to submit estimates for such departments or officers.

**Fact:** § 2576(2) — Syracuse, Rochester and Yonkers: estimate goes to the mayor or city manager and may be cut

> In the city school districts of Syracuse, Rochester and Yonkers such estimate shall be filed with the mayor or city manager. Such officer shall place such estimate before the board of estimate and apportionment or other similar body at the same time and in the same manner as estimates from city departments or officers are placed before said board or body, and such estimate shall thereafter be subject to the same consideration, action and procedure as all other estimates from city departments or officers and said board or body may increase, diminish or reject any item contained in said estimate, except for fixed charges for which the city is liable and subject to the limitations provided by subdivision five-b of this section.

**Fact:** § 2576(4) — Buffalo: acted on by the council; amount included in the city tax roll

> In the city school district of Buffalo such estimate shall be filed with the officer authorized to receive other department estimates and the same acted on by such officer and by the council of such city in the same manner and with the same effect as other department estimates except that such actions shall be subject to the limitations provided by subdivision five-b of this section. The council is also authorized, in its discretion, to include in such budget a sum for any of the purposes enumerated in paragraph c of subdivision one of this section, and any further amount for such purposes as may be authorized by a tax election held in such city pursuant to the provisions of this chapter. After the adoption of such budget the council shall cause the amount thereof to be included in the tax and assessment roll of the city and the same shall be collected in the same manner and at the same time as other taxes of the city are collected, and placed to the credit of the board of education.

**Fact:** § 2576(5) — New York City (version in effect until June 30, 2028)

> In the city school district of the city of New York, such estimate shall be filed with the mayor. Actions on such estimates shall be subject to the limitations provided by subdivision five-a of this section. The board of education shall administer all moneys appropriated or available for educational purposes in the city, subject to the provisions of law relating to the audit and payment of salaries and other claims by the comptroller.

**Fact:** § 2576(5) — New York City (version effective June 30, 2028): three-year average share of the city expense budget

> In a city which had, according to the federal census of nineteen hundred forty, a population of one million or more such estimate shall be filed with the mayor. If the total amount requested in such estimate shall be equivalent to or less than an amount equal to the average proportion of the total expense budget of such city, as amended, appropriated for the purposes of the city school district of such city in the three fiscal years of such city immediately preceding the year for which said estimate is filed, the city shall appropriate such amount.

**Fact:** § 2576(5-a)(a)(ii) — New York City "city amount" defined

> (ii) "city amount" shall mean the total amount of expenditures funded by city funds for the support of the city school district of the city of New York, not including city payments to bond or note holders for debt service or payments for pension benefits for employees of such district, as contained within the budget as adopted by the city of New York.

**Fact:** § 2576(5-a)(b) — New York City maintenance of effort

> b. The city amount in a budget adopted by the council pursuant to section two hundred fifty-four of the New York city charter shall not be less than the city amount appropriated in the base year as determined at the time of adoption of the budget for the ensuing fiscal year and shall be consistent with the requirements of the certification described in subdivision six of section two hundred eleven-d of this chapter.

**Fact:** § 2576(5-a)(b) — Withholding from Foundation Aid if the budget stays non-compliant

> Should the budget not be adopted and certified within sixty days, the amount by which the budget is non-compliant shall be withheld from the foundation aid allotment until such time as the budget is certified as compliant with this paragraph.

**Fact:** § 2576(5-b)(a)(ii) — "City amount" for the other four cities (125,000 to under 1 million)

> for the support of the city school district of each city having a population of one hundred twenty-five thousand or more inhabitants and less than one million inhabitants, not including city payments to bond or note holders for debt service payments of such district, as contained within the budget as adopted by such city.

**Fact:** § 2576(5-b)(a)(iii) — Base year starts with the fiscal year ending June 30, 2007

> The initial base year shall be the fiscal year ending June thirtieth, two thousand seven.

**Fact:** § 2576(5-b)(b) — Maintenance of effort for the other four

> b. The city amount shall not be less than the city amount appropriated in the base year determined at the time of adoption of the budget for the ensuing fiscal year, and shall not be less than the city amount expended in the base year determined as of the end of the school year.

**Fact:** § 2576(5-b)(b) — Reduction permitted if the city's own funds fall

> Provided, however, in the event the total amount of city funds relied upon to balance such budget is lower than the total amount of city funds appropriated in the base year, as determined at the time of adoption of such budget, the city amount may be reduced by up to the same percentage as the overall percentage decrease in city funds between the base year and the ensuing fiscal year.

### B17a. New York State Constitution, article VIII, section 10

- Type: constitution
- Issuer: New York State (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/CNS/A8S10
- Accessed: 2026-12-20
- Pinpoint: art. VIII, § 10, introductory paragraph and clauses (b), (c), (e)
- File: b-cns-a8s10.txt

**Fact:** Art. VIII § 10 — Cities of 125,000 or more and smaller cities: two percent of average full valuation

> (b) any city of one hundred twenty-five thousand or more inhabitants according to the latest federal census, for city purposes, two per centum;

**Fact:** Art. VIII § 10(e) — New York City and its counties: combined two and one-half percent

> (e) Notwithstanding the provisions of sub-paragraphs (a) and (b) of this section, the city of New York and the counties therein, for city and county purposes, a combined total of two and one-half per centum.

**Fact:** Art. VIII § 10 — The legislature may restrict taxing powers further

> Nothing contained in this section shall be deemed to restrict the powers granted to the legislature by other provisions of this constitution to further restrict the powers of any county, city, town, village or school district to levy taxes on real estate.

### B17b. New York State Constitution, article XI, section 1

- Type: constitution
- Issuer: New York State (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/CNS/A11S1
- Accessed: 2026-12-20
- Pinpoint: art. XI, § 1
- File: b-cns-a11s1.txt

**Fact:** Art. XI § 1 — Legislature to provide free common schools

> The legislature shall provide for the maintenance and support of a system of free common schools, wherein all the children of this state may be educated.

### B18. Education Law 2554, powers and duties of boards of education in cities (New York City exception)

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/2554
- Accessed: 2026-12-20
- Pinpoint: Education Law § 2554, introductory paragraph
- File: b-edn-2554.txt
- Note: The two paragraphs are two versions with different effective dates, as printed.

**Fact:** § 2554 — Board of education in a city, except the city board of New York City; second version effective June 30, 2028

> Subject to the provisions of this chapter, the board of education in a city, except the city board of the city of New York, shall have the power and it shall be its duty: * NB Effective until June 30, 2028 * Subject to the provisions of this chapter, the board of education in a city shall have the power and it shall be its duty: * NB Effective June 30, 2028

### B19. NYSED, 2026-27 State Aid Handbook

- Type: agency document
- Issuer: New York State Education Department, Office of State Aid
- Date: 2026-27 aid year (published 2026)
- URL: https://stateaid.nysed.gov/publications/handbooks/Handbook_2627.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF p. 4 (Big Five), p. 5 (summary of changes), p. 15 (teacher support set-aside), p. 80 (Appendix D)
- File: b-nysed-handbook-2026-27.txt

**Fact:** PDF p. 4 — Big Five: education revenues come from the total municipal budget because of constitutional tax limits

> In contrast, the major sources of local revenues for education are the tax levied on real properties within the boundaries of each school district, and non-property tax revenues. For the State's five largest cities, commonly referred to as the Big Five (NYC, Rochester, Buffalo, Yonkers, and Syracuse), constitutional tax limits require that education revenues come from the total municipal budget as opposed to taxes levied by the school system.

**Fact:** PDF p. 15 — Teacher support set-aside for the Big Five

> The Big 5 City School districts are required to set aside additional funds for the purpose of teacher support.

**Fact:** PDF p. 5 — 2026-27 Enacted Budget Foundation Aid change: $27.39 billion; 2 percent minimum; new weights

> Foundation Aid ($27.39 billion) The Enacted Budget provides a $1.03 billion increase for 2026-27 Foundation Aid, including a 2% due minimum increase for all school districts. The Enacted Budget includes updates to the extraordinary needs count in the Foundation Aid formula. New weightings are added to support students in foster care and students experiencing homelessness. These additional counts are based on a three-year average of each count weighted at 0.12. Additionally, the English Language Learner weighting is increased from 0.53 to 0.6.

**Fact:** PDF p. 80 — Foundation Aid first fully funded in 2023-24, after phase-in (handbook statement)

> Since its origin in 2007-08 and until the 2023-24 school year, the third and final year of a 3-year phase-in to fully fund Foundation Aid, Total Foundation Aid was considered partially funded.

**Fact:** PDF p. 80 — Appendix D — Foundation Amount, 2007-08 first row

> 2007-08 4,695* 1.120 5,258 1.0768

**Fact:** PDF p. 80 — Appendix D — Foundation Amount, 2023-24 and 2026-27 rows

> 2023-24 7,242 1.080 7,821 1.0000 2024-25 7,821 1.028 8,040 N/A 2025-26 8,040 1.029 8,273 N/A 2026-27 8,273 1.027 8,496 N/A

### B30. OSC, Report on the State Fiscal Year 2027 Enacted Budget and Financial Plan

- Type: agency document
- Issuer: Office of the New York State Comptroller, Office of Budget and Policy Analysis
- Date: July 2026
- URL: https://www.osc.ny.gov/files/reports/pdf/enacted-budget-and-financial-plan-report-1.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pp. 7, 12-14 and footnotes 24, 26
- File: b-osc-enacted-budget-fy2027.txt
- Note: Cited here for the 2026 enactment (chapter 56 of 2026, part A of the ELFA Article VII bill).

**Fact:** PDF p. 13 — Foundation Aid changes in the SFY 2027 Enacted Budget

> For the second year in a row, the Enacted Budget contains significant changes to the Foundation Aid formula, including: • A new weighting for homeless children and foster youth; and • An increase to the weighting for English Language Learners.

**Fact:** PDF p. 13 — 2 percent minimum; math instruction requirement

> The Enacted Budget also provides a minimum 2 percent increase year-over-year for every school district and requires the Commissioner of Education to develop instructional best practices in mathematics and for school districts to align their instruction to these practices by September 1, 2027.

**Fact:** PDF p. 13 — School Aid for SFY 2027

> Total School Aid SOF spending for SFY 2027 is projected to be $39.1 billion, an increase of $2.0 billion (5.4 percent) from SFY 2026.

**Fact:** PDF p. 7 — Foundation Aid "had been fully funded" before SFY 2026

> whereas spending on School Aid – even after Foundation Aid had been fully funded – was a little over $37 billion (24.9 percent).

**Fact:** PDF p. 33 — Footnote 24 — Chapter 56 of the Laws of 2026, ELFA Article VII bill, Part A

> 24 See Chapter 56 of the Laws of 2026, Education, Labor and Family Assistance Article VII bill, Part A.

# 4. STAR (School Tax Relief)

### B20. Real Property Tax Law 425, school tax relief (STAR) exemption

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/RPT/425
- Accessed: 2026-12-20
- Pinpoint: RPTL § 425, subds. 1, 2(a), 2(b), 2(j), 3(b-1), 4(a), 8
- File: b-rpt-425.txt

**Fact:** § 425(1) — Exemption from taxation for school purposes

> Real property which satisfies the requirements of this section shall be exempt from taxation for school purposes as provided herein.

**Fact:** § 425(2)(a) — Basic and enhanced STAR

> There shall be two variations of the exemption authorized by this section: an exemption for property owned by persons who satisfy the criteria set forth in subdivision three of this section, which shall be known as the "basic" STAR exemption, and an exemption for property owned by senior citizens who satisfy the criteria set forth in both subdivisions three and four of this section, which shall be known as the "enhanced" STAR exemption.

**Fact:** § 425(2)(b)(vi) — Base figures from 2009-10: enhanced indexed to CPI-W; basic $30,000

> (vi) For the two thousand nine--two thousand ten school year and thereafter: (A) The base figure for the enhanced STAR exemption shall equal the prior year's base figure multiplied by the percentage increase in the consumer price index for urban wage earners and clerical workers (CPI-W) published by the United States department of labor, bureau of labor statistics, for the third quarter of the calendar year preceding the applicable school year, as compared to the third quarter of the prior calendar year. If a base figure as so determined is not exactly equal to a multiple of one hundred dollars, it shall be rounded to the nearest multiple of one hundred dollars. It shall be the responsibility of the commissioner to annually determine such base figures. (B) The base figure for the basic STAR exemption shall be thirty thousand dollars.

**Fact:** § 425(2)(j) — Dependent city districts: exempt amount multiplied by 67 percent (50 percent for New York City), applied to city and school taxes

> (j) Certain city school districts. The commissioner shall adjust the exempt amount for each city containing a school district which is subject to article fifty-two of the education law, to account for the fact that the school district is fiscally dependent upon the city. This adjustment shall be made by multiplying the exempt amount that would otherwise be determined for the city by sixty-seven percent, or, in the case of a city with a population of one million or more, by fifty percent. The exempt amount resulting from this calculation shall be applied both to the assessed value for city school district purposes and to the assessed value for general city purposes, and state aid shall be payable on the combined tax savings in the manner provided by section thirteen hundred six-a of this chapter.

**Fact:** § 425(3)(b-1) — Income limit for the basic exemption: $500,000 through 2018-19, then $250,000

> (b-1) Income. For final assessment rolls to be used for the levy of taxes for the two thousand eleven-two thousand twelve through two thousand eighteen-two thousand nineteen school years, the parcel's affiliated income may be no greater than five hundred thousand dollars, as determined by the commissioner pursuant to subdivision fourteen of this section or section one hundred seventy-one-u of the tax law, in order to be eligible for the basic exemption authorized by this section. Beginning with the two thousand nineteen-two thousand twenty school year, for purposes of the exemption authorized by this section, the parcel's affiliated income may be no greater than two hundred fifty thousand dollars, as so determined.

**Fact:** § 425(4)(a)(i) — Enhanced STAR requires an owner aged 65

> At least one of the owners who resides primarily on the property must be sixty-five years of age or older as of the date specified herein.

**Fact:** § 425(8) — The exemption is not considered in determining state aid under Education Law 3602

> The exemption shall not be considered when determining state aid to education pursuant to section thirty-six hundred two of the education law,

### B21. Real Property Tax Law 1306-a, effect of STAR exemption upon school district taxes; state aid

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/RPT/1306-A
- Accessed: 2026-12-20
- Pinpoint: RPTL § 1306-a, subds. 1, 2(a)(i), 3(a)-(c)
- File: b-rpt-1306-a.txt

**Fact:** § 1306-a(1) — Levy is determined without regard to STAR state aid

> The amount of taxes to be levied for any school year shall be determined without regard to the fact that state aid will be payable pursuant to this section.

**Fact:** § 1306-a(2)(a)(i) — Growth limits on STAR tax savings from 2019-20 (flat for exemption; 102 percent for credit)

> beginning with the two thousand nineteen-two thousand twenty school year: (A) for purposes of the exemption authorized by section four hundred twenty-five of this chapter, the tax savings applicable to any portion shall not exceed the tax savings for the prior year, and (B) for purposes of the credit authorized by subsection (eee) of section six hundred six of the tax law, the tax savings applicable to any portion shall not exceed the tax savings applicable to that portion in the prior school year multiplied by one hundred two percent, with the result rounded to the nearest dollar.

**Fact:** § 1306-a(3)(a) — The tax savings are a state charge

> The total tax savings duly provided by each school district pursuant to this section shall be a state charge, which shall be payable as provided herein.

**Fact:** § 1306-a(3)(c) — Payment after audit and warrant of the state comptroller

> Upon approving an application for state aid pursuant to this section, the commissioner shall compute and certify to the commissioner of education the amounts payable to the school district. Such state aid shall be payable upon the audit and warrant of the state comptroller from vouchers certified and approved by the commissioner of education, as provided by section thirty-six hundred nine-e of the education law, as applicable.

### B22. Tax Law 606(eee), school tax relief (STAR) credit

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/TAX/606
- Accessed: 2026-12-20
- Pinpoint: Tax Law § 606(eee)(1)(A), (C), (E); (eee)(2)
- File: b-tax-606-eee-excerpt.txt
- Note: Excerpt of subsection (eee) from the page; the full section is saved as b-tax-606.txt.

**Fact:** § 606(eee)(1)(A) — Qualified taxpayer; no credit if the home receives a STAR exemption

> (A) "Qualified taxpayer" means a resident individual of the state, who maintained their primary residence in this state on July first of the taxable year, and who was an owner of that property on that date, provided however: (i) A taxpayer whose primary residence received a STAR exemption for the associated fiscal year shall not be considered a qualified taxpayer for purposes of this subsection. (ii) An individual may be considered a qualified taxpayer with respect to no more than one primary residence during any given taxable year.

**Fact:** § 606(eee)(1)(C) — Associated fiscal year for article 52 cities is the city fiscal year

> (C) "Associated fiscal year" means the school district fiscal year that began on July first of the taxable year or, in the case of a city school district that is subject to article fifty-two of the education law, the city fiscal year that began on July first of the taxable year.

**Fact:** § 606(eee)(1)(E) — Qualifying taxes in article 52 cities are combined city and school taxes

> (E) "Qualifying taxes" means the school district taxes that were or are to be levied upon the taxpayer's primary residence for the associated fiscal year; or, in the case of a city school district that is subject to article fifty-two of the education law, the combined city and school district taxes that were or are to be levied upon the taxpayer's primary residence for the associated fiscal year.

**Fact:** § 606(eee)(2) — Allowance of the credit; excess treated as an overpayment

> (2) Allowance of credit. A qualified taxpayer shall be allowed a credit as provided in paragraph three or four of this subsection, whichever is applicable, against the taxes imposed by this article reduced by the credits permitted by this article, provided that the requirements set forth in the applicable subsection are satisfied. If the credit exceeds the tax as so reduced for such year under this article, the excess shall be treated as an overpayment, to be credited or refunded, without interest.

### B23. NYS Tax Department, Types of STAR

- Type: agency document
- Issuer: New York State Department of Taxation and Finance
- Date: updated October 27, 2026
- URL: https://www.tax.ny.gov/pit/property/star/types.htm
- Accessed: 2026-12-20
- Pinpoint: web page
- File: b-tax-star-types.txt

**Fact:** Basic STAR: income limits and $30,000 base

> Basic STAR available for owner-occupied, primary residences; the income limit for the Basic STAR credit is $500,000 (the income limit for the Basic STAR exemption is $250,000); based on the first $30,000 of the full value of a home

**Fact:** Enhanced STAR: income limits for 2026-27 and 2027-28; base for 2027-28

> Enhanced STAR provides an increased benefit for the primary residences of senior citizens (age 65 and older) with qualifying incomes: $110,750 or less for the 2026-2027 school year $113,550 or less for the 2027-2028 school year

**Fact:** STAR applies to school taxes only, except in the five cities

> The STAR benefit applies only to school district taxes. It doesn’t apply to county, town, or city taxes, except in the cities of New York, Buffalo, Rochester, Yonkers, and Syracuse. In those five cities, the exemption is applied partly to city taxes and partly to school taxes.

### B24. NYS Tax Department, STAR eligibility

- Type: agency document
- Issuer: New York State Department of Taxation and Finance
- Date: accessed 2026-12-20
- URL: https://www.tax.ny.gov/pit/property/star/eligibility.htm
- Accessed: 2026-12-20
- Pinpoint: web page, "Age and income requirements" table
- File: b-tax-star-eligibility.txt

**Fact:** Basic STAR age and income

> | Basic STAR | No age restriction | $500,000 or less for the STAR credit $250,000 or less for the STAR exemption

**Fact:** Enhanced STAR age

> Only one resident owner of the property—regardless of the relationship of the owners—must be at least 65 as of December 31 of the benefit year.

### B25. NYS Tax Department, STAR resource center

- Type: agency document
- Issuer: New York State Department of Taxation and Finance
- Date: accessed 2026-12-20
- URL: https://www.tax.ny.gov/star/
- Accessed: 2026-12-20
- Pinpoint: web page
- File: b-tax-star-rc.txt

**Fact:** Credit versus exemption; exemption closed to new homeowners

> STAR credit. If you are registered for the STAR credit, the Tax Department will issue your STAR benefit via check or direct deposit. You can use your STAR benefit to pay your school taxes. You can receive the STAR credit if you own your home and it's your primary residence and the combined income of the owners and the owners’ spouses is $500,000 or less. STAR exemption: a reduction on your school tax bill. If you’ve been receiving the STAR exemption since 2015, you can continue to receive it for the same primary residence. As long as you remain eligible, you’ll see a reduction on your school tax bill for the amount of your STAR exemption. Note: The STAR exemption is no longer available to new homeowners.

### B26. Governor's Office, nearly 3 million New Yorkers to receive over $2 billion in tax relief (STAR)

- Type: agency document (press release)
- Issuer: Office of the Governor of New York
- Date: June 16, 2026
- URL: https://www.governor.ny.gov/news/governor-hochul-announces-nearly-3-million-new-yorkers-receive-over-2-billion-tax-relief
- Accessed: 2026-12-20
- Pinpoint: web page; regional table
- File: b-gov-star-2026-06.txt
- Note: Press release by the Governor; the cost figure is the administration's statement of relief in 2026, not an audited cost. It counts exemption and credit recipients.

**Fact:** Statewide total, 2026

> TOTAL | $2.1 BILLION | 2.78 MILLION

**Fact:** Exemption and credit both in use in 2026

> Governor Kathy Hochul today announced that nearly three million New Yorkers across the state will receive over $2 billion in tax relief this summer and fall through New York's School Tax Relief (STAR) program. STAR provides property tax relief to eligible homeowners and seniors statewide. While some STAR recipients will receive their benefit in the form of a tax exemption this year, many other recipients will receive a tax credit and will be sent a check in the mail this summer and fall.

**Fact:** Typical benefit amounts

> Most homeowners eligible for a STAR credit will receive a check between $350 and $600. Most seniors eligible for an Enhanced STAR credit will receive a check between $700 and $1,500.

### B27. NYS Tax Department, 1997 property tax-related legislation

- Type: agency document
- Issuer: New York State Department of Taxation and Finance
- Date: accessed 2026-12-20
- URL: https://www.tax.ny.gov/research/property/legal/legis/97bills.htm
- Accessed: 2026-12-20
- Pinpoint: listing row for S.5785
- File: b-tax-1997-legislation.txt

**Fact:** STAR program enacted: Chapter 389 of 1997, signed August 7

> STAR Program (see Part B, pp.136-151) (STAR Exemption, Taxpayer Bill of Rights) | S.5785 | Rules | Passed Senate 8/3 | Signed 8/7 Ch. 389

### B28. NYS Tax Department, 2016 property tax-related legislation

- Type: agency document
- Issuer: New York State Department of Taxation and Finance
- Date: accessed 2026-12-20
- URL: https://www.tax.ny.gov/research/property/legal/legis/16bills.htm
- Accessed: 2026-12-20
- Pinpoint: budget bills table, first row
- File: b-tax-2016-legislation.txt

**Fact:** Chapter 60 of 2016, part A: STAR exemption conversion to personal income tax credit on sale

> Includes STAR exemption conversion to PIT credit on sale (Pt. A); late hardship renewals Enh. STAR w/ 467 option (Pt. D); allows direct STAR payments for administrative errors (Pt. F); and clarification of STAR recoupment provision timing (Pt. JJ) | S.6409-c | Budget | Passed Senate 3/31 | Signed 4/13 Ch. 60

# 5. Reform legislation, studies and pending proposals

### B29. Rockefeller Institute of Government, A Review of New York State's Foundation Aid Education Funding Formula With Recommendations For Improvement

- Type: secondary (state-commissioned study; not binding on the legislature, see B31)
- Issuer: Nelson A. Rockefeller Institute of Government, State University of New York
- Date: December 2024 (published December 2, 2024)
- URL: https://rockinst.org/wp-content/uploads/2024/12/2024-12-Foundation-Aid-Report.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pages as noted (printed page = PDF page minus 2)
- File: b-rockinst-2024-12-foundation-aid-report.txt
- Note: The report page is https://rockinst.org/issue-area/a-review-of-new-york-states-foundation-aid-education-funding-formula-with-recommendations-for-improvement/ and the study page https://rockinst.org/foundation-aid-study/ (b-rockinst-foundation-aid-study.txt, b-rockinst-report-page.txt are saved). Where the report says the printed Discussion and Recommendation pages ("p. 159") these are printed pages.

**Fact:** PDF p. 1 — Title and date

> DECEMBER 2024 A Review of New York State’s Foundation Aid Education Funding Formula With Recommendations For Improvement ROCKEFELLER INSTITUTE OF GOVERNMENT

**Fact:** PDF p. 13 — History: how Foundation Aid arose (2007)

> In 2007, prompted by legal action, a call for reform by the Regents, and the election of a new governor with a mandate for education reform, New York State implemented its Foundation Aid formula as the primary vehicle for distributing state education aid to school districts.

**Fact:** PDF p. 13 — Recommendation: Base Foundation Aid ("Successful School Districts")

> As a temporary measure, update the “Successful School Districts” model to use the top- performing 50 percent of districts on the state’s grades 3-8 math and English Language Arts (ELA) exams, based on average results over the most recent three years of data, and eliminate the old “efficiency screen.” [Discussion: p. 159; Recommendation: p. 162]

**Fact:** PDF p. 14 — Recommendation: inflation

> Use a five-year average annual inflation rate for the Northeast Region. [Discussion: p. 165; Recommendation: p. 168]

**Fact:** PDF p. 14 — Recommendation: poverty count

> Poverty Count: Use the average of the three most recent years of Small Area Income and Poverty Estimates (SAIPE). Scale the weighting to provide more supplemental aid to students from communities with a greater concentration of poverty. [Discussion: p. 172; Recommendation: p. 184]

**Fact:** PDF p. 15 — Recommendation: free and reduced-price lunch

> FRPL: Discontinue Free and Reduced-Price Lunch (FRPL) counts as a stand-alone adjustment, switching instead to Economically Disadvantaged counts as the basis for these supplemental poverty-based Foundation Aid allocations. [Discussion: p. 175; Recommendation: p. 185]

**Fact:** PDF p. 15 — Recommendation: English language learners

> ELL: Replace the single 0.5 weighting for English Language Learners (ELLs) with a scaled adjustment based on the instructional service hours needed as determined by the incoming assessment given to ELL students to determine proficiency levels. [Discussion: p. 177; Recommendation: p. 186]

**Fact:** PDF p. 16 — Recommendation: Regional Cost Index

> Use the federal Comparable Wage Index for Teachers (CWIFT), which can be generated for school-district and county levels, to calculate a new, and far more locally-specific, Regional Cost Index. [Discussion: p. 189; Recommendation: p. 190]

**Fact:** PDF p. 16 — Recommendation: expected local minimum contribution

> Expected Local Minimum Contribution: 1. On the Income Wealth Index (IWI), eliminate the current floor (lower from the current 0.65 to zero) and increase the current ceiling from 2.0 to 3.0; 2. For the IWI and the Selected Actual Value calculations, replace public school pupil counts with school-age population counts. [Discussion: p. 195; Recommendation: p. 202]

**Fact:** PDF p. 17 — Recommendation: students with disabilities

> Students With Disabilities: Address funding for students with disabilities through categorical aid alone, shifting funding from the one-size-fits-all approach under the current Foundation Aid formula to a categorical aid approach where scaling aid based on service levels required is better accomplished. [Discussion: p. 207; Recommendation: p. 209]

**Fact:** PDF p. 18 — Recommendation: Save Harmless

> Phase out at least 50 percent of Save Harmless over five years as Foundation Aid formula reforms are made; allow districts to retain varying portions of their Save Harmless allocations over the phase-out period based on district wealth calculations. [Discussion: p. 211; Recommendation: p. 215]

**Fact:** PDF p. 18 — Recommendation: set-asides

> Eliminate set-asides, converting desired targeted funding to categorical aid programs. [Discussion: p. 217; Recommendation: p. 219]

**Fact:** PDF p. 19 — Recommendation: reserve funds

> Authorize districts to retain an additional 6 percent (for a total of up to 10 percent) of their annual budgets as an unrestricted year-end balance, subject to a developed and approved plan for spending the additional funds within five years. School districts on Save Harmless aid payments would be required to use at least a portion of this year-end balance excess as an offset to their Save Harmless allocation. [Discussion: p. 221; Recommendation: p. 225]

**Fact:** PDF p. 60 — Earlier aid laws: 1925 Cole Rice Law

> The first attempt to equalize state aid was the 1925 Cole Rice Law that “redistribute[d] school funds from wealthy districts to those areas of the State that were experiencing financial difficulties…”

**Fact:** PDF p. 60 — Earlier aid laws: revisions in 1962 and 1972

> Revisions in 1962 and 1972 were targeted toward cities that were “suffering from decreasing populations and shrinking tax bases” and required more special programming.

**Fact:** PDF p. 257 — 1962 Diefendorf formula

> 1960-1962: Joint Legislative Committee on School Financing, chaired by Charles H. Diefendorf (Diefendorf Committee). A fourteen-member legislative committee, resulted in the 1962 adoption of the “Diefendorf” formula for school operating aid focusing on transportation and building aid.

**Fact:** PDF p. 46 — 2007 act consolidated about 30 streams into one formula

> The Foundation Aid formula first enacted in 2007 consolidated approximately 30 separate funding streams of categorical aid into one funding formula,27 and then structured the formula to allocate state education aid while accounting for school districts’ fiscal capacity, various pupil needs, relative local labor costs, enrollment, and more.

**Fact:** PDF p. 50 — Phase-in: designed as four years, 3 percent minimum; fully funded in 2023-24

> The Foundation Aid formula was initially designed to be phased in over four years, and every school district was guaranteed a minimum annual increase of 3 percent during the planned phase-in period.28 However, numerous delays occurred for economic, fiscal, and political reasons, and it took 17 years— until the 2023-24 New York State budget—for Foundation Aid to first become fully funded.

**Fact:** PDF p. 168 — Phase-in history: recession delay, 2010-11 four-year schedule, 2012 six-year plan

> The national recession in 2008 and 2009 delayed the full phase-in and full funding of New York’s Foundation Aid formula. However, in 2010-11, a new four-year phase-in schedule was agreed upon, along with a renewal of the assumed 2.5 percent accumulating annual inflationary factor. As a result, similar to the state’s approach in 2007-08, the 2010-11 Base Foundation Aid Amount was multiplied three times (1.025 x 1.025 x 1.025) to account for the three years created as a new phase-in period. In 2012, a new six-year implementation plan for Foundation Aid was negotiated and agreed upon by the governor and state legislature. Once again, an assumed 2.5 percent accumulating annual inflationary factor also was adopted, meaning that the 2011-12 Base Foundation Aid Amount was now multiplied five times (1.025 x 1.025 x 1.025 x 1.025 x 1.025) to account for the five years of phase-in remaining.

**Fact:** PDF p. 169 — Freezes and the Gap Elimination Adjustment (text)

> including decisions to freeze Foundation Aid and the institution of cuts through the imposition of a “Gap Elimination Adjustment” calculation.

**Fact:** PDF p. 116 — Gap Elimination Act dates (footnote 461)

> The Gap Elimination Act (GEA), for example, was enacted as a temporary measure in 2011 and remained in effect until 2017. GEA cuts were offset from 2009 to 2011 by federal relief made available through the American Recovery and Reinvestment Act.

**Fact:** PDF p. 52 — 2024 enactment and the study order

> In April 2024, as the Governor and State Legislature came together on a deal to increase Foundation Aid by $934.5 million over 2023-24 levels to a total of more than $24.9 billion, a review of the Foundation Aid formula was ordered. Language included in the budget legislation said, in part: The Nelson A. Rockefeller Institute of Government shall conduct a comprehensive study of the foundation aid formula. The Institute shall…examine, evaluate, and recommend potential modifications to the calculation of foundation aid…” (See Appendix A for the full enabling legislation language.) This report is the result of that charge.

**Fact:** PDF p. 241 — Appendix A — Enabling legislation as reproduced in the report

> A.8806-C/S.8306-C Education, Labor, Housing and Family Assistance Budget for the 2024-2025 State Fiscal Year. PART A § 9. Foundation aid study.

**Fact:** PDF p. 66 — Big Five dependent districts compete in the municipal budget

> In New York State, districts of the “Big Five” cities (Buffalo, Rochester, New York City, Syracuse, and Yonkers) are dependent districts, so school funding competes in the municipal budget alongside all other spending priorities.

**Fact:** PDF p. 116 — Big Five: education competes with other city priorities

> At the same time, the public’s demand for public education spending is lower–particularly in the Big Five dependent school districts where education must compete with other priorities in city budgets.

**Fact:** PDF p. 154 — Chicago and New York City have independent municipal laws for local education revenue

> Chicago and New York City have independent municipal laws governing the collection and distribution of local revenues for education.

**Fact:** PDF p. 48 — Set-asides: Contracts for Excellence in 13 districts; Big 5 teacher support; New York City attendance

> 13 districts must allocate funds for “Contracts for Excellence” (a program of accountability for academic results tied to state education aid spending)

**Fact:** PDF p. 45 — Settlement of the NYSER case (October 2021)

> The plaintiffs appealed, but in October 2021, New York Governor Kathy Hochul announced the settlement of the NYSER case based on an agreement with the state legislature to fully fund Foundation Aid in the 2023-24 state budget.

### B31. Laws of New York, 2024, chapter 56 (S.8306-C / A.8806-C), part A, section 9, foundation aid study

- Type: public act (bill text as printed on the Senate site)
- Issuer: New York State Legislature (nysenate.gov, Senate Bill S8306C, 2023-2024 session)
- Date: Signed April 20, 2024
- URL: https://www.nysenate.gov/legislation/bills/2023/S8306/amendment/C
- Accessed: 2026-12-20
- Pinpoint: Part A, § 9
- File: b-ch56-2024-s8306c-excerpt.txt
- Note: Excerpt copied from the bill page: status block and § 9.

**Fact:** Chapter number and signing date

> Apr 20, 2024 | signed chap.56

**Fact:** Bill description

> Enacts into law major components of legislation necessary to implement the state education, labor, housing and family assistance budget for the 2024-2025 state fiscal year

**Fact:** § 9(1) — Rockefeller Institute to study the formula and hold at least three public hearings

> § 9. Foundation aid study. 1. The Nelson A. Rockefeller institute of government of the state university of New York ("the institute") shall conduct a comprehensive study of the foundation aid formula ("the study"). The institute, in consultation with the state education depart- ment, the division of the budget, and any other state agencies the institute deems necessary, shall examine, evaluate, and recommend poten- tial modifications to the calculation of foundation aid pursuant to subdivision 4 of section 3602 of the education law. The institute shall contract with third parties as necessary to complete the study. The institute shall gather and consider feedback provided by a broad and diverse range of stakeholders, including but not limited to education organizations, teachers, parents, school administrators, and school boards. The institute shall hold at least three public hearings across the state to gather input from such stakeholders.

**Fact:** § 9(2) — Study is non-binding and does not set the constitutional minimum

> The results, findings, and recommendations of the study shall be for study purposes only, shall not be considered binding upon the execu- tive or the legislature in any manner, and shall not establish the constitutional minimum cost to provide an opportunity for a sound basic education.

### B32. Laws of New York, 2025, chapter 56 (S.3006-C), education, labor and family assistance Article VII bill

- Type: public act (bill status as printed on the Senate site)
- Issuer: New York State Legislature (nysenate.gov, Senate Bill S3006C, 2025-2026 session)
- Date: Signed May 9, 2025
- URL: https://www.nysenate.gov/legislation/bills/2025/S3006/amendment/C
- Accessed: 2026-12-20
- Pinpoint: status block and title
- File: b-ch56-2025-s3006-excerpt.txt
- Note: Excerpt copied from the bill page. The Part and section of the 2025 Foundation Aid changes were not located (see Not found).

**Fact:** Chapter number and signing date

> May 09, 2025 | signed chap.56

**Fact:** Title: contracts for excellence and calculation of state aid

> Enacts into law major components of legislation necessary to implement the state education, labor, housing and family assistance budget for the 2025-2026 state fiscal year; relates to contracts for excellence; relates to calculation of state aid to school districts; relates to a statewide dual enrollment policy

### B33. Laws of New York, 2026, chapter 56 (S.9006-C), education, labor and family assistance Article VII bill

- Type: public act (bill status as printed on the Senate site)
- Issuer: New York State Legislature (nysenate.gov, Senate Bill S9006, 2025-2026 session; signed print S9006C)
- Date: Signed May 28, 2026
- URL: https://www.nysenate.gov/legislation/bills/2025/S9006/amendment/C
- Accessed: 2026-12-20
- Pinpoint: status block and title; OSC footnote 24 (B30) places the Foundation Aid changes in Part A
- File: b-ch56-2026-s9006-excerpt.txt
- Note: Excerpt copied from the bill page.

**Fact:** Chapter number and signing date

> May 28, 2026 | signed chap.56

**Fact:** Title: foundation aid, the homeless and foster count, universal prekindergarten

> Enacts into law major components of legislation necessary to implement the state education, labor, housing and family assistance budget for the 2026-2027 state fiscal year; relates to contracts for excellence, foundation aid, the homeless and foster count, renewable energy projects, zero-emissions school buses and to apportioning aid for universal prekindergarten

### B34. Education Law 3602, subdivision 17 (gap elimination adjustment)

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/3602
- Accessed: 2026-12-20
- Pinpoint: Education Law § 3602(17)(a), (17)(h)
- File: b-edn-3602-gea-excerpt.txt
- Note: Excerpt copied from the section text; the full section is in Part A's files. The page prints no session-law history line.

**Fact:** § 3602(17)(a) — The gap elimination adjustment reduces payments from 2011-12

> 17. Gap elimination adjustment. a. Notwithstanding any other provision of law to the contrary, the commissioner shall reduce payments due to each district for the two thousand eleven--two thousand twelve school year and thereafter pursuant to section thirty-six hundred nine-a of this article by an amount equal to the gap elimination adjustment computed for such district,

**Fact:** § 3602(17)(h) — Zero from 2016-17 on

> h. The gap elimination adjustment for the two thousand sixteen--two thousand seventeen school year and thereafter shall equal zero.

### B35. Regents, Budget Overview: 2025-2026 Enacted State Budget (June 2025)

- Type: agency document (presentation)
- Issuer: New York State Board of Regents / State Education Department
- Date: June 2025
- URL: https://www.regents.nysed.gov/sites/regents/files/SA%20-%202025%E2%80%932026%20Enacted%20State%20Budget.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pp. 5, 8, 10
- File: b-regents-2025-26-enacted-state-budget.txt

**Fact:** PDF p. 5 — Total school aid and Foundation Aid fully phased in

> Foundation Aid fully phased in and base maintained • Total school aid increased $1.74 billion (4.9%) to $37.4 billion

**Fact:** PDF p. 10 — 2025-26 Foundation Aid formula changes

> Executive Changes Adopted • Update 2000 Census Poverty • Replace free- and reduced- price meal counts • Enhancements to the state sharing ratio • Minimum increase for all districts of at least 2% New Enacted Budget Changes • Enhances ELL weight from 0.50 to 0.53 • Westchester County Regional Cost Index • Enhancements to the state sharing ratio

### B36. NYSED, 2007-08 State Aid Handbook

- Type: agency document
- Issuer: New York State Education Department, Office of State Aid
- Date: 2007-08 aid year
- URL: https://stateaid.nysed.gov/publications/handbooks/hndbk07.htm
- Accessed: 2026-12-20
- Pinpoint: web page, "Foundation Aid ($13.6 billion)" summary and section A
- File: b-nysed-handbook-2007-08.txt

**Fact:** New general operating aid formula enacted for 2007-08

> A new general operating aid formula was enacted, providing districts statewide with approximately 71% of their total computerized State Aid.

**Fact:** Foundation Aid first enacted in 2007-08

> Foundation Aid, first enacted in 2007-08, is the largest unrestricted aid category supporting public school district expenditures in New York State.

**Fact:** First-year payable: 3 percent minimum and 25 percent maximum increase

> Foundation Aid Payable = Calculated Foundation Aid subject to a minimum 3% increase over the Foundation Aid Base and a maximum 25% increase over the Foundation Aid Base minus the Public Excess Cost Aid Setaside.

### B37. Regents agenda item, proposed amendments to Commissioner's Regulations relating to State Aid (March 27, 2008)

- Type: agency document
- Issuer: New York State Board of Regents
- Date: March 27, 2008
- URL: https://www.regents.nysed.gov/node/5560
- Accessed: 2026-12-20
- Pinpoint: background section
- File: b-regents-node-5560.txt

**Fact:** Chapter 57 of the Laws of 2007 enacted Foundation Aid and replaced about 30 categories

> Chapter 57 of the Laws of 2007 changed the school funding system by replacing approximately 30 State Aid categories with a single Foundation Aid.

### B38. Assembly Ways and Means, Overview of Assembly Budget Proposal, State Fiscal Year 2026-27

- Type: legislative staff document (one-house proposal, not enacted law)
- Issuer: New York State Assembly, Ways and Means Committee
- Date: 2026
- URL: https://nyassembly.gov/Reports/WAM/2026summary_changes/summary_2026.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pp. 68-69
- File: b-wam-summary-2026.txt
- Note: Shows what the Legislature proposed before enactment. Enacted figures are in B19 and B30.

**Fact:** PDF p. 68 — Legislature's proposed school aid and Foundation Aid changes

> The Legislature provides total State funding for school aid of $39 billion, an increase of $494.2 million over the Executive proposal and $1.7 billion over State Fiscal Year (SFY) 2025-26. • For Foundation Aid, the Legislature provides a $249 million increase over the Executive proposed formula, which is a $1 billion increase over the 2025-26 School Year (SY), for a total of $27.4 billion. This would provide for the following changes to Foundation Aid: o Including a new weight to capture students in foster care or experiencing housing instability to the Pupil Needs Index at a weight of 0.12 (based on a three-year average); o Increasing the English Language Learner Factor of the Pupil Needs Index from 0.53 to 0.6; and o Providing a 2 percent minimum year-over-year increase to Foundation Aid.

### B39. NYSED, Board of Regents Advances 2027-28 Budget and Legislative Priorities

- Type: agency document (press release)
- Issuer: New York State Education Department
- Date: December 7, 2026
- URL: https://www.nysed.gov/news/2026/board-regents-advances-2027-28-budget-and-legislative-priorities
- Accessed: 2026-12-20
- Pinpoint: web page
- File: b-nysed-news-regents-2027-28.txt
- Note: A proposal by the Board of Regents, not law. The full proposal slides for 2027-28 were not located.

**Fact:** Release date

> FOR IMMEDIATE RELEASE December 7, 2026

**Fact:** Regents propose a $2.1 billion increase in school aid, $1.1 billion in Foundation Aid

> The Board recommends increasing total school aid by $2.1 billion, bringing statewide school aid to nearly $41.8 billion for the 2027-28 school year. The proposal includes a $1.1 billion increase in Foundation Aid and targeted investments to better address the needs of students and school districts across the State.

**Fact:** Foundation Aid recommendations for 2027-28

> Providing every school district with a minimum Foundation Aid increase of 3.4 percent, consistent with inflation; Removing limitations within the formula that restrict funding for high-need school districts, including eliminating the Income Wealth Index minimum and the Pupil Need Index maximum; and Updating the Regional Cost Index to better reflect regional differences in the cost of providing educational services.

### B40. Education Law 211-d, contract for excellence

- Type: statute
- Issuer: New York State Legislature (nysenate.gov Open Legislation)
- Date: Current text as displayed 2026-12-20
- URL: https://www.nysenate.gov/legislation/laws/EDN/211-D
- Accessed: 2026-12-20
- Pinpoint: Education Law § 211-d, subds. 1(a), 1(c)
- File: b-edn-211-d.txt

**Fact:** § 211-d(1)(a) — Who must prepare a contract for excellence

> Every school district that, as of April first of the base year, has at least one school identified as in corrective action or restructuring status or as a school requiring academic progress: year two or above or as a school in need of improvement: year two shall be required to prepare a contract for excellence if the school district is estimated to receive an increase in total foundation aid for the current year compared to the base year in an amount that equals or exceeds either fifteen million dollars or ten percent of the amount received in the base year, whichever is less, or receives a supplemental educational improvement plan grant.

**Fact:** § 211-d(1)(c) — New York City and community districts

> c. In a city school district located in a city of one million or more inhabitants, a contract for excellence shall be prepared for the city school district and each community district that meets criteria specified in this subdivision.

### B41. Aristy-Farer v. State of New York, 29 N.Y.3d 501 (2017) (Court of Appeals; Harvard Caselaw Access Project)

- Type: court opinion
- Issuer: New York Court of Appeals
- Date: 2017
- URL: https://static.case.law/ny-3d/29/cases/0501-01.json (text saved from the Part C copy)
- Accessed: 2026-12-20
- Pinpoint: Opinion section describing the NYSER allegations
- File: c-aristy-farer-29-ny3d-501.txt
- Note: This file belongs to Part C. It is quoted here only for the description of the 2007 act and the freezes. HCAP opinions are treated as authoritative.

**Fact:** PDF p. 508 — The 2007 act described in the opinion; later freezes and reductions (plaintiffs' allegations)

> The NYSER plaintiffs allege that, in 2007, following our CFE III decision, the State adopted various programs to increase funding not only for New York City schools, as our mandate required, but statewide. They allege that the State accomplished this through the Budget and Reform Act of 2007 (codified at Education Law § 3602), which included a program, Foundation Aid, that established a new formula for calculating state aid to school districts. However, according to the NYSER complaint, after the 2008 recession, the State froze education spending levels, and later, reduced them.

### B42. Campaign for Fiscal Equity, Inc. v. State of New York, 100 N.Y.2d 893 (2003) (CFE II; Harvard Caselaw Access Project)

- Type: court opinion
- Issuer: New York Court of Appeals
- Date: 2003
- URL: https://static.case.law/ny-2d/100/cases/0893-01.json (text saved from the Part C copy)
- Accessed: 2026-12-20
- Pinpoint: opinion, finding on the aid system before 2007
- File: c-cfe-ii-100-ny2d-893.txt
- Note: This file belongs to Part C. Quoted here only for the pre-2007 aid structure.

**Fact:** PDF p. 941 — Pre-2007 system: about 54 formulas; basic operating aid with a wealth-equalizing effect and flat grants

> The State uses a system comprised of about 54 formulas to distribute about $13 billion of state aid. Historically, New York City has received close to 34% of the total of state aid. For 1999, New York City’s Board of Education had a budget of $9.8 billion. The average per-pupil expenditure for that year was $8,957. The roughly 1.1 million public school students in New York City make up 37% of the total state student population. About 73% of New York City students qualify for the federal government’s free or reduced price lunch program that is targeted to poor students. About 72% are African-American or Hispanic. About 80% of all state students with limited English proficiency attend New York City public schools. A substantial number of New York City students are said to be at risk of doing poorly in school because of socioeconomic disadvantages, including poverty, race and limited English proficiency. The record establishes that these students need more help than others in order to meet educational goals, such as extended school programs, remedial instruction, and support services. The most important category of formulas is termed basic operating aid, which distributes $5 to $6 billion of state aid based on weighted attendance and wealth of school districts. Although we held in Board of Educ., Levittown Union Free School Dist. v Nyquist (57 NY2d 27 [1982]) that the Education Article does not require equality of educational resources, operating aid seeks to have a wealth equalizing effect by giving more to low-value property districts and less to high-value property districts. Operating aid also distributes flat grants to each district regardless of the level of wealth.

# 6. Revenue shares and per-pupil revenue

### B43. NCES, Revenues and Expenditures for Public Elementary and Secondary Education: FY 2024 (NCES 2026-008)

- Type: federal agency report
- Issuer: National Center for Education Statistics
- Date: 2026 (file path 2026/05)
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-20
- Pinpoint: PDF pp. 11, 13, 17, and the footnote to table 2
- File: b-nces-2026008-fy24-npefs-first-look.txt
- Note: Thousands of dollars in table 1. Table 1 columns: total, local, state, federal revenues; then expenditures. FY 2024 is the latest year found. Shares computed from table 1: New York local 50.9 percent, state 40.3 percent, federal 8.8 percent; United States local 42.5, state 45.8, federal 11.7.

**Fact:** PDF p. 11 — Table 1 — New York revenues: total, local, state, federal; then expenditures

> New York 92,169,007 46,935,231 37,135,903 8,097,874 84,226,061 76,070,675 4,007,517 4,147,868

**Fact:** PDF p. 11 — Table 1 — United States revenues: total, local, state, federal

> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060

**Fact:** PDF p. 13 — Table 2 — New York total revenue per pupil, FY 2024 ($37,469, the last amount)

> New York 37,288 35,984 -3.5 37,469 4.1

**Fact:** PDF p. 13 — Table 2 — United States total revenue per pupil, FY 2024

> United States3 $20,273 $20,548 4 1.4 $21,065 4 2.5

**Fact:** PDF p. 17 — Table 4 — New York student membership and current expenditure per pupil

> New York 2,459,899 30,924

**Fact:** PDF p. 17 — Table 4 — United States students and per-pupil current expenditure

> United States6 49,286,224 $17,644

**Fact:** PDF p. 14 — Footnote — New York's data exclude prekindergarten membership and finance data

> In FY 22, FY 23, and FY 24, Arizona, New York, and Oregon indicated that the state fiscal data reported in the National Public Education Financial Survey (NPEFS) did not include finance data for prekindergarten programs.

### B44. NCES, Digest of Education Statistics 2025, table 235.20 (school year 2022-23)

- Type: federal agency table
- Issuer: National Center for Education Statistics
- Date: prepared March 2026
- URL: https://nces.ed.gov/programs/digest/d25/tables/dt25_235.20.asp
- Accessed: 2026-12-20
- Pinpoint: New York row
- File: b-nces-digest-2025-table-235-20.txt
- Note: Columns as in the Kansas packet (E7): total; federal amount, per pupil, percent; state amount, percent; local amount, percent; property taxes amount, percent; other public amount, percent; private amount, percent. Amounts in thousands of dollars.

**Fact:** New York row

> New York | 85,560,758 | 8,491,447 | 3,457 | 9.9 | 33,022,644 | 38.6 | 44,046,668 | 51.5 | 39,237,534 | 45.9 | 4,494,651 | 5.3 | 314,483 | 0.4

### B45. USAFacts, How are public schools in New York funded?

- Type: secondary
- Issuer: USAFacts
- Date: updated September 30, 2026
- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/new-york/
- Accessed: 2026-12-20
- Pinpoint: web page
- File: b-usafacts-new-york.txt
- Note: Built on the NCES data in B43.

**Fact:** Shares by source and total, 2023-24

> In the 2023–2024 school year, the most recent year of available data, about 50.9% of New York public school funding came from local sources like property taxes. Another 40.3% came through state programs, and the federal government provided the remaining 8.8%. Altogether, public schools in New York received $92.2 billion in funding, or $37,500 per student.

# Not found / conflicts

## Not found

- **Part of the 2007 act.** The Regents agenda item (B37) names "Chapter 57 of the Laws of 2007" as the act that enacted Foundation Aid. The Part letter was not found in an opened source. (A search result named "Part B of chapter 57" for a 2007 budget document; it was not opened, so it is not used.) The enrolled chapter text was not fetched.
- **Where the 2025 Foundation Aid changes sit in chapter 56 of 2025.** Settled by A16: Part A. B32 gives the chapter and bill (S.3006-C, signed May 9, 2025) from the bill page; the Part and section were not located. The Regents deck (B35) lists the changes (2 percent minimum, English language learner weight 0.50 to 0.53, Westchester regional cost index, state sharing ratio).
- **Chapter of the original STAR credit.** B28 shows chapter 60 of 2016, part A, converting the exemption to a credit on sale. The first enactment of the credit (Tax Law 606(eee)) and its chapter were not located in a source opened.
- **Chapter that first limited STAR savings growth and cut the exemption income cap to $250,000 (2019-20).** The text appears in RPTL 425(3)(b-1) and 1306-a (B20, B21); the enacting chapter is not printed on those pages. B8 lists chapter 59 of 2019 with "several STAR related provisions" (Part LL, "determination of STAR tax savings", is named in the bill title but not opened).
- **Statewide STAR cost from an official source other than the Governor.** B26 is the Governor's press release ($2.1 billion, 2.78 million recipients, 2026). No Tax Department or Comptroller figure was found. Division of the Budget documents are at www.budget.ny.gov (blocked, not requested).
- **New York City city-funds share of school spending** (for example from www.ibo.nyc.gov) was not collected.
- **Regents 2027-28 State Aid Proposal slides.** Only the December 7, 2026 press release (B39) was found; the Regents State Aid Subcommittee slide deck for 2027-28 was not located (the Dec. 2025 deck for 2026-27 is saved as b-regents-state-aid-proposal.txt but is not quoted). No state commission on school aid as of December 2026 was found in a source opened.
- **Earlier general aid laws.** Only the Rockefeller report (B29, secondary) describes the 1925 Cole Rice Law and the 1962 Diefendorf formula. No primary text of either law was found.
- **Education Law section history lines.** nysenate.gov prints no session-law history for 2023-a, 2576, 2022, 211-d or 3602. Enacting chapters in this file come from B6-B8, B27, B28, B31-B33, B37.
- **NCES newer year.** The NCES state finance listing page opened did not list a year after FY 2017 in its table; FY 2024 (B43) is the latest found. No FY 2025 first look was found.
- **Blocked sites:** www.budget.ny.gov (e.g. https://www.budget.ny.gov/pubs/archive/fy26/ex/local/school/2526schoolaid.pdf, seen in a search result; not requested), www.nycourts.gov, www.oms.nysed.gov/faru.

## Conflicts

- **Tax cap inflation basis for schools.** Education Law 2023-a(2)(f) (B3) defines the school inflation factor on average CPI "for the twelve-month period preceding January first" of the current and prior year. The Comptroller table (B9) is organized by fiscal-year start; its "Jan 1 - Dec 31 2026" row shows 2.64 percent and its "Jul 1 - Jun 30 2026" row 2.63 percent. Both give an allowable levy growth factor of 1.0200, so the cap for 2026-27 is 2 percent either way; the inflation figures differ in the second decimal. No separate school-district inflation figure for 2026-27 was opened (the Tax Department posts school district tax base growth factors at https://www.tax.ny.gov/research/property/cap.htm; the NYSED page lists an inflation workbook for 2022-23 only).
- **Which cities the cap covers.** B3 excludes city school districts of cities with 125,000 or more inhabitants from the Education Law cap. B5 (OSC) says the cities of Yonkers, Buffalo, Rochester and Syracuse levy for their dependent districts and are subject to the cap as cities under General Municipal Law 3-c (B4); B11 says New York City is not subject. The statutes themselves do not name the four cities.
- **Part C conflict (a), length of the Foundation Aid phase-in.** The sources opened give these figures, none of which is a single extension to seven, eight or ten years: B29 says the formula was "initially designed to be phased in over four years", that after the 2008-09 recession "a new four-year phase-in schedule was agreed upon" in 2010-11, that a "new six-year implementation plan" was agreed in 2012, and that "it took 17 years" in all. B29's table of inflation and phase-in adjustments covers 2007-08 to 2016-17 (ten fiscal years). B19 (NYSED handbook, Appendix D) says 2023-24 was "the third and final year of a 3-year phase-in" and lists phase-in factors that fall to 1.0000 from 2016-17. So the "3-year", "four-year" and "six-year" statements describe successive schedules; the span 2007-08 to 2023-24 is 17 years. A seven-, eight- or ten-year extension is not stated in any source opened.
- **Part C conflict (b), year full funding was reached.** B29 ("until the 2023-24 New York State budget—for Foundation Aid to first become fully funded"; "fully funded in the 2023-24 New York State budget"), B19 (handbook: "until the 2023-24 school year, the third and final year of a 3-year phase-in to fully fund Foundation Aid"), B30 (OSC: "even after Foundation Aid had been fully funded", SFY 2026 spending) and B35 (Regents, June 2025: "Foundation Aid fully phased in") agree on 2023-24 as the first fully funded year. B29 also quotes the 2021 settlement of the NYSER case as an agreement to fully fund Foundation Aid in the 2023-24 state budget. Note the aid-year label: the handbook ties it to the 2023-24 school year; B29 ties it to the 2023-24 state budget (state fiscal year 2023-24 is April 2023 to March 2024). No source opened gives an earlier or later year.
- **Gap Elimination Adjustment start year.** The statute (B34) reduces payments "for the two thousand eleven--two thousand twelve school year and thereafter" and sets zero from 2016-17. B29 (footnote) says it was enacted in 2011 and "remained in effect until 2017" and that cuts in 2009 to 2011 were offset by federal recovery funds. A Senate press release returned by a search (not opened or used) dates the first cuts to 2010. The statutory start is 2011-12.
- **Name of the 2007 act.** B41 (Aristy-Farer) calls it the "Budget and Reform Act of 2007 (codified at Education Law § 3602)". B37 and B36 identify it as chapter 57 of the Laws of 2007.

---

# New York source packet, Part C: the constitution and court cases

Researcher: source-researcher (Part C). Accessed 2026-12-20. Court opinions are from the Harvard Caselaw Access Project (static.case.law) unless a source says otherwise. In the saved texts, HCAP's printed page markers (*n) were converted to `=== PAGE n ===` lines; a few markers inside footnotes are unreliable, so footnote pinpoints say "n." and give the page of the footnote reference. Quotes are verbatim, including the reporter's own slips. Opinion-by line, concurrences and dissents are named in each source's Issuer line and in the fact labels.

Sequence in one view: Levittown trial court 1978 (C2), Appellate Division 1981 (C3), Court of Appeals 1982 (C4); R.E.F.I.T. and City of New York, both June 15, 1995 (C5, C6); CFE I June 15, 1995 (C7); CFE trial court 2001 (C8); CFE Appellate Division 2002 (C9); CFE II and Paynter 2003 (C10, C11); NYCLU 2005 (C12); CFE Appellate Division March 2006 (C13); CFE III November 2006 (C14); Hussein 2011 and 2012 (C15, C16); Aristy-Farer and NYSER 2016 and 2017 (C17, C18); small city districts (Maisto) 2016, 2017, 2021, 2023 and 2026 (C19, C20, C21, C22, C26); NYSER settlement 2021 (C23, C24, C25).

### C1. New York State Constitution, article XI, section 1 (Education Article), via NY Senate Open Legislation

- Type: constitution (official compilation)
- Issuer: New York State Senate, Open Legislation (The Laws of New York, Constitution)
- Date: Current text; the site shows "Viewing most recent revision (from 2014-09-22)"
- URL: https://www.nysenate.gov/legislation/laws/CNS/A11S1
- Accessed: 2026-12-20
- File: c-ny-const-art-xi-s1.txt
- Note: The page prints the section under the heading "Common schools". The site shows 2014-09-22 as the most recent revision date for this section; the sentence below is the whole of section 1.

**Fact:** N.Y. Const. art. XI, § 1 — Text of the Education Article

> Section 1. The legislature shall provide for the maintenance and support of a system of free common schools, wherein all the children of this state may be educated.

### C2. Board of Education, Levittown Union Free School District v. Nyquist, 94 Misc. 2d 466 (Sup. Ct., Nassau County 1978) (trial court), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, Nassau County (L. Kingsley Smith, J.)
- Date: June 23, 1978 (HCAP decision date; the Appellate Division gives the judgment date as December 22, 1978)
- URL: https://static.case.law/misc2d/94/html/0466-01.html
- Accessed: 2026-12-20
- File: c-levittown-trial-94-misc2d-466.txt
- Note: HCAP metadata: https://static.case.law/misc2d/94/CasesMetadata.json (file 0466-01). The trial court found for both groups of plaintiffs; the Court of Appeals reversed the declarations (C4). The Court of Appeals dissent describes the trial as lasting 122 days; that figure is not checked in this opinion.

**Fact:** 94 Misc. 2d at 475-476 — Plaintiffs: 27 school districts and 12 children; intervenors from New York City, Rochester, Buffalo and Syracuse

> The group of plaintiffs responsible for instituting the action as it was originally constituted are, for the sake of clarity and convenience, referred to as the "original plaintiffs”. This group is comprised of 27 school districts situated in 13 counties and 12 school children, represented by their parents or guardians, who are students in public elementary or secondary schools operated by seven of the plaintiff school districts. THE PLAINTIFFS-INTERVENORS After an action had been instituted by the original plaintiffs, a second group of plaintiffs sought and was granted the right to intervene in that action. That group is referred to as the "plaintiffs-intervenors” and sometimes as the "interveners.” It includes the Boards of Education of the Cities of New York, Rochester, Buffalo and Syracuse; the City of New York itself;

**Fact:** 94 Misc. 2d at 529-530 — Holding for the intervenor cities: municipal overburden, equal protection

> The plaintiffs-intervenors have established by evidence that has not been contradicted that the large cities labor under the following major school finance overburdens: The drain on large city tax dollars caused by the need to provide an enormous amount of noneducational services; the diminished value of the dollar allocated to city school purposes; the increased school costs caused by the far higher rates of student absenteeism prevailing in large city schools; and the increased costs caused by the far greater concentrations and numbers of disadvantaged, handicapped and other students with special needs. While the State aid statute on its face purports to accord equal treatment to all school districts, its failure to give effect to the overburdening factors affecting large city school districts has resulted in overstating the capacity of such districts to finance public education and thereby classifying them as less deserving of State aid. Such a classification bears no reasonable relation to the statute’s purpose of providing State aid to districts in proportion to their need. Because the State aid statute has been shown to operate in that way, it has in its operational effect created a classification which as to the plaintiffs-intervenors lacks a rational basis and is discriminatory.

**Fact:** 94 Misc. 2d at 528-529 — Holding on the Education Article: the State provides funds in a way that fails section 1 of article XI (without condemning local districts or local property taxes)

> Rather, it is the fact that such delegation has been made without adequate recognition of the varying capabilities of districts to raise educational funds through taxes levied on disparate real property tax bases and the failure of the State to correct disparities in the availability of locally raised educational funds by providing State aid sufficient to discharge its primary obligation. The manner in which the challenged system has been shown to operate has been summarized in previous portions of this decision and described in detail in the findings of fact. It would serve no useful purpose to repeat such matter here. It is sufficient to state that on the evidence adduced, the manner in which the State has been shown to provide funds for the "maintenance and support of a system of free common schools” fails to meet the obligation imposed by section 1 of article XI of the New York Constitution. The court emphasizes that in so concluding, it is not to be understood as having labelled as constitutionally impermissible the State’s use of local school districts in providing a system of free public schools. Nor is the court to be understood as ruling that the use of locally imposed real property taxes is constitutionally unacceptable.

**Fact:** 94 Misc. 2d at 537 — Remedy: prospective only; Legislature given the first opportunity; court retains jurisdiction

> Accordingly, the court’s conclusion that each group of plaintiffs is entitled to judgment declaring the challenged school finance system unconstitutional shall have prospective operation only. Such declaration, however, shall not prevent the continued operation of the State’s school system under existing statutes nor invalidate past or future obligations incurred for the operation of the school system 'pursuant to applicable statutes which shall continue in effect until changed by legislative action or until such time as operations under them are specifically enjoined by the court. (See Robinson v Cahill, 118 NJ Super 223, 280-281, mod and affd 62 NJ 473, cert den sub nom. Dickey v Robinson, 414 US 976; cf. Horton v Meskill, 172 Conn 615, 649-650, supra.) The court will retain jurisdiction of the action but otherwise withhold judicial intervention to afford the Legislature the opportunity to take appropriate action.

### C3. Board of Education, Levittown Union Free School District v. Nyquist, 83 A.D.2d 217 (2d Dep't 1981), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, Appellate Division, Second Department (Lazer, J.; Gibbons, J. concurring; Weinstein, J. concurring; Hopkins, J.P., concurring in part and dissenting in part)
- Date: October 26, 1981 (HCAP decision date)
- URL: https://static.case.law/ad2d/83/html/0217-01.html
- Accessed: 2026-12-20
- File: c-levittown-ad2-83-ad2d-217.txt
- Note: HCAP metadata: https://static.case.law/ad2d/83/CasesMetadata.json (file 0217-01). Modified C2 and was modified in turn by the Court of Appeals (C4).

**Fact:** 83 A.D.2d at 219 — Scope of the challenge and result: the finance system is constitutionally defective

> The educational command of New York’s Constitution is simple and direct: “The legislature shall provide for the maintenance and support of a system of free common schools, wherein all the children of the state may be educated.”1 That simple sentence comprises the essential constitutional underpinning for a multifaceted fiscal and administrative structure encompassing a central authority, more than 700 school districts, and over 4,000 schools in which some 200,000 professionals conduct the education of 3,000,000 of the State’s children. Twenty-seven of the school districts, four of the five largest cities in the State, and a number of school children and their parents have joined in challenging the statutory scheme under which the public educational system receives its fiscal support. Basing its conclusions on detailed findings of fact, the trial court (94 Mise 2d 466) has declared the public school finance system violative of the equal protection clauses of the State and Federal Constitutions and the education article of the State Constitution. Although we depart from a portion of the rationale for the trial court’s opinion and disagree with its determination of the Federal question, we concur with the ultimate conclusion — New York’s method of financing public education is constitutionally defective.

**Fact:** 83 A.D.2d at 269 — Disposition and vote

> Gibbons, J., concurs with Lazer, J.; Weinstein, J., concurs in a separate opinion; Hopkins, J. P., concurs in part and dissents in part in another opinion.

### C4. Board of Education, Levittown Union Free School District v. Nyquist, 57 N.Y.2d 27 (1982) ("Levittown"), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (opinion of the court by Jones, J.; Fuchsberg, J., dissenting)
- Date: June 23, 1982 (HCAP decision date)
- URL: https://static.case.law/ny-2d/57/html/0027-01.html
- Accessed: 2026-12-20
- File: c-nyquist-57-ny2d-27.txt
- Note: HCAP metadata: https://static.case.law/ny-2d/57/CasesMetadata.json (case id 4385882). Page markers in the saved text were converted to "=== PAGE n ===" lines (HCAP prints them as *n). Footnote text carries no reliable page marker, so footnote pinpoints below give the page of the footnote reference and "n." numbers. The trial court opinion (94 Misc. 2d 466, Sup. Ct., Nassau County, 1978) and the Appellate Division opinion (83 A.D.2d 217, 2d Dep't 1981) are in this packet as C2 and C3.

**Fact:** 57 N.Y.2d at 35 — Question and holding: the aid system does not violate equal protection or the education article

> The present amalgam of statutory prescriptions for State aid to local school districts for the maintenance and support of public elementary and secondary education does not violate the equal protection clause of either the Federal or the State Constitution nor is it unconstitutional under the education article of our State Constitution.

**Fact:** 57 N.Y.2d at 35 — Plaintiffs: 27 school districts and 12 students (original plaintiffs), and intervenors from New York City, Buffalo, Rochester and Syracuse; the 1974 suit

> The original plaintiffs by which the action was instituted in 1974 are the boards of education of 27 school districts located at various sites in the State and 12 students of public schools located in some of those districts. The intervenors, whose participation in the action was agreed to by the original parties, are the boards of education, officials, resident taxpayers, and students of the Cities of New York, Buffalo, Rochester and Syracuse, together with a federation of parent and parent-teacher associations in the City of New York. Defendants are the Commissioner of Education, the University of the State of New York, the State Comptroller and the Commissioner of Taxation and Finance of the State of New York.1

**Fact:** 57 N.Y.2d at 35-36 — What the plaintiffs said about the aid statutes and how the intervenor cities differed (municipal budgets supply local school money)

> It is the contention of the original plaintiffs (who are “property-poor” school districts) that the system for financing public schools presently in effect in this State (as principally set forth in Education Law, § 2022 [provision for local district financing]; and § 3602 [apportionment of State aid]) by which funds raised by locally imposed taxes are augmented by allocations of State moneys in accordance with a variety of formulas and grants, violates the equal protection clauses of both the State and the Federal Constitutions and the education article of our State Constitution because that system results in grossly disparate financial support (and thus grossly disparate educational opportunities) in the school districts of the State. The interveners, representing interests in school districts located in four of the largest cities in the State, also assert violations of the same State and Federal constitutional provisions as the result of circumstances said to be peculiar to cities which they contend place them in a position comparable to that of property-poor districts. Included in these circumstances, they assert, are special financial burdens borne by cities in four categories: (1) demands on municipal budgets (from which local funds for education are secured) for noneducation needs peculiar to cities (“municipal overburden”), (2) diminished purchasing power of the municipal education dollar, (3) significantly greater student absenteeism (with a resulting adverse effect both because of added operational costs and because State aid is largely allocated on the basis of average daily attendance), and (4) larger concentrations in cities of pupils with special educational needs, all four of which may be comprehended within the term “metropolitan overburden”.

**Fact:** 57 N.Y.2d at 37-38 — Earlier course of the case: trial of 23,000 pages, trial judgment for plaintiffs, divided Appellate Division, and the Court of Appeals disposition

> After an extended nonjury trial which produced 23,000 pages of transcript and 400 exhibits, the Justice presiding issued a judgment declaring that the State’s public school finance system violates both the equal protection clause (art I, § 11) and the education article (art XI, § 1) of the State Constitution and, as to the cities whose interests are represented by the intervenors, the equal protection clause (14th Arndt, § 1) of the Federal Constitution as well. The Appellate Division, by a divided court, modified the judgment of the trial court; while concurring in the determination that the provisions of the State Constitution had been violated, the appellate court rejected the conclusion that the intervenors had also established a violation of the Federal Constitution. Justice Hopkins, concurring in part and dissenting in part, rejected all claims of denial of equal protection, but concluded that the present “maze of convoluted intricacies and provisos” of State aid fails to constitute a “basic State-wide fiscal system for education” as required in his view by the education article of the State Constitution (83 AD2d 217, 267-268). We now modify the order of the Appellate Division and direct that judgment be entered declaring that the present admixture of statutory provisions for State aid to local school districts, considered in connection with the existing system for local financing, is constitutional under the equal protection clause of the Federal Constitution and under both the equal protection clause and the education article of the State Constitution.

**Fact:** 57 N.Y.2d at 38 n.2 — Dollar figures for 1981-82: $9.6 billion total, $4 billion State aid, $5.6 billion local taxes (footnote 2)

> For the year 1981-1982 there was expended $9.6 billion for public elementary and secondary education, $4 billion of State aid (the largest single item in the State budget) and $5.6 billion raised by local taxes.

**Fact:** 57 N.Y.2d at 40 — Court describes the State aid formula then in force (a formula supplementing local revenue to a minimum uniform per pupil expenditure, a flat grant per pupil, and save-harmless aid)

> apportioned as such funds are in accordance with a formula and variations thereof which supplement local school tax revenue only to the extent of assuring a minimum, uniform per pupil expenditure throughout the State, together with an additional flat grant for each pupil and “save harmless” or special aid provisions which are designed to compensate for inflationary increases in real property values and to ease the effect of decreasing pupil population.

**Fact:** 57 N.Y.2d at 44-45 — Court describes local financing and the $1,885 per pupil State aid figure; outside the cities, school funding is raised through district taxes

> Outside the cities in the State (in which school funding is a part of the total municipal fiscal process), funds for the support of the education program offered in the schools of a district are raised through the imposition of local taxes following voter authorization based on approval of a budget prepared and submitted by an elected board of education, reflecting the instructional program (within standards fixed by the State) perceived by the local board of education to be responsive to the needs and desires of the community. By way of assuring that a basic education will be provided and that a uniform, minimum expenditure per pupil will occur in each district, the Legislature has long provided for payment of supplementing State aid such that presently $1,885 per pupil (and, by a weighting computation, larger amounts for particular types of pupils) is available for education in each district.

**Fact:** 57 N.Y.2d at 46-47 — The $360 flat grant and save-harmless aid

> The State-wide $360-per-pupil flat grant provided by State aid legislation is immune from attack under the equal protection clause, for on its face there is no inequality in this per pupil distribution of State aid which is allocated to all school districts without differentiation. Nor does the fact that the “save harmless” or special aid grants accrue to the benefit of only those districts which stand to suffer identified harm by reason of changing property values or of diminishing pupil registration serve to invalidate the school financing system. In addition to the fact that only a minimal amount of State aid is distributed under this category, we cannot say that there is no rational basis for the Legislature’s selection of districts subject to these impacts as those for whom alleviating relief is appropriate and for its provision for such relief so long as the relief is uniformly available to school districts falling within the classifications.

**Fact:** 57 N.Y.2d at 41-42 — On the cities: municipal dollars from sources other than real property taxes; allocation is for municipal bodies

> municipal dollars flow into the cities’ treasuries from sources other than simply real property taxes — sources similarly not available to nonmunicipal school districts. The disbursement of the funds received from real estate taxes and such other sources and the decisions as to how they shall be allocated are decisions to be made by municipal governmental bodies.

**Fact:** 57 N.Y.2d at 47-48 — Education Article reading: no equality requirement; a statewide system assuring minimal acceptable facilities and services

> It is significant that this constitutional language — adopted in 1894 at a time when there were more than 11,000 local school districts in the State, with varying amounts of property wealth offering disparate educational opportunities — makes no reference to any requirement that the education to be made available be equal or substantially equivalent in every district. Nor is there any provision either that districts choosing to provide opportunities beyond those that other districts might elect or be able to offer be foreclosed from doing so, or that local control of education, to the extent that a more extensive program were locally desired and provided, be abolished. What appears to have been contemplated when the education article was adopted at the 1894 Constitutional Convention was a State-wide system assuring minimal acceptable facilities and services in contrast to the unsystematized delivery of instruction then in existence within the State. Nothing in the contemporaneous documentary evidence compels the conclusion that what was intended was a system assuring that all educational facilities and services would be equal throughout the State.6 The enactment mandated only that the Legislature provide for maintenance and support of a system of free schools in order that an education might be available to all the State’s children.7 There is, of course, a system of free schools in the State of New York. The Legislature has made prescriptions (or in some instances provided means by which prescriptions may be made) with reference to the minimum number of days of school attendance, required courses, textbooks, qualifications of teachers and of certain nonteaching personnel, pupil transportation, and other matters. If what is made available by this system (which is what is to be maintained and supported) may properly be said to constitute an education, the constitutional mandate is satisfied.

**Fact:** 57 N.Y.2d at 48-49 — Origin of "sound basic education" and the "gross and glaring inadequacy" caveat

> Interpreting the term education, as we do, to connote a sound basic education, we have no difficulty in determining that the constitutional requirement is being met in tiiis State, in which it is said without contradiction that the average per pupil expenditure exceeds that in all other States but two. There can be no dispute that New York has long been regarded as a leader in free public education. Because decisions as to how public funds will be allocated among the several services for which by constitutional imperative the Legislature is required to make provision are matters peculiarly appropriate for formulation by the legislative body (reflective of and responsive as it is to the public will), we would be reluctant to override those decisions by mandating an even higher priority for education in the absence, possibly, of gross and glaring inadequacy — something not shown to exist in consequence of the present school financing system.

**Fact:** 57 N.Y.2d at 49-50 — Disposition (declaration that the aid provisions violate neither Constitution)

> the order of the Appellate Division should be modified, without costs, to direct that the judgment of Supreme Court be modified by substituting for the declarations that the State’s school financing system violates the equal protection clause and the education article of the State Constitution a declaration that the present statutory provisions for allocation of State aid to local school districts for the maintenance and support of elementary and secondary public education are not violative of either Federal or State Constitution.

**Fact:** 57 N.Y.2d at 50 — Dissent (Fuchsberg, J.): the public school system does not meet the constitutional mandate

> I believe the sad record of this case demonstrates that in material manner the public school system of New York State, to which falls responsibility for the education of well over three million children, does not rise to the level dictated by a realistic reading of the State constitutional mandate for the “maintenance and support of a system of free common schools, wherein all the children of this state may be educated” (NY Const, art XI, § 1 [emphasis added]).

**Fact:** 57 N.Y.2d at 50 — Dissent (Fuchsberg, J.): what the Task Force and Governor Carey said after the lower-court rulings (the legislative and executive response)

> In this connection, it is worthy of special note, in a world where life and law must not live in separate compartments, that the Governor, responding to the decrees of the afore-mentioned courts, and quoting the Task Force’s statement that “in the education of children, the demands of morality are as compelling as the commands of legality”, recommended a five-year program to “make equal education opportunity a reality”.

### C5. Reform Educational Financing Inequities Today (R.E.F.I.T.) v. Cuomo, 86 N.Y.2d 279 (1995), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (Levine, J.)
- Date: June 15, 1995 (decided; argued January 3, 1995)
- URL: https://static.case.law/ny-2d/86/html/0279-01.html
- Accessed: 2026-12-20
- File: c-refit-86-ny2d-279.txt
- Note: HCAP metadata: https://static.case.law/ny-2d/86/CasesMetadata.json (case id 4436439). Decided the same day as Campaign for Fiscal Equity v. State, 86 N.Y.2d 307. Lower courts: Supreme Court, 152 Misc. 2d 714; Appellate Division, 199 A.D.2d 488 (both as cited in the opinion).

**Fact:** 86 N.Y.2d at 283 — Question and plaintiffs (R.E.F.I.T. for 40 member districts, 21 Long Island boards of education, taxpayers, parents and students)

> In this action for declaratory judgment we are asked to determine whether plaintiffs have stated a cause of action in their pleadings and supporting papers in which they seek a declaration that New York’s system for financing its public elementary and secondary schools is unconstitutional. Plaintiffs, Reform Educational Financing Inequities Today (R.E.F.I.T.), a not-for-profit membership organization suing on behalf of itself and 40 member school districts, the Boards of Education of 21 Long Island school districts participating individually, individual taxpayers, parents, and public school students residing in participating school districts, allege in their complaint that the statutory scheme by which New York finances its public schools violates the Education Article of the New York Constitution (art XI, § 1), and the Equal Protection Clauses of the Federal and State Constitutions.*

**Fact:** 86 N.Y.2d at 283 — Lower courts: Supreme Court dismissed; Appellate Division declared the scheme constitutional

> Supreme Court dismissed plaintiff’s complaint for failure to state a cause of action (152 Misc 2d 714), and the Appellate Division modified, on the law, by adding a provision to the Supreme Court judgment declaring New York’s school financing scheme constitutional and, as so modified, affirmed (199 AD2d 488). We agree with the courts below.

**Fact:** 86 N.Y.2d at 284 — Holding: even gross funding disparities do not state a claim; the Education Article guarantees a sound basic education, not equality

> However, even a claim of extreme disparity cannot demonstrate the "gross and glaring inadequacy” (id., at 48) we referred to in Levittown. The Education Article does not by its express terms contain an egalitarian component. Nor does a study of the history of the Article reveal an intent to preclude disparities in the funding for education or in relative educational opportunities among the State’s school districts. Instead, "the evident purpose of [the Education Article] was to deprive the legislature of discretion in relation to the establishment and maintenance of common schools, and to impose on that body the absolute duty to provide a general system of common schools” (3 Lincoln, Constitutional History of New York, at 554). Thus, the primary aim of the legislation was to constitutionalize the established system of common schools rather than to alter its substance (see, e.g., Report of Comm on Education and Funds Pertaining Thereto, 2 Documents of NY Constitutional Convention of 1894, Doc No. 62, at 3; Judd v Board of Educ., 278 NY 200, 210). That system consisted of 11,778 local school districts with varying amounts of property wealth which offered significantly disparate educational opportunities (Fortieth Ann Report of State Superintendent of Public Instruction, 6 NY Assembly Documents of 1894, Doc No. 42, at 76-83, 88-95). Clearly, equal educational opportunity was not the intended result of the amendment — an adequate education was.

**Fact:** 86 N.Y.2d at 284-285 — Holding applied to the claim

> Therefore, even accepting plaintiffs’ allegations of gross disparities between the amount of money spent on students in property-poor school districts and property-rich school districts, their cause of action based on a violation of the Educatian Article due to such disparities cannot survive this motion to dismiss. Giving plaintiffs’ submissions the benefit of every favorable inference, they simply do not state a claim that these disparities have caused students in the poorer districts to receive less than a sound basic education, which is all that they are guaranteed by our Constitution.

**Fact:** 86 N.Y.2d at 285 — Equal protection: rational basis; local control

> Moreover, neither in their pleadings and other submissions on this motion to dismiss, nor in their argument before this Court have plaintiffs advanced a legal or factual basis for us to overrule Levittowris equal protection analysis under the State and Federal Constitutions. In Levittown and again in Campaign for Fiscal Equity v State of New York (86 NY2d 307 [decided today]), we have made clear that the State educational financing system will be upheld if it is supported by a rational basis. The desire to provide local control of education provides such basis.

**Fact:** 86 N.Y.2d at 285 — Disposition

> Finally, rather than affirm the Appellate Division’s broad and definitive declaration of the constitutionality of the State educational financing system, we modify to declare that the school financing scheme of the State of New York has not been shown in this case to be unconstitutional

**Fact:** 86 N.Y.2d at 285 — Vote

> Chief Judge Kaye and Judges Simons, Titone, Bellacosa, Smith and Ciparick concur; Judge Smith concurring only in result.

### C6. City of New York v. State of New York, 86 N.Y.2d 286 (1995), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (Levine, J.; Ciparick, J. dissenting, Smith, J. concurring in the dissent; Kaye, Ch. J., taking no part)
- Date: June 15, 1995 (decided; argued February 16, 1995)
- URL: https://static.case.law/ny-2d/86/html/0286-01.html
- Accessed: 2026-12-20
- File: c-city-of-ny-86-ny2d-286.txt
- Note: HCAP file 0286-01 in https://static.case.law/ny-2d/86/CasesMetadata.json. The companion to CFE I (C9) and R.E.F.I.T. (C8), decided the same day. It bears on how the New York City school system could and could not sue.

**Fact:** 86 N.Y.2d at 289 — Plaintiffs and claims: the City, its Board of Education, Mayor and Chancellor

> The City of New York, Board of Education of the City, its Mayor and Chancellor of the City School District (hereinafter the municipal plaintiffs) have brought this action against the State and various State officials seeking declaratory and injunctive relief. They allege three causes of action in their amended complaint: (1) that the present State statutory scheme for funding public education denies the school children of New York City their educational rights guaranteed by the Education Article of the State Constitution (NY Const, art XI, § 1); (2) that the State’s funding of public schools provides separate and unequal treatment for the public schools of New York City in violation of the Equal Protection Clauses of the Federal and State Constitutions (US Const 14th Amend; NY Const, art I, § 11); and (3) that the disparate impact of the State’s funding scheme for public education on members of racial and ethnic minority groups in New York City violates title VI of the Federal Civil Rights Act of 1964 (42 USC § 2000d et seq.) as amended and its implementing regulations.

**Fact:** 86 N.Y.2d at 289 — Holding: municipal plaintiffs lack capacity to sue the State

> We agree with the courts below that the municipal plaintiffs lack the legal capacity to bring this suit against the State. Despite their contrary claims, the traditional principle throughout the United States has been that municipalities and other local governmental corporate entities and their officers lack capacity to mount constitutional challenges to acts of the State and State legislation.

**Fact:** 86 N.Y.2d at 306 — Vote line

> Judges Simons, Titone and Bellacosa concur with Judge Levine; Judge Ciparick dissents in a separate opinion in which Judge Smith concurs; Chief Judge Kaye taking no part.

### C7. Campaign for Fiscal Equity v. State of New York, 86 N.Y.2d 307 (1995) ("CFE I"), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (Ciparick, J.; Levine, J., concurring; Simons, J., Smith, J. and Ciparick, J., each dissenting in part)
- Date: June 15, 1995 (decided; argued February 16, 1995)
- URL: https://static.case.law/ny-2d/86/html/0307-01.html
- Accessed: 2026-12-20
- File: c-cfe-i-86-ny2d-307.txt
- Note: HCAP metadata: https://static.case.law/ny-2d/86/CasesMetadata.json (case id 4436656). Motion to dismiss stage: no funding order was made. Companion case City of New York v. State, 86 N.Y.2d 286 (municipal plaintiffs lacked capacity to sue), is cited here but not opened. The footnote pinpoints give the printed page of the footnote text.

**Fact:** 86 N.Y.2d at 312 — Question presented

> Thirteen years after we decided Board of Educ., Levittown Union Free School Dist. v Nyquist (57 NY2d 27) (hereinafter Levittown), we are again faced with a challenge to the constitutionality of New York State’s public school financing system. We are called upon to decide whether plaintiffs’ (Campaign for Fiscal Equity et al.) complaint pleads viable causes of action under the Education Article of the State Constitution, the Equal Protection Clauses of the State and Federal Constitutions, and title VI of the Civil Rights Act of 1964 and its implementing regulations.

**Fact:** 86 N.Y.2d at 312 — Plaintiffs and defendants

> Plaintiffs in this case are (1) Campaign for Fiscal Equity, Inc. (CFE), a not-for-profit corporation whose membership consists of community school boards, individual citizens, and a number of parent advocacy organizations; (2) 14 of New York City’s 32 school districts; and (3) individual students who attend New York City public schools and their parents. The defendants are New York State, the Governor, the Commissioner of Education, the Commissioner of Taxation and Finance, and the Majority and Minority Leaders of the Senate and Assembly.

**Fact:** 86 N.Y.2d at 313 — What the lower courts did

> Supreme Court granted defendants’ motion to the extent of dismissing all claims asserted on behalf of the plaintiff school districts on the ground that they lacked the legal capacity to sue.3 As to the remaining plaintiffs — CFE and the individual students and parents — the court dismissed their equal protection and title VI claims for failure to state a cause of action, but ruled that the complaint stated valid claims under the Education Article, the Antidiscrimination Clause of the State Constitution, and title Vi’s implementing regulations. The Appellate Division modified the order of Supreme Court by fully granting defendants’ motion to dismiss and dismissing the claims made under the Education Article, the Antidiscrimination Clause, and the title VI regulations for failure to state causes of action. The Appellate Division concluded that plaintiffs’ allegations that reduced resources have resulted in the failure to provide New York City school children with an opportunity to receive a minimally adequate education were conclusory in nature, and, in any event, embodied a theory "virtually identical to that advanced, fully tried and ultimately rejected on appeal in Levittown. ” (205 AD2d 272, 276.)

**Fact:** 86 N.Y.2d at 314 — What Levittown decided, as described here

> The Levittown plaintiffs consisted of 27 property-poor school districts, boards of education of 4 of the State’s 5 largest cities (including New York City), and a number of school children and their parents residing in the property-poor school districts. After a 122-day trial, Supreme Court issued a judgment declaring that the 1974 school financing system violated the Equal Protection Clauses of the Federal and State Constitutions and the Education Article of the State Constitution. The Appellate Division agreed, except as to the Federal equal protection claim. This Court modified, by substituting a declaration "that the present statutory provisions for allocation of State aid to local school districts for the maintenance and support of elementary and secondary public education are not violative of either Federal or State Constitution.” (Id., at 50.)

**Fact:** 86 N.Y.2d at 314-315 — Constitutional provision and the duty it creates

> Article XI, § 1 of the State Constitution, the Education Article, mandates that "[t]he legislature shall provide for the maintenance and support of a system of free common schools, wherein all the children of this state may be educated.” In Levittown, this Court examined the Education Article’s language and history and rejected the plaintiffs’ contention that the provision was intended to ensure equality of educational offerings throughout the State (57 NY2d 17, 47, supra). Rather, we stated, "[wjhat appears to have been contemplated when the Education Article was adopted at the 1894 Constitutional Convention was a State-wide system assuring minimal acceptable facilities and services in contrast to the unsystematized delivery of instruction then in existence within the State.” (Id. [emphasis added].) In order to satisfy the Education Article’s mandate, the system in place must at least make available an "education”, a term we interpreted to connote "a sound basic education” (id., at 48). The Court in Levittown acknowledged the existence of "significant inequalities in the availability of financial support for local school districts, ranging from minor discrepancies to major differences, resulting in significant unevenness in the educational opportunities offered.” (Id., at 38.) Nonetheless such unevenness of educational opportunity did not render the school financing system constitutionally infirm, unless it could be shown that the system’s funding inequities resulted in the deprivation of a sound basic education (id., at 47-48). The gravamen of the plaintiffs’ complaint in Levittown was that "property-rich districts have an ability to raise greater local tax revenue enabling them to provide enriched educational programs beyond the fiscal ability of the property-poor districts.” (57 NY2d, at 36.) Indeed, we specifically noted: "No claim is advanced in this case, however, by * * * plaintiffs * * * that the educational facilities or services provided in the school districts that they represent fall below the State-wide minimum standard of educational quality and quantity fixed by the Board of Regents; their attack is directed at the existing disparities in financial resources which lead to educational unevenness above that minimum standard.” (Id., at 38.) We recognized in Levittown that the Education Article imposes a duty on the Legislature to ensure the availability of a sound basic education to all the children of the State. Contrary to the dissenting expression of Judge Simons, we are unable to adopt the view that the constitutional language at issue is, in effect, hortatory. Indeed, we should not do so in the face of Levittown’s unambiguous acknowledgment of a constitutional floor with respect to educational adequacy. We conclude that a duty exists and that we are responsible for adjudicating the nature of that duty.

**Fact:** 86 N.Y.2d at 316 — Definition of a sound basic education

> That Article requires the State to offer all children the opportunity of a sound basic education (id.). 4 Such an education should consist of the basic literacy, calculating, and verbal skills necessary to enable children to eventually function productively as civic participants capable of voting and serving on a jury. If the physical facilities and pedagogical services and resources made available under the present system are adequate to provide children with the opportunity to obtain these essential skills, the State will have satisfied its constitutional obligation.

**Fact:** 86 N.Y.2d at 317 — The essentials

> The State must assure that some essentials are provided. Children are entitled to minimally adequate physical facilities and classrooms which provide enough light, space, heat, and air to permit children to learn. Children should have access to minimally adequate instrumentalities of learning such as desks, chairs, pencils, and reasonably current textbooks. Children are also entitled to minimally adequate teaching of reasonably up-to-date basic curricula such as reading, writing, mathematics, science, and social studies, by sufficient personnel adequately trained to teach those subject areas.

**Fact:** 86 N.Y.2d at 318 — Causal link plaintiffs must prove (and no funding order was made)

> A relevant issue at this point is whether plaintiffs can establish a correlation between funding and educational opportunity. In order to succeed in the specific context of this case, plaintiffs will have to establish a causal link between the present funding system and any proven failure to provide a sound basic education to New York City school children.

**Fact:** 86 N.Y.2d at 319 — Holding on the Education Article claim

> Taking as true the allegations in the complaint, as we must, plaintiffs allege and specify gross educational inadequacies that, if proven, could support a conclusion that the State’s public school financing system effectively fails to provide for a minimally adequate educational opportunity. We think it beyond cavil that the failure to provide the opportunity to obtain such fundamental skills as literacy and the ability to add, subtract and divide numbers would constitute a violation of the Education Article. In our view, plaintiffs have alleged facts which fit within a cognizable legal theory (see, Leon v Martinez, 84 NY2d 83, 87-88, supra). Accordingly, plaintiffs’ cause of action under the Education Article should be reinstated.

**Fact:** 86 N.Y.2d at 319-320 — Equal protection claim dismissed (Levittown rational basis; local control)

> Judges Simons, Titone, Bellacosa and Levine conclude that the second cause of action alleging that the State’s school financing scheme violates the Equal Protection Clauses of the Federal and State Constitutions (US Const 14th Amend; NY Const, art I, § 11) must be dismissed in light of our decision in Levittown.5 In Levittown, we followed San Antonio School Dist. v Rodriguez (411 US 1, reh denied 411 US 959, supra) in holding that education was not a fundamental right under the United States Constitution, and concluded as well that it was not a fundamental right under the State Constitution (57 NY2d, at 41-43). Therefore, we held, the rational basis test was the appropriate standard for equal protection analysis under both Constitutions (id.). We concluded in Levittown that any disparities in educational funding among school districts in the State arising from the State’s financing scheme were rationally based upon and reasonably related to a legitimate State interest, "the preservation and promotion of local control of education” (id., at 44).

**Fact:** 86 N.Y.2d at 324 — Footnote 4: no remedy or funding directive decided

> However, any discussion of funding or reallocation is premature, because the only issue before the Court at this time is whether plaintiffs have pleaded a viable cause of action under the Education Article. The question of remedies is not before the Court.

**Fact:** 86 N.Y.2d at 324 — Dollar figures alleged by plaintiffs (footnote 9)

> Plaintiffs complain that 74% of the State’s minority student population attend City schools, that minorities make up 81% of the City’s public school enrollment as compared to 17% of school enrollment outside the City, and that the City’s predominantly minority students receive 12% less State aid per pupil ($3,000) than the State-wide average ($3,400).

**Fact:** 86 N.Y.2d at 324-325 — Concurrence (Levine, J.): the complaint states an Education Article claim

> I join with the majority of this Court in holding that plaintiffs have failed to allege legally sufficient causes of action under the Equal Protection Clauses of the Federal and State Constitutions or under title VI of the Civil Rights Act of 1964, but have pleaded a valid cause of action under the United States Department of Education’s regulations implementing title VI. I am also of the view that, under our prevailing liberal pleading standards, the complaint states a cause of action based upon a violation of the Education Article of the State Constitution (NY Const, art XI, § 1).

**Fact:** 86 N.Y.2d at 333 — Dissent on the main point (Simons, J.): the duty is met if the State creates a statewide system and supports it; defining a sound basic education is for other branches

> My review of the history of the Education Article and our Levittown decision interpreting it (Board of Educ., Levittown Union Free School Dist. v Nyquist, 57 NY2d 27) (hereinafter Levittown) leads me to a different conclusion. I believe that the constitutional duty is satisfied if the State creates the structure for a State-wide system of schools in which children are given the opportunity to acquire an education and supports it. It is for other branches of government, not the courts, to define what constitutes a sound basic education and, assuming the State has not defaulted on its duty to establish a State-wide system and provide financial support, to ensure that the opportunity to be educated is available to all. In my view, plaintiffs have not successfully pleaded that the State has violated that duty.

**Fact:** 86 N.Y.2d at 359-360 — Vote line

> Majority opinion by Judge Ciparick and Judges Simons, Titone, Bellacosa, Smith and Levine concur; Judge Levine concurring in result as to the first cause of action based upon a violation of New York Constitution, article XI, § 1, the Education Article, in a separate opinion; Judge Simons dissenting in part and voting not to reinstate the first cause of action in a separate opinion; Judge Smith dissenting in part and voting to reinstate causes of action on behalf of the municipal plaintiffs as well as the nonmunicipal plaintiffs and to reinstate the second cause of action in its entirety, alleging violations of the Equal Protection Clauses of the Federal and State Constitutions in a separate opinion; and Judge Ciparick dissenting in part and voting to reinstate causes of action on behalf of the municipal plaintiffs as well as the nonmunicipal plaintiffs and to reinstate the second cause of action insofar as it asserts a violation of the Equal Protection Clause of the State Constitution, for reasons stated in Judge Smith’s dissenting-in-part opinion; Chief Judge Kaye taking no part.

### C8. Campaign for Fiscal Equity v. State of New York, 187 Misc. 2d 1 (Sup. Ct., N.Y. County 2001) (trial court decision after trial), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, New York County (DeGrasse, J.)
- Date: January 9, 2001 (HCAP decision date)
- URL: https://static.case.law/misc2d/187/html/0001-01.html
- Accessed: 2026-12-20
- File: c-cfe-trial-187-misc2d-1.txt
- Note: HCAP metadata: https://static.case.law/misc2d/187/CasesMetadata.json (case id 1233114). The Court of Appeals in CFE II (100 N.Y.2d at 902) gives the trial date range and the January 9, 2001 date. The saved text has page-marker slips from HCAP; pinpoints for passages inside long footnotes may be off.

**Fact:** 187 Misc. 2d at 3 — Plaintiffs and the claims tried (October 12, 1999 to May 15, 2000)

> Plaintiffs, comprised of students, parents and organizations concerned with education issues, challenge New York State’s funding of New York City’s public schools. After pretrial motion practice, appeals, and discovery, two claims were tried before this court from October 12, 1999 to May 15, 2000.

**Fact:** 187 Misc. 2d at 3 — State's defenses

> The defendants who remained in the case by the time of trial, New York State, Governor George Pataki, and State Tax Commissioner Michael Urbach, vigorously dispute these claims.

**Fact:** 187 Misc. 2d at 4 — Holding

> The court holds that the education provided New York City students is so deficient that it falls below the constitutional floor set by the Education Article of the New York Constitution. The court also finds that the State’s actions are a substantial cause of this constitutional violation.

**Fact:** 187 Misc. 2d at 83 — The court on the State aid system: complex, opaque, and not aligned to need

> The evidence demonstrates that the State aid distribution system is unnecessarily complex and opaque. It is purportedly based on an array of often conflicting formulas and grant categories that are understood by only a handful of people in State government.

**Fact:** 187 Misc. 2d at 89 — The court on New York City's share of State aid increases (fixed percentage)

> State budget documents reflect that New York City receives a fixed percentage share of any annual increase in State aid for education. The target has been 38.86%

**Fact:** 187 Misc. 2d at 113-114 — Remedy: no detailed remedy; Legislature first; threshold task of finding the cost

> The court will not at this time prescribe a detailed remedy for these violations. Rather it is the Legislature that must, in the first instance, take steps to reform the current system. The Legislature must be given the first opportunity to reform the current system for several related reasons. First, the Court of Appeals held in its 1995 decision that the State Constitution “imposes a duty on the Legislature to ensure the availability of a sound basic education to all the children of the State” (86 NY2d 307, 315, supra). Second, this action has focused principally on how the current system affects New York City, but any remedy will necessarily involve the entire State. The Legislature is in a better position to gauge the effects of reform on the State as a whole. Third, the Legislature is better positioned to work with the Governor and other governmental actors who have a role in reforming the current educational system. In particular, the Regents, SED and BOE have far greater expertise than this court in crafting solutions to the educational problems discussed in this opinion. This expertise should guide the State as it reforms the current system. There is no need, at least at this time, for the court to supersede the Legislature, the Governor, the State Education Department, and the Regents in imposing a remedy.

**Fact:** 187 Misc. 2d at 115 — Remedy guidelines for reform of the funding system

> In the course of reforming the school finance system, a threshold task that must be performed by defendants is ascertaining, to the extent possible, the actual costs of providing a sound basic education in districts around the State. Once this is done, reforms to the current system of financing school funding should address the shortcomings of the current system by, inter alia: 1. Ensuring that every school district has the resources necessary for providing the opportunity for a sound basic education. 2. Taking into account variations in local costs. 3. Providing sustained and stable funding in order to promote long-term planning by schools and school districts. 4. Providing as much transparency as possible so that the public may understand how the State distributes school aid. 5. Ensuring a system of accountability to measure whether the reforms implemented by the Legislature actually provide the opportunity for a sound basic education and remedy the disparate impact of the current finance system.

### C9. Campaign for Fiscal Equity v. State of New York, 295 A.D.2d 1 (1st Dep't 2002), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, Appellate Division, First Department (Lerner, J.; Tom, J.P., concurring; Saxe, J., dissenting in part)
- Date: June 25, 2002 (HCAP decision date)
- URL: https://static.case.law/ad2d/295/html/0001-01.html
- Accessed: 2026-12-20
- File: c-cfe-ad1-295-ad2d-1.txt
- Note: HCAP metadata: https://static.case.law/ad2d/295/CasesMetadata.json (case id 1092725). Reversed C8. The Court of Appeals in CFE II (C10) reversed this decision in part.

**Fact:** 295 A.D.2d at 3 — Holding: the trial court applied an improper standard

> The “sound basic education” standard enunciated by the Court of Appeals in Campaign for Fiscal Equity v State of New York (86 NY2d 307) requires the State to provide a minimally adequate educational opportunity, but not, as the IAS court held, to guarantee some higher, largely unspecified level of education, as laudable as that goal might be. Since the court, after a trial of the issues, applied an improper standard, we reverse.

**Fact:** 295 A.D.2d at 4 — Plaintiffs and when the action began

> Plaintiffs, students, parents and organizations concerned with education issues, commenced this action in May 1993 for a declaratory judgment and injunctive relief, on the ground that the State’s public school financing system violated the Education Article of the State Constitution (NY Const, art XI, § 1), the Equal Protection Clauses of the Federal and State Constitutions (US Const 14th Amend; NY Const, art I, § 11), the Anti-Discrimination Clause of the State Constitution

**Fact:** 295 A.D.2d at 37 — Disposition

> Order and judgment (one paper), Supreme Court, New York County, entered January 31, 2001, reversed, on the law and the facts, without costs, a declaration made in favor of the State of New York that the State’s educational funding system does not contravene the constitutional Education Article, and the claim under the Department of Education implementing regulations and 42 USC § 1983 dismissed.

**Fact:** 295 A.D.2d at 28 — Partial dissent (Saxe, J.): the funding level violates the Education Article and the finding of violation should be affirmed

> Saxe, J. (dissenting in part). The Education Article of the New York State Constitution (NY Const, art XI, § 1), mandates that every public school student be provided. with the opportunity to obtain a sound basic education

### C10. Campaign for Fiscal Equity v. State of New York, 100 N.Y.2d 893 (2003) ("CFE II"), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (Kaye, Ch. J.; Smith, J., concurring; Read, J., dissenting; Graffeo, J., taking no part)
- Date: June 26, 2003 (decided; argued May 8, 2003)
- URL: https://static.case.law/ny-2d/100/html/0893-01.html
- Accessed: 2026-12-20
- File: c-cfe-ii-100-ny2d-893.txt
- Note: HCAP metadata: https://static.case.law/ny-2d/100/CasesMetadata.json (case id 579690). Decided the same day as Paynter v. State, 100 N.Y.2d 434. Modified and reversed the Appellate Division (C9) and remitted to Supreme Court. Dollar figures at 905 (1996-97 funding), 927 (STAR) and 941 (Read, J.) are the Court's or the dissent's descriptions, not orders.

**Fact:** 100 N.Y.2d at 901-902 — Constitutional provision and the question: the funding system for New York City schoolchildren

> We begin with a unanimous recognition of the importance of education in our democracy. The fundamental value of education is embedded in the Education Article of the New York State Constitution by this simple sentence: “The legislature shall provide for the maintenance and support of a system of free common schools, wherein all the children of this state may be educated” (NY Const, art XI, § 1). Plaintiffs claim that the State has violated this mandate by establishing an education financing system that fails to afford New York City’s public schoolchildren the opportunity guaranteed by the Constitution. Plaintiffs additionally claim that the State’s method of school funding

**Fact:** 100 N.Y.2d at 902-903 — What CFE I decided and what happened at trial (72 witnesses, 4,300 exhibits, January 9, 2001) and in the Appellate Division

> This case does not arrive before us on a blank slate. On June 15, 1995 — precisely eight years ago — we denied the State’s motion to dismiss plaintiffs’ claims, thereby resolving three issues of law that now become the starting point for our decision (Campaign for Fiscal Equity v State of New York, 86 NY2d 307 [1995] [CFE]). First, echoing Board of Educ., Levittown Union Free School Dist. v Nyquist (57 NY2d 27 [1982] [Levittown]), in CFE we recognized that by mandating a school system “wherein all the children of this state may be educated,” the State has obligated itself constitutionally to ensure the availability of a “sound basic education” to all its children. (86 NY2d at 314.) Second, we made clear that this Court is responsible for adjudicating the nature of that duty, and we provided a template, or outline, of what is encompassed within a sound basic education. And third, we concluded from the pleadings that plaintiffs had alleged facts that, if proved, would constitute a violation of the State’s constitutional duty as well as the federal regulations. The actual quality of the educational opportunity in New York City, the correlation between the State’s funding system and any failure to fulfill the constitutional mandate, and any justification for claimed discriminatory practices involve fact questions. For that reason, we remitted the matter to the trial court for development of the record. Extensive discovery ensued. Trial commenced on October 12, 1999 and the last witness left the stand seven months later, on May 15, 2000. Based on the testimony of 72 witnesses and on 4,300 exhibits, the trial court on January 9, 2001 determined that the State over many years had consistently violated the Education Article of the Constitution. In keeping with our directive, the trial court first fleshed out the template for a sound basic education that we had outlined in our earlier consideration of the issue. To determine whether the State actually satisfied that standard the court then reviewed the various necessary instructional “inputs” we had identified, and concluded that in most of these the New York City schools were deficient. The trial court further held that the “outputs” — test results and graduation rates — likewise reflected systemic failure and that the State’s actions were a substantial cause of the constitutional violation. Finally, the court found a violation of title VI, and directed defendants to put in place systemic reforms. A divided Appellate Division reversed, on the law and facts. The majority rejected the trial court’s definition of a sound basic education, as well as the bulk of Supreme Court’s findings of fact concerning inputs, outputs and causation. Lastly — and on this point the panel was united — the Appellate Division concluded that plaintiffs’ title VI claim failed in light of Alexander v Sandoval (532 US 275 [2001]), which postdated the trial court’s decision. Plaintiffs appealed to us as of right on constitutional grounds.

**Fact:** 100 N.Y.2d at 904 — The aid formula then in force: Education Law 3602, operating aid by combined wealth ratio and attendance; many aid categories

> Almost half of the state aid component consists of operating aid, which is allocated using a complex statutory formula that apportions various categories of aid based on a district’s combined wealth ratio — which measures its ability to generate revenue — and student attendance (see Education Law § 3602). The statute contains extensive prescriptions regarding how districts may use funds, and it is perhaps the proliferation of highly specific aid categories that most differentiates the current section 3602 from its shorter, simpler predecessors (see e.g. L 1962, ch 657, § 3).

**Fact:** 100 N.Y.2d at 905 — Dollar figures for 1996-97: $10.4 billion State aid of $26 billion; $9,321 per pupil; New York City $8,171

> That year, statewide, the State provided 39.9% of all public school funding — $10.4 billion out of a total of $26 billion— while districts provided 56% and the federal government four percent. These figures represented an investment of $9,321 per pupil, $3,714 of it by the State. Per-pupil expenditures in the New York City public schools, at $8,171, were lower than in three quarters of the State’s districts, including all the other “large city” districts, as classified by the SED. The State’s dollar contribution to this figure was also lower, at $3,562, than its average contribution to other districts; and the City’s, at about $4,000, was likewise lower than the average local contribution in other districts.

**Fact:** 100 N.Y.2d at 908 — Standard: a meaningful high school education, not pegged to eighth or ninth grade

> The issue to be resolved by the evidence is whether the State affords New York City schoolchildren the opportunity for a meaningful high school education, one which prepares them to function productively as civic participants. This is essentially the question the trial court addressed, and we conclude that the Appellate Division erred to the extent that it founded a judgment for defendants upon a much lower, grade-specific level of skills children are guaranteed the chance to achieve.

**Fact:** 100 N.Y.2d at 913-914 — Finding: inputs inadequate

> In sum, considering all of the inputs, we conclude that the trial court’s findings should be reinstated, as indicated, and that the educational inputs in New York City schools are inadequate. There are certainly City schools where the inadequacy is not “gross and glaring” (Levittown, 57 NY2d at 48). Some of these schools may even be excellent. But tens of thousands of students are placed in overcrowded classrooms, taught by unqualified teachers, and provided with inadequate facilities and equipment. The number of children in these straits is large enough to represent a systemic failure. A showing of good test results and graduation rates among these students — the “outputs” — might indicate that they somehow still receive the opportunity for a sound basic education. The showing, however, is otherwise.

**Fact:** 100 N.Y.2d at 918-919 — Finding: outputs and inputs both show no sound basic education opportunity

> We conclude that the trial court’s assessment of exam results, like its assessment of completion rates, better comports with the weight of the credible evidence, and supports its conclusion that, whether measured by the outputs or the inputs, New York City schoolchildren are not receiving the constitutionally-mandated opportunity for a sound basic education.

**Fact:** 100 N.Y.2d at 919 — Finding: causation established

> As we noted in CFE, in order to prevail plaintiffs must “establish a correlation between funding and educational opportunity * * * a causal link between the present funding system and any proven failure to provide a sound basic education to New York City school children” (86 NY2d at 318). The trial court reasoned that the necessary “causal link” between the present funding system and the poor performance of City schools could be established by a showing that increased funding can provide better teachers, facilities and instrumentalities of learning (187 Mise 2d at 68). We agree that this showing, together with evidence that such improved inputs yield better student performance, constituted plaintiffs’ prima facie case, which plaintiffs established.

**Fact:** 100 N.Y.2d at 925 — Remedy approach: neither extreme; court will not micromanage

> Both extremes are problematic. We are, of course, mindful — as was the trial court — of the responsibility, underscored by the State, to defer to the Legislature in matters of policy-making, particularly in a matter so vital as education financing, which has as well a core element of local control. We have neither the authority, nor the ability, nor the will, to micromanage education financing. By the same token, in plaintiffs’ favor, it is the province of the Judicial branch to define, and safeguard, rights provided by the New York State Constitution, and order redress for violation of them. Surely there is a remedy more promising, and ultimately less entangling for the courts, than simply directing the parties to eliminate deficiencies, as the State would have us do.

**Fact:** 100 N.Y.2d at 927 — The trial court's remedy guidelines, and the STAR figure ($2.7 billion) the Court mentions

> Presumably the dissent cites this figure as proof that any inequalities in the funding system have been remedied since trial. But under Levittown and CFE, plaintiffs have a right not to equal state funding but to schools that provide the opportunity for a sound basic education. Aside from this, even assuming the 2002-2003 figures — which were not part of the record — were properly before us, the dissent misstates their significance. They are based on total aid-able pupil units (TAPU) (Education Law § 3602 [8] [ii]) and thus would demonstrate not that the City’s funding share equaled its enrollment share, but that its funding share equaled its attendance share — a significant difference given evidence that City schools are beset by truancy. Further, the figures do not reflect STAR tax relief, a $2.7 billion program in the year on which the dissent has focused (see New York State Division of the Budget, Education Unit, Description of 2002-03 New York State School Aid Programs, at 30, table II-B). STAR enables homeowners to pay lower property taxes to fund the school system

**Fact:** 100 N.Y.2d at 928 — The Big Five city districts are fiscally dependent and cannot levy school property taxes

> The school districts in New York City, Buffalo, Yonkers, Syracuse and Rochester — unlike every other district in the State — are “fiscally dependent”: they lack the authority to levy property taxes to support education.

**Fact:** 100 N.Y.2d at 930 — Share of State aid; funding level as ascertainable starting point; cost study limited to New York City

> Thus, the political process allocates to City schools a share of state aid that does not bear a perceptible relation to the needs of City students. While we do not join the trial court in ordering that the process be made as transparent as possible, we do agree that the funding level necessary to provide City students with the opportunity for a sound basic education is an ascertainable starting point. Once the necessary funding level is determined, the question will be whether the inputs and outputs improve to a constitutionally acceptable level. Other questions about the process — such as how open it is and how the burden is distributed between the State and City — are matters for the Legislature desiring to enact good laws. In view of the alternatives that the parties have presented, we modify the trial court’s threshold guideline that the State ascertain “the actual costs of providing a sound basic education in districts around the State” (187 Mise 2d at 115). The State need only ascertain the actual cost of providing a sound basic education in New York City.10 Reforms to the current system of financing school funding and managing schools should address the shortcomings of the current system by ensuring, as a part of that process, that every school in New York City would have the resources necessary for providing the opportunity for a sound basic education.

**Fact:** 100 N.Y.2d at 930 — Deadline: July 30, 2004

> The process of determining the actual cost of providing a sound basic education in New York City and enacting appropriate reforms naturally cannot be completed overnight, and we therefore recognize that defendants should have until July 30, 2004 to implement the necessary measures.

**Fact:** 100 N.Y.2d at 932 — Disposition

> Accordingly, the order of the Appellate Division should be modified and the case remitted to Supreme Court for further proceedings in accordance with this opinion, and as so modified affirmed, with costs to plaintiffs.

**Fact:** 100 N.Y.2d at 948 — Dissent (Read, J.): standard illusory, causation unproved, remedy beyond judicial function

> This case is not about whether education is important for the vitality of our democracy — of course, it is. This case is not about whether the children who attend New York City’s public schools require more than an eighth-grade education to meet the demands of today’s world — of course, they do. This case is not about whether New York City’s public schools have too often failed to furnish our children the learning opportunities that they deserve — of course, they have. These are obvious truths, universally acknowledged, which have lately spurred the most significant education reform effort in the history of the New York City public school system. Rather, this case is about whether the perceived shortcomings of New York City’s public schools are constitutional infirmities under the Education Article attributable to inadequate state funding. On a more fundamental level, this case is about whether the courts or the Legislature and the Executive should set education policy for our public schools. Because the constitutional standard crafted by the majority to define a “sound basic education” is illusory, because the causal connection between the level of state aid and any deficiencies in New York City’s public schools is not proven, and because the majority’s proposed remedy exceeds the prudential bounds of the judicial function, I respectfully dissent.

**Fact:** 100 N.Y.2d at 941-942 — Dissent's description of the aid system: about 54 formulas distributing about $13 billion; basic operating aid $5 to $6 billion

> The State uses a system comprised of about 54 formulas to distribute about $13 billion of state aid. Historically, New York City has received close to 34% of the total of state aid. For 1999, New York City’s Board of Education had a budget of $9.8 billion. The average per-pupil expenditure for that year was $8,957. The roughly 1.1 million public school students in New York City make up 37% of the total state student population. About 73% of New York City students qualify for the federal government’s free or reduced price lunch program that is targeted to poor students. About 72% are African-American or Hispanic. About 80% of all state students with limited English proficiency attend New York City public schools. A substantial number of New York City students are said to be at risk of doing poorly in school because of socioeconomic disadvantages, including poverty, race and limited English proficiency. The record establishes that these students need more help than others in order to meet educational goals, such as extended school programs, remedial instruction, and support services. The most important category of formulas is termed basic operating aid, which distributes $5 to $6 billion of state aid based on weighted attendance and wealth of school districts. Although we held in Board of Educ., Levittown Union Free School Dist. v Nyquist (57 NY2d 27 [1982]) that the Education Article does not require equality of educational resources, operating aid seeks to have a wealth equalizing effect by giving more to low-value property districts and less to high-value property districts. Operating aid also distributes flat grants to each district regardless of the level of wealth.

**Fact:** 100 N.Y.2d at 959 — Vote line

> Judges Smith, Ciparick and Rosenblatt concur with Chief Judge Kaye; Judge Smith concurs in a separate concurring opinion; Judge Read dissents in another opinion; Judge Graffeo taking no part.

### C11. Paynter v. State of New York, 100 N.Y.2d 434 (2003), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (Kaye, Ch. J.; Smith, J., dissenting)
- Date: June 26, 2003 (decided; argued May 8, 2003)
- URL: https://static.case.law/ny-2d/100/html/0434-01.html
- Accessed: 2026-12-20
- File: c-paynter-100-ny2d-434.txt
- Note: HCAP metadata: https://static.case.law/ny-2d/100/CasesMetadata.json (case id 579705). A Rochester City School District case; the claim was about concentration of poverty and racial isolation, not funding levels. Decided the same day as CFE II (C10).

**Fact:** 100 N.Y.2d at 437-438 — Question and holding: no Education Article claim without allegation of inadequate inputs

> This appeal, like Campaign for Fiscal Equity v State of New York (100 NY2d 893 [2003] [decided today] [CFE II\), claims that the State failed in its promise, made in the Education Article of the State Constitution, to afford its children the opportunity for a sound basic education (NY Const, art XI, § 1). This appeal is unlike CFE II geographically — it concerns the Rochester City School District (RCSD) rather than New York City; procedurally — it is here after dismissal of the complaint on a pleadings motion rather than after trial; and perhaps most significantly of all, conceptually. Whereas CFE II premised its action on the State’s failure to fund the New York City education system, plaintiffs here claim no inadequacy of teaching, facilities or instrumentalities of learning. Rather, they charge that the State’s fault lies in practices and policies that have resulted in high concentrations of racial minorities and poverty in the school district, leading to abysmal student performance. We agree with the Appellate Division that plaintiffs’ novel theory does not constitute a claim under the Education Article, and the complaint was therefore correctly dismissed.

**Fact:** 100 N.Y.2d at 438 — Plaintiffs: 15 Rochester schoolchildren; defendants

> Plaintiffs are 15 African-American schoolchildren who reside in the City of Rochester and attend public schools in the RCSD. They purport to represent a class of all children, and a subclass of racial minority children, who attend these schools. Defendants are the State of New York, the Regents of the University of the State of New York and their Chancellor, the New York State Education Department and its Commissioner (collectively, the State), and the RCSD and all 24 suburban school districts located wholly or partly within Monroe. County (School Districts).

**Fact:** 100 N.Y.2d at 438-439 — Plaintiffs did not allege inadequate funding or inputs

> Plaintiffs do not, however, allege that the substandard academic performance in their schools stems from any lack of funds or inadequacy in the teaching, facilities or instrumentalities of learning in the RCSD. Their premise that the State violates the Education Article thus rests not on a lack of education funding but on its failure to mitigate demographic factors that may affect student performance.

**Fact:** 100 N.Y.2d at 470 — Vote line

> Judges Ciparick, Rosenblatt and Graffeo concur with Chief Judge Kaye; Judge Read concurs in result only; Judge Smith dissents in a separate opinion.

### C12. New York Civil Liberties Union v. State of New York, 4 N.Y.3d 175 (2005), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (Kaye, Ch. J.; Read, J. and R.S. Smith, J., concurring only in result)
- Date: February 15, 2005 (decided; argued January 11, 2005)
- URL: https://static.case.law/ny3d/4/html/0175-01.html
- Accessed: 2026-12-20
- File: c-nyclu-4-ny3d-175.txt
- Note: HCAP metadata: https://static.case.law/ny3d/4/CasesMetadata.json (case id 618867). A school-by-school claim about 27 schools in 12 districts outside New York City.

**Fact:** 4 N.Y.3d at 178 — Plaintiffs and question

> Plaintiffs bring suit against the State and its agencies responsible for education, alleging that students in 27 named schools outside of New York City are being denied the opportunity for a sound basic education.1 Although plaintiffs raise two separate claims, one alleging a constitutional violation and the other a regulatory violation, both in effect request the same relief—-that the State determine the causes of failure of each of the cited schools, and do something to correct it. We agree with the courts below that plaintiffs’ complaint fails to state a cause of action.

**Fact:** 4 N.Y.3d at 178-179 — Elements of an Education Article claim

> Fundamentally, an Education Article claim requires two elements: the deprivation of a sound basic education, and causes attributable to the State. As our case law makes clear, even gross educational inadequacies are not, standing alone, enough to state a claim under the Education Article. Plaintiffs’ failure to sufficiently plead causation by the State is fatal to their claim.

**Fact:** 4 N.Y.3d at 182 — A claim must plead district-wide failure

> Thus, because school districts, not individual schools, are the local units responsible for receiving and using state funding, and the State is responsible for providing sufficient funding to school districts, a claim under the Education Article requires that a district-wide failure be pleaded.

**Fact:** 4 N.Y.3d at 184 — Vote line

> Judges G.B. Smith, Ciparick, Rosenblatt and Graffeo concur; Judges Read and R.S. Smith concur only in result.

### C13. Campaign for Fiscal Equity, Inc. v. State of New York, 29 A.D.3d 175 (1st Dep't 2006), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, Appellate Division, First Department (Buckley, P.J.)
- Date: March 23, 2006 (HCAP decision date)
- URL: https://static.case.law/ad3d/29/html/0175-01.html
- Accessed: 2026-12-20
- File: c-cfe-ad1-2006-29-ad3d-175.txt
- Note: HCAP metadata: https://static.case.law/ad3d/29/CasesMetadata.json (file 0175-01). This is the decision CFE III (C14) reviewed. The Appellate Division opinion states that there was a dissent; its text was not read for this packet.

**Fact:** 29 A.D.3d at 177 — Holding: appropriation of the constitutionally required funding in the fiscal year beginning April 1, 2006; range $4.7 billion to $5.63 billion

> We hold that the State, in enacting a budget for the fiscal year commencing April 1, 2006, must appropriate the constitutionally required funding for the New York City schools. Our disagreement with the dissent lies only in our adherence to well-established constitutional doctrine that it is for the Governor and the Legislature, not the courts, to adopt a dollar-specific budget. The record establishes a range of between $4.7 billion and $5.63 billion, a difference of $930 million, in additional annual operating funds, that would satisfy the State’s constitutional education funding obligations.

**Fact:** 29 A.D.3d at 179 — What the Legislature did after CFE II: 2004 extraordinary session, $740 million statewide, $300 million to New York City

> Despite the Legislature’s thereafter having been called into extraordinary session and passing a budget in 2004 increasing statewide school funding by $740 million, of which $300 million would go to the New York City schools, the deadline passed without an agreement on additional court-ordered funding for New York City schools.

### C14. Campaign for Fiscal Equity, Inc. v. State of New York, 8 N.Y.3d 14 (2006) ("CFE III"), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (Pigott, J.; Rosenblatt, J., concurring; Kaye, Ch. J., concurring in part and dissenting in part, Ciparick, J. concurring with her)
- Date: November 20, 2006 (decided; argued October 10, 2006)
- URL: https://static.case.law/ny3d/8/html/0014-01.html
- Accessed: 2026-12-20
- File: c-cfe-iii-8-ny3d-14.txt
- Note: HCAP metadata: https://static.case.law/ny3d/8/CasesMetadata.json (case id 5693074). Slip in HCAP text: at page 26-27 the opinion prints "$9,179 billion" for the capital program; at page 32 it prints "$9.179 billion". The text is quoted as printed; the first looks like a typographical slip in the reporter. The Appellate Division decision it reviewed is 29 A.D.3d 175 (C13).

**Fact:** 8 N.Y.3d at 19-20 — Question and holding: the $1.93 billion estimate was reasonable

> In this third appeal by plaintiffs Campaign for Fiscal Equity, Inc. (CFE), et al., we address the cost of providing children in New York City’s public schools with a sound basic education. The State estimated this cost to include a minimum of $1.93 billion, in 2004 dollars, in additional annual operating funds. We conclude that this estimate was a reasonable one and that the courts should defer to this estimate, appropriately updated.

**Fact:** 8 N.Y.3d at 21 — What CFE II ordered and the July 30, 2004 deadline

> Accordingly we directed the State to ensure, by means of “[r]eforms to the current system of financing school funding and managing schools . . . that every school in New York City would have the resources necessary for providing the opportunity for a sound basic education” (100 NY2d at 930). Noting that “the political process allocates to City schools a share of state aid that does not bear a perceptible relation to the needs of City students” (id.), we instructed the State to ascertain the actual cost of providing a sound basic education in New York City, rather than the state as a whole (id.). We also held that “the new scheme should ensure a system of accountability to measure whether the reforms actually provide the opportunity for a sound basic education” (id.). We gave the State a deadline of July 30, 2004 by which to implement the necessary measures (id.) and remitted to Supreme Court for further proceedings in accordance with our opinion (100 NY2d at 932).

**Fact:** 8 N.Y.3d at 23 — Zarb Commission and the spending gap calculation: $1.93 billion to $2.53 billion for New York City; weights of 2.1, 1.35 and 1.2

> The coefficients by which the base expenditures were multiplied were 2.1 for students with disabilities, 1.35 for economically disadvantaged students, and 1.2 for students with limited English proficiency. S & P cautioned that it was not in a position to recommend explicitly the set of weightings it applied.

**Fact:** 8 N.Y.3d at 23-24 — Spending gap results

> Applying the GCEI, the estimated spending gaps for New York City ranged from $1.93 billion to $2.53 billion and the statewide spending gaps from $2.45 billion to $3.39 billion, depending on which criterion for successful school districts was used. (New York City’s spending gap thus comprised 74% to 79% of the State’s total gap.) When the NY RCI was applied, the estimated spending gaps were larger, ranging from $4.05 billion to $4.69 billion for New York City, and $4.61 billion to $5.57 billion statewide.3 Applying the GCEI and the Board of Regents approach to identifying successful schools, the spending gap for New York City, in 2004 dollars, was $1.93 billion.

**Fact:** 8 N.Y.3d at 24-25 — What the Legislature did after CFE II: 2004 extraordinary session bill not enacted; $300 million passed

> Governor Pataki convened the Legislature in extraordinary session on July 20, 2004, and proposed a program bill to the Senate, incorporating the Zarb Commission’s methodology. The Senate passed an amended version of the bill. Ultimately, the legislation was not enacted. In both versions of the bill, the Legislature would have found that the actual costs of providing a sound basic education should be determined using the Board of Regents approach to identifying successful schools (which had picked out 281 of 699 school districts), the S&P weightings for students with special needs, the GCEI, and the cost-effectiveness filter (see 2004 Extraordinary Session NY Senate Bill S 1-A, § 1, at 2 [July 20, 2004]; 2004 NY Senate Bill S 7684-B, § 2, at 2 [July 20, 2004]). In other words, Governor Pataki and the Senate endorsed the approach that generated a minimum figure of $1.93 billion as the estimated spending gap in operating expenses for New York City. In his State Education Reform Plan, submitted in the course of this litigation, the Governor concluded that “the S&P analysis as adopted by the Zarb Commission and by State defendants determined that $2.5 billion in additional revenues statewide (equating to $1.9 billion in New York City) was a valid determination of the cost of providing a sound basic education in New York City” (State Education Reform Plan, at 14 [Aug. 12, 2004]). In his program bill memorandum, Governor Pataki made it clear that he intended New York City schools to receive additional funding that exceeded the minimum cost of a sound basic education. Proposals for a Dedicated State Fund for Sound Basic Education and for a New York City local state aid match would, when coupled with projected increases in state school aid and federal aid, generate “approximately $4.7 billion in additional support over the next five years” (Governor’s Program Bill Mem in Support of 2004 Extraordinary Session NY Senate Bill S 1-A, at 4). As noted, the proposed legislation was not enacted. The Legislature, however, passed a bill on August 10, 2004, providing $300 million in additional education aid to New York City.

**Fact:** 8 N.Y.3d at 25 — Referees' $5.63 billion spending gap and $9.179 billion capital recommendation (as printed)

> They concluded that the spending gap in New York City was $5.63 billion in 2004-2005 dollars, rejecting the State’s contention that additional funding in the amount of $1.93 billion would ensure the opportunity for a sound basic education in New York City’s public schools. The Referees adopted CFE’s capital funding program, “Building Requires Immediate Capital for Kids” (BRICKS), recommending that the State be required to ensure that $9,179 billion in 2004-2005 dollars would be available as funding for capital improvements over the following five years.

**Fact:** 8 N.Y.3d at 26 — Appellate Division (2006): at least $4.7 billion in operating funds

> Citing Governor Pataki’s proposal to increase funding of the New York City School District by $4.7 billion (over a period of five years), the Appellate Division directed the Governor and Legislature to appropriate at least $4.7 billion in additional operating funds (phased in over four years).4

**Fact:** 8 N.Y.3d at 27 — Holding and disposition: declaration of $1.93 billion

> We differ from the Appellate Division, however, in two respects. First, we observe that the state plan found that the cost of providing a sound basic education in New York City was $1.93 billion in additional annual operating funds, and that Governor Pataki’s proposal to provide $4.7 billion in additional funding amounted to a policy choice to exceed the constitutional minimum. Second, in light of recently enacted legislation designed to allow the State to remedy inadequacies in New York City schools facilities, we reject as unnecessary the Appellate Division’s directive regarding capital improvement. Therefore, we modify the order of the Appellate Division, in two ways. We declare that the constitutionally required funding for the New York City School District includes, as demonstrated by this record, additional operating funds in the amount of $1.93 billion, adjusted with reference to the latest version of the GCEI and inflation since 2004. We vacate the requirement that the Governor and the Legislature implement a capital improvement plan that either expends $9,179 billion over the following five years “or otherwise satisfies the city schools’ constitutionally recognized capital needs.” As modified, we affirm.

**Fact:** 8 N.Y.3d at 28-29 — Deference to the budget plan

> Deference to the Legislature is especially necessary where it is the State’s budget plan that is being questioned. Devising a state budget is a prerogative of the Legislature and Executive; the Judiciary should not usurp this power.

**Fact:** 8 N.Y.3d at 31 — The declaration

> Accordingly, we declare that the constitutionally required funding for the New York City School District includes additional operating funds in the amount of $1.93 billion, adjusted with reference to the latest version of the GCEI and inflation since 2004.

**Fact:** 8 N.Y.3d at 32 — Capital: Legislature's 2006 capital program of $2.6 billion, $1.8 billion for New York City

> The part of the Appellate Division order that requires a capital improvement plan should be vacated as unnecessary. In 2006, the Legislature set forth a capital construction program totaling $2.6 billion, that includes $1.8 billion for the New York City School District (L 2006, ch 58, part A-2; L 2006, ch 61, part I). Crucially, the Legislature increased the cap for the New York City Transitional Finance Authority by $9.4 billion to help fund the cost of capital improvements, and permitted New York City to pledge future state building aid in order to repay borrowed funds (L 2006, ch 58, part A-3). We are of course bound to decide this case on the record before us. But since the parties now agree that the funds envisaged by the Legislature this year would be sufficient to remedy facilities deficiencies, we believe that there is no need for further judicial direction.

**Fact:** 8 N.Y.3d at 33 — Concurrence (Rosenblatt, J.): $1.93 billion is a floor, not a ceiling

> That does not mean that the State is limited to the minimum, or “floor,” of what it takes to provide a sound basic education. Judging by Governor Pataki’s higher budgeting and the similarly heartening indications that Governor-elect Spitzer will continue in a direction higher than the minimum, there is every indication that the amounts dedicated will be well above the constitutional floor. When it comes to educating its children, New York State will not likely content itself with the minimum. Indeed, after this suit was initiated the State provided for an additional $9 billion investment in capital improvements for the City’s schools. How much more it can and should spend, however, is a matter for the political branches

**Fact:** 8 N.Y.3d at 33-34 — Dissent in part (Kaye, Ch. J.): funding still inadequate and deference misplaced

> Recognizing that we have neither the authority, nor the ability, nor the will to micromanage education financing, in Campaign for Fiscal Equity v State of New York (100 NY2d 893, 925 [2003] [CFE II]) the Court demarcated standards that must be met, but left it to defendants to come into compliance, affording them more than a year to do so. Regrettably, our trust was misplaced. Today, more than three years later — and more than 13 years after this litigation began — defendants still have failed to fund the New York City public schools adequately. Having failed to satisfy their responsibility, defendants now compel this Court to determine the specific steps that must be taken to remedy the undisputed constitutional violation. Also regrettably, I must dissent because the majority does not resolve the inadequate funding of the New York City public schools and reaches a result that is well below what the governmental actors themselves had concluded was required.

**Fact:** 8 N.Y.3d at 42 — Vote line

> Judges Rosenblatt, Read and Smith concur with Judge Pigott; Judge Rosenblatt concurs in a separate opinion; Chief Judge Kaye concurs in part and dissents in part in another opinion in which Judge Ciparick concurs; Judge Graffeo taking no part.

### C15. Hussein v. State of New York, 81 A.D.3d 132 (3d Dep't 2011), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, Appellate Division, Third Department (Stein, J.)
- Date: January 13, 2011
- URL: https://static.case.law/ad3d/81/html/0132-01.html
- Accessed: 2026-12-20
- File: c-hussein-ad3-2011-81-ad3d-132.txt
- Note: HCAP metadata: https://static.case.law/ad3d/81/CasesMetadata.json. This is the first stage of the case later captioned Maisto v. State (C19 to C22), which the Third Department in 2017 says originally covered students in 11 districts.

**Fact:** 81 A.D.3d at 133-134 — Plaintiffs, claim, and what the State moved to dismiss

> Plaintiffs—the parents of minor students in 11 different school districts outside the City of New York—commenced this declaratory judgment action in March 2009, alleging that their children are being deprived of the opportunity of a sound basic education, in violation of NY Constitution, article XI, § 1, because the school districts where the students attend school are substantially underfunded. Plaintiffs also requested injunctive relief to compel defendant to establish and maintain an education aid and funding system that would ensure that all public school children throughout the state would receive a meaningful opportunity to receive an education meeting the minimum standards set forth by the Court of Appeals (see generally Campaign for Fiscal Equity, Inc. v State of New York, 8 NY3d 14 [2006]; Campaign for Fiscal Equity v State of New York, 100 NY2d 893 [2003]; Campaign for Fiscal Equity v State of New York, 86 NY2d 307 [1995] [hereinafter referred collectively to as the CFE cases]).1 Defendant moved to dismiss the action pursuant to CPLR 3211 on the basis that plaintiffs’ claims are not ripe for review and/or are moot. Defendant now appeals from Supreme Court’s denial of the motion.

**Fact:** 81 A.D.3d at 135 — Foundation Aid enacted by L 2007, ch 57 (as described by the court); State argued ripeness

> Defendant argues that plaintiffs’ claims here are not ripe for review because they are based upon data obtained before the enactment of education aid reform legislation in 2007 (see L 2007, ch 57, as amended [hereinafter Foundation Aid]).2 According to defendant, because Foundation Aid has not yet been fully implemented, the factual record is incomplete and the effects of the legislation cannot be measured.

**Fact:** 81 A.D.3d at 137 — Holding on mootness: Foundation Aid does not moot the claims

> We likewise reject defendant’s related contention that plaintiffs’ claims are moot because the Legislature has now addressed the alleged deficiencies through the enactment of Foundation Aid. Although, as defendant argues, defendant may be able to demonstrate that the 2007 legislation will ameliorate the defects and discrepancies that plaintiffs allege exist, it is also possible, as indicated above, that plaintiffs will successfully demonstrate, based on available data, that even the planned increases in aid are not sufficient to enable the school districts to provide a constitutionally-guaranteed sound basic education (compare Matter of Global Tel*Link v State of N.Y. Dept. of Correctional Servs., 68 AD3d 1599, 1600-1601 [2009]). Inasmuch as plaintiffs’ rights will be directly affected by a determination of their claims, such claims are not moot

**Fact:** 81 A.D.3d at 136 n.3 — Footnote 3: the 2009-10 Executive Budget froze Foundation Aid and stretched the phase-in

> Parenthetically, plaintiffs point out that the Governor’s 2009-2010 Executive Budget effectively froze any increases established by Foundation Aid for the 2009-2010 and 2010-2011 school years and extended the phase-in period for the funding from four to eight years.

### C16. Hussein v. State of New York, 19 N.Y.3d 899 (2012), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (memorandum; Ciparick, J. and Smith, J. concurring; Read, J. dissenting)
- Date: June 26, 2012 (decided; argued April 26, 2012)
- URL: https://static.case.law/ny3d/19/html/0899-02.html
- Accessed: 2026-12-20
- File: c-hussein-19-ny3d-899.txt
- Note: HCAP metadata: https://static.case.law/ny3d/19/CasesMetadata.json (case id 3754085). The Court of Appeals affirmed C15. The majority memorandum decided only that the claims were neither moot nor unripe.

**Fact:** 19 N.Y.3d at 900 — Holding (memorandum): claims neither moot nor unripe

> The order of the Appellate Division should be affirmed with costs and the certified question should be answered in the negative. Plaintiffs’ claims are neither moot nor unripe for review. The merits of the controversy are not before us.

**Fact:** 19 N.Y.3d at 907 — Concurrence (Ciparick, J.): chapter 57 of the Laws of 2007 is the legislation the complaint challenges

> Here, by contrast, chapter 57 of the Laws of 2007, the legislation that the State claims renders plaintiffs’ action moot, is precisely the legislation that plaintiffs’ second amended complaint alleges was insufficient to provide a sound basic education to the children in plaintiffs’ districts.

**Fact:** 19 N.Y.3d at 907 — Concurrence (Smith, J.): concurs on constraint of CFE I

> I concur on constraint of Campaign for Fiscal Equity v State of New York (86 NY2d 307 [1995] [CFE I]). This case, like CFE I, is based on allegations that the State is not adequately funding certain of its public schools

**Fact:** 19 N.Y.3d at 909 — Dissent (Read, J.): claims not justiciable given Levittown's gross and glaring inadequacy test

> Granted, this appeal may not be conventionally moot or unripe. But then, plaintiffs’ claims are not justiciable in the orthodox sense either (see Board of Educ., Levittown Union Free School Dist. v Nyquist, 57 NY2d 27, 48 [1982] [indicating the constitutional standard would be unmet only in the case “possibly, of gross and glaring inadequacy,” which cannot be said to exist in New York where

**Fact:** 19 N.Y.3d at 912 — Vote line

> Chief Judge Lippman and Judges Ciparick, Graffeo, Smith, Pigott and Jones concur in memorandum; Judge Ciparick concurs in a separate opinion; Judge Smith concurs in a separate opinion in which Judge Pigott concurs; Judge Read dissents in another opinion.

### C17. Aristy-Farer v. State of New York, 143 A.D.3d 101 (1st Dep't 2016), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, Appellate Division, First Department (Tom, J.P.)
- Date: September 8, 2016 (HCAP decision date)
- URL: https://static.case.law/ad3d/143/html/0101-01.html
- Accessed: 2026-12-20
- File: c-aristy-farer-ad1-143-ad3d-101.txt
- Note: HCAP metadata: https://static.case.law/ad3d/143/CasesMetadata.json (file 0101-01). Reviewed in Aristy-Farer v. State, 29 N.Y.3d 501 (C18). The City of Yonkers had been allowed to intervene in the NYSER action by the trial court; this court reversed that.

**Fact:** 143 A.D.3d at 106 — Claims and parties (Aristy-Farer and NYSER actions; Yonkers intervened in the trial court)

> In these three consolidated appeals, plaintiffs in the Aristy-Farer and New Yorkers for Students’ Educational Rights (“NYSER”) (NYSER) actions contend, inter alia, that the state defendants have continued to deprive New York City public school students of the opportunity to obtain a sound basic education (NY Const, art XI, § 1) by failing to comply with school funding directives set by the Court of Appeals in the Campaign for Fiscal Equity cases (discussed below). The City of Yonkers was granted leave to intervene in the NYSER action as a party plaintiff.

**Fact:** 143 A.D.3d at 120 — Disposition

> Order, Supreme Court, New York County, entered April 9, 2014, modified, on the law, to dismiss the second and third causes of action, and otherwise affirmed, without costs. Order, entered November 18, 2014, modified, on the law, to dismiss the third cause of action except insofar as it challenges the adequacy of defendant State’s education funding accountability mechanisms, and otherwise affirmed, without costs. Order, entered November 18, 2014, reversed, on the law, without costs, and the motion to intervene denied.

### C18. Aristy-Farer v. State of New York, 29 N.Y.3d 501 (2017) (including the New Yorkers for Students' Educational Rights (NYSER) action), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Court of Appeals (Wilson, J.; Rivera, J., concurring in part and dissenting in part; Feinman, J., taking no part)
- Date: June 27, 2017 (decided; argued May 30, 2017)
- URL: https://static.case.law/ny3d/29/html/0501-01.html
- Accessed: 2026-12-20
- File: c-aristy-farer-29-ny3d-501.txt
- Note: HCAP metadata: https://static.case.law/ny3d/29/CasesMetadata.json (case id 12281003). The caption and opinion confirm that this decision covers both the Aristy-Farer action and the NYSER action (New Yorkers for Students' Educational Rights). The saved text prints "terminatiom" for "termination" at 508; quoted as printed. No funding amount was ordered: the case was a motion to dismiss.

**Fact:** 29 N.Y.3d at 501 — Parties, caption: both suits in one opinion

> Miriam Aristy-Farer et al., Respondents, v State of New York et al., Appellants.

**Fact:** 29 N.Y.3d at 505-506 — The Education Article does not guarantee an amount of funding; the court's reading of CFE

> Our CFE decisions establish that there is “a constitutional floor with respect to educational adequacy . . . [and the courts] are responsible for adjudicating the nature of [the] duty [to provide a sound basic education]” (CFE I, 86 NY2d at 315). The Education Article does not guarantee “that all educational facilities and services would be equal throughout the State” (Board of Educ., Levittown Union Free School Dist. v Nyquist, 57 NY2d 27, 47-48 [1982]). Instead, it requires “a State-wide system assuring minimal acceptable facilities and services” (id. at 47). “[U]nevenness of educational opportunity d[oes] not render the school financing system constitutionally infirm, unless it c[an] be shown that the system’s funding inequities resulted in the deprivation of a sound basic education” (CFE I, 86 NY2d at 315). The Education Article does not guarantee any particular level or amount of state funding, but rather it guarantees students the opportunity to achieve a basic level of education.

**Fact:** 29 N.Y.3d at 506 — Plaintiffs and the question

> The two actions presently before us require us to determine whether the claimed violations of the Education Article have been sufficiently pleaded. Defendants in both cases, collectively, are the State of New York, the Governor, the Board of Regents, and the President of the University of the State of New York and Commissioner of Education. Plaintiffs in the NYSER action are individual parents of children in a number of school districts, led by New Yorkers for Students’ Educational Rights (NYSER), an educational advocacy group. Plaintiffs in the Aristy-Farer action are primarily parents of New York City schoolchildren who seek to assert claims on behalf of all similarly situated parents and children. All plaintiffs contend that the State has violated the Education Article by failing to provide students with a sound basic education.

**Fact:** 29 N.Y.3d at 507 — Holding

> We now hold that the NYSER plaintiffs’ first and second causes of action do not survive a motion to dismiss. With respect to the third cause of action, defendants challenge it, as modified by the Appellate Division, only insofar as it concerns school districts other than New York City and Syracuse. As a result, the third cause of action survives as to New York City and Syracuse. The fourth cause of action, generally alleging an Education Article violation, is sufficiently pleaded as to New York City and Syracuse only, and also survives defendants’ motion to dismiss. The Aristy-Farer plaintiffs do not challenge the Appellate Division’s dismissal of their second and third causes of action, and we conclude that their remaining cause of action should also be dismissed.

**Fact:** 29 N.Y.3d at 508 — CFE litigation ended; no injunctive relief survives

> Our decision in CFE III terminated that litigation; no injunctive relief survives that terminatiom

**Fact:** 29 N.Y.3d at 508 — Foundation Aid in 2007, the post-2008 freeze, and APPR withholding (what the NYSER complaint alleges)

> The NYSER plaintiffs allege that, in 2007, following our CFE III decision, the State adopted various programs to increase funding not only for New York City schools, as our mandate required, but statewide. They allege that the State accomplished this through the Budget and Reform Act of 2007 (codified at Education Law § 3602), which included a program, Foundation Aid, that established a new formula for calculating state aid to school districts. However, according to the NYSER complaint, after the 2008 recession, the State froze education spending levels, and later, reduced them. Both the NYSER and Aristy-Farer plaintiffs allege that, in 2010, the State enacted “Annual Professional Performance Review” (APPR) legislation, which required the State to withhold education aid to any district that did not implement a plan to assess the performance of teachers and administrators. The State enacted the APPR legislation to receive funds under the federal “Race to the Top” program. After New York City failed to comply in 2012, the State withheld funds. Those allegations form the core of the current lawsuits.

**Fact:** 29 N.Y.3d at 508-509 — The four NYSER causes of action and the $290 million APPR withholding in Aristy-Farer

> Specifically, the NYSER complaint contains four causes of action. First, it alleges that defendants failed to comply with our CFE decisions by depriving the New York City school district of the “minimum constitutional level of funding.” Second, the complaint alleges that students in school districts throughout the state are being deprived of a sound basic education due to defendants’ failure to implement the Budget and Reform Act of 2007, and their implementation of various budget-cutting measures. Third, the complaint alleges that defendants violated the Education Article by, among other things, failing to: identify essential courses of study, develop cost-efficient policies, undertake cost studies to determine the cost of a sound basic education, and ensure an adequate accountability system for measuring education performance. Fourth, and finally, the complaint alleges that defendants have failed to provide students across the state with a sound basic education in violation of the Education Article. The Aristy-Farer plaintiffs focus on the State’s adoption of the APPR system, and allege that the State withheld approximately $290 million from the New York City school district. They assert three causes of action, alleging that: first, the State’s withholding of the $290 million denied New York City schools funding necessary for the provision of a sound basic education; second, the State’s failure to induce school boards and unions to agree to an APPR plan through mechanisms other than by withholding funds was arbitrary, unreasonable, and violated their due process rights; and third, the withholding of funds denied them equal protection.

**Fact:** 29 N.Y.3d at 511 — Claims must be pleaded district by district

> Plaintiffs must plead some facts as to each school district they claim falls below the constitutional minimum. Here, drawing every inference in favor of the NYSER plaintiffs, it is not possible to infer that all — or even most — school districts in the state fall below the constitutional floor, and plaintiffs concede that many school districts are not deficient.

**Fact:** 29 N.Y.3d at 513 — CFE decisions impose no continuing remedy; the $1.93 billion estimate satisfied the CFE II mandate

> Our CFE decisions do not presently impose any injunctive remedy on defendants. In CFE II, we directed the State to ascertain costs and ensure a system of accountability, struck the lower courts’ other remedial orders, and limited our order to New York City schools. In CFE III, we repeatedly stated that the $1.93 billion estimate proffered by the State satisfied our mandate in CFE II. We noted that the State was not “limited to the minimum, or ‘floor,’ of what it takes to provide a sound basic education” (CFE III, 8 NY3d at 33 [Rosenblatt, J., concurring]). But we in no way imposed any further funding requirements on the State.

**Fact:** 29 N.Y.3d at 514-515 — NYSER fourth cause of action survives for New York City and Syracuse only

> The NYSER plaintiffs have sufficiently alleged deficient inputs and outputs with respect to New York City and, although in less detail, Syracuse, that give defendants adequate notice of what a potential remedy could require of them. In that regard, the NYSER complaint alleges deficient inputs (a lack of qualified teachers and principals, low levels of support staff, outdated curricula, unsuccessful English as a Second Language programs, overly large class sizes, lack of basic materials such as textbooks and chalk, a reduction in after-school and summer programs, and inadequate and unclean buildings and facilities) with respect to Syracuse and New York City, with some degree of specificity. The complaint further alleges deficient outputs with respect to those school districts (poor standardized test proficiency, high failure and drop-out rates, poor English proficiency, and inability to meet basic requirements to gain admission to city or state colleges because their high schools do not offer basic course requirements). The complaint also alleges a causal link between inadequate state funding and the failure of those two school districts to provide a sound basic education. Just as the CFE plaintiffs did, going forward, plaintiffs here will need to adduce evidence at trial

**Fact:** 29 N.Y.3d at 516 — The other Big Five districts are mentioned only for STAR and school taxes

> because their residents do not “directly pay school taxes” and receive a subsidy less than the School Tax Relief Program (STAR) payments made to other districts, or to point out that Buffalo, Rochester and Yonkers are not among the 87 school districts determined to be “in conditions of financial stress” by the Comptroller.

**Fact:** 29 N.Y.3d at 518 — Conclusion

> The Aristy-Farer plaintiffs have not stated any cognizable claims, and their complaint should be dismissed in its entirety. The NYSER plaintiffs’ first and second causes of action should be dismissed; their third cause of action, as modified by the Appellate Division, and fourth cause of action, should proceed as they relate to New York City and Syracuse only. Accordingly, the order of the Appellate Division, insofar as appealed from, should be modified in accordance with this opinion, without costs, and, as so modified, affirmed, and the certified question answered in the negative.

**Fact:** 29 N.Y.3d at 518 — Partial dissent (Rivera, J.): the NYSER complaint pleads statewide claims and the Appellate Division should be affirmed

> I agree for the reasons stated by the majority that the Aristy-Farer complaint should be dismissed in its entirety because it fails to plead a cognizable claim. However, because the complaint filed by the New Yorkers for Students’ Educational Rights (NYSER) adequately pleads several causes of actions against the State for violations of the Education Article as to all districts, I would affirm the Appellate Division as it relates to this action.1

**Fact:** 29 N.Y.3d at 526 — Vote line

> Chief Judge DiFiore and Judges Stein, Fahey and Garcia concur; Judge Rivera concurs in part and dissents in part in an opinion; Judge Feinman taking no part.

### C19. Maisto v. State, 56 Misc. 3d 295 (Sup. Ct., Albany County 2016), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, Albany County (O'Connor, J.)
- Date: September 19, 2016 (HCAP decision date; the Third Department says the order was entered September 22, 2016)
- URL: https://static.case.law/misc3d/56/html/0295-01.html
- Accessed: 2026-12-20
- File: c-maisto-trial-56-misc3d-295.txt
- Note: HCAP metadata: https://static.case.law/misc3d/56/CasesMetadata.json (case id for 56 Misc. 3d 295, file 0295-01). Trial court decision after a bench trial on the small city districts case (eight districts). Reversed in C20.

**Fact:** 56 Misc. 3d at 296 — The case and its plaintiffs: eight small city districts (Jamestown, Kingston, Mt. Vernon, Newburgh, Niagara Falls, Port Jervis, Poughkeepsie, Utica)

> This action by representatives of schoolchildren from eight small city school districts in New York State follows the Campaign for Fiscal Equity {CFE) litigation involving the New York City schools, which spanned approximately 12 years, and resulted in a judicial determination that the State of New York was violating the constitutional rights of New York City’s schoolchildren (see Campaign for Fiscal Equity v State of New York, 86 NY2d 307 [1995] [CFE I]; Campaign for Fiscal Equity v State of New York, 100 NY2d 893 [2003] [CFE II]; Campaign for Fiscal Equity, Inc. v State of New York, 8 NY3d 14 [2006] [CFE III]). The cornerstone of the determination in the CFE case was that state education funding to New York City schools was so inadequate that it deprived New York City schoolchildren of their constitutionally-mandated opportunity for a sound basic education (see CFE II, 100 NY2d at 908-919). The plaintiffs here have made similar claims.

**Fact:** 56 Misc. 3d at 296-297 — What the legislature and executive did after CFE: Foundation Aid enacted 2007; the court's description of the formula

> In 2007, in response to the judicial determination in CFE that the State’s funding mechanism for the New York City schools was constitutionally inadequate, the executive and legislative branches of New York State government reformed the method of determining school aid for all school districts in the State of New York. This reform wholly changed the way school funding was calculated, creating a new funding formula called “Foundation Aid.” Foundation Aid is calculated on a per student basis, as follows:

**Fact:** 56 Misc. 3d at 297 — The Foundation Aid calculation as the trial court described it

> “[S]tart with a foundation amount, which is a single number .... [M]ultiply that by a district specific pupil needs index and then . . . multiply that number by a district specific regional cost index, which yields ... a total adjusted foundation amount from which ... an expected minimum local contribution [is subtracted]. The difference of that subtraction yields ... a State aid per pupil, which is the foundation aid per pupil amount” (tr at 4031).

**Fact:** 56 Misc. 3d at 297 — How the foundation amount is derived (Successful Schools Model; updated every three years)

> The foundation amount is derived from the “Successful Schools Model.” Essentially, the New York State Department of Education looks at the data from school districts that meet certain achievement criteria, and then the per pupil spending in those districts is analyzed. Next, a subset of the lower-half of those spending districts is created,1 and the average per pupil spending within that subset is calculated. That amount is the foundation amount, which is updated every three years.

**Fact:** 56 Misc. 3d at 297 — $5.5 billion over four years

> The new law created a plan to implement an increase of $5.5 billion in school aid for the entire State over a period of four years.

**Fact:** 56 Misc. 3d at 298 — Freeze, Deficit Reduction Assessment and Gap Elimination Adjustment

> In the 2007-2008 and 2008-2009 state budgets, Foundation Aid was enacted and implemented as originally planned. However, the enacted state budget in 2009-2010 included a freeze in the amount of Foundation Aid at the 2008-2009 level. The 2008-2009 budget also reduced the amount of school aid through a mechanism called a “Deficit Reduction Assessment.”2 Beginning in 2010-2011, the enacted state budget again included the Foundation Aid freeze, as well as a Gap Elimination Adjustment (GEA), which reduced the school aid amount for each district. Foundation Aid began to be phased in again in the 2012-2013 state budget, and the GEA has been reduced or rolled back piecemeal over several recent budget years.

**Fact:** 56 Misc. 3d at 298 — Trial dates and plaintiffs' claim

> The trial of this matter took place over the course of approximately two months, commencing on January 21, 2015 and concluding on March 12, 2015.

**Fact:** 56 Misc. 3d at 306 — Ruling: no showing the State's reduction of Foundation Aid was unconstitutional

> Since the Court of Appeals found that the general methodology in the Pataki proposal was a reasonable approach to determining the level of aid for New York State’s school districts, and that methodology resulted in a substantially smaller increase in funding to the school districts than was enacted as Foundation Aid in the 2007-2008 budget, the court finds that the plaintiffs have not met their burden of demonstrating that the State’s actions in reducing Foundation Aid was unconstitutional. That the Court of Appeals specifically found the increase in funding in the Pataki proposal to be “a valid determination of the cost of providing a sound basic education in New York City,” and did not, and could not, rule specifically on the actual increase in spending outside of New York City, does not undercut the Court’s determination that the methodology was reasonable. The Court’s analysis of that approach supports a determination by this court that, overall, the statewide increases that the Pataki proposal set forth were also reasonable, since the method used to determine such figures was reasonable. As such, the plaintiffs’ argument must fail.

**Fact:** 56 Misc. 3d at 308 — Disposition

> For all of these reasons, it is hereby ordered, that plaintiffs’ third amended complaint is dismissed.

### C20. Maisto v. State of New York, 154 A.D.3d 1248 (3d Dep't 2017), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: New York Supreme Court, Appellate Division, Third Department (Rumsey, J.; McCarthy, J.P., Garry, Clark and Mulvey, JJ., concur)
- Date: October 26, 2017 (decided and entered; calendar date September 5, 2017)
- URL: https://static.case.law/ad3d/154/html/1248-01.html
- Accessed: 2026-12-20
- File: c-maisto-ad3-2017-154-ad3d-1248.txt
- Note: HCAP metadata: https://static.case.law/ad3d/154/CasesMetadata.json (file 1248-01). The same decision, as the court's slip opinion (docket 524625, 11 pages), was also fetched from https://decisions.courts.state.ny.us/ad3/Decisions/2017/524625.pdf and saved as c-maisto-ad3-2017-524625.txt; the quotes below are from the HCAP copy. Reversed C19 and remitted.

**Fact:** 154 A.D.3d at 1248 — Plaintiffs and relief sought (action begun October 2008)

> Plaintiffs, parents of minor students in multiple small city school districts outside of New York City, commenced this declaratory judgment action in October 2008 seeking, among other things, declarations that defendant’s failure to appropriate sufficient funds to permit the school districts at issue to provide plaintiffs’ children with a sound basic education violated the Education Article of the NY Constitution

**Fact:** 154 A.D.3d at 1251 — Foundation Aid: $5.5 billion over four years; freeze in 2009-10; seven-year phase-in; Gap Elimination Adjustment of $1.4 billion in 2010-11

> In response to the CFE cases, Foundation Aid was enacted to increase school aid funding on a statewide basis by approximately $5.5 billion annually when fully implemented over a four-year period. Foundation Aid was distributed as originally planned in the 2007-2008 and 2008-2009 budget years; however, aid to education was reduced in the 2009-2010 budget in response to the “largest budget gap ever faced by the State,” which was caused by the global financial crisis (New York State Division of Budget, 2009-10 Enacted Budget Financial Plan, https://www.budget.ny.gov/pubs/archive/fy0910archive/ enacted0910/2009-10EnactedBudget-FINAL.pdf at 4 [accessed Oct. 6, 2017]).4 Specifically, Foundation Aid was frozen at then-existing levels and the phase-in period was extended from four years to seven years. In addition, the 2010-2011 state budget introduced a “[g]ap [elimination [adjustment” (hereinafter GEA), which reduced formula-based school aid by $1.4 billion in that budget year (New York State Division of Budget, 2010-11 Enacted Budget Financial Plan, https:// www.budget.ny.gov/pubs/archive/fyl011archive/enactedl011/ 2010-llFinancialPlanReport.pdf at 80 [accessed Oct. 6, 2017]). The GEA was continued in the 2011-2012 through 2015-2016 budgets, but was not continued in the 2016-2017 or 2017-2018 budgets

**Fact:** 154 A.D.3d at 1253 — Holding: the trial court skipped the CFE II analysis

> Thus, Supreme Court erred by proceeding directly to the “remedy” stage set forth in CFE III and affording deference to the Legislature without first applying the framework established in CFE II to determine whether plaintiffs had established a constitutional violation.

**Fact:** 154 A.D.3d at 1255 — Remedy: remitted for findings district by district

> Accordingly, we remit this matter to Supreme Court for a decision setting forth its findings of fact with respect to inputs and causation for each of the school districts at issue and for entry of a declaratory judgment on each of the relevant causes of action asserted in the third amended complaint.

### C21. Maisto v. State of New York, 196 A.D.3d 104 (3d Dep't 2021) (slip opinion, docket 528550), from the court's own site

- Type: court opinion
- Issuer: New York Supreme Court, Appellate Division, Third Department (Lynch, J.; Garry, P.J., Egan Jr., Clark and Pritzker, JJ., concur)
- Date: May 27, 2021 (decided and entered; calendar date February 11, 2021)
- URL: https://decisions.courts.state.ny.us/ad3/Decisions/2021/528550.pdf
- Accessed: 2026-12-20
- File: c-maisto-ad3-2021-528550.txt
- Note: Accessed 2026-12-20 by a plain request to the Third Department's decisions host (decisions.courts.state.ny.us), which returned the PDF; www.nycourts.gov was not used. Not in HCAP (the volume is after 157). Page references are to the slip opinion (52 pages), not the printed A.D.3d pages. The citation 196 A.D.3d 104 comes from the Third Department's 2023 decision (C22), which cites "196 AD3d 104 [3d Dept 2021]". Order and judgment appealed from: entered January 16, 2019, Albany County (O'Connor, J.). The Third Department reviewed the trial evidence for the 2006-07 through 2013-14 school years de novo.

**Fact:** slip op. at 2 — Question and the third appearance of the case

> This appeal calls upon us to determine whether defendant has satisfied its constitutional obligation to provide students in eight economically disadvantaged school districts with the opportunity for a sound basic education (see NY Const, art XI, § 1). Two fundamental principles guide our review: all children are entitled to the opportunity for a "sound basic education" and all children can learn when given that chance (Campaign for Fiscal Equity v State of New York, 100 NY2d 893, 902, 915 [2003] [internal quotation marks and citation omitted] [hereinafter CFE II]). This case comes to us for a third time (154 AD3d 1248

**Fact:** slip op. at 4 — Footnote 3: Foundation Aid history (about $5.5 billion; frozen 2009-10; seven-year phase-in; $1.4 billion GEA)

> Foundation Aid was originally intended to increase school aid funding by approximately $5.5 billion annually when fully implemented over a four-year period (154 AD3d at 1251). Although it was distributed as originally planned in the 2007- 2008 and 2008-2009 school budgets, it was frozen at then- existing levels in the 2009-2010 budget year and the phase-in period was extended to seven years. Moreover, the 2010-2011 budget introduced a Gap Elimination Adjustment, which reduced formula-based school aid by a net $1.4 billion in that budget year. The Gap Elimination Adjustment was continued through the 2015-2016 budget (id.).

**Fact:** slip op. at 6 — What happened on the first remittal: Supreme Court found inputs adequate in all districts

> On remittal, Supreme Court found that the inputs in all of the districts were constitutionally adequate, thereby obviating the need for a causation analysis. Plaintiffs appeal.

**Fact:** slip op. at 11 — Dollar figure: over $1.1 billion in Foundation Aid funding not received

> Additionally, beginning in the 2010-2011 academic year, the districts did not receive a combined total of over $1.1 billion in funding slated to be issued under Foundation Aid.

**Fact:** slip op. at 51 — Holding: constitutional violation as to at-risk students in each of the eight districts

> Despite these enhanced needs, the districts lacked a combined total of over $1.1 billion in funding slated to be issued under Foundation Aid, necessitating further cuts to already diminished staff and essential services. Most unfortunately, the performance of the students in these districts suffered as a result. Working from the premise articulated in CFE II that all children can succeed when given appropriate instructional, social and health services, we find – based upon the evidence of inadequate inputs, poor outputs and a causal connection to defendant's school financing system – that plaintiffs have established a constitutional violation with respect to the at-risk student population in each of the subject school districts.

**Fact:** slip op. at 51 — Remedy: no authority to direct the remedy; it is for the State to craft a response, subject to judicial review

> As plaintiffs have established their claim, the remaining question concerns the appropriate remedy. Plaintiffs seek declarations that a constitutional violation has been established, along with an injunction "[p]ermanently enjoining [d]efendant to create and maintain a [s]tate education aid system and funding levels that comply with the requirements of the [Education Article] and that provide a meaningful opportunity to receive" a sound basic education. As noted by the Court of Appeals in CFE II, "it is the province of the Judicial branch to define, and safeguard, rights provided by the [NY] Constitution, and order redress for a violation of them" (Campaign for Fiscal Equity v State of New York, 100 NY2d at 925). However, mindful of our responsibility "to defer to the Legislature in matters of policymaking, particularly in a matter so vital as education financing" (id.), we emphasize that we have no authority to direct the nature of the remedy or the manner in which it is implemented. It is up to "[defendant] to craft an appropriate response, subject to judicial review"

**Fact:** slip op. at 52 — Disposition

> ORDERED that the order and judgment is modified, on the law, without costs, by declaring that plaintiffs have demonstrated a violation of NY Constitution, article XI, § 1 in each of the subject school districts as it relates to the at- risk student population; matter remitted to the Supreme Court for further proceedings not inconsistent with this Court's decision; and, as so modified, affirmed.

### C22. Maisto v. State of New York (3d Dep't Nov. 9, 2023), docket 535287 (slip opinion), from the court's own site

- Type: court opinion
- Issuer: New York Supreme Court, Appellate Division, Third Department (Garry, P.J.; Lynch, Pritzker, Reynolds Fitzgerald and Powers, JJ., concur)
- Date: November 9, 2023 (decided and entered; calendar date September 7, 2023)
- URL: https://decisions.courts.state.ny.us/ad3/Decisions/2023/535287.pdf
- Accessed: 2026-12-20
- File: c-ad3-2023-535287.txt
- Note: Accessed 2026-12-20 by a plain request to the Third Department's decisions host. The reporter citation is not printed on the slip opinion and was not confirmed; cite as Maisto v. State, No. 535287 (3d Dep't Nov. 9, 2023). Appeal from an order entered April 7, 2022 (O'Connor, J.) that set the procedure on remittal. Page references are slip pages.

**Fact:** slip op. at 1 — The appeal: an order of April 7, 2022 setting procedure on remittal

> Appeal from an order of the Supreme Court (Kimberly A. O'Connor, J.), entered April 7, 2022 in Albany County, which determined certain procedure to be followed upon remittal.

**Fact:** slip op. at 1 — The case returns for a fourth time

> This school financing case returns to us for a fourth time (196 AD3d 104 [3d Dept 2021]; 154 AD3d 1248 [3d Dept 2017]

**Fact:** slip op. at 2 — Foundation Aid: Budget and Reform Act of 2007 (L 2007, ch 57); $5.49 billion over four years; the 2009-10 freeze

> The act notably included a program known as Foundation Aid, which, among other things, established a new formula for calculating state aid to school districts (see Education Law § 3602 [4], as amended by L 2007, ch 57). As enacted, Foundation Aid would increase the state share of school funding by $5.49 billion annually once fully implemented over a four-year period. The methodology underlying that formula, insofar as it was to be used to estimate the cost of providing a sound basic education in New York City, was held to be rational in CFE III (see Campaign for Fiscal Equity, Inc. v State of New York, 8 NY3d at 20, 30-31). 1 Foundation Aid was fully distributed in the 2007-2008 and 2008-2009 school years; however, faced with a $20.1 billion shortfall for the 2009-2010 budget following the 2008 recession, defendant froze, and then later significantly reduced, its education spending levels.

**Fact:** slip op. at 2-3 — What the 2021 decision held and sent back for remedy

> When this case was last before us, we conducted a de novo review of the evidence following a lengthy 1 The Court of Appeals specifically declared that the constitutionally required funding for New York City included additional operating funds in the amount of $1.93 billion, adjusted with reference to a cost index and inflation since 2004; this number was extrapolated from a statewide sum of $2.45 billion (Campaign for Fiscal Equity, Inc. v State of New York, 8 NY3d at 29). nonjury trial regarding the 2006-2007 through 2013-2014 school years and held that plaintiffs had established a constitutional violation with respect to the at-risk student population in each of the districts (196 AD3d at 152). We therefore remitted the matter to Supreme Court for further proceedings and for " '[defendant] to craft an appropriate response, subject to judicial review' "

**Fact:** slip op. at 6 — Litigation ends after judicial review of the State's remedy

> After satisfactory judicial review of the remedy proposed by defendant, the instant litigation will terminate (see Aristy-Farer v State of New York, 29 NY3d at 508).

**Fact:** slip op. at 7 — Holding: Supreme Court's remedial procedure upheld (the opening words are on slip page 6, footnotes intervene)

> of this litigation is entirely consistent with both the CFE cases and the directives of this Court.

**Fact:** slip op. at 7 — Disposition

> ORDERED that the order is affirmed, without costs.

### C23. Governor Hochul Announces Settlement of NYSER v. NYS Case to Fully Fund Foundation Aid in New York's Schools (press release)

- Type: agency document (Governor's office press release; the State was the defendant)
- Issuer: Office of the Governor of New York
- Date: October 14, 2021
- URL: https://www.governor.ny.gov/news/governor-hochul-announces-settlement-nyser-v-nys-case-fully-fund-foundation-aid-new-yorks
- Accessed: 2026-12-20
- File: c-gov-nyser-settlement-2021-10-14.txt
- Note: A press release by a party to the case, not the stipulation itself. The stipulation and order was not opened; see C25 and "Not found / conflicts".

**Fact:** The settlement as the State describes it

> Governor Kathy Hochul today announced that New York State has reached an agreement to settle and discontinue the New Yorkers for Students' Educational Rights v. New York State case, following through on the State's commitment to fully fund the current Foundation Aid formula to New York's school districts over three years

**Fact:** Term: phase in full Foundation Aid by the FY 2024 budget; the funding schedule

> The new settlement requires New York State to phase-in full funding of Foundation Aid by the FY 2024 budget. In the FY 2022 Enacted State Budget approved in April, the Executive and Legislature agreed to fully fund Foundation Aid by the FY 2024 budget and enshrined this commitment into law. A breakdown of currently anticipated Foundation Aid funding is available below: FY 2022: $19.8 billion, covering 30% of the existing shortfall FY 2023: Approximately $21.3 billion, covering 50% of the anticipated shortfall FY 2024: Approximately $23.2 billion, eliminating the anticipated shortfall, and funding the full amount of Foundation Aid for all school districts

### C24. Court Settlement Locks in NY's Commitment to Increase School Funding by $4.2 Billion (Education Law Center, October 14, 2021)

- Type: secondary (advocacy organization press release; Education Law Center is counsel for the Schenectady plaintiffs)
- Issuer: Education Law Center
- Date: October 14, 2021 (page shows later updates in 2023)
- URL: https://edlawcenter.org/court-settlement-locks-in-nys-commitment-to-increase-school-funding-by-4-2-billion/
- Accessed: 2026-12-20
- File: c-elc-settlement-2021.txt
- Note: Secondary. Describes the settlement as a stay with a right to restart the case. The Governor's release (C23) says "settle and discontinue"; the two are not the same thing and the actual stipulation was not opened.

**Fact:** The settlement and who the plaintiffs were: filed 2014, Schenectady and New York City

> The NYSER case was filed in 2014 by parents, statewide organizations, and community groups to compel New York State to fulfill its constitutional obligation to adequately fund public schools. The case focused on the Schenectady and New York City school districts and, after lengthy pre-trial and discovery proceedings, was moving toward a trial on the merits.

**Fact:** Terms as described by plaintiffs: case on hold; right to restart in current posture

> In the settlement, the NYSER plaintiffs and the State agreed to put the case on hold on the condition that the State honor its commitment to phase in the $4.2 billion required to reach full funding of the Foundation Aid Formula. Should the State fail to follow through, the settlement allows the plaintiffs to immediately restart the case in its current posture and move quickly to a trial.

### C25. New Yorkers For Student's Educational Rights (NYSER) v. The State of New York, case page, Civil Rights Litigation Clearinghouse

- Type: secondary (litigation database summary)
- Issuer: Civil Rights Litigation Clearinghouse (University of Michigan Law School)
- Date: Summary dated October 21, 2021; docket last updated August 30, 2023
- URL: https://clearinghouse.net/case/18259/
- Accessed: 2026-12-20
- File: c-clearinghouse-nyser.txt
- Note: Secondary and marked "temporary" by its author. It lists a "Stipulation and Order" dated October 13, 2021 but the page text does not include a link to it; the document was not opened. The Clearinghouse gives the docket number as 650450/2014 consolidated into Index No. 100274/2013.

**Fact:** The case was stayed in 2021 on the Legislature's commitment to phase in Foundation Aid

> In 2021, the parties agreed to stay the case in light of the New York legislature's commitment to phase in the remaining annual funding required to fully fund the Foundation Aid formula.

**Fact:** A Stipulation and Order dated October 13, 2021 is listed

> Stipulation and Order | Oct. 13, 2021

**Fact:** Docket numbers: consolidated with the Aristy-Farer action in 2014

> Note that plaintiffs originally brought this action in 2014 under Index No. 650450/2014; on September 2, 2014, the action was consolidated with Miriam Aristy-Farer et al. v. The State of New York et al. under the current case docket number (Index No. 100274/2013).

### C26. N.Y. school funding back in court as small city districts seek more assistance (Spectrum News, September 15, 2026)

- Type: secondary (news report)
- Issuer: Spectrum News (Jack Arpey)
- Date: September 15, 2026
- URL: https://spectrumlocalnews.com/central-ny/politics/2026/09/15/ny-school-funding-in-court-
- Accessed: 2026-12-20
- File: c-spectrum-2026-09-15.txt
- Note: Secondary. The most recent item found on the small city districts (Maisto) case after the 2023 decision. It says the matter was before "the state Supreme Court" on Tuesday, September 15, 2026, and that a decision had not yet issued. The ruling, if any, was not found.

**Fact:** Status on September 15, 2026: argument in Supreme Court on whether the State has done enough

> Years after inadequate state funding was found to have been impacting outcomes in eight high-need small-city school districts, the question of whether New York has done enough to fix the problem was before the state Supreme Court Tuesday.

**Fact:** The State's position: full funding of Foundation Aid; multiyear phase-in completed in the 2023-24 budget; Rockefeller Institute report

> The state points in part to its full funding of Foundation Aid, New York’s primary formula for distributing state education funding. Lawmakers and Gov. Kathy Hochul completed a multiyear phase-in of the formula in the 2023-24 state budget and the state has also studied potential changes to the formula through a Rockefeller Institute report in 2024

**Fact:** The plaintiffs' position

> But attorneys for the plaintiffs argue that increasing overall education spending and relying on metrics in need of recalibration does not necessarily address the particular needs at the center of the case.

**Fact:** Court yet to decide

> The court will now determine whether the state has sufficiently demonstrated that it is meeting its constitutional obligation in the districts or whether additional action is needed.

## Not found / conflicts

### Not found

- NYSER stipulation and order (October 13, 2021), Supreme Court, New York County, Index No. 100274/2013 (consolidated with 650450/2014). The Clearinghouse page (C25) lists it but gave no link and it was not opened; the terms below are therefore known only from the Governor's release (C23), Education Law Center (C24) and the Clearinghouse summary (C25). The owner could get the stipulation from NYSCEF (the court's e-filing site) or from the Clearinghouse document list. No nycourts.gov address for it was seen.
- NYSER trial court orders of April 9, 2014 and November 18, 2014 (2014 NY Slip Op 32930[U] and 33765[U]), cited in the Appellate Division opinion (C17). Not opened.
- Maisto: no Court of Appeals action was found. C20, C21 and C22 mention none, and the searches run turned up none. Supreme Court (Albany County, O'Connor, J.) decisions on remittal were not opened: the order and judgment entered January 16, 2019 (reviewed in C21), the order of April 7, 2022 (reviewed in C22), and any decision after the argument reported on September 15, 2026 (C26). No later ruling was found.
- Official reporter pages for Maisto at www.nycourts.gov (blocked, not fetched): https://www.nycourts.gov/reporter/3dseries/2021/2021_03350.htm (196 A.D.3d 104, 2021 NY Slip Op 03350) and https://www.nycourts.gov/reporter/3dseries/2016/2016_26463.htm (2016 trial decision; the HCAP copy C19 is used instead). The 2021 and 2023 Third Department opinions (C21, C22) were instead taken from decisions.courts.state.ny.us, the court system's decisions host, which answered a plain request; if that host is treated as covered by the nycourts.gov block, C21 and C22 should be dropped and the opinions fetched by hand. The 2021 citation "196 AD3d 104" comes from the 2023 slip opinion, not from the 2021 slip opinion (which has no reporter cite); the printed A.D.3d page numbers for 2021 were not seen.
- Supreme Court's confirmation of the Judicial Referees' report in 2005 (DeGrasse, J.), reviewed in C13 and C14: no citation was seen in the opinions, so none is given here.
- Other suits filed or decided from 2018 to December 2026: the searches found no new school-funding suit beyond Maisto (still in its remedial phase) and NYSER (stayed in 2021). Two items that surfaced were not opened: a Center for Educational Equity (Teachers College) announcement dated July 16, 2024 of a "Constitutional School Funding Project" (https://www.tc.columbia.edu/marcomm/what-we-do/media/press-releases/2024/pr-cee-announces-constitutional-school-funding-project), and a 2026 ERASE Racism report on the school funding gap. Neither is a lawsuit. Brown v. State of New York, 144 A.D.3d 88 (2016), cited in C20, was not opened.
- The text of the statutes the courts describe (Education Law section 3602 and L 2007, ch 57) is not in this part; the courts' descriptions are quoted where the formula is described (C4, C10, C19).
- Foundation Aid enactment: no opinion quotes the Laws of 2007 bill text; the Third Department (C22) cites "L 2007, ch 57, codified at Education Law § 3602" and the Court of Appeals (C16) refers to "chapter 57 of the Laws of 2007".
- Legislative response, by ruling (as stated in the opinions): after Levittown, none stated by the majority (the dissent, C4, reports Governor Carey's five-year program proposal); after R.E.F.I.T. and CFE I, none (pleading-stage rulings); after CFE II, the 2004 extraordinary-session bill that was not enacted and the $300 million passed in August 2004 (C14, C13); after CFE III, the 2006 capital program of $2.6 billion (C14) and the Budget and Reform Act of 2007 (C22, C19); after the 2021 Maisto ruling, the State's position that its full funding of Foundation Aid is the response (C26, news report).

### Conflicts and discrepancies

- NYSER settlement: the Governor's release (C23) says the State agreed "to settle and discontinue" the case. Education Law Center (C24) says the parties "put the case on hold" and that plaintiffs can "immediately restart the case". The Clearinghouse summary (C25) says "the parties agreed to stay the case". The stipulation itself was not opened, so which description is right is not settled here. All three agree that the State committed to phase in full Foundation Aid by the FY 2024 budget.
- Foundation Aid phase-in extension: the Third Department in 2011 (C15, footnote 3, reporting plaintiffs' point about the 2009-10 Executive Budget) says the phase-in was extended "from four to eight years". The Third Department in 2017 and 2021 (C20, C21) says it was extended "from four years to seven years". Both are quoted; the budget documents were not opened.
- First-year Foundation Aid figure: "approximately $5.5 billion annually" (C19, C20, C21) against "$5.49 billion annually" (C22). Likely rounding.
- Statewide cost figure in CFE III: the State's plan said "$2.5 billion in additional revenues statewide" (C14 at 24); the Rosenblatt concurrence says "$2.45 billion" statewide (C14 at 32-33); the 2023 slip opinion (C22, footnote 1) says "$2.45 billion". These are different measures in the same record, not necessarily inconsistent.
- CFE III prints the capital program as "$9,179 billion" at pages 26-27 and "$9.179 billion" at page 32 (C14). The first looks like a typographical slip in the reporter; both are quoted as printed.
- Count of appearances in Maisto: C21 (2021) says the case "comes to us for a third time"; C22 (2023) says "a fourth time", counting the 2021 decision. Education Law Center (secondary, in a page fetched but not quoted here) calls the 2021 decision the second appeal after trial.
- Maisto trial decision date: HCAP lists September 19, 2016 (C19); the Third Department says the order was entered September 22, 2016 (C20). Not a true conflict.
- Whether the new September 2026 Maisto hearing was in "the state Supreme Court" (the news report, C26) was not checked against any court record.
- Constitution article XI, section 1: the Senate page marks its "most recent revision" as 2014-09-22 (C1). The wording of the section in every opinion quoted matches the current text.
- Dates in HCAP versus decisions: C2 is dated June 23, 1978 in HCAP and the Appellate Division (C3) gives the judgment date as December 22, 1978. Likewise C4 is dated June 23, 1982 (HCAP).

---

# New York source packet, Part D: passages added while drafting (2026-12-20)

### D1. New York State Constitution, article VIII, section 10, opening paragraph

- Type: constitution (official compilation)
- Issuer: New York State Senate, Open Legislation
- URL: https://www.nysenate.gov/legislation/laws/CNS/A8S10
- Accessed: 2026-12-20
- Pinpoint: art. VIII, § 10, opening paragraph
- File: b-cns-a8s10.txt
- Note: Added by the main session. B17a quotes the clauses for cities; this is the paragraph they complete.

**Fact:** Art. VIII § 10 — The limits are percentages of the average full valuation of taxable real estate, apart from debt service

> Hereafter, in any county, city, village or school district described in this section, the amount to be raised by tax on real estate in any fiscal year, in addition to providing for the interest on and the principal of all indebtedness, shall not exceed an amount equal to the following percentages of the average full valuation of taxable real estate of such county, city, village or school district,

### D2. Campaign for Fiscal Equity, Inc. v. State of New York, 8 N.Y.3d 14 (2006), the GCEI

- Type: court opinion
- Issuer: New York Court of Appeals
- URL: https://static.case.law/ny3d/8/html/0014-01.html
- Accessed: 2026-12-20
- Pinpoint: 8 N.Y.3d at 23
- File: c-cfe-iii-8-ny3d-14.txt
- Note: Added by the main session to define the index named in C14.

**Fact:** 8 N.Y.3d at 23 — The GCEI is the Geographic Cost of Education Index, provided by NCES

> and the Geographic Cost of Education Index (GCEI), provided by the National Center for Education Statistics.

### D3. Chapter 56 of 2025, Part A, § 10-b, amending Education Law 1950(5)(b) (BOCES costs)

- Type: bill
- Issuer: New York State Senate, Open Legislation
- URL: https://www.nysenate.gov/legislation/bills/2025/S3006/amendment/C
- Accessed: 2026-12-20
- File: a-bill-s3006c-2025-elfa.txt
- Note: Added by the main session. The BOCES description on the page rests on this passage.

**Fact:** Education Law 1950(5)(b) as amended — BOCES costs are allocated to component districts

> b. The cost of services herein referred to shall be the amount allo- cated to each component school district by the board of cooperative educational services to defray expenses of such board,


### D4. New Yorkers for Students' Educational Rights v. State of New York, Index No. 100274/2013, Stipulation and Order (Sup. Ct., N.Y. County, dated Oct. 13, 2021)

- Type: court filing (stipulation of the parties)
- Issuer: Supreme Court of the State of New York, County of New York (Hon. Richard Latin, J.S.C.); parties' counsel
- Date: Dated October 13, 2021
- URL: https://clearinghouse-umich-production.s3.amazonaws.com/media/doc/112868.pdf (document page: https://clearinghouse.net/doc/112868/)
- Accessed: 2026-12-20
- File: c-nyser-stipulation-2021-10-13.txt
- Note: Added by the main session to settle the conflict among C23, C24 and C25. The copy posted by the Civil Rights Litigation Clearinghouse is signed by counsel for all parties; the "SO ORDERED" line for the justice is blank in this copy. Pinpoints are PDF pages. PDF saved to `research/new-york/dl/` (this computer only).

**Fact:** p. 2-3 — Remaining claims: New York City and Schenectady

> WHEREAS the only remaining claims in this Action are the claims of plaintiffs Jamaica

**Fact:** p. 3 — The remaining claims concern the New York City and Schenectady districts

> asserted in the Third Amended Complaint against Defendant concerning the City School District of the City of New York and Schenectady City School Districts (the “Remaining Claims”);

**Fact:** p. 3 — The FY 2022 budget's Foundation Aid phase-in

> WHEREAS Defendant’s Fiscal Year 2022 Enacted State Budget provides for certain payments of Foundation Aid for School Years 2022, 2023 and 2024, including a Foundation Aid phase-in increase factor of one hundred percent by School Year 2024;

**Fact:** p. 3, ¶ 1 — Proceedings stayed

> 1) All proceedings in this Action (except proceedings as may be necessary to carry out the terms and conditions of this Stipulation) are hereby stayed until such date, if any, that (i) Plaintiffs move to vacate the stay and resume the Action on the Remaining Claims as set forth in Paragraph 2 below, or (ii) the case is withdrawn pursuant to the provisions of Paragraph 6 below.

**Fact:** pp. 3-4, ¶ 2 — When plaintiffs may move to resume

> 2) The Parties agree that Plaintiffs may move to vacate the stay and resume the Remaining Claims if the Enacted State Budget for Fiscal Year 2023 or Fiscal Year 2024 provides for: (i) a reduction in the Foundation Aid phase-in increase factor below 50 percent or 100 percent, respectively; or (ii) a reduction in Foundation Aid or the value of such aid from what would be provided for the respective school year based on the formula for calculation of Foundation Aid as of the Fiscal Year 2022 Enacted State Budget.

**Fact:** p. 4, ¶ 6 — Dismissal without prejudice if no motion within 60 days of the FY 2024 budget

> 6) If Plaintiffs do not move to vacate the stay as set forth in Paragraph 2 no later than sixty (60) days after enactment of the Fiscal Year 2024 Enacted State Budget, the Action will be dismissed, and any party may file the Proposed Order (attached as Exhibit A) with the Court, dismissing the Action without prejudice.

**Fact:** pp. 4-5, ¶ 7 — No obligation on the State

> 7) Nothing in this Stipulation should be construed as obligating Defendant to take any

**Fact:** p. 5, ¶ 7 continued

> action, including with respect to any budget for any fiscal year.

**Fact:** p. 6 — Date

> Dated: New York, New York October 13, 2021

**Fact:** p. 8 — The "SO ORDERED" line, blank in this copy

> SO ORDERED: ___________________________________ Justice Richard Latin

### D5. Division of the Budget, FY 2027 Enacted Budget Mid-Year Update (October 2026)

- Type: agency document
- Issuer: New York State Division of the Budget
- Date: October 2026
- URL: https://www.budget.ny.gov/pubs/archive/fy27/en/fy27fp-en-myu.pdf
- Accessed: 2026-12-20 (opened by the owner by hand; www.budget.ny.gov refuses automated requests)
- Pinpoint: PDF pp. 92-93 (printed pp. 86-87)
- File: d-dob-fy27-midyear.txt
- Note: PDF saved to `research/new-york/dl/` (this computer only). "SY 2027" is the 2026-27 school year.

**Fact:** PDF p. 92 — Total School Aid for SY 2027: $39.6 billion, up $1.9 billion (4.9 percent); Foundation Aid up $1.0 billion (3.9 percent)

> The Budget provides $39.6 billion in total School Aid for SY 2027, representing an annual increase of $1.9 billion (4.9 percent). This funding includes a $1.0 billion (3.9 percent) increase in Foundation Aid,

**Fact:** PDF p. 92 — Table, school year basis, millions of dollars: SY 2026 $37,775; SY 2027 $39,635; change $1,860

> Total 37,775 39,635 1,860 41,353 1,718 42,909 1,556 44,195 1,286

**Fact:** PDF p. 92 — Districts and students

> School Aid supports elementary and secondary education for roughly 2.4 million public school students in the State's 673 major school districts.

**Fact:** PDF p. 93 — Timing: about 70 percent paid in the first state fiscal year

> Because the State fiscal year begins annually on April 1 and the school year begins annually on July 1, the State typically pays approximately 70 percent of the annual school year commitment during the initial State fiscal year and the remaining 30 percent in the first quarter of the following State fiscal year.

**Fact:** PDF p. 93 — Sources: General Fund and dedicated gaming, cannabis, sports wagering and lottery revenues

> State School Aid is funded from the General Fund and dedicated revenues from commercial gaming, cannabis sales, mobile sports wagering, and the State lottery, including Video Lottery Terminals (VLTs).
