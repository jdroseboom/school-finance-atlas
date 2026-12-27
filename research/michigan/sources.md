# Michigan source packet

State: Michigan (MI)
Packet compiled: 2026-12-26 (all sources accessed that day)
Compiled by: three research runs (Part A, formula and 2026-27 figures; Part B, revenue, side topics and legislation; Part C, court cases) and additions by the main session (Part D). No page text is drafted here.

## How these sources were retrieved

- Plain requests only. Sites that refuse them are listed in `claims.md`; none was worked around.
- **Statutes and acts:** the Legislature's own pages, complete through Public Act 114 of 2026 when read.
- **Court opinions:** Harvard Caselaw Access Project, or the court's official copy where a case is not in it.
- **State aid payment report (D1):** opened by hand by the owner, who supplied screenshots. Transcribed by eye.
- `File:` names the text in `research/michigan/source-text/` that each quote was checked against.

## Cautions for drafting

- **Part D controls over parts A to C where they differ.** D1 replaces A's Detroit estimate; D2 explains what the House Fiscal Agency's district estimates are; D3 to D8 replace C's secondary sources for court orders.
- **Detroit:** sections 22a(2) and 22b(2) state the end of the special treatment as intent, and also set operative presumptions from 2026-27. D1 shows how the Department applied them: local property is counted in the 2026-27 calculation.
- **Read by eye, not checked by script:** the House Fiscal Agency's snapshot table (part A, section 8) and D1. The snapshot table was read once from a rendered image by the main session.
- **Covert's 2026-27 foundation allowance** differs across three official files. Do not print one without saying so.
- **Federal money:** the summary's 82.6 percent drop is a change in placeholders, not in federal aid (A47 to A49).
- **HCAP text** has scanning errors. Never carry one onto the page.
- Each part ends with "Not found" and "Conflicts". Read them before drafting.

## Verification

- **Quotes:** `node scripts/sources/check-quotes.mjs research/michigan/sources.md`, 2026-12-26: 541 checked, 0 missing (Part A 245, Part B 178, Part C 82, Part D 36).
- **Detroit:** D1's membership, local portion, and section 20, 22a, 22b, 51c and 51e lines rebuilt from the statute, matching the report to the cent.

---

# Michigan source packet, part A: formula and 2026-27 figures

Researcher A, 2026-12-26. Fiscal year 2026-27 is October 1, 2026 to September 30, 2027 ("the fiscal year ending September 30, 2027"). Calculations are labeled CALCULATION. HFA = House Fiscal Agency; SFA = Senate Fiscal Agency. Agency documents are support, not authority. History lines of every State School Aid Act section quoted here end with 2026 PA 25 or earlier; no later 2026 amendment appears in the compiled text.

## 1. Pupil membership

### A1. MCL 388.1606: State School Aid Act sec. 6 (membership)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1606
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1606.txt

**Fact:** Base definition: a 90/10 blend of the current fall count and the prior year supplemental count, in full-time equated (FTE) pupils.
> (4) "Membership", except as otherwise provided in this article, means for a district, a public school academy, or an intermediate district the sum of the product of .90 times the number of full-time equated pupils in grades K to 12 actually enrolled and in regular daily attendance in the district, public school academy, or intermediate district on the pupil membership count day for the current school year, plus the product of .10 times the final audited count from the supplemental count day of full-time equated pupils in grades K to 12 actually enrolled and in regular daily attendance in the district, public school academy, or intermediate district for the immediately preceding school year.
Pinpoint: sec. 6(4)

**Fact:** Fall count day is the first Wednesday in October.
> (7) "Pupil membership count day" of a district or intermediate district means: (a) Except as provided in subdivision (b) or (c), either of the following: (i) The first Wednesday in October each school year.
Pinpoint: sec. 6(7)(a)

**Fact:** The supplemental count day is defined by cross-reference to section 6a.
> (15) "Supplemental count day" means the day on which the supplemental pupil count is conducted under section 6a.
Pinpoint: sec. 6(15)

**Fact:** One pupil counts for no more than 1.0 FTE (subject to exceptions).
> (a) Except as otherwise provided in this subsection, and pursuant to subsection (6), a pupil is counted in membership in the pupil's educating district or districts. Except as otherwise provided in this subsection, an individual pupil must not be counted for more than a total of 1.0 full-time equated membership.
Pinpoint: sec. 6(4)(a)

**Fact:** A nonresident pupil educated without the resident district's approval, and outside the listed exceptions, is counted nowhere.
> (b) If a pupil is educated in a district other than the pupil's district of residence, if the pupil is not being educated as part of a cooperative education program, if the pupil's district of residence does not give the educating district its approval to count the pupil in membership in the educating district, and if the pupil is not covered by an exception specified in subsection (6) to the requirement that the educating district must have the approval of the pupil's district of residence to count the pupil in membership, the pupil is not counted in membership in any district.
Pinpoint: sec. 6(4)(b)

**Fact:** Special education pupils educated by the intermediate district count in the intermediate district.
> (c) A special education pupil educated by the intermediate district is counted in membership in the intermediate district.
Pinpoint: sec. 6(4)(c)

**Fact:** Charter pupils count in the charter.
> (g) A pupil enrolled in a public school academy is counted in membership in the public school academy.
Pinpoint: sec. 6(4)(g)

**Fact:** Age limits.
> (l) To be counted in membership, a pupil must meet the minimum age requirement to be eligible to attend school under section 1147 of the revised school code, MCL 380.1147, and must be less than 20 years of age on September 1 of the school year except as follows: (i) A special education pupil who is enrolled and receiving instruction in a special education program or service approved by the department, who does not have a high school diploma, and who is less than 26 years of age as of September 1 of the current school year is counted in membership.
Pinpoint: sec. 6(4)(l) and (l)(i)

**Fact:** Kindergarten FTE uses the grades 1 to 12 hour divisor.
> (r) Full-time equated memberships for pupils in kindergarten are determined by dividing the number of instructional hours scheduled and provided per year per kindergarten pupil by the same number used for determining full-time equated memberships for pupils in grades 1 to 12.
Pinpoint: sec. 6(4)(r)

**Fact:** New districts and academies, first two years: average of the current fall and supplemental counts if open before count day.
> (i) For a new district or public school academy beginning its operation after December 31, 1994, membership for the first 2 full or partial fiscal years of operation is determined as follows:
Pinpoint: sec. 6(4)(i)

**Fact:** A newly offered grade is averaged across the two current-year counts.
> (s) For a district or a public school academy that has pupils enrolled in a grade level that was not offered by the district or public school academy in the immediately preceding school year, the number of pupils enrolled in that grade level to be counted in membership is the average of the number of those pupils enrolled and in regular daily attendance on the pupil membership count day and the supplemental count day of the current school year.
Pinpoint: sec. 6(4)(s)

**Fact:** Nonpublic part-time pupils are capped at 0.75 FTE.
> (ii) A part-time pupil enrolled in a nonpublic school in grades K to 12 in accordance with section 166b must not be counted as more than 0.75 of a full-time equated membership.
Pinpoint: sec. 6(4)(ii)

**Fact:** ORDINARY RULE (every year except 2026-27): a district with fewer than 1,550 pupils, 4.5 or fewer pupils per square mile and no sec. 22d(2) funding gets the alternative figure.
> (x) Except for 2026-2027, if a district's membership for a particular fiscal year, as otherwise calculated under this subsection, would be less than 1,550 pupils, the district has 4.5 or fewer pupils per square mile, as determined by the department, and the district does not receive funding under section 22d(2), the district's membership is considered to be the membership figure calculated under this subdivision.
Pinpoint: sec. 6(4)(x), first sentence

**Fact:** A second ordinary exception covers a district with a deficit plan in a city of 9,000 to 11,000 in a county of 150,000 to 160,000.
> If a district has established a community engagement advisory committee in partnership with the department of treasury, is required to submit a deficit elimination plan or an enhanced deficit elimination plan under section 1220 of the revised school code, MCL 380.1220, and is located in a city with a population between 9,000 and 11,000, as determined by the department, that is in a county with a population between 150,000 and 160,000, as determined by the department, the district's membership is considered to be the membership figure calculated under this subdivision.
Pinpoint: sec. 6(4)(x), third sentence

**Fact:** 2026-27 ONLY: every district gets the greater of the current membership or the three-year average.
> For 2026-2027 only, every district's membership is considered to be the membership figure calculated under this subdivision. The membership figure calculated under this subdivision is the greater of the following: (i) The average of the district's membership for the 3-fiscal-year period ending with that fiscal year, calculated by adding the district's actual membership for each of those 3 fiscal years, as otherwise calculated under this subsection, and dividing the sum of those 3 membership figures by 3. (ii) The district's actual membership for that fiscal year as otherwise calculated under this subsection.
Pinpoint: sec. 6(4)(x)(i)-(ii)

**Fact:** Full-time equated class hours must follow section 101.
> (q) The number of class hours used to calculate full-time equated memberships must be consistent with section 101.
Pinpoint: sec. 6(4)(q)

### A2. HFA, Summary of FY 2026-27 Enacted (PA 25)
- Type: agency document (HFA), July 2026
- URL: https://www.house.mi.gov/hfa/PDF/Summaries/26h5630_SchAid_Enacted.pdf
- Accessed: 2026-12-26
- File: source-text/a-26h5630_SchAid_Enacted.txt

**Fact:** HFA calls the money one-time but its sentence on the membership rule does not itself say "2026-27 only". Membership money: $130.0 million plus $56.1 million.
> 2. Foundations: Three-Year Average Membership (Secs. 22a & 22b) Provides $130.0 million one-time Enrollment Stabilization Fund and $56.1 million one-time SAF for the costs of implementing a three-year average membership calculation for districts. A district’s membership is considered to be the greater of the current calculation or a three-year average.
Pinpoint: p. 1, item 2

### A3. HFA, History of Pupil Membership (9/16/2026)
- Type: agency document (HFA)
- URL: https://www.house.mi.gov/hfa/PDF/SchoolAid/SchAid_Data_History_of_Pupil_Membership.pdf
- Accessed: 2026-12-26
- File: source-text/a-SchAid_Data_History_of_Pupil_Membership.txt

**Fact:** Statewide 2026-27 membership estimate 1,360,000; payments are made on the three-year average. (This estimate is not the three-year figure.)
> 2026-27* 90/10 1,360,000
Pinpoint: p. 1, table row and note 3

**Fact:** Note on the estimate.
> 3. FY 2026-27 estimate is from the May 2026 Consensus Revenue Estimating Conference. However, payments will be made based on a three-year average pupil membership under 2026 PA 25.
Pinpoint: note 3

## 2. Foundation allowance, MCL 388.1620

### A4. MCL 388.1620: sec. 20 (foundation allowance)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1620
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1620.txt

**Fact:** Target foundation allowance.
> (1) For 2026-2027, the target foundation allowance is $10,300.00.
Pinpoint: sec. 20(1)

**Fact:** A district at last year's target gets this year's target.
> (a) For a district that had a foundation allowance for the immediately preceding fiscal year that was equal to the target foundation allowance for the immediately preceding fiscal year, the district receives a foundation allowance in an amount equal to the target foundation allowance described in subsection (1) for the current fiscal year.
Pinpoint: sec. 20(3)(a)

**Fact:** Hold harmless (above last year's target): lesser of dollar-increase method or CPI method. The statute does not use the words "hold harmless" here.
> (b) For a district that had a foundation allowance for the immediately preceding fiscal year that was greater than the target foundation allowance for the immediately preceding fiscal year, the district's foundation allowance is an amount equal to the lesser of (the sum of the district's foundation allowance for the immediately preceding fiscal year plus any per pupil amount calculated under section 20m(2) in the immediately preceding fiscal year plus the increase in the target foundation allowance for the current fiscal year, as compared to the immediately preceding fiscal year) or (the product of the district's foundation allowance for the immediately preceding fiscal year times the percentage increase in the United States Consumer Price Index in the calendar year ending in the immediately preceding fiscal year as reported by the May revenue estimating conference conducted under section 367b of the management and budget act, 1984 PA 431, MCL 18.1367b).
Pinpoint: sec. 20(3)(b)

**Fact:** Below-target districts: same lesser-of test.
> (c) For a district that had a foundation allowance in the immediately preceding fiscal year that was less than the target foundation allowance in effect for that fiscal year, the district's foundation allowance is an amount equal to the lesser of (the sum of district's foundation allowance for the immediately preceding fiscal year plus any per pupil amount calculated under section 20m(2) in the immediately preceding fiscal year plus the increase in the target foundation allowance for the current fiscal year, as compared to the immediately preceding fiscal year) or (the product of the district's foundation allowance for the immediately preceding fiscal year times the percentage increase in the United States Consumer Price Index in the calendar year ending in the immediately preceding fiscal year as reported by the May revenue estimating conference conducted under section 367b of the management and budget act, 1984 PA 431, MCL 18.1367b).
Pinpoint: sec. 20(3)(c)

**Fact:** Rounding up to a whole dollar.
> (d) For a district that has a foundation allowance that is not a whole dollar amount, the department shall round the district's foundation allowance up to the nearest whole dollar.
Pinpoint: sec. 20(3)(d)

**Fact:** State portion = lesser of allowance or target, minus local portion.
> (4) Except as otherwise provided in this subsection, the state portion of a district's foundation allowance is an amount equal to the district's foundation allowance or the target foundation allowance for the current fiscal year, whichever is less, minus the local portion of the district's foundation allowance.
Pinpoint: sec. 20(4), first sentence

**Fact:** For (3)(b) and (c) districts the state portion also subtracts the sec. 20m supplement.
> Except as otherwise provided in this subsection, for a district described in subsection (3)(b) and (c), the state portion of the district's foundation allowance is an amount equal to the target foundation allowance minus the district's foundation allowance supplemental payment per pupil calculated under section 20m and minus the local portion of the district's foundation allowance.
Pinpoint: sec. 20(4), second sentence

**Fact:** Headlee rollback does not raise the state share.
> For a district that has a millage reduction required under section 31 of article IX of the state constitution of 1963, the department shall calculate the state portion of the district's foundation allowance as if that reduction did not occur.
Pinpoint: sec. 20(4)

**Fact:** Pupils in choice (sec. 105/105c) get the lesser of the two allowances.
> (5) The allocation calculated under this section for a pupil is based on the foundation allowance of the pupil's district of residence. For a pupil enrolled under section 105 or 105c in a district other than the pupil's district of residence, the allocation calculated under this section is based on the lesser of the foundation allowance of the pupil's district of residence or the foundation allowance of the educating district.
Pinpoint: sec. 20(5)

**Fact:** Charters (public school academies) and CYBER SCHOOLS: both get $10,300 as enacted.
> (6) Except as otherwise provided in this subsection, for pupils in membership, other than special education pupils, in a public school academy, the allocation calculated under this section is an amount per membership pupil other than special education pupils in the public school academy equal to the target foundation allowance specified in subsection (1), or, for a public school academy that was issued a contract under section 552 of the revised school code, MCL 380.552, to operate as a school of excellence that is a cyber school, $10,300.00.
Pinpoint: sec. 20(6)

**Fact:** Consolidated districts: blended allowance plus $100, capped at the highest.
> (8) Subject to subsection (4), for a district that is formed or reconfigured after June 1, 2002 by consolidation of 2 or more districts or by annexation, the resulting district's foundation allowance under this section beginning after the effective date of the consolidation or annexation is the lesser of the sum of the average of the foundation allowances of each of the original or affected districts, calculated as provided in this section, weighted as to the percentage of pupils in total membership in the resulting district who reside in the geographic area of each of the original or affected districts plus $100.00 or the highest foundation allowance among the original or affected districts.
Pinpoint: sec. 20(8)

**Fact:** Rounding.
> (9) The department shall round each fraction used in making calculations under this section to the fourth decimal place and shall round the dollar amount of an increase in the target foundation allowance to the nearest whole dollar.
Pinpoint: sec. 20(9)

**Fact:** Special education pupils are paid under 51e, not 20.
> (10) State payments related to payment of the foundation allowance for a special education pupil are not calculated under this section but are instead calculated under section 51e.
Pinpoint: sec. 20(10)

**Fact:** Section 20 pays nothing; it feeds 22b.
> (12) Payments to districts and public school academies are not made under this section. Rather, the calculations under this section are used to determine the amount of state payments under section 22b.
Pinpoint: sec. 20(12)

**Fact:** Definition: Certified mills.
> (a) "Certified mills" means the lesser of 18 mills or the number of mills of school operating taxes levied by the district in 1993-94.
Pinpoint: sec. 20(14)

**Fact:** Definition: Local portion.
> (e) "Local portion of the district's foundation allowance" means an amount that is equal to the difference between (the sum of the product of the taxable value per membership pupil of all property in the district that is nonexempt property times the district's certified mills and, for a district with certified mills exceeding 12, the product of the taxable value per membership pupil of property in the district that is commercial personal property times the certified mills minus 12 mills) and (the quotient of the product of the captured assessed valuation under tax increment financing acts times the district's certified mills divided by the district's membership excluding special education pupils).
Pinpoint: sec. 20(14)

**Fact:** Definition: Membership.
> (f) "Membership" means the definition of that term under section 6 as in effect for the particular fiscal year for which a particular calculation is made.
Pinpoint: sec. 20(14)

**Fact:** Definition: Nonexempt property.
> (g) "Nonexempt property" means property that is not a principal residence, qualified agricultural property, qualified forest property, supportive housing property, industrial personal property, commercial personal property, or property occupied by a public school academy.
Pinpoint: sec. 20(14)

**Fact:** Definition: Cross-reference for property classes.
> (h) "Principal residence", "qualified agricultural property", "qualified forest property", "supportive housing property", "industrial personal property", and "commercial personal property" mean those terms as defined in section 1211 of the revised school code, MCL 380.1211.
Pinpoint: sec. 20(14)

**Fact:** Definition: School operating purposes.
> (j) "School operating purposes" means the purposes included in the operation costs of the district as prescribed in sections 7 and 18 and purposes authorized under section 1211 of the revised school code, MCL 380.1211.
Pinpoint: sec. 20(14)

**Fact:** Definition: School operating taxes.
> (k) "School operating taxes" means local ad valorem property taxes levied under section 1211 of the revised school code, MCL 380.1211, and retained for school operating purposes.
Pinpoint: sec. 20(14)

**Fact:** Definition: Taxable value per membership pupil.
> (m) "Taxable value per membership pupil" means taxable value, as certified by the county treasurer and reported to the department, for the calendar year ending in the current state fiscal year divided by the district's membership excluding special education pupils for the school year ending in the current state fiscal year.
Pinpoint: sec. 20(14)

**Fact:** Definition: Dissolved district.
> (c) "Dissolved district" means a district that loses its organization, has its territory attached to 1 or more other districts, and is dissolved as provided under section 12 of the revised school code, MCL 380.12.
Pinpoint: sec. 20(14)

**Fact:** Definition: Receiving district.
> (i) "Receiving district" means a district to which all or part of the territory of a dissolved district is attached under section 12 of the revised school code, MCL 380.12.
Pinpoint: sec. 20(14)

**Fact:** Definition: Current and preceding fiscal year.
> (b) "Current fiscal year" means the fiscal year for which a particular calculation is made.
Pinpoint: sec. 20(14)

TIF capture is netted out inside the "local portion" definition; "tax increment financing acts" is defined at 20(14)(l).

### A5. MCL 388.1620m: sec. 20m (supplemental per-pupil payment)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1620m
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1620m.txt

**Fact:** Who gets a supplemental: districts whose adjustment since 2020-21 is below the target's because of the millage limit.
> (2) The per-pupil allocation to each qualifying district under this section is the difference between the dollar amount of the adjustment from fiscal year 2020-2021 to the current fiscal year in the target foundation allowance minus the dollar amount of the adjustment from fiscal year 2020-2021 to the current fiscal year in a qualifying district's foundation allowance.
Pinpoint: sec. 20m(2) and (5)

**Fact:** Qualifying district definition.
> (5) As used in this section, "qualifying district" means a district where the millage limitation in section 1211(3) of the revised school code, MCL 380.1211, is applied due to the increase in the target foundation allowance from the immediately preceding fiscal year to the current fiscal year exceeding the percentage increase in the general price level in the immediately preceding calendar year applied to the district's immediately preceding fiscal year foundation allowance.
Pinpoint: sec. 20m(5)

### A6. HFA, Fiscal Snapshot: The Foundation Allowance (11/18/2026)
- Type: agency document (HFA)
- URL: https://www.house.mi.gov/hfa/PDF/FiscalSnapshot/SchAid_Foundation_Allowance_Nov2026.pdf
- Accessed: 2026-12-26
- File: source-text/a-SchAid_Foundation_Allowance_Nov2026.txt

**Fact:** HFA definitions of hold harmless and out-of-formula districts (agency terms).
> Districts with foundation allowances above the Target (due to high state and local revenue before Proposal A was implemented), called Hold Harmless districts, are allowed to levy additional local mills with voter approval to achieve their statutory foundation allowance.
Pinpoint: p. 2

### A7. SFA, detailed decision document, H.B. 5630 (08/03/2026), sec. 20 comparison
- Type: agency document (SFA)
- URL: https://sfa.senate.michigan.gov/media/uvpfawpl/ddk12_web.pdf
- Accessed: 2026-12-26
- File: source-text/a-sfa-ddk12_web.txt

**Fact:** SFA prints $8,240 for cyber charters in the Executive and Senate columns (first block shown here) and $10,300 in a later block. Column assignment is confirmed by the highlight sheet below.
> Target foundation allowance is $10,300 in FY 2026-27. Cyber charter schools: $8,240 in FY 2026-27.
Pinpoint: pp. 48-49

### A8. SFA, highlight sheet, H.B. 5630 (P.A. 25), item 34
- Type: agency document (SFA)
- URL: https://sfa.senate.michigan.gov/media/ru3dkznu/hik12_web.pdf
- Accessed: 2026-12-26
- File: source-text/a-sfa-hik12_web.txt

**Fact:** Column order of the change table: Governor, House, Senate, Conference.
> Gov's Changes to FY 2025-26 House Changes to FY 2025-26 Senate Changes to FY 2025-26 Conference Changes to FY 2025-26
Pinpoint: p. 9 header

**Fact:** CONFIRMED: the 80% cyber reduction ($8,240) was in the Governor and Senate versions only; House and Conference columns are zero.
> 34 Cyber schools reduction to 80% of target foundation allowance (53,000,000) (53,000,000) 0 0 0 0 (53,000,000) (53,000,000) 0 0 0 0
Pinpoint: p. 9, item 34

### A9. MCL 380.503: Revised School Code sec. 503 (charter taxes)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-503
- Accessed: 2026-12-26
- File: source-text/a-mcl-380-503.txt

**Fact:** Charters levy no tax.
> A public school academy may not levy ad valorem property taxes or another tax for any purpose.
Pinpoint: sec. 503(9)

### A10. HFA, History of Foundation Allowance Growth (9/16/2026)
- Type: agency document (HFA)
- URL: https://www.house.mi.gov/hfa/PDF/SchoolAid/SchAid_Data_History_of_Foundation_Allowance_Growth.pdf
- Accessed: 2026-12-26
- File: source-text/a-SchAid_Data_History_of_Foundation_Allowance_Growth.txt

**Fact:** 2025-26 target 10,050, 2026-27 target 10,300 (+250).
> 2025-2610 N/A 10,050 N/A 442 N/A 2026-27 N/A 10,300 N/A 250 N/A
Pinpoint: table rows

## 3. Proposal A obligation payment (22a) and discretionary payment (22b)

### A11. MCL 388.1622a: sec. 22a (Proposal A obligation payment)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1622a
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1622a.txt

**Fact:** Amounts and purpose: guarantee of 1994-95 per-pupil state and local operating revenue under Const art IX sec 11.
> (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $3,726,000,000.00 for 2025-2026 and there is allocated an amount not to exceed $3,562,000,000.00 for 2026-2027 for payments to districts and qualifying public school academies to guarantee each district and qualifying public school academy an amount equal to its 1994-95 total state and local per-pupil revenue for school operating purposes under section 11 of article IX of the state constitution of 1963.
Pinpoint: sec. 22a(1)

**Fact:** Guarantee lapses if the district levies less than its 1994 operating millage.
> Pursuant to section 11 of article IX of the state constitution of 1963, this guarantee does not apply to a district in a year in which the district levies a millage rate for school district operating purposes less than it levied in 1994.
Pinpoint: sec. 22a(1)

**Fact:** Unspent 22a money may supplement 22b and 51c.
> Funds allocated under this section that are not expended in the fiscal year for which they were allocated, as determined by the department, may be used to supplement the allocations under sections 22b and 51c to fully fund those allocations for the same fiscal year.
Pinpoint: sec. 22a(1)

**Fact:** State portion of the 1994-95 allowance: lesser of it or $6,500, minus certified-mills revenue.
> (a) Except as otherwise provided in this subsection, the state portion of a district's 1994-95 foundation allowance is an amount equal to the district's 1994-95 foundation allowance or $6,500.00, whichever is less, minus the difference between the sum of the product of the taxable value per membership pupil of all property in the district that is nonexempt property times the district's certified mills and, for a district with certified mills exceeding 12, the product of the taxable value per membership pupil of property in the district that is commercial personal property times the certified mills minus 12 mills and the quotient of the ad valorem property tax revenue of the district captured under tax increment financing acts divided by the district's membership.
Pinpoint: sec. 22a(2)(a)

**Fact:** Districts above $6,500 in 1994-95 add the excess minus current hold harmless millage revenue.
> (b) For a district that had a 1994-95 foundation allowance greater than $6,500.00, the state payment under this subsection is the sum of the amount calculated under subdivision (a) plus the amount calculated under this subdivision. The amount calculated under this subdivision must be equal to the difference between the district's 1994-95 foundation allowance minus $6,500.00 and the current year hold harmless school operating taxes per pupil. If the result of the calculation under subdivision (a) is negative, the negative amount is an offset against any state payment calculated under this subdivision. If the result of a calculation under this subdivision is negative, there is not a state payment or a deduction under this subdivision.
Pinpoint: sec. 22a(2)(b)

**Fact:** Qualifying charters (open in 1994-95) get their 1994-95 per-pupil payment.
> (3) For pupils in membership in a qualifying public school academy, there is allocated under this section to the authorizing body that is the fiscal agent for the qualifying public school academy for forwarding to the qualifying public school academy an amount equal to the 1994-95 per-pupil payment to the qualifying public school academy under section 20.
Pinpoint: sec. 22a(3)

**Fact:** Hold harmless millage definition.
> (f) "Hold harmless millage" means, for a district with a 1994-95 foundation allowance greater than $6,500.00, the number of mills by which the exemption from the levy of school operating taxes on a principal residence, qualified agricultural property, qualified forest property, supportive housing property, industrial personal property, commercial personal property, and property occupied by a public school academy could be reduced as provided in section 1211 of the revised school code, MCL 380.1211, and the number of mills of school operating taxes that could be levied on all property as provided in section 1211(2) of the revised school code, MCL 380.1211, as certified by the department of treasury for the 1994 tax year.
Pinpoint: sec. 22a(6)(f)

### A12. MCL 388.1622b: sec. 22b (discretionary payment and weighted payment)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1622b
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1622b.txt

**Fact:** Discretionary payment amounts: 2026-27 $6,914,450,000 plus $56,100,000 one year only.
> (1) Except as otherwise provided in this section, for discretionary nonmandated payments to districts under this section, there is allocated for 2025-2026 an amount not to exceed $6,783,000,000.00 from the state school aid fund and general fund appropriations in section 11, there is allocated for 2026-2027 an amount not to exceed $6,914,450,000.00 from the state school aid fund and general fund appropriations in section 11, and there is additionally allocated for 2026-2027 only an amount not to exceed $56,100,000.00 from the state school aid fund appropriation in section 11.
Pinpoint: sec. 22b(1)

**Fact:** Plus $130,000,000 from the enrollment stabilization fund, 2026-27 only.
> In addition, there is allocated for 2025-2026 only an amount not to exceed $124,000,000.00 from the state school aid fund appropriation in section 11, and there is allocated for 2026-2027 only an amount not to exceed $130,000,000.00 from the enrollment stabilization fund appropriation in section 11.
Pinpoint: sec. 22b(1)

**Fact:** THE OFFSET FORMULA: (20 + 20m + 51a(2),(3),(11) + 51e) minus (22a + 51c).
> (2) Subject to subsection (4) and section 296, the allocation to a district under subsection (1) is an amount equal to the sum of the amounts calculated under sections 20, 20m, 51a(2), 51a(3), 51a(11), and 51e, minus the sum of the allocations to the district under sections 22a and 51c.
Pinpoint: sec. 22b(2), first sentence

CALCULATION / reading: because 22a and 51c are subtracted, state money a district gets as a constitutional or court obligation (22a, 51c) reduces its discretionary 22b one for one; 22b makes up the rest of the sec. 20 state share. This is why the state share of the foundation arrives in two sections. No statutory sentence states the reason in those words; sec. 22b(1) calls 22b "discretionary nonmandated" and 22a(1) cites Const art IX sec 11.

**Fact:** Condition 22b(3)(a).
> (a) Comply with section 1280b of the revised school code, MCL 380.1280b.
Pinpoint: sec. 22b(3)

**Fact:** Condition 22b(3)(b)-(f).
> (b) Comply with sections 1278a and 1278b of the revised school code, MCL 380.1278a and 380.1278b. (c) Furnish data and other information required by state and federal law to the center and the department in the form and manner specified by the center or the department, as applicable. (d) Comply with section 1230g of the revised school code, MCL 380.1230g. (e) Comply with section 21f. (f) For a district that has entered into a partnership district agreement with the department, comply with section 22p.
Pinpoint: sec. 22b(3)

**Fact:** Condition 22b(3)(g): SB 903 spending rules, else sec. 164m.
> (g) Comply with 1 of the following, as applicable: (i) If Senate Bill No. 903 of the 103rd Legislature is enacted into law, section 1280h of the revised school code, MCL 380.1280h. (ii) If subparagraph (i) does not apply, section 164m.
Pinpoint: sec. 22b(3)

**Fact:** Condition 22b(3)(h): evidence-based curriculum or parent notice.
> (h) Comply with section 1280f of the revised school code, MCL 380.1280f. Beginning with the fiscal year ending September 30, 2026, if a district is not using a curriculum from the department's evidence-based curriculum list required under section 1280f
Pinpoint: sec. 22b(3)

**Fact:** Litigation costs and constitutional claims come out of 22b first.
> (6) From the allocation in subsection (1), the department shall pay up to $1,000,000.00 in litigation costs incurred by this state related to commercial or industrial property tax appeals, including, but not limited to, appeals of classification, that impact revenues dedicated to the state school aid fund. (7) From the allocation in subsection (1), the department shall pay up to $1,000,000.00 in litigation costs incurred by this state associated with lawsuits filed by 1 or more districts or intermediate districts against this state. If the allocation under this section is insufficient to fully fund all payments required under this section, the payments under this subsection must be made in full before any proration of remaining payments under this section.
Pinpoint: sec. 22b(6)-(7)

**Fact:** Escrow of discretionary funds for funding-adequacy claims.
> (8) It is the intent of the legislature that all constitutional obligations of this state have been fully funded under sections 22a, 31d, 51a, 51c, 51e, and 152a. If a claim is made by an entity receiving funds under this article that challenges the legislative determination of the adequacy of this funding or alleges that there exists an unfunded constitutional requirement, the state budget director may escrow or allocate from the discretionary funds for nonmandated payments under this section the amount as may be necessary to satisfy the claim before making any payments to districts under subsection (2).
Pinpoint: sec. 22b(8)

**Fact:** Court or local claims board violations are paid from 22b first.
> (9) If the local claims review board or a court of competent jurisdiction makes a final determination that this state is in violation of section 29 of article IX of the state constitution of 1963 regarding state payments to districts, the state budget director shall use work project funds under subsection (8) or allocate from the discretionary funds for nonmandated payments under this section the amount as may be necessary to satisfy the amount owed to districts before making any payments to districts under subsection (2).
Pinpoint: sec. 22b(9)

### A13. MCL 388.1896: sec. 296 (proration)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1896
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1896.txt

**Fact:** Protected from proration: 22a, 51c, 147c and others. 22b (including the 22b(4) weighted payment) is not on the list.
> (2) If the total maximum amount appropriated under all articles of this act from the state school aid fund and the school aid stabilization fund exceeds the amount available for expenditure from the state school aid fund for that fiscal year, payments under sections 11j, 11m, 22a, 26a, 26b, 26c, 31d, 31f, 51a(2), 51a(11), 51c, 53a, 56, 147c, 147e(2)(a), and 152a must be made in full.
Pinpoint: sec. 296(2)

CALCULATION / reading: out-of-formula districts (local revenue above the allowance) have no positive sec. 20 state portion, so their 22b(2) entitlement is small or zero (it still includes 20m and special education components net of 22a and 51c). The weighted payment under 22b(4) is "in addition to" 22b(1) and is not reduced by local revenue, so they receive it (see HFA rows for Baldwin and Covert, section 8).

### Detroit text: operative law and stated intent

Summary (CALCULATION / reading). (1) Sec. 20(4), effective 2026-10-01: the exclusion of community-district property from taxable value operates only "Before the fiscal year ending September 30, 2027", so it does not apply to 2026-27 by its own words; inclusion "on or after July 1, 2026" is stated as intent. (2) Sec. 22a(2)(a) and 22b(2), effective 2026-07-21: the reduction and offsetting increase are written without an end date; only an intent sentence says they stop in 2026-27. (3) The qualified-debt-agreement presumptions are written as operative text ("all of the following apply"). (4) The $124,000,000 one-time Detroit line is gone for 2026-27.

### A14. MCL 388.1620 (Detroit clauses)
- Type: statute
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1620
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1620.txt

**Fact:** Operative exclusion, limited to years before 2026-27.
> Before the fiscal year ending September 30, 2027, for a community district, if school operating taxes continue to be levied by a qualifying school district under section 12b of the revised school code, MCL 380.12b, with the same geographic area as the community district, the taxable value per membership pupil of property in the community district to be used for the purposes of this subsection does not include the taxable value of property within the geographic area of the community district.
Pinpoint: sec. 20(4)

**Fact:** Intent from 2026-27.
> Beginning with the fiscal year ending September 30, 2027, it is the intent of the legislature that the previous sentence no longer applies and the taxable value per membership pupil of property in the community district used for the purposes of this subsection includes the taxable value of property within the geographic area of the community district on or after July 1, 2026 and thereafter.
Pinpoint: sec. 20(4)

**Fact:** Community district allowance equals the old (qualifying) district's.
> (7) For pupils in membership, other than special education pupils, in a community district, the allocation calculated under this section is an amount per membership pupil other than special education pupils in the community district equal to the foundation allowance of the qualifying school district, as described in section 12b of the revised school code, MCL 380.12b, that is located within the same geographic area as the community district.
Pinpoint: sec. 20(7)

### A15. MCL 388.1622a (Detroit clauses)
- Type: statute
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1622a
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1622a.txt

**Fact:** Operative reduction of 22a.
> Except as otherwise provided in this subdivision, for a community district, the department shall reduce the allocation as otherwise calculated under this section by an amount equal to the amount of local school operating tax revenue that would otherwise be due to the community district if not for the operation of section 386 of the revised school code, MCL 380.386, and the amount of this reduction is offset by the increase in funding under section 22b(2).
Pinpoint: sec. 22a(2)(a)

**Fact:** Intent sentence.
> Beginning with the fiscal year ending September 30, 2027, it is the intent of the legislature that the previous sentence no longer applies and the allocation for a community district under this section shall not be reduced by the amount of local school operating tax revenue that would otherwise be due to the community district if not for the operation of section 386 of the revised school code, MCL 380.386, and no offset is provided by increased funding under section 22b(2).
Pinpoint: sec. 22a(2)(a)

**Fact:** Operative presumptions.
> Beginning with the fiscal year ending September 30, 2027, for a qualifying school district that has entered into a qualified debt agreement, all of the following apply: (i) The qualifying school district is presumed to have paid the unpaid obligations of the qualifying school district under the qualified debt agreement and repaid all outstanding operating obligations of the qualifying school district. (ii) Section 386 of the revised school code, MCL 380.386, is presumed to no longer apply to the community district. (iii) The qualifying school district is presumed, after payment under subdivision (a), to have remitted to the community district any remaining money in any revenue fund established under the qualified debt agreement.
Pinpoint: sec. 22a(2)(a)(i)-(iii)

### A16. MCL 388.1622b (Detroit clauses)
- Type: statute
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1622b
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1622b.txt

**Fact:** Operative offset.
> Except as otherwise provided in this subsection, for a community district, the allocation as otherwise calculated under this section is increased by an amount equal to the amount of local school operating tax revenue that would otherwise be due to the community district if not for the operation of section 386 of the revised school code, MCL 380.386, to offset the absence of local school operating revenue in a community district in the funding of the state portion of the foundation allowance under section 20(4).
Pinpoint: sec. 22b(2)

**Fact:** Intent sentence.
> Beginning with the fiscal year ending September 30, 2027, it is the intent of the legislature that the previous sentence no longer applies.
Pinpoint: sec. 22b(2)

**Fact:** Operative presumptions.
> Beginning with the fiscal year ending September 30, 2027, for a qualifying school district that has entered into a qualifying debt agreement, all of the following apply: (a) The qualifying school district is presumed to have paid the unpaid obligations of the qualifying school district under the qualified debt agreement and repaid all outstanding operating obligations of the qualifying school district. (b) Section 386 of the revised school code, MCL 380.386, is presumed to no longer apply to the community district. (c) The qualifying school district is presumed, after payment under subdivision (a), to have remitted to the community district any remaining money in any revenue fund established under the qualified debt agreement.
Pinpoint: sec. 22b(2)(a)-(c)

### A17. HFA enacted summary (Detroit item)
- Type: agency document (HFA)
- URL: https://www.house.mi.gov/hfa/PDF/Summaries/26h5630_SchAid_Enacted.pdf
- Accessed: 2026-12-26
- File: source-text/a-26h5630_SchAid_Enacted.txt

**Fact:** HFA: $124.0 million line eliminated; intent to count Detroit taxable value.
> 4. Foundations: DPSCD (Secs. 22a & 22b) Eliminates $124.0 million one-time SAF for Detroit Public Schools Community District (DPSCD) costs and provides intent that DPSCD’s taxable value per pupil begin to be counted toward the local portion of the district’s foundation allowance.
Pinpoint: p. 2, item 4

## 4. Weighted pupil membership

### A18. MCL 388.1606(21): sec. 6(21)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1606
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1606.txt

**Fact:** Base is zero.
> (21) "Weighted pupil membership" means that term as calculated in this subsection. For the purposes of calculations under this subsection, the base weighted pupil membership for a district is 0.
Pinpoint: sec. 6(21), lead-in

**Fact:** English learners: counted from the preceding year.
> (a) For each full-time English language learner counted in membership in a district in the immediately preceding fiscal year, the weighted pupil membership for that district must be increased as follows:
Pinpoint: sec. 6(21)(a)

**Fact:** EL weight, WIDA 1.0-1.9: 0.1940 (intent 0.75). No weight is listed for scores of 4.0 and above.
> (i) For a full-time equivalent English language learner who was assessed in the immediately preceding fiscal year under the WIDA ACCESS for English language learners or the WIDA Alternate ACCESS with a WIDA ACCESS or WIDA Alternate ACCESS composite score between 1.0 and 1.9, as applicable to each assessment, an increase of 0.1940. It is intended that the additional weighted pupil membership under this subparagraph be increased annually until it equals 0.75.
Pinpoint: sec. 6(21)(a)

**Fact:** EL weight, WIDA 2.0-2.9: 0.1339 (intent 0.50). No weight is listed for scores of 4.0 and above.
> (ii) For a full-time equivalent English language learner who was assessed in the immediately preceding fiscal year under the WIDA ACCESS for English language learners or the WIDA Alternate ACCESS with a WIDA ACCESS or WIDA Alternate ACCESS composite score between 2.0 and 2.9, as applicable to each assessment, an increase of 0.1339. It is intended that the additional weighted pupil membership under this subparagraph be increased annually until it equals 0.50.
Pinpoint: sec. 6(21)(a)

**Fact:** EL weight, WIDA 3.0-3.9: 0.0219 (intent 0.35). No weight is listed for scores of 4.0 and above.
> (iii) For a full-time equivalent English language learner who was assessed in the immediately preceding fiscal year under the WIDA ACCESS for English language learners or the WIDA Alternate ACCESS with a WIDA ACCESS or WIDA Alternate ACCESS composite score between 3.0 and 3.9, as applicable to each assessment, an increase of 0.0219. It is intended that the additional weighted pupil membership under this subparagraph be increased annually until it equals 0.35.
Pinpoint: sec. 6(21)(a)

**Fact:** Economically disadvantaged pupils: count is the greatest of (A)-(D).
> (b) For each economically disadvantaged pupil counted in membership in a district, the weighted pupil membership for that district must be increased as follows: (i) For the purpose of this subparagraph, the department shall determine the number of pupils in membership who are economically disadvantaged as the greatest of the following:
Pinpoint: sec. 6(21)(b)(i)

**Fact:** (A) prior-year reported count.
> (A) The number of membership pupils in the district who are determined to be economically disadvantaged, as reported to the center in the form and manner prescribed by the center not later than the fifth Wednesday after the pupil membership count day of the immediately preceding fiscal year.
Pinpoint: sec. 6(21)(b)(i)(A)

**Fact:** (B) community eligibility program: identified student percentage, first year after entry.
> (B) If the district is in the community eligibility program, the number of pupils determined to be eligible based on the product of the identified student percentage multiplied by the total number of pupils in the district, as reported to the center in the form and manner prescribed by the center not later than the fifth Wednesday after the pupil membership count day of the immediately preceding fiscal year. These calculations must be made at the building level. This sub-subparagraph applies only to an eligible district for the fiscal year immediately following the first fiscal year in which it is in the community eligibility program.
Pinpoint: sec. 6(21)(b)(i)(B)

**Fact:** (C) new district.
> (C) If the district began operations as a district after the pupil membership count day of the current fiscal year, the number of membership pupils in the district who are determined to be economically disadvantaged, as reported to the center in the form and manner prescribed by the center not later than the fifth Wednesday after the supplemental count day of the current fiscal year.
Pinpoint: sec. 6(21)(b)(i)(C)

**Fact:** (D) egregious reporting error over 20 percentage points.
> (D) If, for a particular fiscal year, the number of membership pupils in a district who are determined under sub-subparagraph (A) to be economically disadvantaged or to be eligible based on the identified student percentage varies by more than 20 percentage points from the number of those pupils in the district as calculated under sub-subparagraph (A) for the immediately preceding fiscal year caused by an egregious reporting error by the district, the department may choose to have the calculations under sub-subparagraph (A) instead be made using the number of membership pupils in the district who are determined to be economically disadvantaged, as reported to the center in the form and manner prescribed by the center not later than the fifth Wednesday after the supplemental count day of the immediately preceding fiscal year.
Pinpoint: sec. 6(21)(b)(i)(D)

**Fact:** Opportunity index score.
> (ii) Each district must be assigned an opportunity index score each fiscal year, the value of which is the quotient of the number of economically disadvantaged pupils as determined under this subdivision for the district and the total number of pupils in the district in the immediately preceding fiscal year, multiplied by 100 and rounded up to the nearest whole number. Each district must be assigned an opportunity index band as follows:
Pinpoint: sec. 6(21)(b)(ii)

**Fact:** Opportunity band 1, score 0 to under 20: 0.1913 to 0.1965, with intent target.
> (A) A district with an opportunity index score greater than or equal to 0 but less than 20 must be assigned to band 1 and must receive an additional weighted pupil membership of at least 0.1913 and not more than 0.1965 for each economically disadvantaged pupil. The additional weighted pupil membership under this sub-subparagraph must be an amount equal to the district's opportunity index score minus 1, multiplied by the band adjustment factor applicable to this subdivision, plus 0.1913 multiplied by the number of pupils identified as economically disadvantaged under this sub-subparagraph. It is intended that the additional weighted pupil membership under this sub-subparagraph be increased annually until it reaches between 0.35 and 0.36 per economically disadvantaged pupil.
Pinpoint: sec. 6(21)(b)(ii)(A)

**Fact:** Opportunity band 2, 20 to under 44: 0.1968 to 0.2046, with intent target.
> (B) A district with an opportunity index score greater than or equal to 20 but less than 44 must be assigned to band 2 and must receive an additional weighted pupil membership of at least 0.1968 and not more than 0.2046 for each economically disadvantaged pupil. The additional weighted pupil membership under this sub-subparagraph must be an amount equal to the district's opportunity index score minus 20, multiplied by the band adjustment factor applicable to this subdivision, plus 0.1968 multiplied by the number of pupils identified as economically disadvantaged under this sub-subparagraph. It is intended that the additional weighted pupil membership under this sub-subparagraph be increased annually until it reaches between 0.36 and 0.375 per economically disadvantaged pupil.
Pinpoint: sec. 6(21)(b)(ii)(B)

**Fact:** Opportunity band 3, 44 to under 59: 0.2050 to 0.2126, with intent target.
> (C) A district with an opportunity index score greater than or equal to 44 but less than 59 must be assigned to band 3 and must receive an additional weighted pupil membership of at least 0.2050 and not more than 0.2126 for each economically disadvantaged pupil. The additional weighted pupil membership under this sub-subparagraph must be an amount equal to the district's opportunity index score minus 44, multiplied by the band adjustment factor applicable to this subdivision, plus 0.2050 multiplied by the number of pupils identified as economically disadvantaged under this sub-subparagraph. It is intended that the additional weighted pupil membership under this sub-subparagraph be increased annually until it reaches between 0.375 and 0.39 per economically disadvantaged pupil.
Pinpoint: sec. 6(21)(b)(ii)(C)

**Fact:** Opportunity band 4, 59 to under 73: 0.2132 to 0.2284, with intent target.
> (D) A district with an opportunity index score greater than or equal to 59 but less than 73 must be assigned to band 4 and must receive an additional weighted pupil membership of at least 0.2132 and not more than 0.2284 for each economically disadvantaged pupil. The additional weighted pupil membership under this sub-subparagraph must be an amount equal to the district's opportunity index score minus 59, multiplied by the band adjustment factor applicable to this sub-subparagraph, plus 0.2132 multiplied by the number of pupils identified as economically disadvantaged under this sub-subparagraph. It is intended that the additional weighted pupil membership under this sub-subparagraph be increased annually until it reaches between 0.39 and 0.42 per economically disadvantaged pupil.
Pinpoint: sec. 6(21)(b)(ii)(D)

**Fact:** Opportunity band 5, 73 to under 85: 0.2296 to 0.2546, with intent target.
> (E) A district with an opportunity index score greater than or equal to 73 but less than 85 must be assigned to band 5 and must receive an additional weighted pupil membership of at least 0.2296 and not more than 0.2546 for each economically disadvantaged pupil. The additional weighted pupil membership under this sub-subparagraph must be an amount equal to the district's opportunity index score minus 73, multiplied by the band adjustment factor applicable to this sub-subparagraph, plus 0.2296 multiplied by the number of pupils identified as economically disadvantaged under this sub-subparagraph. It is intended that the additional weighted pupil membership under this sub-subparagraph be increased annually until it reaches between 0.42 and 0.47 per economically disadvantaged pupil.
Pinpoint: sec. 6(21)(b)(ii)(E)

**Fact:** Opportunity band 6, 85 and above: 0.2569, with intent target.
> (F) A district with an opportunity index score greater than or equal to 85 must be assigned to band 6 and must receive an additional weighted pupil membership at a rate of 0.2569 for each economically disadvantaged pupil. It is intended that the additional weighted pupil membership under this sub-subparagraph will be increased annually until it reaches 0.47 per economically disadvantaged pupil.
Pinpoint: sec. 6(21)(b)(ii)(F)

**Fact:** Band adjustment factor.
> (G) As used in this subparagraph, "band adjustment factor" means an amount equal to the difference between the lowest and highest reimbursement bounds for each band, divided by the number of possible opportunity index scores in that band.
Pinpoint: sec. 6(21)(b)(ii)(G)

**Fact:** Definition of economically disadvantaged.
> (i) "Economically disadvantaged" means a pupil who has been determined eligible for free or reduced-price meals as determined under the Richard B. Russell national school lunch act, 42 USC 1751 to 1769j; who is in a household receiving supplemental nutrition assistance program or temporary assistance for needy families assistance; or who is homeless, migrant, or in foster care, as reported to the center.
Pinpoint: sec. 6(21)(d)(i)

**Fact:** Definition of English language learner.
> (ii) "English language learner" means limited English proficient pupils who speak a language other than English as their primary language and have difficulty speaking, reading, writing, or understanding English as reported to the center.
Pinpoint: sec. 6(21)(d)(ii)

**Fact:** CREC must estimate the weighted counts.
> (c) To assist the legislature in determining necessary funding levels to support foundation allowance payments for weighted pupil membership calculated in this subsection, each revenue estimating conference conducted under section 367b of the management and budget act, 1984 PA 431, MCL 18.1367b, must include estimated pupil counts necessary to determine a weighted pupil membership under this subsection for the current and subsequent 2 fiscal years.
Pinpoint: sec. 6(21)(c)

CALCULATION (statute text, formula ambiguity): integer scores per band are 20 (0-19), 24, 15, 14, 12. Factor = (upper - lower) / count: band 1 0.00026; band 2 0.000325; band 3 0.000506667; band 4 0.001085714; band 5 0.002083333. The formula is "score minus [band floor]" except band 1, which says "score minus 1", so a score of 0 would compute below 0.1913 although the text says "at least 0.1913"; and the printed upper bound of each band is never exactly reached. Do not present a district weight without its official score.

CALCULATION: one unit of weight is worth $10,300. EL weights 0.1940 / 0.1339 / 0.0219 = $1,998.20 / $1,379.17 / $225.57. Band 1 minimum 0.1913 = $1,970.39; band 6 0.2569 = $2,646.07 (before any proration).

### A19. MCL 388.1622b(4) (appropriation)
- Type: statute
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1622b
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1622b.txt

**Fact:** Weighted payment: "up to" $1,627,665,100, equal to target times weighted membership, subject to conditions and proration.
> (4) In addition to the allocation under subsection (1), and subject to subsection (3) and section 296, from the state school aid fund money appropriated in section 11 there is allocated for 2026-2027 an amount not to exceed $1,627,665,100.00 for a weighted foundation payment to districts in an amount equal to the target foundation allowance multiplied by the weighted pupil membership for the district.
Pinpoint: sec. 22b(4)

CALCULATION: $1,627,665,100 / $10,300 = 158,025.7 weighted pupils fundable at full rate. If claims exceed the cap or the fund is short, sec. 296 proration (A-section above) applies; 22b(4) has no separate proration clause.

### A20. SB 903 bill page
- Type: bill history (Michigan Legislature)
- URL: https://www.legislature.mi.gov/Bills/Bill?ObjectName=2025-SB-0903
- Accessed: 2026-12-26
- File: source-text/a-bill-2025-SB-0903.txt

**Fact:** SB 903 became Public Act 22 of 2026, so sec. 22b(3)(g)(ii) (sec. 164m) does not apply.
> Senate Bill 903 of 2026 (Public Act 22 of 2026)
Pinpoint: page title

### A21. MCL 380.1280h: Revised School Code sec. 1280h (PA 22 of 2026)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1280h
- Accessed: 2026-12-26
- File: source-text/a-mcl-380-1280h.txt

**Fact:** Who it binds.
> (1) The board of a school district or board of directors of a public school academy that receives a weighted foundation payment under section 22b of the state school aid act of 1979, MCL 388.1622b, must do all of the following:
Pinpoint: sec. 1280h(1)

**Fact:** Rule 1280h(1)(a)-(c).
> (a) Address student achievement and success, including, but not limited to, literacy and mathematics. (b) Provide direct English language development instruction to English language learners. (c) Provide instruction to at-risk pupils that is consistent with the requirements under section 1280f.
Pinpoint: sec. 1280h(1)

**Fact:** Rule 1280h(1)(d)-(e) WIDA and minimum minutes.
> (d) Administer to English language learners the English language proficiency assessment known as the "WIDA ACCESS for English language learners" or the "WIDA Alternate ACCESS". (e) Agree to meet or exceed the minimum number of minutes per week, as determined by the department under subsection (2), that the school district or public school academy provides direct English language development instruction.
Pinpoint: sec. 1280h(1)

**Fact:** Rule 1280h(1)(f) K-12 multi-tiered system of supports.
> (f) Implement a multi-tiered system of supports that is an evidence-based framework that uses data-driven problem solving to integrate academic and behavioral instruction and that uses intervention delivered to all pupils in varying intensities based on pupil needs. The multi-tiered system of supports must be implemented in grades K to 12, or, if the school district or public school academy does not operate all of grades K to 12, for all of the grades it operates.
Pinpoint: sec. 1280h(1)

**Fact:** Rule 1280h(1)(g) use and 2% administration cap.
> (g) Support pupil needs for pupils counted toward the school district's or public school academy's weighted pupil membership, including, but not limited to, items identified in a district's Michigan Integrated Continuous Improvement Process (MICIP) plan. An amount not to exceed 2% of the amount received from weighted foundation payments under section 22b of the state school aid act of 1979, MCL 388.1622b, may be used to support administrative costs related to complying with this section.
Pinpoint: sec. 1280h(1)

**Fact:** Rule 1280h(1)(h)-(i) reporting and audit, repayment of disallowances.
> (h) Provide information to the department, in a form and manner determined by the department, necessary for the department to monitor programs and services described in this section for compliance with the requirements of this section, and to ensure the multi-tiered system of supports and English language learner programs are implemented with fidelity. (i) Allow access for the department or the department's designee to audit all records related to the program for which it receives those funds. The district shall reimburse this state for all disallowances found in any audit.
Pinpoint: sec. 1280h(1)

**Fact:** Rule 1280h(1)(j) annual notice to parents.
> (j) Communicate the following information to parents and legal guardians at least annually, as applicable for grades offered by the school district or public school academy:
Pinpoint: sec. 1280h(1)

**Fact:** Department sets English learner program models and monitors.
> (2) The department shall establish English language learner program models that establish a minimum number of minutes per week that school districts and public school academies must provide direct English language development instruction for pupils according to the pupil's proficiency levels. The program models described in this subsection must be compliant with federal requirements related to English language learner program services. (3) The department shall monitor school districts and public school academies for compliance with this section and may require school districts and public school academies to provide any information to the department, in a form and manner determined by the department, necessary to fulfill this requirement.
Pinpoint: sec. 1280h(2)-(3)

**Fact:** History line: immediate effect 2026-07-21.
> History: Add. 2026, Act 22, Imd. Eff. July 21, 2026
Pinpoint: history

### A22. MCL 388.1764m: sec. 164m (fallback requirements)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1764m
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1764m.txt

**Fact:** 164m applies only "Except as otherwise provided in section 22b(3)(g)", i.e. only if SB 903 was not enacted.
> (1) Except as otherwise provided in section 22b(3)(g), a district that receives funds under section 22b(4) must do all of the following:
Pinpoint: sec. 164m(1)

### A23. MCL 388.1631a: sec. 31a as amended (health centers and screenings only)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1631a
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1631a.txt

**Fact:** 31a(1): school-based health centers $33,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $33,000,000.00, to support primary health care services provided to children and adolescents up to age 21.
Pinpoint: sec. 31a(1)

**Fact:** 31a(2): hearing, vision and dental screening.
> (2) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $10,150,000.00 for the state portion of the hearing and vision screenings as described in part 93 of the public health code, 1978 PA 368, MCL 333.9301 to 333.9329, and, from the general fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $1,500,000.00
Pinpoint: sec. 31a(2)

### A24. PA 25 of 2026, enacting section 2 (repeals)
- Type: public act
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2026-0025.txt

**Fact:** Sections 41, 41b, 61d and others are repealed.
> Enacting section 2. Sections 11y, 11aa, 11bb, 23g, 25g, 27k, 35e, 41, 41b, 55, 61d, 97k, 99, 99aa, 99ee, 99mm, 107a, 147g, and 164j of the state school aid act of 1979, 1979 PA 94, MCL 388.1611y, 388.1611aa, 388.1611bb, 388.1623g, 388.1625g, 388.1627k, 388.1635e, 388.1641, 388.1641b, 388.1655, 388.1661d, 388.1697k, 388.1699, 388.1699aa, 388.1699ee, 388.1699mm, 388.1707a, 388.1747g, and 388.1764j, are repealed.
Pinpoint: enacting sec. 2

31a confirmed: the compiled sec. 31a contains only health center and screening allocations (HFA line items: 31a(1) $33,000,000, 31a(2) $11,650,000 including $10,150,000 SAF and $1,500,000 other).

### A25. PA 15 of 2025, sec. 31a and 41 (the 2025-26 At-Risk and English learner structure; HISTORY)
- Type: public act, approved 2025-10-07
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2025-PA-0015.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2025-0015.txt

**Fact:** 2025-26 At-Risk allocation.
> Sec. 31a. (1) There is allocated for 2025-2026 an amount not to exceed $1,336,805,000.00 from the state school aid fund money appropriated in section 11 and an amount not to exceed $1,500,000.00 from the general fund money appropriated in section 11 for payments to eligible districts and eligible public school academies for the purposes of ensuring that pupils are proficient in English language arts by the end of grade 3
Pinpoint: sec. 31a(1)

**Fact:** 2025-26 At-Risk was already called a weighted foundation per pupil payment: $1,293,655,000.
> (3) From the state school aid fund money allocated under subsection (1), there is allocated for 2025-2026 an amount not to exceed $1,293,655,000.00 to continue a weighted foundation per pupil payment for districts and public school academies enrolling economically disadvantaged pupils. The department shall pay under this subsection to each eligible district or eligible public school academy an amount per pupil equal to a percentage calculated under subsection (4) multiplied by the target foundation allowance for the following, as applicable:
Pinpoint: sec. 31a(3)

**Fact:** 2025-26 band 1 nominal reimbursement rate 35.0% to under 36.0% (band 6: 47.0%).
> (a) A district or public school academy with an opportunity index score greater than or equal to 0 but less than 20 must be assigned to band 1 and shall receive reimbursement under subsection (3) at a rate of at least 35.0% and less than 36.0%. The reimbursement rate under this subdivision must be an amount equal to the district�s opportunity index score minus 1, multiplied by the band adjustment factor applicable to this subdivision, plus 35.0%.
Pinpoint: sec. 31a(4)(a)

**Fact:** Band 6 rate.
> (f) A district or public school academy with an opportunity index score greater than or equal to 85 must be assigned to band 6 and shall receive reimbursement under subsection (3) at a rate of 47.0%.
Pinpoint: sec. 31a(4)(f)

**Fact:** 2025-26 proration with a floor of 11.5% of target per economically disadvantaged pupil.
> if necessary, the department shall prorate payments under this section, except payments under subsection (7), (8), or (23), by reducing the amount of the allocation as otherwise calculated under this section by an equal percentage per district. Subject to the availability of funds, if proration is necessary under this subsection, the department must ensure that no district receives an amount less than 11.5% of the target foundation for each economically disadvantaged pupil enrolled
Pinpoint: sec. 31a(19)

**Fact:** 2025-26 English learner allocation $62,732,600.
> From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $62,732,600.00 for 2025-2026 for payments to eligible districts for services for English language learners
Pinpoint: sec. 41(1)

**Fact:** 2025-26 per-pupil amounts $2,329 / $1,608 / $263 with intent of 75/50/35 percent of target.
> (a) $2,329.00 per full-time equivalent English language learner who has been assessed under the WIDA ACCESS for English language learners or the WIDA Alternate ACCESS with a WIDA ACCESS or WIDA Alternate ACCESS composite score between 1.0 and 1.9, or less, as applicable to each assessment. It is the intent of the legislature to increase this amount until it reaches 75% of the target foundation allowance. (b) $1,608.00 per full-time equivalent English language learner who has been assessed under the WIDA ACCESS for English language learners or the WIDA Alternate ACCESS with a WIDA ACCESS or WIDA Alternate ACCESS composite score between 2.0 and 2.9, or less, as applicable to each assessment. It is the intent of the legislature to increase this amount until it reaches 50% of the target foundation allowance. (c) $263.00 per full-time equivalent English language learner who has been assessed under the WIDA ACCESS for English language learners or the WIDA Alternate ACCESS with a WIDA ACCESS or WIDA Alternate ACCESS composite score between 3.0 and 3.9, or less, as applicable to each assessment. It is the intent of the legislature to increase this amount until it reaches 35% of the target foundation allowance.
Pinpoint: sec. 41(2)

### A26. HFA and SFA on the transfer into 22b(4)
- Type: agency document (HFA)
- URL: https://www.house.mi.gov/hfa/PDF/Summaries/26h5630_SchAid_Enacted.pdf
- Accessed: 2026-12-26
- File: source-text/a-26h5630_SchAid_Enacted.txt

**Fact:** HFA: $1.6 billion from 31a and 41, each with a 20% increase; EL and disadvantaged weights.
> 3. Foundations: Weighted Pupil Membership (Sec. 22b(4)) – NEW In addition to the foundation allowance, creates a “weighted pupil membership” that increases funding to districts for students who are English language learners (ELLs) or are economically disadvantaged. The funding amount is based on a percentage of the foundation allowance. Transfers $1.6 billion (including 20% increases for each line) from Sec. 31a (At-Risk) and Sec. 41 (Bilingual Education) to Sec. 22b(4) to support the weighted formula. At-Risk pupils are counted as between 0.1913 to 0.2569 weighted pupil FTEs, and ELL pupils are counted as between 0.0219 to 0.1940 weighted pupil FTEs.
Pinpoint: p. 1, item 3

CALCULATION: $1,293,655,000 x 1.2 + $62,732,600 x 1.2 = $1,627,665,120, which matches the $1,627,665,100 cap. The new weights (0.19 to 0.26) are far lower than the 2025-26 nominal rates (35% to 47%), which were prorated; do not compare them as if both were paid rates.

## 5. Local operating mills and property tax

### A27. MCL 380.1211: Revised School Code sec. 1211
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1211
- Accessed: 2026-12-26
- File: source-text/a-mcl-380-1211.txt

**Fact:** 18 mills (or 1993 rate if lower) on nonexempt property; homes and listed classes exempt.
> (1) Except as otherwise provided in this section and section 1211c, the board of a school district shall levy not more than 18 mills for school operating purposes or the number of mills levied in 1993 for school operating purposes, whichever is less. A principal residence, qualified agricultural property, qualified forest property, supportive housing property, property occupied by a public school academy, and industrial personal property are exempt from the mills levied under this subsection except for the number of mills by which that exemption is reduced under this subsection.
Pinpoint: sec. 1211(1)

**Fact:** Hold harmless mills on exempt classes, for districts above $6,500 in 1994-95.
> Except as otherwise provided in subsection (9), the board of a school district that had a foundation allowance for the 1994-95 state fiscal year greater than $6,500.00 may reduce the number of mills from which a principal residence, qualified agricultural property, qualified forest property, supportive housing property, property occupied by a public school academy, and industrial personal property are exempted under this subsection by up to the number of mills, as certified under section 1211a, required to be levied on a principal residence, qualified agricultural property, qualified forest property, supportive housing property, property occupied by a public school academy, and industrial personal property for the school district's combined state and local revenue per membership pupil for the school fiscal year ending in 1995 to be equal to the school district's foundation allowance for the state fiscal year ending in 1995
Pinpoint: sec. 1211(1)

**Fact:** Additional uniform mills on all property if the exempt-class mills are not enough.
> (2) Subject to subsection (3), if the department of treasury determines that the maximum number of mills allowed to be levied under subsection (1) on all classes of property was not sufficient for a school district's combined state and local revenue per membership pupil for the school fiscal year ending in 1995 to be equal to the school district's foundation allowance for that school fiscal year, the board of the school district may levy in 1994 or a succeeding year additional mills uniformly on all property up to the number of mills required for the school district's combined state and local revenue per membership pupil for the school fiscal year ending in 1995 to be equal to the school district's foundation allowance for the state fiscal year ending in 1995.
Pinpoint: sec. 1211(2)

**Fact:** Annual ceiling: certified 1994 mills, or fewer if revenue growth would exceed the lesser of the target increase or inflation.
> (3) After 1994, the number of mills a school district may levy under this section on any class of property must not exceed the lesser of the number of mills the school district was certified by the department of treasury under section 1211a to levy on that class of property under this section in 1994 or the number of mills required to be levied on that class of property under this section to ensure that the increase from the immediately preceding state fiscal year in the school district's combined state and local revenue per membership pupil, calculated as if the school district had levied the maximum number of mills the school district was allowed to levy under this section regardless of the number of mills the school district actually levied, does not exceed the lesser of the dollar amount of the increase in the target foundation allowance under section 20 of the state school aid act of 1979, MCL 388.1620, from the immediately preceding state fiscal year or the percentage increase in the general price level in the immediately preceding calendar year.
Pinpoint: sec. 1211(3)

**Fact:** Reduction order.
> If the number of mills a school district is allowed to levy under this section in a year after 1994 is less than the number of mills the school district was allowed to levy under this section in the immediately preceding year, any reduction required by this subsection in the school district's millage rate must be calculated by first reducing the number of mills the school district is allowed to levy under subsection (2) and then increasing the number of mills from which a principal residence, qualified agricultural property, qualified forest property, supportive housing property, property occupied by a public school academy, and industrial personal property are exempted under subsection (1).
Pinpoint: sec. 1211(3)

**Fact:** Commercial personal property exempt from 12 mills.
> (4) Commercial personal property is exempt from 12 of the mills levied under this section.
Pinpoint: sec. 1211(4)

**Fact:** Voter approval required.
> (5) Except as otherwise provided under this subsection, millage levied under this section must be approved by the school electors.
Pinpoint: sec. 1211(5)

**Fact:** Some districts below target in 2009-10 lost the hold harmless option.
> (9) Beginning with taxes levied for 2011, if a school district had a foundation allowance for the 1994-95 state fiscal year greater than $6,500.00 and if the school district's foundation allowance for the 2009-2010 state fiscal year was less than the basic foundation allowance prescribed for the 2009-2010 state fiscal year under section 20 of the state school aid act of 1979, MCL 388.1620, the school district may not reduce the number of mills from which certain classes of property are exempted from the levy of millage under subsection (1) and may not levy that number of mills on those classes of property as would otherwise be allowed under subsection (1).
Pinpoint: sec. 1211(9)

### A28. MCL 380.1211c: sec. 1211c (old enhancement mills)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1211c
- Accessed: 2026-12-26
- File: source-text/a-mcl-380-1211c.txt

**Fact:** District enhancement mills were limited to 1994 through 1996 (historical).
> For 1994 through 1996, a school district may levy, in addition to the millage authorized under section 1211, not more than 3 additional mills for enhancing operating revenue if approved by the school electors at an election held after 1993.
Pinpoint: sec. 1211c

### A29. MCL 211.7cc: General Property Tax Act sec. 7cc (principal residence exemption)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-7cc
- Accessed: 2026-12-26
- File: source-text/a-mcl-211-7cc.txt

**Fact:** Principal residence exemption from school operating tax.
> (1) A principal residence is exempt from the tax levied by a local school district for school operating purposes to the extent provided under section 1211 of the revised school code, 1976 PA 451, MCL 380.1211, if an owner of that principal residence claims an exemption as provided in this section.
Pinpoint: sec. 7cc(1)

### A30. MCL 211.27a: sec. 27a (taxable value)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-27a
- Accessed: 2026-12-26
- File: source-text/a-mcl-211-27a.txt

**Fact:** Taxable value cap: lesser of 1.05 or inflation, or state equalized value.
> (2) Except as otherwise provided in subsection (3), for taxes levied in 1995 and for each year after 1995, the taxable value of each parcel of property is the lesser of the following: (a) The property's taxable value in the immediately preceding year minus any losses, multiplied by the lesser of 1.05 or the inflation rate, plus all additions. For taxes levied in 1995, the property's taxable value in the immediately preceding year is the property's state equalized valuation in 1994. (b) The property's current state equalized valuation.
Pinpoint: sec. 27a(2)

**Fact:** Uncapping on transfer.
> (3) Upon a transfer of ownership of property after 1994, the property's taxable value for the calendar year following the year of the transfer is the property's state equalized valuation for the calendar year following the transfer.
Pinpoint: sec. 27a(3)

### A31. MCL 211.34d: sec. 34d (Headlee rollback)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-34d
- Accessed: 2026-12-26
- File: source-text/a-mcl-211-34d.txt

**Fact:** Millage reduction fraction, post-1994 form; never above 1.
> For ad valorem property taxes that are levied after December 31, 1994, the numerator of the fraction is the product of the difference between the total taxable value for the immediately preceding year minus losses multiplied by the inflation rate and the denominator of the fraction is the total taxable value for the current year minus additions. For each year after 1993, a millage reduction fraction must not exceed 1.
Pinpoint: sec. 34d(7)

**Fact:** Compounded fraction applies to the maximum authorized rate.
> (8) The compounded millage reduction fraction must be calculated by multiplying the local unit's previous year's compounded millage reduction fraction by the current year's millage reduction fraction. The compounded millage reduction fraction for the year must be multiplied by the maximum millage rate authorized by law or charter for the unit of local government for the year, except as provided by subsection (9). A compounded millage reduction fraction must not exceed 1.
Pinpoint: sec. 34d(8)

**Fact:** Inflation rate definition.
> "Inflation rate" means the ratio of the general price level for the state fiscal year ending in the calendar year immediately preceding the current year divided by the general price level for the state fiscal year ending in the calendar year before the year immediately preceding the current year.
Pinpoint: sec. 34d(1)

### A32. Michigan Taxpayer's Guide, 2025 tax year
- Type: official legislature publication
- URL: https://www.legislature.mi.gov/publications/TaxpayerGuide.pdf
- Accessed: 2026-12-26
- File: source-text/a-taxguide.txt

**Fact:** Definition of a mill.
> A mill equals one one-thousandth of a dollar ($1 of tax for each $1,000 of taxable value).
Pinpoint: "Property Tax Rates"

### A33. SFA, The Basics of School Funding (December 2026)
- Type: agency document (SFA)
- URL: https://sfa.senate.michigan.gov/media/lcwh22hb/dck12_schoolfundingbasics.pdf (sfabasics.pdf)
- Accessed: 2026-12-26
- File: source-text/a-sfabasics.txt

**Fact:** SFA summary of the 18-mill levy.
> In general, local taxation for operations (not including debt/capital or sinking fund) is capped at 18 mills levied on the taxable value of non-homestead property, with no operational mills levied on homesteads (there is an exception for “hold-harmless” districts);
Pinpoint: p. 8

## 6. Special education

### A34. MCL 388.1651a: sec. 51a (special education allocation)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1651a
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1651a.txt

**Fact:** Total state allocation $2,264,337,500; federal shown as $100.
> (1) From the state school aid fund money in section 11, there is allocated an amount not to exceed $2,125,396,100.00 for 2025-2026 and there is allocated an amount not to exceed $2,264,337,500.00 for 2026-2027. From state sources and all available federal funding under sections 1411 to 1419 of part B of the individuals with disabilities education act, 20 USC 1411 to 1419, there is allocated an amount estimated at $500,000,000.00 for 2025-2026 and $100.00 for 2026-2027, plus any carryover federal funds from previous year appropriations.
Pinpoint: sec. 51a(1)

**Fact:** 28.6138% of approved costs and 70.4165% of transportation (ISD calculation), $495,200,000.
> (2) From the funds allocated under subsection (1), there is allocated the amount necessary, estimated at $457,800,000.00 for 2025-2026 and $495,200,000.00 for 2026-2027, for payments toward reimbursing districts and intermediate districts for 28.6138% of total approved costs of special education, excluding costs reimbursed under section 53a, and 70.4165% of total approved costs of special education transportation.
Pinpoint: sec. 51a(2)

**Fact:** Shortfalls paid and excess recovered the next year.
> (3) If the department determines that the amount allocated for a fiscal year to a district or intermediate district under subsection (2) is insufficient to fulfill the specified percentages in subsection (2), the department shall pay the shortfall to the district or intermediate district during the fiscal year beginning on the October 1 following the determination.
Pinpoint: sec. 51a(3)

**Fact:** Approved costs capped at 115% of direct costs for sec. 52 and 53a programs.
> (a) "Total approved costs of special education" are determined in a manner specified by the department and may include indirect costs, but must not exceed 115% of approved direct costs for section 52 and section 53a programs.
Pinpoint: sec. 51a(6)(a)

**Fact:** Rules-change reimbursement $3,200,000.
> (5) From the amount allocated in subsection (1), there is allocated an amount not to exceed $3,200,000.00 for 2025-2026 and 2026-2027 to reimburse 100% of the net increase in necessary costs incurred by a district or intermediate district in implementing the revisions in the administrative rules for special education that became effective on July 1, 1987.
Pinpoint: sec. 51a(5)

**Fact:** Foundation for certain non-52 pupils, $1,800,000.
> (10) From the funds allocated in subsection (1), there is allocated the amount necessary, estimated at $1,800,000.00 for 2025-2026 and estimated at $1,800,000.00 for 2026-2027, to pay the foundation allowances for pupils described in this subsection.
Pinpoint: sec. 51a(10)

**Fact:** ORDER of remaining money: 53a, then 51a(5), then 54, then 56.
> (11) If it is determined that funds allocated under subsection (2) or (10) or under section 51c will not be expended, funds up to the amount necessary and available may be used to supplement the allocations under subsection (2) or (10) or under section 51c to fully fund those allocations. After payments under subsections (2) and (10) and section 51c, the department shall expend the remaining funds from the allocation in subsection (1) in the following order: (a) One hundred percent of the reimbursement required under section 53a. (b) One hundred percent of the reimbursement required under subsection (5). (c) One hundred percent of the payment required under section 54. (d) One hundred percent of the payments under section 56.
Pinpoint: sec. 51a(11)

**Fact:** 51a(2) and (10) are ISD-only allocations; calculations only for districts.
> (12) The allocations under subsections (2) and (10) are allocations to intermediate districts only and are not allocations to districts, but instead are calculations used only to determine the state payments under section 22b.
Pinpoint: sec. 51a(12)

### A35. MCL 388.1651c: sec. 51c (Durant reimbursement to districts)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1651c
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1651c.txt

**Fact:** 28.6138% / 70.4165% for districts, estimated $1,141,700,000.
> As required by the court in the consolidated cases known as Durant v State of Michigan, 456 Mich 175 (1997), from the allocation under section 51a(1), there is allocated for 2025-2026 and for 2026-2027 the amount necessary, estimated at $1,056,400,000.00 for 2025-2026 and $1,141,700,000.00 for 2026-2027, for payments to reimburse districts for 28.6138% of total approved costs of special education excluding costs reimbursed under section 53a, and 70.4165% of total approved costs of special education transportation.
Pinpoint: sec. 51c

### A36. MCL 388.1651e: sec. 51e (foundation for special education pupils)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1651e
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1651e.txt

**Fact:** 100% of foundation cost, estimated $533,200,000.
> (1) From the allocation under section 51a(1), there is allocated for the amount necessary, estimated at $519,800,000.00 for 2025-2026 and $533,200,000.00 for 2026-2027, for payments to districts and intermediate districts for 100% of foundation allowance costs associated with special education pupils.
Pinpoint: sec. 51e(1)

**Fact:** Calculation: FTE times 100% of the resident district allowance, capped at target (plus 20m).
> (2) The department shall calculate the amount allocated to a district under this section by multiplying the district's special education pupil membership, excluding pupils described in section 51a(11), times 100% of the foundation allowance under section 20 of the pupil's district of residence, plus 100% of the amount of the district's per-pupil allocation under section 20m, not to exceed 100% of the target foundation allowance for the current fiscal year, or, for a special education pupil in membership in a district that is a public school academy, times an amount equal to 100% of the amount per membership pupil calculated under section 20(6).
Pinpoint: sec. 51e(2)

Drafting note: 51e(2) excludes "pupils described in section 51a(11)", but the pupil list is in 51a(10); 51a(11) is the reallocation order. Flag, do not repeat as fact about which pupils.

### A37. MCL 388.1652: sec. 52 (ceiling)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1652
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1652.txt

**Fact:** General reimbursement ceiling of 75% of approved costs.
> Reimbursement for the necessary costs of special education programs and services shall be a portion determined by the amount allocated under section 51a(1), but not to exceed 75% of the total approved costs of operating special education programs and services approved by the department and included or applying for inclusion in the intermediate district plan adopted pursuant to article 3 of the revised school code, MCL 380.1701 to 380.1766, for special education pupils other than those programs funded under section 53a, and of the costs of summer programs and services and the costs of providing room and board for special education pupils, as approved by the department.
Pinpoint: sec. 52

Section 52 has not been amended since 1997 and states no 2026-27 amount.

### A38. MCL 388.1653a: sec. 53a (court- and agency-placed pupils)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1653a
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1653a.txt

**Fact:** 100% of approved cost minus foundation allowance.
> (1) For districts, reimbursement for pupils described in subsection (2) is 100% of the total approved costs of operating special education programs and services approved by the department and included in the intermediate district plan adopted under article 3 of the revised school code, MCL 380.1701 to 380.1761, minus the district's foundation allowance calculated under section 20 and minus the district's per-pupil allocation under section 20m.
Pinpoint: sec. 53a(1)

**Fact:** Cap $10,500,000.
> (5) The department shall not allocate more than $10,500,000.00 of the allocation for 2026-2027 in section 51a(1) under this section.
Pinpoint: sec. 53a(5)

### A39. MCL 388.1654: sec. 54 (Michigan Schools for the Deaf and Blind)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1654
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1654.txt

**Fact:** Per-pupil to ISDs (cap $1,688,000) and $2,841,400 to the Schools.
> (1) Each intermediate district receives an amount per pupil for each pupil in attendance at the Michigan Schools for the Deaf and Blind. The amount is proportionate to the total instructional cost at each school. The department shall not allocate more than $1,688,000.00 of the allocation for 2026-2027 in section 51a(1) under this subsection. (2) From the state school aid fund money allocated in section 51a(1), there is allocated an amount not to exceed $2,841,400.00 for 2026-2027 for the Michigan Schools for the Deaf and Blind. Notwithstanding section 17b, the department shall make payments under this subsection on a schedule determined by the department.
Pinpoint: sec. 54(1)-(2)

### A40. MCL 388.1656: sec. 56 (ISD millage equalization)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1656
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1656.txt

**Fact:** Equalization reimbursement $40,008,100.
> (2) From the allocation under section 51a(1), there is allocated an amount not to exceed $40,008,100.00 for 2025-2026 and $40,008,100.00 for 2026-2027 to reimburse intermediate districts levying millages for special education under part 30 of the revised school code, MCL 380.1711 to 380.1741. The purpose, use, and expenditure of the reimbursement are limited as if the funds were generated by these millages
Pinpoint: sec. 56(2)

**Fact:** 2026-27 guarantee base $294,000 taxable value per pupil times the 2025-26 millage.
> reimbursement for those millages levied in 2025-2026 is made in 2026-2027 at an amount per 2025-2026 membership pupil computed by subtracting from $294,000.00 the 2025-2026 taxable value behind each membership pupil and multiplying the resulting difference by the 2025-2026 millage levied, and then subtracting
Pinpoint: sec. 56(4)

**Fact:** Single ISD cap 62.9% and floor 75% of prior year.
> (5) The department shall ensure that the amount paid to a single intermediate district under subsection (2) does not exceed 62.9% of the total amount allocated under subsection (2). (6) The department shall ensure that the amount paid to a single intermediate district under subsection (2) is not less than 75% of the amount allocated to the intermediate district under subsection (2) for the immediately preceding fiscal year.
Pinpoint: sec. 56(5)-(6)

**Fact:** Second payment $34,200,000 to low-revenue ISDs.
> (7) From the allocation under section 51a(1), there is allocated an amount not to exceed $34,200,000.00 for 2025-2026 and 2026-2027 to provide payments to intermediate districts levying millages for special education under part 30 of the revised school code, MCL 380.1711 to 380.1741.
Pinpoint: sec. 56(7)

**Fact:** Thresholds $251 and $296 per pupil.
> (a) For 2025-2026 and 2026-2027, except as otherwise provided in this subsection, for an intermediate district with a 3-year average special education millage revenue per pupil in the immediately preceding fiscal year that is less than $251.00 and that is levying at least 46.2% but less than 60.0% of its maximum millage rate allowed under section 1724a of the revised school code, MCL 380.1724a, an amount computed by subtracting from $251.00 the 3-year average special education millage revenue per pupil in the immediately preceding fiscal year and, only if the millage levied by the intermediate district is less than 1, multiplying that amount by the number of mills levied divided by 1, and then multiplying that amount by the 3-year average membership in the immediately preceding fiscal year, and then subtracting from that amount the amount allocated under subsection (2) for the current fiscal year. If the calculation under this subdivision results in an amount below zero, there is no payment under this subdivision.
Pinpoint: sec. 56(7)(a)-(b)

**Fact:** Second threshold.
> (b) For 2025-2026 and 2026-2027, except as otherwise provided in this subsection, for an intermediate district with a 3-year average special education millage revenue per pupil in the immediately preceding fiscal year that is less than $296.00
Pinpoint: sec. 56(7)(b)

### A41. MCL 380.1724a: Revised School Code sec. 1724a (ISD special education millage cap)
- Type: statute (Michigan Legislature, compiled text complete through PA 114 of 2026)
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1724a
- Accessed: 2026-12-26
- File: source-text/a-mcl-380-1724a.txt

**Fact:** ISD special education millage cap: 1.75 times the 1993 authorized mills.
> (1) Beginning in 1995, and subject to section 625b, the board of an intermediate school district may levy ad valorem property taxes for special education purposes under sections 1722 to 1729 at a rate not to exceed 1.75 times the number of mills of those taxes authorized in the intermediate school district in 1993.
Pinpoint: sec. 1724a(1)

### A42. PA 25 of 2026, sec. 51i (intent: weighted special education)
- Type: public act (section text; MCL number 388.1651i not fetched)
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2026-0025.txt

**Fact:** EXACT intent: begin "in the fiscal year ending September 30, 2028" (2027-28). Not in effect.
> Sec. 51i. (1) It is the intent of the legislature that, beginning in the fiscal year ending September 30, 2028, a weighted special education funding formula begins to be implemented to recognize the higher costs associated with certain student needs.
Pinpoint: sec. 51i(1)

**Fact:** Target weights.
> (a) Speech and language impairment, 1.1. (b) Specific learning disability, 1.1. (c) Other health impairment multiplied, 1.8. (d) Physical impairment multiplied, 3.1. (e) Severe multiple impairments, 3.1. (f) Cognitive impairment, 3.1. (g) Deaf or hard of hearing multiplied, 3.1. (h) Deaf-blindness, 3.1. (i) Emotional impairment multiplied, 3.8. (j) Visual impairment, 3.8. (k) Early childhood developmental delays, 3.8. (l) Autism spectrum disorder, 3.8. (m) Traumatic brain injury, 3.8.
Pinpoint: sec. 51i(2)

**Fact:** Intent to net federal revenue and local capacity.
> (3) It is the intent of the legislature that payments to districts and intermediate districts under the formula described in this section be adjusted to take into account available federal revenue and local revenue generating capacity of recipient districts and intermediate districts.
Pinpoint: sec. 51i(3)

### A43. PA 25, sec. 51d and 51g
- Type: public act
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2026-0025.txt

**Fact:** 51d federal grants: $300 placeholder.
> Sec. 51d. (1) From the federal funds appropriated in section 11, there is allocated for 2026-2027 all available federal funding, estimated at $300.00, for special education programs and services that are funded by federal grants.
Pinpoint: sec. 51d(1)

**Fact:** 51g: $3,000,000 GF for special education curricular content.
> $3,000,000.00 is allocated for 2026-2027 to an association for administrators of special education services
Pinpoint: sec. 51g

### A44. HFA, Fiscal Snapshot: Special Education Funding (11/18/2026)
- Type: agency document (HFA)
- URL: https://www.house.mi.gov/hfa/PDF/FiscalSnapshot/SchAid_Special_Education_Nov2026.pdf
- Accessed: 2026-12-26
- File: source-text/a-SchAid_Special_Education_Nov2026.txt

**Fact:** State $2.3 billion; federal placeholders, actual about $500.0 million; local ISD millage about $1.6 billion; just over 52,000 pupils.
> The state’s FY 2026-27 School Aid budget includes $2.3 billion in state funding for special education. Estimated federal appropriations were reduced to $100 placeholders in FY 2026-27, but actual spending is expected to remain around $500.0 million. It is estimated that local special education millages at the intermediate school district (ISD) level will generate an additional $1.6 billion for FY 2026-27 outside of the state appropriations process. Special education pupils total just over 52,000 in FY 2026-27, a leveling off since the COVID-19 pandemic.
Pinpoint: p. 1

**Fact:** Uncompensated cost FY2024-25 $679.4 million.
> In FY2024-25, the most recent year for which data is available, uncompensated special education costs equaled $679.4 million statewide.
Pinpoint: p. 1

**Fact:** Durant history: foundation now 100% separate under 51e.
> Durant Funding Formula Revision. Prior to FY 2022-23, the foundation allowance received for a special education pupil was used toward fulfilling the Durant-required percentages. In an effort to increase compensation for special education costs, the funding formula was revised beginning in FY 2022-23 so that 75% (rather than 0%) of a special education pupil’s foundation allowance would be paid separately from the Durant percentages. In FY 2023-24, the transition to fully fund foundation allowances separately from the Durant percentages was completed and 100% of special education foundation allowances are now paid under Sec. 51e.
Pinpoint: p. 2

**Fact:** Two-pupil illustration (HFA, hypothetical pupils).
> Pupil A: $5,000 Durant Cost Requirement Before Revision After Revision Foundation Allowance $10,300 $10,300 Amount of Durant Costs Paid under Foundation $5,000 $0 Additional Durant Payment $0 $5,000 Total District Payment $10,300 $15,300 Pupil B: $12,000 Durant Cost Requirement Before Revision After Revision Foundation Allowance $10,300 $10,300 Amount of Durant Costs Paid under Foundation $10,300 $0 Additional Durant Payment $1,700 $12,000 Total District Payment $12,000 $22,300
Pinpoint: p. 2

## 7. Other categoricals (all from PA 25 as enacted)

Excluded here: secs. 20, 22a, 22b, 51-56 (above). "One-time" = the act says "for 2026-2027 only" or HFA calls it one-time; "not stated" = neither was seen. Amounts are allocation caps or estimates, not expenditures. Sec. 22c does not exist in the current act (the compiled-law page returns no section text). Sec. 61d is repealed. Sec. 31c (small classes, $65,000,000) is 2025-26 only; sec. 12d is 2023-24 only; sec. 32e is a reserve fund with no 2026-27 deposit seen; sec. 28 is a recap list, not a separate appropriation.

| Sec. | Purpose | 2026-27 amount in act | One-time or ongoing |
|---|---|---|---|
| 11j | School loan bond redemption fund | $23,000,000 | not stated; not prorated |
| 11m | Cash-flow borrowing costs | $10,000,000 | not stated |
| 12e | Infrastructure grants (estimated; includes $8,800,000 demolition) | $50,000,000 | one-time |
| 21b | Dual enrollment (new) | $40,000,000 | one-time (HFA) |
| 22d | Rural and isolated districts | $14,184,400 | not stated |
| 22l | Pupil transportation | $125,000,000 | one-time |
| 26a | Renaissance zone reimbursement | $14,000,000 | not stated |
| 26c | Promise zone fund | $48,300,000 | not stated |
| 26d | Brownfield reimbursement to ISDs | $21,800,000 | not stated |
| 27a | Future Educator Fellowship (10,000,000 + 10,000,000 + 5,000,000 GF one-time) | $10,000,000 | mixed |
| 27b | Grow Your Own | $25,000,000 | one-time |
| 27c | Student teacher stipends (30,000,000 SAF + 20,000,000 + 7,000,000 fellowship funds = 57,000,000) | $30,000,000 | HFA: fellowship-fund parts one-time |
| 27l | Educator compensation, equal amount per pupil | $150,000,000 | one-time |
| 30d | Universal school breakfast and lunch (plus 2,000,000 GF = 202,000,000) | $200,000,000 | ongoing (HFA) |
| 31a | Health centers 33,000,000; screenings 10,150,000 + 1,500,000 (total 44,650,000) | $33,000,000 | not stated |
| 31d | State lunch mandate (federal 418,267,600 separately) | $29,553,400 | not stated |
| 31f | School breakfast | $16,900,000 | not stated |
| 31n | School mental health (plus 1,300,000 GF = 107,845,000) | $106,545,000 | not stated |
| 31aa | Per-pupil school safety and mental health (plus 10,000,000 GF = 310,000,000) | $300,000,000 | one-time |
| 32d | Great Start Readiness (plus 18,000,000 reserve fund) | $712,356,100 | reserve part one-time (HFA) |
| 32n | Out-of-school time (plus 85,000,000 reserve fund = 135,000,000) | $50,000,000 | one-time in the act |
| 32p | Early learning partnerships (new) | $30,000,000 | not stated |
| 32v | Early childhood workforce (plus 8,300,000 = 30,000,000) | $21,700,000 | one-time |
| 35a | Literacy coaches and LETRS (77,500,000 SAF + 50,000,000 fellowship fund) | $77,500,000 | LETRS part one-time (HFA) |
| 35m | Literacy materials | $50,000,000 | one-time |
| 35p | High-impact tutoring (new) | $50,000,000 | one-time |
| 54d | Early On (birth to 3) to ISDs | $26,081,900 | not stated |
| 61a | Career and technical education added cost | $45,985,000 | not stated |
| 67f | FAFSA completion | $10,000,000 | one-time |
| 81 | ISD general operations | $85,236,600 | not stated |
| 94a | Center for Educational Performance and Information | $19,548,500 | not stated |
| 97n | Community violence intervention | $10,000,000 | one-time |
| 99s | MiSTEM (under $10,000,000; asked for) | $8,000,000 | not stated |
| 104 | State assessments | $44,500,000 | not stated |
| 104h | Benchmark assessments | $11,500,000 | not stated |
| 107 | Adult education | $42,525,000 | not stated |
| 147a | Retirement: normal cost offset (plus 100,000 GF) | $351,100,000 | not stated |
| 147c | Retirement: state share of unfunded liability (plus GF; HFA total 1,454,700,000) | $1,454,400,000 | not stated; not prorated |
| 147e | Retirement: 2017 PA 92 added costs | $88,800,000 | not stated |
| 152a | Adair data collection reimbursement | $41,000,500 | not stated |
| 11x(10) | Deposit to school consolidation and infrastructure fund (a fund transfer) | $50,000,000 | 2026-27 |
| 22s(6) | Deposit from fellowship fund to general pupil support reserve (transfer; FY2026-27 only) | $12,000,000 | one-time |
| 62 | ISD career-tech millage equalization (under $10,000,000): HFA lists $9,190,000; see Conflicts | not stated for 2026-27 | n/a |

### A45. PA 25 of 2026, allocation sentences behind the table
- Type: public act
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2026-0025.txt

**Fact:** Sec. 11j: $23,000,000.
> From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $23,000,000.00

**Fact:** Sec. 11m: $10,000,000.
> From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $10,000,000.00

**Fact:** Sec. 12e: $50,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount estimated at $50,000,000.00

**Fact:** Sec. 21b: $40,000,000.
> (4) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $40,000,000.00

**Fact:** Sec. 22d: $14,184,400.
> (1) From the state school aid fund money appropriated under section 11, an amount not to exceed $14,184,400.00

**Fact:** Sec. 22l: $125,000,000.
> (1) From the school transportation fund money appropriated under section 11, there is allocated for 2026-2027 only an amount not to exceed $125,000,000.00

**Fact:** Sec. 26a: $14,000,000.
> From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $14,000,000.00

**Fact:** Sec. 26c: $48,300,000.
> (1) From the state school aid fund money appropriated under section 11, there is allocated an amount not to exceed $48,300,000.00

**Fact:** Sec. 26d: $21,800,000.
> (1) From the state school aid fund money appropriated under section 11, there is allocated an amount not to exceed $19,000,000.00 for 2025-2026 and an amount not to exceed $21,800,000.00

**Fact:** Sec. 27a: $10,000,000.
> (1) From the educator fellowship public provider fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $10,000,000.00

**Fact:** Sec. 27b: $25,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2025-2026 only an amount not to exceed $70,000,000.00 to districts, intermediate districts, and consortia of intermediate districts for grow your own programs and educator development programs as described in this section and subject to subsection (5), and there is allocated for 2026-2027 only an amount not to exceed $25,000,000.00

**Fact:** Sec. 27c: $30,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated $30,000,000.00

**Fact:** Sec. 27l: $150,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated $150,000,000.00

**Fact:** Sec. 30d: $200,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $200,000,000.00

**Fact:** Sec. 31a: $33,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $33,000,000.00

**Fact:** Sec. 31d: $29,553,400.
> (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $29,553,400.00

**Fact:** Sec. 31f: $16,900,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $16,900,000.00

**Fact:** Sec. 31n: $106,545,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 for the purposes of this section an amount not to exceed $106,545,000.00

**Fact:** Sec. 31aa: $300,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated $300,000,000.00

**Fact:** Sec. 32d: $712,356,100.
> (1) From the state school aid fund money appropriated in section 11, there is allocated to eligible intermediate districts and consortia of intermediate districts for great start readiness programs and other purposes described in this section an amount not to exceed $712,356,100.00

**Fact:** Sec. 32n: $50,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $50,000,000.00

**Fact:** Sec. 32p: $30,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $30,000,000.00

**Fact:** Sec. 32v: $21,700,000.
> (1) From the state school aid fund money appropriated under section 11, there is allocated for 2026-2027 only an amount not to exceed $21,700,000.00

**Fact:** Sec. 35a: $77,500,000.
> (1) From the appropriations in section 11, there is allocated for 2026-2027 an amount not to exceed $77,500,000.00

**Fact:** Sec. 35m: $50,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $50,000,000.00

**Fact:** Sec. 35p: $50,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $50,000,000.00

**Fact:** Sec. 54d: $26,081,900.
> (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $26,081,900.00

**Fact:** Sec. 61a: $45,985,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $45,985,000.00

**Fact:** Sec. 67f: $10,000,000.
> (1) From the state school aid pupil support reserve fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $10,000,000.00

**Fact:** Sec. 81: $85,236,600.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 to intermediate districts the sum necessary, but not to exceed $85,236,600.00

**Fact:** Sec. 94a: $19,548,500.
> (5) From the general fund money appropriated in section 11, there is allocated an amount not to exceed $19,548,500.00

**Fact:** Sec. 97n: $10,000,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only $10,000,000.00

**Fact:** Sec. 99s: $8,000,000.
> (1) From state school aid fund money appropriated under section 11, there is allocated for 2026-2027 an amount not to exceed $8,000,000.00

**Fact:** Sec. 104: $44,500,000.
> (1) To receive state aid under this article, a district shall comply with sections 1249, 1278a, 1278b, 1279g, and 1280b of the revised school code, MCL 380.1249, 380.1278a, 380.1278b, 380.1279g, and 380.1280b, and 1970 PA 38, MCL 388.1081 to 388.1086. Subject to subsection (2), from the state school aid fund money appropriated in section 11, there is allocated for 2025-2026 $40,000,000.00, and there is allocated for 2026-2027 $44,500,000.00

**Fact:** Sec. 104h: $11,500,000.
> (1) From the state school aid fund money appropriated under section 11, there is allocated for 2026-2027 an amount not to exceed $11,500,000.00

**Fact:** Sec. 107: $42,525,000.
> (1) From the state school aid fund appropriation in section 11, there is allocated an amount not to exceed $42,525,000.00

**Fact:** Sec. 147a: $351,100,000.
> From the state school aid fund money appropriated under section 11, there is allocated an amount not to exceed $379,900,000.00 for 2025-2026 and an amount not to exceed $351,100,000.00

**Fact:** Sec. 147c: $1,454,400,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2025-2026 an amount not to exceed $1,536,500,000.00 and there is allocated for 2026-2027 an amount not to exceed $1,454,400,000.00

**Fact:** Sec. 147e: $88,800,000.
> (1) From the state school aid fund money appropriated in section 11, there is allocated for 2025-2026 an amount not to exceed $71,000,000.00 and there is allocated for 2026-2027 an amount not to exceed $88,800,000.00

**Fact:** Sec. 152a: $41,000,500.
> (1) As required by the court in the consolidated cases known as Adair v State of Michigan, 486 Mich 468 (2010), from the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $41,000,500.00

### A46. PA 25, sec. 28 (recap of weighted and additional payments)
- Type: public act
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2026-0025.txt

**Fact:** Recap prints $1,627,655,100 for the weighted payment, $10,000 less than sec. 22b(4).
> (a) Section 22b, weighted foundation payment, $1,627,655,100.00.
Pinpoint: sec. 28(1)(a)

### A47. PA 25, sec. 11 (totals by fund) and federal funds
- Type: public act
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2026-0025.txt

**Fact:** 2026-27 appropriation by fund.
> For the fiscal year ending September 30, 2027, there is appropriated for the public schools of this state and certain other state purposes relating to education the sum of $18,856,252,300.00 from the state school aid fund, the sum of $57,984,900.00 from the general fund, an amount not to exceed $125,000,000.00 from the school transportation fund created under section 22k, an amount not to exceed $130,000,000.00 from the enrollment stabilization fund created under section 29, an amount not to exceed $26,300,000.00 from the great start readiness program reserve fund created under section 32e, an amount not to exceed $80,000,000.00 from the educator fellowship public provider fund created under section 27d, an amount not to exceed $7,000,000.00 from the educator fellowship private provider fund created under section 27e, an amount not to exceed $107,037,400.00 from the state school aid pupil support reserve fund created under section 22r, and an amount not to exceed $600,000.00 from the general pupil support reserve fund created under section 22s.
Pinpoint: sec. 11(1)

**Fact:** All available federal funds are appropriated (FEDERAL TRAP).
> In addition, all available federal funds are appropriated as allocated in this article for the fiscal years ending September 30, 2026 and September 30, 2027.
Pinpoint: sec. 11(1)

**Fact:** Total state spending on school aid 2026-27 estimated $19,390,174,600; to local units $17,908,356,700.
> from state sources for fiscal year 2026-2027 is estimated at $19,390,174,600.00 and state appropriations for school aid to be paid to local units of government for fiscal year 2026-2027 are estimated at $17,908,356,700.00.
Pinpoint: enacting sec. 1(1)

### A48. PA 25, sec. 39a (federal placeholders)
- Type: public act
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2026-0025.txt

**Fact:** Federal grant authorizations reduced to placeholders while "all available federal funding" is allocated.
> Sec. 39a. (1) From the federal funds appropriated in section 11, there is allocated for 2026-2027 to districts, intermediate districts, and other eligible entities all available federal funding, estimated at $1,100.00 for the federal programs under the no child left behind
Pinpoint: sec. 39a(1)

### A49. HFA enacted summary: totals, federal drop and section 16
- Type: agency document (HFA)
- URL: https://www.house.mi.gov/hfa/PDF/Summaries/26h5630_SchAid_Enacted.pdf
- Accessed: 2026-12-26
- File: source-text/a-26h5630_SchAid_Enacted.txt

**Fact:** Summary shows Federal down 82.6% (2,407,708,500 to 418,269,900); gross $19,808,444,500.
> Federal 2,407,708,500 418,269,900 (1,989,438,600) (82.6) Local 0 0 0 -- Private 0 0 0 -- Restricted 18,807,972,100 19,332,189,700 524,217,600 2.8 GF/GP 73,151,100 57,984,900 (15,166,200) (20.7) Gross $21,288,831,700 $19,808,444,500 ($1,480,387,200) (7.0)
Pinpoint: p. 1 table

**Fact:** HFA: 39a authorizations now $100 each.
> 45. Federal Funds (Sec. 39a) Reduces grant authorizations to $100 each for a total of $1,600 Federal. Maintains boilerplate that allows the appropriation of “all available federal funding.
Pinpoint: p. 7, item 45

**Fact:** HFA: school lunch federal estimate reduced.
> 31. School Lunch Program (Sec. 31d) Reduces federal estimated appropriation by $505.1 million for a total of $447.8 Gross ($0 GF/GP). Maintains boilerplate that allows the appropriation of “all available federal funding.
Pinpoint: p. 6, item 31

**Fact:** Vetoes/unenforceable: HFA flags sec. 16 as unenforceable per the signing letter. No item veto is mentioned in the HFA or SFA documents read.
> Sec. 16. Prohibition on MDE Employees Benefitting from State Contracts – NEW (UNENFORCEABLE) Prohibits MDE from entering into a state contract with an individual if an MDE employee would financially benefit from the contract.(Governor’s signing letter states this section is unenforceable.)
Pinpoint: p. 12

## 8. District figures

All 2026-27. Clarkston 63190, Baldwin 43040, Covert 80040, Birmingham 63010, Detroit Public Schools Community District (DPSCD) 82015. Codes are MDE district codes as printed by HFA/SFA.

### A50. HFA, FY 2026-27 School District Foundation Allowances (9/16/2026)
- Type: agency document (HFA)
- URL: https://www.house.mi.gov/hfa/PDF/SchoolAid/SchAid_Data_Foundation_Allowances_fy26-27.pdf
- Accessed: 2026-12-26
- File: source-text/a-allow.txt

**Fact:** Foundation allowance row.
> 63190 OAKLAND Clarkston Community School District 10,300
Pinpoint: list

**Fact:** Foundation allowance row.
> 43040 LAKE Baldwin Community Schools* 10,300
Pinpoint: list

**Fact:** Foundation allowance row.
> 80040 VAN BUREN Covert Public Schools* 11,465
Pinpoint: list

**Fact:** Foundation allowance row.
> 63010 OAKLAND Birmingham Public Schools 14,055
Pinpoint: list

**Fact:** Foundation allowance row.
> 82015 WAYNE Detroit Public Schools Community District 10,300
Pinpoint: list

**Fact:** Asterisk = out of formula.
> * Out of Formula district (where local revenue per pupil exceeds the foundation allowance).
Pinpoint: footnote

### A51. HFA, FY 2025-26 School District Foundation Allowances
- Type: agency document (HFA); prior year
- URL: https://www.house.mi.gov/hfa/PDF/SchoolAid/SchAid_Data_Foundation_Allowances_fy25-26.pdf
- Accessed: 2026-12-26
- File: source-text/a-SchAid_Data_Foundation_Allowances_fy25-26.txt

**Fact:** 2025-26 allowance.
> 43040 LAKE Baldwin Community Schools 10,050
Pinpoint: list

**Fact:** 2025-26 allowance.
> 63010 OAKLAND Birmingham Public Schools 13,805
Pinpoint: list

**Fact:** 2025-26 allowance.
> 63190 OAKLAND Clarkston Community School District 10,050
Pinpoint: list

**Fact:** 2025-26 allowance.
> 80040 VAN BUREN Covert Public Schools 11,215
Pinpoint: list

**Fact:** 2025-26 allowance.
> 82015 WAYNE Detroit Public Schools Community District 10,050
Pinpoint: list

### A52. SFA, FY 2026-27 Estimated District Impacts of Major Components of PA 25 (updated 7/22/2026)
- Type: agency document (SFA); enacted act
- URL: https://sfa.senate.michigan.gov/media/m43drsl4/dck12_districtimpact.pdf (saved as sfaimpact.pdf)
- Accessed: 2026-12-26
- File: source-text/a-sfaimpact.txt

**Fact:** Column headings. "Change" columns are estimates; 22b(4) and foundation change are not enrollment adjusted.
> FY 2026-27 Foundation Allowance Foundation Allowance Change* Sec 22b(4) Weighted Foundation Allowance* 3-Year Average Membership Sec. 27l Educator Compensation Sec. 32p(2) Early Learning Partnerships Sec. 35a(2) Literacy Coaches Sec. 107 Adult Education 10% Weighted Increase** Sec. 99s MiSTEM Sec. 81 ISD General Operations Total of Listed Changes
Pinpoint: p. 1 header

**Fact:** Clarkston row: allowance, foundation change, 22b(4), 3-year average, 27l, 32p(2), 35a(2), 107, combined 22d/54d/61a/61b, 99s, 81, total.
> 63190 Clarkston Community School District 10,300 $ 2,243,730 $ 428,168 $ - $ 973,047 $ - $ - $ - $ 23,657 $ - $ - $ 3,668,601
Pinpoint: district row

**Fact:** Baldwin row: allowance, foundation change, 22b(4), 3-year average, 27l, 32p(2), 35a(2), 107, combined 22d/54d/61a/61b, 99s, 81, total.
> 43040 Baldwin Community Schools 10,300 $ 108,618 $ 186,790 $ - $ 47,105 $ - $ - $ - $ 2,679 $ - $ - $ 345,191
Pinpoint: district row

**Fact:** Covert row: allowance, foundation change, 22b(4), 3-year average, 27l, 32p(2), 35a(2), 107, combined 22d/54d/61a/61b, 99s, 81, total.
> 80040 Covert Public Schools 11,341 $ 77,830 $ 119,500 $ 29,600 $ 33,753 $ - $ - $ - $ 1,534 $ - $ - $ 262,216
Pinpoint: district row

**Fact:** Birmingham row: allowance, foundation change, 22b(4), 3-year average, 27l, 32p(2), 35a(2), 107, combined 22d/54d/61a/61b, 99s, 81, total.
> 63010 Birmingham Public Schools 14,055 $ 1,815,863 $ 286,185 $ 394,055 $ 787,492 $ - $ - $ - $ 13,007 $ - $ - $ 3,296,601
Pinpoint: district row

**Fact:** Detroit row: allowance, foundation change, 22b(4), 3-year average, 27l, 32p(2), 35a(2), 107, combined 22d/54d/61a/61b, 99s, 81, total.
> 82015 Detroit Public Schools Community District 10,300 $ 12,306,515 $ 18,693,595 $ 2,469,391 $ 5,337,011 $ - $ - $ - $ 58,064 $ - $ - $ 38,864,576
Pinpoint: district row

**Fact:** Footnote: not adjusted for enrollment.
> * Not adjusted for changes in enrollment.
Pinpoint: footnote

### A53. HFA, Estimated FY 2026-27 District Impact: HB 5630 (H-1) CR-1 (7/3/2026), district rows
- Type: agency document (HFA); conference report stage
- URL: https://www.house.mi.gov/hfa/PDF/Summaries/SchAid_District_Impact_Conference_fy26-27.pdf
- Accessed: 2026-12-26
- File: source-text/a-hfa-conf-district-rows.txt

Column order (read on a rendered image of the page header, and checked by arithmetic: columns 3 to 13 sum to column 14 within $1 for all five rows): FY 2026-27 allowance; per-pupil increase; base foundation payment change; 3-year average additional payment; 22b(4) weighted payment (whole); 22d change; 27l; 29 elimination; 31a elimination; 31aa change; 41 elimination; 51e change; 61a change; total change. Detroit and Covert rows were also checked against a rendered image of the row. Plain PDFKit text of this file scrambles columns; this file was rebuilt by selecting each row by its position on the page (PDF pages 6, 9, 9, 12, 13).

**Fact:** Row 63190.
> 63190 OAKLAND Clarkston Community School District $10,300 $250 $2,212,843 $0 $2,601,071 $0 $997,258 ($40,272) ($2,047,293) ($1,348,012) ($120,266) $56,768 $24,130 $2,336,226
Pinpoint: district row

**Fact:** Row 43040.
> 43040 LAKE Baldwin Community Schools* $10,300 $250 $96,898 $0 $1,119,989 $2,827 $47,852 $0 ($933,324) $95,705 $0 $4,073 $0 $434,020
Pinpoint: district row

**Fact:** Row 80040.
> 80040 VAN BUREN Covert Public Schools* $11,465 $250 $82,095 $32,064 $764,201 $1,519 $34,599 ($40,660) ($505,430) $69,199 ($131,404) $1,493 $0 $307,676
Pinpoint: district row

**Fact:** Row 63010.
> 63010 OAKLAND Birmingham Public Schools $14,055 $250 $1,750,065 $387,824 $1,740,463 $0 $801,500 ($294,114) ($1,370,625) ($1,101,484) ($79,761) $62,128 $13,267 $1,909,262
Pinpoint: district row

**Fact:** Row 82015.
> 82015 WAYNE Detroit Public Schools Community District $10,300 $250 $11,273,750 $2,638,414 $115,092,644 $0 $5,352,911 $0 ($89,088,279) ($7,643,612) ($6,822,257) $799,773 $59,225 $31,662,568
Pinpoint: district row

Meaning: HFA's 22b(4) column is the whole payment; the old 31a and 41 amounts appear as separate negatives. SFA's 22b(4) column behaves like the net change. CALCULATION (HFA 22b4 - 31a - 41): Clarkston 433,512 (SFA 428,168); Baldwin 186,665 (SFA 186,790); Covert 127,367 (SFA 119,500); Birmingham 290,077 (SFA 286,185); Detroit 19,182,108 (SFA 18,693,595). Close but not equal; the SFA reading is an inference, its file does not define the column.

### HFA November snapshot district table (read by eye)

Source: SchAid_Foundation_Allowance_Nov2026.pdf p. 2, "FY 2026-27 State/Local Funding Mix Examples". The table is an image, so it is not quotable; these figures were READ BY EYE by the coordinating session (claims.md) and copied here unverified by text. Columns: foundation / local / state / hold harmless / hold harmless mills. All levy 18.0 non-homestead mills.

| District | Foundation | Local | State | Hold harmless | HH mills |
|---|---|---|---|---|---|
| Clarkston|10,300|1,321|8,979|0|0.0 |
| Baldwin|10,300|20,474|0|0|0.0 |
| Covert|11,390|29,602|0|0|0.0 |
| Birmingham|14,055|5,028|5,272|3,755|4.6 |
| (Fairview)|10,300|8,376|1,924|0|0.0 |
| (Big Bay De Noc)|10,300|12,626|0|0|0.0 |
| (Southfield)|13,102|8,131|2,169|2,802|7.3 |
| (Jefferson, Monroe)|13,311|3,787|6,513|0|0.0 |

Covert conflict: $11,341 (SFA, 7/22), $11,465 (HFA list, 9/16; also HFA conference file 7/3), $11,390 (HFA snapshot, 11/18, read by eye). CALCULATION: 2025-26 $11,215 + $250 = $11,465, which is the dollar-increase arm of sec. 20(3)(b); the other figures are +$126 and +$175, which would be the CPI arm with different factors. No source read explains the difference. SFA also differs from HFA for other above-target districts (Burt Township 12,096 v 12,198; New Buffalo 12,031 v 12,135; Saugatuck 10,194 v 10,351), while Birmingham agrees. The statutory CPI factor (May conference value) was not found in a document read.

Detroit has no row in the snapshot table. Opportunity index scores and pupil counts by weight: none found (see Not found).

## 9. Rebuild arithmetic (CALCULATIONS)

Inputs: statute (section 2), HFA 2025-26 list, HFA 2026-27 list, snapshot (read by eye).

| Step | Clarkston | Baldwin | Covert | Birmingham |
|---|---|---|---|---|
| 2025-26 allowance | 10,050 (= target) | 10,050 (= target) | 11,215 (above) | 13,805 (above) |
| Rule | 20(3)(a) | 20(3)(a) | 20(3)(b) | 20(3)(b) |
| 2026-27 allowance | 10,300 | 10,300 | 11,465 if the +250 arm applies (conflict) | 13,805+250 = 14,055 |
| Lesser of allowance or target | 10,300 | 10,300 | 10,300 | 10,300 |
| Local portion per pupil (snapshot) | 1,321 | 20,474 | 29,602 | 5,028 |
| State portion, 20(4) | 10,300-1,321 = 8,979 | negative, so 0 | negative, so 0 | 10,300-5,028 = 5,272 |
| Above target | 0 | 0 | keeps local excess | 14,055-10,300 = 3,755 (matches "hold harmless" column, 4.6 mills) |
| Implied nonexempt taxable value per pupil (local / 0.018) | 73,389 | 1,137,444 | 1,644,556 | 279,333 |

- Sec. 20(4) second sentence says (3)(b) and (c) districts subtract the 20m supplement from the target; no 20m figure for these districts was found.
- The implied taxable values ignore the commercial personal property and tax increment terms in 20(14)(e); they are illustrative only.
- Implied homestead-base value for Birmingham's 4.6 hold harmless mills: 3,755 / 0.0046 = 816,304 per pupil.
- The split of 8,979 or 5,272 between 22a and 22b cannot be rebuilt: the 1994-95 allowances and current taxable values needed by 22a(2) were not found.

Detroit, 22b(4): $115,092,644 / $10,300 = 11,174.04 weighted pupils (economically disadvantaged and English learners combined; estimate, HFA conference stage). The split between the two weights cannot be derived.

## 10. Shanker Institute profile

### A54. Shanker Institute / School Finance Indicators Database, Michigan profile (2022-23 data; 2026 edition)
- Type: secondary
- URL: https://www.schoolfinancedata.org/sites/default/files/data/profiles26_mi.pdf
- Accessed: 2026-12-26
- File: source-text/a-shanker-mi.txt

**Fact:** Profile header; uses 2022-23 data.
> 2022-23 SCHOOL YEAR MICHIGAN Summary: This 2022-23 profile of Michigan's public K-12 school finance system focuses on three core indicators: fiscal effort, statewide adequacy, and equal opportunity. On a weighted average of these three measures, with performance assessed relative to that of other states (see back), Michigan scores 61 out of 100
Pinpoint: p. 1

## Not found

- District opportunity index scores, 2026-27 weighted pupil membership, counts by weight, EL counts by WIDA band, or a district list of 22b(4) other than the HFA/SFA estimates. Checked the HFA SchoolAid, SchoolAidData and Snapshots pages, the SFA school aid page, and a web search. Needed: MDE's state aid status report or district calculation file and CEPI counts (www.michigan.gov and mischooldata.org are blocked; the owner would have to open them).
- 1994-95 foundation allowances, hold harmless mills certified, and current taxable value per pupil by district (needed to rebuild 22a).
- The CPI factor used for 20(3)(b) in 2026-27, and any explanation of Covert's three figures.
- A text (non-image) version of the snapshot's district table.
- The Governor's signing letter itself; any item veto text (only the HFA statement on sec. 16 was found).
- A statutory sentence explaining why the foundation is split between 22a and 22b beyond sec. 22a(1) and 22b(1)-(2).

## Conflicts

- Covert 2026-27 allowance: $11,341 SFA / $11,465 HFA list / $11,390 HFA snapshot. Unresolved.
- Sec. 62: act text (62(2)) allocates $9,190,000 only "for 2024-2025 and 2025-2026", while 62(4) describes reimbursement made in 2026-2027 and HFA's line item shows $9,190,000 for 2026-27. Do not state an enacted 2026-27 figure without a note.
- Weighted payment: sec. 22b(4) says up to $1,627,665,100; sec. 28(1)(a) says $1,627,655,100.
- Sec. 164m: HFA summary says it allows MDE to withhold the monthly 22b(4) payment; the compiled sec. 164m contains no withholding clause. (164m is inoperative anyway because SB 903 was enacted.)
- GSRP foundation: act sec. 39(2) and HFA say $11,736; SFA highlight sheet (hik12_web.pdf p. 2) says $11,290.
- 51e(2) cross-reference to "51a(11)" appears to mean 51a(10).
- Federal funds: HFA summary shows -82.6% while sec. 11(1) appropriates all available federal funds and HFA's snapshot expects about $500 million actual special education federal spending.
- HFA's description of the 3-year membership rule omits "2026-2027 only" from the rule sentence (it says the money is one-time). The statute controls.
- Brief lead "22c": no such current section.
- 20(4) v 22a(2)/22b(2): the first ends the Detroit exclusion by operative wording; the others still contain the operative sentences and add only intent.



---

# Michigan source packet, part B: revenue, side topics and reform legislation

Research date 2026-12-26. Quotes are copied from the saved text files in research/michigan/source-text/. "..." never appears inside a quote; separate blockquotes are separate passages.

## 1. State constitution

### B1. Const 1963, art VIII sec 2: free public schools

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: amended by initiated law, Nov. 3, 1970
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-VIII-2 (accessed 2026-12-26)
- File: b-const-VIII-2.txt

**Fact:** The duty to maintain free public schools, and the bar on public money for nonpublic schools. (Pinpoint: art VIII, sec 2)

> The legislature shall maintain and support a system of free public elementary and secondary schools as defined by law.

> No public monies or property shall be appropriated

### B2. Const 1963, art IX sec 3: property taxation

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: amended by S.J.R. S, approved Mar. 15, 1994
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-3 (accessed 2026-12-26)
- File: b-const-IX-3.txt

**Fact:** Taxable value growth is capped at inflation or 5 percent until transfer of ownership. (Pinpoint: art IX, sec 3)

> For taxes levied in 1995 and each year thereafter, the legislature shall provide that the taxable value of each parcel of property adjusted for additions and losses, shall not increase each year by more than the increase in the immediately preceding year in the general price level, as defined in section 33 of this article, or 5 percent, whichever is less until ownership of the parcel of property is transferred.

**Fact:** Raising the statutory school operating millage limits takes a three-fourths vote. (Pinpoint: art IX, sec 3)

> A law that increases the statutory limits in effect as of February 1, 1994 on the maximum amount of ad valorem property taxes that may be levied for school district operating purposes requires the approval of 3/4 of the members elected to and serving in the Senate and in the House of Representatives.

**Fact:** Amendment history. (Pinpoint: art IX, sec 3, History)

> History: Const. 1963, Art. IX, § 3, Eff. Jan. 1, 1964 ;-- Am. S.J.R. S, approved Mar. 15, 1994, Eff. Apr. 30, 1994

### B3. Const 1963, art IX sec 6: property tax rate limits

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: last amended by initiated law, Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-6 (accessed 2026-12-26)
- File: b-const-IX-6.txt

**Fact:** The 15 mill (up to 18, or 50 voted) limitation and its history. (Pinpoint: art IX, sec 6)

> Except as otherwise provided in this constitution, the total amount of general ad valorem taxes imposed upon real and tangible personal property for all purposes in any one year shall not exceed 15 mills on each dollar of the assessed valuation of property as finally equalized.

> History: Const. 1963, Art. IX, § 6, Eff. Jan. 1, 1964 ;-- Am. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B4. Const 1963, art IX sec 8: sales and use taxes

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: amended by S.J.R. S, 1994
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-8 (accessed 2026-12-26)
- File: b-const-IX-8.txt

**Fact:** The additional 2 percent sales and use tax goes to the School Aid Fund. (Pinpoint: art IX, sec 8)

> Beginning May 1, 1994, the sales tax shall be imposed on retailers at an additional rate of 2% of their gross taxable sales of tangible personal property not exempt by law and the use tax at an additional rate of 2%. The proceeds of the sales and use taxes imposed at the additional rate of 2% shall be deposited in the state school aid fund established in section 11 of this article.

> History: Const. 1963, Art. IX, § 8, Eff. Jan. 1, 1964 ;-- Am. Initiated Law, approved Nov. 5, 1974, Eff. Dec. 21, 1974 ;-- Am. S.J.R. S, approved Mar. 15, 1994, Eff. Apr. 30, 1994

### B5. Const 1963, art IX sec 11: State School Aid Fund

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: amended by S.J.R. S, 1994
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-11 (accessed 2026-12-26)
- File: b-const-IX-11.txt

**Fact:** Uses and dedicated revenue of the fund. "Higher education" and "school employees' retirement systems" are constitutional uses. (Pinpoint: art IX, sec 11)

> There shall be established a state school aid fund which shall be used exclusively for aid to school districts, higher education, and school employees' retirement systems, as provided by law. Sixty percent of all taxes imposed at a rate of 4% on retailers on taxable sales at retail of tangible personal property, 100% of the proceeds of the sales and use taxes imposed at the additional rate of 2% provided for in section 8 of this article, and other tax revenues provided by law, shall be dedicated to this fund.

**Fact:** Per pupil minimum guarantee from 1995-96, and its exception. (Pinpoint: art IX, sec 11)

> Beginning in the 1995-96 state fiscal year and each state fiscal year after 1995-96, the state shall guarantee that the total state and local per pupil revenue for school operating purposes for each local school district shall not be less than the 1994-95 total state and local per pupil revenue for school operating purposes for that local school district, as adjusted for consolidations, annexations, or other boundary changes. However, this guarantee does not apply in a year in which the local school district levies a millage rate for school district operating purposes less than it levied in 1994.

> History: Const. 1963, Art. IX, § 11, Eff. Jan. 1, 1964 ;-- Am. S.J.R. S, approved Mar. 15, 1994, Eff. Apr. 30, 1994

### B6. Const 1963, art IX sec 25: Headlee summary

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-25 (accessed 2026-12-26)
- File: b-const-IX-25.txt

**Fact:** Voter approval for tax increases above the limits. (Pinpoint: art IX, sec 25)

> Property taxes and other local taxes and state taxation and spending may not be increased above the limitations specified herein without direct voter approval.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B7. Const 1963, art IX sec 26: state revenue limit

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-26 (accessed 2026-12-26)
- File: b-const-IX-26.txt

**Fact:** State revenue limit. (Pinpoint: art IX, sec 26)

> There is hereby established a limit on the total amount of taxes which may be imposed by the legislature in any fiscal year on the taxpayers of this state.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B8. Const 1963, art IX sec 27: emergency exception

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-27 (accessed 2026-12-26)
- File: b-const-IX-27.txt

**Fact:** Emergency exception to the revenue limit. (Pinpoint: art IX, sec 27)

> The revenue limit of Section 26 of this Article may be exceeded only if all of the following conditions are met: (1) The governor requests the legislature to declare an emergency; (2) the request is specific as to the nature of the emergency, the dollar amount of the emergency, and the method by which the emergency will be funded; and (3) the legislature thereafter declares an emergency in accordance with the specific of the governor's request by a two-thirds vote of the members elected to and serving in each house.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B9. Const 1963, art IX sec 28: expense limitation

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-28 (accessed 2026-12-26)
- File: b-const-IX-28.txt

**Fact:** State expenses may not exceed revenue limit plus other sources. (Pinpoint: art IX, sec 28)

> No expenses of state government shall be incurred in any fiscal year which exceed the sum of the revenue limit established in Sections 26 and 27 of this Article plus federal aid and any surplus from a previous fiscal year.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B10. Const 1963, art IX sec 29: state mandates

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-29 (accessed 2026-12-26)
- File: b-const-IX-29.txt

**Fact:** State financing of mandates. (Pinpoint: art IX, sec 29)

> The state is hereby prohibited from reducing the state financed proportion of the necessary costs of any existing activity or service required of units of Local Government by state law.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B11. Const 1963, art IX sec 30: local share of state spending

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-30 (accessed 2026-12-26)
- File: b-const-IX-30.txt

**Fact:** Local share of state spending may not fall below 1978-79. (Pinpoint: art IX, sec 30)

> The proportion of total state spending paid to all units of Local Government, taken as a group, shall not be reduced below that proportion in effect in fiscal year 1978-79.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B12. Const 1963, art IX sec 31: local tax increases

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-31 (accessed 2026-12-26)
- File: b-const-IX-31.txt

**Fact:** Local tax increases need voter approval. (Pinpoint: art IX, sec 31)

> Units of Local Government are hereby prohibited from levying any tax not authorized by law or charter when this section is ratified or from increasing the rate of an existing tax above that rate authorized by law or charter when this section is ratified, without the approval of a majority of the qualified electors of that unit of Local Government voting thereon.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B13. Const 1963, art IX sec 32: standing to sue

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-32 (accessed 2026-12-26)
- File: b-const-IX-32.txt

**Fact:** Taxpayer standing in the Court of Appeals. (Pinpoint: art IX, sec 32)

> Any taxpayer of the state shall have standing to bring suit in the Michigan State Court of Appeals to enforce the provisions of Sections 25 through 31, inclusive, of this Article and, if the suit is sustained, shall receive from the applicable unit of government his costs incurred in maintaining such suit.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B14. Const 1963, art IX sec 33: definitions

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-33 (accessed 2026-12-26)
- File: b-const-IX-33.txt

**Fact:** Definition of local government. (Pinpoint: art IX, sec 33)

> "Local Government" means any political subdivision of the state, including, but not restricted to, school districts, cities, villages, townships, charter townships, counties, charter counties, authorities created by the state, and authorities created by other units of local government.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

### B15. Const 1963, art IX sec 34: implementation

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: Headlee Amendment, initiated law approved Nov. 7, 1978
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-34 (accessed 2026-12-26)
- File: b-const-IX-34.txt

**Fact:** Legislature implements. (Pinpoint: art IX, sec 34)

> The Legislature shall implement the provisions of Sections 25 through 33, inclusive, of this Article.

> History: Add. Initiated Law, approved Nov. 7, 1978, Eff. Dec. 23, 1978

## 2. School Aid Fund revenue

### B16. MCL 205.75: sales tax distribution

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-205-75 (accessed 2026-12-26)
- File: b-mcl-205-75.txt

**Fact:** 60 percent of the 4 percent rate and all of the additional 2 percent go to the School Aid Fund. (Pinpoint: sec 25(3))

> Sixty percent of the collections of the tax imposed at a rate of 4% must be deposited in the state school aid fund and distributed as provided by law. In addition, all of the collections of the tax imposed at the additional rate of 2%

### B17. MCL 206.51: income tax share to the School Aid Fund

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-206-51 (accessed 2026-12-26)
- File: b-mcl-206-51.txt

**Fact:** Income tax share: 1.033% divided by the rate for FY 2025-26, 1.040% divided by the rate from Oct. 1, 2026. Amended by 2026 PA 82. (Pinpoint: sec 51(2))

> For October 1, 2025 through September 30, 2026 only, that percentage of the gross collections before refunds from the tax levied under this section that is equal to 1.033%

> Beginning October 1, 2026, that percentage of the gross collections before refunds from the tax levied under this section that is equal to 1.040% divided by the income tax rate levied under this section shall be deposited in the state school aid fund

> Am. 2026, Act 82, Imd. Eff. July 27, 2026

### B18. MCL 205.432: tobacco tax distribution

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-205-432 (accessed 2026-12-26)
- File: b-mcl-205-432.txt

**Fact:** 41.62 percent of the cigarette tax under sec 7(1)(a) goes to the fund. (Pinpoint: sec 12(2)(b))

> 41.6200% of the proceeds must be credited to the state school aid fund

### B19. MCL 211.905: State Education Tax deposit

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-905 (accessed 2026-12-26)
- File: b-mcl-211-905.txt

**Fact:** State Education Tax collections are deposited in the School Aid Fund. (Pinpoint: sec 5)

> the state treasurer upon receipt shall deposit the collections from the tax into the state treasury to the credit of the state school aid fund.

### B20. MCL 432.41: lottery net revenue

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-432-41 (accessed 2026-12-26)
- File: b-mcl-432-41.txt

**Fact:** Lottery net revenue goes to the School Aid Fund. (Pinpoint: sec 41(3))

> the net revenue in the state lottery fund and any money or interest generated by the state lottery fund and share of common cash must be deposited in the state school aid fund

### B21. MCL 333.27964: marijuana excise

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-333-27964 (accessed 2026-12-26)
- File: b-mcl-333-27964.txt

**Fact:** 35 percent of the remaining marijuana fund goes to K-12. (Pinpoint: sec 14(3)(c))

> 35% to the school aid fund to be used for K-12 education

### B22. MCL 432.212: casino wagering tax

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-432-212 (accessed 2026-12-26)
- File: b-mcl-432-212.txt

**Fact:** Share of the casino state tax to the fund. (Pinpoint: sec 12)

> 45% to the state to be deposited in the state school aid fund

### B23. SFA: School Aid Fund revenue sources, FY 2025-26 and FY 2026-27

- Type: agency document
- Issuer: Senate Fiscal Agency
- Date: May 15, 2026 consensus estimates
- URL: https://sfa.senate.michigan.gov/media/35tfivax/dck12_revsourcessaf.pdf (accessed 2026-12-26)
- File: b-sfa-revsaf.txt

**Fact:** FY 2026-27 ongoing SAF revenue by source, millions of dollars (only rounded figures exist). Stage: May 2026 consensus estimate. Total $19,603.1 million: sales 7,967.7; income 4,572.3; SET 3,208.0; lottery 1,110.0; use 1,002.7; gaming 809.3; other 463.1; real estate transfer 470.0. (Pinpoint: p. 2)

> FY 2026-27 School Aid Fund Ongoing Revenue Sources (Millions of Dollars) Income Tax $ 4,572.3 23.3% State Education Property Tax $ 3,208.0 16.4% Total (All Earmarked Taxes Plus Lottery): $19,603.1 Lottery Revenue $ 1,110.0 5.7% Use Tax $ 1,002.7 5.1% Gaming Taxes $ 809.3 4.1% Other Revenue $ 463.1 2.4% Sales Tax $ 7,967.7 40.6% Real Estate Transfer Tax $ 470.0 2.4% May 15, 2026 Consensus Revenue Estimates

### B24. HFA: Source and Distribution of State Tax Revenue (CREC May 2026 figures)

- Type: agency document
- Issuer: House Fiscal Agency
- Date: November 2026
- URL: https://www.house.mi.gov/hfa/PDF/RevenueForecast/Source_and_Distribution_Dec2026.pdf (accessed 2026-12-26)
- File: b-hfa-srcdist.txt

**Fact:** FY 2026-27 SAF total $19,647.9 million (rounded only); sales tax line. (Pinpoint: School Aid Fund table)

> Sales Tax $7,930.8 42.5% $7,910.6 41.2% $8,044.4 40.9%

> TOTAL $18,653.7 $19,214.8 $19,647.9

**Fact:** Shares of each tax going to the fund as HFA states them. (Pinpoint: School Aid Fund notes)

> SALES TAX School Aid Fund receives approximately 73.3% of total sales tax revenue.

> USE TAX The School Aid Fund receives one-third of use tax revenue

> TOBACCO TAXES School Aid Fund receives approximately 41.3% of cigarette tax revenue.

> CASINO WAGERING TAX School Aid Fund receives 42.6% of the casino wagering tax revenue.

**Fact:** Real estate transfer tax goes wholly to the fund. (Pinpoint: tax notes)

> REAL ESTATE TRANSFER TAX School Aid Fund receives 100% of the real estate transfer tax.

**Fact:** Liquor excise: 4% to the fund (1998 PA 58). (Pinpoint: tax profile)

> ENACTED: 1998 PA 58 BASE: Base price of spirits RATE: 12% DISPOSITION: 4% to the General Fund/General Purpose 4% to the School Aid Fund

## 3. State Education Tax and local operating revenue

### B25. MCL 211.901: State Education Tax Act, short title and history

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-901 (accessed 2026-12-26)
- File: b-mcl-211-901.txt

**Fact:** The act is 1993 PA 331. (Pinpoint: History line)

> History: 1993, Act 331, Eff. Mar. 15, 1994

### B26. MCL 211.903: levy of the State Education Tax

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-211-903 (accessed 2026-12-26)
- File: b-mcl-211-903.txt

**Fact:** 6 mills from 1994 on property not exempt from ad valorem tax or subject to 1905 PA 282. (Pinpoint: sec 3(1))

> Beginning in 1994, except as otherwise provided in subsections (2) and (3), there is levied a state education tax on all property not exempt by law from ad valorem property taxes or not subject to a tax under 1905 PA 282, MCL 207.1 to 207.21, at a rate of 6 mills.

### B27. SFA: Sources of local school operating revenue, 1970-71 to FY 2024-25

- Type: agency document
- Issuer: Senate Fiscal Agency (from MDE Bulletin 1011)
- Date: updated November 23, 2026
- URL: https://sfa.senate.michigan.gov/media/ugvdoldn/dck12_sourcesofoperatingrevenue.pdf (accessed 2026-12-26)
- File: b-sfa-oprev.txt

**Fact:** Statewide operating revenue, thousands of dollars. Columns: local taxes, intermediate source, state aid, federal, total. The 1993-94 to 1994-95 rows show the shift. (Pinpoint: table)

> 1993-94 5,851,981 1,3961) 2,629,924 409,447 8,891,352

> 1994-952) 1,790,264 3,683 7,741,043 415,198 9,950,188

> 2024-25 3,642,008 15,484 15,656,273 1,047,222 20,360,987

## 4. History

### B28. SFA/HFA: K-12 School Finance in Michigan, Proposal A appendix

- Type: agency document
- Issuer: Senate Fiscal Agency
- Date: December 1995 (reprint of October 1994)
- URL: https://sfa.senate.michigan.gov/media/yfjgfrxh/k12schoolfinproposala.pdf (accessed 2026-12-26)
- File: b-sfa-propa.txt

**Fact:** The 1973 Bursley Act and District Power Equalizing, used through 1993-94. (Pinpoint: history section)

> Beginning in 1973, the Gilbert E. Bursley School District Equalization Act created a funding equalization formula known as District Power Equalizing. This method was used through the end of the 1993-94 school year.

**Fact:** 1993-94: 177 of 558 districts were out of formula. (Pinpoint: history section)

> In the 1993-94 school year, 177 of Michigan's 558 school districts were out-of- formula

**Fact:** The July 1993 repeal and its size as this paper states it. (Pinpoint: introduction)

> In July 1993, the Legislature eliminated local school property taxes, reducing by nearly $7 billion

**Fact:** Initial foundation floor. (Pinpoint: foundation section)

> foundation allowance of at least $4,200 in FY 1994-95

### B29. SFA Issue Paper: School Finance Reform in Michigan

- Type: agency document
- Issuer: Senate Fiscal Agency
- Date: October 1994
- URL: https://sfa.senate.michigan.gov/media/301h2pk4/schoolfinancereform.pdf (accessed 2026-12-26)
- File: b-sfa-reform.txt

**Fact:** The repeal act is 1993 PA 145. (Pinpoint: introduction)

> In August 1993 the Legislature and the Governor took decisive action by enacting Public Act 145, which eliminated local property taxes

**Fact:** March 15, 1994 vote; approval displaced the statutory backup. (Pinpoint: introduction)

> On March 15, 1994, the voters approved the ballot proposal, thus preventing the statutory proposal from taking effect. The proposal passed 1,684,541 (yes) to 750,952 (no) (69% to 31%).

**Fact:** The statutory backup: income tax up 1.4 points and a 12-mill homestead levy. (Pinpoint: introduction)

> the general question that faced the voters was the choice between: 1) a two-cent increase in the sales and use taxes plus a six-mill levy on homestead property plus a reduction in the income tax from 4.6% to 4.4% (ballot proposal); and 2) a 1.4% increase in the State income tax rate plus a 12-mill levy on homestead property (statutory plan).

### B30. SFA: School funding basics

- Type: agency document
- Issuer: Senate Fiscal Agency
- Date: December 2026
- URL: https://sfa.senate.michigan.gov/media/lcwh22hb/dck12_schoolfundingbasics.pdf (accessed 2026-12-26)
- File: b-sfa-basics.txt

**Fact:** 1993 PA 145 and the size of the repeal. (Pinpoint: history pages)

> Public Act 145 of 1993

> This law eliminated approximately 64% or $6.4 billion

**Fact:** The minimum and target foundation allowances met in FY 2021-22. (Pinpoint: history pages)

> In FY 2021-22, the minimum foundation allowance was raised to a level equal to the target foundation allowance.

**Fact:** Charters are paid from state funds and levy no mills (also used in section 10). (Pinpoint: charter page)

> do not levy mills for a local revenue collection.

> Charter Schools are not allowed to ask for debt millage in Michigan, and must finance capital projects out of operating revenues.

**Fact:** Enhancement millages in 6 of 56 ISDs (used in section 8). (Pinpoint: revenue pages)

> Six of 56 ISDs are levying an enhancement millage for operations: Monroe at 0.9866 mill, Kalamazoo and Midland at 1.5 mills each, Muskegon at 1.0 mill, Kent at 0.9 mill, and Wayne at 2.0 mills.) 

### B31. SFA: History of the basic foundation allowance

- Type: agency document
- Issuer: Senate Fiscal Agency
- Date: current table, FY 2026-27 included
- URL: https://sfa.senate.michigan.gov/media/wppoj1yj/dck12_basicfoundationhistory.pdf (accessed 2026-12-26)
- File: b-sfa-fdnhist.txt

**Fact:** Rows: year, minimum, basic/target, ..., hold harmless level, maximum, gap. 1993-94 range $2,762 to $10,294 (gap $7,532); 1994-95 $4,200 floor; 2021-22 minimum equals target $8,700; 2026-27 $10,300. (Pinpoint: table)

> 1993-94 $2,762 n/a n/a n/a n/a $10,294 $7,532

> 1994-95 4,200 5,000 n/a 6,500 2,300 10,454 6,254

> 2021-22 8,700 8,700 589 8,700 0 12,953 4,253

> 2026-27 10,300 10,300 250 10,300 0 14,135 3,835

### B32. SFA State Notes: Upcoming Foundation Allowance Limitations, A Return of "20j"

- Type: agency document
- Issuer: Senate Fiscal Agency
- Date: Fall 2015
- URL: https://sfa.senate.michigan.gov/media/hmjnvbbx/notesfal15ks.pdf (accessed 2026-12-26)
- File: b-sfa-20j.txt

**Fact:** What section 20j was, when it was added (1999 PA 119) and vetoed (FY 2009-10). (Pinpoint: p. 1-2)

> From fiscal year (FY) 1999-2000 through FY 2008-09, the State School Aid Act contained an appropriation section referred to as "20j". The appropriation provided payments to districts whose foundation allowance growth was capped at no more than inflation, to enable them to receive the full dollar amount of the increase in the basic foundation grant that was given to all other districts. In FY 2009-10, Governor Jennifer Granholm vetoed the section, and although attempts were made in subsequent years to restore the funding, nothing materialized.

> Public Act 119 of 1999 added Section 20j to the State School Aid Act, to take effect in FY 1999-

### B33. MCL 388.1620j: section 20j repealed

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1620j (accessed 2026-12-26)
- File: b-mcl-388-1620j.txt

**Fact:** Sections 20j and 20k were repealed by 2011 PA 62. (Pinpoint: whole section)

> Repealed. 2011, Act 62, Eff. Oct. 1, 2011

### B34. MCL 388.1705: schools of choice within an intermediate district (sec 105)

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1705 (accessed 2026-12-26)
- File: b-mcl-388-1705.txt

**Fact:** Added by 1996 PA 300. Sec 105c covers contiguous intermediate districts (saved as b-mcl-388-1705c.txt). (Pinpoint: History line)

> Add. 1996, Act 300

### B35. MCL 380.502: public school academy organization

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-502 (accessed 2026-12-26)
- File: b-mcl-380-502.txt

**Fact:** Charter law: added by 1993 PA 362. (Pinpoint: History line)

> Add. 1993, Act 362

### B36. MCL 388.1651e: special education foundation payment (sec 51e)

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1651e (accessed 2026-12-26)
- File: b-mcl-388-1651e.txt

**Fact:** Added by 2022 PA 144. (Pinpoint: History line)

> Add. 2022, Act 144

### B37. HFA Fiscal Brief: Special Education

- Type: agency document
- Issuer: House Fiscal Agency
- Date: February 2026
- URL: https://www.house.mi.gov/hfa/PDF/Alpha/Fiscal_Brief_Special_Education_Feb2026.pdf (accessed 2026-12-26)
- File: b-hfa-sped.txt

**Fact:** The 2022-24 change: foundation for special education pupils paid separately from the Durant percentages, 75% in FY 2022-23 and full in FY 2023-24. (Pinpoint: Durant Funding Revision)

> DURANT FUNDING REVISION Prior to FY 2022-23, the foundation allowance received for a special education pupil was used toward fulfilling the Durant- required percentages in Secs. 51a(2) and 51c. Therefore, if a pupil's Durant reimbursement did not exceed the district's foundation allowance, that district received no additional funding beyond the foundation allowance for that pupil. In an effort to increase compensation for special education costs, the funding formula for special education foundation allowances and Durant costs was revised in FY 2022-23 so that 75% (rather than 0%) of a special education pupil's foundation allowance would be paid separately from the Durant percentages. In FY 2023-24

**Fact:** Durant percentages. (Pinpoint: p. 3)

> 28.6138% of total approved special education costs and 70.4165%

### B38. 2025 PA 15 (FY 2025-26 budget), shown in history lines

- Type: statute
- Issuer: Michigan Legislature
- Date: Oct. 7, 2025
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1611 (accessed 2026-12-26)
- File: b-mcl-388-1611.txt

**Fact:** The 2025-26 school aid budget act was 2025 PA 15. (Pinpoint: History line of sec 11)

> Am. 2025, Act 15

### B39. HFA enacted summary of HB 5630 (FY 2026-27 school aid)

- Type: agency document
- Issuer: House Fiscal Agency
- Date: 2026
- URL: https://www.house.mi.gov/hfa/PDF/Summaries/26h5630_SchAid_Enacted.pdf (accessed 2026-12-26)
- File: a-26h5630_SchAid_Enacted.txt

**Fact:** The 2026 weighted formula as summarized. (Pinpoint: weighted pupil membership item)

> Adds a definition for “weighted pupil membership” that calculates the additional FTE increase for eligible pupils as follows: • For English language learners, a weight from 0.0219 to 0.1940 based on their WIDA ACCESS assessment score. Provides intent to increase these weights annually until they reach 0.35 to 0.75. • For economically disadvantaged pupils, a weight from 0.1913 to 0.2569 based on the district’s opportunity index score. Provides intent to increase these weights annually until they reach 0.35 to 0.47.

**Fact:** Detroit: $124.0 million one-time item eliminated; intent only about counting taxable value. (Pinpoint: Foundations: DPSCD item 4)

> 4. Foundations: DPSCD (Secs. 22a & 22b) Eliminates $124.0 million one-time SAF for Detroit Public Schools Community District (DPSCD) costs and provides intent that DPSCD’s taxable value per pupil begin to be counted toward the local portion of the district’s foundation allowance.

**Fact:** Infrastructure grants in the 2026-27 act (section 9). (Pinpoint: Infrastructure Grants (Sec. 12e))

> Retains $50.0 million (a $50.0 million reduction) and revises fund source to one-time SAF for infrastructure grants. Allows up to $50.0 million School Consolidation and Infrastructure Fund to be appropriated if funds are insufficient. Requires funds to be used for critical infrastructure needs affecting the health, safety, or well-being of students. Allocates $8.8 million SAF for the demolition of vacant school buildings in a district that has lost 80% of their pupil membership.

## 5. At-Risk (section 31a) and the opportunity index

### B40. MCL 388.1631a: section 31a history

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1631a (accessed 2026-12-26)
- File: b-mcl-388-1631a.txt

**Fact:** Sec 31a was added by 1993 PA 336; amended 2023 PA 103 and 2026 PA 25 (eff. Oct. 1, 2026). (Pinpoint: History line)

> Add. 1993, Act 336

> Am. 2023, Act 103

> Am. 2026, Act 25

### B41. HFA Fiscal Brief: At-Risk funding (FY 2025-26 update)

- Type: agency document
- Issuer: House Fiscal Agency
- Date: February 2026
- URL: https://www.house.mi.gov/hfa/PDF/Alpha/Fiscal_Brief_At_Risk_Funding_FY%202025-26_Update_Feb2026.pdf (accessed 2026-12-26)
- File: b-hfa-atrisk.txt

**Fact:** Initial funding. (Pinpoint: history)

> initially funded at $230.0 million.

**Fact:** Proration FY 2002-03 to FY 2021-22. (Pinpoint: history)

> From FY 2002-03 to FY 2021-22, the At-Risk appropriation was insufficient to fully fund districts' allocations; therefore, payments were prorated

**Fact:** The opportunity index began in FY 2023-24. (Pinpoint: formula section)

> Beginning in FY 2023-24, the percentage of the Target was revised from 11.5% to a sliding scale between 35% and 47% (payments are then prorated). The new formula assigns an "opportunity index score" to each district annually based on the percentage of economically disadvantaged students in the district.

## 6. School Aid Fund money for community colleges and universities

Legal basis: art IX sec 11 (B5 above, "higher education").

### B42. HFA Fiscal Brief: School Aid Fund in community college and higher education budgets

- Type: agency document
- Issuer: House Fiscal Agency
- Date: September 3, 2026
- URL: https://www.house.mi.gov/hfa/PDF/Alpha/Fiscal_Brief_SAF_in_CC_and_HE_Sep2026.pdf (accessed 2026-12-26)
- File: b-hfa-safpost.txt

**Fact:** FY 2026-27: community colleges $496,663,500; higher education $1,249,678,600; total $1,746,342,100. Cumulative since 2009-10 $13,036,617,900. (Pinpoint: closing table)

> 2026-27 496,663,500 1,249,678,600 1,746,342,100

> TOTAL $6,253,047,200 $6,783,570,700 $13,036,617,900

**Fact:** First use in FY 2009-10. (Pinpoint: closing table)

> 2009-10 $208,400,000 $0 $208,400,000

### B43. MCL 388.1801: community college appropriations (sec 201)

- Type: statute
- Issuer: Michigan Legislature
- Date: as amended by 2026 PA 25
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1801 (accessed 2026-12-26)
- File: b-mcl-388-1801.txt

**Fact:** SAF lines in the 2026-27 community college article. (Pinpoint: sec 201(3)-(5))

> The amount appropriated in subsection (2) for community college operations is $363,594,500.00 and is appropriated from the state school aid fund.

### B44. MCL 388.1836: university appropriations (sec 236)

- Type: statute
- Issuer: Michigan Legislature
- Date: as amended by 2026 PA 25
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1836 (accessed 2026-12-26)
- File: b-mcl-388-1836.txt

**Fact:** SAF amounts in the 2026-27 higher education article (summary lines). (Pinpoint: sec 236)

> State school aid fund, $743,088,300.00

> State school aid fund, $425,080,000.00

## 7. School employee retirement (MPSERS)

### B45. HFA: MPSERS briefing

- Type: agency document
- Issuer: House Fiscal Agency
- Date: November 2026
- URL: https://www.house.mi.gov/hfa/PDF/Briefings/MPSERS_Briefing_Nov2026.pdf (accessed 2026-12-26)
- File: b-hfa-mpsers.txt

**Fact:** Participating employers include districts, some charters (only directly hired employees), ISDs, community colleges, libraries and universities. (Pinpoint: employer slide)

> 536 Public School Districts – Traditional Local Districts o 53 Public School Academies (PSAs or Charter Schools) – Only covers employees hired directly by the PSA as opposed to a management company.

**Fact:** 2024 PA 127 lowered the unfunded liability cap from 20.96% to 15.21% and ended the 3% health contribution. (Pinpoint: legislative history)

> Beginning with FY 2025-26, lowered the UAAL contribution rate to 15.21% from 20.96%.

> Beginning with FY 2025-26, eliminated the 3% contribution toward retirement

**Fact:** State share of the contribution rate and total appropriations, FY 2026-27 (rounded only). (Pinpoint: budget slides)

> The state portion of the MPSERS contribution rate is estimated at $1,548 million in FY 2026-27.

> MPSERS appropriations total $2.0 billion in FY 2026-27.

**Fact:** Payoff year. (Pinpoint: payoff slide)

> Unfunded liabilities are now anticipated to be paid off with the FY 2033 payment

### B46. MCL 38.1341: employer contribution cap

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-38-1341 (accessed 2026-12-26)
- File: b-mcl-38-1341.txt

**Fact:** Cap of 15.21% from FY ending Sept. 30, 2026 (not university units); excess paid from the School Aid Fund. (Pinpoint: sec 41)

> Beginning with the state fiscal year ending September 30, 2026 and for each subsequent fiscal year, the unfunded actuarial accrued liability contribution rate applied to payroll must not exceed 15.21% for a reporting unit that is not a university reporting unit. Any additional unfunded actuarial accrued liability contributions as determined under this section for each fiscal year are to be paid by appropriation from the state school aid fund

### B47. MCL 388.1747a: retirement payments

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1747a (accessed 2026-12-26)
- File: b-mcl-388-1747a.txt

**Fact:** 147a allocation for 2026-27: $351,100,000. Amended by 2026 PA 25. (Pinpoint: sec 147a)

> From the state school aid fund money appropriated under section 11, there is allocated an amount not to exceed $379,900,000.00 for 2025-2026 and an amount not to exceed $351,100,000.00 for 2026-2027 for payments to participating districts and intermediate districts and from the general fund money appropriated under section 11, there is allocated an amount not to exceed $100,000.00 for 2025-2026 and 2026-2027 for payments to participating district libraries.

> Am. 2026, Act 25

### B48. MCL 388.1747c: retirement payments

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1747c (accessed 2026-12-26)
- File: b-mcl-388-1747c.txt

**Fact:** 147c allocation: $1,454,400,000. Amended by 2026 PA 25. (Pinpoint: sec 147c(1))

> From the state school aid fund money appropriated in section 11, there is allocated for 2025-2026 an amount not to exceed $1,536,500,000.00 and there is allocated for 2026-2027 an amount not to exceed $1,454,400,000.00 for payments to districts and intermediate districts that are participating entities of the Michigan public school employees' retirement system.

> Am. 2026, Act 25

### B49. MCL 388.1747e: retirement payments

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1747e (accessed 2026-12-26)
- File: b-mcl-388-1747e.txt

**Fact:** 147e allocation: $88,800,000. Amended by 2026 PA 25. (Pinpoint: sec 147e)

> From the state school aid fund money appropriated in section 11, there is allocated for 2025-2026 an amount not to exceed $71,000,000.00 and there is allocated for 2026-2027 an amount not to exceed $88,800,000.00 for payments to participating entities.

> Am. 2026, Act 25

Calculation (mine): 147a + 147c + 147e = $1,894,300,000 (excludes any general fund library amount).

## 8. Intermediate school districts

### B50. MCL 380.601: intermediate school districts

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-601 (accessed 2026-12-26)
- File: b-mcl-380-601.txt

**Fact:** ISD article of the School Code. (Pinpoint: sec 601)

> An intermediate school district shall be governed by this part and by those provisions of articles 2, 3, and 4 which relate specifically to intermediate school districts, intermediate school boards, and intermediate superintendents.

### B51. MCL 380.1724a: special education millage limit

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1724a (accessed 2026-12-26)
- File: b-mcl-380-1724a.txt

**Fact:** Special education millage may not exceed 1.75 times the 1993 mills. (Pinpoint: sec 1724a(1))

> levy ad valorem property taxes for special education purposes under sections 1722 to 1729 at a rate not to exceed 1.75 times the number of mills of those taxes authorized in the intermediate school district in 1993.

### B52. MCL 380.681: career and technical education millage

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-681 (accessed 2026-12-26)
- File: b-mcl-380-681.txt

**Fact:** Limit: 1 mill if none levied in 1993, otherwise 1.5 times the 1993 mills. (Pinpoint: sec 681(4))

> (4) Beginning in 1995, and subject to section 625b, the number of mills of ad valorem property taxes an intermediate school board may levy for area career and technical education program operating purposes under sections 681 to 690 is limited to the following: (a) If the intermediate school district did not levy any millage in 1993 for area career and technical education program operating purposes under sections 681 to 690, the intermediate school board, with the approval of the intermediate school electors, may levy not more than 1 mill for those purposes. (b) If the intermediate school district levied millage in 1993 for area career and technical education program operating purposes under sections 681 to 690, the intermediate school board, with the approval of the intermediate school electors, may levy mills for those purposes at a rate not to exceed 1.5 times the number of mills authorized for those purposes in the intermediate school district in 1993. Approval of the intermediate school electors is not required for the levy under this subdivision of previously authorized mills until that authorization expires. (5) An intermediate school district that levies a tax for area career and technical education program operating purposes shall not use proceeds from the tax for any purpose other than area career and technical education program operating purposes and shall submit to the department of treasury a copy of the audit report from the audit of the intermediate school district conducted under section 622a. If the department of treasury determines from the audit report that the proceeds from the tax have been used for a purpose other than area career and technical education program operating purposes, as defined under subsection (7), the department of treasury shall notify the intermediate school district of that determination. If the intermediate school district disputes the determination or claims that the situation has been corrected, within 15 days after receipt of the determination the intermediate school district may submit an appeal of the determination to the department of treasury. Within 90 days after receipt of the appeal, the department of treasury shall consider the appeal and make a determination of whether the initial determination was correct or incorrect and of whether the situation has been corrected. If the department of treasury finds that the initial determination was correct and that the situation has not been corrected, then the department of treasury shall file a copy of the report with the attorney general. The attorney general shall review the report and, if the attorney general considers it appropriate, shall commence or direct the prosecuting attorney for the county in which the violations occurred to commence appropriate proceedings against the intermediate school board or the official or employee. These proceedings shall include at least a civil action in a court of competent jurisdiction for the recovery of any public money determined by the audit to have been illegally expended and for the recovery of any public property determined by the audit to have been converted or misappropriated. (6) If the attorney general determines from a report filed under subsection (5) that an intermediate school district has misspent tax proceeds as described in subsection (5) and notifies the intermediate school district of this determination, the intermediate school district shall repay to its area career and technical education program operating fund an amount equal to the amount the department of treasury determined under subsection (5) has been used for a purpose other than area career and technical education program operating purposes. The intermediate school district shall make this repayment from funds of the intermediate school district that lawfully may be used for making such a repayment. (7) For the purposes of subsections (5) and (6), not later than January 1, 2008, the department and the department of treasury, in consultation with intermediate school districts, shall develop and make available to intermediate school districts a definition of area career and technical education program operating purposes. (8) An intermediate school district shall not hold more than 2 elections in a calendar year concerning the authorization of a millage rate for area career and technical education program operating purposes under sections 681 to 690. (9) Within 30 days after receiving the audit results, an intermediate school district shall publish the results of any audit conducted concerning the area career and technical education program on the intermediate school district's website. The results shall remain posted on the website for at least 6 months. (10) The state board is the sole agency responsible for the supervision and administration of career and technical education in this state with authority to accept federal funding for career and technical education and with the responsibility to administer the requirements for career and technical education under federal and state law.

### B53. MCL 380.705: regional enhancement millage

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-705 (accessed 2026-12-26)
- File: b-mcl-380-705.txt

**Fact:** Enhancement millage: up to 3 mills, voter approved, shared by membership, term up to 20 years. (Pinpoint: sec 705(1), (3), (5))

> (1) Beginning in 1997, and in each year after 1997, a regional enhancement property tax may be levied by an intermediate school district at a rate not to exceed 3 mills to enhance other state and local funding for intermediate school district, school district, or public school academy operations, as provided in this section, if approved by a majority of the intermediate school electors voting on the question.

> at a rate not to exceed 3 mills

> may be levied for a term not to exceed 20 years

### B54. MCL 388.1681: general operations aid (sec 81)

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1681 (accessed 2026-12-26)
- File: b-mcl-388-1681.txt

**Fact:** 2026-27 allocation of $85,236,600. (Pinpoint: sec 81(1))

> From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 to intermediate districts the sum necessary, but not to exceed $85,236,600.00, to provide state aid to intermediate districts under this section.

### B55. MCL 388.1656: special education millage equalization (sec 56)

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1656 (accessed 2026-12-26)
- File: b-mcl-388-1656.txt

**Fact:** 2026-27 allocations. (Pinpoint: sec 56(2), (7))

> (2) From the allocation under section 51a(1), there is allocated an amount not to exceed $40,008,100.00 for 2025-2026 and $40,008,100.00 for 2026-2027 to reimburse intermediate districts levying millages for special education under part 30 of the revised school code, MCL 380.1711 to 380.1741.

> (7) From the allocation under section 51a(1), there is allocated an amount not to exceed $34,200,000.00 for 2025-2026 and 2026-2027 to provide payments to intermediate districts levying millages for special education under part 30 of the revised school code, MCL 380.1711 to 380.1741.

### B56. MCL 388.1662: career and technical education millage equalization (sec 62)

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1662 (accessed 2026-12-26)
- File: b-mcl-388-1662.txt

**Fact:** The appropriating sentence names only 2024-25 and 2025-26, while the reimbursement rule runs into 2026-27. See Conflicts. (Pinpoint: sec 62(2), (4))

> there is allocated an amount not to exceed $9,190,000.00 each fiscal year for 2024-2025 and 2025-2026

> Reimbursement for those millages levied in 2025-2026 is made in 2026-2027

> Am. 2026, Act 25

Special education millage statewide (rounded only) and range:

### B57. HFA Special Education brief: ISD millages

- Type: agency document
- Issuer: House Fiscal Agency
- Date: February 2026
- URL: https://www.house.mi.gov/hfa/PDF/Alpha/Fiscal_Brief_Special_Education_Feb2026.pdf (accessed 2026-12-26)
- File: b-hfa-sped.txt

**Fact:** ISD special education millage rates and statewide revenue, about $1.5 billion. (Pinpoint: p. 4)

> Overall, ISD millage rates span from 0.7287 to 6.2392, generating millage revenue from $1.6 million to $204.0 million, and totaling $1.5 billion statewide.

## 9. Buildings

### B58. Const 1963, art IX sec 13: borrowing power

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: 1963
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-13 (accessed 2026-12-26)
- File: b-const-IX-13.txt

**Fact:** Public bodies may borrow subject to law. (Pinpoint: art IX sec 13)

> Public bodies corporate shall have power to borrow money and to issue their securities evidencing debt, subject to this constitution and law.

### B59. Const 1963, art IX sec 16: state loans to school districts

- Type: statute (state constitution)
- Issuer: Michigan Legislature
- Date: 1963
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Article-IX-16 (accessed 2026-12-26)
- File: b-const-IX-16.txt

**Fact:** State loans when debt millage on qualified bonds would exceed 13 mills or a lower rate set by the legislature. (Pinpoint: art IX sec 16)

> If the minimum amount which would otherwise be necessary for a school district to levy in any year to pay principal and interest on its qualified bonds, including any necessary allowances for estimated tax delinquencies, exceeds 13 mills on each dollar of its assessed valuation as finally equalized, or such lower millage as the legislature may prescribe, then the school district may elect to borrow all or any part of the excess from the state.

**Fact:** School bond debt millage is unlimited. (Pinpoint: art IX sec 16)

> The power to tax for the payment of principal and interest on bonds hereafter issued which are the general obligations of any school district, including refunding bonds, and for repayment of any state loans made to school districts, shall be without limitation as to rate or amount.

### B60. MCL 388.1922: School Bond Qualification, Approval, and Loan Act

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1922 (accessed 2026-12-26)
- File: b-mcl-388-1922.txt

**Fact:** Implements art IX sec 16. (Pinpoint: sec 2)

> implement section 16 of article IX

### B61. MCL 380.1351: school bonds

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1351 (accessed 2026-12-26)
- File: b-mcl-380-1351.txt

**Fact:** Bond limits (5 percent without a vote, 15 percent cap, qualified bonds excluded). (Pinpoint: sec 1351(1)-(4))

> a school district shall not borrow money or issue bonds for a sum that, together with the total outstanding bonded indebtedness of the district, exceeds 5% of the state equalized valuation

> A school district shall not issue bonds under this part for an amount greater than 15% of the total assessed valuation of the district, except as provided in section 1356. A bond qualified under section 16 of article IX of the state constitution of 1963 and implementing legislation shall not be included for purposes of calculating the 15% limitation.

### B62. MCL 380.1212: sinking funds

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1212 (accessed 2026-12-26)
- File: b-mcl-380-1212.txt

**Fact:** Sinking fund levy after March 29, 2017: up to 3 mills for up to 10 years, with voter approval. (Pinpoint: sec 1212(1))

> For a sinking fund tax authorized before March 29, 2017, the sinking fund tax must not exceed 5 mills. For a sinking fund tax authorized on or after March 29, 2017, the sinking fund tax must not exceed 3 mills.

> For a sinking fund tax authorized before March 29, 2017, the sinking fund tax may be levied each year for a period not to exceed 20 years. For a sinking fund tax authorized on or after March 29, 2017, the sinking fund tax may be levied each year for a period not to exceed 10 years

### B63. SFA Issue Paper: School Capital Expenditure Finance in Michigan

- Type: agency document
- Issuer: Senate Fiscal Agency
- Date: November 2012 (dated; check current law separately)
- URL: https://sfa.senate.michigan.gov/media/aovlu0hs/schoolcapital.pdf (accessed 2026-12-26)
- File: b-sfa-capital.txt

**Fact:** Capital costs are the local district's responsibility. (Pinpoint: Introduction, p. 7)

> In Michigan, the capital expenditures for local school district facilities are the responsibility of each local district. With voter approval, local districts can issue bonds to raise funds for school construction, renovation, technology upgrades, playgrounds, and other capital projects. The bonds are repaid over time from property tax revenue raised by the levy of debt retirement millage.

**Fact:** State loans keep debt millage at 7 (current statutory floor at the time) rather than higher. (Pinpoint: Introduction)

> The loan amount is equal to the revenue in excess of 13 mills (or a lower rate established by the Legislature, currently seven mills) that the district would otherwise have to raise by levying higher debt service millage. This program currently lends districts the amount needed to replace millage revenue that would be raised by a district levy of the mills between seven and 13.

**Fact:** As of 2012 Michigan gave no state aid for new capital spending. (Pinpoint: conclusion)

> Providing State aid for capital spending would bring Michigan into the majority of states in the U.S. that provide aid for new capital spending.

### B64. 2026 PA 25: section 11j and 12e

- Type: public act
- Issuer: Michigan Legislature
- Date: July 21, 2026
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm (accessed 2026-12-26)
- File: b-pa25.txt

**Fact:** State payment to the school loan bond redemption fund, $23,000,000. (Pinpoint: sec 11j)

> Sec. 11j. From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $23,000,000.00 for 2026-2027 for payments to the school loan bond redemption fund

**Fact:** One-time infrastructure grants, estimated $50,000,000. (Pinpoint: sec 12e(1))

> Sec. 12e. (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount estimated at $50,000,000.00 for grants to districts and intermediate districts for infrastructure needs, including, but not limited to, demolition of vacant buildings as described in this section.

## 10. Charters (public school academies)

### B65. MCL 380.503: academy status and taxes

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-503 (accessed 2026-12-26)
- File: b-mcl-380-503.txt

**Fact:** An academy may not levy any tax and is exempt from taxation. (Pinpoint: sec 503)

> A public school academy may not levy ad valorem property taxes or another tax for any purpose.

> A public school academy is exempt from all taxation

### B66. MCL 380.502: authorizer fee cap

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-502 (accessed 2026-12-26)
- File: b-mcl-380-502.txt

**Fact:** Authorizing body fee capped at 3 percent of total state school aid received. (Pinpoint: sec 502(6))

> (6) An authorizing body shall not charge a fee, or require reimbursement of expenses, for considering an application for a contract, for issuing a contract, or for providing oversight of a contract for a public school academy in an amount that exceeds a combined total of 3% of the total state school aid received by the public school academy in the school year in which the fees or expenses are charged.

### B67. MCL 380.552: cyber schools of excellence

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-552 (accessed 2026-12-26)
- File: b-mcl-380-552.txt

**Fact:** Limit on cyber school contracts and enrollment. (Pinpoint: sec 552(2))

> The combined total number of contracts issued by all statewide authorizing bodies under this subsection for schools of excellence that are cyber schools shall not exceed 15.

> not more than 10,000 pupils in membership for the third and subsequent school years

### B68. MCL 380.553a: cyber school definition

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-553a (accessed 2026-12-26)
- File: b-mcl-380-553a.txt

**Fact:** Definition of cyber school rules. (Pinpoint: sec 553a(1))

> A cyber school shall provide full-time instruction to pupils through online learning or otherwise on a computer or other technology, and this instruction and learning may occur remote from a school facility.

Formula treatment and no local levy: see B-entry "SFA: School funding basics" (section 4). Its counts: 288 operating charter schools as of FY 2025-26, more than 155,000 pupils, or 11%.

## 11. Detroit

### B69. MCL 380.12b: qualifying school district and community district

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-12b (accessed 2026-12-26)
- File: b-mcl-380-12b.txt

**Fact:** The old district keeps a limited identity to repay debt. (Pinpoint: sec 12b(2))

> shall retain a limited separate identity as a school district and the territory of the qualifying school district shall continue as a separate taxing unit only for the limited public purposes of the repayment of the debt until the debt is retired

**Fact:** Added by 2016 PA 192 (eff. June 21, 2016). (Pinpoint: History line)

> Add. 2016, Act 192

### B70. MCL 380.386: no community district operating levy while another district levies

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-386 (accessed 2026-12-26)
- File: b-mcl-380-386.txt

**Fact:** The community district may not levy the school operating tax while another district is authorized to. (Pinpoint: sec 386)

> If another school district is authorized to levy a school operating tax under section 1211 within the geographic boundaries of the community district during a tax year, the community district shall not levy a school operating tax under section 1211 during that tax year.

### B71. 2016 PA 192 (HB 5384)

- Type: public act
- Issuer: Michigan Legislature
- Date: June 21, 2016
- URL: https://www.legislature.mi.gov/documents/2015-2016/publicact/htm/2016-PA-0192.htm (accessed 2026-12-26)
- File: b-pa192.txt

**Fact:** PA 192 enacted section 12b. (Pinpoint: sec 12b)

> Sec. 12b. (1) Beginning on the effective date of the amendatory act that added this section, if a school district is or becomes a qualifying school district, the school district shall lose its organization and be dissolved as provided in this section.

### B72. SFA bill analysis, HB 5384 (H-1, as passed by the House; not the final version)

- Type: agency document
- Issuer: Senate Fiscal Agency
- Date: 2016
- URL: https://www.legislature.mi.gov/documents/2015-2016/billanalysis/Senate/pdf/2015-SFA-5384-F.pdf (accessed 2026-12-26)
- File: b-sfa-5384f.txt

**Fact:** Estimated state cost about $71.0 million a year and legacy operating debt $467.0 million (estimates at the time). (Pinpoint: fiscal impact)

> would be roughly $71.0 million

> The existing debt is estimated by the Department of Treasury to total $467.0 million

### B73. MCL 12.262: community district education trust fund

- Type: statute
- Issuer: Michigan Legislature
- Date: as amended by 2026 PA 92, eff. Sept. 21, 2026
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-12-262 (accessed 2026-12-26)
- File: b-mcl-12-262.txt

**Fact:** Trust fund money offsets the lack of local operating revenue in a community district. (Pinpoint: sec 12(5))

> offset, directly or indirectly, the absence of local school operating revenue in a community district

**Fact:** Funding from tobacco settlement: $72,000,000 a year, $617,000,000 maximum. (Pinpoint: sec 12(6))

> (6) Subject to the limitation in this subsection and except as otherwise provided under subsection (7), beginning in fiscal year 2017 and each fiscal year thereafter, $72,000,000.00 of the tobacco settlement revenue received by this state that is not considered a TSR as that term is defined under the Michigan tobacco settlement finance authority act, 2005 PA 226, MCL 129.261 to 129.279, must be deposited into the community district education trust fund to be used only as provided in subsection (5).

> The total amount deposited into the community district education trust fund pursuant to this subsection must not exceed $617,000,000.00.

**Fact:** 2026 PA 92 ends the fund after Sept. 30, 2026. (Pinpoint: sec 12(7))

> After September 30, 2026, no money may be appropriated to or expended from the community district education trust fund. Any money remaining in the community district education trust fund on or after October 1, 2026 is transferred to and deposited in the state school aid fund.

### B74. 2026 PA 25: sections 22a and 22b, Detroit provisions

- Type: public act
- Issuer: Michigan Legislature
- Date: July 21, 2026
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm (accessed 2026-12-26)
- File: b-pa25.txt

**Fact:** $124,000,000 one-time allocation for 2025-2026 only. (Pinpoint: sec 22b(1))

> there is allocated for 2025-2026 only an amount not to exceed $124,000,000.00 from the state school aid fund

**Fact:** Intent language (not operative). (Pinpoint: sec 22a(2)(a) and 22b(2))

> Beginning with the fiscal year ending September 30, 2027, it is the intent of the legislature that the previous sentence no longer applies

**Fact:** Operative presumptions from FY 2026-27 for a qualifying district with a qualified debt agreement. Read the full subsection before use. (Pinpoint: sec 22a/22b)

> Beginning with the fiscal year ending September 30, 2027, for a qualifying school district that has entered into a qualified debt agreement, all of the following apply: (i) The qualifying school district is presumed to have paid the unpaid obligations of the qualifying school district under the qualified debt agreement and repaid all outstanding operating obligations of the qualifying school district. (ii) Section 386 of the revised school code, MCL 380.386, is presumed to no longer apply to the community district. (iii) The qualifying school district is presumed, after payment under subdivision (a), to have remitted to the community district any remaining money in any revenue fund established under the qualified debt agreement.

### B75. DPSCD v Department of Treasury, Docket No. 379565 (published)

- Type: court opinion
- Issuer: Michigan Court of Appeals
- Date: June 24, 2026
- URL: https://www.courts.michigan.gov/siteassets/case-documents/uploads/OPINIONS/FINAL/COA/20260624_C379565_33_379565.opn.pdf (accessed 2026-12-26)
- File: b-coa-379565.txt

**Fact:** Holding: DPS cannot keep levying the operating tax once the emergency loan is repaid. Whether a further appeal was filed was not checked. (Pinpoint: Conclusion, p. 11)

> The trial court correctly concluded that DPS cannot continue to levy the operating tax under MCL 380.12b and MCL 380.1211 once DPS repays its emergency loan. Therefore, the Treasury was entitled to summary disposition under MCR 2.116(C)(10), and we affirm.

**Fact:** While DPS levies operating taxes, the new district may not, and the state pays the full allowance. (Pinpoint: p. 3)

> While DPS levies operating taxes, the New District is not permitted to levy operating taxes.

### B76. BridgeDetroit: old district pays off operating debt (secondary)

- Type: secondary
- Issuer: BridgeDetroit
- Date: November 2026
- URL: https://www.bridgedetroit.com/old-detroit-school-district-pays-off-decade-long-operating-debt-as-board-transfers-millage-remaining-liability/ (accessed 2026-12-26)
- File: b-bd-paid.txt

**Fact:** Operating debt repaid; levy by the community district starts next July, through 2045. (Pinpoint: body)

> Superintendent Nikolai Vitti on Tuesday announced that the operating debt held by Detroit Public Schools for the last decade has been paid off.

> authorized a summer tax levy beginning next July

**Fact:** Capital debt remains, $1.5 billion as of July, expected repaid in 2040. (Pinpoint: body)

> However, DPS still has capital debt. As of July, the total is $1.5 billion.

> expected to be fully repaid in 2040

### B77. Chalkbeat Detroit: millage result (secondary)

- Type: secondary
- Issuer: Chalkbeat
- Date: August 2026
- URL: https://www.chalkbeat.org/detroit/2026/08/04/dpscd-operating-millage-proposal-raises-critical-revenue-for-students/ (accessed 2026-12-26)
- File: b-ck-aug.txt

**Fact:** Voters approved the community district operating millage with 81%. (Pinpoint: body)

> Of the 97,205 people who voted, 81% of them OK’d the proposal

## 12. NCES revenue shares (FY 2024)

### B78. NCES 2026-008: Revenues and Expenditures for Public Elementary and Secondary Education, FY 2024

- Type: agency document
- Issuer: National Center for Education Statistics
- Date: May 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf (accessed 2026-12-26)
- File: b-nces-2026008.txt

**Fact:** Table 1 (thousands): Michigan total 30,397,642; local 9,183,418; state 17,775,309; federal 3,438,915. Calculation: state 58.5%, local 30.2%, federal 11.3%. (Pinpoint: table 1)

> Michigan 30,397,642 9,183,418 17,775,309 3,438,915

**Fact:** Table 1, U.S. Calculation: state 45.8%, local 42.5%, federal 11.7%. (Pinpoint: table 1)

> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060

**Fact:** Table 2 per pupil revenue. (Pinpoint: table 2)

> Michigan 19,676 20,829

> United States3 $20,273 $20,548

**Fact:** Table 4 membership and current expenditure per pupil. Calculation from table 1 and membership 1,425,934: Michigan local $6,440, state $12,465, federal $2,412 per pupil; U.S. (49,286,224) local $8,954, state $9,651, federal $2,460. (Pinpoint: table 4)

> Michigan 1,425,934 17,110

> United States6 49,286,224 $17,644

**Fact:** Local revenue includes intermediate revenue. (Pinpoint: table footnote)

> Local revenues include intermediate revenues from education agencies with fundraising capabilities that operate between the state and local government levels.

### B79. NCES F-33 Data Users Guide

- Type: agency document
- Issuer: NCES
- Date: current guide
- URL: https://nces.ed.gov/ccd/pdf/School_District_Finance_Survey_F33_Data_Users_Guide.pdf (accessed 2026-12-26)
- File: b-nces-f33guide.txt

**Fact:** General rule for classing taxes as state or local. No Michigan-specific classification found. (Pinpoint: classification of revenues)

> NCES classifies tax revenues as being from local or state sources, as identified by each state submitting data. The Census Bureau classification of tax revenues as local or state depends on which government imposed, collected, and distributed the tax revenue.

### B80. NCES Digest table 235.20 (FY 2022-23), check

- Type: agency document
- Issuer: NCES
- Date: Digest 2025
- URL: https://nces.ed.gov/programs/digest/d25/tables/dt25_235.20.asp (accessed 2026-12-26)
- File: b-nces-235-20.txt

**Fact:** Michigan row, 2022-23. (Pinpoint: table 235.20)

> Michigan | 28,912,666 | 4,095,282 | 2,856 | 14.2 | 16,388,193 | 56.7 | 8,429,191 | 29.2 | 6,854,405 | 23.7 | 1,123,135 | 3.9 | 451,651 | 1.6

### B81. USAFacts: Michigan school funding (secondary check)

- Type: secondary
- Issuer: USAFacts
- Date: updated September 30, 2026
- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/michigan/ (accessed 2026-12-26)
- File: b-usafacts.txt

**Fact:** Matches NCES FY 2024 shares. (Pinpoint: body)

> In the 2023–2024 school year, the most recent year of available data, about 58.5% of Michigan public school funding came from state sources. Another 30.2% came through local programs, and the federal government provided the remaining 11.3%. Altogether, public schools in Michigan received $30.4 billion in funding, or $21,300 per student.

## 13. "Invest in MI Kids" surcharge petition

### B82. Bridge Michigan: Group halts tax-the-rich ballot effort (secondary)

- Type: secondary
- Issuer: Bridge Michigan
- Date: March 12, 2026
- URL: https://bridgemi.com/michigan-education-watch/group-halts-tax-the-rich-ballot-effort-to-raise-funds-for-michigan-schools (accessed 2026-12-26)
- File: b-bridge-petition.txt

**Fact:** The campaign was suspended and aims at 2028. The official status list is on a blocked site; absence from the November 2026 ballot rests on this report and the suspension. (Pinpoint: body)

> announced Thursday that it was suspending its campaign.

> Crow-Hercher said the group had received “nearly 250,000 signatures.” It would have needed 446,198 signatures within 180 days to make the 2026 general election ballot, Bridge previously reported.

> aim for the 2028 ballot

## 14. What to watch

### B83. MCL 18.1367b: revenue estimating conference

- Type: statute
- Issuer: Michigan Legislature
- Date: current text as served 2026-12-26
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-18-1367b (accessed 2026-12-26)
- File: b-mcl-18-1367b.txt

**Fact:** Conferences are held the second week of January and third week of May. (Pinpoint: sec 367b(1))

> A revenue estimating conference shall be held in the second week of January and in the third week in May of each year, and as otherwise provided in this act.

### B84. HFA: May 2026 Consensus Revenue Agreement, final summary

- Type: agency document
- Issuer: House Fiscal Agency
- Date: May 15, 2026
- URL: https://www.house.mi.gov/hfa/PDF/RevenueForecast/CREC_Memo_Final_Summary_May2026.pdf (accessed 2026-12-26)
- File: b-crec-may26.txt

**Fact:** Estimates will be reviewed at the January 2027 conference. (Pinpoint: p. 1)

> These consensus estimates will be reviewed and updated at the January 2027 conference.

**Fact:** School Aid Index estimates for 2026-27 and 2027-28 (forecast, not enacted funding). (Pinpoint: index paragraph)

> The School Aid Index for FY 2026-27 is 1.0334 and FY 2027-28 is 1.0323. The index would equal a 3.3% increase in the foundation allowance in FY 2026-27 and 3.2% increase in FY 2027-28.

### B85. 2026 PA 25: section 51i, weighted special education intent

- Type: public act
- Issuer: Michigan Legislature
- Date: July 21, 2026
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm (accessed 2026-12-26)
- File: b-pa25.txt

**Fact:** Intent (not enacted funding) to begin a weighted special education formula in FY 2027-28. (Pinpoint: sec 51i(1))

> Sec. 51i. (1) It is the intent of the legislature that, beginning in the fiscal year ending September 30, 2028, a weighted special education funding formula begins to be implemented

Other items already sourced above: weights with intent to rise (HFA enacted summary); community district levy from July 2027 (BridgeDetroit); MPSERS payoff (HFA MPSERS). No official 2027-28 budget announcement was searched for beyond these.

## Not found
- MCL section text depositing the real estate transfer tax and liquor excise into the School Aid Fund (HFA statements only).
- NCES or Census document naming how Michigan's State Education Tax, local mills or ISD revenue are classed (general rule only).
- Official, unblocked status page for the Invest in MI Kids petition.
- Official state or district confirmation of the DPS operating debt payoff (secondary report only).
- Official election record for the March 15, 1994 vote (SFA issue paper is the source).
- 2016 PA 194 to 197 not verified.
- A newer NCES year than FY 2024.
- A current-law state program of building aid beyond loans, 11j and one-time 12e grants (not exhaustively searched).

## Conflicts
- FY 2026-27 SAF revenue, both labelled May 2026 consensus: SFA $19,603.1 million; HFA November 2026 $19,647.9 million. Line items differ too (sales 7,967.7 vs 8,044.4).
- Cigarette share: statute 41.62% of the sec 7(1)(a) tax; HFA says about 41.3% of cigarette revenue (and 41.4% elsewhere in the same report). Sales share: 73.3% in one place, 72.9% in another.
- 1993 repeal month: SFA Oct. 1994 paper says August 1993; SFA 1995 reprint says July 1993. Size: "64% or $6.4 billion of $10.0 billion" (basics) vs "nearly $7 billion" (1995).
- HFA SAF-in-postsecondary brief: community colleges FY 2026-27 is $496,663,500 in the table and $496,653,500 in a chart.
- MPSERS payoff: HFA says FY 2033; a Governor's office release seen in search (not saved) said 2030.
- Sec 62(2) appropriates $9,190,000 only for 2024-25 and 2025-26 in its text although the act funds 2026-27 reimbursements; the HFA table still shows $9,190,000. Possible drafting gap.


---

# Michigan, part C: court cases on school funding

Researched 2026-12-26. "p." is the reporter page (the `*N` marks inside quotes are the reporter page breaks as printed). "PDF p." is the page of the saved court PDF, not the slip-opinion page. Each case entry gives votes and later history, then the holding and the funding change.

## Pop-up candidates and timeline

| Case | Use | Reason |
|---|---|---|
| Governor v State Treasurer (Milliken v Green) 1972 / 1973 | pop-up | The 1972 ruling is vacated, but the pair is the equity story and coincides with the 1973 switch to a guaranteed tax base formula (causation shared with the legislature; NCES, secondary). |
| Durant v State Bd of Ed 1985 | timeline | Set the Headlee test; no money moved. |
| Schmidt v Dep't of Education 1992 | timeline (optional) | Set the statewide measuring ratio; no money moved by the opinion. |
| Durant v State 1997 | pop-up | Money damages, settlement money and the special education reimbursement percentages still in section 51c. |
| Council of Organizations v Governor 1997 | pop-up | Restored state aid payments to charter schools. |
| Durant II 1999 / Durant III 2002 | timeline | Struck one funding scheme, upheld its "three-bucket" replacement; changed labels and allocation more than totals. |
| Adair v State 2004, 2010, 2014 | pop-up (2010 only) | 2010 produced section 152a; 2014 left the amount to the Legislature. |
| AFT Michigan v State 2012, 2015, 2016-17 | timeline | Returned withheld employee wages; not a change to school aid. |
| Council of Organizations v State 2020 | timeline (optional) | Equal division let section 152b nonpublic payments proceed (small sum). |
| Gary B. v Whitmer 2020 | pop-up | Settlement led to a $94,400,000 appropriation; no binding precedent. |
| TMCG v State 2021 / 2022 | timeline | Changed how state spending is counted, not what schools are paid. |
| LM v State 2014-15 | timeline | No money; rejected a judicial remedy. |
| Milliken v Bradley II 1977 | pop-up | Required the state to pay half of four Detroit remedial programs. |
| Milliken v Bradley 1974 | drop or one line | No funding effect supported. |
| Macomb ISD v State 2026 | timeline | Upheld a condition on section 31aa money. |
| DPSCD v Dep't of Treasury 2026 | timeline, verify first | Affects Detroit's operating levy; only press sources obtained. |
| N.W. v Whitmer (pending) | mention as pending | No ruling found. |

Shared years: **1997** (Durant v State, July 31; Council of Organizations v Governor, July 30; also the 1997 PA 142 settlement act). **2020** (Gary B.; Council of Organizations v State). **2014** (Adair III; LM v State; AFT COA). **2015** (AFT MSC; LM leave denial). **2021** (TMCG). **2026** (Macomb ISD; DPSCD v Treasury; N.W. filed). **1973** (Green vacated; 1973 PA 101).

### C1. Governor v State Treasurer (known as Milliken v Green), 389 Mich 1 (1972)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: December 29, 1972 (pages 1-68)
- URL: https://static.case.law/mich/389/html/0001-01.html
- Accessed: 2026-12-26
- File: c-green72.txt
- Votes: 4-3 on result. Williams, J., with T. M. Kavanagh, C.J., and Adams and Swainson, JJ. (majority); T. E. Brennan, J., and Black, J., dissenting; T. G. Kavanagh, J., concurring in dismissal.
- Later history: rehearing granted January 30, 1973; opinions VACATED December 14, 1973 (C2). Lead "vacated 1973" confirmed. Never cite as good law.

**Fact:** Majority held the financing system denied equal protection under the state constitution (p. 38)

> We have now held that the basic allocation of funds provided for in the public school financing system as it existed at the commencement of this suit denies the equal protection of the laws.

**Fact:** The order stopped short: a new formula (1972 PA 258) was not before the Court (p. 38)

> However, since that time a wholly new and different allocation formula is on the books, 1972 PA 258. Whether the public school financing system with this as a component still denies equal protection of the laws has not been and is not before us.

**Fact:** Who joined (p. 38)

> T. M. Kavanagh, C. J., and Adams and Swain-son, JJ., concurred with Williams, J.

### C2. Governor v State Treasurer (Milliken v Green, on rehearing), 390 Mich 389 (1973)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: December 14, 1973 (pages 389-409)
- URL: https://static.case.law/mich/390/html/0389-01.html
- Accessed: 2026-12-26
- File: c-green73.txt
- Votes: a court order of dismissal signed by T. M. Kavanagh, C.J., with an attached opinion for "Justices T. G. Kavanagh and Levin concurring". The saved report gives no tally of the other justices. Do not call the attached opinion a majority holding.
- Later history: none found overruling it.

**Fact:** The order (p. 389)

> In the above entitled cause a request of the Governor for the certification of questions pursuant to GCR 1963, 797 having been heretofore granted on order of the Court, the cause is hereby dismissed and the opinions heretofore filed are vacated for the reason that the Court concludes that the request was improvidently granted.

**Fact:** Concurrence: no Fourteenth Amendment claim after Rodriguez (p. 394)

> Accordingly, the certified question raising plaintiffs’ Federal Fourteenth Amendment claim must be answered negatively.

**Fact:** Concurrence: no state equal protection violation shown (p. 408)

> 2. It has not been shown that the Michigan financing system substantially denies students in school districts having relatively low state equalized value per pupil "equal educational opportunity”. Thus, we find no discrimination violative of Michigan’s Equal Protection Clause.

**Fact:** Concurrence: state duty is adequate services, not equality (p. 406)

> All that can properly be expected of the state is that it maintain and support a system of public schools that furnishes adequate educational services to all children.

### C3. NCES, State Public Education Finance Systems: Michigan (Addonizio and Mills)

- Type: secondary (published by NCES). Body: National Center for Education Statistics. Date: undated (describes 1998-99 era)
- URL: https://nces.ed.gov/edfin/pdf/StFinance/Michigan.pdf
- Accessed: 2026-12-26
- File: c-nces.txt

**Fact:** Legislature's response: foundation aid replaced by guaranteed tax base for 1973-74 (PDF p. 1)

> However, by 1973, Michigan’s highest-spending district tripled the per pupil expenditures of the state’s lowest spender. Facing disparities of this magnitude, along with a court challenge of the constitutionality of Michigan’s aid system, the legislature replaced the foundation formula with a guaranteed tax base (GTB) formula, effective for the 1973–74 fiscal year.

The act number 1973 PA 101 appears in a footnote of C2 as a school aid act passed after rehearing was granted; C2 does not say it is the guaranteed-tax-base act. "Bursley Act" is only from a search summary: drop unless separately sourced.

### C4. Durant v State Board of Education (with Waterford School District v State Board of Education), 424 Mich 364 (1985)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: December 30, 1985
- URL: https://static.case.law/mich/424/html/0364-01.html
- Accessed: 2026-12-26
- File: c-durant85.txt
- Votes: Boyle, J., with Ryan, Brickley and Riley, JJ.; Cavanagh, J., in Waterford only (he took no part in Durant). Levin, J., concurred separately with exceptions; Williams, C.J., dissented in part. (The body lists Cavanagh among those concurring without that limit; the syllabus line quoted below limits it.)
- Later history: Durant remanded; led to C7.

**Fact:** Participation (p. 365)

> In an opinion by Justice Boyle, joined by Justices Ryan, Brickley, and Riley and Justice Cavanagh in Waterford only,

**Fact:** Education under art 8 sec 2 and unrestricted aid are outside Headlee sec 29 (p. 378)

> For the reasons which follow, we hold that it was not the intent of the voters to include in § 29 any obligations that may be imposed upon local governmental units by Const 1963, art 8, § 2 and that unrestricted state aid is not funding for an "existing activity or service required of units of Local Government by state law.”

**Fact:** Reporter syllabus: "necessary cost" means net cost the state would incur (syllabus, not opinion text) (p. 366)

> The term "necessary costs” as used in §29 means the net cost of an activity or service provided by a local unit of government, i.e., the actual cost the state would incur were it to provide the service or activity,

**What changed in funding:** nothing directly; the Durant claims went back for fact finding.

### C5. Schmidt v Department of Education, 441 Mich 236 (1992)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: decided 1992 (argued November 7, 1991)
- URL: https://static.case.law/mich/441/html/0236-01.html
- Accessed: 2026-12-26
- File: c-schmidt.txt
- Votes: Boyle, J., with Brickley, Griffin and Mallett, JJ.; Cavanagh, C.J., dissented; Levin, J., with Riley, J., dissented.
- Later history: Durant recomputed under it (see C6).

**Fact:** State share under sec 29 is measured by a statewide-to-local ratio, not district by district (p. 242)

> Because we conclude that the voters intended neither to freeze legislative discretion nor to permit state government full discretion in its allocation of support for mandated activities or services, we hold that the statewide-to-local ratio for calcu*243lating the state’s funding obligation for existing services and activities under § 29 preserves voter intent by securing a minimum funding guarantee while simplifying calculations and avoiding inequitable anomalies.

### C6. Durant v State of Michigan ("Durant I" in later opinions), 456 Mich 175 (1997)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: July 31, 1997
- URL: https://static.case.law/mich/456/html/0175-01.html
- Accessed: 2026-12-26
- File: c-durant97.txt
- Votes: per curiam by Mallett, C.J., Cavanagh, Boyle and Kelly, JJ. Brickley (joined by Riley and Weaver) agreed on parts I-IV and dissented on the damages remedy; Weaver also wrote separately. Remedy: 4-3.
- Later history: implemented by 1997 PA 142 (C9).

**Fact:** Special education: the state-match payment counts as part of the state-financed share (p. 177)

> The state match payment is part of the state-financed proportion of necessary costs. Section 29 requires that the state maintain its proportionate financing for the necessary costs of a state-mandated activity.

**Fact:** Declaratory relief is the normal remedy; money here because of delay (reporter headnote; p. 178)

> 4. In future cases, the correct remedy will typically be limited to a declaratory judgment. However, the defendants’ prolonged recalcitrance in these cases necessitates a substantial recovery aimed at providing taxpayer relief and assisting the districts to recover from the effects of underfunding.

**Fact:** Damages for three years (p. 214)

> We affirm that portion of the Court of Appeals judgment that awards money damages, without interest,45 to plaintiff school districts for the full amount of underfunding to each district during 1991-92, 1992-93, and 1993-94.

**Fact:** Size relative to the Court of Appeals judgment (p. 219)

> It is this tension that has caused us to conclude that we should not affirm the entire judgment of the Court of Appeals that would be approaching $800,000,000.00. Instead, we limit the award to an amount which should be slightly over a quarter of that.

**Fact:** Who formed the remedy majority (p. 221)

> Mallett, C.J., and Cavanagh, Boyle, and Kelly, JJ., concurred.

### C7. Durant v State of Michigan (On Remand) ("Durant II"), 238 Mich App 185 (1999)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Court of Appeals. Date: October 19, 1999
- URL: https://static.case.law/mich-app/238/html/0185-01.html
- Accessed: 2026-12-26
- File: c-durant2.txt
- Votes: per curiam, Griffin, P.J., and Doctoroff and Jansen, JJ.
- Later history: the Legislature re-enacted the scheme as "three buckets"; upheld in C8. Name clash: this is a different "Durant II" from the 1985 decision, so use the year.

**Fact:** 1997 PA 142 and 1998 PA 339 complied with Headlee but violated Proposal A by restricting guaranteed per-pupil funding (p. 191)

> We conclude that the funding scheme employed in 1997 PA 142 and 1998 PA 339 complies with the Headlee Amendment. However, we hold that the per pupil funding guaranteed local and intermediate school districts to reimburse the costs of school operations by Proposal A (art 9, § 11) is constitutionally dedicated solely for reimbursement of general school operating expenses.

**Fact:** Ruling (p. 213)

> For these reasons, we grant summary disposition in favor of plaintiffs with regard to this claim and declare the State School Aid Acts to be unconstitutional as violative of Proposal A.

**Fact:** Money already paid after Durant I, as the court reported it (rounded in the source) (p. 200)

> In 1997 PA 142, the Legislature also included an appropriation of approximately $212 million to pay the Durant I damage award. In addition, the Legislature has paid “in settlement” nearly $632 million to non -Durant school districts.

### C8. Durant v State of Michigan ("Durant III"), 251 Mich App 297 (2002)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Court of Appeals. Date: May 10, 2002
- URL: https://static.case.law/mich-app/251/html/0297-01.html
- Accessed: 2026-12-26
- File: c-durant02.txt
- Votes: opinion of the court with a separate concurrence by Neff, P.J.
- Later history: none found.

**Fact:** The foundation allowance label does not bar using the excess over the 1994-95 guarantee for Headlee costs (p. 308)

> There is nothing in the plain language of art 9, § 11 that would constitutionally preclude the Legislature from establishing a foundation allowance and allocating from this amount an amount sufficient to fund the base level of per pupil funding guaranteed by art 9, § 11 and then pouring the remaining funds allocated to the foundation allowance that exceed the base level of per pupil funding guaranteed by art 9, § 11 into the discretionary use bucket or the Headlee allocation bucket.

**Fact:** Result (p. 310)

> What matters is whether the total appropriation meets or exceeds the minimum funding levels imposed by Proposal A and the Headlee Amendment. 2000 PA 297 achieves that result. It is, therefore, constitutional.

### C9. 1997 PA 142 (Durant settlement amendments to the State School Aid Act)

- Type: public act. Body: Michigan Legislature. Date: immediate effect November 19, 1997 (per MCL history lines)
- URL: https://www.legislature.mi.gov/documents/1997-1998/publicact/htm/1997-PA-0142.htm
- Accessed: 2026-12-26
- File: c-pa142.txt

**Fact:** Plaintiff districts: damages appropriation, from the budget stabilization fund, paid April 15, 1998 (sec. 11e(1))

> Sec. 11e. (1) In addition to any other money appropriated under this act, there is appropriated from the state school aid fund an amount not to exceed $212,000,000.00 for the fiscal year ending September 30, 1998 for paying money damages to districts and intermediate districts who were plaintiffs in the consolidated cases known as Durant v State of Michigan, Michigan supreme court docket no. 104458-104492, and for making other payments required in those consolidated cases. The amount paid to each district or intermediate district under this section shall be the total amount of the damages awarded to the district or intermediate district, as calculated by the department in accordance with the Michigan supreme court's July 31, 1997 opinion in those consolidated cases. The entire amount of this payment shall be paid on April 15, 1998.

**Fact:** Non-plaintiffs: $32,000,000 a year, FY1999 through FY2008 (sec. 11f(1))

> Sec. 11f. (1) In addition to any other money appropriated under this act, there is appropriated from the state school aid fund an amount not to exceed $32,000,000.00 each fiscal year for the fiscal year ending September 30, 1999 and for each succeeding fiscal year through the fiscal year ending September 30, 2008. Payments under this section will cease after September 30, 2008.

**Fact:** Second non-plaintiff stream: $40,000,000 a year through FY2013 (later extended to 2015, C10) (sec. 11g(1))

> Sec. 11g. (1) In addition to the appropriations under section 11f and any other money appropriated under this act, there is appropriated from the state school aid fund an amount not to exceed $40,000,000.00 for the fiscal year ending September 30, 1999 and there is appropriated from the general fund an amount not to exceed $40,000,000.00 for the fiscal year ending September 30, 2000 and for each succeeding fiscal year through the fiscal year ending September 30, 2013. Payments under this section will cease after September 30, 2013.

**Fact:** Special education percentages written into the act

> for payments toward reimbursing districts and intermediate districts for 28.6138% of total approved costs of special education, excluding costs reimbursed under section 53a,

### C10. MCL 388.1611g (Durant settlement payments, final form)

- Type: statute, current compiled text (MCL page: "Complete Through PA 114 of 2026"; history line ends 2026 PA 25 unless noted). Body: Michigan Legislature. Date: current
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1611g
- Accessed: 2026-12-26
- File: c-mcl-11g.txt

**Fact:** Last settlement payments: fiscal 2015 (sec. 11g(1))

> From the appropriation in section 11, there is allocated for this section an amount not to exceed $39,500,000.00 for the fiscal year ending September 30, 2015, after which these payments will cease.

### C11. MCL 388.1651c (special education, Durant)

- Type: statute, current compiled text (MCL page: "Complete Through PA 114 of 2026"; history line ends 2026 PA 25 unless noted). Body: Michigan Legislature. Date: current
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1651c
- Accessed: 2026-12-26
- File: c-mcl-51c.txt

**Fact:** Law in force for 2026-27: estimated $1,141,700,000 to reimburse 28.6138% and 70.4165% (sec. 51c)

> Sec. 51c. As required by the court in the consolidated cases known as Durant v State of Michigan, 456 Mich 175 (1997), from the allocation under section 51a(1), there is allocated for 2025-2026 and for 2026-2027 the amount necessary, estimated at $1,056,400,000.00 for 2025-2026 and $1,141,700,000.00 for 2026-2027, for payments to reimburse districts for 28.6138% of total approved costs of special education excluding costs reimbursed under section 53a, and 70.4165% of total approved costs of special education transportation.

### C12. Council of Organizations and Others for Education About Parochiaid, Inc. v Governor, 455 Mich 557 (1997)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: July 30, 1997
- URL: https://static.case.law/mich/455/html/0557-01.html
- Accessed: 2026-12-26
- File: c-capgov.txt
- Votes: Brickley, J., with Mallett, C.J., Riley and Weaver, JJ.; Cavanagh, J., concurred in part and dissented in part; Mallett, C.J., also wrote a concurrence; Boyle, J., dissented; Kelly, J., took no part.
- Later history: none found overruling it; relied on in C22.

**Fact:** Charter school act constitutional (p. 587)

> We hold that 1993 PA 362 does not violate art 8, § 2 or art 8, § 3 of the Michigan Constitution of 1963.

**Fact:** Funding effect: injunction vacated and Treasury ordered to pay academies (p. 587)

> We remand this case to the trial court for it to vacate its injunction and order the Department of Treasury to make payments to the public school academies that were operating under 1993 PA 362.

### C13. Adair v State of Michigan, 470 Mich 105 (2004)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: June 9, 2004
- URL: https://static.case.law/mich/470/html/0105-01.html
- Accessed: 2026-12-26
- File: c-adair04.txt
- Votes: Taylor, J., with Corrigan, C.J., and Young and Markman, JJ.; Weaver concurred only as to the record-keeping claim; Kelly and Cavanagh dissented in whole or part.
- Later history: remanded record-keeping claim decided in C14.

**Fact:** Most claims barred; record-keeping claim survived (p. 133)

> Except for the record-keeping claim, we affirm the decision of the Court of Appeals, concluding that, except for three activities, the claims presented in the present action are barred by res judicata or release.

**Fact:** Remand of record-keeping claim (p. 133)

> With regard to the record-keeping requirement set forth in MCL 388.1752 and EO 2000-9, we find plaintiffs have sufficiently stated a claim on which relief may be granted.

### C14. Adair v State of Michigan, 486 Mich 468 (2010)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: July 14, 2010
- URL: https://static.case.law/mich/486/html/0468-01.html
- Accessed: 2026-12-26
- File: c-adair10.txt
- Votes: 4-3. Kelly, C.J., with Cavanagh, Weaver and Hathaway, JJ.; Markman, J., dissenting with Corrigan and Young, JJ.
- Later history: C16 limited how underfunding is proved once money is appropriated.

**Fact:** Record-keeping mandate violated Headlee; declaratory judgment affirmed (p. 494)

> The recordkeeping requirements of MCL 388.1752 and EO 2000-9 required an increase in the level of activities or services by plaintiff school districts over what was previously required. Moreover, the increase resulted in increased costs that are more than de minimis. In order to prevail, plaintiffs were not required to show a quantified dollar-amount increase in costs in excess of a de minimis amount. Therefore, the recordkeeping requirements violate the POUM provision of the Michigan Constitution of 1963, at article 9, § 29.

**Fact:** Vote (p. 494)

> Cavanagh, Weaver, and Hathaway, JJ., concurred with Kelly, C.J.

### C15. 2010 PA 217 (first section 152a appropriation)

- Type: public act. Body: Michigan Legislature. Date: 2010, immediate effect
- URL: https://www.legislature.mi.gov/documents/2009-2010/publicact/htm/2010-PA-0217.htm
- Accessed: 2026-12-26
- File: c-pa217.txt

**Fact:** First appropriation: $25,624,500 for 2010-11, expressly because of Adair (sec. 152a(1))

> Sec. 152a. (1) As required by the court in the consolidated cases known as Adair v State of Michigan, Michigan supreme court docket nos. 137424 and 137453, from the state school aid fund money appropriated in section 11 there is allocated for 2010-2011 an amount not to exceed $25,624,500.00 to be used solely for the purpose of paying necessary costs related to the state-mandated collection, maintenance, and reporting of data to this state.

### C16. Adair v State of Michigan, 497 Mich 89 (2014)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: December 22, 2014
- URL: https://static.case.law/mich/497/html/0089-01.html
- Accessed: 2026-12-26
- File: c-adair14.txt
- Votes: Young, C.J., with Markman, Kelly, Zahra, McCormack and Viviano, JJ.; Cavanagh, J., concurred in part and dissented in part.
- Procedural history: this decision reversed in part the Court of Appeals ruling at 302 Mich App 305 (2013). No later Adair ruling found.

**Fact:** Legislature's response as the Court described it (p. 96)

> In response to Adair 7, the Legislature enacted MCL 388.1752a,8 which appropriated about $25 million for the 2010-2011 school year to reimburse local school districts for the cost of the CEPI recordkeeping mandate.

**Fact:** Follow-on amounts (rounded in source) (p. 97)

> For the following school year, 2011-2012, the Legislature appropriated approximately $34 million to cover all of the CEPI record keeping requirements,

**Fact:** Where money was appropriated, plaintiffs must prove the shortfall amount (p. 108)

> we hold that a plaintiff must allege and prove the specific amount of the purported funding shortfall in order to establish the “extent of the harm” caused by the Legislature’s inadequate funding.

**Fact:** Result (p. 111)

> Thus, we reverse the judgment of the Court of Appeals in part and reinstate the special master’s order of involuntary dismissal.

### C17. MCL 388.1752a (section 152a in force)

- Type: statute, current compiled text (MCL page: "Complete Through PA 114 of 2026"; history line ends 2026 PA 25 unless noted). Body: Michigan Legislature. Date: current
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1752a
- Accessed: 2026-12-26
- File: c-mcl-152a.txt

**Fact:** 2026-27: up to $41,000,500 (sec. 152a(1))

> Sec. 152a. (1) As required by the court in the consolidated cases known as Adair v State of Michigan, 486 Mich 468 (2010), from the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $41,000,500.00 to be used solely for the purpose of paying necessary costs related to the state-mandated collection, maintenance, and reporting of data to this state.

### C18. AFT Michigan v State of Michigan (2010 PA 75, 3% contributions), 297 Mich App 597 (2012)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Court of Appeals. Date: August 16, 2012
- URL: https://static.case.law/mich-app/297/html/0597-01.html
- Accessed: 2026-12-26
- File: c-aft12.txt
- Votes: Shapiro, P.J., and Beckering, J.; Saad, J., concurred in part and dissented in part.
- Later history: vacated and remanded by the Supreme Court, 498 Mich 851 (2015); reissued in substance in C20.

**Fact:** 3% mandatory contribution held invalid (p. 604)

> We conclude that MCL 38.1343e violates multiple constitutional rights set forth in both the United States and Michigan Constitutions and is therefore invalid.

### C19. AFT Michigan v State of Michigan (2012 PA 300), 497 Mich 197 (2015)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Supreme Court. Date: April 8, 2015
- URL: https://static.case.law/mich/497/html/0197-01.html
- Accessed: 2026-12-26
- File: c-aft15.txt
- Votes: Markman, J., with Young, C.J., and Kelly, Zahra, McCormack and Viviano, JJ.; Bernstein, J., took no part.
- Later history: none found.

**Fact:** Voluntary-contribution replacement upheld (p. 201)

> we hold that the act does not violate any provision of either the Michigan or the United States Constitution.

### C20. AFT Michigan v State of Michigan (on remand), 315 Mich App 602 (2016)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Court of Appeals. Date: June 7, 2016
- URL: https://static.case.law/mich-app/315/html/0602-01.html
- Accessed: 2026-12-26
- File: c-aft16.txt
- Votes: 2-1; Saad, J., concurred in part and dissented in part.
- Later history: affirmed or left in place by Supreme Court action of December 20, 2017 (order text not obtained; see C21).

**Fact:** Money at stake (p. 612)

> It is undisputed that during the mandatory period, 3% of public school employees’ contracted-for wages were withheld by their employers. Those wages, totaling more than $550 million, are being held in escrow pending a final determination in this case.

**Fact:** Holding (p. 628)

> We conclude that 2010 PA 75, as it existed from its effective date until the effective date of 2012 PA 300, was unconstitutional because it violated

### C21. WKAR, "School Employees Win Long Fought Victory Over State"

- Type: secondary (press). Body: WKAR / Michigan Public Radio. Date: December 20, 2017
- URL: https://www.wkar.org/politics-government/2017-12-20/school-employees-win-long-fought-victory-over-state
- Accessed: 2026-12-26
- File: c-wkar.txt

**Fact:** Supreme Court ordered the money returned (secondary)

> Michigan Public Radio’s Cheyna Roth explains the Michigan Supreme Court announced the state has to give back 550 million dollars to school employees.

**Fact:** No state budget effect, per the Governor's office (secondary)

> Governor Rick Snyder’s office says the money has been held in escrow so it won’t have an impact on the state budget.

### C22. Taxpayers for Michigan Constitutional Government v State of Michigan, 508 Mich 48 (2021)

- Type: court opinion (official slip opinion; reporter cite 508 Mich 48 is as printed in C24). Body: Michigan Supreme Court. Date: July 28, 2021
- URL: https://www.courts.michigan.gov/4a4b6a/siteassets/case-documents/uploads/opinions/final/sct/160658_201_01.pdf
- Accessed: 2026-12-26
- File: c-tmcg21.txt
- Votes: Cavanagh, J., with McCormack, C.J., Bernstein, Clement (except Part VIII) and Welch, JJ.; Viviano, J., with Zahra, J., concurring in part and dissenting in part (would count all charter funding); Clement, J., separately on mandamus.
- Later history: remand decided in C24. No later Supreme Court order found.

**Fact:** Proposal A payments and section 29 mandate funding both count toward the section 30 share (PDF p. 36)

> We hold that Proposal A payments to school districts and § 29 state spending to fund state-mandated local services and activities are both properly counted in the calculation of “total state spending to all units of Local Government” under § 30 of the Headlee Amendment.

**Fact:** Charters are not themselves political subdivisions; remand (PDF p. 36)

> We further hold that PSAs themselves are not political subdivisions of the state for purposes of the Headlee Amendment.

**Fact:** Vote lines in syllabus (syllabus; PDF p. 2)

> In an opinion by Justice CAVANAGH, joined by Chief Justice MCCORMACK and Justices BERNSTEIN, CLEMENT (except as to Part VIII), and WELCH, the Supreme Court held:

C23 is intentionally unused.

### C24. Taxpayers for Michigan Constitutional Government v State of Michigan (On Remand), Docket No. 334663

- Type: court opinion (official copy; marked "For Publication", reporter cite not seen). Body: Michigan Court of Appeals. Date: December 22, 2022
- URL: https://www.courts.michigan.gov/siteassets/case-documents/uploads/OPINIONS/FINAL/COA/20221222_C334663_242_334663O.OPN.PDF
- Accessed: 2026-12-26
- File: c-tmcg22.txt
- Votes: Borrello, P.J.; signed by Borrello and Gadola. The panel also included Shapiro, J.; his signature or separate opinion does not appear in the saved PDF.
- Later history: none found through 2026-12-26 (searched courts.michigan.gov).

**Fact:** Charter funding through school district, ISD or (non-Bay Mills) community college authorizers counts (PDF p. 2)

> We hold that state funding to PSAs authorized by a school district, an ISD, or a community college other than the Bay Mills Community College must be counted as state spending to a unit of local government for purposes of § 30 of the Headlee Amendment.

**What changed in funding:** nothing found. The rulings concern how state spending is classified for the section 30 share; no appropriation or payment change was found.

### C25. LM v State of Michigan (the Highland Park "right to read" case, filed as S.S. v State), 307 Mich App 685 (2014)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Michigan Court of Appeals. Date: November 6, 2014
- URL: https://static.case.law/mich-app/307/html/0685-01.html
- Accessed: 2026-12-26
- File: c-lm.txt
- Votes: 2-1. Jansen, J., with Murray, P.J. (who also concurred separately); Shapiro, J., dissented.
- Name: the lead "S.S. v State" is the same suit; the reporter caption is LM v State.
- Later history: Michigan Supreme Court denied leave in September 2015 (C26, secondary). Order text not obtained.

**Fact:** Reversed; judgment for state and district defendants (p. 690)

> We reverse and remand for entry of judgment in favor of the state and district defendants.

**Fact:** No claim directly under the Constitution (p. 697)

> We conclude that plaintiffs have not stated a claim or cause of action arising directly under the Michigan Constitution.

**Fact:** Reading-remediation statute not enforceable by courts (p. 704)

> we conclude that enforcement of this provision is not a matter for the courts

### C26. ACLU of Michigan statement on the leave denial

- Type: secondary (party press release). Body: ACLU of Michigan. Date: September 2015
- URL: https://www.aclumich.org/en/press-releases/aclu-michigan-executive-director-decries-state-supreme-court-refusal-hear-right-read
- Accessed: 2026-12-26
- File: c-aclu.txt

**Fact:** Leave refused

> Today the state Supreme Court refused to hear a case that ruled against children whose schools have failed to teach them to read.

**What changed in funding:** nothing.

### C27. Gary B. v Whitmer, 957 F3d 616 (CA6 2020), panel opinion, Nos. 18-1855/1871

- Type: court opinion (official slip; cite 957 F3d 616 as printed in 2023 PA 103). Body: U.S. Court of Appeals, Sixth Circuit. Date: April 23, 2020
- URL: https://www.opn.ca6.uscourts.gov/opinions.pdf/20a0124p-06.pdf
- Accessed: 2026-12-26
- File: c-garyb.txt
- Votes: Clay, J., with Stranch, J.; Murphy, J., dissenting. 2-1.
- Later history: VACATED May 19, 2020 (C28); appeal dismissed June 2020 after settlement (secondary, C31). Not precedent.

**Fact:** Panel: fundamental right to a basic minimum education (vacated) (PDF p. 50)

> We hold, therefore, that the right to a basic minimum education—one that can plausibly impart literacy—is “implicit in the concept of ordered liberty.”

**Fact:** Disposition (vacated) (PDF p. 61)

> The district court’s order is affirmed in part and reversed in part, and the case is remanded for further proceedings consistent with this opinion.

### C28. Gary B. v Whitmer, en banc order, Nos. 18-1855/1871

- Type: court order (official). Body: Sixth Circuit, en banc. Date: May 19, 2020
- URL: https://www.opn.ca6.uscourts.gov/opinions.pdf/20a0157p-06.pdf
- Accessed: 2026-12-26
- File: c-gb-0157p.txt

**Fact:** Panel decision vacated (PDF p. 2)

> Accordingly, it is ORDERED, that the previous decision and judgment of this court are vacated, the mandates are stayed, and these cases are restored to the docket as pending appeals.

### C29. Bridge Michigan on the settlement

- Type: secondary (press). Body: Bridge Michigan. Date: May 2020
- URL: https://bridgemi.com/talent-education/michigan-settles-detroit-schools-lawsuit-acknowledges-right-literacy/
- Accessed: 2026-12-26
- File: c-bridge.txt

**Fact:** Terms: $3 million immediately (secondary)

> As part of the settlement, announced Thursday, the state agreed to pay $3 million to seven student plaintiffs and the Detroit Public Schools Community District to fund school literacy programs.

**Fact:** Terms: Governor to propose $94.4 million (secondary)

> The settlement requires the Democratic governor to propose legislation that would provide that money to the biggest school district in the state.

### C30. 2023 PA 103, section 11v (Detroit literacy settlement appropriation)

- Type: public act. Body: Michigan Legislature. Date: 2023
- URL: https://www.legislature.mi.gov/documents/2023-2024/publicact/htm/2023-PA-0103.htm
- Accessed: 2026-12-26
- File: c-pa103.txt
- MCL 388.1611v is now shown "Repealed. 2024, Act 120, Eff. Oct. 1, 2024" (c-mcl11v.txt); this is the removal of a one-year section, not evidence the money was taken back.

**Fact:** $94,400,000 for 2022-2023 only (sec. 11v(1))

> Sec. 11v. (1) From the state school aid fund money appropriated in section 11, there is allocated for 2022-2023 only $94,400,000.00 to a community district that was created as described under section 383 of the revised school code, MCL 380.383.

**Fact:** Use restricted to the settlement (sec. 11v(2))

> Funds under this section must be used only as described in section I of the settlement agreement entered in the case of Gary B. v Whitmer, 957 F3d 616 (CA 6, 2020).

### C31. Harvard Youth Law Lab, Michigan page

- Type: secondary. Body: Harvard Law School. Date: undated; page footer 2024, content runs to August 2026
- URL: https://ylab.law.harvard.edu/michigan/
- Accessed: 2026-12-26
- File: c-ylab.txt

**Fact:** Dismissal in June 2020 (secondary; the dismissal order was not obtained)

> In the meantime, the Plaintiffs had settled the case with Governor Whitmer, the main defendant. Under the terms of the settlement, the governor committed to immediately provide the Detroit schools an additional $3 million for literacy education, seek a further $97 million appropriation from the legislature and establish two advisory panels to consider literacy needs of students in Detroit and throughout the state. Plaintiffs then informed the Court of the settlement and said that the case was now moot and should be dismissed. Certain other defendants and the legislative leaders sought to continue the case, but in June 2020 the Sixth Circuit issued a ruling that accepted the plaintiffs’ position and dismissed the case.

### C32. Council of Organizations and Others for Education About Parochiaid v State of Michigan, Docket No. 158751 (section 152b)

- Type: court opinion (official; reporter cite not seen). Body: Michigan Supreme Court. Date: December 28, 2020
- URL: https://www.courts.michigan.gov/4a4dc3/siteassets/case-documents/opinions-orders/msc-term-opinions-(manually-curated)/20-21/158751.pdf
- Accessed: 2026-12-26
- File: c-cape20.txt
- Votes: equally divided 3-3; no majority. Markman, Zahra, Viviano for affirmance; Cavanagh, McCormack, Bernstein for reversal; Clement did not participate.
- Procedure: Court of Claims (2018) enjoined the statute; Court of Appeals reversed, 326 Mich App 124 (2018), with a three-part test and remand; that judgment stands.
- Later history: none found. A separate 2018 denial of leave appears as 501 Mich 1015.

**Fact:** Result (PDF p. 2)

> The judgment of the Court of Appeals was affirmed by equal division.

**Fact:** What the Court of Appeals had held (PDF p. 2)

> did not violate Const 1963, art 8, § 2 to the extent that a reimbursed mandate satisfies a three-part test.

### C33. MCL 388.1752b (section 152b in force)

- Type: statute, current compiled text (MCL page: "Complete Through PA 114 of 2026"; history line ends 2026 PA 25 unless noted). Body: Michigan Legislature. Date: current
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1752b
- Accessed: 2026-12-26
- File: c-mcl-152b.txt

**Fact:** 2026-27: up to $1,000,000 general fund (sec. 152b(1))

> Sec. 152b. (1) From the general fund money appropriated under section 11, there is allocated an amount not to exceed $1,000,000.00 for 2026-2027 to reimburse actual costs incurred by nonpublic schools in complying with a health, safety, or welfare requirement mandated by a law or administrative rule of this state.

### C34. Milliken v Bradley ("Milliken I"), 418 US 717 (1974)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Supreme Court of the United States. Date: July 25, 1974
- URL: https://static.case.law/us/418/html/0717-01.html
- Accessed: 2026-12-26
- File: c-bradley74.txt
- Votes: opinion of the Court by Burger, C.J.; Stewart concurred; dissents filed by Douglas, White and Marshall (as recited in footnote 2 of C35). Numerical tally not quoted.

**Fact:** Interdistrict remedy reversed (p. 753)

> Accordingly, the judgment of the Court of Appeals is reversed and the case is remanded for further proceedings consistent with this opinion leading to prompt formulation of a decree directed to eliminating the segregation found to exist in Detroit city schools,

**What changed in funding:** nothing supported. Recommend dropping or using one line of background.

### C35. Milliken v Bradley ("Milliken II"), 433 US 267 (1977)

- Type: court opinion (Caselaw Access Project; authoritative). Body: Supreme Court of the United States. Date: June 27, 1977
- URL: https://static.case.law/us/433/html/0267-01.html
- Accessed: 2026-12-26
- File: c-bradley77.txt
- Votes: Burger, C.J., for the Court, joined by Brennan, Stewart, White, Marshall, Blackmun, Rehnquist and Stevens; Marshall concurred; Powell concurred in the judgment.

**Fact:** State share of remedial programs allowed despite the Eleventh Amendment (p. 289)

> The decree to share the future costs of educational components in this case fits squarely within the prospective-compliance exception reaffirmed by Edelman.

**Fact:** Holding (p. 290)

> We therefore hold that such prospective relief is not barred by the Eleventh Amendment.

**Fact:** Amount, as Powell, J., reported it (concurrence in judgment) (p. 293)

> It has been ordered to pay about $5,800,000 to the Detroit School Board. This is one-half the estimated “excess cost” of 4 of the 11 educational components *294included in the desegregation decree: remedial reading, in-service training of teachers, testing, and counseling.

### C36. Macomb Intermediate School District v State of Michigan, Docket No. 378748

- Type: court opinion (published; copy from State Bar of Michigan site; courts.michigan.gov copy not located). Body: Michigan Court of Appeals (Young, J., Korobkin, P.J., Bazzi, J.). Date: April 10, 2026
- URL: https://www.michbar.org/Portals/0/opinions/appeals/2026/041026/85532.pdf
- Accessed: 2026-12-26
- File: c-macomb-coa.txt
- Votes: unanimous three-judge panel.
- Later history: Supreme Court denied leave June 18, 2026 (C38, secondary). Lead "June 2026 denial" confirmed only by secondary sources.

**Fact:** Waiver condition constitutional (PDF p. 15)

> Finding no constitutional infirmity with the privilege waiver, we affirm the Court of Claims opinion and order granting defendants’ motion for summary disposition and denying plaintiffs’ motion for summary disposition.

**Fact:** Acts at issue: 2025 PA 15 added the waiver (PDF p. 3)

> 10. The Governor signed SB 166 into law on October 7, 2025, where it was designated as Public Act 15 of 2025, and Section 31aa of 2025 PA 15 was codified as MCL 388.1631aa.

### C37. 2025 PA 15, section 31aa (the version litigated)

- Type: public act. Body: Michigan Legislature. Date: October 7, 2025
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2025-PA-0015.htm
- Accessed: 2026-12-26
- File: c-pa15.txt

**Fact:** 2025-26 money (sec. 31aa(1))

> Sec. 31aa. (1) From the state school aid fund money appropriated in section 11, there is allocated $300,000,000.00 for 2025-2026 only, and from the general fund money appropriated in section 11, there is allocated $21,000,000.00 for 2025-2026 only, to support school safety and mental health.

**Fact:** Old condition: waiver of "any privilege" for all section 31aa money (sec. 31aa(9))

> (9) To receive funding under this section, a district, an intermediate district, a nonpublic school, or the Michigan Schools for the Deaf and Blind must agree to be subject to a comprehensive investigation, must affirmatively agree to waive any privilege that may otherwise protect information from disclosure in the event of a mass casualty event, and must agree to comply with a comprehensive investigation.

### C38. Thrun Law Firm, "Section 31aa Update: The Saga Continues"

- Type: secondary (law firm). Body: Thrun Law Firm. Date: 2026 (after July 2026)
- URL: https://www.thrunlaw.com/news/section-31aa-update-the-saga-continues/
- Accessed: 2026-12-26
- File: c-thrun.txt

**Fact:** Leave denied

> On June 18, 2026, the Michigan Supreme Court denied the Michigan school plaintiffs’ application for leave to appeal the Michigan Court of Appeals’ April 10, 2026, decision. Because the Supreme Court declined review, the Court of Appeals’ decision is final.

**Fact:** Federal challenge still pending when written

> Importantly, the Supreme Court’s order does not resolve the separate federal constitutional challenge to Section 31aa pending in the U.S. District Court for the Eastern District of Michigan. The federal case was paused while the state-court litigation proceeded. Following the Supreme Court’s recent order in the state case, the parties to the federal case filed status reports, and school official plaintiffs have argued that the federal court should now address their federal constitutional claims.

### C39. MCL 388.1631aa (section 31aa as amended by 2026 PA 25)

- Type: statute, current compiled text (MCL page: "Complete Through PA 114 of 2026"; history line ends 2026 PA 25 unless noted). Body: Michigan Legislature. Date: current
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1631aa
- Accessed: 2026-12-26
- File: c-mcl-31aa.txt

**Fact:** 2026-27: $300,000,000 school aid fund plus $10,000,000 general fund (sec. 31aa(1))

> Sec. 31aa. (1) From the state school aid fund money appropriated in section 11, there is allocated $300,000,000.00 for 2026-2027 only, and from the general fund money appropriated in section 11, there is allocated $10,000,000.00 for 2026-2027 only, to support school safety and mental health.

**Fact:** Condition now attaches only to the safety money (subsection 3) and only to privileges held by the recipient (sec. 31aa(6))

> (6) To receive funding under subsection (3), a district, an intermediate district, a nonpublic school, or the Michigan Schools for the Deaf and Blind must agree to be subject to a comprehensive investigation after a mass casualty event, must agree to comply with a comprehensive investigation into the mass casualty event and, for the purpose of that investigation, must affirmatively agree to waive any privilege held by the district, intermediate district, nonpublic school, or Michigan School for the Deaf and Blind that may otherwise protect information from disclosure in the event of a mass casualty event,

### C40. Chalkbeat on DPSCD v Department of Treasury (operating millage)

- Type: secondary (press); Court of Claims ruling; a Court of Appeals decision of June 24, 2026 is reported only in search summaries. Body: Chalkbeat Detroit. Date: March 2, 2026
- URL: https://www.chalkbeat.org/detroit/2026/03/02/detroit-district-loses-fight-to-pay-off-debt-faster-with-operating-tax/
- Accessed: 2026-12-26
- File: c-chalkdebt.txt

**Fact:** Court of Claims ruled against the district (secondary)

> A state judge has ruled against the Detroit school district in its fight with the Michigan Department of Treasury over collecting operating tax revenue.

**Fact:** Effect (secondary)

> That means the Detroit Public Schools Community District will have to ask voters to allow it to collect a local operating millage, which has been collected by Detroit Public Schools. DPSCD also will lose some state funding.

Do not publish without the opinions: not opened.

## Pending suits (as of 2026-12-26)

### C41. N.W. v Whitmer (Detroit students; adequacy and equity; state constitution)

- Type: secondary. Body: Harvard Youth Law Lab (same page as C31). Date: complaint August 2026 per page
- URL: https://ylab.law.harvard.edu/michigan/
- Accessed: 2026-12-26
- File: c-ylab.txt
- Courts: Wayne County Circuit Court, with a parallel Court of Claims filing. No docket number or ruling found.

**Fact:** Filing and claims

> In August, 2026, several parents of students attending the Detroit Public Schools filed a class action complaint in Wayne County Circuit court alleging violations of the Equal Protection, Due Process and Right to Education clauses of the Michigan State Constitution.

**Fact:** Status on the page

> Although the Plaintiffs have filed a parallel case in the Court of Claims, Defendants argue that because of procedural deficiencies in the Court of Claims filing, both of these actions should be dismissed. Plaintiffs have vigorously denied all of these claims and the motion is now before the Circuit Court for decision.

### C42. Chalkbeat, Detroit equitable-funding lawsuit

- Type: secondary (press). Body: Chalkbeat Detroit. Date: May 5, 2026
- URL: https://www.chalkbeat.org/detroit/2026/05/05/dpscd-should-get-increased-funding-according-to-lawsuit-against-michigan/
- Accessed: 2026-12-26
- File: c-chalk0505.txt

**Fact:** Filed in April in state court (the Lab page says August: see Conflicts)

> The lawsuit, filed in April in state court, seeks to require the state to increase funding to the Detroit Public Schools Community District and to eliminate debt incurred by the city’s school system while it was under state control.

Also pending: the federal challenge to section 31aa (C38). The complaint found by search is Devault v Michigan Department of Education, E.D. Mich. No. 2:25-cv-13609-BRM-EAS, filed November 12, 2025 (number from a search summary of a copy on michiganadvance.com, not opened: that site refused an automated request). It attacks a funding condition, not adequacy or equity.

## Search log for pending adequacy, equity and special education suits

All 2026-12-26. Web search (no court docket system was queried).

| Where / terms | Years | Result |
|---|---|---|
| Web: "Michigan 2026 lawsuit school funding adequacy OR special education funding constitutional challenge filed Court of Claims pending" | 2025-26 | Only section 31aa |
| Web: "Michigan 2026 lawsuit special education funding school districts sue state OR federal court special education Headlee underfunding filed 2025 2026" | 2025-26 | No special education funding suit |
| Web: "Michigan lawsuit 2026 school funding inequity adequacy complaint students sue state school aid unconstitutional" | 2026 | N.W. v Whitmer / Mantese suit |
| Web: "N.W. v. Whitmer Detroit students lawsuit Mantese 2026 Court of Claims Wayne County Circuit ruling October November December 2026" | 2026 | No ruling found |
| Web: "Detroit school funding lawsuit judge September October November December 2026 Mantese" | 2026 | No ruling; found DPSCD v Treasury |
| Web, courts.michigan.gov only: "N.W. v Whitmer Court of Claims 2026 opinion and order" (first 10 results) | 2026 | Nothing on the case |
| Web: "Michigan 2026 lawsuit nonpublic OR charter schools school aid act Court of Claims section 152b OR 31aa" | 2026 | Only section 31aa |
| Web: "Devault v. Michigan Department of Education 2:25-cv-13609 motion to dismiss opinion 2026" and "31aa federal court ... August-December 2026" | 2025-26 | No federal ruling found |
| govinfo search API (DEMO_KEY): "collection:USCOURTS 13609 Devault" | all | No relevant hit; other query forms returned 0, so this is weak evidence |

Not searched: Michigan court case-search or e-filing dockets, PACER, the Western District of Michigan by name.

## Not found

- Text of the June 18, 2026 Supreme Court order in Macomb ISD; the September 2015 order in LM v State; the December 20, 2017 order in AFT (tried web search, courts.michigan.gov searches; secondary sources used).
- Sixth Circuit June 2020 dismissal order in Gary B. (tried ca6 opinion-number probing and web search). michiganlawreview.org refused the request (403).
- The signed Gary B. settlement agreement (not searched on blocked state sites; terms come from press).
- A primary source for the Legislature's act responding to Milliken v Green.
- Any Michigan appellate case on school aid proration or on the 18-mill levy (one web search; not an exhaustive search of reporters).
- Any court case on Detroit school debt other than DPSCD v Treasury 2026; its opinions were not opened (findlaw.com refused: 403).
- A Michigan Supreme Court order after the 2022 TMCG remand.
- Any Michigan school funding pop-up from D.R. v Michigan Department of Education (Flint special education): not researched beyond search hits.

## Conflicts

- Durant 1985: the body says Cavanagh concurred with Boyle; the syllabus and the dissent's note say he did so in Waterford only and took no part in Durant.
- The April 2026 suit reported by Chalkbeat versus the August 2026 Wayne Circuit complaint on the Harvard page: may be two filings (Court of Claims and circuit) or one date error.
- "Durant II" means the 1999 Court of Appeals decision in later opinions and on the Harvard page; "Durant I" means the 1997 decision, not the 1985 one.
- Lead "S.S. v State" is reported as LM v State.
- Harvard page says the Sixth Circuit "full complement of judges moved to review ... and vacated": matches C28. It also calls the 1973 Green dismissal opinion "the Court" stating the adequate-services sentence; C2 shows that sentence is in the opinion attached to the order for Justices T. G. Kavanagh and Levin.



---

# Michigan source packet, part D: additions by the main session

Accessed 2026-12-26. CALCULATION marks arithmetic by the main session.

## 1. Detroit worked example

### D1. Michigan Department of Education, 2026-27 State Aid Financial Status Report, Detroit Public Schools Community District (82015), payment dated December 21, 2026

- Type: agency document. Issuer: Michigan Department of Education
- URL: https://www.michigan.gov/mde/-/media/Project/Websites/mde/OFM/State-Aid/State-Aid-Payment-Information-Page/All-FY2027-December-2026.pdf (blocked to automated requests; the owner opened it by hand and supplied screenshots of the two Detroit pages; the whole file is 1,758 pages)
- File: d-detroit-state-aid.txt
- TRANSCRIBED BY EYE from the screenshots in dl/. The script checks quotes only against the transcription, but every total below was also rebuilt by arithmetic.

**Fact:** Pupil membership: total 49,056.44; general education 45,798.72; special education (section 52) 3,257.72.

> State Aid Membership 49,056.44

> General ED K-12 45,798.72

> Special ED K-12 Sec 52 3,257.72

**Fact:** Count-day inputs for general education.

> Supplemental 2026 Includes 51.30 Transfers 45,507.86

> Fall 2026 45,831.04

**Fact:** Allowances and assumed local revenue. Detroit's property is counted toward the local share in 2026-27.

> FY 2027 Foundation 10,300.00

> FY 1995 Foundation 5,583.60

> Non-Pre TV 7,006,120,404 18.000 126,110,167

> Comm PP TV 852,232,508 6.000 5,113,395

> Assumed Local Revenue 131,223,562

> Local Revenue Per GE 2,865.22

> Local Revenue Per Membership 2,674.95

**Fact:** Foundation, special education and Proposal A lines.

> 20 FOUNDATION GRANT (State PP: $7,434.78) 340,503,407.48

> 51e SPECIAL ED FOUNDATION (SEC 52) 33,554,516.00

> 51a.2 SPECIAL EDUCATION (Categorical Amount) 64,049,640.79

> 22a PROP A OBLIGATION (State PP: $2,908.65) 142,688,014.21

> 51c SPEC ED HEADLEE OBLIGATION 64,049,640.79

> 22b/51e DISCRETIONARY PAYMENT 231,369,909.27

> Special Ed. Costs 172,015,487.00

> Special Ed. Transp. Costs 21,059,657.00

**Fact:** Weighted foundation payment, whole amounts for the year.

> 22b(4) WEIGHTED FDN - ECON DISADVANTAGED 107,284,188.18

> 22b(4) WEIGHTED FDN - ENG LANG LEARNER 7,308,734.77

**Fact:** Retirement lines and the total of current year allowances.

> 147c(1) MPSERS UAAL RATE STABILIZATION 68,359,186.48

> Total current year allowances $636,176,689.11

CALCULATION, every line rebuilt from the statute and matching the report to the cent:

| Step | Rule | Arithmetic | Report |
|---|---|---|---|
| General education membership | sec. 6(4) | 0.9 x 45,831.04 + 0.1 x 45,507.86 = 45,798.72 | 45,798.72 |
| Special education membership | sec. 6(4) | 0.9 x 3,246.32 + 0.1 x 3,360.35 = 3,257.72 | 3,257.72 |
| Local portion | sec. 20(14)(e) | 7,006,120,404 x 0.018 + 852,232,508 x 0.006 = 131,223,562; / 45,798.72 = 2,865.22 | 2,865.22 |
| State portion | sec. 20(4) | 10,300 - 2,865.22 = 7,434.78; x 45,798.72 = 340,503,407.48 | 340,503,407.48 |
| Special education foundation | sec. 51e | 3,257.72 x 10,300 = 33,554,516.00 | 33,554,516.00 |
| Durant payment | sec. 51c | 0.286138 x 172,015,487 + 0.704165 x 21,059,657 = 64,049,640.79 | 64,049,640.79 |
| Proposal A obligation | sec. 22a(2) | 5,583.60 - 2,674.95 = 2,908.65; x 49,056.44 = 142,688,014.21 | 142,688,014.21 |
| Discretionary payment | sec. 22b(2) | 340,503,407.48 + 33,554,516.00 + 64,049,640.79 - 142,688,014.21 - 64,049,640.79 = 231,369,909.27 | 231,369,909.27 |
| Weighted membership, disadvantaged | sec. 22b(4) | 107,284,188.18 / 10,300 = 10,415.94 | not printed |
| Weighted membership, English learners | sec. 22b(4) | 7,308,734.77 / 10,300 = 709.59 | not printed |

What the report shows and does not show:

- The membership used equals the 90/10 blend. The report does not print a three-year average, so do not say which side of the "greater of" rule applied beyond that the blend was used.
- Special education costs are the inputs the report prints; the report does not give their year on the pages seen.
- It does not print the opportunity index score, the weight, or pupil counts by weight. The weighted memberships are backed out from the dollars. They do not prove the pupil counts.
- "Assumed Local Revenue" is the amount the formula counts. It is not proof that the district collected it.
- The 22a line uses local revenue per total member (2,674.95), and the section 20 line uses local revenue per general education pupil (2,865.22), as each section's text directs.

### D2. CALCULATION: HFA's district estimates of the weighted payment are 1.2 times the old grants

HFA's conference file (A53) shows a weighted payment for each district that equals 1.2 x (section 31a + section 41) to the dollar: Clarkston 2,601,071; Baldwin 1,119,989; Covert 764,201; Birmingham 1,740,463; Detroit 115,092,644 (computed 115,092,643). So these are the old grants raised 20 percent, not counts of weighted pupils. Dividing them by $10,300 does not give a district's weighted membership. **Do not use part A's 11,174.04 for Detroit.** The enacted payment in D1 is $114,592,922.95 in total.

## 2. Detroit's operating tax

### D3. Detroit Public Schools Community District v Department of Treasury, Court of Appeals No. 379565 (June 24, 2026)

- Type: court opinion (official copy, for publication). Riordan, J., with Korobkin, P.J., and Mariani, J.; unanimous
- URL: https://www.courts.michigan.gov/4a6644/siteassets/case-documents/uploads/opinions/final/coa/20260624_c379565_33_379565.opn.pdf
- File: d-coa379565.txt
- Later history: the court's case search lists the case as "Case Concluded; File Archived" and shows no Supreme Court application (searched 2026-12-26).

**Fact:** Why the levy matters to the state payment (PDF p. 2)

> As a practical matter, while DPS collects the operating tax, the Treasury pays in full a separate per-pupil allowance to the New District. But, if the New District, the successor of DPS, becomes eligible to collect the operating tax instead of DPS, the Treasury no longer will be responsible to pay in full a per-pupil allowance to the New District.

**Fact:** 2016 background (PDF p. 2)

> In 2016, DPS had about $3.2 billion in outstanding debt and was suffering an operational crisis.

**Fact:** Emergency loan (PDF p. 2)

> After the New District was created, DPS received a $150 million emergency loan from the State to assist with the costs of transitioning DPS’s operations to the New District.

**Fact:** Which tax pays which debt (PDF p. 2)

> DPS uses revenue from operating taxes to make payments on the emergency loan and revenue from debt millages to make payments on the revolving-fund debt and outstanding bonds.

**Fact:** Holding (PDF p. 11)

> The trial court correctly concluded that DPS cannot continue to levy the operating tax under MCL 380.12b and MCL 380.1211 once DPS repays its emergency loan.

## 3. Orders that part C could not find

### D4. Macomb Intermediate School District v State of Michigan, Supreme Court No. 170068 (June 18, 2026)

- Type: court order (official). URL: https://www.courts.michigan.gov/4a6655/siteassets/case-documents/uploads/sct/public/orders/170068_65_01.pdf
- File: d-macomb-msc.txt
- The Court of Appeals opinion is also on the court's own site: https://www.courts.michigan.gov/4a6654/siteassets/case-documents/uploads/opinions/final/coa/20260410_c378748_58_378748.opn.pdf (saved as d-coa378748.txt). Use this copy, not the State Bar's.

**Fact:** Leave denied (p. 2)

> The application for leave to appeal the April 10, 2026 judgment of the Court of Appeals is considered, and it is DENIED, because we are not persuaded that the questions presented should be reviewed by this Court.

### D5. SS v State of Michigan, Supreme Court Nos. 150678-80 (September 23, 2015)

- Type: court order (official). URL: https://www.courts.michigan.gov/4a4dae/siteassets/case-documents/uploads/sct/public/orders/20150923_s150678_133_01_150678_2015-09-23_or.pdf
- File: d-ss-msc.txt

**Fact:** Leave denied (p. 2)

> The application for leave to appeal the November 6, 2014 judgment of the Court of Appeals is considered, and it is DENIED, because we are not persuaded that the questions presented should be reviewed by this Court.

### D6. Taxpayers for Michigan Constitutional Government v State of Michigan, Supreme Court No. 165665 (October 3, 2023)

- Type: court order (official). URL: https://www.courts.michigan.gov/4a4b6d/siteassets/case-documents/uploads/sct/public/orders/165665_267_01.pdf ; reconsideration denied December 21, 2023 (d-tmcg-msc.txt)
- File: d-tmcg-leave.txt

**Fact:** Application after the 2022 remand ruling dismissed as late

> it is DISMISSED, because the application was not filed within the 28-day deadline.

### D7. AFT Michigan v State of Michigan, Supreme Court Nos. 154117-9 (December 20, 2017)

- Type: court order (official). URL: https://www.courts.michigan.gov/4a4c7b/siteassets/case-documents/uploads/sct/public/orders/154117_133_01.pdf
- File: d-aft17.txt

**Fact:** Refund ordered

> Because 2010 Public Act 75 is unconstitutional, the funds collected pursuant to that act before the effective date of 2012 Public Act 300 must be refunded to the plaintiffs in accordance with the Court of Appeals judgment.

### D8. Adair v State of Michigan, Court of Appeals No. 311779 (September 20, 2016)

- Type: court opinion (official copy, for publication). Corrects part C, which found no later Adair ruling
- URL: https://www.courts.michigan.gov/case-search/ (case 311779)
- File: d-adair16.txt

**Fact:** Later underfunding claim for 2012-13 to 2014-15 dismissed (p. 2)

> The doctrine of res judicata bars our consideration of the merits of plaintiffs’ underfunding claim.

## 4. Pending suits

### D9. N.W. v Whitmer, Court of Claims No. 26-000076-MM

- Type: court docket record (official). URL: https://www.courts.michigan.gov/case-search/?searchQuery=26-000076
- File: d-nw-docket.txt
- Settles part C's conflict: the Court of Claims case was filed in April 2026, as Chalkbeat reported. The Wayne Circuit complaint of August 2026 is a second case. The only order on the site (July 24, 2026) admits a lawyer; no ruling on the merits is posted. The search does not cover the Wayne Circuit docket.

**Fact:** Open on 2026-12-26

> Status: Open

> Case number: 26-000076-MM

### D10. Search log: Michigan Courts case search (courts.michigan.gov/case-search), 2026-12-26

Covers the Supreme Court, Court of Appeals and Court of Claims; not trial courts. Terms: "Detroit Public Schools Community District v Department of Treasury"; "Macomb Intermediate School District"; "N W v Whitmer"; "26-000076"; "school funding equal protection Detroit Whitmer 2026"; "State School Aid Act" 2026; "special education funding Durant 2026"; "special education underfunding Headlee"; "school aid adequacy"; "foundation allowance"; "article 8, § 2" school funding. Result: N.W. v Whitmer is the only open suit found on school funding adequacy or equity. No open special education funding suit was found. Together with part C's web searches (2025-26), this is a term search and not a full docket review. Federal dockets were not searched directly.


---

## 5. Four more districts, from the saved state report

### D11. Michigan Department of Education, 2026-27 State Aid Financial Status Report, December 21, 2026: Clarkston, Baldwin, Covert, Birmingham
- Type: agency document (the owner saved the whole 1,758-page file by hand from michigan.gov, which is blocked to automated requests)
- URL: https://www.michigan.gov/mde/-/media/Project/Websites/mde/OFM/State-Aid/State-Aid-Payment-Information-Page/All-FY2027-December-2026.pdf
- Accessed: 2026-12-26
- File: source-text/d-state-aid-dec2026.txt

**Fact:** Clarkston (63190), report p. 1124.
> State Aid Membership 9,022.42

> General ED K-12 8,808.46

> FY 1995 Foundation 5,446.39

> Non-Pre TV 629,068,110 18.000 11,323,226

> Comm PP TV 37,153,310 6.000 222,920

> Local Revenue Per GE 1,310.80

> 22a PROP A OBLIGATION (State PP: $4,166.67) 37,593,446.74

> 51c SPEC ED HEADLEE OBLIGATION 7,116,285.48

> 22b/51e DISCRETIONARY PAYMENT 43,791,349.89

> 22b(4) WEIGHTED FDN - ECON DISADVANTAGED 2,572,823.61

> 22b(4) WEIGHTED FDN - ENG LANG LEARNER 148,752.60

> 20 FOUNDATION GRANT (State PP: $8,989.20)

> 79,181,008.63

> 2,203,788.00

**Fact:** Baldwin (43040), report p. 743.
> State Aid Membership 442.75

> General ED K-12 427.57

> FY 1995 Foundation 5,313.33

> Non-Pre TV 460,369,357 18.000 8,286,648

> Assumed Local Revenue 8,320,290

> Local Revenue Per GE 19,459.48

> 51c SPEC ED HEADLEE OBLIGATION 234,602.23

> 22b/51e DISCRETIONARY PAYMENT 156,354.00

> 22b(4) WEIGHTED FDN - ECON DISADVANTAGED 1,082,242.63

> 22b(4) WEIGHTED FDN - ENG LANG LEARNER 4,982.11

> 22l DISTRICT TRANSPORTATION COSTS 134,974.07

> 147c(1) MPSERS UAAL RATE STABILIZATION 703,107.86

**Fact:** Covert (80040), report p. 1427. The report uses an allowance of $11,390.
> FY 2027 Foundation 11,390.00

> State Aid Membership 308.77

> General ED K-12 303.08

> FY 1995 Foundation 7,887.44

> Non-Pre TV 506,019,358 18.000 9,108,348

> Assumed Local Revenue 9,123,523

> Local Revenue Per GE 30,102.69

> 51c SPEC ED HEADLEE OBLIGATION 152,498.11

> 22b/51e DISCRETIONARY PAYMENT 58,607.00

> 22b(4) WEIGHTED FDN - ECON DISADVANTAGED 595,752.00

> 22b(4) WEIGHTED FDN - ENG LANG LEARNER 171,484.70

> 20 FOUNDATION GRANT (State PP: $0.00) 20j/m HOLD HARMLESS PAYMENT 20m PP $75.00 (Eligible: $0.00)

> 2027 285.56 5.53 0.00 5.53 291.09

> 303.08 5.69 0.00 5.69 308.77

**Fact:** Birmingham (63010), report p. 1091.
> FY 2027 Foundation 14,055.00

> State Aid Membership 7,280.56

> FY 1995 Foundation 10,377.23

> Non-Pre TV 1,941,788,788 18.000 34,952,198

> Comm PP TV 73,500,280 6.000 441,002

> Local Revenue Per GE 5,033.51

> Local Revenue Per Membership 4,861.33

> 22a PROP A OBLIGATION (State PP: $1,638.67) 11,930,435.26

> 51c SPEC ED HEADLEE OBLIGATION 9,184,186.01

> 22b/51e DISCRETIONARY PAYMENT 27,666,156.84

> 22b(4) WEIGHTED FDN - ECON DISADVANTAGED 2,030,593.50

> 22b(4) WEIGHTED FDN - ENG LANG LEARNER 79,726.12

> 20 FOUNDATION GRANT (State PP: $5,266.49)

> 37,031,377.10

> 2,565,215.00

> 2027 6,977.41 245.07 0.00 245.07 7,222.48

> 7,031.51 249.05 0.00 249.05 7,280.56

CALCULATION, same steps as D1: sections 20, 51e, 51c, 22a and 22b(2) rebuilt from each district's inputs. Every line for Clarkston, Baldwin, Covert, Birmingham and Detroit equals the report, except Clarkston's 51c line, which differs by $0.01 (rounding).
- Baldwin and Covert: local portion per pupil exceeds the target, so the section 20 state portion is $0; 22b/51e equals the special education foundation (section 51e) alone: 15.18 x 10,300 = 156,354.00 and 5.69 x 10,300 = 58,607.00.
- Birmingham: 10,300 - 5,033.51 = 5,266.49. The allowance above the target is 14,055 - 10,300 = 3,755, which hold harmless mills may raise. Its 22a line uses 6,500 - 4,861.33 = 1,638.67 (section 22a(2)(a)).
- Only Covert and Birmingham print "THREE-YEAR BLEND DETAILS". Covert is counted at 308.77 pupils instead of 291.09, Birmingham at 7,280.56 instead of 7,222.48. Clarkston, Baldwin and Detroit are counted at the 90/10 blend.
- Totals of the two weighted lines: Clarkston 2,721,576.21; Baldwin 1,087,224.74; Covert 767,236.70; Birmingham 2,110,319.62; Detroit 114,592,922.95.
- **Covert's allowance:** the state payment report and HFA's November snapshot both use $11,390. HFA's September list shows $11,465, which is $11,390 plus the $75 per-pupil section 20m amount the report prints. SFA's July estimate was $11,341. Use $11,390.
- The text of Detroit's pages in this file matches the owner's screenshots (D1).

## 6. Added while drafting

### D12. MCL 388.1603: sec. 3 (definitions)
- Type: statute
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1603
- Accessed: 2026-12-26
- File: source-text/d-mcl-388-1603.txt

**Fact:** "District" includes a charter school (public school academy), except in listed sections. Section 22b is not on the list, so charters receive the weighted payment.
> (7) "District" means, except as otherwise specifically provided in this act, a local school district established under the revised school code or, except in sections 6(4), 6(6), 11x, 12c, 13, 20, 22a, 22p, 31a, 51a(14), 105, 105c, and 166b, a public school academy. Except in section 20, district also includes a community district.
Pinpoint: sec. 3(7)

### D13. MCL 388.1606a: sec. 6a (supplemental count day)
- Type: statute
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1606a
- Accessed: 2026-12-26
- File: source-text/d-mcl-388-1606a.txt

**Fact:** The supplemental count is on the second Wednesday in February.
> there is a supplemental pupil count of the number of full-time equated pupils in grades K to 12 actually enrolled and in regular daily attendance in a district or intermediate district on the second Wednesday in February
Pinpoint: sec. 6a

### D14. HFA, Fiscal Snapshot: The Foundation Allowance (November 18, 2026), further passages
- Type: agency document
- URL: https://www.house.mi.gov/hfa/PDF/FiscalSnapshot/SchAid_Foundation_Allowance_Nov2026.pdf
- Accessed: 2026-12-26
- File: source-text/a-SchAid_Foundation_Allowance_Nov2026.txt

> Districts for which local revenue exceeds their foundation allowance, known as Out-of-Formula districts,

> do not receive a state share and may keep the local revenue that exceeds their statutory foundation

> Initially, in fiscal year (FY) 1994-95, districts received between $4,200 and $6,500 per pupil. In FY 2021-22,

> foundation allowance, which was $8,700 per pupil.
Pinpoint: pp. 1-2. The example table on p. 2 is an image; it was read by eye (Birmingham: 4.6 hold harmless mills).

### D15. SFA, The Basics of School Funding (December 2026), further passages
- Type: agency document
- URL: https://sfa.senate.michigan.gov/media/lcwh22hb/dck12_schoolfundingbasics.pdf
- Accessed: 2026-12-26
- File: source-text/b-sfa-basics.txt

> value) of their properties. At that time, local taxation accounted for roughly

> 69% of the State/local split of school finance, with State funding making up

> • Sales Tax Increased from 4% to 6%, with 100% of the Revenue from the

> • New Real Estate Transfer Tax - 0.75% applied to the selling price of the

> Above Target, 39

> At Target, 498

> • As of FY 2025-26, there were 288 operating charter schools, with

> pupil memberships totaling more than 155,000, or 11% of the total

> amount for each mill levied. There were 381 “in-formula” and 177
Pinpoint: slides 4, 6, 12, 19-20. 39 + 498 = 537 districts, excluding charters.

### D16. NCES 2026-008, table 2, whole row
- Type: federal statistics
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-26
- File: source-text/b-nces-2026008.txt

**Fact:** Revenue per pupil in FY 2024: Michigan $21,318, United States $21,065. (B78 quotes only the earlier-year columns.)
> Michigan 19,676 20,829 5.9 11 21,318 2.3

> United States3 $20,273 $20,548 4 1.4 $21,065 4 2.5
Pinpoint: table 2

### D17. PA 25 of 2026: second fund sources and purposes behind the grant table
- Type: public act
- URL: https://www.legislature.mi.gov/documents/2025-2026/publicact/htm/2026-PA-0025.htm
- Accessed: 2026-12-26
- File: source-text/a-pa-2026-0025.txt

> Sec. 27a. (1) From the educator fellowship public provider fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $10,000,000.00, from the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $10,000,000.00, and from the general fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to

> Sec. 27c. (1) From the state school aid fund money appropriated in section 11, there is allocated $30,000,000.00 for 2026-2027, from the educator fellowship public provider fund money appropriated in section 11, there is allocated $20,000,000.00 for 2026-2027, and from the educator fellowship private provider fund money

> Sec. 30d. (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $200,000,000.00 for 2026-2027, and from the general fund money appropriated in section 11, there is allocated an amount not to exceed $2,000,000.00 for 2026-2027 for the purpose of making payments to

> Sec. 32d. (1) From the state school aid fund money appropriated in section 11, there is allocated to eligible intermediate districts and consortia of intermediate districts for great start readiness programs and other purposes described in this section an amount not to exceed $712,356,100.00 for 2026-2027, and from the great start readiness reserve fund money appropriated in section 11, there is allocated $18,000,000.00 for 2026-2027 for the purposes of this section. An

> Sec. 32n. (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $50,000,000.00, and from the state school aid pupil support reserve fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $85,000,000.00 to Clinton County RESA to collaborate with the department of lifelong education, advancement,

> Sec. 32v. (1) From the state school aid fund money appropriated under section 11, there is allocated for 2026-2027 only an amount not to exceed $21,700,000.00, and from the great start readiness reserve fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $8,300,000.00 to implement early childhood workforce development initiatives. (2) The department must award funding under this section to an intermediate district or

> Sec. 35a. (1) From the appropriations in section 11, there is allocated for 2026-2027 an amount not to exceed $77,500,000.00 from the state school aid fund and an amount not to exceed $50,000,000.00 from the educator fellowship public provider fund for the

> Sec. 27l. (1) From the state school aid fund money appropriated in section 11, there is allocated $150,000,000.00 for 2026-2027 only to districts and intermediate districts in an equal amount per pupil. Subject to subsection (2), a district or intermediate district shall use all of the funding allocated under this subsection to

> Sec. 21h. (1) From the state school aid pupil support reserve fund money appropriated in section 11, there is allocated $6,137,400.00 for 2026-2027 for assisting districts assigned by the superintendent to participate in a

> Sec. 97n. (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only $10,000,000.00 for grants to districts to support the efforts of community violence intervention plans to reduce or prevent youth violence. (2) Districts must apply on a competitive basis for funding under this

> Sec. 22d. (1) From the state school aid fund money appropriated under section 11, an amount not to exceed $14,184,400.00 is allocated for 2026-2027 for supplemental payments to rural districts under this section. (2) From the allocation under subsection (1),

> Sec. 31n. (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 for the purposes of this section an amount not to exceed $106,545,000.00 and from the general fund money appropriated in section 11, there is allocated for 2026-2027 for the purposes of this section an amount not to exceed $1,300,000.00. The department and the department of health and human services shall

> Sec. 35p. (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $50,000,000.00 to implement high-impact tutoring programs through eligible tutoring partners in eligible

> Sec. 67f. (1) From the state school aid pupil support reserve fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $10,000,000.00 for districts to improve FAFSA completion rates. It

> Sec. 107. (1) From the state school aid fund appropriation in section 11, there is allocated an amount not to exceed $42,525,000.00 for 2026-2027 for adult education programs authorized under this section. Except as otherwise provided

> Sec. 61a. (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $45,985,000.00 for 2026-2027 to reimburse on an added cost basis districts, except for a district that served as the fiscal agent for a vocational education consortium in the 1993-94 school year and that has a foundation allowance as calculated under section 20 greater than the target foundation

> Sec. 54d. (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $26,081,900.00 for 2026-2027 to intermediate districts for the purpose of providing state early on services programs for children from birth to 3 years of age with a developmental delay or a disability, or both, and their families, as described in the early on Michigan state

> Sec. 104h. (1) From the state school aid fund money appropriated under section 11, there is allocated for 2026-2027 an amount not to exceed $11,500,000.00 to districts to implement benchmark assessments during the 2026-2027

> Sec. 26a. From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $14,000,000.00 for 2025-2026 to reimburse districts and intermediate districts under section 12 of the Michigan renaissance zone act, 1996 PA 376, MCL 125.2692, for taxes levied in 2025. From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $14,000,000.00 for 2026-2027 to reimburse districts and intermediate districts under section 12 of the Michigan renaissance zone act, 1996 PA 376,

> Sec. 26c. (1) From the state school aid fund money appropriated under section 11, there is allocated an amount not to exceed $48,300,000.00 for 2026-2027 to the promise zone fund created in subsection (3). The funds allocated under this section reflect the amount of revenue from the collection of the state education tax

> Sec. 26d. (1) From the state school aid fund money appropriated under section 11, there is allocated an amount not to exceed $19,000,000.00 for 2025-2026 and an amount not to exceed $21,800,000.00 for 2026-2027 for reimbursements to intermediate districts as required under section 15b of the brownfield redevelopment financing act, 1996 PA 381, MCL 125.2665b. (2) The amounts reimbursed under subsection (1) must be used by the

> Sec. 74. (1) From the state school aid fund money appropriated in section 11, there is allocated an amount not to exceed $4,753,100.00 for 2026-2027

> Sec. 32p. (1) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $30,000,000.00 to create and implement statewide early learning partnerships. It is the intent of the legislature that these early learning partnerships will provide centralized access points to families for trusted entry into the early childhood system, family and community outreach to build awareness, trust, and referral networks, outreach

> Sec. 11m. From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 an amount not to exceed $10,000,000.00 for fiscal year cash-flow borrowing costs solely related to the state school aid fund established under section 11 of article IX of the state constitution of 1963. Sec. 11s. (1) From the state school aid fund money appropriated in section 11, there is

> (4) From the state school aid fund money appropriated in section 11, there is allocated for 2026-2027 only an amount not to exceed $40,000,000.00 for reimbursements to eligible districts supporting eligible charges on behalf of eligible students as described in subsection (1). All of the following apply to payments made under this subsection: (a) To be considered an eligible district under this section, a district

### D18. Special education tax of intermediate districts: voter adoption and increases (MCL 380.1723, 380.1724)
- Type: statute
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-380-1724
- Accessed: 2026-12-26
- File: source-text/d-mcl-380-1724.txt

> Subject to section 1724a, an intermediate school board operating under sections 1722 to 1729 may direct that the question of increasing the millage limit on the annual property tax levied for special education be submitted to the school electors of the intermediate school district. The election


### D19. MCL 388.1896: sec. 296, further passages
- Type: statute
- URL: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-388-1896
- Accessed: 2026-12-26
- File: source-text/a-mcl-388-1896.txt

> In addition, for districts beginning operations after 1994-95 that qualify for payments under section 22b, payments under section 22b must be made so that the qualifying districts receive the lesser of an amount equal to the 1994-95 foundation allowance of the district in which the district beginning operations after 1994-95 is

> This reduction must be made by calculating an equal dollar amount per pupil as necessary to recover this percentage of the proration amount and reducing each district's total state school aid from state sources, other than payments under sections 11j, 11m,


### D20. Adair (2010), parties and the term POUM
- Type: court opinion
- URL: https://static.case.law/mich/486/html/0468-01.html
- Accessed: 2026-12-26
- File: source-text/c-adair10.txt

> Plaintiffs are 456 Michigan public school districts and a taxpayer from each

> prohibition of unfunded mandates (POUM) in Const 1963, art

> The state did not fund the implementation of the reporting requirements through an appropriation or provide funding for those plaintiffs’


### D21. Adair (2004), grounds of dismissal
- Type: court opinion
- URL: https://static.case.law/mich/470/html/0105-01.html
- Accessed: 2026-12-26
- File: source-text/c-adair04.txt

> The remaining claims are disposed of by res judicata, by statutory or contractual release or waiver, or because they do not involve new unfunded mandates because the alleged mandates are not new or are merely permissive


### D22. LM v State (Highland Park), parties
- Type: court opinion
- URL: https://static.case.law/mich-app/307/html/0685-01.html
- Accessed: 2026-12-26
- File: source-text/c-lm.txt

> the Highland Park School District, the Highland Park School District Emergency Manager,


### D23. Macomb ISD v State, holding on the condition
- Type: court opinion
- URL: https://www.courts.michigan.gov/4a6654/siteassets/case-documents/uploads/opinions/final/coa/20260410_c378748_58_378748.opn.pdf
- Accessed: 2026-12-26
- File: source-text/d-coa378748.txt

> conditions a school’s receipt of funds that were earmarked for “school safety and mental health,” MCL 388.1631aa(1), on the school’s agreeing to waive “any privilege” and comply with a “comprehensive investigation” “in the event of a mass casualty event.” MCL 388.1631aa(9). Because the amendment does not violate the Michigan


### D24. CALCULATIONS used on the page
- Special education rows add to the section 51a(1) total: 1,141,700,000 + 495,200,000 + 533,200,000 + 1,800,000 + 10,500,000 + 3,200,000 + (1,688,000 + 2,841,400 = 4,529,400) + (40,008,100 + 34,200,000 = 74,208,100) = 2,264,337,500.
- Grant table totals across funds: 27a 25,000,000; 27c 57,000,000; 30d 202,000,000; 31a 44,650,000; 31n 107,845,000; 31aa 310,000,000; 32d 730,356,100 (also printed in section 28); 32n 135,000,000; 32v 30,000,000; 35a 127,500,000. A scan of the whole act for allocations of $10,000,000 or more found no other section for 2026-27 beyond those on the page.
- NCES per student: 9,183,418,000 / 1,425,934 = 6,440; 17,775,309,000 / 1,425,934 = 12,466 (12,465.7); 3,438,915,000 / 1,425,934 = 2,412. They add to 21,318. Michigan is the longer bar; the U.S. bar is 21,065 / 21,318 = 98.8 percent.
- Weights x 10,300 give the per-pupil amounts in the Step 4 tables.

### D25. HFA, FY 2027-28 Revenues and Budget Pressures (December 16, 2026)
- Type: agency document (HFA), presentation to the House Appropriations Committee
- URL: https://www.house.mi.gov/hfa/PDF/Alpha/Revenue_and_Budget_Pressures_fy26-27_Dec2026.pdf
- Accessed: 2026-12-26
- File: source-text/d-hfa-pressures.txt

**Fact:** School Aid Fund ending balances, millions, on May 2026 revenue estimates: $1,039.5 (2025-26), $34.8 (2026-27).

> SAF $1,039.5 $34.8 $627.5

**Fact:** 2025-26 collections above the estimates.

> o SAF: Approximately $560M above CREC estimates

**Fact:** One-time items listed among 2027-28 pressures.

> o Three-Year Average Membership: $186.1 million to partially offset costs of

> o School Transportation: $125.0 million due to the previous restricted fund source

Pinpoint: pp. 2, 3, 6. CALCULATION: schools $18,856,252,300 + colleges $1,746,342,100 = $20,602,594,400, about $1.0 billion more than SFA's or HFA's 2026-27 revenue estimate. This agrees with the fall in the balance of about $1.0 billion.
