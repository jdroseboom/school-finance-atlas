# Ohio source packet

State: Ohio (OH)
Packet compiled: 2026-12-26 (all sources accessed that day)
Compiled by: three research runs (Part A, formula and fiscal year 2027 figures; Part B, revenue, property tax, side topics and legislation; Part C, court cases) and additions by the main session (Part D). No page text is drafted here.

## How these sources were retrieved

- Plain requests only. Sites that refuse them are listed in `claims.md`; none is quoted here.
- **Statutes:** codes.ohio.gov is off limits, so sections are quoted from the enrolled acts that last printed them. The later acts of the 136th General Assembly were compared with H.B. 96 section by section.
- **Enrolled acts print vetoed text.** H.B. 96 as enrolled still shows provisions the governor vetoed. Check LSC's final analysis before quoting it.
- **Court opinions:** Harvard Caselaw Access Project, or the court's official copy where a case is not in it.
- **District payments:** the Department's Excel files for the December 18, 2026 payment (609 districts).
- `File:` names the text in `research/ohio/source-text/` that each quote was checked against.

## Cautions for drafting

- **Part D controls over parts A to C where they differ.** D1 replaces A25; D3 corrects the fiscal year 2023 phase-in for disadvantaged pupil aid.
- **Vetoed, never state as law:** R.C. 3310.21 to 3310.26, 3317.022(A)(15) and (K), and Section 265.211 of H.B. 96; its 40 percent carry-over reductions.
- **The formula sections cover only fiscal years 2026 and 2027.** From fiscal year 2028 payments depend on what the General Assembly authorizes.
- **Counselor salary:** the guide prints $68,172.57; the payment file and the rebuild show $68,712.57.
- **State share percentage** is not the state's share of revenue.
- **Columbus v. State, paragraph 101:** its phase-in percentages do not match the acts. Use C14 and D3.
- **The December 2026 payment is a calculation during the year,** not final fiscal year 2027 amounts.
- **HCAP text** has scanning errors. Never carry one onto the page.
- Each part ends with "Not found" and "Conflicts". Read them before drafting.

## Verification

- **Quotes:** `node scripts/sources/check-quotes.mjs research/ohio/sources.md`, 2026-12-26: 510 checked, 0 missing (Part A 169, Part B 118, Part C 138, Part D 85).
- **Payments:** `python3 -I research/ohio/rebuild-check.py` rebuilds the December 18, 2026 payment from the statute. Total formula funding matches within $1 in 597 of 609 districts, and within $1.53 in the six example districts.

---

# Ohio source packet, part A: formula and FY 2027 figures

Researcher A, 2026-12-26. FY 2027 is July 1, 2026 to June 30, 2027. "Payment file" means the Department of Education and Workforce (DEW) statewide files for the foundation payment dated December 18, 2026 (`source-text/pay-*.csv`, created December 8, 2026). Those are current calculations during the year, not final FY 2027 amounts. Arithmetic by this researcher is labeled CALCULATION. History across H.B. 110, H.B. 33 and H.B. 96 is left to part B.

## 0. Read first

- R.C. 3317.011, .012, .0110, .017, .0217 and .026 say they apply only for fiscal years 2026 and 2027. See section 10.
- The script `research/ohio/rebuild-check.py` rebuilds the FY 2027 payment from the statute for 609 districts. Results are in sections 12 and 13.
- H.B. 455 changes nothing in the amounts or formulas below. In R.C. 3317.02 and 3317.03 it removes college-preparatory boarding schools (R.C. 3328); see section 1.


## 1. Pupil counts (FY 2026 and 2027 rules)

### A1. R.C. 3317.02: definitions
- Type: statute, as amended by H.B. 455, 136th G.A. (enacted; effective October 9, 2026; current law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.02(C), (K), (L), (M), (X), (EE), (FF), (JJ)
- File: act-hb455-enrolled.txt

**Fact:** FY 2026-2027: base cost enrolled ADM is the greater of last year's enrolled ADM or the three-year average. It drives the base cost and local capacity.
> (C) For fiscal years 2026 and 2027, a district's "base cost enrolled ADM" for a fiscal year means the greater of the following: (1) The district's enrolled ADM for the previous fiscal year; (2) The average of the district's enrolled ADM for the previous three fiscal years.

**Fact:** Enrolled ADM for a traditional district: reported enrollment, adjusted. Open enrollment students are added to the educating district; students at community schools, on scholarships, at STEM schools and others are subtracted; JVSD and compact students count at 20 percent.
> (K) "Enrolled ADM" means the following: (1) For a city, local, or exempted village school district, the enrollment reported under division (A) of section 3317.03 of the Revised Code, as verified by the department and adjusted if so ordered under division (K) of that section, and as further adjusted by the department, as follows: (a) Add the students described in division (A)(1)(b) of section 3317.03 of the Revised Code; (b) Subtract the students counted under divisions (A)(2)(a), (b), (d), (g), (h), and (i) of section 3317.03 of the Revised Code; (c) Count only twenty per cent of the number of joint vocational school district students counted under division (A)(3) of section 3317.03 of the Revised Code; (d) Add twenty per cent of the number of students who are entitled to attend school in the district under section 3313.64 or 3313.65 of the Revised Code and are enrolled in another school district under a career-technical education compact; (e) Add twenty per cent of the number of students described in division (A)(1)(b) of section 3317.03 of the Revised Code who enroll in a joint vocational school district or under a career-technical education compact.

**Fact:** Community and STEM school students, and each scholarship program, are counted in their own funding units.
> (3) For the community and STEM school unit, the sum of the number of students reported as enrolled in community schools under divisions (B)(1) and (2) of section 3314.08 of the Revised Code and the number of students reported as enrolled in STEM schools under division (A) of section 3326.32 of the Revised Code; (4) For the educational choice scholarship unit, the number of students for whom educational choice scholarships are awarded under sections 3310.03 and 3310.032 of the Revised Code as reported under division (A)(2)(g) of section 3317.03 of the Revised Code; (5) For the pilot project scholarship unit, the number of students for whom pilot project scholarships are awarded under sections 3313.974 to 3313.979 of the Revised Code as reported under division (A)(2)(b) of section 3317.03 of the Revised Code; (6) For the autism scholarship unit, the number of students for whom autism scholarships are awarded under section 3310.41 of the Revised Code as reported under division (A)(2)(h) of section 3317.03 of the Revised Code; (7) For the Jon Peterson special needs scholarship unit, the number of students for whom Jon Peterson special needs scholarships are awarded under sections 3310.51 to 3310.64 of the Revised Code as reported under division (A)(2)(h) of section 3317.03 of the Revised Code.

**Fact:** Formula ADM is a second count. It applies the 20 percent JVSD and compact rule but not the open enrollment and subtraction steps.
> (L)(1) "Formula ADM" means, for a city, local, or exempted village school district, the enrollment reported under division (A) of section 3317.03 of the Revised Code, as verified by the department and adjusted if so ordered under division (K) of that section, and as further adjusted by the department, as follows: (a) Count only twenty per cent of the number of joint vocational school district students counted under division (A)(3) of section 3317.03 of the Revised Code; (b) Add twenty per cent of the number of students who are entitled to attend school in the district under section 3313.64 or 3313.65 of the Revised Code and are enrolled in another school district under a career-technical education compact.

**Fact:** Special education and career-technical students are counted on a full-time equivalent basis in the same proportion as in ADM.
> (M) "FTE basis" means a count of students based on full-time equivalency, in accordance with rules adopted by the department pursuant to section 3317.03 of the Revised Code. In adopting its rules under this division, the department shall provide for counting any student in category one, two, three, four, five, or six special education ADM or in category one, two, three, four, or five career-technical education ADM in the same proportion the student is counted in enrolled ADM and formula ADM.

**Fact:** Total taxable value and three-year average valuation (inputs to local capacity).
> (JJ) For purposes of sections 3317.017 and 3317.165 of the Revised Code, "three-year average valuation" for a fiscal year means the average of total taxable value for the three most recent tax years for which data is available, as certified under section 3317.021 of the Revised Code.

**Fact:** Total taxable value is real plus tangible personal property certified by the tax commissioner.
> (MM) "Total taxable value" means the sum of the amounts certified for a city, local, exempted village, or joint vocational school district under divisions (A)(1) and (2) of section 3317.021 of the Revised Code.


### A2. R.C. 3317.03: counting and reporting
- Type: statute, as amended by H.B. 455, 136th G.A. (enacted; effective October 9, 2026; current law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.03(A), (B), (C), (E), (H), (K)
- File: act-hb455-enrolled.txt

**Fact:** Districts report as of the last day of October, March and June.
> Sec. 3317.03. (A) The superintendent of each city, local, and exempted village school district shall report to the department of education and workforce as of the last day of October, March, and June of each year the enrollment of students receiving services from schools under the superintendent's supervision, and the numbers of other students entitled to attend school in the district under section 3313.64 or 3313.65 of the Revised Code the superintendent is required to report under this section, so that the department can calculate the district's enrolled ADM, formula ADM, total ADM, category one through five career-technical education ADM, category one through three English learner ADM, category one through six special education ADM, transportation ADM, and, for purposes of provisions of law outside of Chapter 3317. of the Revised Code, average daily membership.

**Fact:** The district's own report is of K-12 students receiving services from it, leaving out adult education, open enrollment entrants, contract and compact students resident elsewhere, tuition students and certain scholarship students (who are handled separately).
> (1) The enrollment reported by the superintendent during the reporting period shall consist of the number of students in grades kindergarten through twelve receiving any educational services from the district, except that the following categories of students shall not be included in the determination: (a) Students enrolled in adult education classes; (b) Adjacent or other district students enrolled in the district under an open enrollment policy pursuant to section 3313.98 of the Revised Code; (c) Students receiving services in the district pursuant to a compact, cooperative education agreement, or a contract, but who are entitled to attend school in another district pursuant to section 3313.64 or 3313.65 of the Revised Code; (d) Students for whom tuition is payable pursuant to sections 3317.081 and 3323.141 of the Revised Code; (e) Students receiving services in the district through a scholarship awarded under either section 3310.41 or sections 3310.51 to 3310.64 of the Revised Code.

**Fact:** Resident students educated elsewhere are listed by where they are: community school, pilot scholarship school, college, open enrollment district, ESC or cooperative district, other agreement, EdChoice school, autism or Jon Peterson provider, STEM school.
> (2) The department shall compile a list of all students reported to be enrolled in a district under division (A)(1) of this section and of the students entitled to attend school in the district pursuant to section 3313.64 or 3313.65 of the Revised Code on an FTE basis but receiving educational services in grades kindergarten through twelve from one or more of the following entities: (a) A community school pursuant to Chapter 3314. of the Revised Code, including any participation in a college pursuant to Chapter 3365. of the Revised Code while enrolled in such community school; (b) An alternative school pursuant to sections 3313.974 to 3313.979 of the Revised Code; (c) A college pursuant to Chapter 3365. of the Revised Code, except when the student is enrolled in the college while also enrolled in a community school pursuant to Chapter 3314.or a science, technology, engineering, and mathematics school established under Chapter 3326. of the Revised Code; (d) An adjacent or other school district under an open enrollment policy adopted pursuant to section 3313.98 of the Revised Code; (e) An educational service center or cooperative education district; (f) Another school district under a cooperative education agreement, compact, or contract; (g) A chartered nonpublic school with a scholarship paid under section 3317.022 of the Revised Code, if the students qualified for the scholarship under section 3310.03 or 3310.032 of the Revised Code; (h) An alternative public provider or a registered private provider with a scholarship awarded under either section 3310.41 or sections 3310.51 to 3310.64 of the Revised Code. As used in this section, "alternative public provider" and "registered private provider" have the same meanings as in section 3310.41 or 3310.51 of the Revised Code, as applicable. (i) A science, technology, engineering, and mathematics school established under Chapter 3326. of the Revised Code, including any participation in a college pursuant to Chapter 3365. of the Revised Code while enrolled in the school .

**Fact:** Joint vocational and compact students are listed separately, excluding those already reported as open enrolled.
> (3) The department also shall compile a list of the students entitled to attend school in the district under section 3313.64 or 3313.65 of the Revised Code who are enrolled in a joint vocational school district or under a career-technical education compact, excluding any students so entitled to attend school in the district who are enrolled in another school district through an open enrollment policy as reported under division (A)(2)(d) of this section and then enroll in a joint vocational school district or under a career-technical education compact.

**Fact:** Special education category counts include students under Jon Peterson scholarships (category one shown; (B)(6) to (10) repeat for categories two to six).
> (5) The combined enrollment of children with disabilities reported under division (A)(1) or (2) of this section, including any student described in division (A)(1)(b) of this section and excluding any student reported under divisions (A)(2)(a), (b), (d), (g), (h), and (i) of this section, receiving special education services for the category one disability described in division (A) of section 3317.013 of the Revised Code, including children attending a special education program operated by an alternative public provider or a registered private provider with a scholarship awarded under sections 3310.51 to 3310.64 of the Revised Code;

**Fact:** Economically disadvantaged students: defined by DEW; no student may be excluded on a ground other than family income.
> (21) The enrollment of students who are economically disadvantaged, as defined by the department, including any student described in divisions (A)(1)(b) of this section and excluding any student reported under divisions (A)(2)(a), (b), (d), (g), (h), and (i) of this section. A student shall not be categorically excluded from the number reported under division (B)(21) of this section based on anything other than family income.

**Fact:** Gifted count.
> (22) The enrollment of students identified as gifted under division (A), (B), (C), or (D) of section 3324.03 of the Revised Code.

**Fact:** Community and STEM students are counted in the resident district's formula ADM for the share of the year they attend.
> (2) A student enrolled in a community school established under Chapter 3314. or a science, technology, engineering, and mathematics school established under Chapter 3326. of the Revised Code shall be counted in the formula ADM of the school district in which the student is entitled to attend school under section 3313.64 or 3313.65 of the Revised Code for the same proportion of the school year that the student is counted in the enrollment of the community school or the science, technology, engineering, and mathematics school for purposes of section 3317.022 of the Revised Code.

**Fact:** No child counts as more than one, except for the special education and career-technical double counts that follow.
> (3) No child shall be counted as more than a total of one child in the sum of the enrollment of students of a school district under division (A), divisions (B)(1) to (22), or division (D) of this section, except as follows:

**Fact:** The department adds EdChoice and Jon Peterson students to the resident district's formula ADM if missing.
> (2) If a student awarded an educational choice scholarship is not included in the formula ADM of the school district in which the student resides, the department shall adjust the formula ADM of that school district to include the student.

**Fact:** Exclusions from the school enrollment record: graduates, nonresidents of Ohio, students who skipped required assessments, students 22 or older (veterans excepted), holders of an equivalency certificate.
> (1) Any pupil who has graduated from the twelfth grade of a public or nonpublic high school; (2) Any pupil who is not a resident of the state; (3) Any pupil who was enrolled in the schools of the district during the previous school year when assessments were administered under section 3301.0711 of the Revised Code but did not take one or more of the assessments required by that section and was not excused pursuant to division (C)(1) or (3) of that section; (4) Any pupil who has attained the age of twenty-two years, except for veterans of the armed services whose attendance was interrupted before completing the recognized twelve-year course of the public schools by reason of induction or enlistment in the armed forces and who apply for reenrollment in the public school system of their residence not later than four years after termination of war or their honorable discharge; (5) Any pupil who has a certificate of high school equivalence as defined in section 5107.40 of the Revised Code.

**Fact:** Unauthorized nonresident attendance is credited to the district of entitlement.
> (H) Except as provided in division (I) of this section, when any city, local, or exempted village school district provides instruction for a nonresident pupil whose attendance is unauthorized attendance as defined in section 3327.06 of the Revised Code, that pupil's enrollment shall not be included in that district's enrollment figure used in calculating the district's payments under this chapter. The reporting official shall report separately the enrollment of all pupils whose attendance in the district is unauthorized attendance, and the enrollment of each such pupil shall be credited to the school district in which the pupil is entitled to attend school under division (B) of section 3313.64 or section 3313.65 of the Revised Code as determined by the department.

**Fact:** The director may order a corrected count.
> (K) If the director of education and workforce determines that a component of the enrollment certified or reported by a district superintendent, or other reporting entity, is not correct, the director of education and workforce may order that the district's enrolled ADM, formula ADM, or both be adjusted in the amount of the error.


### A3. H.B. 455 changes to R.C. 3317.02, .023, .03, .18 and .25
- Type: act (enrolled text with deletions removed; changes read from the .marked file)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.023(E); 3317.25(D)
- File: act-hb455-enrolled.txt

Read from `act-hb455-enrolled.marked.txt` (CALCULATION-free comparison, this researcher): 3317.02(K)(1)(b) and the many counting divisions of 3317.03(B) drop the reference to division (A)(2)(j), college-preparatory boarding schools; 3317.03(A), (C) and (F) drop the same schools; 3317.18 drops a reference to R.C. 3313.483; 3317.023(E) and 3317.25(D) change as quoted.

**Fact:** 3317.023(E), the deduction for certain commercial loans, stops applying on H.B. 455's effective date.
> (E) This division does not apply on or after the effective date of this amendment. If the district has received a loan from a commercial lending institution for which payments are made pursuant to former division (E)(3) of section 3313.483 of the Revised Code, as that section existed prior to the effective date of this amendment, deduct an amount equal to such payments.

**Fact:** 3317.25(D) now has DEW publish DPIA received and spent by October 31 each year; the old district report and biennial report to the General Assembly are gone.
> Not later than the thirty-first day of October of each year, the department of education and workforce shall publish on its web site the total disadvantaged pupil impact aid each district and school received for the prior school year and each district's and school's expenditures of those funds. The department shall develop a uniform mechanism for districts and schools to report this data.


## 2. Base cost (R.C. 3317.011; FY 2026 and 2027)

### A4. R.C. 3317.011: inputs and definitions
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.011(A)-(C)
- File: act-hb96-enrolled.txt

**Fact:** Applies only to FY 2026 and 2027.
> Sec. 3317.011. This section shall apply only for fiscal years 2026 and 2027.

**Fact:** Administrative assistant salary band (FY 2022 data).
> (1) "Average administrative assistant salary" means the average salary of administrative assistants employed by city, local, and exempted village school districts in this state with salaries greater than $20,000 but less than $65,000, using fiscal year 2022 data, as determined by the department of education and workforce.

**Fact:** Bookkeeping salary band (FY 2022 data).
> (2) "Average bookkeeping and accounting employee salary" means the average salary of bookkeeping employees and accounting employees employed by city, local, and exempted village school districts in this state with salaries greater than $20,000 but less than $80,000, using fiscal year 2022 data, as determined by the department.

**Fact:** Clerical salary band (FY 2022 data).
> (3) "Average clerical staff salary" means the average salary of clerical staff employed by city, local, and exempted village school districts in this state with salaries greater than $15,000 but less than $50,000, using fiscal year 2022 data, as determined by the department.

**Fact:** Counselor salary band (FY 2022 data).
> (4) "Average counselor salary" means the average salary of counselors employed by city, local, and exempted village school districts in this state with salaries greater than $30,000 but less than $95,000, using fiscal year 2022 data, as determined by the department.

**Fact:** EMIS support salary band (FY 2022 data).
> (5) "Average education management information system support employee salary" means the average salary of accounting employees employed by city, local, and exempted village school districts in this state with salaries greater than $30,000 but less than $90,000, using fiscal year 2022 data, as determined by the department.

**Fact:** Librarian salary band (FY 2022 data).
> (6) "Average librarian and media staff salary" means the average salary of librarians and media staff employed by city, local, and exempted village school districts in this state with salaries greater than $30,000 but less than $95,000, using fiscal year 2022 data, as determined by the department.

**Fact:** Other district administrator salary band (FY 2022 data).
> (7) "Average other district administrator salary" means the average salary of all assistant superintendents and directors employed by city, local, and exempted village school districts in this state with salaries greater than $50,000 but less than $135,000, using fiscal year 2022 data, as determined by the department.

**Fact:** Principal salary band (FY 2022 data).
> (8) "Average principal salary" means the average salary of all principals employed by city, local, and exempted village school districts in this state with salaries greater than $50,000 but less than $120,000, using fiscal year 2022 data, as determined by the department.

**Fact:** Superintendent salary band (FY 2022 data).
> (9) "Average superintendent salary" means the average salary of all superintendents employed by city, local, and exempted village school districts in this state with salaries greater than $60,000 but less than $180,000, using fiscal year 2022 data, as determined by the department.

**Fact:** Average teacher cost: FY 2022 average salary within a band, plus 16 percent benefits, plus insurance (statewide weighted average employer monthly premium x 12).
> (10) "Average teacher cost" for a fiscal year is equal to the sum of the following: (a) The average salary of teachers employed by city, local, and exempted village school districts in this state with salaries greater than $30,000 but less than $95,000, using fiscal year 2022 data, as determined by the department; (b) An amount for teacher benefits equal to 0.16 times the average salary calculated under division (A)(10)(a) of this section; (c) An amount for district-paid insurance costs equal to the following product: The statewide weighted average employer-paid monthly premium based on data reported by city, local, and exempted village school districts to the state employment relations board for the health insurance survey conducted in accordance with divisions (K)(5) and (6) of section 4117.02 of the Revised Code using fiscal year 2022 data X 12

**Fact:** Athletics eligibility.
> (11) "Eligible school district" means a city, local, or exempted village school district that satisfies one of the following: (a) The district is a member of an organization that regulates interscholastic athletics. (b) The district has teams in at least three different sports that participate in an interscholastic league.

**Fact:** Salaries, benefits, insurance, co-curricular (academic), safety, supplies and building data are held at FY 2022.
> (B) When calculating a district's aggregate base cost under this section, the department shall use data from fiscal year 2022 for all of the following: (1) The average salaries determined under divisions (A)(1), (2), (3), (4), (5), (6), (7), (8), (9), and (10)(a) of this section; (2) The amount for teacher benefits determined under division (A)(10)(b) of this section; (3) The district-paid insurance costs determined under division (A)(10)(c) of this section; (4) The spending determined under divisions (E)(4)(a), (E)(5)(a), (E)(6)(a), and (H)(1) of this section and the corresponding student counts determined under divisions (E)(4)(b), (E)(5)(b), (E)(6)(b), and (H)(2) of this section; (5) The information determined under division (G)(3) of this section.

**Fact:** Aggregate base cost is the sum of five components.
> (C) A city, local, or exempted village school district's aggregate base cost for a fiscal year shall be equal to the following sum: (The district's teacher base cost for that fiscal year computed under division (D) of this section) + (the district's student support base cost for that fiscal year computed under division (E) of this section) + (the district's leadership and accountability base cost for that fiscal year computed under division (F) of this section) + (the district's building leadership and operations base cost for that fiscal year computed under division (G) of this section) + (the athletic co-curricular activities base cost for that fiscal year computed under division (H) of this section, if the district is an eligible school district)


### A5. 3317.011(D): teacher base cost
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.011(D)
- File: act-hb96-enrolled.txt

**Fact:** Classroom teachers: ratios 20 (K), 23 (1-3), 25 (4-8 non-CTE), 27 (9-12 non-CTE), 18 (CTE).
> (D) The department shall compute a district's teacher base cost for a fiscal year as follows: (1) Calculate the district's classroom teacher cost for that fiscal year as follows: (a) Determine the full-time equivalency of students in the district's base cost enrolled ADM for that fiscal year that are enrolled in kindergarten and divide that number by 20; (b) Determine the full-time equivalency of students in the district's base cost enrolled ADM for that fiscal year that are enrolled in grades one through three and divide that number by 23; (c) Determine the full-time equivalency of students in the district's base cost enrolled ADM for that fiscal year that are enrolled in grades four through eight but are not enrolled in a career-technical education program or class described under section 3317.014 of the Revised Code and divide that number by 25; (d) Determine the full-time equivalency of students in the district's base cost enrolled ADM for that fiscal year that are enrolled in grades nine through twelve but are not enrolled in a career-technical education program or class described under section 3317.014 of the Revised Code and divide that number by 27; (e) Determine the full-time equivalency of students in the district's base cost enrolled ADM for that fiscal year that are enrolled in a career-technical education program or class, as certified under divisions (B)(11), (12), (13), (14), and (15) of section 3317.03 of the Revised Code, and divide that number by 18; (f) Compute the sum of the quotients obtained under divisions (D)(1)(a), (b), (c), (d), and (e) of this section; (g) Compute the classroom teacher cost by multiplying the average teacher cost for that fiscal year by the sum computed under division (D)(1)(f) of this section.

**Fact:** Special teachers: ADM / 150, minimum 6.
> (2) Calculate the district's special teacher cost for that fiscal year as follows: (a) Divide the district's base cost enrolled ADM for that fiscal year by 150; (b) If the quotient obtained under division (D)(2)(a) of this section is greater than 6, the special teacher cost shall be equal to that quotient multiplied by the average teacher cost for that fiscal year. (c) If the quotient obtained under division (D)(2)(a) of this section is less than or equal to 6, the special teacher cost shall be equal to 6 multiplied by the average teacher cost for that fiscal year.

**Fact:** Substitutes: $90 a day x 1.16 x 5 days per funded teacher.
> (3) Calculate the district's substitute teacher cost for that fiscal year in accordance with the following formula: (a) Compute the substitute teacher daily rate with benefits by multiplying the substitute teacher daily rate of $90 by 1.16; (b) Compute the substitute teacher cost in accordance with the following formula: [The sum computed under division (D)(1)(f) of this section + (the greater of the quotient obtained under division (D)(2)(a) of this section and 6)] X the amount computed under division (D)(3)(a) of this section X 5

**Fact:** Professional development: 4 days per funded teacher at (salary + benefits)/180. Teacher base cost is the sum of (1) to (4).
> (4) Calculate the district's professional development cost for that fiscal year in accordance with the following formula: [The sum computed under division (D)(1)(f) of this section + (the greater of the quotient obtained under division (D)(2)(a) of this section and 6)] X [(the sum of divisions (A)(10)(a) and (b) of this section for that fiscal year)/180] X 4 (5) Calculate the district's teacher base cost for that fiscal year, which equals the sum of divisions (D)(1), (2), (3), and (4) of this section.


### A6. 3317.011(E): student support base cost
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.011(E)
- File: act-hb96-enrolled.txt

**Fact:** Guidance counselors: grades 9-12 / 360, minimum 1.
> (1) Calculate the district's guidance counselor cost for that fiscal year as follows: (a) Determine the number of students in the district's base cost enrolled ADM for that fiscal year that are enrolled in grades nine through twelve and divide that number by 360; (b) Compute the counselor cost in accordance with the following formula: (The greater of the quotient obtained under division (E)(1)(a) of this section and 1) X [(the average counselor salary for that fiscal year X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]

**Fact:** Librarians and media staff: ADM / 1,000, no minimum.
> (2) Calculate the district's librarian and media staff cost for that fiscal year as follows: (a) Divide the district's base cost enrolled ADM for that fiscal year by 1,000; (b) Compute the librarian and media staff cost in accordance with the following formula: The quotient obtained under division (E)(2)(a) of this section X [(the average librarian and media staff salary for that fiscal year X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]

**Fact:** Student wellness and success staff: ADM / 250, minimum 5, at counselor cost.
> (3) Calculate the district's staffing cost for student wellness and success for that fiscal year as follows: (a) Divide the district's base cost enrolled ADM for that fiscal year by 250; (b) Compute the staffing cost for student wellness and success in accordance with the following formula: (The greater of the quotient obtained under division (E)(3)(a) of this section and 5) X [(the average counselor salary for that fiscal year X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]

**Fact:** Academic co-curricular: statewide spending per pupil (FY 2022) x ADM.
> (4) Calculate the district's academic co-curricular activities cost for that fiscal year as follows: (a) Determine the total amount of spending for academic co-curricular activities reported by city, local, and exempted village school districts to the department using fiscal year 2022 data; (b) Determine the sum of the enrolled ADM of every school district in the state using fiscal year 2022 data as specified under division (E)(4)(a) of this section; (c) Compute the academic co-curricular activities cost in accordance with the following formula: (The amount determined under division (E)(4)(a) of this section / the sum determined under division (E)(4)(b) of this section) X the district's base cost enrolled ADM for the fiscal year for which the academic co-curricular activities cost is computed

**Fact:** Building safety and security: per pupil spending x ADM. The denominator cites (E)(5)(a), apparently a drafting error for (E)(5)(b), which (G)(3)(b) cites.
> (5) Calculate the district's building safety and security cost for that fiscal year as follows: (a) Determine the total amount of spending for building safety and security reported by city, local, and exempted village school districts to the department using fiscal year 2022 data; (b) Determine the sum of the enrolled ADM of every school district in the state that reported the data specified under division (E)(5)(a) of this section using fiscal year 2022 data; (c) Compute the building safety and security cost in accordance with the following formula: (The amount determined under division (E)(5)(a) of this section / the sum determined under division (E)(5)(a) of this section) X the district's base cost enrolled ADM for the fiscal year for which the building safety and security cost is computed

**Fact:** Supplies and academic content: per pupil spending x ADM.
> (6) Calculate the district's supplies and academic content cost for that fiscal year as follows: (a) Determine the total amount of spending for supplies and academic content, excluding supplies for transportation and maintenance, reported by city, local, and exempted village school districts to the department using fiscal year 2022 data; (b) Determine the sum of the enrolled ADM of every school district in the state using fiscal year 2022 data as specified under division (E)(6)(a) of this section; (c) Compute the supplies and academic content cost in accordance with the following formula: (The amount determined under division (E)(6)(a) of this section / the sum determined under division (E)(6)(b) of this section) X the district's base cost enrolled ADM for the fiscal year for which the supplies and academic content cost is computed

**Fact:** Technology: $37.50 per pupil. The component is the sum of (1) to (7).
> (7) Calculate the district's technology cost for that fiscal year in accordance with the following formula: $37.50 X the district's base cost enrolled ADM for that fiscal year (8) Calculate the district's student support base cost for that fiscal year, which equals the sum of divisions (E)(1), (2), (3), (4), (5), (6), and (7) of this section.


### A7. 3317.011(F): leadership and accountability
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.011(F)
- File: act-hb96-enrolled.txt

**Fact:** Superintendent: $160,000 above 4,000 ADM; $80,000 below 500; straight-line between; each x 1.16 plus insurance.
> (1) Calculate the district's superintendent cost for that fiscal year as follows: (a) If the district's base cost enrolled ADM for that fiscal year is greater than 4,000, then the district's superintendent cost shall be equal to [($160,000 X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]. (b) If the district's base cost enrolled ADM for that fiscal year is less than or equal to 4,000 but greater than or equal to 500, the district's superintendent cost shall be equal to the sum of the following: (i) (The district's base cost enrolled ADM for that fiscal year - 500) X {[($160,000 X 1.16) - ($80,000 X 1.16)]/3500}; (ii) ($80,000 X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year. (c) If the district's base cost enrolled ADM is less than 500, then the district's superintendent cost shall be equal to [($80,000 X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year].

**Fact:** Treasurer: same scale with $130,000 and $60,000.
> (2) Calculate the district's treasurer cost for that fiscal year as follows: (a) If the district's base cost enrolled ADM for that fiscal year is greater than 4,000, then the district's treasurer cost shall be equal to [($130,000 X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]. (b) If the district's base cost enrolled ADM for that fiscal year is less than or equal to 4,000 but greater than or equal to 500, the district's treasurer cost shall be equal to the sum of the following: (i) (The district's base cost enrolled ADM for that fiscal year - 500) X {[($130,000 X 1.16) - ($60,000 X 1.16)]/3500}; (ii) ($60,000 X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year. (c) If the district's base cost enrolled ADM is less than 500, then the district's treasurer cost shall be equal to [($60,000 X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year].

**Fact:** Other district administrators: ADM / 750, minimum 2, each at the superintendent amount scaled by the ratio of the two average salaries.
> (3) Calculate the district's other district administrator cost for that fiscal year as follows: (a) Divide the average other district administrator salary for that fiscal year by the average superintendent salary for that fiscal year; (b) Divide the district's base cost enrolled ADM for that fiscal year by 750; (c) Compute the other district administrator cost in accordance with the following formula: {[(The district's superintendent cost for that fiscal year calculated under division (F)(1) of this section - the amount specified under division (A)(10)(c) of this section for that fiscal year) X the quotient obtained under division (F)(3)(a) of this section] + the amount specified under division (A)(10)(c) of this section} X (the greater of the quotient obtained under division (F)(3)(b) of this section and 2)

**Fact:** Fiscal support: ADM / 850, at least 2 and at most 35.
> (4) Calculate the district's fiscal support cost for that fiscal year as follows: (a) Divide the district's base cost enrolled ADM for that fiscal year by 850; (b) Determine the lesser of the following: (i) The maximum of the quotient obtained under division (F)(4)(a) of this section and 2; (ii) 35. (c) Compute the fiscal support cost in accordance with the following formula: The number obtained under division (F)(4)(b) of this section X [(the average bookkeeping and accounting employee salary for that fiscal year X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]

**Fact:** EMIS support: ADM / 5,000, minimum 1.
> (5) Calculate the district's education management information system support cost for that fiscal year as follows: (a) Divide the district's base cost enrolled ADM for that fiscal year by 5,000; (b) Compute the education management information system support cost in accordance with the following formula: (The greater of the quotient obtained under division (F)(5)(a) of this section and 1) X [(the average education management information system support employee salary for that fiscal year X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]

**Fact:** Leadership support: (other administrators, minimum 2, plus 1) / 3, minimum 1.
> (6) Calculate the district's leadership support cost for that fiscal year as follows: (a) Determine the greater of the quotient obtained under division (F)(3)(b) of this section and 2, and add 1 to that number; (b) Divide the number obtained under division (F)(6)(a) of this section by 3; (c) Compute the leadership support cost in accordance with the following formula: (The greater of the quotient obtained under division (F)(6)(b) of this section and 1) X [(the average administrative assistant salary for that fiscal year X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]

**Fact:** Information technology center support: $31 per pupil; component is the sum of (1) to (7).
> (7) Calculate the district's information technology center support cost for that fiscal year in accordance with the following formula: $31 X the district's base cost enrolled ADM for that fiscal year (8) Calculate the district's district leadership and accountability base cost for that fiscal year, which equals the sum of divisions (F)(1), (2), (3), (4), (5), (6), and (7) of this section.


### A8. 3317.011(G) and (H): building leadership and operations; athletics
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.011(G), (H)
- File: act-hb96-enrolled.txt

**Fact:** Building leaders: ADM / 450 at the superintendent amount scaled by the principal salary ratio.
> (1) Calculate the district's building leadership cost for that fiscal year as follows: (a) Divide the average principal salary for that fiscal year by the average superintendent salary for that fiscal year; (b) Divide the district's base cost enrolled ADM for that fiscal year by 450; (c) Compute the building leadership cost in accordance with the following formula: {[(The district's superintendent cost for that fiscal year calculated under division (F)(1) of this section - the amount specified under division (A)(10)(c) of this section for that fiscal year) X the quotient obtained under division (G)(1)(a) of this section] + the amount specified under division (A)(10)(c) of this section for that fiscal year} X the quotient obtained under division (G)(1)(b) of this section

**Fact:** Building leadership support: clerical staff at one per 400 pupils, at least one per building and at most three per building.
> (2) Calculate the district's building leadership support cost for that fiscal year as follows: (a) Divide the district's base cost enrolled ADM for that fiscal year by 400; (b) Determine the number of school buildings in the district for the preceding fiscal year; (c) Compute the building leadership support cost in accordance with the following formula: (i) If the quotient obtained under division (G)(2)(a) of this section is less than the number obtained under division (G)(2)(b) of this section, then the district's building leadership support cost shall be equal to {the number obtained under division (G)(2)(b) of this section for that fiscal year X [(the average clerical staff salary for that fiscal year X 1.16) + the amount specified under division (A)(10)(c) of this section for that fiscal year]}.

**Fact:** Building operations: statewide square feet per pupil x cost per square foot, less the safety amount per pupil, x ADM.
> (3) Calculate the district's building operations cost for that fiscal year as follows: (a) Determine both of the following: (i) The average building square feet per pupil for all city, local, and exempted village school district buildings in the state; (ii) The average cost per square foot for all city, local, and exempted village school district buildings in the state. (b) Compute the building operations cost in accordance with the following formula: The district's base cost enrolled ADM for that fiscal year X [(the number determined under division (G)(3)(a)(i) of this section X the number determined under division (G)(3)(a)(ii) of this section) - (the amount determined under division (E)(5)(a) of this section for that fiscal year/ the sum determined under division (E)(5)(b) of this section for that fiscal year)] (4) Calculate the district's building leadership and operations base cost for that fiscal year, which equals the sum of divisions (G)(1), (2), and (3) of this section.

**Fact:** Athletics, only for eligible districts: statewide athletic spending per pupil x ADM.
> (H) If a district is an eligible school district, the department shall compute the district's athletic co-curricular activities base cost for a fiscal year as follows: (1) Determine the total amount of spending for athletic co-curricular activities reported by city, local, and exempted village school districts to the department for that fiscal year; (2) Determine the sum of the enrolled ADM of every school district in the state for that fiscal year; (3) Compute the district's athletic co-curricular activities base cost in accordance with the following formula: (The amount determined under division (H)(1) of this section / the sum determined under division (H)(2) of this section) X the district's base cost enrolled ADM for the fiscal year for which the funds for athletic co-curricular activities are computed


### A9. Section 265.450: per-pupil denominators
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96 Section 265.450
- File: act-hb96-enrolled.txt

**Fact:** FY 2026-2027: the per-pupil amounts divide by the ADM of only the districts that reported the data.
> Section 265.450. Notwithstanding anything to the contrary in section 3317.011 of the Revised Code, for fiscal years 2026 and 2027, the Department of Education and Workforce shall do all of the following: (A) Calculate a school district's academic co-curricular activities cost under division (E)(4) of that section using the sum of the enrolled ADM of every school district that reported the data specified in division (E)(4)(a) of that section; (B) Calculate a district's supplies and academic content cost under division (E)(6) of that section using the sum of the enrolled ADM of every school district that reported the data specified in division (E)(6)(a) of that section; (C) Calculate a district's athletic co-curricular activities base cost under division (H) of that section using the sum of the enrolled ADM of every school district that reported the data specified in division (H)(2) of that section; (D) Calculate a district's building operations cost under division (G)(3) of that section using the sum of the enrolled ADM of every city, local, and exempted village school district that reported the data specified in divisions (G)(3)(a)(i) and (ii) of that section.


### A10. R.C. 3317.018: statewide average base cost per pupil
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.018
- File: act-hb96-enrolled.txt

**Fact:** The statewide averages for FY 2025, 2026 and 2027 are frozen at the FY 2024 calculation.
> Sec. 3317.018. (A) The statewide average base cost per pupil shall be determined as follows: (1) For fiscal year 2024, the statewide average base cost per pupil shall be equal to the sum of the aggregate base cost calculated for all city, local, and exempted village school districts in the state for that fiscal year under section 3317.011 of the Revised Code divided by the sum of the base cost enrolled ADMs of all of the city, local, and exempted village school districts in the state for that fiscal year. (2) For fiscal years 2025, 2026, and 2027, the statewide average base cost per pupil shall be equal to the amount calculated under division (A)(1) of this section. (B) The statewide average career-technical base cost per pupil shall be determined as follows: (1) For fiscal year 2024, the statewide average career-technical base cost per pupil shall be equal to the sum of the aggregate base cost calculated for all joint vocational school districts in the state for that fiscal year under section 3317.012 of the Revised Code divided by the sum of the base cost enrolled ADMs of all of the joint vocational school districts in the state for that fiscal year. (2) For fiscal years 2025, 2026, and 2027, the statewide average career-technical base cost per pupil shall be equal to the amount calculated under division (B)(1) of this section.


### A11. LSC Greenbook: inputs and statewide averages
- Type: agency document (Legislative Budget Office), as enacted H.B. 96
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-edu-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: Overview, 'Base cost and distribution of state share'
- File: a-greenbook.txt

**Fact:** FY 2022 inputs retained.
> The budget retains the use of FY 2022 data for the various statewide average salary and spending inputs that comprise a district’s calculated base cost, which is a formula-determined measure of the total state and local cost to educate a typically developing student.

**Fact:** Statewide averages for FY 2026-2027: $8,242 and $9,856 (rounded).
> The budget maintains the use of the FY 2024 statewide average amounts ($8,242 and $9,856, respectively) in FY 2026 and FY 2027.


### A12. DEW line-by-line guide, FY 2027: statewide average and teacher cost
- Type: agency document, September 23, 2026
- URL: https://education.ohio.gov (saved as dl/fy27-line-by-line-guide.pdf; URL not recorded by this researcher)
- Accessed: 2026-12-26
- Pinpoint: pp. 6-11
- File: a-guide.txt

**Fact:** Guide: the statewide averages are not recalculated for FY 2026-2027.
> *Per Am. Sub. HB 96 in FY26 and FY27 the Statewide Average Base Cost Per-Pupil and Statewide Average Career Technical Base Cost Per-Pupil are not calculated. The statewide average per-pupil amounts used in FY25 continue to be used in FY26 and FY27.

**Fact:** Guide: average teacher cost $96,058.46 from salary $68,022.22 plus 16 percent benefits and insurance.
> ratios applied against an average teacher base cost of $96,058.46. The average teacher base cost is the sum of the statewide average teacher salary of $68,022.22, 16% for benefits

**Statewide values used in the FY 2027 payment file** (pay-Base_Cost.csv, columns s1 to s6g; inputs FY 2022 except where noted):

| Input | Value | Input | Value |
|---|---|---|---|
| Statewide average base cost per pupil (s3) | $8,241.61 | Statewide average CTE base cost per pupil | $9,855.62 |
| Insurance (s4) | $17,152.68 | Superintendent salary (s5a) | $123,639.30 |
| Other administrator (s5b) | $100,368.71 | Principal (s5c) | $97,627.89 |
| Teacher (s5d) | $68,022.22 | Counselor (s5e) | $68,712.57 |
| Librarian (s5f) | $74,063.83 | EMIS support (s5g) | $55,972.97 |
| Bookkeeping (s5h) | $49,696.52 | Administrative assistant (s5i) | $45,333.05 |
| Clerical (s5j) | $34,356.24 | Academic co-curricular per pupil (s6a) | $48.09 |
| Athletic per pupil (s6b) | $192.21 | Safety per pupil (s6c) | $36.20 |
| Supplies per pupil (s6d) | $243.81 | Technology (s6e) / ITC (s6f) | $37.50 / $31 |
| Building operations per pupil before the safety deduction (s6g) | $1,418.16 | | |

CALCULATION: the file's statewide aggregate base cost $11,757,596,896.45 / statewide base cost ADM 1,423,312.9 = $8,260.73. That is the FY 2027 district average, not the frozen $8,241.61 used for categorical aid.

Rounding the department applies (found by the rebuild, not stated in statute or guide): every funded staff count is rounded to two decimals before it is priced, and the average teacher cost is rounded to $96,058.46.


## 3. Local capacity and state share (R.C. 3317.017, 3317.022(A)(1))

### A13. R.C. 3317.017: per-pupil local capacity
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.017(A)
- File: act-hb96-enrolled.txt

**Fact:** Applies only FY 2026 and 2027.
> Sec. 3317.017. This section shall apply only for fiscal years 2026 and 2027.

**Fact:** Step 1, valuation per pupil: the lesser of the three-year average or the latest year's taxable value, divided by base cost enrolled ADM.
> (1) Calculate the district's valuation per pupil for that fiscal year as follows: (a) Determine the minimum of the district's three-year average valuation for the fiscal year for which the calculation is made and the district's taxable value for the most recent tax year for which data is available; (b) Divide the amount determined under division (A)(1)(a) of this section by the district's base cost enrolled ADM for the fiscal year for which the calculation is made.

**Fact:** Step 2, income per pupil: the lesser of the three-year average or latest total federal adjusted gross income, divided by base cost ADM.
> (2) Calculate the district's local share federal adjusted gross income per pupil for that fiscal year as follows: (a) Determine the minimum of the following: (i) The average of the total federal adjusted gross income of the district's residents for the three most recent tax years for which data is available, as certified under section 3317.021 of the Revised Code; (ii) The total federal adjusted gross income of the district's residents for the most recent tax year for which data is available, as certified under section 3317.021 of the Revised Code. (b) Divide the amount determined under division (A)(2)(a) of this section by the district's base cost enrolled ADM for the fiscal year for which the calculation is made.

**Fact:** Step 3, adjusted income per pupil: median income x number of returns, divided by base cost ADM.
> (3) Calculate the district's adjusted local share federal adjusted gross income per pupil for that fiscal year as follows: (a) Determine both of the following: (i) The median federal adjusted gross income of the district's residents for the most recent tax year for which data is available, as certified under section 3317.021 of the Revised Code; (ii) The number of state tax returns filed by taxpayers residing in the district for the most recent tax year for which data is available, as certified under section 3317.021 of the Revised Code. (b) Compute the product of divisions (A)(3)(a)(i) and (ii) of this section; (c) Divide the amount determined under division (A)(3)(b) of this section by the district's base cost enrolled ADM for the fiscal year for which the calculation is made.

**Fact:** Step 4, local capacity percentage: ratio of district median income to the median of district medians. 2.5 percent at or above the 40th highest ratio; sliding 2.25 to 2.5 percent above 1.0; ratio x 2.25 percent at or below 1.0.
> (4) Calculate the district's per-pupil local capacity percentage as follows: (a) Determine the median of the median federal adjusted gross incomes determined for all districts statewide under division (A)(3)(a)(i) of this section for that fiscal year; (b) Divide the district's median federal adjusted gross income for that fiscal year determined under division (A)(3)(a)(i) of this section by the median federal adjusted gross income for all districts statewide determined under division (A)(4)(a) of this section; (c) Rank all school districts in order of the ratios calculated under division (A)(4)(b) of this section, from the district with the highest ratio calculated under division (A)(4)(b) of this section to the district with the lowest ratio calculated under division (A)(4)(b) of this section; (d) Determine the district's per-pupil local capacity percentage as follows: (i) If the ratio calculated for the district under division (A)(4)(b) of this section is greater than or equal to the ratio calculated under division (A)(4)(b) of this section for the district with the fortieth highest ratio as determined under division (A)(4)(c) of this section, the district's per-pupil local capacity percentage shall be equal to 0.025. (ii) If the ratio calculated for the district under division (A)(4)(b) of this section is less than the ratio calculated under division (A)(4)(b) of this section for the district with the fortieth highest ratio as determined under division (A)(4)(c) of this section but greater than 1.0, the district's per-pupil local capacity percentage shall be equal to an amount calculated as follows: {[(The ratio calculated for the district under division (A)(4)(b) of this section - 1) X 0.0025]/ (the ratio calculated under division (A)(4)(b) of this section for the district with the fortieth highest ratio as determined under division (A)(4)(c) of this section – 1)} + 0.0225 (iii) If the ratio calculated for the district under division (A)(4)(b) of this section is less than or equal to 1.0, the district's per-pupil local capacity percentage shall be equal to the amount calculated under division (A)(4)(b) of this section times 0.0225.

**Fact:** Step 5: 60 percent weight on valuation, 20 on income, 20 on adjusted median income.
> (5) Calculate the district's per-pupil local capacity amount for that fiscal year as follows: (The district's valuation per pupil calculated under division (A)(1) of this section for that fiscal year X the district's per-pupil local capacity percentage calculated under division (A)(4) of this section X 0.60) + (the district's local share federal adjusted gross income per pupil calculated under division (A)(2) of this section for that fiscal year X the district's per-pupil local capacity percentage calculated under division (A)(4) of this section X 0.20 ) + (the district's adjusted local share federal adjusted gross income per pupil calculated under division (A)(3) of this section for that fiscal year X the district's per-pupil local capacity percentage calculated under division (A)(4) of this section X 0.20)


### A14. R.C. 3317.017(B)-(C) and 3317.022(A)(1): state share, 10 percent minimum
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.017(B), (C); 3317.022(A)(1)(a)
- File: act-hb96-enrolled.txt

**Fact:** State share of base cost. If local capacity exceeds 90 percent of base cost per pupil, the state pays 10 percent; otherwise the difference. Either way it is multiplied by current enrolled ADM.
> (B) The department shall compute a city, local, or exempted village school district's state share for a fiscal year as follows: (1) If the district's per-pupil local capacity amount for that fiscal year divided by the district's base cost per pupil for that fiscal year is greater than 0.90, then the district's state share shall be equal to (the district's base cost per pupil for that fiscal year X 0.10 X the district's enrolled ADM for that fiscal year). (2) If the district's per-pupil local capacity amount for that fiscal year divided by the district's base cost per pupil for that fiscal year is less than or equal to 0.90, then the district's state share for that fiscal year shall be equal to [(the district's base cost per pupil for that fiscal year - the district's per-pupil local capacity amount for that fiscal year) X the district's enrolled ADM for that fiscal year].

**Fact:** State share percentage, with a floor of 0.10. It equalizes special education, English learner, gifted and CTE aid.
> (C) The department shall compute a city, local, or exempted village school district's state share percentage for a fiscal year as follows: (the district's base cost per pupil amount for that fiscal year - the district's per pupil local capacity amount for that fiscal year)/(the district's base cost per pupil amount for that fiscal year). If the result is less than 0.10, the state share percentage shall be 0.10.

**Fact:** 3317.022 pays that state share in FY 2026-2027; from FY 2028 the manner is left to the General Assembly.
> (1)(a) If the funding unit is a city, local, or exempted village school district, the district's state share, which is equal to the following: (i) For fiscal years 2026 and 2027, the amount calculated under division (B) of section 3317.017 of the Revised Code; (ii) For fiscal year 2028 and each fiscal year thereafter, an amount calculated in a manner determined by the general assembly.


### A15. R.C. 3317.021: tax data certified
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.021(A)
- File: act-hb96-enrolled.txt

**Fact:** The tax commissioner certifies to DEW by June 1 the values and resident income used here.
> Sec. 3317.021. (A) On or before the first day of June of each year, the tax commissioner shall certify to the department of education and workforce and the office of budget and management the information described in divisions (A)(1) to (5) of this section for each city, exempted village, and local school district, and the information required by divisions (A)(1) and (2) of this section for each joint vocational school district, and it shall be used, along with the information certified under division (B) of this section, in making the computations for the district under this chapter.

**Fact:** Income items certified, including (FY 2026-2027) the number of returns.
> (5) The median federal adjusted gross income of the residents of the school district, based on tax returns filed by the residents of the district, for the most recent year for which this information is available, and the median Ohio adjusted gross income of the residents of the school district determined on the basis of tax returns filed for the second preceding tax year by the residents of the district. (6) For fiscal years 2026 and 2027, the number of state tax returns filed by the residents of the district for the most recent year for which this information is available.

**Fact:** Return count.
> (6) For fiscal years 2026 and 2027, the number of state tax returns filed by the residents of the district for the most recent year for which this information is available.

In the FY 2027 file: taxable values are tax years 2025, 2024 and 2023; income is tax years 2024, 2023 and 2022; statewide median of district median incomes $54,182; 40th highest ratio 1.48226348 (pay-Local_Capacity.csv, columns V2 to V4, I2 to I4, I7, C5). The percentage (C6) carries eight decimals.


## 4. Targeted assistance (R.C. 3317.0217; FY 2026 and 2027)

### A16. R.C. 3317.0217
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.0217
- File: act-hb96-enrolled.txt

**Fact:** Two parts added together.
> (A) For each fiscal year, the department of education and workforce shall compute targeted assistance funds for city, local, and exempted village school districts, in accordance with the following formula: A district's capacity amount for that fiscal year calculated under division (B) of this section + a district's wealth amount for that fiscal year calculated under division (C) of this section

**Fact:** Weighted wealth: 0.6 x valuation + 0.4 x income (the lesser-of amounts from 3317.017); capacity index = statewide median / district.
> (B) The department shall calculate each district's capacity amount for a fiscal year as follows: (1) Calculate each district's weighted wealth for that fiscal year, which equals the following sum: (The amount determined for the district for that fiscal year under division (A)(1)(a) of section 3317.017 of the Revised Code X 0.6) + (the amount determined for the district for that fiscal year under division (A)(2)(a) of section 3317.017 of the Revised Code X 0.4) (2) Determine the median weighted wealth of all school districts in this state for that fiscal year; (3) Compute each district's capacity index for that fiscal year by dividing the median weighted wealth of all school districts in this state for that fiscal year by the district's weighted wealth for that fiscal year;

**Fact:** Capacity amount: zero if index below 1 or ADM below 200; otherwise 8 mills on the gap to the median, at 5 percent (ADM 200-400), sliding (400-600) or 100 percent (600 and up).
> (4) Compute each district's capacity amount for that fiscal year as follows: (a) The district's capacity amount shall be zero if the district satisfies either of the following criteria for that fiscal year: (i) The district's capacity index is less than 1. (ii) The district's enrolled ADM is less than 200. (b) If the district does not satisfy either of the criteria specified in division (B)(4)(a) of this section for that fiscal year, the district's capacity amount for that fiscal year shall be calculated as follows: (i) Compute the following amount for the district: (The median weighted wealth of all school districts in this state for that fiscal year X 0.008) – (the district's weighted wealth for that fiscal year X 0.008) (ii) If the district's enrolled ADM for that fiscal year is greater than or equal to 200 but less than or equal to 400, the district's capacity amount for that fiscal year shall be equal to 0.05 X the amount computed under division (B)(4)(b)(i) of this section. (iii) If the district's enrolled ADM for that fiscal year is greater than 400 and less than 600, the district's capacity amount for that fiscal year shall be calculated in accordance with the following formula: {[0.95 X (the district's enrolled ADM for that fiscal year – 400)/200] + 0.05} X the amount computed under division (B)(4)(b)(i) of this section (iv) If the district's enrolled ADM for that fiscal year is greater than or equal to 600, the district's capacity amount for that fiscal year shall be equal to the amount computed under division (B)(4)(b)(i) of this section.

**Fact:** Wealth amount: weighted wealth per pupil (ADM less open enrollment in, plus open enrollment out); index = median / district; zero below 0.8; otherwise (median x 0.014 - district x 0.0112) x enrolled ADM.
> (C) The department shall calculate each district's wealth amount for a fiscal year as follows: (1) Calculate each district's weighted wealth per pupil for that fiscal year, which equals the following quotient: The district's weighted wealth for that fiscal year calculated under division (B)(1) of this section/ (the district's enrolled ADM for that fiscal year - the students described in division (A)(1)(b) of section 3317.03 of the Revised Code + the students described in division (A)(2)(d) of section 3317.03 of the Revised Code) (2) Determine the median weighted wealth per pupil of all school districts in this state for that fiscal year; (3) Compute each district's wealth index for that fiscal year by dividing the median weighted wealth per pupil of all school districts in this state for that fiscal year by the district's weighted wealth per pupil for that fiscal year; (4) Compute each district's wealth amount for that fiscal year, as follows: (a) If the district's wealth index computed under division (C)(3) of this section for that fiscal year is less than 0.8, the district's wealth amount for that fiscal year shall be zero. (b) If the district's wealth index computed under division (C)(3) of this section for that fiscal year is greater than or equal to 0.8, the district's wealth amount for that fiscal year shall be calculated in accordance with the following formula: [(The median weighted wealth per pupil of all school districts in this state for that fiscal year X 0.014) – (the district's weighted wealth per pupil for that fiscal year X 0.0112)] X the district's enrolled ADM for that fiscal year


### A17. LSC Greenbook: changes to the formula
- Type: agency document
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-edu-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: Overview, 'Traditional school districts'
- File: a-greenbook.txt

**Fact:** H.B. 96 completes the phase-in in FY 2027, changes the DPIA count, eliminates supplemental targeted assistance and gifted professional development, and adds the base funding and enrollment growth supplements. Estimated traditional district foundation aid: $8.15 billion FY 2026, $8.26 billion FY 2027.
> The budget completes the incremental phase-in of the formula in FY 2027, modifies the count of students for purposes of calculating disadvantaged pupil impact aid (DPIA), eliminates supplemental targeted assistance and gifted professional development payments, and establishes two supplemental payments (a base funding supplement and an enrollment growth supplement) as part of the foundation aid formula. Overall state foundation aid for traditional school districts is estimated at $8.15 billion in FY 2026 and $8.26 billion in FY 2027, representing annual increases of $32.5 million (0.4%) and $109.0 million (1.3%), respectively.

FY 2027 file: statewide median weighted wealth $391,902,972.80; median per pupil $282,971.65 (pay-Targeted_Assistance.csv, s1, s2). The rebuild reproduces both when the two island districts with zero enrolled ADM are left out and the per-pupil divisor is rounded to two decimals.


## 5. Special education (FY 2026 and 2027)

### A18. R.C. 3317.013: category multiples
- Type: statute, as enacted by H.B. 110, 134th G.A. (not reprinted in H.B. 33 or H.B. 96)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_134/legislation/hb110/07_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.013(A)-(F)
- File: a-hb110-3317.013.txt

**Fact:** The six multiples, applied to the frozen statewide average base cost.
> Sec. 3317.013. The multiples for the following categories of special education programs, as these programs are defined for purposes of Chapter 3323. of the Revised Code, are as follows: (A) A multiple of 0.2435 for students whose primary or only identified disability is a speech and language disability, as this term is defined pursuant to Chapter 3323. of the Revised Code; (B) A multiple of 0.6179 for students identified as specific learning disabled or developmentally disabled, as these terms are defined pursuant to Chapter 3323. of the Revised Code, identified as having an other health impairment-minor, or identified as a preschool child who is developmentally delayed; (C) A multiple of 1.4845 for students identified as hearing disabled or severe behavior disabled, as these terms are defined pursuant to Chapter 3323. of the Revised Code; (D) A multiple of 1.9812 for students identified as vision impaired, as this term is defined pursuant to Chapter 3323. of the Revised Code, or as having an other health impairment-major; (E) A multiple of 2.6830 for students identified as orthopedically disabled or as having multiple disabilities, as these terms are defined pursuant to Chapter 3323. of the Revised Code; (F) A multiple of 3.9554 for students identified as autistic, having traumatic brain injuries, or as both visually and hearing impaired, as these terms are defined pursuant to Chapter 3323. of the Revised Code.


### A19. R.C. 3317.022(A)(3): special education aid
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.022(A)(3)
- File: act-hb96-enrolled.txt

**Fact:** Each category: ADM x multiple x statewide average base cost x state share percentage.
> (3) If the funding unit is a city, local, or exempted village school district or the community and STEM school unit, additional state aid for special education and related services provided under Chapter 3323. of the Revised Code calculated as follows: (a) For fiscal years 2026 and 2027, the sum of the following: (i) The funding unit's category one special education ADM X the multiple specified in division (A) of section 3317.013 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage; (ii) The funding unit's category two special education ADM X the multiple specified in division (B) of section 3317.013 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage; (iii) The funding unit's category three special education ADM X the multiple specified in division (C) of section 3317.013 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage; (iv) The funding unit's category four special education ADM X the multiple specified in division (D) of section 3317.013 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage; (v) The funding unit's category five special education ADM X the multiple specified in division (E) of section 3317.013 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage; (vi) The funding unit's category six special education ADM X the multiple specified in division (F) of section 3317.013 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage. (b) For fiscal year 2028


### A20. R.C. 3317.0215: 10 percent set-aside
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.0215
- File: act-hb96-enrolled.txt

**Fact:** FY 2026-2027: 10 percent of a district's special education aid is withheld.
> (A)(1) For fiscal years 2026 and 2027, the department of education and workforce shall withhold from the aggregate amount paid for a fiscal year to each city, local, exempted village, and joint vocational school districtan amount equal to the following: (a) In the case of a city, local, or exempted village school district, the aggregate amount of special education funding paid to the district under division (A)(3) of section 3317.022 of the Revised Code times 0.10, subject to any funding limitations enacted by the general assembly to the computation.

**Fact:** Withheld money pays threshold (catastrophic) cost claims and joint vocational excess costs.
> (B) For fiscal years 2026 and 2027, the department shall use the amount of funds withheld under division (A) of this section for purposes of section 3317.0214 of the Revised Code and division (B) of section 3317.16 of the Revised Code.

**Fact:** Community and STEM schools: 5 percent withheld; unused money returned in proportion.
> (C)(1) For fiscal years 2026 and 2027, the department shall withhold from the aggregate amount paid for a fiscal year to each community school established under Chapter 3314. of the Revised Code and STEM school established under Chapter 3326. of the Revised Code an amount equal to the aggregate amount of special education funding paid to the school under division (A)(1)(b) of section 3317.026 of the Revised Code times 0.05, subject to any funding limitations enacted by the general assembly to the computation. (2) For fiscal year 2028 and each fiscal year thereafter, the department shall withhold from the aggregate amount paid for a fiscal year to each community school and STEM school an amount determined by the general assembly, if any, for purposes of this section. (D)(1) For fiscal years 2026 and 2027, the department shall use the amount of funds withheld under division (C) of this section for purposes of division (C)(1) of section 3314.08 of the Revised Code and section 3326.34 of the Revised Code. Any unused funds shall be redistributed by the department, in a manner determined by the department, to community schools and STEM schools in the same proportion that the funds were originally contributed.


### A21. R.C. 3317.0214: threshold cost aid
- Type: statute, as printed in H.B. 33, 135th G.A. (not reprinted in H.B. 96)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_135/legislation/hb33/06_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.0214
- File: a-hb33-3317.0214.txt

**Fact:** Categories two to six: half the cost above the threshold, plus half x the state share percentage.
> (A) The department of education and workforce shall compute and pay in accordance with this section additional state aid to school districts for students in categories two through six special education ADM. If a district's costs for the fiscal year for a student in its categories two through six special education ADM exceed the threshold catastrophic cost for serving the student, the district may submit to the department documentation, as prescribed by the department, of all its costs for that student. Upon submission of documentation for a student of the type and in the manner prescribed, the department shall pay to the district an amount equal to the sum of the following: (1) One-half of the district's costs for the student in excess of the threshold catastrophic cost; (2) The product of one-half of the district's costs for the student in excess of the threshold catastrophic cost multiplied by the district's state share percentage.

**Fact:** Thresholds: $27,375 (categories two to five), $32,850 (category six).
> (B) For purposes of division (A) of this section, the threshold catastrophic cost for serving a student equals: (1) For a student in the school district's category two, three, four, or five special education ADM, twenty-seven thousand three hundred seventy-five dollars; (2) For a student in the district's category six special education ADM, thirty-two thousand eight hundred fifty dollars.

**Fact:** Only IEP education and related services costs count; no legal fees.
> (C) The district shall report under division (A) of this section, and the department shall pay for, only the costs of educational expenses and the related services provided to the student in accordance with the student's individualized education program. Any legal fees, court costs, or other costs associated with any cause of action relating to the student may not be included in the amount.


### A22. R.C. 3317.0213: preschool special education
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.0213
- File: act-hb96-enrolled.txt

**Fact:** Ages three to under six, not in kindergarten.
> Sec. 3317.0213. (A) The department of education and workforce shall compute and pay in accordance with this section additional state aid for preschool children with disabilities to each city, local, and exempted village school district and to each institution, as defined in section 3323.091 of the Revised Code. Funding shall be provided for children who are not enrolled in kindergarten and who are under age six on the thirtieth day of September of the academic year, or on the first day of August of the academic year if the school district in which the child is enrolled has adopted a resolution under division (A)(3) of section 3321.01 of the Revised Code, but not less than age three on the first day of December of the academic year.

**Fact:** $4,000 per child (not equalized) plus category multiple x statewide average x state share percentage x 0.50.
> For fiscal years 2026 and 2027, the additional state aid shall be calculated under the following formula: ($4,000 X the number of students who are preschool children with disabilities) + the sum of the following: (1) The district's or institution's category one special education students who are preschool children with disabilities X the multiple specified in division (A) of section 3317.013 of the Revised Code X the statewide average base cost per pupil for that fiscal year X the district's state share percentage X 0.50;

**Fact:** Funds go to an ESC by authorization, and are deducted for a county DD board that serves the children.
> (B) If an educational service center is providing services to students who are preschool children with disabilities under agreement with the city, local, or exempted village school district in which the students are entitled to attend school, that district may authorize the department to transfer funds computed under this section to the service center providing those services. (C) If a county DD board is providing services to students who are preschool children with disabilities under agreement with the city, local, or exempted village school district in which the students are entitled to attend school, the department shall deduct from the district's payment computed under division (A) of this section the total amount of those funds that are attributable to the students served by the county DD board and pay that amount to that board.

**Fact:** Paid from the remainder of GRF item 200540 after its earmarks.
> The remainder of appropriation item 200540, Special Education Enhancements, shall be distributed by the Department of Education and Workforce to school districts and institutions, as defined in section 3323.091 of the Revised Code, for preschool special education funding under section 3317.0213 of the Revised Code.

Preschool special education and threshold cost are outside the core formula and any phase-in or guarantee. FY 2027 file: preschool proration factor 1. Set-aside, December 2026: $76,458,844.17 (CALCULATION, sum of 609 districts).


## 6. Disadvantaged pupil impact aid (DPIA)

### A23. R.C. 3317.022(A)(4) and 3317.02(I): DPIA and the index
- Type: statute, as amended by H.B. 455, 136th G.A. (enacted; effective October 9, 2026; current law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.02(I); 3317.022(A)(4) is in H.B. 96
- File: act-hb455-enrolled.txt

**Fact:** Index: square of (district share of economically disadvantaged students / statewide share). The statewide figure includes community and STEM students.
> (I)(1) "Economically disadvantaged index for a school district" means the following: (a) For fiscal years 2026 and 2027, the square of the quotient of that district's percentage of students in its enrolled ADM who are identified as economically disadvantaged as defined by the department of education and workforce, divided by the percentage of students in the statewide ADM identified as economically disadvantaged. For purposes of this calculation: (i) For a city, local, or exempted village school district, the "statewide ADM" equals the sum of the following: (I) The enrolled ADM for all city, local, and exempted village school districts combined; (II) The statewide enrollment of students in community schools established under Chapter 3314. of the Revised Code; (III) The statewide enrollment of students in science, technology, engineering, and mathematics schools established under Chapter 3326. of the Revised Code.


### A24. R.C. 3317.022(A)(4)
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.022(A)(4)(a)
- File: act-hb96-enrolled.txt

**Fact:** $422 x index x economically disadvantaged students (FY 2026-2027).
> (a) If the funding unit is a city, local, or exempted village school district, an amount equal to the following: (i) For fiscal years 2026 and 2027, the following product: $422 X (the district's economically disadvantaged index) X the number of students who are economically disadvantaged as certified under division (B)(21) of section 3317.03 of the Revised Code


### A25. Section 265.215: weighted disadvantaged count
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96 Section 265.215
- File: act-hb96-enrolled.txt

**Fact:** Directly certified ADM: students categorically eligible for free meals.
> (1) "Directly certified ADM" means the average daily membership of students enrolled in a district or school for a fiscal year who are certified as categorically eligible for free meals as described in 7 C.F.R. 245.6 or successor regulations, as determined by the Department of Education and Workforce.

**Fact:** Overrides the count: FY 2025 reported disadvantaged ADM x 0.75 (FY 2026) or 0.65 (FY 2027) plus directly certified ADM x 0.25 or 0.35.
> (C) Notwithstanding anything in the Revised Code to the contrary, for fiscal years 2026 and 2027, the average daily membership of economically disadvantaged students for a qualifying public school is the average daily membership of economically disadvantaged students certified or reported to the Department for fiscal year 2025 under section 3314.08, 3317.03, or 3326.32 of the Revised Code. The Department shall calculate disadvantaged pupil impact aid for each qualifying public school under section 3317.022, 3317.026, or 3317.16 of the Revised Code for fiscal years 2026 and 2027, as follows: (The qualifying public school's average daily membership of economically disadvantaged students X 0.75 for fiscal year 2026 or 0.65 for fiscal year 2027) + (The qualifying public school's directly certified ADM for the fiscal year X 0.25 for fiscal year 2026 or 0.35 for fiscal year 2027)

**Fact:** New community schools use directly certified ADM only.
> (D) Notwithstanding anything in the Revised Code to the contrary, for fiscal years 2026 and 2027, the Department shall calculate disadvantaged pupil impact aid for each newly opened community school under sections 3317.022 and 3317.026 of the Revised Code using the school's directly certified ADM for the fiscal year.


### A26. R.C. 3317.25: DPIA spending rules
- Type: statute, as amended by H.B. 455, 136th G.A. (enacted; effective October 9, 2026; current law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.25(B), (C)
- File: act-hb455-enrolled.txt

**Fact:** FY 2026-2027: DPIA must be spent on listed initiatives (a) to (q).
> (B)(1) For fiscal years 2026 and 2027, a city, local, exempted village, or joint vocational school district, community school, or STEM school shall spend the disadvantaged pupil impact aid it receives for any of the following initiatives or a combination of any of the following initiatives: (a) Extended school day and school year; (b) Reading improvement and intervention that is aligned with the science of reading and evidence-based strategies for effective literacy instruction; (c) Instructional technology or blended learning; (d) Professional development in the science of reading and evidence-based strategies for effective literacy instruction for teachers of students in kindergarten through third grade; (e) Dropout prevention; (f) School safety and security measures; (g) Community learning centers that address barriers to learning; (h) Academic interventions for students in any of grades six through twelve; (i) Employment of an individual who has successfully completed the bright new leaders for Ohio schools program as a principal or an assistant principal under section 3319.272 of the Revised Code; (j) Mental health services, including telehealth services, community-based behavioral health services, and recovery supports; (k) Culturally appropriate, evidence-based or evidence-informed prevention services, including youth-led programming and curricula to promote mental health and prevent substance use and suicide, and trauma-informed services; (l) Services for homeless youth; (m) Services for child welfare involved youth; (n) Community liaisons or programs that connect students to community resources, including behavioral wellness coordinators and city connects, communities in schools, and other similar programs; (o) Physical health care services, including telehealth services and community-based health services; (p) Family engagement and support services; (q) Student services provided prior to or after the regularly scheduled school day or any time school is not in session, including mentoring programs.

**Fact:** A plan must be coordinated with at least one listed community partner.
> (C)(1) For fiscal years 2026 and 2027, each city, local, exempted village, and joint vocational school district, community school, and STEM school that is subject to the requirements of this section shall develop a plan for utilizing the disadvantaged pupil impact aid it receives in coordination with at least one of the following community partners: (a) A board of alcohol, drug addiction, and mental health services established under Chapter 340. of the Revised Code; (b) An educational service center; (c) A county board of developmental disabilities; (d) A community mental health prevention or treatment provider; (e) A board of health of a city or general health district; (f) A county department of job and family services; (g) A nonprofit organization with experience serving children; (h) A public hospital agency.


### A27. R.C. 3317.26: student wellness and success funds
- Type: statute, as printed in H.B. 33, 135th G.A. (not reprinted in H.B. 96)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_135/legislation/hb33/06_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.26(C), (D)
- File: a-hb33-3317.26.txt

**Fact:** The wellness and success part of the base cost state share is restricted to DPIA initiatives (j) to (q), at least half on (j) or (o) (mental health; physical health).
> (C) In each fiscal year, a city, local, exempted village or joint vocational school district, community school, or STEM school shall spend the student wellness and success funds it receives for any of the initiatives, or a combination of any of the initiatives, described in divisions (B)(1)(j) to (q) of section 3317.25 of the Revised Code. (D) Not less than fifty per cent of the amount determined under division (B) of this section shall be spent on initiatives described under division (B)(1)(j) or (o) of section 3317.25 of the Revised Code, or a combination of both.


## 7. Phase-in, funding bases, guarantees, supplements

### A28. R.C. 3317.022: how the payment is assembled
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.022, opening paragraphs
- File: act-hb96-enrolled.txt

**Fact:** FY 2026-2027: funding base + (components other than DPIA - general funding base) x general phase-in + (DPIA - DPIA base) x DPIA phase-in.
> The district's funding base + [(the district's state core foundation funding components for that fiscal year calculated under divisions (A)(1), (2), (3), (5), (6), (7), and (8) of this section - the district's general funding base calculated in accordance with division (N)(1) of section 3317.02 of the Revised Code) X the district's general phase-in percentage for that fiscal year] + [(the district's disadvantaged pupil impact aid for that fiscal year calculated under division (A)(4) of this section – the district's disadvantaged pupil impact aid funding base calculated in accordance with division (N)(2) of section 3317.02 of the Revised Code) X the district's phase-in percentage for disadvantaged pupil impact aid for that fiscal year]


### A29. Section 265.220: phase-in percentages
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96 Section 265.220
- File: act-hb96-enrolled.txt

**Fact:** General and DPIA phase-in: 83.33 percent FY 2026, 100 percent FY 2027. At 100 percent the funding base cancels out of the formula.
> For purposes of division (X)(1) of section 3317.02 of the Revised Code, the General Assembly has determined that the general phase-in percentage for fiscal year 2026 shall be 83.33 per cent and the general phase-in percentage for fiscal year 2027 shall be 100 per cent.

**Fact:** DPIA phase-in.
> For purposes of division (X)(2) of section 3317.02 of the Revised Code, the General Assembly has determined that the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2026 shall be 83.33 per cent and the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2027 shall be 100 per cent.


### A30. R.C. 3317.02(N): funding base
- Type: statute, as amended by H.B. 455, 136th G.A. (enacted; effective October 9, 2026; current law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.02(N)
- File: act-hb455-enrolled.txt

**Fact:** The traditional district funding base: general funding base (FY 2020 amounts less deductions for community, STEM, scholarship and open enrollment students) plus the DPIA funding base.
> (N) For fiscal years 2026 and 2027, "funding base" means, for a city, local, or exempted village school district, the sum of the following as calculated by the department: (1) The district's "general funding base," which equals the amount calculated as follows: (a) Compute the sum of the following: (i) The amount calculated for the district for fiscal year 2020 under division (A)(1) of Section 265.220 of H.B. 166 of the 133rd general assembly after any adjustments required under Section 265.227 of H.B. 166 of the 133rd general assembly and prior to any funding reductions authorized by Executive Order 2020-19D, "Implementing Additional Spending Controls to Balance the State Budget" issued on May 7, 2020; (ii) For fiscal years 2026 and 2027, the district's payments for fiscal year 2020 under divisions (C)(1), (3), and (4) of section 3313.981 of the Revised Code as those divisions existed prior to September 30, 2021. (b) Subtract from the amount calculated in division (N)(1)(a) of this section the sum of the following: (i) The following difference: (The amount paid to the district under division (A)(5) of section 3317.022 of the Revised Code, as that division existed prior to September 30, 2021, for fiscal year 2019) - (the amounts deducted from the district and paid to a community school under division (C)(1)(e) of section 3314.08 of the Revised Code or a science, technology, engineering, and mathematics school under division (E) of section 3326.33 of the Revised Code as those divisions existed prior to September 30, 2021, for fiscal year 2020 in accordance with division (A) of Section 265.235 of H.B. 166 of the 133rd general assembly) (ii) The payments deducted from the district and paid to a community school for fiscal year 2020 under divisions (C)(1)(a), (b), (c), (d), (e), (f), and (g) of section 3314.08 of the Revised Code as those divisions existed prior to September 30, 2021, in accordance with division (A) of Section 265.230 of H.B. 166 of the 133rd general assembly; (iii) The payments deducted from the district and paid to a science, technology, engineering, and mathematics school for fiscal year 2020 under divisions (A), (B), (C), (D), (E), (F), and (G) of section 3326.33 of the Revised Code as those divisions existed prior to September 30, 2021, in accordance with division (A) of Section 265.235 of H.B. 166 of the 133rd general assembly; (iv) The payments deducted from the district under division (C) of section 3310.08 of the Revised Code as that division existed prior to September 30, 2021, division (C)(2) of section 3310.41 of the Revised Code as that division existed prior to September 30, 2021, and former section 3310.55 of the Revised Code for fiscal year 2020 and, in the case of a pilot project school district as defined in section 3313.975 of the Revised Code, the funds deducted from the district under Section 265.210 of H.B. 166 of the 133rd general assembly to operate the pilot project scholarship program for fiscal year 2020 under sections 3313.974 to 3313.979 of the Revised Code; (v) For fiscal years 2026 and 2027, the payments subtracted from the district for fiscal year 2020 under divisions (B)(1) and (3) of section 3313.981 of the Revised Code as those divisions existed prior to September 30, 2021. (2) The district's "disadvantaged pupil impact aid funding base," which equals the following difference: (The amount paid to the district under division (A)(5) of section 3317.022 of the Revised Code, as that division existed prior to September 30, 2021, for fiscal year 2019) - (the amounts deducted from the district and paid to a community school under division (C)(1)(e) of section 3314.08 of the Revised Code or a science, technology, engineering, and mathematics school under division (E) of section 3326.33 of the Revised Code as those divisions existed prior to September 30, 2021, for fiscal year 2020 in accordance with division (A) of Section 265.235 of H.B. 166 of the 133rd general assembly)


### A31. R.C. 3317.019: temporary transitional aid (guarantee)
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.019
- File: act-hb96-enrolled.txt

**Fact:** Guarantee = funding base - formula payment, not below zero (FY 2026 and 2027).
> Sec. 3317.019. (A)(1) Subject to division (C) of this section, for fiscal years 2026 and 2027, the department of education and workforce shall pay temporary transitional aid to each city, local, and exempted village school district according to the following formula: (The district's funding base, as that term is defined in section 3317.02 of the Revised Code) – (the district's payment under section 3317.022 of the Revised Code) If the computation made under division (A)(1) of this section results in a negative number, the district's funding under division (A)(1) of this section shall be zero.

**Fact:** Transportation guarantee: the FY 2020 calculated amount less FY 2019 community school transportation less the current transportation payment.
> (2) For fiscal years 2026 and 2027, the department shall pay temporary transitional transportation aid to that district according to the following formula: (The amount calculated for the district for fiscal year 2020 under division (A)(2) of Section 265.220 of H.B. 166 of the 133rd general assembly, prior to any funding reductions authorized by Executive Order 2020-19D, "Implementing Additional Spending Controls to Balance the State Budget" issued on May 7, 2020) – (the district's payment for fiscal year 2019 under division (D)(2) of section 3314.091 of the Revised Code as that division existed prior to September 30, 2021) - (the district's payment under section 3317.0212 of the Revised Code for the fiscal year for which the payment is computed) If the computation made under division (A)(2) of this section results in a negative number, the district's funding under division (A)(2) of this section shall be zero.

**Fact:** Adjustment when a local district joins a new joint vocational district.
> (B) If a local school district participates in the establishment of a joint vocational school district that begins receiving payments under section 3317.16 of the Revised Code for fiscal year 2026 or fiscal year 2027, but does not receive payments for the fiscal year immediately preceding that fiscal year, the department shall adjust, as necessary, the district's funding base, as that term is defined in section 3317.02 of the Revised Code, according to the amounts received by the district in the immediately preceding fiscal year for career-technical education students who attend the newly established joint vocational school district.

**Fact:** Open enrollment reduction: if entering open enrollment falls by at least the greater of 20 students or 10 percent, the guarantee is cut by the statewide average base cost for each student beyond the threshold; never below zero.
> (C)(1) For purposes of division (C) of this section, a district's "decrease threshold" for a fiscal year is the greater of the following: (a) Twenty; (b) Ten per cent of the number of the district's students counted under division (A)(1)(b) of section 3317.03 of the Revised Code for the previous fiscal year. (2) For fiscal years 2026 and 2027, if a district has fewer students counted under division (A)(1)(b) of section 3317.03 of the Revised Code for that fiscal year than for the previous fiscal year and the positive difference between those two student counts is greater than or equal to the district's decrease threshold for that fiscal year, the amount paid to the district under division (A) of this section shall be reduced by the following amount: The statewide average base cost per pupil X [(the positive difference between the number of the district's students counted under division (A)(1)(b) of section 3317.03 of the Revised Code for that fiscal year and the number of the district's students counted under that division for the previous fiscal year) - the district's decrease threshold for that fiscal year] At no time, however, shall the amount paid to a district under division (A) of this section be less than zero.


### A32. Section 265.230: formula transition supplement
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96 Section 265.230
- File: act-hb96-enrolled.txt

**Fact:** Pays the gap between the FY 2021 funding base and the district's payments under 3317.019, 3317.022 and 3317.0212.
> (A)(1) For fiscal years 2026 and 2027, the Department of Education and Workforce shall pay a formula transition supplement to each city, local, and exempted village school district according to the following formula: (The district's funding base for fiscal year 2021) - (the district's payments for the fiscal year for which the supplement is calculated under sections 3317.019, 3317.022, and 3317.0212 of the Revised Code) If the computation made under division (A)(1) of this section for a fiscal year results in a negative number, the district's formula transition supplement for that fiscal year shall be zero.

**Fact:** The FY 2021 funding base, every addition and subtraction.
> (2) For purposes of division (A)(1) of this section, a city, local, or exempted village school district's "funding base for fiscal year 2021" means the amount calculated as follows: (a) Compute the sum of the following: (i) The amount calculated for the district for fiscal year 2021 under division (A)(1) of Section 265.220 of H.B. 166 of the 133rd General Assembly after any adjustments required under Section 265.227 of H.B. 166 of the 133rd General Assembly and before any funding reductions authorized by Executive Order 2020-19D, issued on May 7, 2020, and Executive Order 2021-01D, issued on January 22, 2021; (ii) The amount calculated for the district for fiscal year 2021 under division (A)(2) of Section 265.220 of H.B. 166 of the 133rd General Assembly before any funding reductions authorized by Executive Order 2020-19D, issued on May 7, 2020, and Executive Order 2021-01D, issued on January 22, 2021; (iii) The amount calculated for the district for fiscal year 2021 under division (B) of Section 265.220 of H.B. 166 of the 133rd General Assembly; (iv) The district's payments for fiscal year 2021 under divisions (C)(1), (2), (3), and (4) of section 3313.981 of the Revised Code as those divisions existed for payments for fiscal year 2021; (v) The district's payments for fiscal year 2021 under section 3317.0219 of the Revised Code as that section existed for payments for fiscal year 2021 and under Section 20 of S.B. 310 of the 133rd General Assembly. (b) Subtract from the amount calculated in division (A)(2)(a) of this section the sum of the following: (i) The payments deducted from the district and paid to a community school established under Chapter 3314. of the Revised Code for fiscal year 2021 under divisions (C)(1)(a), (b), (c), (d), (e), (f), and (g) of section 3314.08 of the Revised Code and division (D) of section 3314.091 of the Revised Code, as those divisions existed for deductions and payments for fiscal year 2021, in accordance with division (A) of Section 265.230 of H.B. 166 of the 133rd General Assembly, before any funding reductions authorized by Executive Order 2020-19D, issued on May 7, 2020, and Executive Order 2021-01D, issued on January 22, 2021; (ii) The payments deducted from the district and paid to a science, technology, engineering, and mathematics school established under Chapter 3326. of the Revised Code for fiscal year 2021, under divisions (A), (B), (C), (D), (E), (F), and (G) of section 3326.33 of the Revised Code as those divisions existed for deductions and payments for fiscal year 2021, in accordance with division (A) of Section 265.235 of H.B. 166 of the 133rd General Assembly, before any funding reductions authorized by Executive Order 2020-19D, issued on May 7, 2020, and Executive Order 2021-01D, issued on January 22, 2021; (iii) The payments deducted from the district for fiscal year 2021 under division (C) of section 3310.08 of the Revised Code as that division existed for deductions for fiscal year 2021, division (C)(2) of section 3310.41 of the Revised Code, as that division existed for deductions for fiscal year 2021, and section 3310.55 of the Revised Code as that section existed for deductions for fiscal year 2021 and, in the case of a pilot project school district as defined in section 3313.975 of the Revised Code, the funds deducted from the district for fiscal year 2021 under Section 265.210 of H.B. 166 of the 133rd General Assembly to operate the pilot project scholarship program for fiscal year 2021 under sections 3313.974 to 3313.979 of the Revised Code; (iv) The payments subtracted from the district for fiscal year 2021 under divisions (B)(1), (2), and (3) of section 3313.981 of the Revised Code, as those divisions existed for subtractions from the district for fiscal year 2021.

**Fact:** JVSDs have a parallel supplement.
> (B)(1) For fiscal years 2026 and 2027, the Department of Education and Workforce shall pay a formula transition supplement to each joint vocational school district according to the following formula: (The district's funding base for fiscal year 2021) - (the district's payments for the fiscal year for which the supplement is calculated under sections 3317.16 and 3317.162 of the Revised Code) If the computation made under division (B)(1) of this section for a fiscal year results in a negative number, the district's formula transition supplement for that fiscal year shall be zero.

**Fact:** Community schools: per pupil version.
> (C)(1) For fiscal years 2026 and 2027, the Department of Education and Workforce shall pay a formula transition supplement to each community school established under Chapter 3314. of the Revised Code according to the following formula: [(The school's funding base for fiscal year 2021 / the number of students enrolled in the school for fiscal year 2021) – (the sum of the school's payments under sections 3317.022 and 3317.0212 of the Revised Code for the fiscal year for which the supplement is calculated / the number of students enrolled in the school for the fiscal year for which the supplement is calculated)] X the number of students enrolled in the school for the fiscal year for which the supplement is calculated. If the computation made under division (C)(1) of this section for a fiscal year results in a negative number, the school's formula transition supplement for that fiscal year shall be zero.

**Fact:** STEM schools: per pupil version.
> (D)(1) For fiscal years 2026 and 2027, the Department of Education and Workforce shall pay a formula transition supplement to each science, technology, engineering, and mathematics school established under Chapter 3326. of the Revised Code according to the following formula: [(The school's funding base for fiscal year 2021 / the number of students enrolled in the school for fiscal year 2021) – (the school's payments for the fiscal year for which the supplement is calculated under section 3317.022 of the Revised Code / the number of students enrolled in the school for the fiscal year for which the supplement is calculated)] X the number of students enrolled in the school for the fiscal year for which the supplement is calculated. If the computation made under division (D)(1) of this section for a fiscal year results in a negative number, the school's formula transition supplement for that fiscal year shall be zero.


### A33. Section 265.237: enrollment growth and base funding supplements
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96 Section 265.237
- File: act-hb96-enrolled.txt

**Fact:** Enrollment change percentage.
> (1) The Department shall calculate an enrollment change percentage for the district for the fiscal year, as follows: (a) For fiscal year 2026, the percentage is calculated according to the following formula: (The district's enrolled ADM for fiscal year 2025 – the district's enrolled ADM for fiscal year 2022) / the district's enrolled ADM for fiscal year 2022 X 100% (b) For fiscal year 2027, the percentage is calculated according to the following formula: (The district's enrolled ADM for fiscal year 2026 – the district's enrolled ADM for fiscal year 2023) / the district's enrolled ADM for fiscal year 2023 X 100%

**Fact:** FY 2027: $250 x enrolled ADM if growth is 3 percent or more (FY 2026: $225 at 5 percent).
> (2) For fiscal year 2026, for a district that has an enrollment change percentage that is five per cent or higher for the fiscal year, the Department shall pay the district an amount equal to the product of the district's enrolled ADM for the fiscal year multiplied by $225. The Department shall not make a payment for fiscal year 2026 to a district that has an enrollment change percentage for the fiscal year that is less than five per cent. (3) For fiscal year 2027, for a district that has an enrollment change percentage that is three per cent or higher for the fiscal year, the Department shall pay the district an amount equal to the product of the district's enrolled ADM for the fiscal year multiplied by $250. The Department shall not make a payment for fiscal year 2027 to a district that has an enrollment change percentage for the fiscal year that is less than three per cent.

**Fact:** Base funding supplement: $27 (FY 2026), $40 (FY 2027) x enrolled ADM, for every district, JVSD, community and STEM school.
> (C) For fiscal years 2026 and 2027, the Department shall pay each traditional and joint vocational school district, community school established under Chapter 3314. of the Revised Code, and STEM school established under Chapter 3326. of the Revised Code a base funding supplement that is equal to the product of the district's or school's enrolled ADM for the fiscal year multiplied by either of the following: (1) For fiscal year 2026, $27; (2) For fiscal year 2027, $40.


### A34. Section 265.239: performance supplement
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96 Section 265.239
- File: act-hb96-enrolled.txt

**Fact:** Eligibility: 4+ overall stars, or 3+ Progress stars, or higher Progress rating than the year before.
> (1) The Department shall determine whether a district is eligible for the supplement based on whether the district received any of the following on the state report card issued under section 3302.03 of the Revised Code for the 2024-2025 school year for fiscal year 2026, or the 2025-2026 school year for fiscal year 2027: (a) An overall performance rating of four or more stars; (b) A performance rating of three or more stars for the Progress component; (c) A higher performance rating on the Progress component than the district received for that component on the state report card issued for the 2023-2024 school year for fiscal year 2026, or the 2024-2025 school year for fiscal year 2027.

**Fact:** Amount: enrolled ADM x $13 x the higher of the two star ratings.
> (2) The Department shall calculate and pay the supplement to an eligible district for a fiscal year, as follows: The district's enrolled ADM for the fiscal year X $13 X the greater of the number of stars the district received for either the overall performance rating or the performance rating for the Progress component on the state report card for the 2024-2025 school year for fiscal year 2026, or the 2025-2026 school year for fiscal year 2027


### A35. Section 265.240: power plant valuation adjustment
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96 Section 265.240
- File: act-hb96-enrolled.txt

**Fact:** Trigger (second year, payment June 2027): utility tangible value down more than 10 percent and a net decrease.
> (B)(1) On or before May 15, 2027, the Tax Commissioner shall determine for each city, local, exempted village, and joint vocational school district that has at least one power plant located within its territory: (a) Whether the taxable value of all utility tangible personal property subject to taxation by the district in tax year 2026 was less than the taxable value of such property during tax year 2017; (b) Whether the taxable value of all utility tangible personal property subject to taxation by the district in tax year 2026 was less than the taxable value of such property during tax year 2025. (2) If the decrease determined under division (B)(1)(a) or (b) of this section exceeds ten per cent and the overall change in utility tangible personal property subject to taxation is negative, the Tax Commissioner shall certify all of the following

**Fact:** Payment: the greater of the lesser of (lost FY 2019 aid, tax change) or half the tax change. 3317.028 payments are suspended for FY 2026-2027.
> (3) Upon receipt of a certification under division (B)(2) of this section, the Department of Education and Workforce shall replace the three-year average valuations that were used in computing the district's state education aid for fiscal year 2019 with the taxable value certified under division (B)(2)(a) of this section and shall recompute the district's state education aid for fiscal year 2019 without applying any funding limitations enacted by the General Assembly to the computation. The Department shall pay to the district an amount equal to the greater of the following: (a) The lesser of the following: (i) The positive difference between the district's state education aid for fiscal year 2019 prior to the recomputation under division (B)(3) of this section and the district's recomputed state education aid for fiscal year 2019; (ii) The absolute value of the amount certified under division (B)(2)(b) of this section. (b) The absolute value of the amount certified under division (B)(2)(b) of this section X 0.50. (C) The Department of Education and Workforce shall make payments under division (A)(3) of this section between June 1, 2026, and June 30, 2026, and the Department shall make payments under division (B)(3) of this section between June 1, 2027, and June 30, 2027. The Department shall not calculate or make payments under section 3317.028 of the Revised Code for fiscal years 2026 and 2027.


### A36. R.C. 3317.023: other adjustments and transfers
- Type: statute, as amended by H.B. 455, 136th G.A. (enacted; effective October 9, 2026; current law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.023
- File: act-hb455-enrolled.txt

**Fact:** All adjustments: ESC reimbursement, tuition, noncompliance (10 percent), territory and cooperative agreements, shared education contracts, CTPD transfers, joint vocational and special education excess costs.
> Sec. 3317.023. (A) The amounts required to be paid to a district under this chapter shall be adjusted by the amount of the computations made under divisions (B) to (K) of this section. As used in this section: (1) "Career-technical planning district" or "CTPD" means a school district or group of school districts designated by the department of education and workforce as being responsible for the planning for and provision of career-technical education services to students within the district or group. A community school established under Chapter 3314. of the Revised Code or a STEM school established under Chapter 3326. of the Revised Code that is serving students in any of grades seven through twelve shall be assigned to a career-technical planning district by the department. (2) "Lead district" means a school district, including a joint vocational school district, designated by the department as a CTPD, or designated to provide primary career-technical education leadership within a CTPD composed of a group of districts, community schools assigned to the CTPD, and STEM schools assigned to the CTPD. (B) If a local, city, or exempted village school district to which a governing board of an educational service center provides services pursuant to an agreement entered into under section 3313.843 of the Revised Code, deduct the amount of the payment required for the reimbursement of the governing board under that section. (C)(1) If the district is required to pay to or entitled to receive tuition from another school district under division (C)(2) or (3) of section 3313.64 or section 3313.65 of the Revised Code, or if the department is required to determine the correct amount of tuition and make a deduction or credit under section 3317.08 of the Revised Code, deduct and credit such amounts as provided in division (J) of section 3313.64 or section 3317.08 of the Revised Code. (2) For each child for whom the district is responsible for tuition or payment under division (A)(1) of section 3317.082 or section 3323.091 of the Revised Code, deduct the amount of tuition or payment for which the district is responsible. (D) If the district has been certified by the department under section 3313.90 of the Revised Code as not in compliance with the requirements of that section, deduct an amount equal to ten per cent of the amount computed for the district under this chapter. (E) This division does not apply on or after the effective date of this amendment. If the district has received a loan from a commercial lending institution for which payments are made pursuant to former division (E)(3) of section 3313.483 of the Revised Code, as that section existed prior to the effective date of this amendment, deduct an amount equal to such payments. (F)(1) If the district is a party to an agreement entered into under division (D), (E), or (F) of section 3311.06 or division (B) of section 3311.24 of the Revised Code and is obligated to make payments to another district under such an agreement, deduct an amount equal to such payments if the district school board notifies the department in writing that it wishes to have such payments deducted. (2) If the district is entitled to receive payments from another district that has notified the department to deduct such payments under division (F)(1) of this section, add the amount of such payments. (G) If the district is required to pay an amount of funds to a cooperative education district pursuant to a provision described by division (B)(4) of section 3311.52 or division (B)(8) of section 3311.521 of the Revised Code, deduct such amounts as provided under that provision and credit those amounts to the cooperative education district for payment to the district under division (B)(1) of section 3317.19 of the Revised Code. (H)(1) If a district is educating a student entitled to attend school in another district pursuant to a shared education contract, compact, or cooperative education agreement other than an agreement entered into pursuant to section 3313.842 of the Revised Code, credit to that educating district on an FTE basis both of the following: (a) An amount equal to the statewide average base cost per pupil. (b) Any amount applicable to the student pursuant to section 3317.013 or 3317.014 of the Revised Code. (2) Deduct any amount credited pursuant to division (H)(1) of this section from amounts paid to the school district in which the student is entitled to attend school pursuant to section 3313.64 or 3313.65 of the Revised Code. (3) If the district is required by a shared education contract, compact, or cooperative education agreement to make payments to an educational service center, deduct the amounts from payments to the district and add them to the amounts paid to the service center. (I)(1) If a district, including a joint vocational school district, is a lead district of a CTPD, credit to that district the amount calculated for each school district within that CTPD under divisions (D) and (E) of section 3317.014 of the Revised Code and for each community school and STEM school assigned to the CTPD under divisions (D) and (E) of section 3317.014 of the Revised Code. (2) Deduct from each appropriate district that is not a lead district, or from the appropriate community school or STEM school, the amount attributable to that district or school that is credited to a lead district under division (I)(1) of this section. (J) If the department pays a joint vocational school district under division (C)(3) of section 3317.16 of the Revised Code for excess costs of providing special education and related services to a student with a disability, as calculated under division (C)(1) of that section, the department shall deduct the amount of that payment from the city, local, or exempted village school district that is responsible as specified in that section for the excess costs. (K)(1) If the district reports an amount of excess cost for special education services for a child under division (C) of section 3323.14 of the Revised Code, the department shall pay that amount to the district. (2) If the district reports an amount of excess cost for special education services for a child under division (C) of section 3323.14 of the Revised Code, the department shall deduct that amount from the district of residence of that child.


### A37. DEW guide: lines on the payment report
- Type: agency document, September 23, 2026
- URL: saved as dl/fy27-line-by-line-guide.pdf
- Accessed: 2026-12-26
- Pinpoint: lines H to V
- File: a-guide.txt

**Fact:** The guide calls FY 2027 the first year of full phase-in.
> This is the first year when the annual distribution of the funding elements for lines A through G are fully phased-in.

**Fact:** ESC transfer: at least $6.50 per pupil.
> At minimum, the state transfers $6.50 per pupil, based on the enrollment reported on the most recent report card (the 2025-2026 report card for FY 2027).

**Fact:** Net contract education moves money from the resident to the educating district without the state share percentage.
> The Department calculates transfers for contract vocational and special education services based on the Statewide Base Cost Per-Pupil amount. Transfers for special education and career technical education funding are calculated based on the weights applied to the Statewide Base Cost Per-Pupil or the Statewide CTE Base Cost Per-Pupil. The State Share Percentage is not applied.

**Fact:** Special education transportation is prorated.
> Funding for special education transportation is a reimbursement of prior year expenditures. After the end of each school year, districts report the cost of providing special education transportation. The total amount reported is applied against the greater of the District’s State Share Percentage and 50%. This funding is prorated to remain within amounts provided in the biennial budget.


## 8. Other components (for one table)

### A38. English learner and gifted rules
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.016; 3317.022(A)(6), (I), (J); 3317.051
- File: act-hb96-enrolled.txt

**Fact:** English learner multiples 0.2104, 0.1577, 0.1053.
> The multiples for English learners shall be as follows: (A) A multiple of 0.2104 for each student who has been identified as an English learner following the state's standardized identification process enrolled in schools in the United States for 180 school days or less. (B) A multiple of 0.1577 for each student who, for fiscal years 2026 and 2027 has been identified as an English learner following the state's standardized identification process and enrolled in schools in the United States for more than 180 school days until the student achieves a proficient score on the spring administration of the state's English language proficiency assessments prescribed by division (C)(3) of section 3301.0711 of the Revised Code or who, for fiscal year 2028 and each fiscal year thereafter, satisfies criteria specified by the general assembly for purposes of this division. (C) A multiple of 0.1053 for each student who, for fiscal years 2026 and 2027, achieves a score of proficient on the spring administration of the state's English language proficiency assessments prescribed by division (C)(3) of section 3301.0711 of the Revised Code for the two school years following the school year in which the student achieved that level of achievement or who, for fiscal year 2028 and each fiscal year thereafter, satisfies criteria specified by the general assembly for purposes of this division.

**Fact:** Gifted: identification $24 per K-6 pupil, referral $2.50 per pupil, plus units; all x state share percentage.
> (6)(a) For fiscal years 2026 and 2027, if the funding unit is a city, local, or exempted village school district, all of the following: (i) Gifted identification funds calculated according to the following formula: $24 X the district's enrolled ADM for grades kindergarten through six X the district's state share percentage (ii) Gifted referral funds calculated according to the following formula: $2.50 X the district's enrolled ADM X the district's state share percentage (iii) Gifted unit funding calculated under section 3317.051 of the Revised Code.

**Fact:** Gifted unit counts.
> (a) One gifted coordinator unit shall be allocated for every 3,300 students in a district's enrolled ADM, with a minimum of 0.5 units and a maximum of 8 units allocated for the district. (b) One kindergarten through eighth grade gifted intervention specialist unit shall be allocated for every 140 gifted students enrolled in grades kindergarten through eight in the district, as certified under division (B)(22) of section 3317.03 of the Revised Code, with a minimum of 0.3 units allocated for the district. (c) One ninth through twelfth grade gifted intervention specialist unit shall be allocated for every 140 gifted students enrolled in grades nine through twelve in the district, as certified under division (B)(22) of section 3317.03 of the Revised Code, with a minimum of 0.3 units allocated for the district. (2)

**Fact:** Unit amounts $85,776, $89,378, $80,974.
> ($85,776 X the number of units allocated to a school district under division (B)(1)(a) of this section X the district's state share percentage)

**Fact:** English learner aid is restricted.
> (I) For fiscal years 2026 and 2027, a school district shall spend the funds it receives under division (A)(5) of this section only for services for English learners.

**Fact:** Gifted aid is restricted, with a payment reduction for noncompliance.
> (J) For each fiscal year, a school district shall spend the funds it receives under division (A)(6) of this section only for the identification of gifted students, gifted coordinator services, and gifted intervention specialist services. For each fiscal year, if the department determines that a district is not in compliance with this division, it shall reduce the district's payments for that fiscal year under this chapter by an amount equal to the amount paid to the district for that fiscal year under division (A)(6) of this section that was not spent in accordance with this division. The department shall reduce the payment within ninety days of data finalization.

**Fact:** English learner formula: category ADM x multiple x statewide average base cost x state share percentage.
> (5) If the funding unit is a city, local, or exempted village school district or the community and STEM school unit, English learner funds calculated as follows: (a) For fiscal years 2026 and 2027, the sum of the following: (i) The funding unit's category one English learner ADM X the multiple specified in division (A) of section 3317.016 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage; (ii) The funding unit's category two English learner ADM X the multiple specified in division (B) of section 3317.016 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage; (iii) The funding unit's category three English learner ADM X the multiple specified in division (C) of section 3317.016 of the Revised Code X the statewide average base cost per pupil for that fiscal year X if the funding unit is a city, local, or exempted village school district, the district's state share percentage. (b) For fiscal year 2028


### A39. R.C. 3317.014: career-technical
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.014
- File: act-hb96-enrolled.txt

**Fact:** Five multiples and associated services 0.0294.
> Sec. 3317.014. (A) The multiples for the following categories of career-technical education programs approved by the department of education and workforce under section 3317.161 of the Revised Code shall be as follows: (1) A multiple of 0.6230 for students enrolled in career-technical education workforce development programs in agricultural and environmental systems, construction technologies, engineering and science technologies, finance, health science, information technology, and manufacturing technologies, each of which shall be defined by the department in consultation with the governor's office of workforce transformation; (2) A multiple of 0.5905 for students enrolled in workforce development programs in business and administration, hospitality and tourism, human services, law and public safety, transportation systems, and arts and communications, each of which shall be defined by the department in consultation with the governor's office of workforce transformation; (3) A multiple of 0.2154 for students enrolled in career-based intervention programs, which shall be defined by the department in consultation with the governor's office of workforce transformation; (4) A multiple of 0.1830 for students enrolled in workforce development programs in education and training, marketing, workforce development academics, public administration, and career development, each of which shall be defined by the department in consultation with the governor's office of workforce transformation; (5) A multiple of 0.1570 for students enrolled in family and consumer science programs, which shall be defined by the department in consultation with the governor's office of workforce transformation. (B) The multiple for career-technical education associated services, as defined by the department, shall be 0.0294.

**Fact:** Career awareness: $3 x enrolled ADM of the planning district, to the lead district.
> (a) For fiscal years 2026 and 2027, an amount equal to the following product: The sum of enrolled ADM for all districts and schools within the career technical planning district X $3

**Fact:** Spending: at least 75 percent on program costs, at most 25 percent on personnel.
> (2) All funds received under division (C) of this section shall be spent in the following manner: (a) At least seventy-five per cent of the funds shall be spent on curriculum development, purchase, and implementation; instructional resources and supplies; industry-based program certification; student assessment, credentialing, and placement; curriculum specific equipment purchases and leases; career-technical student organization fees and expenses; home and agency linkages; work-based learning experiences; professional development; and other costs directly associated with career-technical education programs including development of new programs. (b) Not more than twenty-five per cent of the funds shall be used for personnel expenditures.

**Fact:** CTE formula: category ADM x multiple x statewide CTE base cost x state share percentage.
> (C) The department shall calculate career-technical education funds for each funding unit that is a city, local, exempted village, or joint vocational school district or the community and STEM school unit as follows: (1) For fiscal years 2026 and 2027, the sum of the following: (a) The funding unit's category one career-technical education ADM X the multiple specified in division (A)(1) of this section X the statewide average career-technical base cost per pupil for that fiscal year X if the funding unit is a city, local, exempted village, or joint vocational school district, the district's state share percentage; (b) The funding unit's category two career-technical education ADM X the multiple specified in division (A)(2) of this section X the statewide average career-technical base cost per pupil for that fiscal year X if the funding unit is a city, local, exempted village, or joint vocational school district, the district's state share percentage; (c) The funding unit's category three career-technical education ADM X the multiple specified in division (A)(3) of this section X the statewide average career-technical base cost per pupil for that fiscal year X if the funding unit is a city, local, exempted village, or joint vocational school district, the district's state share percentage; (d) The funding unit's category four career-technical education ADM X the multiple specified in division (A)(4) of this section X the statewide average career-technical base cost per pupil for that fiscal year X if the funding unit is a city, local, exempted village, or joint vocational school district, the district's state share percentage; (e) The funding unit's category five career-technical education ADM X the multiple specified in division (A)(5) of this section X the statewide average career-technical base cost per pupil for that fiscal year X if the funding unit is a city, local, exempted village, or joint vocational school district, the district's state share percentage. (2) For fiscal year 2028

**Fact:** Associated services formula.
> (D) Subject to division (I) of section 3317.023 of the Revised Code, the department shall calculate career-technical associated services funds for each funding unit that is a city, local, exempted village, or joint vocational school district or the community and STEM school unit as follows: (1) For fiscal years 2026 and 2027, the following product: (If the funding unit is a city, local, exempted village, or joint vocational school district, the funding unit's state share percentage) X the multiple for career-technical education associated services specified under division (B) of this section X the statewide average career-technical base cost per pupil for that fiscal year X the sum of the funding unit's categories one through five career-technical education ADM


### A40. R.C. 3317.0212: transportation
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.0212
- File: act-hb96-enrolled.txt

**Fact:** Statewide per rider and per mile costs exclude the ten highest and ten lowest districts.
> (2) After excluding districts that do not provide school bus service and the ten districts with the highest transportation costs per student and the ten districts with the lowest transportation costs per student, divide the aggregate cost for school bus service for the remaining districts in the previous fiscal year by the aggregate qualifying ridership of those districts in the previous fiscal year.

**Fact:** Base payment: greater of the weighted per-rider or per-mile amount (community/STEM 1.5, nonpublic 2.0), times the greater of 45.83 percent (FY 2026) or 50 percent (FY 2027) or the state share percentage. This is transportation's own state share.
> (E) The department shall calculate each city, local, and exempted village school district's transportation base payment as follows: (1) For fiscal years 2026 and 2027: (a) Calculate the sum of the following: (i) The product of the statewide transportation cost per student and the number of students counted in the district's qualifying ridership for the current fiscal year who are enrolled in the district; (ii) 1.5 times the statewide transportation cost per student times the number of students counted in the district's qualifying ridership for the current fiscal year who are enrolled in community schools established under Chapter 3314. of the Revised Code or STEM schools established under Chapter 3326. of the Revised Code; (iii) 2.0 times the statewide transportation cost per student times the number of students counted in the district's qualifying ridership for the current fiscal year who are enrolled in nonpublic schools. (b) Calculate the sum of the following: (i) The product of the statewide transportation cost per mile and the number of miles driven for school bus service as reported for qualifying riders for the current fiscal year who are enrolled in the district; (ii) 1.5 times the statewide transportation cost per mile times the number of miles driven for school bus service as reported for qualifying riders for the current fiscal year who are enrolled in community schools or STEM schools; (iii) 2.0 times the statewide transportation cost per mile times the number of miles driven for school bus service as reported for qualifying riders for the current fiscal year who are enrolled in nonpublic schools. (c) Multiply the greater of the amounts calculated under divisions (E)(1)(a) and (b) of this section by the following: (i) For fiscal year 2026, the greater of forty-five and eighty-three hundredths per cent or the district's state share percentage, as defined in section 3317.02 of the Revised Code; (ii) For fiscal year 2027, the greater of fifty per cent or the district's state share percentage.

**Fact:** Per mile cost, same exclusions.
> (2) After excluding districts that do not provide school bus service and the ten districts with the highest transportation costs per mile and the ten districts with the lowest transportation costs per mile, divide the aggregate cost for school bus service for the remaining districts in the previous fiscal year by the aggregate miles driven for school bus service in those districts in the previous fiscal year.

**Fact:** Qualifying ridership: first full week of October, greater of morning or afternoon.
> (5) "Qualifying ridership" means the following: (a) For fiscal years 2026 and 2027, the greater of the average number of qualifying riders counted in the morning or counted in the afternoon who are provided school bus service by a school district during the first full week of October;

**Fact:** Riders on other than school buses are paid under departmental rules.
> (G) In addition to funds paid under divisions (E), (F), and (H) of this section, each city, local, and exempted village district shall receive in accordance with rules adopted by the department a payment for students transported by means other than school bus service and whose transportation is not funded under division (C) of section 3317.024 of the Revised Code. The rules shall include provisions for school district reporting of such students.

**Fact:** Target riders per bus and efficiency index.
> (1) The department annually shall establish a target number of qualifying riders per assigned bus for each city, local, and exempted village school district. The department shall use the data from the previous fiscal year in establishing the target number. The target number shall be based on the statewide median number of riders per assigned bus as adjusted to reflect the district's density in comparison to the density of all other districts. The department shall post on the department's web site each district's target number of riders per assigned bus and a description of how the target number was determined. (2) The department shall determine each school district's efficiency index by dividing the district's number of riders per assigned bus by its target number of riders per assigned bus.

**Fact:** Efficiency payment up to 15 percent of the base payment.
> (a) If the district's efficiency index is equal to or greater than 1.5, the efficiency adjustment payment shall be calculated according to the following formula: 0.15 X the district's transportation base payment calculated under division (E) of this section (b) If the district's efficiency index is less than 1.5 but greater than or equal to 1.0, the efficiency adjustment payment shall be calculated according to the following formula: {[(The district's efficiency index - 1) X 0.15]/0.5} X the district's transportation base payment calculated under division (E) of this section (c) If the district's efficiency index is less than 1.0, the efficiency adjustment payment shall be zero.

**Fact:** Low density supplement: (28 - riders per square mile)/100 x per mile amount x 0.55.
> (H)(1) For purposes of division (H) of this section, a school district's "transportation supplement percentage" means the following: (a) For fiscal years 2026 and 2027, the following quotient: (28 – the district's rider density) / 100 If the result of the calculation for a district under division (H)(1)(a) of this section is less than zero, the district's transportation supplement percentage shall be zero. (b) For fiscal year 2028 and each fiscal year thereafter, a percentage calculated in a manner determined by the general assembly. (2) The department shall pay each district a transportation supplement calculated according to the following formula: The district's transportation supplement percentage X the amount calculated for the district under division (E)(1)(b) of this section X 0.55

**Fact:** Special education transportation: prior year actual cost x the 3317.0212 percentage.
> (C)(1) An amount for the approved cost of transporting eligible pupils with disabilities attending a special education program approved by the department of education and workforce whom it is impossible or impractical to transport by regular school bus in the course of regular route transportation provided by the school district or educational service center. For fiscal years 2026 and 2027, this amount shall be equal to the actual costs incurred in the prior fiscal year by the district or service center when transporting those students, as reported to the department, multiplied by one of the following: (a) For a district, the percentage determined for the district for that fiscal year under divisions (E)(1)(c)(i) and (ii) of section 3317.0212 of the Revised Code;


### A41. Smaller grants
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.022(D)(1)(g), 3317.27, 3317.31
- File: act-hb96-enrolled.txt

**Fact:** Special education transportation: exclusion of regular bus riders, deadline and audits.
> (2) No district or service center is eligible to receive a payment under division (C) of this section for the cost of transporting any pupil whom it transports by regular school bus and who is included in the district's transportation ADM. (3) For fiscal years 2026 and 2027, both of the following apply: (a) The department of education and workforce shall also establish the deadline for each district and service center to report its actual costs for transporting students described in division (C)(1) of this section. (b) The costs reported by each district and service center under division (C) of this section shall be subject to periodic, random audits by the department of education and workforce.

**Fact:** Equity supplement, brick-and-mortar community schools: $500 (FY 2026), $400 (FY 2027) per pupil.
> (h) If the school is a community school that is not an internet- or computer-based community school, an equity supplement calculated as follows: The number of students in the school's enrolled ADM X $500 for fiscal year 2026 and $400 for fiscal year 2027

**Fact:** Quality community school support: up to $3,000 per disadvantaged and $2,250 per other student.
> Sec. 3317.27. The quality community school support program is established. Under the program, the department of education and workforce shall pay each community school established under Chapter 3314. of the Revised Code and designated as a community school of quality under section 3317.28 of the Revised Code an amount up to three thousand dollars in each fiscal year for each student identified as economically disadvantaged and up to two thousand two hundred fifty dollars in each fiscal year for each student that is not identified as economically disadvantaged.

**Fact:** Facilities: $25 per e-school FTE, $1,000 per other community or STEM FTE.
> Sec. 3317.31. The department of education and workforce shall pay each community school established under Chapter 3314. of the Revised Code and each STEM school established under Chapter 3326. of the Revised Code an amount equal to twenty-five dollars in each fiscal year for each full-time equivalent student in an internet- or computer-based community school and one thousand dollars in each fiscal year for each full-time equivalent student in all other community or STEM schools for assistance with the cost associated with facilities.


**Table inputs and FY 2027 totals** (CALCULATION: sums over 609 districts in the December 18, 2026 payment files; traditional districts only; community, STEM, JVSD and scholarship amounts are not in these files):

| Component | Weights or rates | Law | FY 2027 total, December 2026 |
|---|---|---|---|
| English learners | 0.2104 / 0.1577 / 0.1053 x $8,241.61 x state share % | R.C. 3317.016, 3317.022(A)(5) | $35,144,134.68 |
| Gifted | $24 K-6; $2.50 all; units $85,776 / $89,378 / $80,974; x state share % | R.C. 3317.022(A)(6), 3317.051 | $54,439,846.39 (of which units $47,745,715.74) |
| Career-technical | 0.6230 / 0.5905 / 0.2154 / 0.1830 / 0.1570 and 0.0294 x $9,855.62 x state share % | R.C. 3317.014 | $57,919,733.10 (of which associated services $3,479,741.82) |
| Transportation | see A40; minimum state share 50% | R.C. 3317.0212; 3317.019(A)(2) | $723,228,769.37 (includes supplement $48,379,989.72, efficiency $34,686,104.76, transportation guarantee $21,333,579.11) |
| Special education transportation | prior cost x greater of 50% or state share %; proration 0.8896360533 | R.C. 3317.024(C) | $183,924,703.26 |
| Preschool special education | $4,000 + half of category multiple aid | R.C. 3317.0213 | $128,468,637.77 |
| Performance supplement | $13 x stars x ADM | Section 265.239 | $57,392,005.96 (423 districts) |
| Base funding supplement | $40 x ADM | Section 265.237(C) | $54,795,603.30 |
| Enrollment growth supplement | $250 x ADM | Section 265.237(B) | $38,252,195.82 (41 districts) |

North Bass Local (excluded from these sums) has $19,672.64 of total formula funding.


## 9. Statewide results, December 2026 payment (CALCULATION)
Sums of the department's published district values over 609 districts. Excluded rows: Middle Bass Local and North Bass Local (zero enrolled ADM).

| Line | Districts above zero | Total |
|---|---|---|
| A state share of base cost | 609 | $3,571,563,002.80 |
| B targeted assistance | 474 | $1,342,988,499.68 |
| C special education | 608 | $764,588,440.10 |
| D DPIA | 609 | $529,559,856.82 |
| H core foundation (A to G) | 609 | $6,356,203,513.57 |
| I guarantee (3317.019) | 314 | $908,978,677.43 |
| J transportation | 606 | $723,228,769.37 |
| K formula transition supplement | 159 | $60,693,399.57 |
| N total formula funding | 609 | $8,142,152,159.06 |
| R total state support | 609 | $8,511,937,506.05 |
| S ESC transfer | | -$369,715,583.22 |
| T other adjustments | | -$80,181,077.10 |
| V net state funding | | $8,062,040,845.73 |

- At the 10 percent minimum (per-pupil state share = 10 percent of base cost per pupil): 142 districts.
- At the maximum local capacity percentage, 2.5 percent: 40 districts.
- Both I and K above zero: 139. Neither: 275. Transportation guarantee: 49.

The guide's "over $8.5 billion" matches line R; the LSC Greenbook's $8.26 billion for traditional districts is an enactment estimate, not the same items.


### A42. DEW guide: total
- Type: agency document
- URL: saved as dl/fy27-line-by-line-guide.pdf
- Accessed: 2026-12-26
- Pinpoint: introduction
- File: a-guide.txt

**Fact:** Guide total for FY 2027.
> Ohio will distribute over $8.5 billion in state foundation funding to 611 school districts


## 10. FY 2028 and after
Source: `act-hb96-enrolled.txt` and, for 3317.02 and 3317.25, `act-hb455-enrolled.txt`. R.C. 3317.011, .012, .0110, .017, .0217 and .026 "apply only" to FY 2026 and 2027. Where a section continues, it leaves the amount or method to the General Assembly:

| Section | What is left open from FY 2028 |
|---|---|
| 3317.02(D), (I), (EE), (FF), (GG) | base cost per pupil, disadvantaged index, state share percentage, statewide averages |
| 3317.02(C), (N) to (Q), (X) | base cost ADM, funding bases and phase-in are defined only for FY 2026-2027 |
| 3317.022 | traditional district and community/STEM payments only "if the general assembly authorizes such payments"; state share, targeted assistance, special education, DPIA, English learner, gifted, CTE amounts "determined by the general assembly" |
| 3317.014 | CTE, associated services, career awareness amounts |
| 3317.016 | English learner criteria |
| 3317.0212 | qualifying riders, ridership, density, base payment, efficiency payment, supplement percentage |
| 3317.0213 | preschool special education formula |
| 3317.0215 | set-aside amount and use, "if any" |
| 3317.051 | gifted units and amounts |
| 3317.25 | DPIA initiatives and plans |
| 3317.16, .165, .20, .201, 3317.11 | joint vocational, county DD board and institution funding, ESC payments |

Unchanged through FY 2028 on their face: the multiples in 3317.013 and the thresholds in 3317.0214. Sections 265.215 to 265.239 cover FY 2026 and 2027 only.


### A43. R.C. 3317.022: the FY 2028 sentence
- Type: statute, as enacted by Am. Sub. H.B. 96, 136th G.A. (enacted; appropriations effective June 30, 2025, most other provisions September 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.022
- File: act-hb96-enrolled.txt

**Fact:** Traditional district formula from FY 2028 depends on authorization.
> For fiscal year 2028 and each fiscal year thereafter, for a funding unit that is a city, local, or exempted village school district, the sum of the district's state core foundation funding components for that fiscal year calculated under divisions (A)(1), (2), (3), (4), (5), (6), (7), and (8) of this section, if the general assembly authorizes such payments to these funding units.


## 11. FY 2027 appropriations (enacted)

### A44. H.B. 96 appropriation table, DEW
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96 Section 265.10 (columns: FY 2026, FY 2027)
- File: act-hb96-enrolled.txt

**Fact:** GRF 200550 Foundation Funding - All Students: $8,733,217,991 FY 2027.
> | GRF | 200550 | Foundation Funding - All Students | $8,457,598,772 | $8,733,217,991

**Fact:** GRF 200502 Pupil Transportation.
> | GRF | 200502 | Pupil Transportation | $882,035,414 | $959,429,701

**Fact:** GRF 200540 Special Education Enhancements.
> | GRF | 200540 | Special Education Enhancements | $193,272,426 | $193,272,426

**Fact:** Fund 5VS0 200604 Foundation Funding.
> | 5VS0 | 200604 | Foundation Funding - All Students | $600,000,000 | $600,000,000

**Fact:** Fund 5YO0 200491 Public and Nonpublic Education Support (sports gaming).
> | 5YO0 | 200491 | Public and Nonpublic Education Support | $171,200,000 | $171,200,000

**Fact:** Lottery Fund 7017 200612 Foundation Funding: $1,398,174,884 FY 2027.
> | 7017 | 200612 | Foundation Funding - All Students | $1,436,583,202 | $1,398,174,884

**Fact:** GRF total for the department.
> General Revenue Fund Total | $9,971,602,583 | $10,334,860,007


### A45. Sections 265.210, .300, .310, .330: which items pay the formula
- Type: uncodified law in H.B. 96 (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: H.B. 96
- File: act-hb96-enrolled.txt

**Fact:** 200550's remainder pays guarantee, formula aid and supplements.
> The remainder of the foregoing appropriation item 200550, Foundation Funding - All Students, shall be used to distribute the amounts calculated for formula aid under division (A)(1) of section 3317.019 of the Revised Code, sections 3317.022 and 3317.22 of the Revised Code, and the sections of this act entitled "FORMULA TRANSITION SUPPLEMENT" and "FUNDING SUPPLEMENTS."

**Fact:** 200502 and 200550 are collectively used for formula obligations; transfers allowed, including from other GRF items.
> Appropriation items 200502, Pupil Transportation, and 200550, Foundation Funding - All Students, other than specific set-asides, are collectively used in each fiscal year to pay state formula aid obligations for school districts, community schools, STEM schools, college preparatory boarding schools, joint vocational school districts, and state scholarship programs under this act. The first priority of these appropriation items, with the exception of specific set-asides, is to fund state formula aid obligations. It may be necessary to reallocate funds among these appropriation items or use excess funds from other General Revenue Fund appropriation items in the Department of Education and Workforce's budget, including appropriation item 200903, Property Tax Reimbursement - Education, in each fiscal year in order to meet state formula aid obligations. If it is determined that it is necessary to transfer funds among these appropriation items or to transfer funds from other General Revenue Fund appropriations in the Department's budget to meet state formula aid obligations, the Director of Education and Workforce shall seek approval from the Director of Budget and Management to transfer funds as needed.

**Fact:** 200612 is used with 200550.
> The foregoing appropriation item 200612, Foundation Funding - All Students, shall be used in conjunction with appropriation item 200550, Foundation Funding - All Students, to distribute the amounts calculated for formula aid under section 3317.022 of the Revised Code.

**Fact:** 200604 pays DPIA and the wellness and success part of the state share.
> The foregoing appropriation item 200604, Foundation Funding - All Students, shall be used in conjunction with appropriation items 200550, Foundation Funding - All Students, and 200612, Foundation Funding - All Students, to distribute the amounts calculated for disadvantaged pupil impact aid under sections 3317.022 and 3317.16 of the Revised Code and the portions of the state share of the base cost calculated under those sections that are attributable to the staffing cost for the student wellness and success component of the base cost, as determined by the Department of Education and Workforce.

**Fact:** 200491 is used with 200550.
> The foregoing appropriation item 200491, Public and Nonpublic Education Support, shall be used in conjunction with appropriation item 200550, Foundation Funding – All Students, to distribute the amounts calculated for formula aid under section 3317.022 of the Revised Code.

**Fact:** ESC reimbursement reserved from 200550.
> Of the foregoing appropriation item 200550, Foundation Funding - All Students, up to $49,152,105 in fiscal year 2026 and up to $51,023,465 in fiscal year 2027 shall be reserved to fund the state reimbursement of educational service centers under section 3317.11 of the Revised Code.

**Fact:** Special education transportation earmark in 200502.
> Of the foregoing appropriation item 200502, Pupil Transportation, up to $176,897,678 in fiscal year 2026 and up to $194,820,866 in fiscal year 2027 may be used by the Department for special education transportation reimbursements


### A46. LSC Greenbook: how the foundation aid items add up
- Type: agency document
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-edu-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: C1:1 Foundation Funding
- File: a-greenbook.txt

**Fact:** Items used together and totals: $11.23 billion FY 2026, $11.53 billion FY 2027 (all public school types and scholarships).
> Excluding the specific earmarks (which are discussed in sections that immediately follow this discussion), GRF ALIs 200550 and 200502, Fund 5VS0 ALI 200604, Fund 5YO0 ALI 200491, and Lottery Fund 7017 ALI 200612 are collectively used to support state foundation aid payments for all public school students in the state and scholarship payments for students enrolled in state scholarship programs. The appropriations for state foundation aid payments total $11.23 billion in FY 2026 and $11.53 billion in FY 2027. This marks a 1.7% increase compared to FY 2025 payments and an increase of 2.6% in FY 2027.

**Fact:** Table of aid by item, FY 2025, FY 2026, FY 2027.
> Fund/ALI FY 2025 Actual FY 2026 FY 2027 Appropriation Appropriation GRF ALI 200550, Foundation Funding – All Students Earmarks $86,978,765 $138,673,223 $140,194,583 Remainder – Foundation aid $8,258,717,150 $8,318,925,549 $8,593,023,408 GRF ALI 200502, Pupil Transportation Earmarks $139,008,758 $178,686,608 $196,609,796 Remainder – Foundation aid $658,119,479 $703,348,806 $762,819,905 Fund 5VS0 ALI 200604, Foundation Funding – All Students $600,000,000 $600,000,000 $600,000,000 Fund 5YO0 ALI 200491, Public and Nonpublic Education Support $196,200,000 $171,200,000 $171,200,000 Fund 7017 ALI 200612, Foundation Funding – All Students $1,323,945,000 $1,436,583,202 $1,398,174,884 Total foundation aid $11,036,981,629 $11,230,057,557 $11,525,218,197

CALCULATION, FY 2027 foundation aid (Greenbook table): 200550 remainder $8,593,023,408 + 200502 remainder $762,819,905 + 200604 $600,000,000 + 200491 $171,200,000 + 200612 $1,398,174,884 = $11,525,218,197. 200550 earmarks $140,194,583 + remainder = $8,733,217,991.


## 12. Worked examples: published December 18, 2026 values

IRNs: Steubenville City 044826 (Jefferson), Olentangy Local 046763 (Delaware), Vinton County Local 050393 (Vinton), Lancaster City 044206 (Fairfield), Columbus City Schools District 043802 (Franklin), Cleveland Municipal 043786 (Cuyahoga). All values are from the pay-*.csv files (FY 2027, December 2026 payment, not final).

### Inputs

| Line (file column) | Steubenville | Olentangy | Vinton County | Lancaster | Columbus | Cleveland |
|---|---|---|---|---|---|---|
| Enrolled ADM (Detailed a) | 2,418.43 | 23,054.23 | 1,419.46 | 5,659.60 | 41,438.07 | 28,538.62 |
| Base cost enrolled ADM (Base_Cost b) | 2,481.42 | 22,897.40 | 1,545.62 | 5,864.49 | 43,383.13 | 31,484.69 |
| Enrolled ADM FY24 (b1) | 2,518.88 | 22,324.95 | 1,583.71 | 5,981.77 | 43,018.60 | 32,743.64 |
| FY25 (b2) | 2,492.19 | 22,581.94 | 1,549.55 | 5,864.72 | 43,998.71 | 31,582.96 |
| FY26 (b3) | 2,433.17 | 22,897.40 | 1,503.59 | 5,746.97 | 43,132.09 | 30,127.47 |
| Buildings (a) | 6 | 27 | 5 | 9 | 114 | 91 |
| Capacity valuation (V1) | 225,249,128 | 6,996,515,312 | 548,274,692 | 1,535,557,341 | 17,569,895,787 | 7,232,362,953 |
| Valuation TY25 (V2) | 238,138,494 | 7,212,207,516 | 581,850,196 | 1,844,492,884 | 17,696,835,751 | 7,849,305,899 |
| Capacity income (I1) | 297,473,177 | 8,820,071,352 | 300,727,487 | 1,412,768,981 | 17,826,688,332 | 7,825,510,038 |
| Median income TY24 (I5) | 37,896.50 | 105,581.00 | 47,007.00 | 49,371.00 | 44,865.00 | 36,959.00 |
| Tax returns (I6) | 5,640 | 55,213 | 5,113 | 22,301 | 282,158 | 147,348 |
| Median income ratio (C4) | 0.69942970 | 1.94863608 | 0.86757595 | 0.91120667 | 0.82804252 | 0.68212691 |
| Local capacity % (C6) | 1.573717% | 2.500000% | 1.952046% | 2.050215% | 1.863096% | 1.534786% |
| Weighted disadvantaged ADM (d1) | 2,023.49 | 2,381.27 | 1,225.07 | 4,674.78 | 36,293.30 | 27,172.42 |
| Disadvantaged % (d2) | 83.6696% | 10.3290% | 86.3056% | 82.5991% | 87.5845% | 95.2128% |
| Index (d3) | 2.413665 | 0.036784 | 2.568143 | 2.352299 | 2.644817 | 3.125593 |
| FY20-based funding base (H2) | $17,738,228.38 | $6,192,541.15 | $14,689,207.14 | $24,631,269.95 | $114,524,187.89 | $280,787,545.42 |
| FY21 funding base (K1) | $19,311,839.39 | $11,353,385.58 | $17,406,279.35 | $27,293,823.64 | $148,680,348.26 | $303,506,108.88 |
| Enrollment change (M1) | -1.7576% | 4.8345% | -8.7814% | -5.1100% | 0.0417% | -9.1199% |
| Entering open enrollment FY26 (h1) | 724.82 | 0.00 | 53.50 | 165.89 | 213.27 | 1,152.18 |
| FY27 (h2) | 707.51 | 0.00 | 59.19 | 161.84 | 156.66 | 1,094.52 |

### Published results

| Line (file column) | Steubenville | Olentangy | Vinton County | Lancaster | Columbus | Cleveland |
|---|---|---|---|---|---|---|
| Aggregate base cost | $20,388,315.01 | $184,234,885.34 | $12,625,437.12 | $48,175,243.26 | $352,071,461.54 | $256,081,941.78 |
| Base cost per pupil | $8,216.39 | $8,046.10 | $8,168.53 | $8,214.74 | $8,115.40 | $8,133.54 |
| Local capacity per pupil | $1,505.54 | $7,782.34 | $5,521.38 | $4,978.60 | $7,145.68 | $3,409.22 |
| State share per pupil | $6,710.85 | $804.61 | $2,647.15 | $3,236.14 | $969.72 | $4,724.32 |
| State share percentage | 81.6764% | 10.0000% | 32.4067% | 39.3943% | 11.9491% | 58.0844% |
| A State share of base cost | $16,229,739.96 | $18,549,666.13 | $3,757,512.86 | $18,315,273.83 | $40,183,320.54 | $134,825,555.20 |
| B Targeted assistance | $6,963,303.97 | $4,850,310.57 | $942,809.35 | $6,347,241.45 | $0.00 | $27,439,725.46 |
| C Special education | $3,242,857.63 | $3,574,329.45 | $655,523.09 | $4,543,104.49 | $11,362,653.13 | $54,536,459.14 |
| D DPIA | $2,061,062.27 | $36,964.00 | $1,327,677.20 | $4,640,518.24 | $40,507,416.87 | $35,840,432.26 |
| E English learners | $8,860.95 | $263,637.60 | $0.00 | $15,346.40 | $1,629,592.24 | $3,371,135.03 |
| F Gifted | $333,903.24 | $618,030.55 | $57,355.40 | $234,189.98 | $427,711.37 | $1,275,851.37 |
| G Career-technical | $1,007,689.10 | $45,130.12 | $50,186.44 | $688,814.11 | $684,651.65 | $2,425,687.50 |
| H Core foundation | $29,847,417.12 | $27,938,068.42 | $6,791,064.34 | $34,784,488.50 | $94,795,345.80 | $259,714,845.96 |
| I Guarantee | $0.00 | $0.00 | $7,898,142.80 | $0.00 | $19,438,077.75 | $21,072,699.46 |
| J Transportation | $882,682.29 | $8,377,781.92 | $1,906,250.36 | $1,492,209.22 | $31,957,377.14 | $18,415,157.31 |
| of which transportation guarantee | $0.00 | $0.00 | $104,756.90 | $0.00 | $0.00 | $0.00 |
| K Formula transition supplement | $0.00 | $0.00 | $810,821.85 | $0.00 | $2,489,547.57 | $4,303,406.15 |
| L Base funding supplement | $96,737.31 | $922,169.31 | $56,778.24 | $226,384.20 | $1,657,522.61 | $1,141,544.65 |
| M Enrollment growth supplement | $0.00 | $5,763,558.16 | $0.00 | $0.00 | $0.00 | $0.00 |
| N Total formula funding | $30,826,836.72 | $43,001,577.81 | $17,463,057.59 | $36,503,081.92 | $150,337,870.87 | $304,647,653.53 |
| O Performance supplement | $157,198.13 | $1,498,525.12 | $0.00 | $294,299.46 | $1,616,084.54 | $1,484,008.04 |
| P Preschool special education | $190,565.26 | $1,329,700.89 | $148,973.81 | $621,739.47 | $4,064,963.78 | $5,673,558.45 |
| Q Special education transportation | $100,872.40 | $1,184,267.95 | $157,626.61 | $599,381.08 | $9,364,412.82 | $13,111,195.70 |
| R Total state support | $31,275,472.51 | $47,014,071.77 | $17,769,658.01 | $38,018,501.93 | $165,383,332.01 | $324,916,415.72 |
| S ESC transfer | $-102,897.00 | $-152,795.50 | $-268,898.50 | $-38,571.00 | $-293,039.50 | $-205,894.00 |
| T Other adjustments | $-367,337.39 | $-381,996.40 | $-72,387.83 | $-447,832.17 | $1,337,425.34 | $-4,619,452.95 |
| V Net state funding | $30,805,238.12 | $46,479,279.87 | $17,428,371.68 | $37,532,098.76 | $166,427,717.85 | $320,091,068.77 |

## 13. Rebuild from the statute (CALCULATION)

`python3 -I research/ohio/rebuild-check.py` rebuilds every line above from the input columns. Differences are rebuild minus published.

### Six districts

| Line (file column) | Steubenville | Olentangy | Vinton County | Lancaster | Columbus | Cleveland |
|---|---|---|---|---|---|---|
| Aggregate base cost | -0.03 | -0.02 | -0.02 | -0.01 | -0.01 | 0.01 |
| Base cost per pupil | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Local capacity per pupil | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| State share per pupil | -0.00 | 0.00 | -0.00 | -0.00 | -0.00 | 0.00 |
| State share percentage | 0.00000 pt | 0.00000 pt | -0.00000 pt | -0.00000 pt | 0.00000 pt | -0.00000 pt |
| A State share of base cost | 0.00 | -0.00 | 0.00 | -0.00 | 0.00 | 0.00 |
| B Targeted assistance | 0.16 | 1.54 | 0.09 | 0.38 | 0.00 | 1.92 |
| C Special education | 0.04 | -0.00 | -0.05 | -0.19 | 3.56 | -4.02 |
| D DPIA | -0.00 | 0.00 | 0.00 | -0.00 | -0.00 | 0.01 |
| E English learners | 0.01 | -0.00 | 0.00 | 0.00 | 0.52 | -0.24 |
| F Gifted | 0.01 | -0.01 | -0.01 | -0.01 | 0.13 | -0.10 |
| G Career-technical | 0.00 | 0.01 | -0.00 | -0.03 | 0.22 | -0.18 |
| H Core foundation | 0.23 | 1.54 | 0.04 | 0.15 | 4.42 | -2.61 |
| I Guarantee | 0.00 | 0.00 | -0.04 | 0.00 | -4.42 | 2.61 |
| J Transportation | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | -0.95 |
| of which transportation guarantee | 0.00 | 0.00 | -0.00 | 0.00 | 0.00 | 0.00 |
| K Formula transition supplement | 0.00 | 0.00 | 0.00 | 0.00 | -0.00 | 0.95 |
| L Base funding supplement | 0.00 | -0.00 | -0.00 | -0.00 | -0.00 | -0.00 |
| M Enrollment growth supplement | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| N Total formula funding | 0.23 | 1.53 | -0.00 | 0.14 | -0.00 | -0.00 |
| O Performance supplement | 0.00 | 0.00 | 0.00 | -0.00 | 0.00 | 0.00 |
| P Preschool special education | 0.01 | 0.00 | -0.02 | -0.01 | 0.24 | -0.23 |
| Q Special education transportation | -0.00 | -0.00 | -0.00 | 0.00 | -0.00 | -0.96 |
| R Total state support | 0.25 | 1.54 | -0.02 | 0.13 | 0.24 | -1.19 |

The differences of a few dollars come from rounding the department applies to intermediate values and does not publish. Columbus and Cleveland guarantee and core lines differ by less than $5 in opposite directions.

### All 609 districts, match within $1 (per-pupil lines within half a cent)

| Step | Districts matching |
|---|---|
| Aggregate base cost | 608 |
| Base cost per pupil | 606 |
| Local capacity per pupil | 608 |
| State share per pupil | 606 |
| State share percentage (within 0.01 point) | 609 |
| State share of base cost (A) | 603 |
| Targeted assistance | 602 |
| Special education | 575 |
| DPIA | 609 |
| English learners / gifted / CTE | 608 / 608 / 608 |
| Core foundation (H) | 562 |
| Guarantee | 576 |
| Transportation | 608 |
| Transportation guarantee | 609 |
| Formula transition supplement | 607 |
| Base and growth supplements, performance | 609 |
| Total formula funding (N) | 597 |
| Total state support (R) | 595 |

Misses explained:
- Van Wert City, $968.61 of base cost (and the lines that follow from it): the file funds 1.36 guidance counselors; its grades 9-12 count (487.799214 / 360 = 1.354998) rounds to 1.35. A one-hundredth counselor is $968.59. Cause not determined.
- Strasburg-Franklin, Conotton Valley, Kenton and similar: one-cent differences in per-pupil amounts. Multiplied by enrolled ADM they move line A by up to $15.62.
- Core and guarantee lines: they add seven components, so the small rounding differences accumulate past $1; most are under $25 and offset each other between H and I, so line N matches in 597.
- Special education, targeted assistance: rounding in components; largest differences other than Van Wert are under $5.

Test of the counselor salary conflict: with $68,172.57 on the guidance counselor line (as the guide prints it) no district's aggregate base cost matches; with $68,712.57, 608 match.

## Not found

- No act after H.B. 110 reprinting R.C. 3317.013, and none after H.B. 33 reprinting 3317.0214 or 3317.26, was found among H.B. 33, H.B. 96 and the 136th General Assembly acts saved here (H.B. 583 and S.B. 168 were downloaded but their saved text was not checked section by section). Every act of the 134th and 135th General Assemblies was not swept.
- The department's rule for rounding intermediate values is not stated in the statute or guide; the rules in section 2 were inferred from the file.
- The URL of the department's September 23, 2026 guide (saved by the main session).
- Community and STEM, joint vocational and scholarship payment amounts: not in these district files.
- Final FY 2027 payment figures: not yet in existence; December 2026 values change with later data.

## Conflicts

1. Counselor salary. The guide prints both $68,172.57 (guidance counselors) and $68,712.57 (wellness staff). Statute defines one "average counselor salary"; the file and the rebuild show $68,712.57 is used for both.
2. Safety per-pupil formula. R.C. 3317.011(E)(5)(c) divides by "(E)(5)(a)", the numerator itself; Section 265.450(D), 3317.011(G)(3)(b) and the department's $36.20 show the count under (E)(5)(b) is meant.
3. Targeted assistance. The guide says a district with capacity index "less than or equal to 1.0" gets no capacity amount; R.C. 3317.0217(B)(4)(a)(i) says "less than 1". The amount at exactly 1.0 is zero either way.
4. DPIA count. R.C. 3317.022(A)(4)(a) multiplies by students certified under 3317.03(B)(21); Section 265.215(C) replaces that count for FY 2026-2027 "notwithstanding" the Revised Code. The uncodified section controls and the file follows it.
5. Totals. Guide "over $8.5 billion" to 611 districts (matches line R, state support to traditional districts); Greenbook $8.26 billion estimated traditional district foundation aid at enactment; Greenbook $11,525,218,197 all foundation aid appropriations. Different items.
6. District count. Greenbook 609 traditional districts; payment file 611 rows, two with zero enrolled ADM.
7. Brief versus sources: the brief says "statewide average base cost held at an earlier year". The act freezes it at the FY 2024 amount; the guide says the amounts "used in FY25 continue", which are the same by R.C. 3317.018(A)(2).

---

# Ohio packet, part B: revenue, property tax, side topics, reform legislation

Researched 2026-12-26. Own arithmetic is marked CALCULATION. Enrolled acts print vetoed provisions; vetoed text is not quoted here.


## 1. Revenue shares (FY 2024, provisional)

### B1. NCES, Revenues and Expenditures for Public Elementary and Secondary Education, FY 2024

- Type: primary (federal agency; First Look, provisional)
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-26
- Pinpoint: NCES 2026-008, tables 1, 2, 4; same edition kansas.md and michigan.md cite
- File: b-nces-fy24.txt

**Fact:** FY 2024 Ohio revenue (table 1, thousands of dollars; columns total, local, state, federal): $33,389,415,000 total; $16,917,831,000 local; $12,314,268,000 state; $4,157,317,000 federal. CALCULATION: local 50.7%, state 36.9%, federal 12.5%.

> Ohio 33,389,415 16,917,831 12,314,268 4,157,317

**Fact:** FY 2024 U.S. revenue (table 1, thousands; the lone 7s are footnote marks): total $1,038,226,203; local $441,329,942; state $475,652,201; federal $121,244,060. CALCULATION: local 42.5%, state 45.8%, federal 11.7%.

> $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060

**Fact:** Table 2, Ohio revenue per pupil: FY 2022 19,557; FY 2023 19,378 (change -0.9%); FY 2024 19,930 (change 2.9%). The line carries other states' names.

> Ohio Oklahoma Oregon 19,557 19,378 -0.9 19,930 2.9

**Fact:** Table 2, U.S. revenue per pupil: FY 2022 $20,273; FY 2023 $20,548; FY 2024 $21,065 (stray 4s are footnote marks).

> $20,273 $20,548 4 1.4 $21,065 4 2.5

**Fact:** Table 4, Ohio: fall membership 1,675,300 and current expenditure per pupil $17,116. CALCULATION, revenue per pupil by source (table 1 / table 4 membership): local $10,098, state $7,350, federal $2,482; U.S. (membership 49,286,224): local $8,954, state $9,651, federal $2,460.

> Ohio 1,675,300 17,116 9,898

### B2. Albert Shanker Institute / Rutgers, School Finance Indicators Database, Ohio profile

- Type: secondary
- URL: https://schoolfinancedata.org/sites/default/files/data/profiles26_oh.pdf
- Accessed: 2026-12-26
- Pinpoint: 2026 edition (2022-23 data)
- File: b-shanker-oh.txt

**Fact:** The Ohio profile to link is the 2026 edition. Its state-revenue percentage (FY 2023, Census source) is a different measure from the NCES share above.

> Percent revenue from state sources 33.5 44.7


## 2. State money

### B3. LSC Greenbook, Department of Education and Workforce, H.B. 96 as enacted

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-edu-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: fund tables; property tax reimbursement
- File: b-hb96-edu-greenbook-as-enacted.txt

**Fact:** Enacted appropriations by fund group for the whole department (GRF FY 2027 $10,334,860,007; total $15,300,066,884; see quote for the other groups).

> .  The budget also includes $10 million from lottery profits in FY 2026 for school bus safety grants. Fund Group FY 2024 Actual FY 2025 FY 2026 FY 2027 Actual Appropriation Appropriation General Revenue $9,479,672,747 $9,856,351,527 $9,971,602,583 $10,334,860,007 Lottery and sports gaming $1,644,886,236 $1,713,152,947 $1,836,438,202 $1,798,029,884 Dedicated Purpose supported $682,797,240 $711,762,329 $600,000,000 $600,000,000 by GRF transfers Other state non-GRF $49,682,151 $31,790,053 $38,723,698 $39,149,156 Federal $4,351,763,600 $2,968,305,281 $2,434,508,250 $2,528,027,837 Total $16,208,801,973 $15,281,362,137 $14,881,272,733 $15,300,066,884 % change -- -5.7% -2.6% 2.8% GRF + Lottery + Sports gaming + GRF-supported DPF $11,807,356,222 $12,281,266,803 $12,408,040,785 $12,732,889,891 % change -- 4.0% 1.0% 2.6% Overview Agency overview T

**Fact:** Total foundation aid after earmarks: $11,036,981,629 (FY 2025 actual), $11,230,057,557 (FY 2026), $11,525,218,197 (FY 2027), appropriated.

> 604, Foundation Funding – All Students $600,000,000 $600,000,000 $600,000,000 Fund 5YO0 ALI 200491, Public and Nonpublic Education Support $196,200,000 $171,200,000 $171,200,000 Fund 7017 ALI 200612, Foundation Funding – All Students $1,323,945,000 $1,436,583,202 $1,398,174,884 Total foundation aid $11,036,981,629 $11,230,057,557 $11,525,218,197 % change -- 

### B4. Sub. H.B. 434 (136th G.A.), restating H.B. 96 Section 265.10

- Type: primary (session law; effective Nov. 25, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb434/05_EN/html/
- Accessed: 2026-12-26
- Pinpoint: Section 265.10 appropriation table (columns FY 2026, FY 2027)
- File: act-hb434-enrolled.txt

**Fact:** GRF 200502 Pupil Transportation: $882,035,414 (FY 2026), $959,429,701 (FY 2027).

> | 200502 | Pupil Transportation | $882,035,414 | $959,429,701

**Fact:** GRF 200550 Foundation Funding: $8,457,598,772 (FY 2026), $8,733,217,991 (FY 2027).

> | 200550 | Foundation Funding - All Students | $8,457,598,772 | $8,733,217,991

**Fact:** Fund 5VS0 200604 Foundation Funding: $600,000,000 each year.

> | 200604 | Foundation Funding - All Students | $600,000,000 | $600,000,000

**Fact:** Fund 5YO0 200491: $171,200,000 each year.

> | 200491 | Public and Nonpublic Education Support | $171,200,000 | $171,200,000

**Fact:** Fund 7017 (lottery) 200612 Foundation Funding: $1,436,583,202 (FY 2026), $1,398,174,884 (FY 2027).

> | 200612 | Foundation Funding - All Students | $1,436,583,202 | $1,398,174,884

**CALCULATION:** FY 2027 sum of the five lines = $11,862,022,576. Less GRF earmarks shown in the greenbook foundation-aid table ($140,194,583 in 200550 and $196,609,796 in 200502) = $11,525,218,197, which equals the greenbook total. So the line items do not all go to the formula, and after earmarks they tie to the dollar. FY 2026 five-line sum: $11,547,417,388.


### B5. Am. Sub. H.B. 96 (136th G.A.), lottery provisions

- Type: primary (session law; signed June 30, 2025)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: Sections 265.330, 265.370; transfers section
- File: act-hb96-enrolled.txt

**Fact:** Lottery line 200612 is used together with GRF line 200550 to pay formula aid.

> The foregoing appropriation item 200612, Foundation Funding - All Students, shall be used in conjunction with appropriation item 200550, Foundation Funding - All Students, to distribute the amounts calculated for formula aid under section 3317.022 of the Revised Code.

**Fact:** Estimated lottery transfers to Fund 7017: $1,465,138,202 (FY 2026) and $1,471,729,884 (FY 2027), estimates.

> Estimated transfers from the State Lottery Fund (Fund 7044) to the Lottery Profits Education Fund (Fund 7017) are to be $1,465,138,202 in fiscal year 2026 and $1,471,729,884 in fiscal year 2027.

**Fact:** The budget director may move cash from the Lottery Profits Education Reserve Fund (7018) into Fund 7017 in FY 2026 and FY 2027.

> (B) Notwithstanding any other provision of law to the contrary, the Director of Budget and Management may transfer cash from Fund 7018 to the Lottery Profits Education Fund (Fund 7017) in fiscal year 2026 and fiscal year 2027.

### B6. State ex rel. Walgate v. Kasich, 2016-Ohio-1176 (quoting Ohio Const. art. XV, sec. 6(A))

- Type: primary (court's official copy)
- URL: https://www.supremecourt.ohio.gov/rod/docs/pdf/0/2016/2016-Ohio-1176.pdf
- Accessed: 2026-12-26
- Pinpoint: paragraph 3
- File: b-walgate-2016.txt

**Fact:** Constitution, art. XV, sec. 6(A): the entire net lottery proceeds go to a separate state fund used solely for elementary, secondary, vocational and special education as appropriated.

> provided that the entire net proceeds of any such lottery are paid into a fund of the state treasury that shall consist solely of such proceeds and shall be used solely for the support of elementary, secondary, vocational, and special education programs as determined in appropriations made by the General Assembly

### B7. LSC Greenbook, Ohio Lottery Commission, H.B. 96 as enacted

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-lot-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: page 1
- File: b-hb96-lot-greenbook.txt

**Fact:** Lottery Profits Education Fund transfers: FY 2024 $1,514.0 million and FY 2025 $1,447.7 million (actual); FY 2026 $1,465.1 million and FY 2027 $1,471.7 million (estimates).

> The enacted budget estimates transfers of $2,936.8 million in the FY 2026-FY 2027 biennium ($1,465.1 million in FY 2026 and $1,471.7 million in FY 2027) to the LPEF. This total would be a decrease of $24.9 million (0.8%) relative to total transfers of $2,961.7 million in the FY 2024-FY 2025 biennium ($1,514.0 million in FY 2024 and $1,447.7 million in FY 2025).


## 2a. Rollback, homestead and tangible property reimbursements

### B8. LSC Greenbook (same document as above)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-edu-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: ALI 200903 and 200417
- File: b-hb96-edu-greenbook-as-enacted.txt

**Fact:** ALI 200903 Property Tax Reimbursement - Education: FY 2025 actual $1,283,535,224; FY 2026 $1,291,917,108; FY 2027 $1,312,678,846.

> $1,283,535,224 $1,291,917,108 $1,312,678,846

### B9. Am. Sub. H.B. 186 (136th G.A.), R.C. 319.302 and 323.152

- Type: primary (session law; signed Dec. 19, 2025; effective March 20, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb186/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 319.302(B); 323.152 (323.152 later reprinted by H.B. 479 with the same percentages)
- File: act-hb186-enrolled.txt

**Fact:** H.B. 186 residential rollback schedule under R.C. 319.302.

> For property intended primarily for use in a residential activity, seven and one-half per cent for the first tax year to which this amendment applies; an additional, cumulative reduction of two and one-half percentage points for each of the following two tax years; and zero per cent

### B10. H.B. 479 (136th G.A.), R.C. 323.152

- Type: primary (session law; effective Sept. 23, 2026; no signing date in record)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb479/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 323.152(B)(2)
- File: act-hb479-enrolled.txt

**Fact:** Current owner-occupancy (homestead) reduction percentages: 5.70%, 8.92%, 12.15%, then 15.38%, counted from the first tax year the H.B. 186 amendment applies.

> (2) To provide a partial exemption, real property taxes on any homestead, and manufactured home taxes on any manufactured or mobile home on which a manufactured home tax is assessed pursuant to division (D)(2) of section 4503.06 of the Revised Code, shall be reduced for each year for which an application for the reduction has been approved. The amount of the reduction shall equal one of the following percentages of the amount of taxes to be levied by qualifying levies on the homestead or the manufactured or mobile home after applying section 319.301 of the Revised Code: (a) For the first tax year to which this amendment applies, 5.70%; (b) For the following tax year, 8.92%; (c) For the second following tax year, 12.15%; (d) For the third following tax year and every year thereafter, 15.38%.


## 3. Property tax law

### B11. Sanborn v. Hamilton Cty. Budget Comm., 2014-Ohio-5218 (quoting Ohio Const. art. XII, sec. 2)

- Type: primary (court's official copy)
- URL: https://www.supremecourt.ohio.gov/rod/docs/pdf/0/2014/2014-ohio-5218.pdf
- Accessed: 2026-12-26
- Pinpoint: paragraph 5
- File: b-sanborn-2014.txt

**Fact:** Art. XII, sec. 2 caps unvoted property tax at one per cent of true value unless voters or a municipal charter authorize more (the ten-mill limitation).

> No property, taxed according to value, shall be so taxed in excess of one per cent of its true value in money for all state and January Term, 2014 local purposes, but laws may be passed authorizing additional taxes to be levied outside of such limitation, either when approved by at least a majority of the electors of the taxing district voting on such proposition, or when provided for by the charter of a municipal corporation.

### B12. LSC Members Brief, School District Local Operating Revenue (Feb. 4, 2025)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/school-district-local-operating-revenue.pdf
- Accessed: 2026-12-26
- Pinpoint: property taxes; income tax
- File: b-school-district-local-operating-revenue.txt

**Fact:** LSC: local property tax is about 95% of school local operating revenue (net of state-paid rollbacks and homestead), income tax about 5%.

> Locally voted property taxes are the primary local funding source for schools, accounting for approximately 95% of local operating revenue, excluding the portion of property taxes paid by the state (property tax rollbacks and homestead exemption). The other 5% comes from school district income taxes.

**Fact:** Tax year 2023: traditional districts levied $12.48 billion for operating and $1.72 billion for other purposes.

> For tax year (TY) 2023, traditional school districts levied a total of $12.48 billion in property tax for operating purposes and an additional $1.72 billion for permanent improvements, debt service, and other purposes.

### B13. LSC Members Brief, Property Tax Millage Floors for School Districts (Sept. 2025)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/property-tax-millage-floors-for-school-districts.pdf
- Accessed: 2026-12-26
- Pinpoint: art. XII, sec. 2a; districts at the floor
- File: b-property-tax-millage-floors-for-school-districts.txt

**Fact:** Art. XII, sec. 2a (quoted by LSC) requires a floor to be a uniform percent of taxable value.

> Section 2a specifies that the floor be “a uniform per cent of the taxable value of the property in the districts to which the limitation applies.”

**Fact:** Tax year 2024: 477 of 611 districts (about 78%) were at the 20-mill floor in at least one class.

> As of 2024, of the 611 school districts statewide, 477 districts (about 78%) are on the 20- mill floor in at least one of the two classes of real property.

### B14. LSC Members Brief, Property Tax Reduction Factor

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/property-tax-reduction-factor.pdf
- Accessed: 2026-12-26
- Pinpoint: introduction; property classification
- File: b-property-tax-reduction-factor.txt

**Fact:** H.B. 920 of 1976 replaced a millage rollback with a tax credit for inflation on real property.

> In 1976, the General Assembly enacted H.B. 920, which made significant property tax reforms.1 One of those reforms replaced a millage rollback system that applied permanent millage reductions on tax rates for both real property, i.e., land and buildings, and personal property, i.e., moveable things, in response to inflation. That act replaced the millage rollback system with a tax credit designed to achieve a similar result for real property

**Fact:** In 1980 voters approved a constitutional amendment (art. XII, sec. 2a) letting real property be divided into two classes.

> The solution to this new tax burden shifting problem came in 1980, but it was not simply a matter of rewriting H.B. 920. The Ohio Constitution’s “uniform rule” requires all property to be taxed by uniform rule according to value, not according to how it is currently used. In 1976, there was no exception to the uniform rule. Consequently, the voters approved a constitutional amendment to prevent the emerging tax burden shift. It authorized the General Assembly to divide real property into two separate classes

### B15. H.B. 479 (136th G.A.), R.C. 319.301 (current text)

- Type: primary (session law; effective Sept. 23, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb479/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 319.301(A), (D), (E); Section 26. This text, not H.B. 129's or H.B. 186's, is current
- File: act-hb479-enrolled.txt

**Fact:** Reduction factors do not apply to fixed-sum levies (including those under 5705.199 and 5748.09) or debt, inside millage, or charter levies.

> (1) Taxes levied at whatever rate is required to produce a specified amount of tax money, including a tax levied under section 5705.199 or 5748.09 of the Revised Code, or an amount to pay debt charges; (2) Taxes levied within the one per cent limitation imposed by Section 2 of Article XII, Ohio Constitution; (3) Taxes provided for by the charter of a municipal corporation.

**Fact:** The reduction holds a levy's yield on carryover property in each class to the prior year's dollars.

> (1) Determine by what percentage, if any, the sums levied by such tax against the carryover property in each class would have to be reduced for the tax to levy the same number of dollars against such property in that class in the current year as were charged against such property by such tax in the preceding year subsequent to the reduction made under this section but before the reduction made under section 319.302 of the Revised Code.

**Fact:** For the floor, only fixed-sum levies under 5705.194 or 5705.199 approved before January 1, 2026 are excluded, and only until the county's first reappraisal or update from tax year 2026.

> As used in divisions (E)(2) and (3) of this section, "taxes charged and payable" has the same meaning as in division (B)(4) of this section after the certification of any rate reduction required by section 5705.316 of the Revised Code and excludes any tax charged and payable from a tax levied under section 5705.194 or 5705.199 of the Revised Code that is approved by electors at an election held before January 1, 2026, until the first tax year, starting in tax year 2026, that section 5715.24 of the Revised Code applies in a county that includes territory of the school district.

**Fact:** The 20-mill floor is 2% of taxable value in the class, for current expenses (school districts other than joint vocational).

> (2) If in the case of a school district other than a joint vocational or cooperative education school district any percentage required to be used in division (D)(2) of this section for either class of property could cause the total taxes charged and payable for current expenses to be less than two per cent of the taxable value of all real property in that class that is subject to taxation by the district, the commissioner shall determine what percentages would cause the district's total taxes charged and payable for current expenses against that class, after all reductions that would otherwise be made under this section, to equal, when combined with the pre-1982 joint vocational taxes against that class, the lesser of the following:

**Fact:** The joint vocational floor is 0.2% (2 mills).

> (3) If in the case of a joint vocational school district any percentage required to be used in division (D)(2) of this section for either class of property could cause the total taxes charged and payable for current expenses for that class to be less than two-tenths of one per cent of the taxable value of that class, the commissioner shall determine what percentages would cause the district's total taxes charged and payable for current expenses for that class, after all reductions that would otherwise be made under this section, to equal that amount.

**Fact:** The General Assembly itself harmonized H.B. 129's and H.B. 186's two versions of R.C. 319.301 in this section (no reconciliation by us is needed).

> Section 26. The General Assembly, applying the principle stated in division (B) of section 1.52 of the Revised Code that amendments are to be harmonized if reasonably capable of simultaneous operation, finds that the following sections, presented in this act as composites of the sections as amended by the acts indicated, are the resulting versions of the sections in effect prior to the effective date of the sections as presented in this act: Section 319.301 of the Revised Code as amended by both H.B. 129 and H.B. 186 of the 136th General Assembly;

### B16. Sub. H.B. 309 (136th G.A.), R.C. 3317.01(A) (current text)

- Type: primary (session law; signed Dec. 19, 2025; effective March 20, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb309/05_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.01(A); 5705.32
- File: act-hb309-enrolled.txt

**Fact:** Condition of state aid: a city, local or exempted village district must levy at least 20 mills for current operating expenses, unless it is below that because of reductions under 5705.31(D) or 5705.32(A) tied to its declaration under 5705.29(E). JVSD and county financing district levies and school income taxes count.

> (A) The school district, except for any educational service center and any joint vocational or cooperative education school district, levies for current operating expenses at least twenty mills, unless the school district is levying less than that amount due to a reduction in collections made under division (D) of section 5705.31 of the Revised Code or division (A) of section 5705.32 of the Revised Code relating to a declaration made by the board under division (E) of section 5705.29 of the Revised Code. Levies for joint vocational or cooperative education school districts or county school financing districts, limited to or to the extent apportioned to current expenses, shall be included in this qualification requirement. School district income tax levies under Chapter 5748. of the Revised Code, limited to or to the extent apportioned to current operating expenses, shall be included in t

**Fact:** H.B. 309 lets county budget commissions reduce levies to avoid unnecessary or excessive collections.

> "Unnecessary collections" mean collections from a tax beyond the reasonably anticipated financial needs of the taxing authority for the specific purposes of the tax after accounting for current fund balances, projected expenditures, and other available funding sources. (2) "Excessive collections" mean collections from a tax in an amount or at a rate that exceeds what is required to provide services at a level that is consistent with statutory obligations.

### B17. LSC Members Brief, Voted Property Tax Levies (Feb. 18, 2026)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/voted-property-tax-levies.pdf
- Accessed: 2026-12-26
- Pinpoint: levy table
- File: b-voted-property-tax-levies.txt

**Fact:** No new replacement levies after 2025.

> Replacement levy (R.C. 5705.192) NOTE: After 2025, taxing authorities may not levy new replacement levies.

**Fact:** No new emergency levies after 2025; an existing one may be renewed as a fixed-sum levy.

> Emergency levy (R.C. 5705.194 to 5705.197) NOTE: After 2025, school districts may not levy new emergency levies, but a previously adopted emergency levy may be renewed as a “fixed-sum” levy.

**Fact:** The full levy table (additional, renewal, debt, fixed-sum, substitute, incremental, growth, combined, income-tax and conversion levies, with reduction-factor and floor columns) is in this file; renewals by school districts from 2026 are at the current effective rate or less.

> ax reduction factors. Generally, taxing authorities can propose to renew a levy with either an increase or decrease. However, beginning in 2026, a school district may only renew a levy at its current effective rate or at a lesser rate. Yes 

### B18. Sub. H.B. 129 (136th G.A.)

- Type: primary (session law; signed Dec. 19, 2025; effective March 20, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb129/05_EN/html/
- Accessed: 2026-12-26
- Pinpoint: long title; R.C. 5705.194
- File: act-hb129-enrolled.txt

**Fact:** H.B. 129's purpose: generally include fixed-sum levies in the millage floor calculation.

> to generally include fixed-sum levies in the calculation of a school district's millage floor

### B19. LSC Final Analysis, H.B. 96 (whole act)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-bill-analysis-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: note on veto override; pp. 482-494
- File: b-hb96-bill-analysis-as-enacted.txt

**Fact:** The governor vetoed property tax provisions; the House (July 21, 2025) and Senate (Oct. 1, 2025) overrode the veto of Item #66; LSC presumes it took effect Jan. 1, 2026.

> On July 21, 2025, the House voted to override the Governor's veto of Item #66, which addresses school district and other political subdivision property tax levies (see pages 484 to 486 and 494). The Senate voted to override on October 1, 2025. Presumably, the item is subject to the referendum and therefore takes effect January 1, 2026

**Fact:** Item #66, veto overridden: no new emergency, substitute or combined income-and-property levy; no renew-and-increase; no replacement levies. (The same summary bars a new current expense levy above 100% carry-over.)

> Prohibits school districts from levying any new emergency levy, substitute levy, or combined school district income tax and property tax levy (VETO OVERRIDDEN). ▪ Eliminates school districts’ authority to renew and increase any existing levy (VETO OVERRIDDEN). ▪ Eliminates the authority of political subdivisions to levy replacement property tax levies (VETO OVERRIDDEN).

### B20. H.B. 479 (136th G.A.), R.C. 5705.316 (inside millage limit, first enacted by H.B. 335)

- Type: primary (session law; effective Sept. 23, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb479/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 5705.316(B)(1), (E); Section 23
- File: act-hb479-enrolled.txt

**Fact:** In reappraisal and update years the county budget commission adjusts inside-millage rates so taxes grow no faster than the inflation factor (GDP deflator).

> (B)(1) Notwithstanding division (D) of section 133.25 of the Revised Code and except as provided in divisions (B)(2) and (D) of this section, in September of each tax year in which a county undergoes a reappraisal or triennial update, the county budget commission shall adjust the rate of any levy within the ten-mill limitation so that the increase in current taxes charged and payable for that levy over the base taxes charged and payable for that levy do not exceed the product of the base taxes charged and payable and the inflation factor certified under division (F) of this section for that tax year, rounded to the nearest multiple of one hundred dollars.

**Fact:** If collections do not rise, a taxing unit may ask to restore the rate up to a certified ceiling.

> (E) If the current taxes charged and payable for a levy within the ten-mill limitation do not increase for a tax year to which section 5715.24 of the Revised Code applies in the county compared to the base taxes charged and payable, then the county auditor, in September of that year, shall calculate the increased rate of the levy that would cause the levy's current taxes charged and payable to be the same as the levy's base taxes charged and payable, rounded to the nearest one hundredths of one mill, and shall certify to the applicable taxing unit the increased rate.

**Fact:** Applies from tax year 2026 (manufactured homes 2027).

> The amendment by this act of section 5705.316 of the Revised Code applies to tax year 2026 and thereafter for property on the real property tax list and to tax year 2027 for manufactured and mobile homes on the manufactured home tax list.

### B21. Am. Sub. H.B. 186 (136th G.A.), inflation cap credit (R.C. 319.303)

- Type: primary (session law; effective March 20, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb186/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 319.303; Sections 3-5
- File: act-hb186-enrolled.txt

**Fact:** Text of the new R.C. 319.303 credit for school districts on the floor (indexed to the GDP deflator over three tax years).

> Sec. 319.303. (A) As used in this section: (1) "Qualifying nonbusiness property" means real property or a manufactured or mobile home that meets all of the following requirements: (a) The property is either of the following: (i) Real property that is classified as to use as residential/agricultural property pursuant to section 5713.041 of the Revised Code, but is not classified as a pond or lake; (ii) A manufactured or mobile home on which a manufactured home tax is assessed pursuant to division (D)(2) of section 4503.06 of the Revised Code. (b) The property is located in a county that, for the tax year, is undergoing a reappraisal or triennial update. (c) The property is located in a school district or joint vocational school district that meets either of the following requirements for the tax year: (i) The district is subject to an adjustment under division (E) of section 319.301 of th

**Fact:** Section 4 gives retroactive credits for 2023 and 2024 reappraisals.

> Section 4. (A) All terms used in this section have the same meanings as in section 319.303 of the Revised Code, as enacted by this act. (B) Within sixty days after the effective date of this section, the Tax Commissioner shall do all of the following: (1) For all property located in a county that underwent a reappraisal or triennial update in tax year 2023 or 2024, determine whether the property would have been eligible for a reduction in taxes under section 319.303 of the Revised Code for that tax year if that section had been in effect for that tax year; (2) For all property that would have been eligible for a reduction in taxes, as determined under division (B)(1) of this section, compute

**Fact:** Section 5 provides state reimbursement of district losses.

> Section 5. (A) All terms used in this section have the same meanings as in section 319.303 of the Revised Code, as enacted by this act. (B) For each school district or joint vocational school district that includes property that is subject to a reduction in taxes under Section 4 of this act for tax year 2025, in the case of property on the real property tax list, or tax year 2026, in the case of property on the manufactured home tax list, the Tax Commissioner shall, on or before August 1, 2026, calculate the difference obtained by subtracting the amount described in division (B)(2) of this section from the amount described in division (B)(1) of this section: (1) The total taxes charged and p

### B22. Report of the Joint Committee on Property Tax Review and Reform

- Type: primary (legislative committee; history narrative)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/monthly-agency-reports/agency-reports/files/jntcomttepropertytaxfinal.pdf
- Accessed: 2026-12-26
- Pinpoint: H.B. 920 history
- File: b-jntcomtte.txt

**Fact:** Committee account: the General Assembly passed H.B. 920 in 1976 as a new millage rollback.

> the General Assembly responded in 1976 with H.B. 920, a new and improved millage rollback.


## 4. Joint vocational districts, service centers, income tax, buildings

### B23. LSC Members Brief, Joint Vocational School District Funding (Nov. 17, 2026)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/joint-vocational-school-district-funding.pdf
- Accessed: 2026-12-26
- Pinpoint: overview; FY 2026
- File: b-joint-vocational-school-district-funding.txt

**Fact:** 49 JVSDs, about 3.3% of public students; FY 2026 funding $559.1 million; formula similar to traditional districts.

> There are 49 JVSDs in Ohio, educating approximately 3.3% of total public school students. JVSDs are funded with a formula that is similar to the formula for traditional districts. For FY 2026, funding to JVSDs totaled $559.1 million.

### B24. H.B. 96, R.C. 3317.11 (educational service centers)

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.11(A)-(C); Section 265.210
- File: act-hb96-enrolled.txt

**Fact:** FY 2026-2027 ESC state formula: base amount $356,250, plus $24.72 per student from 5,001 to 35,000 and $30.90 above, phased from a funding base.

> (C) For fiscal years 2026 and 2027, the department shall calculate an amount for each educational service center as follows: (1) If the educational service center has a student count of 5,000 students or less, the base amount. (2) If the educational service center has a student count greater than 5,000 students but less than or equal to 35,000 students, the following sum: The base amount + [(the educational service center's student count - 5,000) X $24.72] (3) If the educational service center has a student count greater than 35,000 students, the following sum: The base amount + (30,000 X $24.72) + [(the educational service center's student count - 35,000) X $30.90]

**Fact:** Base amount $356,250.

> (1) For fiscal years 2026 and 2027, "base amount" is equal to $356,250.

**Fact:** ESC state reimbursement earmark up to $49,152,105 (FY 2026) and $51,023,465 (FY 2027), appropriated.

> up to $49,152,105 in fiscal year 2026 and up to $51,023,465 in fiscal year 2027 shall be reserved to fund the state reimbursement of educational service centers under section 3317.11 of the Revised Code.

### B25. LSC Members Brief, Educational Service Centers (Sept. 22, 2025)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/educational-service-centers.pdf
- Accessed: 2026-12-26
- Pinpoint: service agreements; funding
- File: b-educational-service-centers.txt

**Fact:** Client districts pay $6.50 per pupil, deducted from state aid; ESCs have no taxing authority.

> ESCs have no taxing or bonding authority and most of their funding is derived from their fee-based service contracts with school districts, community schools, STEM schools, and political subdivisions. ESCs also, however, receive state funding from several different sources for the services they provide. First, client districts must annually pay a per-pupil amount of $6.50.

**Fact:** Districts with 16,000 or fewer students must have an ESC agreement.

> The board of education of each city, exempted village, or local school district with an average daily student enrollment of 16,000 or fewer students, according to the district’s most recent state report card, must enter into an agreement with an ESC to receive services.

### B26. H.B. 96, R.C. 5748.01 and 5748.02 (school district income tax)

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 5748.01(E), 5748.02
- File: act-hb96-enrolled.txt

**Fact:** Two bases: traditional (modified AGI less exemptions) or earned income only (wages and net self-employment earnings).

> (E) "Taxable income" means one of the following, as specified in the resolution imposing the tax: (1) Modified adjusted gross income for the taxable year, as defined in section 5747.01 of the Revised Code, less the exemptions provided by section 5747.025 of the Revised Code; (2) Wages, salaries, tips, and other employee compensation to the extent included in modified adjusted gross income as defined in section 5747.01 of the Revised Code, and net earnings from self-employment, as defined in section 1402(a) of the Internal Revenue Code, to the extent included in modified adjusted gross income.

### B27. LSC Members Brief, School District Local Operating Revenue (same as above)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/school-district-local-operating-revenue.pdf
- Accessed: 2026-12-26
- Pinpoint: FY 2024
- File: b-school-district-local-operating-revenue.txt

**Fact:** FY 2024: 212 districts (34.8%) had an income tax and collected $679.5 million.

> In FY 2024, the 212 (34.8%) school districts with active income tax levies collected a total of $679.5 million in revenue from those levies.

### B28. LSC Members Brief, School Facilities Assistance (Oct. 2025)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/school-facilities-october-2025.pdf
- Accessed: 2026-12-26
- Pinpoint: one page
- File: b-school-facilities.txt

**Fact:** The Ohio Facilities Construction Commission funds school buildings; it succeeded the School Facilities Commission created in 1997.

> The Ohio Facilities Construction Commission (OFCC) provides funding, management oversight, and technical assistance to public districts and schools for the construction and renovation of K-12 classroom facilities. OFCC is the successor agency to the Ohio School Facilities Commission, which was created in 1997 by S.B. 102 of the 122nd General Assembly.

**Fact:** The main program (CFAP) bases the state share on valuation per pupil with a small income adjustment; lower-wealth districts get more and are served sooner.

> Classroom Facilities Assistance Program Addresses the entire facilities of traditional districts State funding based on average valuation per pupil, with a small adjustment based on income Lower wealth districts receive a greater share of state assistance and are also served sooner

**Fact:** Status counts (Oct. 2025): 320 districts completed, 66 funded and underway, 161 offered but lacking local share, 111 not yet offered.

> 320 Districts in which all necessary facility updates are completed 66 Districts that have been provided funding and work on facilities has begun 161 Districts offered funding but unable to acquire or still seeking required local share 111 Districts not yet offered funding

### B29. H.B. 33, R.C. 3318.011 (ranking valuation)

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_135/legislation/hb33/06_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3318.011(A)
- File: b-act-hb33.txt

**Fact:** Adjusted valuation per pupil = valuation per pupil minus $30,000 x (1 - income factor).

> (A) Calculate the adjusted valuation per pupil of each city, local, and exempted village school district according to the following formula: Am. Sub. H. B. No. 33 135th G.A. 5083 The district's valuation per pupil - [$30,000 X (1 - the district's income factor)].

### B30. S.B. 450 (136th G.A.), capital appropriations and programs

- Type: primary (session law; signed June 15, 2026; effective on signing as emergency)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb450/05_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3318.33, 3318.49, 3318.042; Section 237
- File: act-sb450-enrolled.txt

**Fact:** New appropriation for School Building Program Assistance (line C23002, Fund 7032): $600,000,000.

> | C23002 | School Building Program Assistance | $600,000,000

**Fact:** New aging school accelerator pilot with at least 40% state share.

> (C) The commission shall set aside from the amounts appropriated to the commission for classroom facilities assistance projects for the appropriate fiscal year an amount determined by the commission to be adequate to serve qualifying districts and offer the funding to qualifying districts. The state share of the basic project cost for a classroom facilities project under the pilot program shall be at least forty per cent of the total project cost.

**Fact:** Corrective action program for defective or omitted work.

> Sec. 3318.49. (A) The corrective action program is hereby established to provide funding for the correction of work, in connection with a project funded under sections 3318.01 to 3318.20, section 3318.33, or sections 3318.40 to 3318.45 of the Revised Code, that is found after occupancy of the facility to be defective or to have been omitted.

### B31. H.B. 479 (136th G.A.), R.C. 3318.36(F)

- Type: primary (session law; effective Sept. 23, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb479/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3318.36(F): the 2026 change to local share
- File: act-hb479-enrolled.txt

**Fact:** Certain districts with agreements ten or more years old may ask for a recalculated percentile ranking (and so local share).

> (F)(1) If a school district becomes eligible for state assistance under sections 3318.01 to 3318.20 of the Revised Code or priority for assistance under section 3318.364 of the Revised Code for its entire project or for future segments, the district may request, and the commission may recalculate, the district's most recent percentile ranking if all of the following apply: (a) The district entered into an agreement described in division (B)(1) of this section ten or more years prior to the beginning of the most recent fiscal year. (b) The district's percentile ranking in at least three of the five most recent fiscal years resulted in a decrease of fifteen per cent or more in the district's portion of the basic project cost compared to the district's portion of the basic project cost under an agreement described in division (B)(1) of this section. (c) The increase in state funds for the district's project is more than the amount of local expenditures paid by the district under division (B)(1) of this section. (d) The district has not previously been awarded funding under sections 3318


## 5. Scholarships (vouchers)

### B32. LSC Greenbook, scholarship estimates

- Type: primary (legislative agency; estimates)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-edu-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: Table 3 and Table 4
- File: b-hb96-edu-greenbook-as-enacted.txt

**Fact:** Estimated students and payments ($ millions), FY 2025 / 2026 / 2027, by program; totals 163,985 / 174,924 / 185,008 students and $1,074.4 / $1,175.8 / $1,264.9 million. LSC publishes these in millions only; H.B. 96 funds them inside GRF 200550 with no per-program line.

> Table 3. Estimated Scholarship Students and Payments by Program ($ in millions), FY 2025-FY 2027 Estimated Estimated Estimated Estimated Estimated Estimated Scholarship Students Students Students Payments Payments Payments Program FY 2025 FY 2026 FY 2027 FY 2025 FY 2026 FY 2027 EdChoice expansion 100,011 107,512 113,962 $475.4 $521.2 $563.5 Traditional EdChoice 42,699 45,260 47,976 $292.7 $316.5 $342.2 Autism 5,031 5,333 5,653 $150.7 $169.1 $181.0 JPSN 8,311 8,727 9,163 $101.1 $112.4 $119.2 Cleveland 7,933 8,092 8,254 $54.4 $56.6 $58.9 Total 163,985 174,924 185,008 $1,074.4 $1,175.8 $1,264.9

**Fact:** Autism maximum rises from $32,445 to $34,000; Jon Peterson capped at $34,000.

> The budget also increases the maximum award amount for students who receive the Autism scholarship from $32,445 in FY 2025 to $34,000 in each fiscal year, providing parity with the JPSN capped amount.

**Fact:** Jon Peterson effective maximums, FY 2025 and FY 2026-2027, categories 1-6.

> Education Category FY 2025 H.B. 96 FY 2026-FY 2027 Category 1 $9,585 $10,045 $12,470 $13,069 $19,150 $20,069 $22,977 $24,080 $28,387 $29,750 $32,445 $34,000 Category 2 Category 3 Category 4 Category 5 Category 6 The budget also increases the maximum award amount for students who receive the Autism scholarship from $32,

### B33. LSC Members Brief, School Choice Program Funding (Nov. 17, 2026)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/school-choice-program-funding.pdf
- Accessed: 2026-12-26
- Pinpoint: FY 2026
- File: b-school-choice-program-funding.txt

**Fact:** FY 2026 scholarship payments $1.17 billion: Traditional EdChoice $284.7M, Expansion $532.9M, Autism $186.7M, Jon Peterson $114.2M, Cleveland $55.1M.

> Scholarship Payments by Program ($ in millions), FY 2026 (Total: $1.17 billion) Traditional EdChoice, $284.7, 24.3% EdChoice Expansion, $532.9, 45.4% Autism, $186.7, 15.9% JPSN, $114.2, 9.7% Cleveland, $55.1, 4.7%

**Fact:** EdChoice maximums $6,166 (K-8) and $8,408 (9-12), full up to 450% of poverty ($148,500, family of four, 2026), then scaled down; minimum 10% at 783%.

> The maximum scholarship amounts are $6,166 for grades K-8 students and $8,408 for grades 9-12 students and are awarded to families with incomes up to 450% of the federal poverty level (FPL), which equates to $148,500 for a family of four in 2026. Scholarship amounts scale down based on income for families who make more than 450% FPL using a logarithmic formula. For example, the formula results in a student with a family income of 550% FPL receiving 50% of the base amount and a student with a family income of 650% FPL receiving 25% of the base amount. However, the formula sets a minimum scholarship amount equal to 10% of the base amount, which is triggered at 783% FPL.

### B34. DEW, Ohio's Scholarship Programs Annual Report, FY 2025

- Type: primary (agency; actual payments)
- URL: https://education.ohio.gov/getattachment/About/Annual-Reports/2025-Scholarship-Annual-Report.pdf.aspx?lang=en-US
- Accessed: 2026-12-26
- Pinpoint: program summaries
- File: b-scholarship-annual-2025.txt

**Fact:** FY 2025 actuals: Traditional EdChoice 42,607 students, more than $283 million.

> The Traditional EdChoice Scholarship Program served 42,607 students, awarded more than $283 million in tuition support to students assigned to underperforming public schools.

**Fact:** Expansion 100,939 students, nearly $493 million.

> The EdChoice Expansion Program, which bases eligibility on household income, experienced the most significant growth, serving 100,939 students and distributing nearly $493 million in scholarships.

**Fact:** Cleveland 8,345 students, more than $55 million.

> The Cleveland Scholarship Program, Ohio’s longest-running choice initiative, supported 8,345 students within the Cleveland Metropolitan School District providing more than $55 million in tuition assistance.

**Fact:** Autism 6,016 students, more than $160 million.

> The Autism Scholarship Program provided 6,016 students with access to specialized services and educational settings tailored to their unique needs, with more than $160 million in expenditures.

**Fact:** Jon Peterson 8,680 students, about $103 million.

> The Jon Peterson Special Needs Scholarship Program served 8,680 students across 494 school districts, with 530 approved providers delivering individualized services aligned with students’ Individualized Education Programs (IEPs). Scholarship expenditures during the 2024-25 school year totaled approximately $103 million.

**Fact:** Cleveland: residents of the Cleveland district in grades K-12.

> Students who currently reside in the Cleveland Municipal School District and will be in grades K-12 for the school year in which they plan to participate are eligible for this program.

### B35. H.B. 455 (136th G.A.), R.C. 3310.03 (Traditional EdChoice eligibility, current)

- Type: primary (session law; signed July 10, 2026; effective Oct. 9, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3310.03(A)
- File: act-hb455-enrolled.txt

**Fact:** Current building-based eligibility rule for Traditional EdChoice (read the whole of division (A) in the file before quoting further).

> Sec. 3310.03. Subject to division (G) of this section, a student is an "eligible student" for purposes of the educational choice scholarship pilot program if the student's resident district is not a school district in which the pilot project scholarship program is operating under sections 3313.974 to 3313.979 of the Revised Code, the student satisfies one of the conditions in division (A), (B), or (C) of this section, and the student maintains eligibility to receive a scholarship under division (D) of this section. However, any student who received a scholarship for the 2020-2021 school year under this section, as it existed prior to March 2, 2021, shall continue to receive that scholarship until the student completes grade twelve, as long as the student maintains eligibility to receive a scholarship under division (D) of this section. (A)(1) A student is eligible for a scholarship if the student is enrolled in a school building operated by the student's resident district and to which both of the following apply: (a) The building was ranked in the lowest twenty per cent of all buildings operated by city, local, and exempted village school districts according to performance index score, as determined by the department of education and workforce, for at least two of the three most recent consecutive rankings issued prior to the first day of July of the school year for which a sch

### B36. H.B. 33, R.C. 3310.08 (income scaling; not reprinted by later 136th G.A. acts saved here)

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_135/legislation/hb33/06_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3310.08(A)
- File: b-act-hb33.txt

**Fact:** Income scaling uses a constant multiplier of 0.50 and a minimum of 10% of the base amount (vetoed ESA text in H.B. 96 at 3310.26 looks similar; do not confuse them).

> (1) "Constant multiplier" means 0.50. (2) "Base amount" means the maximum educational choice scholarship amount for the student's grade level under division (A)(10)(a)(ii)(I) of section 3317.022 of the Revised Code for the fiscal year. (3) "Federal poverty level multiplier" means a percentage equal to the student's family income percentage of the federal poverty guidelines for the fiscal year. (4) "Federal poverty guidelines" has the same meaning as in section 5101.46 of the Revised Code. (5) "Power equation" means the following formula: The federal poverty level multiplier X ln(constant multiplier) (6) "Minimum amount" means an amount equal to the student's base amount multiplied by ten per cent.

### B37. H.B. 96, R.C. 3317.022 (scholarship amounts and direct payment) and 3313.975

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.022(A)(10)-(13), (E)-(H)
- File: act-hb96-enrolled.txt

**Fact:** Cleveland amount: lesser of net tuition or $5,500 (K-8) / $7,500 (9-12) as base figures, which rise with the statewide average base cost.

> (ii) $5,500, if the student is in grades kindergarten through eight, or $7,500, if the student is in grades nine through twelve. The amounts specified in division (A)(11)(a)(ii) of this section shall increase in future fiscal years by the same percentage that the statewide average base cost per pupil increases in future fiscal years.

**Fact:** Jon Peterson formula base $7,190 plus category add-ons, capped at $34,000.

> (ii) $7,190 plus an amount determined as follows: (I) If the student is receiving special education services for a disability specified in division (A) of section 3317.013 of the Revised Code, $2,855; (II) If the student is receiving special education services for a disability specified in division (B) of section 3317.013 of the Revised Code, $5,879; (III) If the student is receiving special education services for a disability specified in division (C) of section 3317.013 of the Revised Code, $12,879; (IV) If the student is receiving special education services for a disability specified in division (D) of section 3317.013 of the Revised Code, $16,890; (V) If the student is receiving special education services for a disability specified in division (E) of section 3317.013 of the Revised Code, $22,560; (VI) If the student is receiving special education services for a disability specified in division (F) of section 3317.013 of the Revised Code, $31,932. (iii) $34,000.

**Fact:** The state pays EdChoice directly to the parent (or adult student), monthly.

> (E) The department shall distribute to the parent of each student for whom an educational choice scholarship is awarded under section 3310.03 or 3310.032 of the Revised Code, or to the student if at least eighteen years of age, from the funds paid to the educational choice scholarship unit under this section, a scholarship equal to the amount calculated for the student under division (A)(10)(a) of this section. The scholarship shall be distributed in monthly partial payments

**Fact:** The Cleveland program applies to districts that are or have been under federal court supervision.

> (A) The director of education and workforce shall implement the pilot project scholarship program and shall include in such program any school districts that are or have ever been under federal court order requiring supervision and operational management of the district by the state superintendent or director. The program shall provide for a number of students residing in any such district to receive scholarships to attend alternative schools, and for an equal number of students to receive tutorial assistance grants while attending public school in any such district.

### B38. LSC Final Analysis, H.B. 96

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-bill-analysis-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: p. 226
- File: b-hb96-bill-analysis-as-enacted.txt

**Fact:** No new education savings account: the Nonchartered Educational Savings Account Program was vetoed.

> The Governor vetoed a provision that would have established the Nonchartered Educational Savings Account Program to begin operating in the 2026-2027 school year for eligible students enrolling in participating nonchartered nonpublic schools.

### B39. H.B. 110 (134th G.A.), direct funding

- Type: primary (session law; FY 2022-2023 budget)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_134/legislation/hb110/07_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.022(E)
- File: b-act-hb110.txt

**Fact:** H.B. 110 (FY 2022-2023 budget) enacted the state scholarship unit and direct payment of EdChoice to parents; the former deduction of scholarships appears only as struck text in the act and is not quoted.

> (E) The department shall distribute to the parent of each student for whom an educational choice scholarship is awarded under section 3310.03 or 3310.032 of the Revised Code, or to the student if at least eighteen years Am. Sub. H. B. No. 110 134th G.A. 955 of age, from the funds paid to the educational choice scholarship unit under this section,

### B40. H.B. 96, reference to the former deductions

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: definition referring to pre-Sept. 30, 2021 law
- File: act-hb96-enrolled.txt

**Fact:** Before September 30, 2021, community and STEM school payments were deducted from districts.

> (The amount paid to the district under division (A)(5) of section 3317.022 of the Revised Code, as that division existed prior to September 30, 2021, for fiscal year 2019) - (the amounts deducted from the district and paid to a community school under division (C)(1)(e) of section 3314.08 of the Revised Code or a science, technology, engineering, and mathematics school under division (E) of section 3326.33 of the Revised Code as those divisions existed prior to September 30, 2021, for fiscal year 2020 in accordance


## 5a. Community schools

### B41. H.B. 96, R.C. 3317.022 and 3317.31

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.022(C)(14), (D); 3317.31; Sections 265.350-.360
- File: act-hb96-enrolled.txt

**Fact:** The department pays each community and STEM school directly per enrolled student.

> (D)(1) Except as provided in division (B) of section 3317.026 of the Revised Code, the department shall distribute to each community school established under Chapter 3314. of the Revised Code and to each STEM school established under Chapter 3326. of the Revised Code, from the funds paid to the community and STEM school unit under this section, an amount for each student enrolled in the school equal to the sum of the following:

**Fact:** Equity supplement: $500 per pupil FY 2026, $400 FY 2027, site-based community schools only.

> (g) If the school is a community school that is not an internet- or computer-based community school, an equity supplement equal to $500 for fiscal year 2026 and $400 for fiscal year 2027 for each student enrolled in the school.

**Fact:** Facilities aid: $1,000 per full-time-equivalent student, $25 for e-school students, each year.

> Sec. 3317.31. The department of education and workforce shall pay each community school established under Chapter 3314. of the Revised Code and each STEM school established under Chapter 3326. of the Revised Code an amount equal to twenty-five dollars in each fiscal year for each full-time equivalent student in an internet- or computer-based community school and one thousand dollars in each fiscal year for each full-time equivalent student in all other community or STEM schools for assistance with the cost associated with facilities.

**Fact:** Quality support and facilities aid are prorated if appropriations fall short.

> The foregoing appropriation item 200684, Community School Facilities, shall be used to distribute the amounts calculated under section 3317.31 of the Revised Code for assistance with the cost associated with facilities. If the amount appropriated is not sufficient, the Department shall prorate the amounts so that the aggregate amount appropriated is not exceeded.

### B42. LSC Members Brief, School Choice Program Funding

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/school-choice-program-funding.pdf
- Accessed: 2026-12-26
- Pinpoint: community and STEM schools, FY 2026
- File: b-school-choice-program-funding.txt

**Fact:** State share for community and STEM schools is effectively 100%.

> In other words, the state share for community and STEM schools is effectively 100%.

**Fact:** FY 2026: $1.38 billion for 126,563 FTE students.

> In FY 2026, the state provided $1.38 billion in state foundation aid to community and STEM schools to educate 126,563 full-time equivalent (FTE) students.

**Fact:** Facilities paid from lottery profits; $90.2 million in FY 2026, prorated to 98.7%.

> Facilities funding is paid using lottery profits. In FY 2026, facilities funding for community and STEM schools statewide was $90.2 million. FY 2026 facilities funding was prorated to 98.7% of the calculated amount

**Fact:** FY 2026 equity supplement $43.0 million to 324 site-based schools.

> In FY 2026, the 324 site- based community schools received a total of $43.0 million from the equity supplement.

**Fact:** Quality support: $115.0 million, prorated to 80.7% (FY 2026).

> 115.0 million under the program. Each school’s payment was prorated to 80.7% of the calculated amount to avoid exceeding the program’s appropriation.

### B43. DEW, Community/STEM School foundation payment data, December 14, 2026 (FY 2027)

- Type: primary (agency data file)
- URL: https://education.ohio.gov/Topics/Finance-and-Funding/School-Payment-Reports/State-Funding-For-Schools/Community-School-Funding/Community-School-Payment-Reports-Excel-Format-1
- Accessed: 2026-12-26
- Pinpoint: xlsx, sheets Summary_SFPR and Detailed_SFPR (converted to CSV)
- File: b-comm-dec2026-Parameters.csv

**Fact:** Data are FY 2027, payment of December 14, 2026.

> Fiscal Year,2027 Payment Date,"December 14, 2026"

**CALCULATION** (sums over b-comm-dec2026-Summary_SFPR.csv and -Detailed_SFPR.csv): 360 schools (327 site-based community, 25 e-schools, 8 STEM); enrolled ADM 129,855.07; total state support $1,554,469,303.02; net state funding $1,539,925,081.01; equity supplement $35,087,387.72; facilities $90,154,999.02. These are annualized figures as of this payment, not final.



## 6. Reform history

### B44. Board of Edn. of City School Dist. of Cincinnati v. Walter, 58 Ohio St.2d 368 (1979)

- Type: primary (via Harvard Caselaw Access Project)
- URL: https://static.case.law/ohio-st-2d/58/html/0368-01.html
- Accessed: 2026-12-26
- Pinpoint: background
- File: c-ohio-st-2d-58-0368-01.txt

**Fact:** 1935: first Foundation Program (116 Ohio Laws 585), a flat per-attendance grant plus additional aid for poorer districts.

> In 1935, the General Assembly enacted the first Foundation Program (116 Ohio Laws 585, 587), providing substantial financial aid to school districts. This program consisted of a flat distribution to each school district, based on average daily attendance, and “additional aid” for poorer school districts.

### B45. H.B. 66 (126th G.A.), tangible personal property phase-out

- Type: primary (session law; effective June 30, 2005)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_126/legislation/hb66/07_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 5711.22; 5751.21
- File: b-act-hb66.txt

**Fact:** General business tangible personal property assessment phased to zero: 18.75% (2006), 12.5% (2007), 6.25% (2008), zero from 2009.

> e rate of twenty-five per cent following percentages of its true value in money: (1) For tax year 2005, twenty-five per cent of true value; (2) For tax year 2006, eighteen and three-fourths per cent of true value; Am. Sub. H. B. No. 66 126th G.A. 1570 (3) For tax year 2007, twelve and one-half per cent of true value; (4) For tax year 2008, six and one-fourth per cent of true value; (5) For tax year 2009 and each tax year thereafter, zer

**Fact:** School districts were reimbursed, computed yearly 2007 through 2017.

> Sec. 5751.21. (A) Not later than the thirty-first day of July of 2007 through 2017, the department of education shall determine the following for each school district and each joint vocational school district eligible

### B46. LSC Greenbook (current replacement payments)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-edu-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- Pinpoint: ALI 200417
- File: b-hb96-edu-greenbook-as-enacted.txt

**Fact:** Remaining replacement payments: $46,478,241 (FY 2026) and $42,618,185 (FY 2027).

> $46,478,241 $42,618,185

### B47. LSC, Changes to the School Funding Formula Following the End of the DeRolph Litigation (April 2020)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/changes-to-the-school-funding-formula-following-the-end-of-the-derolph-litigation.pdf
- Accessed: 2026-12-26
- Pinpoint: H.B. 1, 153, 59
- File: b-changes-to-the-school-funding-formula-following-the-end-of-the-derolph-litigation.txt

**Fact:** H.B. 1 (2009) enacted the Evidence-Based Model, computing an adequacy amount from components.

> In H.B. 1 of the 128th General Assembly (the budget act for fiscal years 2010 and 2011), the General Assembly replaced the “building blocks” methodology with a new school funding method unofficially known as the “Evidence-Based Model” (or “EBM”). This funding system did not use a per-pupil formula amount but instead computed an aggregate of various personnel and nonpersonnel components, known as the “adequacy amount.”

**Fact:** H.B. 153 (2011) repealed it for a temporary formula based on wealth-adjusted FY 2011 funding.

> H.B. 153 of the 129th General Assembly (the budget act for fiscal years 2012 and 2013) repealed the EBM and replaced it with a temporary, two-year provision to provide funding to school districts based on a wealth-adjusted portion of their state operating funds for fiscal year 2011 under the EBM.

**Fact:** H.B. 59 (2013) restored a per-pupil formula amount with a state share index.

> The temporary formula was created in anticipation of a permanent system to replace the EBM, which was enacted in H.B. 59 of the 130th General Assembly (the budget act for fiscal years 2014 and 2015). Similar to school funding models enacted prior to the EBM, the current statutory funding system specifies a per-pupil formula amount. It then uses that amount, along with a district’s “state share index”

### B48. H.B. 1 (128th G.A.), transitional aid

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_128/legislation/hb1/09_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3306.19
- File: b-act-hb1.txt

**Fact:** H.B. 1 transitional aid guaranteed 99% of base in FY 2010 and 98% in FY 2011.

> Sec. 3306.19. (A) The department of education shall calculate and pay transitional aid in fiscal years 2010 and 2011 to each city, local, and exempted village school district in accordance with this section. For fiscal year 2010, the amount of a district's transitional aid shall be the positive difference of ninety-nine per cent of its transitional aid base

### B49. H.B. 153 (129th G.A.), temporary formula

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_129/legislation/hb153/08_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: Section 267.30.50
- File: b-act-hb153.txt

**Fact:** FY 2012-2013 operating funding built from the FY 2011 amount.

> SECTION 267.30.50. FUNDING FOR CITY, EXEMPTED VILLAGE, AND LOCAL SCHOOL DISTRICTS (A) For each of fiscal years 2012 and 2013, the Department of Education shall compute and pay operating funding for each city, exempted village, and local school district according to the following formula:

### B50. H.B. 59 (130th G.A.)

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_130/legislation/hb59/08_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.02; temporary transitional aid
- File: b-act-hb59.txt

**Fact:** Formula amount $5,745 (FY 2014) and $5,800 (FY 2015).

> "Formula amount" means $5,745, for fiscal year 2014, and $5,800, for fiscal year 2015.

**Fact:** Transitional aid guaranteed no district lost foundation funding against its guarantee base.

> (A) For fiscal years 2014 and 2015, the Department shall pay temporary transitional aid to each city, local, or exempted village school district that experiences any decrease in its state foundation funding for the current fiscal year from its transitional aid guarantee base.

### B51. H.B. 110 (134th G.A.), Fair School Funding Plan

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_134/legislation/hb110/07_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.012(B); Sections 265.215-.220
- File: b-act-hb110.txt

**Fact:** Base cost inputs: FY 2018 data.

> (B) When calculating a district's aggregate base cost under this section, the department shall use data from fiscal year 2018

**Fact:** General phase-in 16.67% (FY 2022), 33.33% (FY 2023).

> the General Assembly has determined that the general phase-in percentage for fiscal year 2022 shall be 16.67 per cent and the general phase-in percentage for fiscal year 2023 shall be 33.33 per cent.

**Fact:** Disadvantaged pupil impact aid phase-in 0% (FY 2022), 14% (FY 2023).

> the General Assembly has determined that the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2022 shall be 0 per cent and the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2023 shall be 14 per cent.

### B52. H.B. 33 (135th G.A.)

- Type: primary (session law; signed July 4, 2023)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_135/legislation/hb33/06_EN/pdf/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.012(B); Section 265.280
- File: b-act-hb33.txt

**Fact:** Base cost inputs updated to FY 2022 data (the act prints the struck year 2018 next to 2022).

> (B) When calculating a district's aggregate base cost under this section, the department shall use data from fiscal year 2018 2022 for all of the following

**Fact:** General phase-in 50% (FY 2024), 66.67% (FY 2025).

> the General Assembly has determined that the general phase-in percentage for fiscal year 2024 shall be 50 per cent and the general phase-in percentage for fiscal year 2025 shall be 66.67 per cent.

**Fact:** DPIA phase-in 50% and 66.67%.

> the General Assembly has determined that the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2024 shall be 50 per cent and the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2025 shall be 66.67 per cent.

### B53. H.B. 96 (136th G.A.)

- Type: primary (session law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: R.C. 3317.012(B); Section 265.220
- File: act-hb96-enrolled.txt

**Fact:** Base cost inputs stay at FY 2022 data.

> (B) When calculating a district's aggregate base cost under this section, the department shall use data from fiscal year 2022 for all of the following:

**Fact:** General and DPIA phase-in 83.33% (FY 2026), 100% (FY 2027). Fully phased in is not the same as inputs being current.

> For purposes of division (X)(1) of section 3317.02 of the Revised Code, the General Assembly has determined that the general phase-in percentage for fiscal year 2026 shall be 83.33 per cent and the general phase-in percentage for fiscal year 2027 shall be 100 per cent.


## 7. What to watch

### B54. Sub. H.B. 413 (136th G.A.) - PENDING

- Type: primary (bill text as passed; sent to governor Dec. 21, 2026, no signature recorded by Dec. 26; NOT law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb413/08_EN/html/
- Accessed: 2026-12-26
- Pinpoint: new R.C. 319.305; item 200631
- File: act-hb413-enrolled.txt

**Fact:** Pending: would replace the inside-millage rate adjustment with a taxpayer stability credit (and raise line 200631 for FY 2027 to $142,000,000).

> (F) The county treasurer shall identify the credit authorized under this section on each tax bill delivered under section 323.13 or 4503.06 of the Revised Code as the "taxpayer stability credit."

### B55. Sub. S.B. 113 (136th G.A.) - PENDING

- Type: primary (sent to governor Dec. 21, 2026, unsigned; NOT law)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb113/05_EN/html/
- Accessed: 2026-12-26
- Pinpoint: Section 265.210; R.C. 3317.0215
- File: act-sb113-enrolled.txt

**Fact:** Pending: would let excess FY 2027 ESC reimbursement earmark reimburse ESC expenses.

> If the amount reserved in this paragraph exceeds the amount necessary to fully fund the state reimbursement of educational service centers under section 3317.11 of the Revised Code in fiscal year 2027, the Department may use the excess amount to reimburse educational service centers for actual expenses incurred

### B56. Ohio Attorney General release, May 9, 2025 (property tax abolition petition)

- Type: primary (state agency)
- URL: https://www.ohioattorneygeneral.gov/Media/News-Releases/May-2025/Petition-Title-and-Summary-of-Proposed-Constitutio
- Accessed: 2026-12-26
- Pinpoint: release
- File: b-ag-petition.txt

**Fact:** A petition for an amendment to abolish real property taxes had its title and summary accepted May 9, 2025; we found no source showing signatures filed or a ballot placement.

> accepted the petition title and summary of a proposed constitutional amendment, “Abolishment of Taxes on Real Property,” that seeks to add a Section 14 to Article XII of the Ohio Constitution.

### B57. LSC, A Guidebook for Ohio Legislators (19th ed.)

- Type: primary (legislative agency)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/a-guidebook-for-ohio-legislators-2025.pdf
- Accessed: 2026-12-26
- Pinpoint: chapter 8
- File: b-guidebook-2025.txt

**Fact:** The next governor's budget (FY 2028-2029) is due within four weeks of the General Assembly's organization in January 2027, or by March 15 when a new governor takes office.

> The Governor must present the executive budget proposal to the General Assembly within four weeks after its organization early in January of every odd-numbered year. However, in years in which a new Governor takes office, the main operating budget may be presented as late as March 15.

H.B. 125 (signed Dec. 15, 2026, effective March 16, 2027) amends R.C. 3310.41 and 3310.51-.62 (autism and Jon Peterson scholarships): future change, per the coordinator's note; not quoted. S.B. 19 (effective Sept. 23, 2026) amends R.C. 3317.28, 3310.41 and 3314.03: current law, not quoted. The 136th General Assembly ends Dec. 31, 2026 (the legislature's data service lists that end date; not quoted).



## How each 136th G.A. act changes what a district collects (researcher summary of the sources above)

- H.B. 96 as overridden: limits which levies a district can newly place (no new emergency, substitute, combined or replacement levies; no renew-and-increase; bar on new current expense levies above 100% carry-over).
- H.B. 129: fixed-sum levies now count toward the 20-mill floor (from tax year 2026), so a floor district's reduction factors can cut other current expense millage further.
- H.B. 186: credit on top of the floor limiting floor districts' reappraisal growth to inflation, with retroactive credits and state reimbursement.
- H.B. 335, as now printed in H.B. 479: inside-millage collections limited to inflation in reappraisal and update years.
- H.B. 309: county budget commissions may reduce levies; narrow exception to the 20-mill state aid condition.
- H.B. 455: its changes to R.C. 5705.212 and 5705.213 that we saw only delete a deficit-notes sentence; no collection change found.
- Scholarship amounts for FY 2027: no FY 2027 published maximum found beyond the LSC estimates; the statute ties growth to the statewide average base cost, which H.B. 96 holds (our inference, not quoted).
- Autism and Jon Peterson eligibility rules (R.C. 3310.41, 3310.52) are not quoted here.



## Not found

- Full official text of Ohio Const. art. XII, sec. 2a (and of art. XV, sec. 6 outside the Walgate quotation). LSC and Supreme Court URLs tried returned 404; a county election board handbook returned a "Request Rejected" page. codes.ohio.gov not requested.
- R.C. 5705.02 (ten-mill limitation statute) and R.C. 1.52 text: not opened.
- LSC final analyses or fiscal notes for H.B. 129, 186, 309, 335, 455, 479 and S.B. 450: URL patterns tried returned 404; only act text used.
- Act line items by scholarship program (none exist) and LSC full-dollar scholarship amounts.
- Actual FY 2026 lottery transfer.
- Status of signature gathering on the abolition amendment.
- Statute that ranks districts for facilities funding (R.C. 3318.02/.04): only 3318.011 valuation text and the LSC brief.
- DeRolph-era acts (H.B. 650, 770, 94) and formula acts between 1981 and 2005: not opened; see LSC DeRolph brief (b-derolph-v-state-school-funding-case-10020044.txt), not quoted.



## Conflicts

- LSC local revenue brief (Feb. 2025) treats emergency levies as outside the 20-mill floor; H.B. 129 and current R.C. 319.301 changed this from tax year 2026.
- LSC millage floors brief (Sept. 2025) predates the Senate's Oct. 1, 2025 override.
- LSC counts 418 floor districts (TY 2023, local revenue brief) and 477 (2024, millage floors brief): different years and possibly tests.
- Scholarship totals differ by stage: LSC estimate FY 2026 $1,175.8 million (greenbook) vs $1.17 billion paid (Nov. 2026 brief).
- Community school counts: 355 (FY 2026, LSC brief) vs 360 (Dec. 2026 payment file, CALCULATION).
- NCES state share (36.9%, FY 2024) vs Shanker 33.5% (FY 2023, Census): different years and definitions.

---

# Ohio source packet, part C: court cases

Compiled 2026-12-26 (all sources accessed that day). Covers Ohio Const. art. VI, the Ohio Supreme Court school finance cases, vouchers (including the pending appeal), community schools, desegregation orders and a search for pending suits. No page text is drafted here.

Reporter pages come from the Harvard Caselaw Access Project (HCAP) copies; [*N] in the saved texts marks where page N begins. HCAP text has scanning errors, reproduced here as they stand; do not carry one onto the page. Opinion type: "court opinion" sources are primary.


## 1. Ohio Constitution, article VI


### C1. Ohio Const. art. VI, sections 2 and 3, as quoted in opinions
- Type: court opinion (constitutional text quoted)
- URL: https://www.supremecourt.ohio.gov/rod/docs/pdf/10/2026/2026-Ohio-4047.pdf ; https://static.case.law/ohio-st-3d/111/html/0568-01.html
- Accessed: 2026-12-26
- Pinpoint: 2026-Ohio-4047 ¶ 51; 111 Ohio St.3d 568 ¶ 43
- File: c-columbus-2026-Ohio-4047.txt, c-ohio-st-3d-111-0568-01.txt

**Fact:** Section 2 (bracketed capitals are the court's): funding duty, "thorough and efficient", and the religious control clause.

> The [G]eneral [A]ssembly shall make such provisions, by taxation, or otherwise, as, with the income arising from the school trust fund, will secure a thorough and efficient system of common schools throughout the state; but no religious or other sect, or sects, shall ever have any exclusive right to, or control of, any part of the school funds of this state.

Pinpoint: ¶ 51

**Fact:** Section 3, quoted in full by the Supreme Court: organization of the public school system and city district boards.

> “Provision shall be made by law for the organization, administration and control of the public school system of the state supported by public funds: provided, that each school district embraced wholly or in part within any city shall have the power by referendum vote to determine for itself the number of members and the organization of the district board of education, and provision shall be made by law for the exercise of this power by such school districts.”

Pinpoint: p. 580

Section 1 (school trust fund principal): no opinion read quotes its text. See "Not found".


## 2. Board of Education of Cincinnati v. Walter (1979)


### C2. Board of Edn. of the City School Dist. of Cincinnati v. Walter, 58 Ohio St.2d 368, 390 N.E.2d 813 (Ohio, June 13, 1979)
- Type: court opinion
- URL: https://static.case.law/ohio-st-2d/58/html/0368-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 368-389 (majority, William B. Brown, J.); dissent from p. 389 (Locher, J.)
- File: c-ohio-st-2d-58-0368-01.txt

Vote: 6-1. William B. Brown, J., with Celebrezze, C.J., Herbert, P. Brown, Sweeney and Holmes, JJ.; Locher, J., dissented.

**Fact:** The system then challenged was a guaranteed yield ("equal yield for equal effort") formula.

> This “equal yield for equal effort” formula is calculated for each district by a formula which pegs the level of each district’s state funding to a mathematically “equalized” level of property wealth and a mathematically “equalized” tax rate.

Pinpoint: p. 370

**Fact:** Equal protection: local control was a rational basis for unequal per pupil spending.

> We conclude that local control provides a rational basis supporting the disparity in per pupil expenditures in Ohio’s school districts.

Pinpoint: p. 380

**Fact:** The court treated "thorough and efficient" challenges as reviewable and said legislative discretion has limits.

> This court, therefore, intimated in Miller v. Korns, supra, that the wide discretion granted to the General Assembly is not without limits.

Pinpoint: p. 387

**Fact:** It held the General Assembly had not abused that discretion.

> We find, however, that the General Assembly has not so abused its broad discretion in enacting the present system of financing public education as to render the statutes in question unconstitutional.

Pinpoint: p. 387

**Fact:** Judgment: the equal protection ruling for the districts was reversed; the ruling that Art. VI, sec. 2 was not violated was affirmed.

> The judgment of the Court of Appeals that the Ohio statutory system for financing elementary and secondary [*389] education violates Section 2, Article I of the Ohio Constitution is reversed.

Pinpoint: p. 388-389

> The judgment of the Court of Appeals that the Ohio statutory system for financing elementary and secondary education does not violate Section 2, Article VI of the Ohio Constitution is affirmed.

Pinpoint: p. 389

Funding effect: none ordered; the statutes stayed in force. Holding in brief: the 1979 funding system violated neither equal protection nor the thorough and efficient clause.


## 3. DeRolph v. State and State ex rel. State v. Lewis


### C3. DeRolph v. State (DeRolph I), 78 Ohio St.3d 193, 677 N.E.2d 733 (Ohio, March 24, 1997)
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/78/html/0193-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 212-213 (holding and remedy); footnotes 5, 9, 10
- File: c-ohio-st-3d-78-0193-01.txt, c-ohio-st-3d-93-0309-01.txt

Vote: 4-3. F.E. Sweeney, J., with Douglas, Resnick and Pfeifer, JJ. (each also writing or joining concurrences); Moyer, C.J., Cook and Lundberg Stratton, JJ., dissented.

**Fact:** Vote line.

> Douglas, Resnick and Pfeifer, JJ., concur and concur separately. Moyer, C.J., Cook and Lundberg Stratton, JJ., dissent.

Pinpoint: end of majority opinion (p. 213)

**Fact:** Four features that had to be eliminated.

> Ohio’s public school financing scheme must undergo a complete systematic overhaul. The factors which contribute to the unworkability of the system and which must be eliminated are (1) the operation of the School Foundation Program, (2) the emphasis of Ohio’s school funding system on local property tax, (3) the requirement of school district borrowing through the spending reserve and emergency school assistance loan programs, and (4) the lack of sufficient funding in the General Assembly’s biennium budget for the construction and maintenance of public school buildings.

Pinpoint: p. 212

**Fact:** Holding and the list of unconstitutional provisions.

> We therefore hold that Ohio’s elementary and secondary public school financing system violates Section 2, Article VI of the Ohio Constitution, which mandates a thorough and efficient system of common schools throughout the state. The following specific provisions are unconstitutional: (a) R.C. 133.301, granting borrowing authority to school districts; (b) R.C. 3313.483, 3313.487, 3313.488, 3313.489, and 3313.4810, the emergency school assistance loan provisions; (c) R.C. 3317.01, 3317.02, 3317.022, 3317.023, 3317.024, 3317.04, 3317.05, 3317.051, and 3317.052, the School Foundation Program; (d) R.C. Chapter 3318, the Classroom Facilities Act, to the extent that it is underfunded.

Pinpoint: p. 212

**Fact:** Not ordered: no specific legislation.

> Although we have found the school financing system to be unconstitutional, we do not instruct the General Assembly as to the specifics of the legislation it [*213] should enact.9 However, we admonish the General Assembly that it must create an entirely new school financing system.

Pinpoint: p. 212-213

**Fact:** Stay: 12 months.

> We recognize that a new funding system will require time for adequate study, drafting of the appropriate legislation, and transition from the present scheme of financing to one in conformity with this decision. Therefore, we stay the effect of this decision for twelve months.

Pinpoint: p. 213

**Fact:** Jurisdiction: remanded to the trial court, which was to retain it.

> We remand this cause to the trial court with directions to enter judgment consistent with this opinion. The trial court is to retain jurisdiction until the legislation is enacted and in effect, taking such action as may be necessary to ensure conformity with this opinion.

Pinpoint: p. 213

**Fact:** Not decided: equal protection, fundamental right and other constitutional claims (footnote 5).

> Appellants also contend that education is a fundamental right and that the current funding system violates equal protection. They further argue that the school financing system violates Section 3, Article VIII and Section 4, Article XII. However, since we decide that Ohio’s school financing system violates the Thorough and Efficient Clause of our state Constitution, we decline to address appellants’ other constitutional claims.

Pinpoint: footnote 5 (p. 202 per DeRolph IV ¶ 45)

**Fact:** Not ordered (opinion text): equal educational opportunity for all, redistribution from wealthy districts, or spending ceilings.

> we are not stating that a new financing system must provide equal educational opportunities for all.

Pinpoint: p. 211

> Nor do we advocate a “Robin Hood” approach to school financing reform. We are not suggesting that funds be diverted from wealthy districts and given to the less fortunate. There is no “leveling down” component in our decision today.

Pinpoint: p. 211

**Fact:** The holding as syllabus law, as restated in DeRolph III (the HCAP copy of DeRolph I omits the syllabus).

> On March 24,1997 a majority of this court held, as syllabus law: “Ohio’s elementary and secondary public school financing system violates Section 2, Article VI of the Ohio Constitution, which mandates a thorough and efficient system of common schools throughout the state.

Pinpoint: p. 311

### C4. DeRolph v. State (clarification and reconsideration), 78 Ohio St.3d 419, 678 N.E.2d 886 (Ohio, April 25, 1997)
- Type: court opinion (per curiam)
- URL: https://static.case.law/ohio-st-3d/78/html/0419-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 419-421
- File: c-ohio-st-3d-78-0419-01.txt

Vote: Douglas, Resnick, F.E. Sweeney and Pfeifer, JJ., concurred; Moyer, C.J., and Lundberg Stratton, J., concurred in part and dissented in part; Cook, J., dissented.

**Fact:** Property taxes may be part of the solution but not the primary means.

> May local property taxes be used as any part of a funding solution? The answer is “Yes,” but property taxes can no longer be the primary means of providing the finances for a thorough and efficient system of schools.

Pinpoint: p. 419

**Fact:** Debt incurred before March 24, 1998 under state law remains valid.

> II Do debt obligations for school funding incurred before March 24, 1998, pursuant to state law, remain valid even though repayment provisions extend beyond March 24,1998? The answer is “Yes.”

Pinpoint: p. 420

**Fact:** The Supreme Court declined exclusive jurisdiction and refused to supervise the legislative process.

> Ill Should this court retain exclusive jurisdiction of the case to review all remedial legislation enacted in response to the court’s decision? Our answer is “No.”

Pinpoint: p. 420

> Given the separate powers entrusted to the three coordinate branches of government, both this court and the trial court recognize that it is not the function of the judiciary to supervise or participate in the legislative and executive process.

Pinpoint: p. 420

**Fact:** The trial judge was to rule on the enacted remedy, with direct appeal to the Supreme Court.

> It would then be the trial judge’s responsibility to rule on the constitutionality of the enacted legislation and to render an opinion. Any party could then appeal that decision directly to this court for final determination.

Pinpoint: p. 421

### C5. DeRolph v. State (DeRolph II), 89 Ohio St.3d 1, 728 N.E.2d 993 (Ohio, May 11, 2000)
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/89/html/0001-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 35-38
- File: c-ohio-st-3d-89-0001-01.txt

Vote: 4-3. Resnick, J. (identified as author in DeRolph IV ¶ 14), with Douglas, F.E. Sweeney and Pfeifer, JJ.; Moyer, C.J., Cook and Lundberg Stratton, JJ., dissented. The trial court had held in February 1999 that the state had not met DeRolph I (C9, ¶ 8). Nothing was stayed.

**Fact:** Vote line.

> Douglas, F.E. Sweeney and Pfeifer, JJ., concur. Douglas and F.E. Sweeney, JJ., concur separately. Pfeifer, J., concurs separately. Moyer, C.J., Cook and Lundberg Stratton, JJ., dissent.

Pinpoint: end of majority opinion (p. 38)

**Fact:** Holding: the mandate had not yet been met.

> At the present time, it is apparent to us that, despite the past and present efforts of Governor Taft and our General Assembly, the mandate of the Constitution has not yet been fulfilled. We acknowledge the effort that has been made, [*36] and that a good faith attempt to comply with the constitutional requirements has been mounted, but even more is required.

Pinpoint: p. 35-36

**Fact:** The main weakness identified: reliance on local property taxes.

> The most glaring weakness in the state’s attempts to put in place a thorough and efficient system of education is the failure to specifically address the overreliance on local property taxes. If this problem is not rectified, it will be virtually impossible for the revised school-funding system to be characterized as thorough and efficient.

Pinpoint: p. 36

**Fact:** Seven areas for further attention (not a closed list, and no legislation prescribed).

> The following major areas warrant further attention, study, and development by the General Assembly, but are not by any means the only areas requiring scrutiny: (1) Continued reliance on local property taxes as a primary means to fund Ohio’s schools has not been specifically addressed and may in fact be compounded by H.B. 283’s phase-out of the inventory tax, which may result in even greater reliance on local contributions in the future. The failure to address this problem will make it exceedingly difficult for any system of school funding to comply with the Thorough and Efficient Clause, since the inherent inequities will remain. (2) The basic aid formula has structural deficiencies and may not in fact reflect the amount required per pupil to provide an adequate education. The phase-in aspect of the basic aid amount should be reconsidered. (3) Continuing attention must be given to the mechanism implemented to fund the construction of new school facilities and to repair older, decaying school buildings, until the task is complete. Additionally, requiring local districts to pass levies as a prerequisite for obtaining state funding should be reviewed. (4) The School Solvency Assistance Fund established by H.B. 412 must be reevaluated, so that funds are available and used only in case of extreme emergencies and not for unfunded mandates or day-to-day expenses. (5) The unfunded mandates in H.B. 412 and S.B. 55, which will necessitate either increased reliance on local property taxes or additional borrowing from the School Solvency Assistance Fund, must be addressed and immediately funded. (6) The phenomenon known as phantom revenue has not been eliminated and may increase as a consequence of H.B. 650. (7) Strict, statewide academic guidelines must be developed and rigorously followed throughout all of Ohio’s public school districts.

Pinpoint: p. 37

**Fact:** Disposition: more time, continuing jurisdiction, no special master, matter continued to June 15, 2001.

> we determine that the best course of action at this time is to provide the defendants more time to comply with Section 2, Article VI of the Ohio Constitution.

Pinpoint: p. 36

> We affirm those portions of the trial court decision that are consistent with the foregoing opinion. We decline to appoint a special master to oversee the state’s further efforts to comply with Section 2, Article VI. This court will maintain continuing jurisdiction. The matter is continued to June 15, 2001, at which time this court will establish a briefing schedule.

Pinpoint: p. 38

### C6. DeRolph v. State (DeRolph III), 93 Ohio St.3d 309, 754 N.E.2d 1184 (Ohio, September 6, 2001), later vacated
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/93/html/0309-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 323-325
- File: c-ohio-st-3d-93-0309-01.txt

Vote: 4-3. Moyer, C.J., with Douglas, Pfeifer and Lundberg Stratton, JJ.; Resnick, F.E. Sweeney and Cook, JJ., dissented. VACATED by DeRolph IV (C8).

**Fact:** Vote line.

> Douglas, Pfeifer and Lundberg Stratton, JJ., concur. Douglas and Pfeifer, JJ., separately concur. Pfeifer, J., separately concurs. Lundberg Stratton, J., separately concurs. Resnick, J., separately dissents. Resnick and F.E. Sweeney, JJ., separately dissent. Cook, J., separately dissents.

Pinpoint: end of majority opinion (p. 325)

**Fact:** Holding: the plan needed formula changes to be constitutional.

> Despite the extensive efforts of the defendants to produce a plan that meets the requirements announced by this court, changes to the formula are required to make the new plan constitutional:

Pinpoint: p. 323

**Fact:** Base cost model districts: remove wealth screens and rounding.

> Plaintiffs’ arguments and our review of the record convince us that the formula must be modified to include the top five percent districts and the lower five percent districts, and by considering only those districts that actually meet twenty of twenty-seven performance standards without rounding.

Pinpoint: p. 324

**Fact:** Local share charge-off held at 23 mills through fiscal year 2007, with retroactive application (the retroactive date is garbled as "20Ú1" in the HCAP scan just before this quote; C7 gives it as July 1, 2001).

> and to the subsequent years designated in R.C. 3317.012. Moreover, in determining future biennial budgets through fiscal year 2007, the rate of millage charged off as the local share of base cost funding under divisions (A)(1) and (2) of R.C. 3317.022 may not be changed from twenty-three mills, irrespective of the language of R.C. 3317.012(D)(4) suggesting such a methodology.

Pinpoint: p. 324

**Fact:** The "echo effect" adjustment may not lower the base cost.

> choosing the lower of FY96 expenditures or FY99 actual expenditures is unsupported by the evidence and should not be used to lower the base cost amount figure.

Pinpoint: p. 324

**Fact:** Parity aid fully funded by July 1, 2003 (all changes listed).

> To summarize, we observe that the state has chosen to retain a foundation program of funding primary and secondary public education. We find that, having so elected, it must, in order to meet the requirements of DeRolph I and DeRolph II, formulate the base cost of providing an adequate education by using [*325] all school districts meeting twenty of twenty-seven performance standards as set forth by the General Assembly in R.C. 3317.012(B)(1)(a) through (aa), without adjustments to exclude districts based on wealth screens, without rounding adjustments to include additional lower-spending districts, and without use of the “echo effect” adjustment, beginning effective July 1, 2001. In addition, the parity aid program established by the General Assembly must be fully funded no later than July 1, 2003.

Pinpoint: p. 324-325

**Fact:** Conditional result: with the changes, the plan would pass.

> With full implementation of these modifications to the funding plan adopted by the General Assembly the plan will meet the test for constitutionality created in DeRolph I and DeRolph II. While the changes will have a fiscal impact, they will not require structural changes to the school foundation program set forth in R.C. Chapter 3317.

Pinpoint: p. 325

**Fact:** Ordered implementation; jurisdiction ended. Facilities: urged review only, not ordered.

> We urge the General Assembly to review and consider alternative means of funding school buildings and related facilities.

Pinpoint: p. 325

> The state is hereby ordered to implement the changes described above. Because we have no reason to doubt defendants’ good faith, we have concluded that there is no reason to retain jurisdiction of the matter before us. If the order receives less than full compliance, interested parties have remedies available to them.

Pinpoint: p. 325

### C7. DeRolph v. State (reconsideration granted; settlement conference ordered), 93 Ohio St.3d 628, 758 N.E.2d 1113 (Ohio, November 16, 2001)
- Type: court order
- URL: https://static.case.law/ohio-st-3d/93/html/0628-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 628-632
- File: c-ohio-st-3d-93-0628-01.txt

Vote: 4-3. Moyer, C.J., with Douglas, Pfeifer and Lundberg Stratton, JJ.; Resnick, F.E. Sweeney and Cook, JJ., dissented.

**Fact:** Vote line.

> Douglas, Pfeifer and Lundberg Stratton, JJ., concur. Douglas, J., concurs separately. Resnick, J., dissents. F.E. Sweeney, J., dissents. Cook, J., dissents.

Pinpoint: end of order

**Fact:** What the state asked: reconsider the wealth-screen holding and retroactivity.

> The state further asks us to reconsider our order in DeRolph III that any funding increases implemented in compliance with that decision be made retroactive to July 1,2001.

Pinpoint: p. 628

**Fact:** Reconsideration granted and a settlement conference ordered before ruling.

> We have granted the motion to reconsider our decision in DeRolph III. However, before ruling on the merits of the arguments presented in the motion for reconsideration, we refer this matter to a settlement conference to be presided over by a master commissioner pursuant to S.CtPrac.R. XIV^XA).

Pinpoint: p. 628

**Fact:** The case was stayed during the conferences.

> The cause is stayed pending completion of the settlement conferences.

Pinpoint: p. 632

### C8. DeRolph v. State (DeRolph IV), 97 Ohio St.3d 434, 2002-Ohio-6750, 780 N.E.2d 529 (Ohio, December 11, 2002); mandate at 97 Ohio St.3d 1477
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/97/html/0434-01.html
- Accessed: 2026-12-26
- Pinpoint: ¶¶ 1, 4-5, 11; separate opinions ¶¶ 16, 25, 28, 37, 41
- File: c-ohio-st-3d-97-0434-01.txt, c-ohio-st-3d-99-0097-01.txt

Vote: 4-3 in judgment. Pfeifer, J., with Resnick and F.E. Sweeney, JJ. (Resnick also concurring separately); Douglas, J., concurred in judgment only; Lundberg Stratton, J., concurred in part and dissented in part; Moyer, C.J., and Cook, J., dissented. Lewis calls the lead opinion a plurality (¶ 32). No stay was ordered.

**Fact:** Vote lines.

> Resnick and F.E. Sweeney, JJ., concur. Resnick, J., concurs separately. Douglas, J., concurs in judgment only. Lundberg Stratton, J., concurs in part and dissents in part. Moyer, C.J., dissents. Cook, J., dissents.

Pinpoint: after ¶ 11

**Fact:** Mediation failed and the court ruled on reconsideration.

> Settlement efforts were unavailing, and we now rule on the merits of the case on reconsideration.

Pinpoint: ¶ 1

**Fact:** Holding: DeRolph III vacated; DeRolph I and II are law of the case; the system is unconstitutional.

> Despite the many good aspects of DeRolph III, we now vacate it. Accordingly, DeRolph I and II are the law of the case, and the current school-funding system is unconstitutional.

Pinpoint: ¶ 4

**Fact:** The only directive: enact a thorough and efficient scheme. No deadline, stay, formula term or dollar amount is stated.

> Today we reiterate that that is what is needed, not further nibbling at the edges. Accordingly, we direct the General Assembly to enact a school-funding scheme that is thorough and efficient, as explained in DeRolph I, DeRolph II, and the accompanying concurrences.

Pinpoint: ¶ 5

**Fact:** The court acknowledged fiscal limits but held the mandate applies regardless.

> We realize that the General Assembly cannot spend money it does not have. Nevertheless, we reiterate that the constitutional mandate must be met.

Pinpoint: ¶ 11

**Fact:** Douglas, whose vote made the fourth, joined the result only and would have kept DeRolph III except on wealth screens.

> I would, as he suggests, reaffirm our decision in DeRolph III with the exception of the wealth-screening issue. There are not, however, four votes for that approach. Accordingly, I concur only in the judgment of the majority.

Pinpoint: ¶ 25

**Fact:** The dissent recorded that the court kept no jurisdiction and remanded to no court.

> It neither retains jurisdiction in this court nor remands the cause to the trial court.

Pinpoint: ¶ 41

**Fact:** The mandate, as quoted in Lewis.

> “IT IS ORDERED by the court that, consistent with the opinion rendered herein, 2002-0hio-6750 [97 Ohio St.3d 434, 780 N.E.2d 529], the decision entered in this case on September 6, 2001, be, and hereby is, vacated and that this court’s decisions in DeRolph v. State (1997), 78 Ohio St.3d 193, 677 N.E.2d 733, and DeRolph v. State (2000), 89 Ohio St.3d 1, 728 N.E.2d 993, are the law of the case and that the current school-funding system is unconstitutional.”

Pinpoint: ¶ 12

### C9. State ex rel. State v. Lewis, 99 Ohio St.3d 97, 2003-Ohio-2476 (Ohio, May 16, 2003)
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/99/html/0097-01.html
- Accessed: 2026-12-26
- Pinpoint: ¶¶ 13-14, 20, 22, 28, 30-35
- File: c-ohio-st-3d-99-0097-01.txt

Vote: writ granted 5-2. Lundberg Stratton, J., with Pfeifer, J.; Moyer, C.J., Cook and O'Connor, JJ., concurred in judgment only; Resnick and F.E. Sweeney, JJ., dissented.

**Fact:** Vote lines.

> Pfeifer, J., concurs. Moyer, C.J., Cook and O’Connor, JJ., concur in judgment only. Resnick and F.E. Sweeney, JJ., dissent.

Pinpoint: end of opinion

**Fact:** What prompted it: the plaintiffs asked the trial court in March 2003 for a compliance conference.

> On March 4, 2003, the DeRolph plaintiffs moved the trial court to schedule and conduct a conference to address the defendants’ compliance with the orders of the common pleas court and this court.

Pinpoint: ¶ 13

**Fact:** Holding: further jurisdiction would violate the DeRolph IV mandate.

> For the following reasons, we grant a peremptory writ of prohibition. We hold that the exercise of further jurisdiction in this litigation would violate our DeRolph IV mandate.

Pinpoint: ¶ 20

**Fact:** The trial court's 1999 remedial order (reports and compliance proposals) did not survive.

> Therefore, the trial court’s 1999 remedial order did not survive our decision in DeRolph II and provides no support for any exercise of jurisdiction by the trial court over the DeRolph plaintiffs’ motion for a compliance conference.

Pinpoint: ¶ 24

**Fact:** No remand in DeRolph IV.

> We did not remand the cause for further proceedings.

Pinpoint: ¶ 28

**Fact:** Advance judicial approval of remedies barred.

> The DeRolph plaintiffs’ request is nothing more than an ill-disguised attempt to require judicial approval for proposed remedies even before those remedies are enacted, i.e., requesting advisory rulings on the constitutionality of legislation that has not yet been passed.

Pinpoint: ¶ 30

**Fact:** No court keeps jurisdiction; the duty lies with the General Assembly.

> Therefore, our DeRolph IV mandate forbids Judge Lewis and the common pleas court to exercise further jurisdiction in this matter. We never held in DeRolph II or IV that Judge Lewis’s 1999 remedial order or, for that matter, the DeRolph plaintiffs’ mandatory-injunction claim would be revived when we relinquished our jurisdiction. The duty now lies with the General Assembly to remedy an educational system that has been found by the majority in DeRolph IV to still be unconstitutional.

Pinpoint: ¶ 33

**Fact:** Litigation ended.

> we now grant a peremptory writ and end any further litigation in DeRolph v. State.

Pinpoint: ¶ 34

> Therefore, we grant the peremptory writ of prohibition and order Judge Lewis to dismiss the motion now pending before his court.

Pinpoint: ¶ 35

### C10. DeRolph v. Ohio, No. 03-245, certiorari denied, 540 U.S. 966 (U.S., October 20, 2003)
- Type: court order
- URL: https://static.case.law/us/540/html/0966-08.html ; https://static.case.law/us/540/CasesMetadata.json (date)
- Accessed: 2026-12-26
- Pinpoint: 540 U.S. 966
- File: c-us-540-0966-08.txt

The order names the court below only as "Sup. Ct. Ohio"; it does not say which Ohio judgment was brought up. The date is from HCAP metadata.

**Fact:** Certiorari denied; petitioners were DeRolph et al.

> No. 03-245. DeRolph et al. v. Ohio. Sup. Ct. Ohio. Cer-tiorari denied.

Pinpoint: p. 966

**DeRolph IV and Lewis in one place (summary of C8 and C9, not new facts).** DeRolph IV ordered: DeRolph III vacated; DeRolph I and II are the law of the case; the system is unconstitutional; the General Assembly is directed to enact a thorough and efficient scheme. It did not order a deadline, a stay, a formula, an amount, a report, a special master, a remand or retained jurisdiction. Lewis barred the trial court from any further jurisdiction over DeRolph, including a compliance conference and advance review of proposed remedies. Lewis did not hold that a new lawsuit is barred; Resnick's DeRolph IV concurrence (¶ 16) expected further litigation under another name.

Funding effect: DeRolph changed the statutes through the legislature's responses, not through a court-written formula. The opinions themselves record the post-1997 enactments (DeRolph II) and H.B. 94 (2001). Claims that a later plan (for example the Fair School Funding Plan) "satisfies" or "responds to" DeRolph need a separate source.


## 4. Vouchers


### C11. Simmons-Harris v. Goff, 86 Ohio St.3d 1 (Ohio, May 27, 1999)
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/86/html/0001-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 10-17; fn. 2
- File: c-ohio-st-3d-86-0001-01.txt, c-columbus-2026-Ohio-4047.txt

Vote: Pfeifer, J., with Moyer, C.J.; Douglas, Resnick and F.E. Sweeney, JJ., concurred in judgment only; Baird and W. Young, JJ. (sitting by assignment), concurred in part and dissented in part (they rejected the one-subject holding).

**Fact:** Vote lines.

> Moyer, C.J., concurs. Douglas, Resnick and F.E. Sweeney, JJ., concur in judgment only. Baird and W. Young, JJ., concur in part and dissent in part.

Pinpoint: end of majority opinion

**Fact:** Religious control clause not violated.

> Accordingly, we conclude that the School Voucher Program does not result in a sectarian school having an “exclusive right to, or control of, any part of the school funds of this state.” The School Voucher Program does not violate this clause of Section 2, Article VI of the Ohio Constitution.

Pinpoint: p. 11

**Fact:** Thorough and efficient: not violated at the funding level then, with the "uncommon schools" remark.

> It can be argued that implicit within this obligation is a prohibition against the establishment of a system of uncommon (or nonpublic) schools financed by the state.

Pinpoint: p. 11

> We fail to see how the School Voucher Program, at the current funding level, undermines the state’s obligation to public education.2 The School Voucher Program does not violate this clause of Section 2, Article VI of the Ohio Constitution.

Pinpoint: p. 11

**Fact:** Footnote 2: a larger program could be challenged again. (Quoted here from the 2026 opinion, which reproduces it.)

> “It is possible that a greatly expanded School Voucher Program or similar program could damage public education. Such a program could be subject to a renewed constitutional challenge.”

Pinpoint: 2026-Ohio-4047 ¶ 11, quoting Goff fn. 2

**Fact:** One-subject rule violated because the program was created in the appropriations act.

> Given the factors discussed above, we conclude that creation of a substantive program in a general appropriations bill violates the one-subject rule. Accordingly, the School Voucher Program must be stricken from Am.Sub.H.B. No. 117.

Pinpoint: p. 17

**Fact:** Stay through June 30, 1999.

> In order to avoid disrupting a nearly completed school year, our holding is stayed through the end of the current fiscal year, June 30,1999.

Pinpoint: p. 17

**Fact:** Re-enacted as separate legislation (as recounted by the Tenth District).

> After the Cleveland Pilot Program was invalidated under the one-subject rule, the General Assembly promptly reenacted it as stand-alone legislation. 1999 Am.Sub.H.B. No. 282 (effective June 29, 1999).

Pinpoint: ¶ 12

### C12. Zelman v. Simmons-Harris, 536 U.S. 639 (U.S., June 27, 2002)
- Type: court opinion
- URL: https://static.case.law/us/536/html/0639-01.html
- Accessed: 2026-12-26
- Pinpoint: syllabus lineup p. 641; pp. 649-663
- File: c-us-536-0639-01.txt

Vote: 5-4. Rehnquist, C.J., joined by O'Connor, Scalia, Kennedy and Thomas, JJ. Federal Establishment Clause only.

**Fact:** Lineup.

> Rehnquist, C. J., delivered the opinion of the Court, in which O’CON-NOR, Scaua, Kennedy, and Thomas, JJ., joined.

Pinpoint: p. 641

**Fact:** Holding.

> The program is therefore a program of true private choice. In keeping with an unbroken line of [*663] decisions rejecting challenges to similar programs, we hold that the program does not offend the Establishment Clause.

Pinpoint: p. 662-663

### C13. Columbus City School Dist. v. State, 2026-Ohio-4047 (Ohio App., 10th Dist., October 15, 2026), Nos. 25AP-603, 25AP-604, 25AP-605 (Franklin C.P. No. 22CV-67)
- Type: court opinion (slip), official copy
- URL: https://www.supremecourt.ohio.gov/rod/docs/pdf/10/2026/2026-Ohio-4047.pdf
- Accessed: 2026-12-26
- Pinpoint: ¶¶ 1-3, 19, 26-31, 37-40, 49, 66-68, 90-91, 101-123
- File: c-columbus-2026-Ohio-4047.txt

Panel: Leland, J.; Boggs, P.J., and Dingus, J., concurred. No dissent and no separate concurrence. Saved PDF: dl/c-2026-Ohio-4047.pdf.

#### Parties and claims


**Fact:** Plaintiffs: six school districts, the coalition and individual students.

> “Plaintiffs”), Columbus City School District, Cleveland Heights-University Heights City School District, Richmond Heights Local School District, Lima City School District, Barberton City School District, Dayton City School District, Ohio Coalition for Equity and Adequacy of School Funding, 1 and individual students, M.M., F.D., S.H., C.H.

Pinpoint: ¶ 2

**Fact:** Defendants and two groups of intervening parents.

> Defendant-appellants/cross-appellees include the State of Ohio, Superintendent of Public Instruction, the Ohio Department of Education, and the State of Ohio Board of Education (“State Defendants”);

Pinpoint: ¶ 2

**Fact:** Five counts. Count 1: "uncommon schools".

> In Count 1, Plaintiffs alleged that EdChoice violates Ohio Const. art. VI, § 2 by creating one or more systems of “uncommon schools.”

Pinpoint: ¶ 27

**Fact:** Count 2: underfunding of public schools.

> In Count 2, Plaintiffs alleged that EdChoice violates Ohio Const. art. VI, § 2 by undermining the state’s constitutional obligation to “secure a thorough and efficient system of common schools.”

Pinpoint: ¶ 28

**Fact:** Count 3: segregation.

> In Count 3, Plaintiffs alleged that EdChoice violates Ohio Const. art. VI, § 2 because it promotes segregation by contributing to a significant increase in minority students attending public schools while encouraging the departure of white students to private schools.

Pinpoint: ¶ 29

**Fact:** Count 4: religious control clause.

> In Count 4, Plaintiffs alleged that EdChoice violates Ohio Const. art. VI, § 2 by using public funds to support religious and other sectarian private schools.

Pinpoint: ¶ 30

**Fact:** Count 5: equal protection (students).

> Finally, Count 5 asserted claims on behalf of the individual-student plaintiffs, M.M., F.D., C.H., and S.H. They alleged that EdChoice violates their right to equal protection, under Ohio Const. art. VI, § 2, because they

Pinpoint: ¶ 31

(¶ 31 says "equal protection, under Ohio Const. art. VI, § 2"; ¶ 22 gives art. I, § 2. See Conflicts.)


#### Trial court ruling (June 24, 2025), as reported by the appeals court


**Fact:** The trial court decision itself was not opened (county records site is behind a terms-of-use gate).

> On June 24, 2025, the trial court issued its decision on the parties’ cross- motions for summary judgment, granting the motions in part and denying them in part.

Pinpoint: ¶ 37

> summary judgment in favor of Plaintiffs on Counts 1, 2, and 4, which alleged violations of Ohio Const. art. VI, § 2, but denied summary judgment to Plaintiffs and granted it as to the Defendants on Count 5, which alleged a violation of the Equal Protection Clause of Ohio Const. art. I, § 2. The trial court further denied both the Plaintiffs’ and the Defendants’ motions for summary judgment as to Count 3. The trial court declared EdChoice unconstitutional based on its rulings on Counts 1, 2, and 4, enjoined its continued implementation, and stayed the injunction pending appeal to this court.

Pinpoint: ¶ 37

#### Holdings on appeal


**Fact:** Thorough and efficient measured by state funding; no factual dispute requiring trial.

> Since the Ohio Constitution only addresses the state’s obligation to secure a thorough and efficient system of common schools—and there is nothing in the constitution requiring local taxpayers to share this burden—this court finds that the parties’ competing funding measures do not create a factual issue requiring a remand for trial.

Pinpoint: ¶ 49

**Fact:** Count 1, "single system": EdChoice secures a separate system of non-public schools.

> Ohio Const. art. VI, § 2 only permits the General Assembly to secure a single system of thorough and efficient common schools.

Pinpoint: ¶ 66

> Given these facts, as applied to the meaning of the word “secure” as it was used in the 1850s, we conclude that EdChoice, as presently structured, secures a separate system of non-public schools contrary to the mandates of Ohio Const. art. VI, § 2.

Pinpoint: ¶ 67

**Fact:** Why EdChoice schools are not "common": admissions, geography, oversight.

> there are three ways in which they are uncommon: (1) EdChoice schools, not parents, choose which students to admit, (2) EdChoice schools are geographically isolated in the urban counties of the state, and (3) EdChoice schools are not subject to any meaningful state oversight.

Pinpoint: ¶ 68

**Fact:** Count 1 affirmed. The ground is the "common schools" (uniformity) requirement.

> We conclude that EdChoice, in its current form, secures a separate system of non-public schools that does not satisfy the common school requirement. Since the plain language of the Ohio Constitution does not permit the General Assembly to secure a separate, state-financed system of non-public, uncommon schools, we affirm the trial court’s granting of summary judgment in favor of Plaintiffs as to Count 1.

Pinpoint: ¶ 90

**Fact:** Count 2, "thorough and efficient": three effects on public schools' finances.

> this court concludes EdChoice undermines the fiscal integrity of Ohio’s public schools in three mutually reinforcing ways. First, taxpayer funds are diverted to private schools rather than to the public-school system. Second, EdChoice increases the per-pupil cost of educating students who remain in public schools. Third, by encouraging the departure of students from public schools, EdChoice gives voters less reason to approve local school levies.

Pinpoint: ¶ 91

**Fact:** Count 2 conclusion.

> EdChoice, as presently structured and funded, crosses that constitutional threshold by using state tax dollars to draw students and resources away from the public schools in order to sustain a separate system of participating non-public schools, leaving the public schools to bear obligations and financial hardships that private schools do not share.

Pinpoint: ¶ 119

> operates to deprive students of the thorough and efficient system of common schools mandated by Ohio Const. art. VI, § 2.

Pinpoint: ¶ 119

**Fact:** Congress distinguished: community schools are public schools.

> In Congress, the Supreme Court of Ohio held that charter schools do not create a separate system of common schools in violation of Ohio Const. art. VI, § 2 because they are, by definition, public schools.

Pinpoint: footnote 9 to ¶ 67

**Fact:** Religious control clause (Count 4) and equal protection (Count 5) NOT decided. No claim was rejected on appeal.

> Having determined that EdChoice violates Ohio Const. art. VI, § 2 and is therefore unconstitutional, and having enjoined the law on that basis, we decline to address the parties’ remaining assignments of error. Any discussion or determination of those assignments of error is not necessary and would merely be advisory in nature.

Pinpoint: ¶ 120

> we do not reach the remaining assignments of error, including the Student Plaintiffs’ cross-appealed assignment of error.

Pinpoint: ¶ 123

#### What it says about the Fair School Funding Plan


**Fact:** Plan "never fully funded".

> The General Assembly never fully funded the Fair School Funding Plan.

Pinpoint: ¶ 101

**Fact:** The paragraph's percentages (they do NOT match the acts; see C14).

> In fiscal years 2021 and 2022, public schools received funding at 16.67 percent and 33.33 percent, respectively, of the amounts the Fair School Funding Plan called for. (June 7, 2024 Exs. to Pls.’ Mot. for Summ. Jgmt. with Incorporated Memo. in Support; Am.Sub.H.B. No. 110.) In fiscal years 2023 and 2024, public schools received 50 percent and 66 percent, respectively.

Pinpoint: ¶ 101

**Fact:** "Abandoned", in the court's words.

> While this phase-in occurred through 2024, by 2025 that phase-in had, by all meaningful measures, been abandoned, ostensibly on the grounds that the state did not have the dollars to fully fund it.

Pinpoint: ¶ 101

**Fact:** The record, in the court's reading, showed the plan could have been funded without EdChoice.

> According to fiscal data in the record, including evidence from ODEW, had EdChoice not been funded in fiscal years 2023 and 2024, the Fair School Funding Plan could have been fully funded at approximately 100 percent.

Pinpoint: ¶ 106

> Specifically, in fiscal year 2023, EdChoice schools received $353,676,267 in taxpayer dollars from the state, while public schools received $6.5 billion—approximately $300 million less than the $6.8 billion that they would have received had the Fair School Funding Plan been fully funded.

Pinpoint: ¶ 106

> Similarly, in fiscal year 2024, EdChoice schools received $677,612,432 in state taxpayer funding, while public schools received $7.1 billion, but should have received $7.8 billion if fully funded, which is a difference of approximately the same amount used to fund EdChoice.

Pinpoint: ¶ 106

#### Limits, relief, stay


**Fact:** Not holding that all vouchers are unconstitutional.

> we do not suggest that school vouchers in all forms violate the Ohio Constitution.

Pinpoint: ¶ 122

> Rather, our holding is limited to EdChoice and EdChoice Expansion as presently structured, funded, and challenged in this case.

Pinpoint: ¶ 122

**Fact:** Relief and stay: judgment affirmed (declaration and injunction); enforcement stayed pending a further appeal.

> Based upon the foregoing, the judgment of the Franklin County Court of Common Pleas is affirmed. This court will stay enforcement of the judgment pending a further anticipated appeal.

Pinpoint: ¶ 123

**Fact:** Panel.

> BOGGS, P.J., and DINGUS, J., concur.

Pinpoint: end of opinion

#### Errors and loose points in the slip opinion (do not repeat on the page)


**Fact:** ¶ 94 says the Supreme Court gave up jurisdiction over DeRolph "in 2006" and cites DeRolph IV as 2002-Ohio-6760. DeRolph IV is 2002-Ohio-6750 (C8) and Lewis ended jurisdiction in 2003 (C9).

> Ultimately, in 2006, the Supreme Court relinquished jurisdiction over the DeRolph line of cases,

Pinpoint: ¶ 94

**Fact:** ¶ 95 says the plan was enacted in 2020. The phase-in percentages are first set in H.B. 110 (134th G.A., the 2021 budget), C14.

> The General Assembly enacted the plan in 2020.

Pinpoint: ¶ 95

### C14. Phase-in percentages in the acts: H.B. 110 (134th G.A.), H.B. 33 (135th), H.B. 96 (136th); LSC greenbook table
- Type: public act; agency document
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_134/legislation/hb110/ ; https://search-prod.lis.state.oh.us/api/v2/general_assembly_135/legislation/hb33/06_EN/pdf/ ; https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- Pinpoint: uncodified phase-in sections (H.B. 33 sec. 265.280; H.B. 96 sec. 265.220)
- File: b-act-hb110.txt, c-act-hb33-full.txt, act-hb96-enrolled.txt, b-hb96-edu-greenbook-as-enacted.txt

CALCULATION (comparison): acts give FY 2022 16.67, FY 2023 33.33, FY 2024 50, FY 2025 66.67, FY 2026 83.33, FY 2027 100 percent (general). Tenth District ¶ 101 assigns 16.67 and 33.33 to FY 2021 and 2022 and 50 and 66 to FY 2023 and 2024, one year early.

**Fact:** H.B. 110: fiscal years 2022 and 2023.

> the general phase-in percentage for fiscal year 2022 shall be 16.67 per cent and the general phase-in percentage for fiscal year 2023 shall be 33.33 per cent.

Pinpoint: H.B. 110 uncodified section

**Fact:** H.B. 110 set disadvantaged pupil impact aid separately (0 and 14 percent).

> the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2022 shall be 0 per cent and the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2023 shall be 14 per cent.

Pinpoint: H.B. 110 sec. 265.220

**Fact:** H.B. 33: fiscal years 2024 and 2025.

> the General Assembly has determined that the general phase-in percentage for fiscal year 2024 shall be 50 per cent and the general phase-in percentage for fiscal year 2025 shall be 66.67 per cent.

Pinpoint: sec. 265.280

**Fact:** H.B. 96: fiscal years 2026 and 2027.

> the General Assembly has determined that the general phase-in percentage for fiscal year 2026 shall be 83.33 per cent and the general phase-in percentage for fiscal year 2027 shall be 100 per cent.

Pinpoint: sec. 265.220

**Fact:** LSC table (as enacted H.B. 96): 16.67% 33.33% 50% 66.67% 83.33% 100% for FY 2022 to FY 2027.

> FY 2022* FY 2023 FY 2024 FY 2025 FY 2026 FY 2027 16.67% 33.33% 50% 66.67% 83.33% 100%

Pinpoint: Table 1

### C15. Appeal: Columbus City School Dist. v. State, Supreme Court of Ohio No. 2026-1631; State Appellants' Memorandum in Support of Jurisdiction (filed November 30, 2026) and Attorney General release
- Type: party filing (court-stamped copy posted by the Ohio Attorney General); agency release
- URL: https://www.ohioattorneygeneral.gov/Files/Briefing-Room/News-Releases/EdChoice-Jurisdictional-Memorandum.aspx ; https://www.ohioattorneygeneral.gov/Media/News-Releases/November-2026/AG-Wilson-Appeals-Ruling-Striking-Down-EdChoice-Sc
- Accessed: 2026-12-26
- Pinpoint: filing stamp p. 1; pp. 5-6, 13-15
- File: c-edchoice-jur-memo.txt, c-ag-appeal-release.txt

The memorandum is one side's argument, not a holding. The notice of appeal itself was not opened. Saved PDF: dl/c-edchoice-jur-memo.pdf.

**Fact:** Filing stamp and case number.

> Supreme Court of Ohio Clerk of Court - Filed November 30, 2026 - Case No. 2026-1631

Pinpoint: p. 1

**Fact:** Release of the same date.

> Attorney General Andy Wilson today appealed a lower court ruling declaring Ohio’s EdChoice Scholarship Program unconstitutional, asking the Supreme Court of Ohio to review a decision with significant implications for students, families and schools across the state.

Pinpoint: release, November 30, 2026

**Fact:** Proposition of law 1 (standing).

> A party lacks standing to seek an injunction prohibiting the operation of a government program when the party’s alleged injury is shared by the general public, the alleged injury is not fairly traceable to the program’s operation, and shutting down the program would not redress the alleged injury.

Pinpoint: Proposition 1

**Fact:** Proposition of law 2 (merits).

> When the General Assembly enacts and funds a scholarship program for families to use to attend non-public schools, it does not violate Ohio’s constitutional mandate in Article VI, Section 2 to “secure a thorough and efficient system of common schools,” whether by allegedly establishing another system of schools or by allegedly limiting funding to the public schools.

Pinpoint: Proposition 2

**Fact:** The state describes the trial court counts the same way as the appeals court.

> The State appealed the denial of its motion to dismiss and the granting of sum- mary judgment on Counts One, Two, and Four. The student Plaintiffs cross-appealed the granting of summary judgment on Count Five.

Pinpoint: p. 6

### C16. Supreme Court of Ohio case announcements after the appeal: December 16, 2026, 2026-Ohio-4995
- Type: court entry
- URL: https://www.supremecourt.ohio.gov/rod/docs/pdf/0/2026/2026-Ohio-4995.pdf
- Accessed: 2026-12-26
- Pinpoint: Case No. 2026-1631
- File: c-case-announcements-2026-12-16.txt

Checked: the Supreme Court case announcements dated October through December 24, 2026 that the Reporter's search returned (105 PDFs). This is the only one that names case 2026-1631. No ruling on jurisdiction or stay appears in them.

**Fact:** Only pro hac vice motions had been ruled on.

> 2026-1631. Columbus City School Dist. v. State. Franklin App. Nos. 25AP-603 through 25AP-605, 2026-Ohio-4047. On motions for permission to appear pro hac vice of Michael Bindas, Keith Neely, David Hodges, Thomas M. Fisher, and Bryan G. Cleveland. Motions granted.

Pinpoint: December 16, 2026

### C17. Supreme Court of Ohio Rules of Practice, Rule 7.03 (response deadline)
- Type: court rule
- URL: https://www.supremecourt.ohio.gov/docs/LegalResources/Rules/practice/rulesofpractice.pdf
- Accessed: 2026-12-26
- Pinpoint: S.Ct.Prac.R. 7.03(A)(1), (3)
- File: c-sct-rules.txt

CALCULATION: 30 days after November 30, 2026 is December 30, 2026. A second timely memorandum in support (a cross-appeal or intervenors' appeal) would move the date; none was seen.

**Fact:** 30 days to respond.

> an appellee may file a memorandum in response to a memorandum in support of jurisdiction within thirty days after an appellant’s memorandum in support of jurisdiction is filed.

Pinpoint: Rule 7.03(A)(1)

**Owner check by hand (docket is script-driven).** Open https://www.supremecourt.ohio.gov/Clerk/ecms/ and search case number 2026-1631. Check: (1) the notice of appeal and its date; (2) any cross-appeal by the plaintiffs or appeals by the intervening parents; (3) the plaintiffs' memorandum in response (due December 30, 2026 by the calculation above); (4) any stay motion or entry; (5) whether jurisdiction was accepted or declined (and on which propositions). As of December 26, 2026 nothing read shows a decision on jurisdiction.


## 5. Community schools and later funding cases


### C18. State ex rel. Ohio Congress of Parents & Teachers v. State Bd. of Edn., 111 Ohio St.3d 568, 2006-Ohio-5512 (Ohio, October 25, 2006)
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/111/html/0568-01.html
- Accessed: 2026-12-26
- Pinpoint: ¶¶ 1, 33-39, 57-60, 73-74
- File: c-ohio-st-3d-111-0568-01.txt

Vote: 4-3. Lanzinger, J., with Moyer, C.J., Lundberg Stratton and O'Connor, JJ.; Resnick and Pfeifer, JJ., dissented; O'Donnell, J., dissented and would have dismissed the appeal.

**Fact:** Vote lines.

> Moyer, C.J., Lundberg Stratton and O’Connor, JJ., concur. Resnick and Pfeifer, JJ., dissent. O’Donnell, J., dissents and would dismiss the appeal as having been improvidently accepted.

Pinpoint: end of majority opinion

**Fact:** Holding on the thorough and efficient clause.

> we hold that the General Assembly has not transgressed the limits of its legislative power so as to render R.C. Chapter 3314 unconstitutional under the Thorough and Efficient Clause.

Pinpoint: ¶ 33

**Fact:** State funding may follow the student out of the district.

> Nothing in the Constitution, however, prohibits the General Assembly from reducing funding because a school district’s enrollment decreases. If a child moves out of the district altogether, the state is permitted to reduce its funding to that child’s district because state money follows the child.

Pinpoint: ¶ 36

**Fact:** How the deduction then worked (former formula).

> For each student, the state then deducts the formula amount, adjusted by the cost-of-doing-business factor, from the funding for the school district that the student would have attended.

Pinpoint: ¶ 56

**Fact:** No diversion of local tax money.

> from a constitutional perspective, we conclude that appellants have not proved a violation of the prohibition in Section 5, Article XII against the application of local taxes, because local tax dollars are not diverted to the state-funded community schools.

Pinpoint: ¶ 60

**Fact:** Disposition: constitutional on its face and as applied (R.C. Chapter 3314); statutory claims against particular schools remain.

> we hold as a matter of law that R.C. Chapter 3314, relating to the establishment of community schools as part of the state’s educational system, is constitutional both on its face and as applied.

Pinpoint: ¶ 74

> while recognizing that the challengers retain their ability to litigate alleged statutory violations against particular schools,

Pinpoint: ¶ 1

Funding effect: the deduction method stayed in place. The deduction method described here is historical; current community school funding must come from the acts.


### C19. Toledo City School Dist. Bd. of Edn. v. State Bd. of Edn., 146 Ohio St.3d 356, 2016-Ohio-2806 (Ohio, 2016)
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/146/html/0356-01.html
- Accessed: 2026-12-26
- Pinpoint: ¶¶ 1-2, 4-8, 11-13
- File: c-ohio-st-3d-146-0356-01.txt

CONFIRMED as a funding case. Vote: Kennedy, J., with O'Connor, C.J., and O'Donnell and French, JJ.; Pfeifer, J., concurred in judgment only; O'Neill, J., dissented, joined by Lanzinger, J. The decision day was not checked. Community Improvement Capacity does not appear as a subject; see Conflicts.

**Fact:** Vote lines.

> O’Connor, C.J., and O’Donnell and French, JJ., concur. Pfeifer, J., concurs in judgment only, with an opinion. O’Neill, J., dissents, with an opinion joined by Lanzinger, J.

Pinpoint: end of majority opinion

**Fact:** Holding: the Retroactivity Clause does not protect school boards, so school funding may be adjusted retrospectively.

> we conclude that the Retroactivity Clause, Article II, Section 28 of the Ohio Constitution, does not protect political subdivisions like appellees Toledo City School District Board of Education, Dayton City School District Board of Education, and Cleveland Metropolitan School District Board of Education (“the boards”) that are created by the state to carry out the state’s governmental functions. Therefore, we hold that the General Assembly has constitutional authority to adjust local school funding retrospectively.

Pinpoint: ¶ 2

**Fact:** Fiscal year 2005: the department recalculated using community school enrollment reports.

> During fiscal year 2005, the department noticed that the number of community-school students reported in some districts’ October counts was greater than the number reported in the CSADMs. Believing the CSADMs to be more accurate, the department recalculated those school districts’ school-foundation funding for that fiscal year.

Pinpoint: ¶ 7

**Fact:** Amounts alleged by the boards to have been withheld (fiscal years 2005-2007).

> The boards allege that the department reduced funding during these years by the following amounts: Toledo, $3,576,948; Dayton, $2,548,120; and Cleveland, $1,857,311.

Pinpoint: ¶ 8

**Fact:** The 2009 budget act had barred the claims.

> in the 2009 biennial budget bill, the General Assembly immunized the department from liability for any legal claim for reimbursement brought by a school district for the reduction of school-foundation funding for fiscal years 2005, 2006, or 2007

Pinpoint: ¶ 11

### C20. Cincinnati City School Dist. Bd. of Edn. v. State Bd. of Edn., 122 Ohio St.3d 557, 2009-Ohio-3628 (Ohio, July 30, 2009): DROP
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/122/html/0557-01.html
- Accessed: 2026-12-26
- Pinpoint: ¶¶ 1-3
- File: c-ohio-st-3d-122-0557-01.txt, c-ohio-st-3d-146-0356-01.txt

**Fact:** Decided only whether a school board could recover attorney fees; no funding holding.

> we hold that a school district board of education is subsumed within the meaning of “organization” in R.C. 2335.39(A)(2)(d).

Pinpoint: ¶ 2

**Fact:** The underlying funding dispute (First District, 2008) settled before the Supreme Court reached it.

> The action, however, was dismissed before briefing because the parties reached a settlement.

Pinpoint: ¶ 10

## 6. Property tax and school finance cases

No Ohio case on the 10-mill limit, tax reduction factors, the 20-mill floor or tangible personal property tax reimbursement cuts was found that changed school funding. DROPPED. The "Toledo/Dayton suits" located are C19, which concern community school enrollment recalculation, not tangible personal property reimbursement. DeRolph I and II discuss H.B. 920 reduction factors and "phantom revenue" as part of the record (DeRolph I pp. 200-201) but ordered no change to them specifically.


### C21. DeRolph I on tax reduction factors (background, not a separate case)
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/78/html/0193-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 200-201
- File: c-ohio-st-3d-78-0193-01.txt

**Fact:** The court described reduction factors as holding a district's voted-levy dollars flat after reappraisal.

> The result is that a school district will receive the same number of dollars from voted tax levies after reappraisal as it did before reappraisal, even though real property valuation in the district has increased through real estate inflation.

Pinpoint: p. 201

## 7. Federal desegregation orders that moved state money


### C22. Reed v. Rhodes, Cleveland: 455 F. Supp. 546 (N.D. Ohio, Feb. 6, 1978); 607 F.2d 714 (6th Cir. 1979); 500 F. Supp. 404 (N.D. Ohio, Sept. 23, 1980); aff'd 662 F.2d 1219 (6th Cir. Oct. 21, 1981)
- Type: court opinions
- URL: https://static.case.law/f-supp/500/html/0404-01.html ; https://static.case.law/f2d/662/html/1219-01.html
- Accessed: 2026-12-26
- Pinpoint: 500 F. Supp. at 425-426; 662 F.2d at 1220-1226
- File: c-f-supp-500-0404-01.txt, c-f2d-662-1219-01.txt

Timeline: liability orders 1976-1978; 1979 remand on the state defendants' intent; 1980 findings and cost-sharing order; 1981 affirmance.

**Fact:** State defendants jointly liable.

> undergird this Court’s conclusion that the State defendants are jointly liable for the creation and maintenance of illegally segregated public schools in the City of Cleveland.

Pinpoint: p. 425

**Fact:** State money: the State Board and Superintendent must share the cost of desegregation and reimburse the State's share already spent by the district.

> At the very least, therefore, the State defendants must, except where statutes, legislation, or normal practice provide for a greater reimbursement, share jointly and severally in the cost of implementation of [*426] desegregation on a continuing basis, and must reimburse the local defendants for the State’s share of desegregation-related expenses incurred so far. Future costs shall be shared by the State defendants as they are incurred, and not on a reimbursement basis, in order that the local defendants not be further unduly burdened with the total cost of implementation.

Pinpoint: p. 425-426

**Fact:** Affirmed in 1981.

> The judgment of the District Court is affirmed.

Pinpoint: p. 1228

### C23. Reed v. Rhodes, 179 F.3d 453 (6th Cir. 1999): consent decree, state takeover
- Type: court opinion
- URL: https://static.case.law/f3d/179/html/0453-01.html
- Accessed: 2026-12-26
- Pinpoint: pp. 459-468
- File: c-f3d-179-0453-01.txt

Timeline: 1994 consent decree with state financial support through 2000; 1995 order that the state run the district; unitary status proceedings, reviewed 1999.

**Fact:** The 1994 consent decree established state financial support until 2000.

> establishes state financial support for the desegregation-related and remedial-order related components of Vision 21 until the year 2000

Pinpoint: p. 460

**Fact:** March 3, 1995 order: state took over administration of the district.

> on March 3, 1995, the district court ordered the Ohio State Board of Education and its Superintendent of Instruction to assume complete administration and operational control of the District

Pinpoint: p. 468

**Fact:** No dollar total is given here. Columbus and Dayton: see "Not found".

> These appeals present several issues for this Court.

Pinpoint: p. 456

### C24. Columbus Bd. of Edn. v. Penick, 443 U.S. 449 (1979): State Board named as defendant; no state-money order read
- Type: court opinion
- URL: https://static.case.law/us/443/html/0449-01.html
- Accessed: 2026-12-26
- Pinpoint: facts section
- File: c-us-443-0449-01.txt

**Fact:** State Board of Education was a defendant.

> Fourteen named students in the Columbus school system brought this case on June 21, 1973, against the Columbus Board of Education, the State Board of Education, and the appropriate local and state officials.

Pinpoint: p. 452

### C25. Dayton Bd. of Edn. v. Brinkman, 443 U.S. 526 (1979): State Board named as defendant; no state-money order read
- Type: court opinion
- URL: https://static.case.law/us/443/html/0526-01.html
- Accessed: 2026-12-26
- Pinpoint: facts section
- File: c-us-443-0526-01.txt

**Fact:** State Board of Education was a defendant.

> alleging that the Dayton Board of Education, the State Board of Education, and the appropriate local and state officials2 were operating a racially segregated school system

Pinpoint: p. 530

## 8. Pending or recent suits, 2022 to 2026


### C26. Doe v. State of Ohio, No. 2:91-cv-00464 (S.D. Ohio): special education
- Type: secondary (Civil Rights Litigation Clearinghouse)
- URL: https://clearinghouse.net/case/18497/
- Accessed: 2026-12-26
- Pinpoint: case summary
- File: c-clearinghouse-doe.txt

SECONDARY. The federal docket and orders were not opened. The class settlement concerns the state special education support system; no source read says it moves state funding. Owner or main session: confirm on PACER before using.

**Fact:** Settlement approved March 2, 2020; extended January 29, 2025 through March 2, 2027.

> the court granted final approval of the settlement on March 2, 2020. 2020 WL 996561. On January 29, 2025, the court granted the parties' joint request to extend the settlement agreement through March 2, 2027.

Pinpoint: case summary

### C27. Search record for pending suits (not a source)

Searched December 26, 2026:

1. Supreme Court of Ohio Reporter of Decisions search (https://www.supremecourt.ohio.gov/rod/docs/), all Ohio courts, decisions 2022-2026. Queries that returned results: "Columbus City School District", "EdChoice", "school funding", "school foundation", "thorough and efficient", "foundation funding", "special education", "community school", "community schools", "school levy", "tangible personal property", "school district income tax", "tax reduction factor", adequacy AND "school funding". Result lists show up to 200 rows; only page 1 was read, and results were screened by caption and summary, not opened.
2. Queries that returned zero and are NOT reliable evidence of absence (the search gave zero even for very common phrase pairs, so it may fail silently): "property tax" AND "school district"; "20-mill floor"; "twenty-mill floor"; "20 mill" AND school; "tax reduction factors" AND school; "special education" AND funding AND "school district"; "community school" AND funding AND deduct; "school funding" AND constitutional; "state share percentage"; "school foundation funds"; "tangible personal property" AND reimbursement AND school (2005-2026).
3. General web search (two to four word-variations each): lawsuits over H.B. 96 / H.B. 335 school levies; school funding, special education, community school and adequacy complaints in state or federal court 2022-2026; property tax, 20-mill floor and funding formula complaints 2026; tangible personal property reimbursement litigation; Doe v. State of Ohio.

Not searched: PACER, CourtListener dockets, any county common pleas docket. So a suit filed but not yet decided could be missed.

Found: (a) Columbus City School Dist. v. State (C13-C17), pending; (b) Doe v. State of Ohio (C26); (c) school cases in the results that do not test the funding system: State ex rel. Yost v. Columbus City Schools Bd. of Edn., 2026-Ohio-1878 (nonpublic pupil transportation; standing), State ex rel. Attorney General v. Hamm, 2026-Ohio-2304 (community school audit recovery), Olentangy Preparatory Academy v. Howland Twp. Local School Dist., 2024-Ohio-783 (unused facility), Westerville City Schools Bd. of Edn. v. Harris, 2025-Ohio-4559 (a taxpayer's tax remission). These four were seen only as search summaries, not opened. No adequacy, equity or property tax suit attacking the school funding system was found.

## Key-case candidates (suggestions; the owner chooses)

| Candidate | Year | Why |
|---|---|---|
| Cincinnati v. Walter | 1979 | The earlier answer: system upheld; restates the "starved for funds" passage later used in DeRolph. Strong. |
| DeRolph I | 1997 | The central holding; four named defects; 12-month stay. Essential. |
| DeRolph II | 2000 | Could sit on the timeline rather than a pop-up. |
| DeRolph IV (with Lewis in the detail) | 2002 (Lewis 2003) | Where the law stands and what was not ordered. Essential. |
| Simmons-Harris v. Goff | 1999 | The line the 2026 voucher ruling turns on. |
| Zelman | 2002 | Federal question only; no change to Ohio funding law. Timeline is probably enough. |
| Congress of Parents | 2006 | Upholds funding of community schools by deduction. Strong. |
| Toledo v. State Board | 2016 | Retroactive funding adjustments allowed. Optional. |
| Columbus v. State | 2026 | Pending; EdChoice held unconstitutional at the appeals level, stayed. Essential, labelled as on appeal. |
| Reed v. Rhodes | 1980 (cost order) | The one federal order confirmed to move state money. Optional. |

Shared years: **2002 (Zelman and DeRolph IV)**. Also 1999 (Goff and the DeRolph trial court judgment on remand) and 2003 (Lewis and the certiorari denial). 1997 has two DeRolph decisions and 2001 has two (III and the reconsideration order). Every key case also needs a timeline entry in its year.

## Not found

- Ohio Const. art. VI, section 1 text quoted in an opinion. Tried: all saved opinions, the Reporter search for "preserved inviolate, and undiminished" and "educational and religious purposes" (1992-2026), one web search. codes.ohio.gov is blocked.
- The trial court's June 24, 2025 decision in 22CV-67 (county site gated). The state's memorandum says it is Exhibit C to its filing; the posted copy has only the 21-page memorandum.
- The notice of appeal itself, any response, cross-appeal or stay filing in 2026-1631 (docket script-driven).
- A state-money order for Columbus or Dayton desegregation. Only the Supreme Court's 1979 merits opinions were searched; later Sixth Circuit and district court remedy orders (for example the Columbus state board liability proceedings after 583 F.2d 787) were not opened.
- The date the Cleveland federal case closed completely.
- An Ohio property tax or tangible personal property reimbursement case that changed school funding.
- A news page of the Supreme Court (courtnewsohio.gov search returned 403; not pursued).

## Conflicts

- **Phase-in years:** 2026-Ohio-4047 ¶ 101 is one fiscal year early against H.B. 110, H.B. 33, H.B. 96 and the LSC table (C14). Use the acts.
- **Disadvantaged pupil impact aid, FY 2023:** H.B. 110 as saved sets 14 percent; the LSC table note says it "matches the phase-in percentage for all other components beginning in FY 2023" (33.33). A later act probably amended it; not checked.
- **DeRolph dates in 2026-Ohio-4047 ¶ 94:** says jurisdiction was relinquished "in 2006" and cites 2002-Ohio-6760; the Supreme Court opinions show 2002-2003 and 2002-Ohio-6750.
- **"Enacted in 2020" (¶ 95)** against H.B. 110 of 2021.
- **Count 5 basis:** ¶ 31 cites art. VI, § 2 for equal protection; ¶¶ 22 and 37 cite art. I, § 2.
- **The brief:** (1) it describes Toledo 2016 as covering Community Improvement Capacity; that subject does not appear in the opinion's holding. (2) The "Toledo/Dayton suits" are not tangible personal property reimbursement suits. (3) The November 30 filing confirmed is the memorandum in support of jurisdiction.

---

# Ohio source packet, part D: additions by the main session

These control over parts A to C where they differ.

### D1. H.B. 434 (136th G.A.), Section 265.215 as amended: disadvantaged pupil count
- Type: uncodified law (enacted; effective November 25, 2025; current text). Controls over A25, which quotes H.B. 96
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb434/05_EN/html/
- Accessed: 2026-12-26
- File: act-hb434-enrolled.txt

**Fact:** The FY 2026-27 count: FY 2025 count x 0.75 or 0.65, plus directly certified count x 0.25 or 0.35. H.B. 434 adds the cap at enrolled ADM.
> (The qualifying public school's average daily membership of economically disadvantaged students X 0.75 for fiscal year 2026 or 0.65 for fiscal year 2027) + (The qualifying public school's directly certified ADM for the fiscal year X 0.25 for fiscal year 2026 or 0.35 for fiscal year 2027) The amount calculated under this division shall not exceed the qualifying public school's enrolled ADM for that fiscal year.
Pinpoint: Section 265.215(C)

**Fact:** Newly opened community school means one not open in FY 2025.
> "Newly opened community school" means a community school that was not open in fiscal year 2025.
Pinpoint: Section 265.215(A)(3)

### D2. S.B. 19 (136th G.A.), R.C. 3317.25
- Type: statute (enacted; effective September 23, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb19/07_EN/html/
- Accessed: 2026-12-26
- File: act-sb19-enrolled.txt

**Fact:** S.B. 19 adds two mathematics uses to the list of permitted DPIA uses. H.B. 455 (effective October 9, 2026) amended the same section for another purpose and prints it without them; neither act mentions the other here. Page: say the list has 17 uses in H.B. 455's text and that S.B. 19 adds two.
> (r) Professional development on evidence-based strategies for effective mathematics instruction; (s) Implementation of high-quality core curriculum in math identified by the department of education and workforce under section 3301.0734 of the Revised Code.
Pinpoint: R.C. 3317.25(B)(1)(r), (s)

### D3. H.B. 45 (134th G.A.), Section 605.01: DPIA phase-in for FY 2023
- Type: uncodified law (enacted; signed January 6, 2023; effective April 7, 2023)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_134/legislation/hb45/07_EN/html/
- Accessed: 2026-12-26
- File: b-act-hb45.txt

**Fact:** Raised the FY 2023 phase-in percentage for DPIA from 14 to 33.33 percent (the marked text shows "14" struck). Corrects the FY 2023 figure in H.B. 110 (B51, C14).
> for fiscal year 2022 shall be 0 per cent and the phase-in percentage for disadvantaged pupil impact aid for fiscal year 2023 shall be 14 33.33 per cent.
Pinpoint: Section 605.01, amending H.B. 110 Section 265.220

### D4. H.B. 186 (136th G.A.), R.C. 319.303 and Sections 4 and 5: how the inflation credit works
- Type: statute and uncodified law (enacted; effective March 20, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb186/07_EN/html/
- Accessed: 2026-12-26
- File: act-hb186-enrolled.txt

**Fact:** Which districts: residential property in a district adjusted to the floor, or below 20 mills, in a reappraisal or update year. (A)(2) says the same for business property.
> (i) The district is subject to an adjustment under division (E) of section 319.301 of the Revised Code with respect to property classified as to use as residential/agricultural property pursuant to section 5713.041 of the Revised Code; (ii) The aggregate rate of the district's taxes for current expenses on such property equals less than twenty mills, in the case of a school district, or less than two mills, in the case of a joint vocational school district, excluding the rate of any tax not subject to division (E) of section 319.301 of the Revised Code.
Pinpoint: R.C. 319.303(A)(1)(c)

**Fact:** The growth allowance: prior-year taxes above the 10-mill limit times the greater of zero or the three-year change in the GDP deflator.
> (c) The product obtained by multiplying the amount computed with respect to the qualifying nonbusiness property or qualifying business property of a school district or joint vocational school district under division (A)(5)(b) of this section, as applicable, by the greater of zero per cent or the percentage change in the gross domestic product deflator computed over the three preceding tax years, as determined under division (E) of this section.
Pinpoint: R.C. 319.303(A)(5)(c)

**Fact:** The credit factor.
> "Credit factor" means one minus the quotient obtained by dividing the applicable indexed property tax revenue by the applicable floor tax revenue.
Pinpoint: R.C. 319.303(A)(7)

**Fact:** The credit applies in the reappraisal or update year and the two after it.
> (1) If, for a tax year in which a county undergoes a reappraisal or triennial update, a school district is described in division (A)(1)(c) of this section and its floor tax revenue for qualifying nonbusiness property exceeds its indexed property tax revenue for such property, qualifying nonbusiness property located in that district shall qualify for a reduction under this division for that tax year and for the following two tax years
Pinpoint: R.C. 319.303(B)(1)

**Fact:** It reduces only levies whose rate the floor adjusts.
> A reduction applied under this section shall reduce only the taxes charged and payable of taxes whose effective tax rate is adjusted by operation of division (E) of section 319.301 of the Revised Code, in proportion to the extent to which each effective tax rate is so adjusted.
Pinpoint: R.C. 319.303(D)

**Fact:** Counties reappraised or updated in 2023: credit for tax year 2025 (real property).
> property that was located in a county that underwent a reappraisal or triennial update in tax year 2023 and for which a credit factor is certified under division (B)(3) of this section is eligible for a reduction in taxes for tax year 2025, in the case of property on the real property tax list, or tax year 2026, in the case of property on the manufactured home tax list.
Pinpoint: Section 4(C)

**Fact:** Counties reappraised or updated in 2024: credit for tax years 2025 and 2026.
> property that was located in a county that underwent a reappraisal or triennial update in tax year 2024 and for which a credit factor is certified under division (B)(3) of this section is eligible for a reduction in taxes for tax years 2025 and 2026, in the case of property on the real property tax list, or tax years 2026 and 2027, in the case of property on the manufactured home tax list.
Pinpoint: Section 4(D)

**Fact:** The state pays a district the drop from tax year 2024 taxes on that property, if any, by August 15, 2026 and August 15, 2027.
> (D) If the difference calculated under division (B) or (C) of this section for a school district or joint vocational school district is greater than zero, the Tax Commissioner shall certify that amount to the Director of Education and Workforce for payment to that district. In the case of amounts calculated under division (B) of this section, the Director of Budget and Management shall transfer the amount certified from the Expanded Sales Tax Holiday Fund (Fund 5AX1) to the School Revenue Temporary Offset Fund (Fund 7108), which is hereby created in the state treasury, and the Director of Education and Workforce shall provide for payment of the amounts to eligible districts on or before August 15, 2026. An amount necessary to make the payments is hereby appropriated in fiscal year 2027 from Fund 7108. In the case of amounts calculated under division (C) of this section, the Director shall provide for payment of the amounts to eligible districts on or before August 15, 2027.
Pinpoint: Section 5(D)

**Fact:** No sales tax holiday in 2026.
> no sales tax holiday shall be held in 2026
Pinpoint: Section 5(E)

### D5. H.B. 309 (136th G.A.), R.C. 5705.32 and 5705.60
- Type: statute (enacted; effective March 20, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb309/05_EN/html/
- Accessed: 2026-12-26
- File: act-hb309-enrolled.txt

**Fact:** Unnecessary collections, defined.
> "Unnecessary collections" mean collections from a tax beyond the reasonably anticipated financial needs of the taxing authority for the specific purposes of the tax after accounting for current fund balances, projected expenditures, and other available funding sources.
Pinpoint: R.C. 5705.32(A)(1)

**Fact:** Excessive collections, defined.
> "Excessive collections" mean collections from a tax in an amount or at a rate that exceeds what is required to provide services at a level that is consistent with statutory obligations.
Pinpoint: R.C. 5705.32(A)(2)

**Fact:** The county budget commission may lower a levy to a level it finds reasonable and prudent.
> the county budget commission may adjust the estimated amounts required from the general property tax for each fund, as shown by the tax budgets or other information required to be provided under section 5705.281 of the Revised Code, so as to bring the tax levies required therefor within levels the commission finds reasonable and prudent to avoid unnecessary or excessive collections.
Pinpoint: R.C. 5705.32(C)

**Fact:** A public hearing comes first.
> Before reducing the amount or rate of any tax pursuant to this division, the commission shall provide the taxing authority of the levying taxing unit and the levying taxing unit an opportunity to present, at a public hearing, information either considers relevant to the questions of if and to what extent the levy should be reduced.
Pinpoint: R.C. 5705.32(C)

**Fact:** Limit 1: not below the prior year's collections, unless reserves offset it.
> No levy shall be reduced below the level that would cause it to collect less than what the levy collected in the preceding year, unless funds are available from reserve balance accounts, nonexpendable trust funds, or carryover amounts to offset a reduction below that level, and the budget commission shall consider reserve balance accounts, nonexpendable trust funds, and carryover amounts for that purpose;
Pinpoint: R.C. 5705.32(C)(1)

**Fact:** Limit 2: not below 20 mills for current operating expenses.
> No levy may be reduced under division (B) of this section to a level that would cause a school district subject to division (A) of section 3317.01 of the Revised Code to levy less than twenty mills for current operating expenses as required by that division.
Pinpoint: R.C. 5705.32(C)(2)

**Fact:** Fixed-sum levies: the tax commissioner certifies a rate each year so the levy raises its stated amount.
> Each year, the tax commissioner shall determine by what amount, if any, the rate of a qualifying fixed sum levy must be changed for the levy to produce the levy's specified amount of money for the current tax year. The tax commissioner shall certify the amount determined for each fixed-sum levy to the appropriate county auditor by the first day of September.
Pinpoint: R.C. 5705.60(B)

### D6. H.B. 96 (136th G.A.), R.C. 5705.29(E): declaring inside millage and floor revenue
- Type: statute (enacted; not among the vetoed items)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb96/07_EN/html/
- Accessed: 2026-12-26
- File: act-hb96-enrolled.txt

**Fact:** A district expecting more revenue from inside millage or from the floor must declare whether it will collect or forgo the increase.
> (E) If the taxing unit estimates that it will collect more revenue in the succeeding fiscal year than in the current fiscal year from any tax levied within the ten-mill limitation or due to the operation of division (E) of section 319.301 of the Revised Code, a declaration of the taxing unit's intent to collect the additional revenue or to forgo all or a portion of the additional revenue.
Pinpoint: R.C. 5705.29(E)

### D7. H.B. 479 (136th G.A.), R.C. 3318.36(C): local share under the expedited building program
- Type: statute (enacted; effective September 23, 2026)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb479/07_EN/html/
- Accessed: 2026-12-26
- File: act-hb479-enrolled.txt

**Fact:** The district's share now rests on its percentile ranking.
> The commission shall determine the school district's portion of such basic project cost, which shall be based on the required percentage of the basic project costs, determined based on the school district's percentile ranking
Pinpoint: R.C. 3318.36(C)

**Fact:** The program lets a district build with local money before its turn for state aid.
> the board may proceed with the new construction or major repairs of a part of the district's classroom facilities needs, as determined under sections 3318.01 to 3318.20 of the Revised Code, through the expenditure of local resources prior to the school district's eligibility for state assistance under those sections
Pinpoint: R.C. 3318.36(B)(1)

### D8. H.B. 455 (136th G.A.), R.C. 3310.03: Traditional EdChoice conditions
- Type: statute (enacted; effective October 9, 2026; current text)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb455/06_EN/html/
- Accessed: 2026-12-26
- File: act-hb455-enrolled.txt

**Fact:** Residents of the Cleveland district are outside EdChoice, because the pilot project program operates there.
> if the student's resident district is not a school district in which the pilot project scholarship program is operating under sections 3313.974 to 3313.979 of the Revised Code
Pinpoint: R.C. 3310.03

**Fact:** Condition A, part 1: the assigned building ranked in the lowest 20 percent in two of the three latest rankings.
> (a) The building was ranked in the lowest twenty per cent of all buildings operated by city, local, and exempted village school districts according to performance index score, as determined by the department of education and workforce, for at least two of the three most recent consecutive rankings issued prior to the first day of July of the school year for which a scholarship is sought.
Pinpoint: R.C. 3310.03(A)(1)(a)

**Fact:** Condition A, part 2: the district averaged 20 percent or more Title I formula students over three years.
> (b) The building is operated by a school district in which, for the three consecutive school years prior to the school year for which a scholarship is sought, an average of twenty per cent or more of the students entitled to attend school in the district, under section 3313.64 or 3313.65 of the Revised Code, were qualified to be included in the formula to distribute funds under Title I of the "Elementary and Secondary Education Act of 1965," 20 U.S.C. 6301 et seq.
Pinpoint: R.C. 3310.03(A)(1)(b)

**Fact:** Condition C: the resident district is subject to R.C. 3302.10.
> (C) A student is eligible for a scholarship if the student's resident district is subject to section 3302.10 of the Revised Code and the student either:
Pinpoint: R.C. 3310.03(C)

### D9. H.B. 33 (135th G.A.), R.C. 3310.032 and 3310.13: EdChoice Expansion and tuition
- Type: statute (enacted 2023; the PDF text runs struck and new words together, so quotes are kept to clean passages)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_135/legislation/hb33/06_EN/pdf/
- Accessed: 2026-12-26
- File: c-act-hb33-full.txt

**Fact:** Expansion is for students not eligible under 3310.03, entering grades K to 12.
> the student is not eligible for an educational choice scholarship under section 3310.03 of the Revised Code
Pinpoint: R.C. 3310.032(A)

**Fact:** Any grade from kindergarten to twelve.
> the student is entering any of grades kindergarten through twelve in the school year for which a scholarship is sought.
Pinpoint: R.C. 3310.032(A)

**Fact:** Limited to the number the appropriation can fund.
> The number of scholarships awarded under this section shall not exceed the number that can be funded for that school year as authorized by the general assembly.
Pinpoint: R.C. 3310.032(B)

**Fact:** No tuition above the scholarship for families at or below 200 percent of the federal poverty guidelines.
> No chartered nonpublic school shall charge any student whose family income is at or below two hundred per cent of the federal poverty guidelines, as defined in section 5101.46 of the Revised Code, a tuition fee that is greater than the total amount paid for that student under section 3317.022 of the Revised Code.
Pinpoint: R.C. 3310.13(A)

**Fact:** Other families may be charged the difference.
> A chartered nonpublic school may charge any other student who is paid a scholarship under that section up to the difference between the amount of the scholarship and the regular tuition charge of the school.
Pinpoint: R.C. 3310.13(B)

### D10. LSC Final Analysis, H.B. 96: vetoes and overrides on school property tax
- Type: primary (legislative staff analysis; support, not authority)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-bill-analysis-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- File: b-hb96-bill-analysis-as-enacted.txt

**Fact:** In force after override: no new emergency, substitute or combined income and property levies.
> The act prohibits school districts from levying any new emergency levy, substitute levy, or combined school district income tax and current expense property tax levy.
Pinpoint: pp. 484-485

**Fact:** In force after override: renewal only at the current effective rate or lower.
> Under the act, a school district will only be allowed to renew a levy at its current effective rate or at a lesser rate.
Pinpoint: p. 484

**Fact:** In force after override: no new current expense levy when the carry-over exceeds 100 percent of prior-year spending.
> The act prohibits a school district from submitting any new current expense levy, excluding a renewal levy, to voters if it has a general fund carry-over balance of more than 100% of its general fund expenditures for the preceding fiscal year.
Pinpoint: p. 484

**Fact:** Override applies to elections on or after January 1, 2026.
> The General Assembly overrode the Governor’s veto of two additional limitations on school district property taxes, both of which will apply to elections held on or after January 1, 2026.
Pinpoint: p. 484

**Fact:** Vetoed: adding fixed-sum levies to the floor (H.B. 129 later enacted this).
> The Governor vetoed a provision that would have modified the calculation of the 20-mill floor that guarantees school districts a certain level of property tax revenue. Specifically, the act would have added all current fixed-sum levies to the calculation of the floor.
Pinpoint: p. 485

**Fact:** Vetoed: property tax cuts for districts with a carry-over above 40 percent.
> The act would have reduced the current expense property taxes levied by a school district that has a carry-over balance of more than 40% of its general fund expenditures made in the preceding fiscal year
Pinpoint: p. 483

### D11. LSC Members Brief, Property Tax Millage Floors: growth at and above the floor
- Type: primary (legislative staff brief, September 2025; before H.B. 129 and H.B. 186)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/property-tax-millage-floors-for-school-districts.pdf
- Accessed: 2026-12-26
- File: b-property-tax-millage-floors-for-school-districts.txt

**Fact:** Above the floor: no growth on outside mills from reappraisal.
> A district that is above the 20-mill floor (and that does not fall to the 20-mill floor because of reappraisal or update) gets no growth from reappraisal or update of its existing property stock on its outside current expense mills.
Pinpoint: p. 5

**Fact:** At the floor: full growth.
> A district at the 20-mill floor gets full growth from reappraisal or update on its 20 mills of outside current expense levies.
Pinpoint: p. 5

**Fact:** LSC's example, 20 percent value growth: revenue up 20 percent at the floor, 4 percent above it.
> The district that is already on the 20-mill floor receives the full growth from that value increase, with a corresponding 20% increase in tax revenue. The district that is not on the 20-mill floor receives growth only on its 5 mills of inside millage (which cannot be reduced by the tax reduction factor), resulting in only a 4% increase in tax revenue.
Pinpoint: p. 5

**Fact:** Which levies the legislature had left out of the floor, and when.
> The General Assembly has specifically excluded several levies from the 20-mill floor over the years, including: emergency levies (1985), growth levies (1990), substitute levies (2008), and combined income and property tax levies (2011).
Pinpoint: p. 5, n. 10

**Fact:** The 20-mill condition for state aid is a different test.
> For this purpose only, current expense levies include not only regular current expense levies, but also school district income taxes, converted to a millage rate, and overlapping joint vocational school (JVS) current expense levies and the equivalent property tax millage of current expense school district income tax levies. So this calculation of 20 mills to qualify for state aid is not the same as the 20-mill floor calculation discussed above.
Pinpoint: p. 6

### D12. LSC Members Brief, DeRolph v. State School Funding Case (August 12, 2024): legislative responses
- Type: primary (legislative staff brief)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/derolph-v-state-school-funding-case-10020044.pdf
- Accessed: 2026-12-26
- File: b-derolph-v-state-school-funding-case-10020044.txt

**Fact:** Filed in 1991.
> A coalition of school districts filed suit against the state in the Perry County Court of Common Pleas in 1991.
Pinpoint: p. 1

**Fact:** Trial court 1994, court of appeals 1995.
> In 1994, the common pleas court held that the state’s system violated several provisions of the Ohio Constitution and ordered the Superintendent of Public Instruction and the State Board of Education to prepare legislative proposals that would eliminate wealth-based disparities among school districts.
Pinpoint: p. 1

**Fact:** S.B. 102 (1997): building program and commission.
> Substantially amended the Classroom Facilities Assistance Program, created the Ohio School Facilities Commission, and authorized a bond issuance of $300 million to begin a statewide school building initiative
Pinpoint: p. 2

**Fact:** H.B. 650 and H.B. 770 (1998): base cost and phase-in.
> The new system enacted by H.B. 650 and H.B. 770 outlined a rational basis for determining the base cost of educating each student and phased in a substantial increase of the per pupil base-cost formula amount.
Pinpoint: p. 3

**Fact:** May 1998: voters rejected a one-cent sales tax.
> To partially pay the cost of increased state spending in future years and to provide some property tax relief, the General Assembly also enacted H.B. 697, which submitted to the voters an additional one-cent sales and use tax. In May of 1998, the voters rejected that provision and a related bond issue by wide margins.
Pinpoint: p. 3

**Fact:** After DeRolph II: H.B. 94 (2001), parity aid and six special education weights.
> the General Assembly made changes to the school funding system, including removing temporary caps on school district state aid increases; revising the methodology for determining the per pupil base cost, which increased the per pupil amounts; and phasing in both a new parity aid subsidy and a new system of six special education funding weights, instead of three weights as under prior law.
Pinpoint: p. 4

### D13. DEW District Profile Report narratives (November 25, 2026): what the millage columns mean
- Type: primary (state agency)
- URL: https://education.ohio.gov/getattachment/Topics/Finance-and-Funding/School-Payment-Reports/District-Profile-Reports/CUPP-Narratives-11-25-2026.pdf.aspx?lang=en-US
- Accessed: 2026-12-26
- File: d-profile-narratives.txt

**Fact:** Current operating millage includes inside, voted and emergency millage.
> Current Operating Millage Excluding JVS Mills shows the total authorized millage for current operating expenses of the district. This includes all the voted millage rates, all the inside millage rates and any emergency rates.
Pinpoint: line 32

**Fact:** Class 1 effective millage: after H.B. 920 reduction, residential and agricultural.
> Effective Class 1 Millage Excluding JVS Mills is the total authorized millage adjusted by the HB920 adjustment factor for application to residential and agricultural real values.
Pinpoint: line 33

**Fact:** Class 2: all other real property.
> Effective Class 2 Millage Excluding JVS Mills is the total authorized millage adjusted by the HB920 adjustment factor for application to all non-residential and non-agricultural real values.
Pinpoint: line 34

### D15. H.B. 434: lottery profits fund total, Department of Education and Workforce
- Type: uncodified law (enacted)
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/hb434/05_EN/html/
- Accessed: 2026-12-26
- File: act-hb434-enrolled.txt

**Fact:** Fund 7017 total, FY 2026 and FY 2027. CALCULATION: FY 2027 $1,626,829,884 less estimated transfers $1,471,729,884 (B5) = $155,100,000. Set-asides $140,194,583 + $196,609,796 = $336,804,379.
> State Lottery Fund Group Total | $1,665,238,202 | $1,626,829,884
Pinpoint: Section 265.10

**Fact:** Quality school support item, FY 2027 (H.B. 413 would raise it).
> Quality Community and Independent STEM Schools Support | $115,000,000 | $125,000,000
Pinpoint: Section 265.10

### D16. LSC, School Choice Program Funding: scholarship students and community school formula
- Type: primary (legislative staff brief)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/school-choice-program-funding.pdf
- Accessed: 2026-12-26
- File: b-school-choice-program-funding.txt

**Fact:** Expansion students FY 2026.
> In FY 2026, the state spent $532.9 million to fund EdChoice Expansion scholarships for nearly 104,200 FTE students.
Pinpoint: p. 8

**Fact:** Traditional EdChoice FY 2026.
> In FY 2026, the state paid a total of $284.7 million in traditional EdChoice scholarships for about 41,800 FTE students.
Pinpoint: p. 9

**Fact:** Other traditional EdChoice eligibility.
> A traditional EdChoice scholarship is also available to a student who received but no longer qualifies for an Autism or JPSN scholarship, has a sibling who receives a traditional EdChoice scholarship, or who is in foster or kinship care or other placement.
Pinpoint: p. 9

**Fact:** Cleveland FY 2026.
> In FY 2026, Cleveland scholarships totaled $55.1 million for about 8,000 FTE students.
Pinpoint: p. 9

**Fact:** Autism FY 2026.
> In FY 2026, nearly 6,200 FTE students received scholarships totaling $186.7 million.
Pinpoint: p. 10

**Fact:** Jon Peterson FY 2026.
> In FY 2026, about 8,500 FTE students received JPSN scholarships totaling $114.2 million.
Pinpoint: p. 10

**Fact:** Community schools: count, share of enrollment.
> They have grown from 15 community schools educating 2,245 FTE students (0.1% of public school enrollment) in FY 1999 to 355 community and STEM schools educating 126,563 FTE students (8.0% of public school enrollment) in FY 2026.
Pinpoint: p. 2

**Fact:** How their base cost differs.
> The base cost formula for community and STEM schools differs from that for traditional districts in some respects. The community and STEM school formula (1) uses current year enrolled average daily membership (ADM) rather than base cost enrolled ADM, (2) does not calculate a minimum number of positions for special teachers, (3) includes a 20% credit for community school students that participate in career-technical education through the career- technical planning district (CTPD) to which the school is assigned, and (4) computes each school’s student support, leadership and accountability, building leadership and operations, and (if meeting the criteria to qualify) athletic co-curricular activities base cost components as equal to the school’s enrollment multiplied by the per-pupil statewide averages for the respective base cost component for traditional districts.
Pinpoint: p. 3

**Fact:** No targeted assistance or gifted aid.
> Unlike traditional districts, community and STEM schools do not receive targeted assistance or gifted student funding.
Pinpoint: p. 5

**Fact:** E-school counts.
> An e-school student’s FTE depends on the number of hours of documented learning opportunities, either offline or online, in which the student participates and the number of hours of learning opportunities offered by the school.
Pinpoint: p. 2

### D17. LSC, Joint Vocational School District Funding: details
- Type: primary (legislative staff brief)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/joint-vocational-school-district-funding.pdf
- Accessed: 2026-12-26
- File: b-joint-vocational-school-district-funding.txt

**Fact:** Students, FY 2026.
> for JVSDs totaled 51,723 full-time equivalent (FTE) students in FY 2026
Pinpoint: p. 1

**Fact:** What they do not receive.
> Unlike traditional school districts, JVSDs do not receive targeted assistance, gifted student funding, or the enrollment growth supplement.
Pinpoint: p. 2

**Fact:** Special teacher subjects.
> replaces the cost for special teachers (for classes in art, music, physical education, dance, drama, visual arts, etc.)
Pinpoint: p. 2

### D18. LSC, School District Local Operating Revenue: inside and outside mills
- Type: primary (legislative staff brief)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/school-district-local-operating-revenue.pdf
- Accessed: 2026-12-26
- File: b-school-district-local-operating-revenue.txt

**Fact:** Constitutional and statutory limits.
> The Ohio Constitution prohibits governmental units from levying property taxes that in the aggregate exceed 1% of the true value of the property in their district unless the voters approve them. Ohio statute is more restrictive, limiting unvoted taxes to no more than 1% of taxable value. This is known as the ten-mill limitation and these unvoted ten mills are called inside mills.
Pinpoint: p. 4

**Fact:** Who shares inside mills.
> The ten inside mills are shared by three levels of government: counties, school districts, and cities or townships.
Pinpoint: p. 4

**Fact:** Average inside mills.
> On average, school districts have approximately 4.7 total inside mills.
Pinpoint: p. 4

### D19. LSC, Property Tax FAQs and The Triennial Update
- Type: primary (legislative staff brief)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/property-tax-faqs.pdf
- Accessed: 2026-12-26
- File: b-property-tax-faqs.txt

**Fact:** Taxable value is 35 percent; reappraisal cycle.
> A property’s taxable value, upon which tax rates are applied, equals 35% of its appraised value. Each property’s appraised value is reevaluated every three years. Auditors conduct a reappraisal every six years and an update every three years in between each reappraisal.
Pinpoint: FAQ 7

### D20. LSC, Property Tax Millage Floors: the example table
- Type: primary (legislative staff brief)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/property-tax-millage-floors-for-school-districts.pdf
- Accessed: 2026-12-26
- File: b-property-tax-millage-floors-for-school-districts.txt

**Fact:** Millage and taxes before and after.
> 2023 total taxes (total millage x taxable value) $200,000 $240,000 2024 taxable value $12,000,000 $12,000,000 2024 millage: Inside (exempt from tax reduction factors) Voted (after applying tax reduction factors) Total (after applying 20-mill floor) 5 mills 12.5 mills 20 mills 5 mills 15.8 mills 20.8 mills 2024 total taxes (total millage x taxable value) $240,000 $249,600 Percentage increase from 2023 to 2024 20% 4%
Pinpoint: Table 4

**Fact:** Who sits on a county budget commission.
> comprised of the county auditor, treasurer, and either the prosecuting attorney or a county commissioner
Pinpoint: p. 7

### D21. LSC, DeRolph brief: the 1998 vote
- Type: primary (legislative staff brief)
- URL: https://www.lsc.ohio.gov/assets/organizations/legislative-service-commission/files/derolph-v-state-school-funding-case-10020044.pdf
- Accessed: 2026-12-26
- File: b-derolph-v-state-school-funding-case-10020044.txt

**Fact:** Sales tax defeated.
> The ballot issue for the sales and use tax was defeated by a vote of 79.91% to 20.09%.
Pinpoint: p. 3, n. 6

### D22. DeRolph I: the 1851 constitution
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/78/html/0193-01.html
- Accessed: 2026-12-26
- File: c-ohio-st-3d-78-0193-01.txt

**Fact:** The clause dates from 1851.
> Beginning in 1851, our Constitution has required the General Assembly to provide enough funding to secure a “thorough and efficient system of common schools throughout the State.”
Pinpoint: majority opinion

### D23. Congress of Parents: community schools authorized in 1997
- Type: court opinion
- URL: https://static.case.law/ohio-st-3d/111/html/0568-01.html
- Accessed: 2026-12-26
- File: c-ohio-st-3d-111-0568-01.txt

**Fact:** H.B. 215 enacted chapter 3314.
> Chapter 3314 in 1997. Am.Sub.H.B. No. 215, 147 Ohio Laws, Part I, 909, 1187. As legislatively created, community schools are independently governed public schools that are funded from state revenues pursuant to R.C. Chapter 3314.
Pinpoint: paragraph 5

### D24. Columbus v. State: history of EdChoice
- Type: court opinion
- URL: https://www.supremecourt.ohio.gov/rod/docs/pdf/10/2026/2026-Ohio-4047.pdf
- Accessed: 2026-12-26
- File: c-columbus-2026-Ohio-4047.txt

**Fact:** Created 2005.
> In June 2005, the General Assembly enacted the original EdChoice. See 126 Am.Sub.H.B. No. 66 (2005).
Pinpoint: paragraph 13

**Fact:** Expansion created 2013.
> EdChoice Expansion created a separate voucher program that was available to all students, regardless of whether the student’s assigned public school was low-performing.
Pinpoint: paragraph 16

**Fact:** 2023: open at any income.
> expanding EdChoice Expansion’s taxpayer-funded private-school tuition voucher program even further to make virtually every Ohio student eligible,6 regardless of household income or whether the student attended a low-performing public school
Pinpoint: paragraph 19

### D25. LSC Greenbook: what the property tax reimbursement pays
- Type: primary (legislative staff)
- URL: https://www.lsc.ohio.gov/assets/legislation/136/hb96/en0/files/hb96-edu-greenbook-as-enacted-136th-general-assembly.pdf
- Accessed: 2026-12-26
- File: b-hb96-edu-greenbook-as-enacted.txt

**Fact:** Rollbacks.
> The state pays 10% of locally levied property taxes for residential and agricultural real property owners and an additional 2.5% for homeowners on new levies enacted prior to November 2013, thus decreasing property taxes paid by individual property taxpayers in Ohio. These provisions are often referred to as property tax “rollbacks.”
Pinpoint: C9:1

**Fact:** Homestead exemption.
> This ALI also funds the portion of the Homestead Exemption Program for the elderly and disabled payable to school districts.
Pinpoint: C9:1

**Fact:** Formula established by H.B. 110.
> The FY 2026-FY 2027 budget continues the implementation of the current school funding formula established by H.B. 110 of the 134th General Assembly
Pinpoint: Overview

**Fact:** Supplemental targeted assistance eliminated.
> The budget eliminates supplemental targeted assistance, which provided additional aid to certain districts based on their student count and wealth measures under the previous school funding formula. These were primarily lower wealth, urban districts with relatively high proportions of resident students who attended a school other than one operated by their home dis
Pinpoint: Overview

**Fact:** Fund 5VS0 and sports gaming.
> Adding in GRF cash transfers to the Foundation Funding – All Students Fund (Fund 5VS0) and proceeds from sports gaming taxes increases this percentage to 83.3%.
Pinpoint: Overview

### D26. Sub. S.B. 113 (pending): community school set-aside
- Type: bill sent to the governor, not signed as of December 26, 2026
- URL: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/legislation/sb113/05_EN/html/
- Accessed: 2026-12-26
- File: act-sb113-enrolled.txt

**Fact:** Community and STEM set-aside changes; the bill would set 0.025 from fiscal year 2027.
> (C) For fiscal year 2027 and each fiscal year thereafter, the department shall withhold from the aggregate amount paid for a fiscal year to each community school established under Chapter 3314. of the Revised Code and STEM school established under Chapter 3326. of the Revised Code an amount equal to the aggregate amount of special education funding paid to the school under division (A)(1)(b) of section 3317.026 of the Revised Code for fiscal year 2027, or division (D)(1)(b)(ii) of section 3317.022 of the Revised Code for fiscal year 2028 and each fiscal year thereafter, times 0.025, subject to any funding limitations enacted by the general assembly to the computation.
Pinpoint: R.C. 3317.0215(C)

## Added 2026-12-30 (recheck before publication)

### Statehouse News Bureau, veto of S.B. 113 (secondary)

- URL: https://www.statenews.org/government-politics/2026-12-29/dewine-vetoes-bill-banning-dei-in-k-12-public-schools-in-ohio
- Accessed: 2026-12-30
- The governor's news release and the Ohio Senate's copy of the veto message could not be opened (404 and 403). Check by hand.
- File: z-statenews-sb113.txt

**Fact:** The governor vetoed S.B. 113; the article is dated December 29, 2026.

> Gov. Mike DeWine has vetoed a controversial education bill
