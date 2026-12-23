# North Carolina source packet

State: North Carolina (NC)
Packet compiled: 2026-12-23 (all sources accessed that day)
Compiled by: three research runs (Part A, allotments and current figures; Part B, revenue, counties and reform legislation; Part C, court cases) and additions by the main session (Part D). No page text is drafted here.

## How these sources were retrieved

- Plain requests only: curl with no custom headers, no proxies. static.case.law answers curl and returned 403 to a Python script's default client; it was read with curl.
- www.nccourts.gov and www.ncseaa.edu refuse plain requests and were not used. Opinions after 2017 come from the courts' own opinion site, appellate.nccourts.org; earlier ones from the Harvard Caselaw Access Project.
- The DPI Statistical Profile, the UNC School of Government pages and NCpedia returned 403 to part B and were not used.
- PDFs were converted with `scripts/sources/pdf2text.swift`. Tables printed as images (D2, D3) were transcribed by hand from the page image, and the quote check for those compares against the transcription.

## Cautions

1. **Online statutes lag.** Chapter 115C online does not yet show the changes in S.L. 2026-41. Read A21, A27, A30, A40, A46, A56, A66, B21b, B34 and B38 with the statute entries.
2. **Budget total.** The $14,323,351,404 in the committee report (p. B 19) is the enacted base before the 2026 changes, not the 2026-27 total. See D3.
3. **2026-27 totals by allotment** are printed only for low wealth, supplemental funds for teacher compensation and limited English proficiency. Others have a 2025-26 total (A73) and a 2026-27 unit factor (A8, A19, A25, A29, A35, A50). Do not mix the years without labels.
4. **Statute and manual differ** on low wealth minimum effort and amount, and on the small county phase-out (Part A conflicts). Follow the statute.
5. **April 2026 Hoke decision.** The reasoning in the lead opinion did not have four full votes; the outcome did (D4). Attribute the reasoning to the lead opinion.
6. **Richmond County v. Briner (C40)** was filed December 18, 2026; its mandate date is January 7, 2027. Recheck before publication.
7. The trial court's orders and the remedial plan were not opened; they are described from the Supreme Court's accounts (C27, C31).
8. No citator was run on any case.

## Verification

`node scripts/sources/check-quotes.mjs research/north-carolina/sources.md`: 656 quotes matched, 0 missing (2026-12-23). The main session read the April 2026 lead opinion's introduction, conclusion and concurrence, the Dietz dissent in part, and the December 2026 Briner majority in full.

# Part A. Allotments and current figures

Ids A1-A78. Gathered 2026-12-23. Quotes are copied from the saved plain texts in `source-text/`. Fact labels are locators and summaries, not page text.

## 1. Structure: State Public School Fund and the allotment system

### A1 G.S. 115C-408, funds under control of the State Board

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-408.html

Accessed: 2026-12-23

- File: a-gs-115c-408.txt

**Fact:** G.S. 115C-408(a): State Board supervision of State and federal education funds.

> (a) It is the policy of the State of North Carolina to create a public school system that graduates good citizens with the skills demanded in the marketplace, and the skills necessary to cope with contemporary society, using State, local and other funds in the most cost-effective manner. The Board shall have general supervision and administration of the educational funds provided by the State and federal governments, except those mentioned in Section 7 of Article IX of the State Constitution, and also excepting such local funds as may be provided by a county, city, or district.

**Fact:** G.S. 115C-408(b): State revenue for instructional expenses, county governments for facilities.

> (b) To insure a quality education for every child in North Carolina, and to assure that the necessary resources are provided, it is the policy of the State of North Carolina to provide from State revenue sources the instructional expenses for current operations of the public school system as defined in the standard course of study.
> It is the policy of the State of North Carolina that the facilities requirements for a public education system will be met by county governments.
> It is the intent of the 1983 General Assembly to further clarify and delineate the specific financial responsibilities for the public schools to be borne by State and local governments.

### A2 G.S. 115C-416, power to allot teachers and other personnel

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-416.html

Accessed: 2026-12-23

- File: a-gs-115c-416.txt

**Fact:** Discretionary additional allotments of teaching personnel.

> The Board shall have power to provide for the enrichment and strengthening of educational opportunities for the children of the State, and when sufficient State funds are available to provide first for the allotment of such a number of teachers as to prevent the teacher loan from being too great in any school, the Board is authorized, in its discretion, to make an additional allotment of teaching personnel to local school administrative units of the State to be used either jointly or separately, as the Board may prescribe.

**Fact:** Allotments to private hospitals and treatment facilities.

> The Board may also allot teaching and other positions, within funds available, to local school administrative units to allow local units to place personnel occupying those positions in private hospitals and treatment facilities for the limited purpose of providing education to students confined to those institutions.

### A3 DPI Allotment Policy Manual 2026-27, definitions

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). Definitions, PDF pages 9-12 (printed 3-6).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Allotted ADM and ADM (definitions 3 and 5).

> Allotted ADM - The higher of the first two months average daily membership (ADM) by
> grade by school, totaled by public school unit.
> 4) Apportionment of Local Funds - The certification of the distribution of local current
> expense funds by the State Board of Education when there is more than one Local Education
> Agency (LEA) in a county.
> 5) Average Daily Membership (ADM) - The sum of the number of days in membership for all
> students in an individual public school unit, divided by the number of school days in the
> term.

**Fact:** Categorical allotments (definition 8).

> Categorical Allotments – An allotment with a formula that weights the distribution of funds
> based on student characteristics or Public School Unit (PSU) demographics. LEAs may use
> this funding to purchase all services necessary to address the needs of a specific population
> or service. These funds may be used to hire personnel such as teachers, teacher assistants,
> and instructional support personnel or to provide a service such as transportation, staff
> development, or to purchase supplies and materials.
> Examples: At-Risk Student Services, Transportation, and Children with Disabilities.

**Fact:** Dollar allotments (definition 11).

> Dollar Allotments – An allotment with a formula based on dollars per ADM. Local
> education agencies can hire employees or purchase goods for a specific purpose, but the local
> education agency must operate within the allotted dollar amount.
> Examples: Textbooks, Central Office Administration, Teacher Assistants.

**Fact:** Dollars per ADM (definition 12).

> Dollars per ADM - LEA's State Initial Allotments divided by the allotted ADM for that
> LEA. Other PSUs receive an amount equal to the state funded dollars per ADM for the LEA
> in which the PSU is located.

**Fact:** Months of employment (definition 23).

> Months of Employment - A unit of employment corresponding to a calendar month. The
> state allots a certain number of months of employment which can be assigned to a position,
> or a portion of a position, at the discretion of the LEA. Months of employment pertain to all
> position allotments which include Career Technical Education and School Building
> Administration (Assistant Principals).

**Fact:** Positions and position allotments (definitions 26-27).

> Positions - Positions equate to the full-time equivalent individuals that can be assigned for
> the employment period represented by the allotment category. For example, a position in the
> classroom teacher allotment represents an employment period of 10 months. The number of
> full-time equivalent individuals that can be employed is limited to the number of months
> associated with the positions allotted by the state.
> 27) Position Allotments – The State allots positions to an LEA for a specific purpose. The LEA
> pays whatever is required to hire certified teachers and other educators based on the State
> Salary Schedule, without being limited to a specific dollar amount. Each LEA will have a
> different average salary based on their certified personnels’ experience and education. For
> more information see the State Salary Schedule Manual.
> Example: Teachers, School Building Administration (Principals) and Instructional
> Support Personnel.

### A4 DPI Highlights of the North Carolina Public School Budget, March 2026

Type: agency document. DPI, March 2026. PDF page 4. The page is laid out in two columns, so extracted quotes mix in sidebar figures.

URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment

Accessed: 2026-12-23

- File: a-dpi-highlights-2026.txt

**Fact:** Official statement that the State funds schools through types of allotments.

> The State funds schools with the following types of allotments.

**Fact:** Position allotments.

> Position Allotments: Students:
> The State allots educator positions to a local school district for a Funded 2025-26 1,533,889
> specific purpose. The local school system pays the educator
> according to the State salary schedule without being restricted to Number of Schools 2025-2026:
> a specific dollar amount. Each district's average salary will reflect LEAs 2,473
> the average experience and education in their district.

**Fact:** Dollar allotments.

> Dollar Allotments: State Funding 2024-25:
> School districts receive a dollar amount for non certified General Fund 12.00 billion
> employees and to purchase goods.

**Fact:** Categorical allotments are supplements to the base.

> Categorical Allotments: 1.1 billion
> Funding to address differences in student and district characteristics.
> The funds are to supplement the base funding to provide additional
> resources, including teachers, for specific populations of students. Education Percent of General
> Categorical allotments include supplemental funds for districts that Fund 2025-26: 38.9%
> are low wealth or have a small number of students.

### A5 Program Evaluation Division Report No. 2016-11

Type: agency document (legislative evaluation staff). Program Evaluation Division, North Carolina General Assembly, "Allotment-Specific and System-Level Issues Adversely Affect North Carolina's Distribution of K-12 Resources", November 2016 (updated version). Historical: allotment counts and dollar figures are FY 2014-15.

URL: https://sites.ncleg.gov/ped/wp-content/uploads/sites/11/2022/07/K12_Report.pdf

Accessed: 2026-12-23

- File: a-ped-2016-11-k12.txt

**Fact:** The State uses a resource allocation model with 37 allotments (as of 2016). Summary, printed before page 1.

> The State currently uses a resource allocation model as the basis for its allotment
> system. Each of 37 different state allotments reflects a component of the education
> delivery model. For example, there are separate allotments for classroom teachers,
> textbooks, administration, and transportation.

**Fact:** Definition of resource allocation model. Printed page 5.

> The State relies on a resource allocation model to distribute state funds
> for K-12 public education. A resource allocation model involves identifying
> the components necessary for providing public education and then
> providing resources for each component.

**Fact:** Definition of allotment. Printed page 5.

> North Carolina’s system distributes two types of resources using 37
> different allotments. An allotment is defined as a specific amount of
> resources, determined using a formula or rules, allocated by the State to
> an LEA or charter school to be spent on a purpose consistent with law,
> policy, and the state curriculum. The allotments provide funding for
> components and programs that make up the basic education delivery
> model.

**Fact:** Position allotments pay for whoever fills the position; charters get dollar equivalents. Printed page 7.

> The allotment system distributes two types of resources – employee
> positions and dollars. Position allotments allow LEAs to employ personnel,
> up to a number specified by the State (based on student‐to‐position ratios)
> and to pay such personnel based on statewide salary schedules.9 With
> position allotments, the State pays the cost (state salary & benefits) for
> whoever fills the position.

**Fact:** Charter footnote.

> Charter schools are not eligible for any of the six position allotments but rather receive dollar-per-student equivalents of these

**Fact:** PED Finding 8 (an evaluation judgment, not a structural fact).

> Finding 8. North Carolina’s allotment system is opaque, overly
> complex, and difficult to comprehend, resulting in limited transparency.

### A6 DPI presentation to the Joint Legislative Task Force on Education Finance Reform

Type: agency document. Adam Levinson, DPI Chief Financial Officer, "Public Education Finance in NC", December 13, 2017. Disagrees in part with the PED report; shows DPI describing the system as weighted funding. PDF pages 3 and 15-16.

URL: https://webservices.ncleg.gov/ViewDocSiteFile/34234

Accessed: 2026-12-23

- File: a-dpi-cfo-presentation-2017.txt

**Fact:** DPI characterized the system as a weighted funding model (conflicts in wording with PED and with a "not a weighted formula" description; see Conflicts).

> NC has a Weighted Funding model
> Current system was based on logic and research, weights funding based on
> student- and location-based differences/needs, and funds local education
> agencies (LEAs) that are responsible for customizing service delivery

**Fact:** Allotments produce weighted pools of funds.

> Allotments produce Weighted Pools of Funds

### A7 S.L. 2017-57, section 7.23D, Joint Legislative Task Force on Education Finance Reform

Type: public act. S.L. 2017-57, section 7.23D (2017).

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2017-2018/SL2017-57.html

Accessed: 2026-12-23

- File: a-sl2017-57-7.23d.txt

**Fact:** The task force was charged to develop a weighted student formula to replace or restructure funding. Subsection (c).

> SECTION 7.23D.(c)� In consultation with the State Board of Education and the Department of Public Instruction, the Task Force shall study various weighted student formula funding models and develop a new funding model for the elementary and secondary public schools of North Carolina based on a weighted student formula.

**Fact:** Deadline and termination. Subsection (f).

> The Task Force shall submit a final report on the results of its study and development, including proposed legislation, to the Joint Legislative Education Oversight Committee on or before October 1, 2018, by filing a copy of the report with the Office of the President Pro Tempore of the Senate, the Office of the Speaker of the House of Representatives, the Joint Legislative Education Oversight Committee, and the Legislative Library. The Task Force shall terminate on October 1, 2018, or upon the filing of its final report, whichever comes first.


## 2. Position allotments: salary schedule, actual salaries, benefit rates

### A8 DPI formulas and statewide average salaries, FY 2026-27 initial allotment

Type: agency document. DPI, 2026-27 State Initial Allotment Formulas (web spreadsheet).

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialstateformulaswebxlsx/download?attachment

Accessed: 2026-12-23

- File: dpi-fy27-initial-state-formulas.txt

**Fact:** Position and month allotments are costed at each LEA's average salary; averages shown are used to compute dollars per ADM.

> Note: Dollars for 2026-27 position/month allotments are based on LEA's average salary including benefits, rather than the statewide average salary. They are still position/month allotments, and you must stay within the positions/months allotted. This calculation is necessary to determine your LEA's allotment per ADM for charter and lab schools.

**Fact:** Statewide average salaries, base and with benefits (principals, assistant principals and CTE are monthly).

> Statewide Average Salaries
> Category | Base | Base + Benefits
> Classroom Teachers | 57218 | 85454
> Program Enhancement Teachers | 57165 | 85383
> Principals | 7829 | 11215
> Assistant Principals (MOE) | 6948 | 10186
> School Health Personnel | 64492 | 95183
> Instructional Support | 63335 | 93635
> Career Technical Ed. (MOE) | 5721 | 8545
> School Resource Officer | 64460 | 95140

**Fact:** Benefit rates.

> Hospitalization | $8,925 per position per year.
> Retirement | 26.10% of total salaries.
> Social Security | 7.65% of total salaries.

### A9 DPI Highlights 2026, formula note

Type: agency document. DPI, March 2026. PDF page 12 (printed 9).

URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment

Accessed: 2026-12-23

- File: a-dpi-highlights-2026.txt

**Fact:** Positions are budgeted at the LEA average salary.

> * All positions are budgeted at the LEA average salary.

### A10 Manual, employer benefit costs

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 15 (printed 9). The section header cites S.L. 2025-89 although the FY27 rates match S.L. 2026-41.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Benefit rates.

> Benefit Rates:
> Hospitalization $8,925 per year per full-time equivalent position.
> Social Security 7.65% for the entire year.
> Retirement 26.10%

### A11 G.S. 115C-302.1(b), teacher pay term

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-302.1.html

Accessed: 2026-12-23

- File: a-gs-115c-302.1.txt

**Fact:** State-allotted teachers are paid for 10 months.

> (b) Salary Payments. - State-allotted teachers shall be paid for a term of 10 months.

### A12 S.L. 2026-41, section 7A.1, teacher salary schedule

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026. Only the first and last steps of the "A" schedule are quoted.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** Scope of the 2026-27 schedule.

> SECTION 7A.1.(a) The following monthly teacher salary schedule shall apply for the 2026‑2027 fiscal year to licensed personnel of the public schools who are classified as teachers. The salary schedule is based on years of teaching experience.

**Fact:** First step of the "A" teacher schedule (the step used for many conversions).

> Years of Experience "A" Teachers
> 0 $4,800

**Fact:** Top step.

> 15‑24 $5,682
> 25+ $5,900


## 3. Full-treatment allotments


## 3a. Classroom teachers (PRC 0001)

### A13 G.S. 115C-301, allocation of teachers and class size

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-301.html

Accessed: 2026-12-23

- File: a-gs-115c-301.txt

**Fact:** Components of classroom teacher funds, (a1).

> (a1) Teacher Position Allotments. - Funds for classroom teachers in the State Public School Fund shall consist of the following position allotments:
> (1) Classroom teachers for kindergarten through twelfth grade, which shall include funds for program enhancement teachers for sixth through twelfth grade, self-contained exceptional children teachers, math, science, and computer teachers, and matching benefits.
> (2) Program enhancement teachers for kindergarten through fifth grade.

**Fact:** Allotment within funds appropriated, (b).

> (b) Allocation of Positions. - The State Board of Education is authorized to adopt rules to allot instructional personnel and teachers, within funds appropriated.

**Fact:** K-3 class size maximums and grades 4-12 flexibility, (c).

> (c) Maximum Class Size for Kindergarten Through Third Grade. - The average class size for kindergarten through third grade in a local school administrative unit shall at no time exceed the funded allotment ratio of teachers to students in kindergarten through third grade. At the end of the second school month and for the remainder of the school year, the size of an individual class in kindergarten through third grade shall not exceed the allotment ratio by more than three students. The funded class size allotment ratio for kindergarten through third grade shall be as follows:
> (1) For kindergarten, one teacher per 18 students.
> (2) For first grade, one teacher per 16 students.
> (3) For second grade, one teacher per 17 students.
> (4) For third grade, one teacher per 17 students.
> In grades four through 12, local school administrative units shall have the maximum flexibility to use allotted teacher positions to maximize student achievement.

**Fact:** Class size exceptions, (c1).

> (c1) Class Size Exceptions for Kindergarten Through Third Grade. - Class size requirements for kindergarten through third grade provided in subsection (c) of this section shall not apply to the following classes:
> (1) Dual language immersion classes. For the purposes of this subsection, dual language immersion classes are classes in which (i) at least one-third of the students' dominant language is English and (ii) instruction involves both English and a target foreign language with a minimum of fifty percent (50%) of core content taught in the target foreign language in order to promote dual language proficiency for all students.
> (2) Program enhancement classes.

**Fact:** Waivers and allotment adjustments, (g).

> (g) Waivers and Allotment Adjustments. - Local boards of education shall report exceptions to the class size requirements set out for kindergarten through third grade and significant increases in class size at other grade levels to the State Board and shall request allotment adjustments at any grade level, waivers from the requirements for kindergarten through third grade, or both. Within 45 days of receipt of reports, the State Board of Education, within funds available, may allot additional positions at any grade level. The State Board shall not grant waivers for excess class size in kindergarten through third grade, except under the following circumstances:
> (1) Emergencies or acts of God that impact the availability of classroom space or facilities.
> (2) An unanticipated increase in student population of an individual school in excess of two percent (2%) of the average daily membership of that school.
> (3) Organizational problems in geographically isolated local school administrative units in which the average daily membership is less than one and one-half per square mile.
> (4) Classes organized for a solitary curricular area.
> (5) A charter school closure.

**Fact:** Geographically isolated schools, (g1).

> (g1) Notwithstanding any other provision of this section, the State Board of Education shall allot additional classroom teachers to schools containing grades kindergarten through 12 when consolidation is not feasible due to the geographic isolation of the school and the school meets at least one of the following criteria for geographic isolation:
> (1) The school is located in a local school administrative unit in which the average daily membership is less than 1.5 per square mile.
> (2) The school is located in a local school administrative unit for a county containing more than 150,000 acres of national forest owned by the federal government and managed by the United States Forest Service pursuant to G.S. 104-5.
> The State Board shall allot teachers to geographically isolated schools pursuant to this subsection on the basis of one classroom teacher per grade level and shall allot teachers to the remainder of the local school administrative unit in accordance with the formulas for the regular classroom teacher allotment.

**Fact:** Penalty for noncompliance, (j).

> (j) Penalty for Noncompliance. - A local superintendent shall complete a sworn affidavit attesting that the superintendent has complied with the requirements of subsections (c) through (g) of this section and include that affidavit with the biannual reports on individual class size required by subsection (f) of this section. If the State Board of Education determines that a local superintendent has willfully failed to comply with the requirements of this section, no State funds shall be allocated to pay the superintendent's salary for the period of time the superintendent is in noncompliance.

### A14 Manual, classroom teachers (PRC 0001)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 69-71 (printed 63-65).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Type, coverage and who may be charged.

> Provides guaranteed funding for salaries for classroom teachers,
> including Grade 6 to 12 Program Enhancement Teachers. To qualify
> as a classroom teacher and to be charged against this allotment, an
> individual must spend a major portion of the school day providing
> classroom instruction and shall not be assigned to administrative
> duties in either the central or school offices. If an LEA decides to
> employ a Math/Science/Computer teacher, this individual does not
> have to spend a portion of the school day providing classroom
> instruction.

**Fact:** Grade ratios and rounding. Grades 4-12 ratios are in policy, not in G.S. 115C-301(c).

> For city LEAs with less than 3,000 ADM, fractions are rounded up to
> the nearest whole position.
> CLASSROOM TEACHERS:
> Teachers are allotted based on one per the following allotted ADM and rounded to the nearest
> one-half position.
> Grades Number of Students
> K 18
> 1 16
> 2-3 17
> 4-6 24
> 7-8 23
> 9 26.5
> 10-12 29

**Fact:** Preschool excluded; math/science/computer teachers one per county.

> NOTE: Preschool student ADM is not used in the teacher allotment formula. For allotment
> purposes, Children with Disabilities served in separate settings are included in their appropriate
> grades as determined by school administrators.
> MATH / SCIENCE / COMPUTER TEACHERS:
> Each county is entitled to one position. Positions will be divided between county and city LEAs
> based on previously approved plans. The percent split will remain in effect until the plan is
> revised and DPI is notified. Plans do not have to be submitted to DPI.

**Fact:** No transfers out.

> 11) No ABC transfers are allowed out of this allotment category.

**Fact:** Junior ROTC substitution.

> The State regulations permit LEAs to identify a state allotted teaching position (no additional
> positions are provided and no Career Technical education funds can be used) and use that
> position to pay a Junior ROTC instructor, provided the local school does employ another
> teacher using local funds to replace the use of the State allotted position. For each Junior
> ROTC position paid from State funds, a locally paid position must be provided.

### A15 Manual, special small schools

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 26 (printed 20).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Special allotments within available funds for regional programs, hospitals and small isolated schools.

> Additional classroom teachers may be allotted within available funds based on the following
> provisions and upon request by the superintendent to the Division of School Business:
> 1) Qualifying Programs Schools
> a) Regional Programs: Special allotments may be made for assignment to regional
> programs serving public school students with disabilities. These programs must serve
> students from more than one LEA.
> b) Hospitals, Special Programs, and Institutions: Special allotments may be made for
> assignment to hospitals which offer an educational component to students under their
> treatment.
> c) Small Schools: Special allotments may be made for assignment to small schools of less
> than 110 ADM, when consolidation is not feasible due to geographic isolation.
> 2) Qualifying Conditions:
> a) Consideration will be given to small, geographically isolated schools over other
> qualifying programs and schools.
> b) The LEA must show a need for funding not already included in the regular ADM teacher
> allotment or children with disabilities programs.


## 3b. Program enhancement teachers K-5 (PRC 0004)

### A16 G.S. 115C-301(c2), program enhancement allotment

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-301.html

Accessed: 2026-12-23

- File: a-gs-115c-301.txt

**Fact:** Definition and ratio of 1:191.

> (c2) Program Enhancement Teacher Allotment for Kindergarten Through Fifth Grade. -
> (1) Definitions. - For the purposes of this section, "program enhancement" refers to any of the following:
> a. Arts disciplines, including dance, music, theater, and the visual arts.
> b. Physical education and health programs.
> c. World languages.
> d. Other supplemental classes as defined by the State Board of Education.
> (2) Allotment ratio calculation. - The allotment ratio for kindergarten through fifth grade program enhancement teachers shall be one teacher per 191 students.

**Fact:** Phase-in, 100% from 2021-22.

> (3) Appropriation. - Beginning with the 2019-2020 fiscal year, there is appropriated from the General Fund to the Department of Public Instruction for the allotment for program enhancement teachers for kindergarten through fifth grade an amount equal to the percentage of the total funds required to allot program enhancement teacher positions for kindergarten through fifth grade on a basis of one teacher per 191 students for each fiscal year as follows:
> Fiscal Year Appropriation
> 2019-2020 50%
> 2020-2021 75%
> 2021-2022 and each subsequent fiscal year thereafter 100%.

### A17 Manual, PRC 0004

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 72 (printed 66).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Formula.

> Positions shall be allotted at one ten-month position for every 191
> allotted average daily membership in kindergarten through 5th grade.

**Fact:** Transfer limit.

> Positions may only be transferred out of this allocation to PRC0001 Classroom Teachers
> by a request submitted to the Allotment Section via email.


## 3c. Instructional support (PRC 0007)

### A18 Manual, PRC 0007

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 88-89 (printed 82-83). The manual text omits the ratio; see the formulas entry below.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Purpose and priority of use.

> Provides funding for salaries for certified instructional support
> personnel to implement locally designed initiatives that provide
> services to students who are at risk of school failure as well as the
> students' families. It is the intent of the General Assembly that the
> positions must be used first for counselors, then for social workers
> and other instructional support personnel that have a direct
> instructional relationship to students or teachers to help reduce
> violence in the public schools. They shall not be used as
> administrators, coordinators, supervisors, or directors.

**Fact:** Formula and rounding (manual prints "one position per allotted ADM" without the number).

> These positions are allotted on the basis of one position per allotted
> ADM. For city LEAs with an allotted ADM of less than 3,000, all
> fractions will be rounded up to the next whole position.
> All partial positions 0.25 and over are rounded up to the nearest
> whole position.

**Fact:** Flexibility, conversion rate, minimum position for small K-12 schools, military family counselors.

> The positions can be used for teachers to reduce class size in all grades without a State Board
> of Education (SBE) Waiver or a transfer of funds. Funds can be transferred for any purpose
> except where limited by the ABC Transfer Policy by submitting an ABC Transfer Form in
> the Allotment System. The conversion rate will be the A00 step on the Salary Schedule, plus
> benefits.
> Any LEA with a school which is eligible for a principal and contains grades K-12, with a
> total student population not sufficient to generate one instructional support position (ADM
> less than 150) will be allotted one instructional position, within funds available for
> Instructional Support. This does not include schools identified as alternative or special
> Effective July 1, 2026
> 3) schools. The LEA must allocate additional positions provided under this provision to the
> school that generated the additional positions.
> One 12 month Military Family Counselor position shall be allotted to Cumberland and
> Onslow county schools in this PRC.

### A19 FY27 formulas, instructional support and school health

Type: agency document. DPI, 2026-27 State Initial Allotment Formulas.

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialstateformulaswebxlsx/download?attachment

Accessed: 2026-12-23

- File: dpi-fy27-initial-state-formulas.txt

**Fact:** Instructional support ratio.

> Instructional Support (PRC 0007) | 1 per 429.00 ADM.

**Fact:** School health ratio.

> School Health Personnel (PRC 0006) | 1 position per LEA; additional positions per 440.36 ADM rounded to the nearest whole position.


## 3d. School health personnel (PRC 0006)

### A20 G.S. 115C-316.5, school health personnel allotment

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date. Subsection (a) is rewritten by S.L. 2026-41, section 7.7(g) (next entry); online text shows the earlier wording.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-316.5.html

Accessed: 2026-12-23

- File: a-gs-115c-316.5.txt

**Fact:** Minimum rules: ADM basis, at least one psychologist per unit, contracting conversion.

> (b) To the extent funds are made available, the State Board of Education shall establish a funding allotment for school health personnel positions. The State Board is authorized to adopt rules for the allocation of school health personnel positions pursuant to this allotment. Rules adopted by the State Board pursuant to this section shall include, at a minimum, the following requirements:
> (1) School health personnel positions are allocated on the basis of average daily membership.
> (2) Each local school administrative unit receives sufficient funding for at least one school psychologist position.
> (3) Local school administrative units are encouraged to fill positions under this allotment with full-time, permanent employees. If the local school administrative unit is unable to fill these positions by hiring a full-time, permanent employee, the allocation for the position may be converted to a dollar equivalent for the unit to contract with a third party to provide the relevant services for an amount of hours equivalent to the hours a full-time position employee would provide.

### A21 S.L. 2026-41, section 7.7(g)

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026. The plain text runs struck and inserted words together.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** Definition of school health personnel rewritten.

> SECTION 7.7.(g) G.S. 115C‑316.5(a) reads as rewritten:
> "(a) For the purposes of this section, the term "school health personnel" refers to the same positions listed in G.S. 115C‑316.2(a).school psychologists, school counselors, school nurses, and school social workers."

### A22 Manual, PRC 0006

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 125 (printed 119).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Formula, minimum and rounding.

> Each LEA is entitled to positions. The number of positions allotted is
> based on the formula listed below with a minimum of one position
> per LEA.
> These positions are allotted on the basis of calculated allotted ADM
> with a minimum of one school psychologist position.
> All partial positions 0.25 and over are rounded up to the nearest
> whole position.

**Fact:** Conversion to dollars at the minimum "A" salary (PRC 0008).

> LEAs are encouraged to fill positions under this allotment with full-time, permanent
> employees. If the LEA is unable to fill these positions by hiring a full-time, permanent
> employee, the allocation for the position may be converted to a dollar equivalent for
> contracted services with a third party to provide relevant services for an amount of hours
> equivalent to the hours a full-time position employee would provide.
> These positions shall be converted at the minimum salary and benefits of a position on
> the “A” Teachers Salary Schedule.
> The dollars will be transferred to a separate allotment category entitled "School Health
> Personnel Conversion to Dollars (PRC 008),” which is a dollar allotment.


## 3e. School building administration (PRC 0005)

### A23 Manual, PRC 0005

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 121-123 (printed 115-117).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Months of employment for principals and assistant principals.

> Provides funding for salaries including benefits for principals and
> assistant principals

**Fact:** Principal eligibility and schools opened after July 1, 2011.

> Each school that opened before July 1, 2011 with 100 or more pupils in final ADM and/or seven
> or more full-time equivalent state allotted/paid teachers and instructional support personnel,
> unrounded, (based on prior year 5th pay period) is entitled to twelve months of employment for a
> principal, within funds available. In accordance with SL 2011-145, Section 7.14(a), a school that
> opens after July 1, 2011 with less than 100 students in final average daily membership is not
> entitled to 12 months of employment for a principal, regardless of the number of state allotted
> teachers or instructional support personnel.

**Fact:** New school proration.

> If a school opens on or after November 1, a principal allotment will be prorated based on the date
> of the school opening, within available funds. New school openings will be verified based on
> current year ADM. If the schools are not open, or if they do not qualify for a principal, their
> principal allotment will be reduced. If this ineligible school was allotted 4 additional principal
> months in the previous fiscal year for school planning, the 4 months will also be reduced from

**Fact:** ADM basis for principals, with the 2026-27 exception (Hurricane-related learning recovery counties).

> ADM is based on the final ADM for the prior year as reported on the Principal Monthly Reports
> (PMR). For fiscal year 2026-27 only, PSUs that are located in counties that were designated
> participating units for the School Extension Learning Recovery Program as defined in SL2025-2
> Section 2G.1(a)(1), the final ADM of the school shall be determined based on fiscal year 2024-
> 25 final ADM.

**Fact:** Assistant principal formula.

> One month of employment per 98.53 allotted ADM rounded to the nearest whole month.
> Fractions of months of employment are rounded up to the nearest month for small city LEAs
> with allotted ADM less than 3,000 students.

**Fact:** Hold harmless after closures or reorganization.

> In the event the closing or reorganization of schools in an LEA causes a reduction in the
> principal allotment, the allotment shall be held harmless the first and second fiscal years
> following the reduction of the principal allotment, provided that the reduction in the
> principal allotment continues in the second year. Principal allotments provided for
> schools that are open for two years or less shall not be considered in this hold harmless
> calculation.

**Fact:** Principal conversion rate.

> Funds may be transferred for any purpose, except where prohibited elsewhere in the ABC
> transfer policy, by submitting an ABC Transfer Form. The salary transferred will be
> based on the first step of the principal Base salary schedule. Converting certified position
> allotments to dollars for the purpose of hiring the same type position is not allowable.

**Fact:** Additional principal months for new schools.

> An LEA may submit in writing to the School Allotments Section a request for up to four
> additional principal months of employment for new schools (which will qualify for a
> principal allotment).


## 3f. Teacher assistants (PRC 0027)

### A24 Manual, PRC 0027

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 139 (printed 133).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Salaries and benefits; K-3 ADM basis; ratios.

> Provides funding for salaries and benefits for regular and self-
> contained teacher assistants.
> Each LEA is entitled to funding based on allotted K-3 ADM.
> Funds are allotted based the average salary plus benefits of a teacher
> assistant at the ratios below of allotted ADM in grades K-3. The
> number of classes is determined at a ratio of 1:21.
> Grades Number of Teacher Assistants
> K 2 TAs for every 3 classes of 21 students
> 1-2 1 TAs for every 2 classes of 21 students
> 3 1 TAs for every 3 classes of 21 students

**Fact:** Local discretion on pay and number; no transfers out; grades served; 98% average salary rule.

> The LEA shall determine the length of employment and the pay level for teacher assistants in
> accordance with the North Carolina Public School Personnel State Salary Schedule.
> No limit exists on the number of individuals that can be employed as long as all employees
> are placed at a minimum pay level of a teacher assistant in accordance with the North
> Carolina Public School Personnel State Salary Schedule, and the LEA does not exceed the
> total dollar allotment.
> No ABC transfers out of this category. ABC transfers are allowable into this category by
> submitting ABC Transfer Form.
> Teacher assistants may serve students in grades K-12. However, they must be instructional
> TAs as defined by object code 142 in the Uniform Chart of Accounts.
> By the end of the third payroll period, the average salary paid at the LEA must be at least
> 98% of the State-allotted amount for teacher assistants.

### A25 FY27 formulas, teacher assistants

Type: agency document. DPI, 2026-27 State Initial Allotment Formulas.

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialstateformulaswebxlsx/download?attachment

Accessed: 2026-12-23

- File: dpi-fy27-initial-state-formulas.txt

**Fact:** Class ratio and funding factor.

> Teacher Assistants (PRC 0027) | The number of classes is determined by a ratio of 1:21. The Funding Factor of $49,555.67


## 3g. Children with disabilities (PRC 0032)

### A26 G.S. 115C-111.05, funding for children with disabilities

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date. This is the pre-2026 wording; S.L. 2026-41, section 7.57(a) adds a sentence (next entry).

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-111.05.html

Accessed: 2026-12-23

- File: a-gs-115c-111.05.txt

**Fact:** Per child, lesser of identified children or 13% of allotted ADM.

> To the extent funds are made available for this purpose, the State Board shall allocate funds for children with disabilities to each local school administrative unit on a per child basis. Each local school administrative unit shall receive funds for the lesser of (i) all children who are identified as children with disabilities or (ii) thirteen percent (13%) of its allotted average daily membership in the local school administrative unit for the current school year.

### A27 S.L. 2026-41, section 7.57(a)-(b)

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026. In the official HTML the last sentence of each quoted provision is underlined (inserted) and, in (b), the two sentences on 60-day transfers are struck through; the plain text shows both.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** New in-year headcount adjustment for LEAs.

> SECTION 7.57.(a) G.S. 115C‑111.05 reads as rewritten:
> "§ 115C‑111.05. Funding for children with disabilities.
> To the extent funds are made available for this purpose, the State Board shall allocate funds for children with disabilities to each local school administrative unit on a per child basis. Each local school administrative unit shall receive funds for the lesser of (i) all children who are identified as children with disabilities or (ii) thirteen percent (13%) of its allotted average daily membership in the local school administrative unit for the current school year. The State Board shall adjust the amount of funding for children with disabilities each local school administrative unit receives during the fiscal year based on the headcount of children with disabilities required by 20 U.S.C. § 1412(a)(3)."

**Fact:** Charter provision: the 60-day proration sentences are struck and the headcount sentence inserted.

> In the event a child with disabilities leaves the charter school and enrolls in a public school during the first 60 school days in the school year, the charter school shall return a pro rata amount of funds allocated for that child to the State Board, and the State Board shall reallocate those funds to the local school administrative unit in which the public school is located. In the event a child with disabilities enrolls in a charter school during the first 60 school days in the school year, the State Board shall allocate to the charter school the pro rata amount of additional funds for children with disabilities.The State Board shall adjust the amount of funding for children with disabilities each charter school receives during the fiscal year based on the headcount of children with disabilities required by 20 U.S.C. § 1412(a)(3)."

### A28 Manual, PRC 0032

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 60-61 (printed 54-55).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** School-age formula with 13% cap.

> Child count is based on Children with Disabilities child count, ages 5 through 21.
> Multiply the lesser of the December 1 child count or an overall 13.00% cap of the Allotted
> ADM by the dollar per child count funding factor.

**Fact:** Preschool formula.

> Each LEA receives a base amount equal to the average salary of a classroom teacher plus
> benefits. All remaining are distributed based on the December 1 child count of children ages 3,
> 4, and pre-K5.

**Fact:** No transfers out.

> No Funds shall be transferred out of this category.

**Fact:** Use of teacher positions; audit reductions; consolidation hold-harmless.

> LEAs are encouraged to use teacher positions generated by that portion of their total ADM
> that is made up of children with disabilities to fund children with disabilities teachers.
> 5) Funds for Children with Disabilities will be reduced based on on-site audits and the
> determination that students are found to be in non-compliance with State/Federal regulations.
> 6) If two or more LEAs are consolidated into one LEA, the Children with Disabilities Preschool
> allotment shall not be less than the same allotment to the separate LEAs for the first and
> second full fiscal years of the consolidation and shall be used for the continuation of the
> positions, except as specifically authorized by the State Board of Education.

**Fact:** In-year adjustment. The provision says ages "5 through 12"; the formula above says 5 through 21.

> Funding shall be adjusted based on the December 1 child count of children with disabilities
> ages 5 through 12 in the current school year. Each PSU shall receive a per pupil share of the
> increase in students with disabilities between the December 1 headcount in the prior year and
> the December 1 headcount in the current school year, within funds available, up to the
> 13.00% cap of the current year’s best 1 of 2 ADM.

### A29 FY27 formulas, children with disabilities

Type: agency document. DPI, 2026-27 State Initial Allotment Formulas.

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialstateformulaswebxlsx/download?attachment

Accessed: 2026-12-23

- File: dpi-fy27-initial-state-formulas.txt

**Fact:** Funding factors, school-age and preschool.

> School-Aged | $5,960.90 per funded child count. Child count is comprised of the lesser of the December 1 handicapped child count or a 13.00% cap of the allotted ADM.
> Preschool | Base of $85,454 per LEA; remainder distributed based on December 1 est. child count of ages 3, 4, and PreK- 5, ($5,528.06) per child.


## 3h. Limited English proficiency (PRC 0054)

### A30 S.L. 2026-41, section 7.3, new G.S. 115C-472.30

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026. The online Chapter 115C text did not yet show section 115C-472.30.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** New statute: three-year average, uses, nonsupplant.

> SECTION 7.3.(b) Article 32F of Chapter 115C of the General Statutes is amended by adding a new section to read:
> "§ 115C‑472.30. Limited English proficient allotment.
> (a) To the extent funds are made available for this purpose, the State Board of Education shall allocate funds to local school administrative units, charter schools, regional schools, and laboratory schools operated under Article 29A of Chapter 116 of the General Statutes to provide services to students with limited English proficiency. The State Board shall allocate these funds under a formula that takes into account the average number of students in the units, charters schools, regional schools, or laboratory schools over the past three years who have limited English proficiency.
> (b) Local school administrative units shall use funds allocated to them to pay for classroom teachers, teacher assistants, tutors, instructional materials, transportation costs, and professional development of teachers for students with limited English proficiency.
> (c) A county in which a local school administrative unit receives funds under this section shall use the funds to supplement local current expense funds and shall not supplant local current expense funds."

**Fact:** 2026-27 limit on loss for units of 20,000 ADM or fewer.

> SECTION 7.3.(c) When making adjustments to allocations to local school administrative units from the limited English proficient allotment for the 2026‑2027 fiscal year, no local school administrative unit with an average daily membership of 20,000 or fewer students for the 2026‑2027 school year shall receive a negative adjustment in excess of fifty thousand dollars ($50,000) when compared to the allocation received during the 2025‑2026 fiscal year from that allotment.

**Fact:** Repeals the earlier session-law provision (S.L. 2007-323, s. 7.9(a)).

> SECTION 7.3.(d) Subsection (a) of Section 7.9 of S.L. 2007‑323 is repealed.

### A31 Manual, PRC 0054

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 95 (printed 89).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Eligibility and distribution.

> Public school units with students who are identified as having limited
> English proficiency per the November headcount report in the
> previous year.
> Funds are distributed based on the average number of students in the
> past three years who have limited English proficiency

**Fact:** Uses, no transfer out, 2026-27 loss limit.

> Funds allotted for Limited English Proficiency must be expended only for classroom
> teachers, teacher assistants, tutors, textbooks, classroom materials / instructional supplies /
> equipment, transportation costs, and staff development needed to serve limited English
> proficient students.
> No Funds shall be transferred out of this category.
> For the FY 2026-27 school year, no LEA that has an average daily membership of 20,000 or
> fewer students shall receive more than $50,000 less than the amount received in this
> allotment in FY 2025-26.

### A32 DPI FY 2026-27 State Initial Allotments FAQ

Type: agency document. DPI Financial and Business Services, July 22, 2026.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/fy26-27-initial-allotment-faqpdf/download?attachment

Accessed: 2026-12-23

- File: a-dpi-fy27-allotment-faq.txt

**Fact:** LEP concentration factor removed; loss limit.

> SB257 streamlined the LEP formula (PRC 0054), removing the concentration factor
> from the formula and providing a funding provision that any local school administrative
> unit with an ADM of 20,000 or less shall not decrease more than $50,000 compared to
> their fiscal year 2025-26 allotment.

**Fact:** Benefit rates.

> Per SB257, Session Law 2026-41, the FY2026-27 retirement rate is 26.10% and the
> maximum annual employer contribution for the state health plan is $8,925.

**Fact:** Initial allotments funded at 100%.

> All initial allotments were funded at 100% per the formula and funds available.

**Fact:** Reversion and carryforward.

> All State funds are reverted as of June 30, 2026 each year. State carryforward is
> reallotted annually once OSBM authorizes release of these funds.

### A33 G.S. 115C-105.25(b)(10a), LEP transfer limit

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-105.25.html

Accessed: 2026-12-23

- File: a-gs-115c-105.25.txt

**Fact:** No transfers out.

> (10a) No funds shall be transferred out of the limited English proficiency allotment category.


## 3i. At-risk student services and alternative schools (PRC 0069)

### A34 Manual, PRC 0069

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 42-43 (printed 36-37). The quoted formula has no statute behind it in the manual header other than Article 8C and session laws.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Purpose and supplanting rule.

> Provides funding to identify students likely to drop out and to provide
> special alternative instructional programs for these at-risk students.
> Also provides funding for summer school instruction and
> transportation, remediation, alcohol and drug prevention, early
> intervention, safe schools, and preschool screening. These funds may
> not be used to supplant dropout prevention programs funded from
> other state or federal sources.

**Fact:** Formula: school safety officer, treatment programs, 50% poverty, 50% ADM, minimum.

> Each LEA is allotted dollars for a School Safety Officer (SSO) based
> on the number of high schools, which are not virtual, in the LEA that
> receive a principal allotment. For the purpose of this allotment, a
> high school is defined as any school which contains Grades 9 and 10
> or grade 12. Funds are then allotted for students in treatment
> programs in accordance with SL 1987-863. Fifty percent of the
> remaining funds are distributed based on the number of poverty
> children per the Title I Low Income poverty data. The remaining
> funds are distributed based on allotted ADM. Each LEA receives a
> minimum of the dollar equivalent of two teachers and two
> instructional support personnel (including benefits). No funds will be
> allotted on a competitive grant basis.

**Fact:** Priority uses.

> The priority uses of the funds appropriated in this category shall be to:
> provide instructional positions or instructional support positions and/or professional
> development;
> b) c) provide intensive in-school and/or after-school remediation; and
> purchase diagnostic software and progress monitoring tools. (SL 2005-276, Section 7.61

**Fact:** Transfers and carryover to August 31.

> Funds can be transferred without restrictions.
> Unexpended funds as of June 30 will be reallocated under PRC 0069 and will remain
> available for expenditure through August 31st. Balances from carryover funds remaining
> after August 31st will be reduced from the allotment. Reallocation of funds is contingent
> upon State Budget Office approval.

### A35 FY27 formulas, at-risk

Type: agency document. DPI, 2026-27 State Initial Allotment Formulas.

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialstateformulaswebxlsx/download?attachment

Accessed: 2026-12-23

- File: dpi-fy27-initial-state-formulas.txt

**Fact:** Funding factors and minimum.

> At-Risk Student Services (PRC 0069) | Each LEA receives the dollar equivalent of one resource officer ($95,140) per high school. Of the remaining funds, 50% is distributed based on ADM ($108.02 per ADM) and 50% is distributed based on number of poverty children, per the federal Title 1 Low Income poverty data ($536.40) per child in poverty). Each LEA receives a minimum of the dollar equivalent of two teachers and two instructional support personnel ($358,178).


## 3j. Disadvantaged student supplemental funding (PRC 0024)

### A36 G.S. 115C-472.24

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-472.24.html

Accessed: 2026-12-23

- File: a-gs-115c-472.24.txt

**Fact:** Permitted uses, (a).

> (a) To the extent funds are made available for this purpose, funds appropriated for disadvantaged student supplemental funding shall be used, consistent with the policies and procedures adopted by the State Board of Education, only to do the following:
> (1) Provide instructional positions or instructional support positions.
> (2) Provide professional development.
> (3) Provide intensive in-school or after-school remediation, or both.
> (4) Purchase diagnostic software and progress-monitoring tools.
> (5) Provide funds for teacher bonuses and supplements.

**Fact:** Formula ratios and 2005-06 units, (b).

> (b) Disadvantaged student supplemental funding (DSSF) shall be allotted to a local school administrative unit based on (i) the unit's eligible DSSF population and (ii) the difference between a teacher-to-student ratio of 1:21 and the following teacher-to-student ratios:
> (1) For counties with wealth greater than ninety percent (90%) of the statewide average, a ratio of 1:19.9.
> (2) For counties with wealth not less than eighty percent (80%) and not greater than ninety percent (90%) of the statewide average, a ratio of 1:19.4.
> (3) For counties with wealth less than eighty percent (80%) of the statewide average, a ratio of 1:19.1.
> (4) For local school administrative units that received DSSF funds in fiscal year 2005-2006, a ratio of 1:16. These local school administrative units shall receive no less than the DSSF amount allotted in fiscal year 2006-2007.
> For the purpose of this subsection, wealth shall be calculated under the low-wealth supplemental formula as provided for in this Article.

**Fact:** One-year hold-harmless when wealth rises, (c).

> (c) If a local school administrative unit's wealth increases to a level that adversely affects the unit's disadvantaged student supplemental funding (DSSF) allotment ratio, the DSSF allotment for that unit shall be maintained at the prior year level for one additional fiscal year.

### A37 Manual, PRC 0024

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 79-80 (printed 73-74).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Three steps of the calculation.

> Step 1: Use the average statewide (K-12) teacher-to-student
> classroom teacher allotment for the Fundable Disadvantaged
> Population which is 1:21.
> Step 2: The targeted allotment ratios for the Fundable Disadvantaged
> Population are:
> • If low wealth % (per low wealth supplemental funding
> formula) is > 90%, one teacher per 19.9 students
> • If low wealth % is > = 80% but < = 90%, one teacher
> per 19.4 students.
> • If low wealth % is < 80%, one teacher per 19.1
> students.
> • If an LEA received DSSF funds in FY 2005-06, one
> teacher per 16 students. These 16 LEAs will not
> receive less funding than they received in FY 2006-07.
> Step 3: Convert the teaching positions to dollars by using the state
> average teacher salary (including benefits).

**Fact:** 35% cap on bonuses and supplements.

> Provide funds for teacher bonuses and supplements. The State Board of Education has
> established that a maximum of 35% of the funds may be used for this purpose.

**Fact:** Nonsupplant rule in policy (the statute section quoted above has none).

> Non-supplant Requirement: A local education agency receiving funds shall use the funds to
> supplement, not supplant, local current expense funds. The State Board of Education shall
> not allocate funds under this section to a county found to have used these funds to supplant
> local, per-student current expense funds. The SBE shall make a finding that a county has
> used these funds to supplant local current expense funds in the prior year, or the year for
> which the most recent data are available, if:
> a) The current expense appropriation per student of the county for the current year is less
> than ninety-five percent (95%) of the average of the local current expense appropriations
> per student for the three prior fiscal years; and
> b) The county cannot show:
> i) that it has remedied the deficiency in funding or
> ii) that extraordinary circumstances caused the county to supplant local current expense
> funds with funds allocated under this section.

**Fact:** Pooling expectation.

> Pooling of Additional State Funding: LEAs receiving funding should use, at a minimum,
> increases in their categorical allotments (such as low wealth supplemental funding, small
> county supplemental funding, and at-risk funding) to pool resources to supplement the
> Disadvantaged Student Supplemental Funding to address teacher retention and student
> performance improvements.

**Fact:** Transfers.

> Funds can be transferred without restrictions by submitting an ABC Transfer Form in the
> Allotment System.

### A38 PED 2016, DSSF population and 16 pilot districts

Type: agency document. PED Report No. 2016-11, printed page 36. Secondary to the Board policy for how the "fundable disadvantaged population" is computed; may be out of date.

URL: https://sites.ncleg.gov/ped/wp-content/uploads/sites/11/2022/07/K12_Report.pdf

Accessed: 2026-12-23

- File: a-ped-2016-11-k12.txt

**Fact:** The 16 pilot districts.

> 45 The 16 school districts were Edgecombe, Franklin, Halifax, Hertford, Hoke, Hyde, Lexington City, Montgomery, Northampton,
> Pasquotank, Robeson, Thomasville City, Vance, Warren, Washington, and Weldon City.

**Fact:** Fundable disadvantaged population is computed, not counted (as of 2016).

> 46 The fundable disadvantaged student population is not a true headcount of disadvantaged students. Instead, it is calculated by
> multiplying an LEA’s ADM by the statewide five-year average of students below grade level percentage minus an LEA’s percentage of
> relative disadvantage from the state mean.


## 3k. Low-wealth county supplemental funding (PRC 0031)

### A39 G.S. 115C-472.22

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date. Subsection (a) is amended by S.L. 2026-41, section 7.4(x), and (d)-(d1) by section 7.5 (following entries).

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-472.22.html

Accessed: 2026-12-23

- File: a-gs-115c-472.22.txt

**Fact:** Uses, (a), pre-amendment wording.

> (a) Use of Funds for Supplemental Funding. - To the extent funds are made available for this purpose, all funds received pursuant to this section shall be used only (i) to provide instructional positions, instructional support positions, teacher assistant positions, clerical positions, school computer technicians, instructional supplies and equipment, staff development, and textbooks and digital resources and (ii) for salary supplements for instructional personnel and instructional support personnel. Local boards of education are encouraged to use at least twenty-five percent (25%) of the funds received pursuant to this section to improve the academic performance of children who are performing at Level I or II on either reading or mathematics end-of-grade tests in grades three through eight.

**Fact:** Revenue availability definitions, (b)(1)-(5).

> (b) Definitions. - As used in this section, the following definitions apply:
> (1) Anticipated county property tax revenue availability. - The county-adjusted property tax base multiplied by the effective State average tax rate.
> (2) Anticipated State average revenue availability per student. - The sum of all anticipated total county revenue availability divided by the average daily membership for the State.
> (3) Anticipated total county revenue availability. - The sum of the following:
> a. Anticipated county property tax revenue availability.
> b. Local sales and use taxes received by the county that are levied under Chapter 1096 of the 1967 Session Laws or under Subchapter VIII of Chapter 105 of the General Statutes.
> c. Fines and forfeitures deposited in the county school fund for the most recent year for which data are available.
> (4) Anticipated total county revenue availability per student. - The anticipated total county revenue availability for the county divided by the average daily membership of the county.
> (5) Average daily membership. - Average daily membership as defined in the North Carolina Public Schools Allotment Policy Manual adopted by the State Board of Education. If a county contains only part of a local school administrative unit, the average daily membership of that county includes all students who reside within the county and attend that local school administrative unit.

**Fact:** County-adjusted property tax base and per square mile, (b)(6)-(7).

> (6) County-adjusted property tax base. - Computed as follows:
> a. Subtract the present-use value of agricultural land, horticultural land, and forestland in the county, as defined in G.S. 105-277.2, from the total assessed real property valuation of the county.
> b. Adjust the resulting amount by multiplying by a weighted average of the three most recent annual sales assessment ratio studies.
> c. Add to the resulting amount the following:
> 1. Present-use value of agricultural land, horticultural land, and forestland, as defined in G.S. 105-277.2.
> 2. Value of property of public service companies, determined in accordance with Article 23 of Chapter 105 of the General Statutes.
> 3. Personal property value for the county.
> (7) County-adjusted property tax base per square mile. - The county-adjusted property tax base divided by the number of square miles of land area in the county.

**Fact:** County wealth weights 0.5 income, 0.4 revenue per student, 0.1 tax base density, (b)(8).

> (8) County wealth as a percentage of State average wealth. - Computed as follows:
> a. Compute the percentage that the county per capita income is of the State per capita income and weight the resulting percentage by a factor of five-tenths.
> b. Compute the percentage that the anticipated total county revenue availability per student is of the anticipated State average revenue availability per student and weight the resulting percentage by a factor of four-tenths.
> c. Compute the percentage that the county-adjusted property tax base per square mile is of the State-adjusted property tax base per square mile and weight the resulting percentage by a factor of one-tenth.
> d. Add the three weighted percentages to derive the county wealth as a percentage of the State average wealth.

**Fact:** Other definitions including effective tax rates, per capita income and supplant, (b)(9)-(17).

> (9) Effective county tax rate. - The actual county tax rate multiplied by a weighted average of the three most recent annual sales assessment ratio studies.
> (10) Effective State average tax rate. - The average of effective county tax rates for all counties.
> (11) Local current expense funds. - The most recent county current expense appropriations to public schools, as reported by local boards of education in the audit report filed with the Secretary of the Local Government Commission pursuant to G.S. 115C-447.
> (12) Per capita income. - The average for the most recent three years for which data are available of the per capita income according to the most recent report of the United States Department of Commerce, Bureau of Economic Analysis, including any reported modifications for prior years as outlined in the most recent report.
> (13) Sales assessment ratio studies. - Sales assessment ratio studies performed by the Department of Revenue under G.S. 105-289(h).
> (14) State average adjusted property tax base per square mile. - The sum of the county-adjusted property tax bases for all counties divided by the number of square miles of land area in the State.
> (15) State average current expense appropriations per student. - The most recent State total of county current expense appropriations to public schools, as reported by local boards of education in the audit report filed with the Secretary of the Local Government Commission pursuant to G.S. 115C-447.
> (16) Supplant. - To decrease local per student current expense appropriations from one fiscal year to the next fiscal year.
> (17) Weighted average of the three most recent annual sales assessment ratio studies. - The weighted average of the three most recent annual sales assessment ratio studies in the most recent years for which county current expense appropriations and adjusted property tax valuations are available. If real property in a county has been revalued one year prior to the most recent sales assessment ratio study, a weighted average of the two most recent sales assessment ratios shall be used. If property has been revalued the year of the most recent sales assessment ratio study, the sales assessment ratio for the year of revaluation shall be used.

**Fact:** Eligibility below 100% of State average wealth, (c).

> (c) Eligibility for Funds. - Except as provided in subsection (g) of this section, the State Board of Education shall allocate these funds to local school administrative units located in whole or in part in counties in which the county wealth as a percentage of the State average wealth is less than one hundred percent (100%).

**Fact:** Allocation and proration, (d).

> (d) Allocation of Funds. - Except as provided in subsection (f) of this section, the amount received per average daily membership for a county shall be the difference between the State average current expense appropriations per student and the current expense appropriations per student that the county could provide given the county's wealth and an average effort to fund public schools. To derive the current expense appropriations per student that the county could be able to provide given the county's wealth and an average effort to fund public schools, multiply the county's wealth as a percentage of State average wealth by the State average current expense appropriations per student. The funds for the local school administrative units located in whole or in part in the county shall be allocated to each local school administrative unit located in whole or in part in the county based on the average daily membership of the county's students in the school units. If the funds appropriated for supplemental funding are not adequate to fund the formula fully, each local school administrative unit shall receive a pro rata share of the funds appropriated for supplemental funding.

**Fact:** Not an adequacy measure, (e).

> (e) Formula for Distribution of Supplemental Funding Pursuant to this Section Only. - The formula in this section is solely a basis for distribution of supplemental funding for low-wealth counties and is not intended to reflect any measure of the adequacy of the educational program or funding for public schools. The formula is also not intended to reflect any commitment by the General Assembly to appropriate any additional supplemental funds for low-wealth counties.

**Fact:** Minimum effort, (f).

> (f) Minimum Effort Required. - A county shall receive full funding under this section if the county (i) maintains an effective county tax rate that is at least one hundred percent (100%) of the effective State average tax rate in the most recent year for which data are available or (ii) maintains a county appropriation per student to the school local current expense fund of at least one hundred percent (100%) of the current expense appropriations per student to the school local current expense fund that the county could provide given the county's wealth and an average effort to fund public schools. A county that maintains a county appropriation per student to the school local current expense fund of less than one hundred percent (100%) of the current expense appropriations per student to the school local current expense fund that the county could provide given the county's wealth and an average effort to fund public schools shall receive funding under this section at the same percentage that the county's appropriation per student to the school local current expense fund is of the current expense appropriations per student to the school local current expense fund that the county could provide given the county's wealth and an average effort to fund public schools.
> (g)

**Fact:** Nonsupplant, (g).

> (g) Nonsupplant Requirement. - A county in which a local school administrative unit receives funds under this section shall use the funds to supplement local current expense funds and shall not supplant local current expense funds. The State Board of Education shall not allocate funds under this section to a county found to have used these funds to supplant local per student current expense funds. The State Board of Education shall make a finding that a county has used these funds to supplant local current expense funds in the prior year, or the year for which the most recent data are available, if all of the following criteria apply:
> (1) The current expense appropriations per student of the county for the current year is less than ninety-five percent (95%) of the average of local current expense appropriations per student for the three prior fiscal years.
> (2) The county cannot show (i) that it has remedied the deficiency in funding or (ii) that extraordinary circumstances caused the county to supplant local current expense funds with funds allocated under this section.
> The State Board of Education shall adopt rules to implement the requirements of this subsection.

**Fact:** Armed Forces base counties, (h).

> (h) Counties Containing a Base of the Armed Forces. - Notwithstanding any other provision of this section, counties containing a base of the Armed Forces of the United States that have an average daily membership of more than 17,000 students shall receive whichever is the higher amount in each fiscal year as follows: either the amount of supplemental funding the county received as a low-wealth county in the 2012-2013 fiscal year or the amount of supplemental funding the county is eligible to receive as a low-wealth county pursuant to the formula for distribution of supplemental funding under the other provisions of this section.

**Fact:** EVAAS use, (i), and reporting, (j).

> (i) Funds for EVAAS Data. - Notwithstanding the requirements of subsection (a) of this section, local school administrative units may utilize funds allocated under this section to purchase services that allow for extraction of data from the Education Value-Added Assessment System (EVAAS).
> (j) Reports. - The State Board of Education shall report to the Fiscal Research Division prior to May 15 of each year if it determines that counties have supplanted funds.

### A40 S.L. 2026-41, sections 7.4(x) and 7.5

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** Uses changed from textbooks to instructional materials.

> SECTION 7.4.(x) G.S. 115C‑472.22(a) reads as rewritten:
> "(a) Use of Funds for Supplemental Funding. – To the extent funds are made available for this purpose, all funds received pursuant to this section shall be used only (i) to provide instructional positions, instructional support positions, teacher assistant positions, clerical positions, school computer technicians, instructional supplies and equipment, staff development, and textbooks and digital resources instructional materials and supplementary materials and (ii) for salary supplements for instructional personnel and instructional support personnel. Local boards of education are encouraged to use at least twenty‑five percent (25%) of the funds received pursuant to this section to improve the academic performance of children who are performing at Level I or II on either reading or mathematics end‑of‑grade tests in grades three through eight."

**Fact:** New (d1): 30% limits on annual change and on the first year of ineligibility.

> (d1) Limitation on Annual Allocation Changes. – After identifying county eligibility to receive funds pursuant to this section and determining the amounts to be allocated to each county, the following shall apply:
> (1) If a county that is determined to be eligible was ineligible during the prior school year, the county shall receive the full amount calculated by the Department pursuant to subsection (d) of this section.
> (2) If a county were to be ineligible to receive funds allocated pursuant to this section after being allocated funds during the prior school year, the following shall apply:
> a. For the first school year that a county is ineligible to receive funds pursuant to this section, the county shall only receive a reduction in allocation of thirty percent (30%) for that year when compared to the prior school year.

**Fact:** Appropriation capped at the 2026-27 level from 2027-28.

> SECTION 7.5.(b) Beginning with the 2027‑2028 fiscal year, the Department of Public Instruction shall calculate and allocate supplemental funding for low‑wealth counties pursuant to G.S. 115C‑472.22, as amended by this act, using an amount of funds not to exceed the amount of funds appropriated for that purpose in the 2026‑2027 fiscal year. This limitation shall not apply to additional funds appropriated by the General Assembly for salary and benefit increases.

**Fact:** Effective date.

> SECTION 7.5.(c) This section is effective when it becomes law and applies to allocations of low‑wealth supplemental funds beginning with the 2027‑2028 school year.

### A41 Manual, PRC 0031

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 99-102 (printed 93-96). Parts of this policy text differ from the statute; see Conflicts.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Data date.

> All data used for this formula will be the most recent data as of
> January 15 of the preceding fiscal year of the allotment.

**Fact:** Weights as stated in policy.

> 40% Anticipated Total County Revenue as a percentage of the State Average
> Anticipated State Revenue [see Step 1(b)(i)].
> ii) 10% Tax Base per Square Mile as a percentage of the State Average Tax Base per
> Square Mile [see Step 1(b)(ii)].
> iii) Combine the formula weights revenue/property as 50% of the calculation.
> iv) 50% A County’s average per capita income as a percentage of the State average per
> capita income [see Step 1(b)(iii)].

**Fact:** Minimum effort as stated in policy.

> If the county’s Effective Tax Rate is higher than the state Average
> Effective Tax Rate, the county is fundable at 100% of the funding as calculated in the
> formula.

**Fact:** Proration for insufficient effort.

> A county will be funded at a percentage of the calculated funding in the formula if the
> county is eligible for funding and does not meet the two criteria outlined above. A
> county’s funding will be based on the percentage a county is contributing to public
> schools as compared to what the county could contribute based on the county’s
> wealth and an average state effort.

**Fact:** Amount calculation as stated in policy.

> The difference between the county’s Appropriation per student and State Average
> Local Appropriation (including supplemental taxes) per student is multiplied by the
> county’s ADM for a total allotment per formula.
> ii) If the county does not meet the minimum effort as described in Step 3, their allotment
> is prorated based on the effort they are maintaining.
> iii) The total for all counties is prorated to the appropriated funds.

**Fact:** Permitted expenditures.

> Funds allotted for a Low Wealth Supplement must be expended only for:
> a) Instructional positions
> b) Substitutes
> c) Instructional support positions
> d) Teacher assistant positions
> e) Clerical positions
> f) Overtime pay
> g) Instructional equipment
> h) Instructional supplies and materials
> i) Staff development
> j) Fringe benefits
> k) Textbooks and digital resources
> l) Supplements for instructional personnel and instructional support personnel as defined in
> the Uniform Chart of Accounts.

**Fact:** Nonsupplant waiver.

> The State Board of Education will consider requests from LEAs to waive the non-supplant
> requirement as outlined in the legislated low wealth and small county supplemental funding
> formula only under the following conditions:
> a) The county can show:
> i) that it has remedied the deficiency in funding, or
> ii) that extraordinary circumstances caused the county to supplant local expense funds
> with funds allocated under this section.
> b) Examples include:
> i) Closing/merging schools within an LEA.
> ii) Loss of federal Impact Aid funds.
> iii) Significant change in the demand for county resources due to state/federal unfunded
> mandates, natural disaster, or other emergency.

**Fact:** Base counties, including exemption from nonsupplant.

> A county containing a base of the Armed Forces of the United States that has an average
> daily membership of more than 17,000 students shall receive whichever is the higher amount
> in each fiscal year as follows: either the same amount of supplemental funding the county
> 6) received as a low-wealth county in the 2012-2013 fiscal year, or the amount of supplemental
> funding the county is eligible to receive as a low-wealth county pursuant to the formula. This
> provision also exempts the county from the non-supplant requirement.

**Fact:** Transfers.

> Funds may be transferred with no restrictions by submitting ABC Transfer Form in the
> Allotment System.

### A42 DPI Highlights 2026, low wealth

Type: agency document. DPI, March 2026. PDF page 22 (printed 19).

URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment

Accessed: 2026-12-23

- File: a-dpi-highlights-2026.txt

**Fact:** 68 counties (78 LEAs) eligible in 2025-26.

> There are 68 counties (78 LEAs) eligible for Low Wealth Supplemental Funding in
> 2025-26.

**Fact:** Base-county provision.

> Onslow, Cumberland and Wayne counties meet the eligibility for consideration of this
> provision.


## 3l. Small county supplemental funding (PRC 0019)

### A43 G.S. 115C-472.23

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-472.23.html

Accessed: 2026-12-23

- File: a-gs-115c-472.23.txt

**Fact:** Schedule by allotted ADM.

> (a) Allotment Schedule. - Except as otherwise provided in subsection (c) of this section, each eligible county school administrative unit shall receive a dollar allotment according to the following schedule, on the basis of allotted ADM for the county school administrative unit, to the extent funds are made available for this purpose:
> Allotted ADM Small County Allotment
> 0-1,300 $1,820,000
> 1,301-1,700 $1,774,700
> 1,701-2,000 $1,729,400
> 2,001-2,300 $1,684,100
> 2,301-2,600 $1,638,800
> 2,601-2,800 $1,593,500
> 2,801-3,300 $1,548,200

**Fact:** Five-year phase-out; 20% limit; no in-year ADM adjustment.

> (b) Phase-Out Provision. - If a local school administrative unit becomes ineligible for funding under the schedule in subsection (a) of this section, funding for that unit shall be phased out over a five-year period. Funding for such local school administrative units shall be reduced in equal increments in each of the five years after the unit becomes ineligible. Funding shall be eliminated in the fifth fiscal year after the school administrative unit becomes ineligible. Allotments for eligible local school administrative units under this subsection shall not be reduced in any fiscal year by more than twenty percent (20%) of the amount received during the fiscal year when the local school administrative unit became ineligible to receive funds under this section. Eligibility for funding is based on the allotted average daily membership of the unit. The initial allocation is based on the allotted average daily membership of the unit and shall not be adjusted for current year actual average daily membership.

**Fact:** Nonsupplant.

> (c) Nonsupplant Requirement. - A county in which a local school administrative unit receives funds under this section shall use the funds to supplement local current expense funds and shall not supplant local current expense funds. The State Board of Education shall not allocate funds under this section to a county found to have used these funds to supplant local per student current expense funds. The State Board of Education shall make a finding that a county has used these funds to supplant local current expense funds in the prior year or the year for which the most recent data are available, if all of the following criteria apply:
> (1) The current expense appropriation per student of the county for the current year is less than ninety-five percent (95%) of the average of local current expense appropriation per student for the three prior fiscal years.
> (2) The county cannot show (i) that it has remedied the deficiency in funding or (ii) that extraordinary circumstances caused the county to supplant local current expense funds with funds allocated under this section.
> The State Board of Education shall adopt rules to implement the requirements of this subsection.

**Fact:** Encouraged use.

> (e) Use of Funds. - Local boards of education are encouraged to use at least twenty percent (20%) of the funds they receive pursuant to this section to improve the academic performance of children who are performing at Level I or II on either reading or mathematics end-of-grade tests in grades three through eight.

### A44 Manual, PRC 0019

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 129-130 (printed 123-124). The header cites G.S. 115C-472.18; the current section is 115C-472.23.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Phase-out wording; the 20% limit is measured differently from the statute.

> This is a Phase-Out Provision. If a local school administrative unit becomes ineligible for
> funding, funding for that unit shall be phased out over a five-year period. Funding for such
> local administrative units shall be reduced in equal increments in each of the five years after
> the local administrative unit becomes ineligible. Funding shall be eliminated in the fifth fiscal
> year after the local administrative unit becomes ineligible. Allotments for eligible local
> school administrative units shall not be reduced by more than (20%) of the amount received
> in the current fiscal year.

**Fact:** Uses and capital exclusion.

> Funds allotted for small school systems may be used for any type of expenditure eligible
> from State fund allotments (excluding central office administration); however, based on
> N.C. GS 115C-408(b), these funds are not available for capital construction projects.

**Fact:** Plant operation contract.

> An amount not to exceed ten thousand dollars ($10,000) may be used to pay towards the
> plant operation contract cost charged by the Department of Public Instruction for
> services.

### A45 DPI Highlights 2026, small county

Type: agency document. DPI, March 2026. PDF page 26 (printed 23).

URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment

Accessed: 2026-12-23

- File: a-dpi-highlights-2026.txt

**Fact:** County units only; DPI here says phase-out over 4 years (statute says five).

> North Carolina provides supplemental funding to those county school
> districts with an average daily membership (ADM) less than 3,300. City
> School Districts are not eligible for this funding. If a school district becomes
> ineligible due to an ADM greater than 3,300, the funding will be phased out
> over 4 years.

**Fact:** 30 county units eligible in 2025-26.

> In 2025-26, 30 county school districts were eligible for funding.


## 3m. Supplemental funds for teacher compensation (PRC 0071)

### A46 S.L. 2026-41, section 7A.5

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026. One-year authority for 2026-27.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** Use and local discretion; individual cap.

> SECTION 7A.5.(a) Use of Funds. – For the 2026‑2027 fiscal year, except as provided in subsection (g) of this section, the State Board of Education shall allocate funds pursuant to this section to eligible local school administrative units to provide salary supplements to teachers and qualifying school administrators in those units. Allocation of salary supplements among teachers and qualifying school administrators within each eligible local school administrative unit, including whether a teacher or qualifying school administrator receives a salary supplement and the amount of the supplement provided to that person, shall be determined in the discretion of the local board of education of the eligible unit, except that no individual salary supplement shall exceed the per teacher funding amount awarded to that unit pursuant to subdivision (4) of subsection (c) of this section.

**Fact:** Definitions: adjusted market value, composite value weights 65/25/10, factors, eligible county under $80 billion, maintenance of effort, supplant factor.

> SECTION 7A.5.(b) Definitions. – As used in this section, the following definitions shall apply:
> (1) Adjusted market value of taxable real property. – A county's assessed taxable real property value, using the latest available data published by the Department of Revenue, divided by the county's sales assessment ratio determined under G.S. 105‑289(h).
> (2) Composite value. – For each eligible county, the sum of the following:
> a. The taxable real property factor multiplied by sixty‑five percent (65%).
> b. The median household income factor multiplied by twenty‑five percent (25%).
> c. The effective tax rate factor multiplied by ten percent (10%).
> (3) County allocation factor. – For each eligible county, the supplement factor for that county divided by the sum of all supplement factors for the State.
> (4) Effective tax rate. – The actual county tax rate multiplied by the most recent annual sales assessment ratio for that county.
> (5) Effective tax rate factor. – For each eligible county, the effective tax rate for that county divided by the median effective tax rate in the State.
> (6) Eligible county. – A county that has an adjusted market value of taxable real property of less than eighty billion dollars ($80,000,000,000).
> (7) Eligible local school administrative unit. – A local school administrative unit located in whole or in part in an eligible county.
> (8) Eligible school. – A public school that is located in an eligible county and governed by a local school administrative unit.
> (9) Maintenance of effort amount. – For each local school administrative unit for the 2026‑2027 fiscal year, the supplant factor multiplied by the total State and non‑State funds expended for salaries for teachers from the fiscal year for which the most recent salary data are available.
> (10) Median household income. – A county's median household income for the most recent 12 months for which data are available, as that term is used in G.S. 143B‑437.08.
> (11) Median household income factor. – For each eligible county, the median household income in the State divided by the median household income for that county.
> (12) Non‑State funds. – Any funds held by a local school administrative unit, other than nonrecurring federal funds received as a result of legislation enacted by Congress in response to COVID‑19, that are not State funds.
> (13) Qualifying school administrator. – Any of the following:
> a. Assistant principals paid pursuant to G.S. 115C‑285(a)(8).
> b. Principals paid pursuant to G.S. 115C‑285(a)(8a).
> (14) Supplant factor. – For each local school administrative unit for the 2026‑2027 fiscal year, the total non‑State funds expended for salary supplements for teachers in the 2020‑2021 fiscal year divided by the total State and non‑State funds expended for salaries for teachers in the 2020‑2021 fiscal year.
> (15) Supplement factor. – For each eligible county, the composite value multiplied by the number of State‑funded teachers employed in a school in the county that is governed by a local school administrative unit.
> (16) Taxable real property factor. – For each eligible county, the median adjusted market value of taxable real property in the State divided by the adjusted market value of taxable real property for that county.
> (17) Teacher. – Teachers and instructional support personnel.

**Fact:** Allocation steps and $5,000 per teacher cap.

> SECTION 7A.5.(c) Allocation of Funds. – The State Board of Education shall allocate funds for salary supplements to eligible local school administrative units according to the following procedure:
> (1) County allocation. – For each eligible county, the State Board shall determine a county allocation by multiplying the county allocation factor for that county by the funding amount appropriated pursuant to this section for the 2026‑2027 fiscal year.
> (2) Per teacher funding amount. – For each eligible county, the State Board shall determine a per teacher funding amount by dividing the county allocation amounts determined pursuant to subdivision (1) of this subsection by the total number of State‑funded teachers employed in all eligible schools in that county.
> (3) Unit funding amount. – For each eligible local school administrative unit, the State Board shall determine the funding amount for that unit based on the per teacher funding amount or amounts for the eligible county or counties where the unit is located. For each county with an eligible school governed by the unit, the State Board shall multiply the applicable per teacher funding amount for that county determined pursuant to subdivision (2) of this subsection by the number of State‑funded teachers employed in the eligible school in that county. If the unit is located in multiple eligible counties, the State Board shall aggregate those amounts.
> (4) Allocation and funding cap. – The State Board shall allocate the amount determined pursuant to subdivision (3) of this subsection to each eligible local school administrative unit for the 2026‑2027 fiscal year, up to a maximum of five thousand dollars ($5,000) per State‑funded teacher.

**Fact:** Charter schools.

> SECTION 7A.5.(d) Charter Schools. – Funds appropriated to the Department of Public Instruction pursuant to this section shall be subject to the allocation of funds for charter schools described in G.S. 115C‑218.105. The General Assembly encourages charter schools receiving funds pursuant to this section to provide salary supplements to teachers and qualifying school administrators in the charter school in accordance with the requirements of this section.

**Fact:** Not an adequacy measure.

> SECTION 7A.5.(e) Formula for Distribution of Supplemental Funding Pursuant to this Section Only. – The formula in this section is solely a basis for distribution of supplemental funding to eligible local school administrative units and is not intended to reflect any measure of the adequacy of the educational program or funding for public schools. The formula is also not intended to reflect any commitment by the General Assembly to appropriate any additional supplemental funds for eligible local school administrative units.

**Fact:** Nonsupplant at 95% and enforcement.

> SECTION 7A.5.(f) Nonsupplant Requirement. – A local school administrative unit that receives funds under this section shall use those funds to supplement non‑State funds provided for salary supplements for teachers and qualifying school administrators and shall not use any State funds, including funds received under this section, Section 7A.4 of S.L. 2023‑134, or Section 7A.12 of S.L. 2021‑180, to supplant non‑State funds provided for salary supplements for teachers and qualifying school administrators. For purposes of this section, a local school administrative unit has supplanted non‑State funds if the State Board finds that the amount of non‑State funds expended by the unit for salary supplements was less than ninety‑five percent (95%) of the maintenance of effort amount for the local school administrative unit.
> SECTION 7A.5.(g) Nonsupplant Enforcement. – The State Board of Education shall not allocate any funds under this section to a local school administrative unit if it determines that the unit has supplanted non‑State funds in violation of subsection (f) of this section.

**Fact:** Future eligibility.

> SECTION 7A.5.(h) Future Eligibility for Funds. – It is the intent of the General Assembly to revisit eligibility to receive supplemental funds for teacher compensation in future fiscal years, as necessary, in order to support local school administrative units with the most need.

### A47 Manual, PRC 0071

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 133-135 (printed 127-129). The manual statutory references stop at S.L. 2024-39, and its supplant consequence differs in wording from S.L. 2026-41.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Teacher count date and multi-unit counties.

> Per teacher funding cap: The allocation by LEAs shall not exceed $5,000 per
> State funded teacher and instructional support. Determine a per-teacher funding
> amount by dividing the county allocation amounts by the total number of State
> funded teachers and instructional support, employed in 5th pay period of the prior
> year, in all eligible LEAs in that county. The county allocation shall be adjusted to
> ensure that the per teacher allocation does not exceed the cap.
> For counties that have multiple LEAs within its borders, the allocation of the
> county shall be distributed to the LEAs based on the total number of State funded
> teachers and instructional support, employed in 5th pay period of the prior year.
> For LEAs that cross county lines, the allocation shall be determined based on the
> LEA in which the majority of the students are located.

**Fact:** Charter, lab and regional schools.

> Charter schools, lab schools, and regional schools located in eligible counties shall
> receive a per pupil share in their respective PRCs.

**Fact:** Consequence of supplanting.

> In the event a LEA has supplanted non-State funds and has not remedied the deficiency,
> the LEA shall receive no allocation in the next fiscal year.


## 4. Table allotments

### A48 Manual, central office administration (PRC 0002)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 51-52 (printed 45-46). Type: dollar.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Type and use restriction.

> Funds cannot be expended for any of the above personnel outside
> of this allotment category.

**Fact:** Basis: frozen at FY 2001-02 level, adjusted for legislated changes.

> Freeze local school administration units (LEAs) allotments at the
> FY 2001-02 allotment level.
> 2) Adjust allotments by the net effect of other legislative changes
> (such as, legislative increases or benefit changes) and the
> reduction for charter school reserve.

### A49 G.S. 115C-105.25(b)(3), central office transfers

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-105.25.html

Accessed: 2026-12-23

- File: a-gs-115c-105.25.txt

**Fact:** No transfers in.

> (3) No funds shall be transferred into the central office administration allotment category.

### A50 FY27 formulas, table allotments

Type: agency document. DPI, 2026-27 State Initial Allotment Formulas. Basis for central office, noninstructional, CTE, gifted, transportation, classroom materials, instructional materials, driver training and technology.

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialstateformulaswebxlsx/download?attachment

Accessed: 2026-12-23

- File: dpi-fy27-initial-state-formulas.txt

**Fact:** Central office.

> Central Office Administration (PRC 0002) | Increase by LEA from 2025-26 Initial Allotments is 4.66%

**Fact:** Noninstructional support, per ADM (dollar).

> Noninstructional Support Personnel (PRC 0003) | $354.87 per ADM.

**Fact:** CTE months and program support.

> Career Technical Ed. - MOE (PRC 0013) | Base of 50 Months of Employment per LEA with remainder distributed based on ADM in grades 8-12. (LIMITED FLEXIBILITY- Salary Increase)
> Career Technical Ed. - Program Support (PRC 0014)       | $10,000 per LEA with remainder distributed based on ADM in grades 8-12 ($38.53 per ADM).

**Fact:** Gifted.

> Academically or Intellectually Gifted Students (PRC 0034)  | $1,591.23 per child for 4% of ADM.

**Fact:** Transportation.

> Transportation (PRC 0056) | Allotments are provided by Office of Transportation/Operations. 98.58% of the current budget was released at Initial Allotments (per Transportation formula). Any reserved funds must be distributed after April 1 of that fiscal year and be allocated to all school units based on efficiency.

**Fact:** Classroom materials.

> Classroom Materials/Instructional Supplies/Equipment (PRC 0061) | $31.11 per ADM plus $2.69 per ADM in grades 8 and 9 for PSAT Testing

**Fact:** Instructional materials.

> Instructional Materials (PRC 0133) | Replaces former State Textbook Fund, PRC 0131. Change per SB 257. $37.15 per ADM in grades K-12.

**Fact:** Driver training.

> Driver Training (PRC 0012) | $231.16 per public, charter, private and federal 9th Grade ADM.

**Fact:** School technology.

> School Technology (PRC 0015) |  $11.93 per ADM in grades K-12.

### A51 Manual, noninstructional support (PRC 0003) and substitute pay

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 18 (printed 12). Noninstructional support is a dollar allotment; transfers allowed per the ABC list in section 5.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Substitute pay is carried in PRC 0003.

> Substitute Pay for classroom teachers and instructional support personnel is allotted
> with Non-Instructional Support Personnel (PRC 0003).

### A52 Manual, CTE (PRC 0013 and 0014)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 162-163 (printed 156-157). Types: months of employment (0013), dollars (0014).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** 0013 basis.

> Each LEA will receive a base of 50 months. Remaining months will
> be allotted based on allotted ADM in grades 8-12.

**Fact:** 0013 transfer limits.

> Months can be transferred to Career Technical Education Program Support (PRC 0014).
> Submit an ABC Transfer Form to transfer funds. The dollar amount transferred will equal
> the average salary including benefits for Career Technical Education MOEs. Converting
> certified position allotments to dollars for the purpose of hiring the same type of position is
> not allowable.
> Transfers out of Career and Technical Education (MOEs) to other PRCs are capped at the
> amount of MOE increase in the State Initial Allotment from the prior fiscal year. All
> transfers from PRC 0013 to non-CTE areas (budgets other than PRC 0014) shall be based on
> the first step of the “A” salary schedule.

**Fact:** 0014 basis.

> Each LEA is eligible for a base amount of $10,000. Remaining funds
> are allotted based on allotted ADM in grades 8-12.

**Fact:** 0014 transfer limits.

> Funds may be transferred out of Career and Technical Education (PRC 0013) Months of
> Employment (MOEs) into (PRC 0014) Program Support without limitation. Transfers out of
> Career Technical Education – State: Program Support Funds (PRC 0014) to other PRCs are
> capped at the amount an LEA’s PRC 0014 increase from the previous fiscal year.

### A53 G.S. 115C-150.9, gifted (PRC 0034) funding

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-150.9.html

Accessed: 2026-12-23

- File: a-gs-115c-150.9.txt

**Fact:** Gifted: per child, maximum 4% of allotted ADM, regardless of number identified.

> To the extent funds are made available for this purpose, the State Board shall allocate funds for academically or intellectually gifted students on a per child basis. A local school administrative unit shall receive funds for a maximum of four percent (4%) of its allotted average daily membership for the current school year, regardless of the number of students identified as academically or intellectually gifted in the unit.

### A54 Manual, classroom materials (PRC 0061)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 68 (printed 62). Type: dollar.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Basis and transfers.

> Funds for Instructional Materials, Supplies, and Equipment are
> distributed based on allotted ADM.
> Funds for each student to take the Preliminary Scholastic Aptitude
> Test (PSAT) are allotted based on allotted ADM in grades 8 and 9.
> 1) 2) SPECIAL PROVISION:
> Funds can be transferred without restrictions by submitting an ABC Transfer Form in the
> Allotment System.

### A55 Manual, instructional materials (PRC 0133)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 145 (printed 139). Type: dollar. The manual says grades K-13; the formulas file says K-12.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Basis.

> Funds for Instructional Materials are distributed based on allotted ADM
> in grades K-13.

**Fact:** No transfers out; carryforward for three fiscal years.

> The instructional materials allotment shall only be used for instructional and supplementary
> materials. Funds shall not be transferred for any other purpose (SB 257, Section 7.4(p)).
> Instructional Materials are defined under GS 115C-85.1 as “systematically organized
> material comprehensive enough to cover the primary objectives outlined in the standard
> course of study for a grade or course.” Formats may be print or non-print, including
> hardbound books, softbound books, activity-oriented programs, classroom kits, and digital
> resources that require the use of electronic equipment in order to be used in the learning
> process.
> Funds allocated in PRC 0133 in Fiscal Years 2026-2027, 2027-2028, and 2028-2029 will
> carryforward until expended (SB 257 Section 7.4(aa)).

### A56 S.L. 2026-41, section 7.4(aa) and 7.4(p)

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** Instructional Materials allotment established; carryforward.

> SECTION 7.4.(aa) Effective July 1, 2026, there is established the Instructional Materials funding allotment within the State Public School Fund. The State Board of Education shall establish the purposes for which the funds within the Instructional Materials funding allotment may be used for the purchase and maintenance of instructional materials and supplementary materials as identified in Part 3 of Article 8 of Chapter 115C of the General Statutes. Funds allocated to the Instructional Materials funding allotment in fiscal years 2026‑2027, 2027‑2028, and 2028‑2029 shall not revert to the General Fund at the end of the fiscal year but shall remain available until expended.

**Fact:** Transfer rule text amended.

> SECTION 7.4.(p) G.S. 115C‑105.25(b)(12) reads as rewritten:
> "(12) Funds allotted for textbooks and digital resources instructional materials may only be used for the purchase of textbooks and digital resources. to acquire instructional materials and supplementary materials, as defined in Part 3 of Article 8 of this Chapter, and to acquire software necessary for the use of the instructional materials or supplementary materials. These funds shall not be transferred out of the allotment for any other purpose."

### A57 Manual, school technology (PRC 0015)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 127 (printed 121). Type: dollar.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Basis and transfer limit.

> Funds for School Technology are distributed based on allotted ADM
> in grades K-12. No adjustment shall be made for ADM growth in the
> current year.

**Fact:** No transfers.

> Funds cannot be transferred in or out of this category.

### A58 Manual, transportation (PRC 0056)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 148-149 (printed 142-143). Type: dollar.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Efficiency basis.

> Allotted based on the efficiency of the local school administrative
> units.in transporting pupils. The efficiency of the units shall be
> calculated using the following factors: number of pupils
> transported; the length of bus routes, road conditions and all other
> circumstances affecting the cost of the transportation of pupils by
> school bus. including such items as total eligible operating
> expenditures (local and state funds); number of buses operated to
> the end that the funds so appropriated may be allocated on a fair
> and equitable basis, according to the needs of the respective LEA.

**Fact:** Reserve.

> The State Board may reserve a reasonable amount
> not to exceed 5% of the total funds available from the initial
> allotment.

### A59 Manual, driver training (PRC 0012)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 83-84 (printed 77-78). Type: dollar.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Basis: ninth-grade ADM including private, federal and charter schools.

> All available funds are distributed to LEAs based on dollars per total
> ninth grade allotted ADM; this includes private, federal and charter
> schools.

**Fact:** No transfers; fees up to $65 with waiver.

> No funds shall be transferred into or out of driver training.

**Fact:** Fee cap.

> Local Education Agencies (LEAs) can assess fees of up to sixty-five (65) to program
> participants to offset the costs of providing the training and instruction. If a local board of
> education charges a fee for participation in a driver education course, the local board shall
> provide a process for reduction or waiver of that fee for students unable to pay the fee due to
> economic hardship.


## 5. Flexibility, growth and decline, small schools

### A60 G.S. 115C-105.25, budget flexibility

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date. Subdivision (b)(12) is rewritten by S.L. 2026-41, section 7.4(p).

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-105.25.html

Accessed: 2026-12-23

- File: a-gs-115c-105.25.txt

**Fact:** General rule and restrictions (1a) to (5a).

> (a) Consistent with improving student performance, a local board shall provide maximum flexibility to schools in the use of funds to enable the schools to accomplish their goals.
> (b) Subject to the following limitations, local boards of education may transfer and may approve transfers of funds between funding allotment categories:
> (1) Repealed by Session Laws 2013-360, s. 8.14, effective July 1, 2013.
> (1a) Funds for career and technical education and other purposes may be transferred only as permitted by federal law and the conditions of federal grants or as provided through any rules that the State Board of Education adopts to ensure compliance with federal regulations.
> (1b) No funds shall be transferred out of the children with disabilities allotment category.
> (2), (2a) Repealed by Session Laws 2013-360, s. 8.14, effective July 1, 2013.
> (3) No funds shall be transferred into the central office administration allotment category.
> (3a) No funds shall be transferred out of the teacher assistants allotment category.
> (3b) No funds shall be transferred out of the academically or intellectually gifted children allotment category.
> (4), (5) Repealed by Session Laws 2013-360, s. 8.14, effective July 1, 2013.
> (5a) No positions shall be transferred out of the allocation for classroom teachers for kindergarten through twelfth grade, except as provided in this subdivision. Positions allocated for classroom teachers may be converted to dollar equivalents to contract for visiting international exchange teachers through a visiting international exchange teacher program approved by the State. These positions shall be converted at the statewide average salary for classroom teachers, including benefits. The converted funds shall be used only to provide visiting international exchange teachers with salaries commensurate with their experience levels, to provide any State-approved bonuses, and to cover the costs associated with supporting visiting international exchange teachers within the local school administrative unit, including programming and related activities, background checks, medical coverage, and other program administration services in accordance with the federal regulations for the Exchange Visitor Program, 22 C.F.R. Part 62.

**Fact:** Restrictions (5b) to (13).

> (5b) Positions allocated for instructional support personnel may be converted to dollar equivalents for any purpose authorized by the policies of the State Board of Education. These positions shall be converted at the salary on the first step of the "A" Teachers Salary Schedule. Certified position allotments shall not be transferred to dollars to hire the same type of position.
> (5c) Funds allocated for school building administration may be converted for any purpose authorized by the policies of the State Board of Education. For funds related to principal positions, the salary transferred shall be based on the first step of the Base column of the Principal Salary Schedule. For funds related to assistant principal months of employment, the salary transferred shall be based on the first step of the "A" Teachers Salary Schedule at the salary level for assistant principals. Certified position allotments shall not be transferred to dollars to hire the same type of position.
> (5d) No positions shall be transferred out of the allocation for program enhancement teachers for kindergarten through fifth grade except as provided in this subdivision. Positions allocated for program enhancement teachers for kindergarten through fifth grade may be converted into positions allocated for classroom teachers for kindergarten through twelfth grade. For the purposes of this subdivision, the term "program enhancement" is as defined in G.S. 115C-301(c2).
> (6) through (9) Repealed by Session Laws 2013-360, s. 8.14, effective July 1, 2013.
> (10) Funds to carry out the elements of the Excellent Public Schools Act that are contained in Section 7A.1 of S.L. 2012-142 shall not be transferred.
> (10a) No funds shall be transferred out of the limited English proficiency allotment category.
> (11) No funds shall be transferred into or out of the driver education allotment category.
> (12) Funds allotted for textbooks and digital resources may only be used for the purchase of textbooks and digital resources. These funds shall not be transferred out of the allotment for any other purpose.
> (13) No positions shall be transferred out of the allocation for school health personnel except as provided in this subdivision. Positions allocated for school health personnel may be converted to dollar equivalents for contracted services directly related to school psychology, school counseling, school nursing, and school social work. These positions shall be converted at the minimum salary for the position on the "A" Teachers Salary Schedule.
> (c)

**Fact:** Publication of transfers over 5%.

> (c) To ensure that parents, educators, and the general public are informed on how State funds have been used to address local educational priorities, each local school administrative unit shall publish information from the prior fiscal year on its website by October 15 of each year, as follows:

### A61 Manual, ABC transfer of funds

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 23-25 (printed 17-19).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Conversion rates.

> Guaranteed certified positions will be transferred as follows:
> Classroom Teachers and Program Enhancement Teachers
> Position transfers from PRC 0004 to 0001 are permitted via direct request to the
> Division of School Business Allotment Section. No other transfers permitted.
> Classroom teacher positions may be converted to dollars at the Statewide teacher
> average salary including benefits to employ international faculty.
> 2) Instructional Support
> The salary transferred shall be based on the first step on the "A" Teacher Salary
> Schedule plus benefits. Instructional Support may be transferred for any purpose
> authorized by the policies of the State Board of Education.
> School Health Personnel No transfers permitted. Positions may be converted to dollars
> for contracted services directly related to school psychology, school counseling, school
> nursing, and school social work at the beginning step of the legislated “A” Teachers
> Salary Schedule.
> Career Technical Education Months of Employment (CTE)
> The salary transferred within CTE is based on the Statewide Average Salary.
> The salary transferred outside of CTE is based on the first step on the "A" Teacher
> Salary Schedule plus benefits.
> For transfers from School Building Administration:
> 1) Principal positions
> The salary transferred shall be based on the first step of the Base Column of the
> Principal Salary Schedule.
> 2) Assistant Principals Months
> The salary transferred shall be based on the first step of the “A” Teacher Salary
> Schedule at the salary level of an Assistant Principal.

**Fact:** No transfers to or from.

> No transfer will be allowed to or from the following categories:
> • Behavioral Support
> • Children with Disabilities Special Funds
> • Federal Funds
> • LEA Financed Purchase of School Buses
> • School Technology
> • Excellent Schools Act
> • Driver Education
> • Textbook and Digital Resources
> • Instructional Materials

**Fact:** Unrestricted categories.

> Transfers will be allowed to or from the following categories:
> • At Risk Student Services / Alternative Schools
> • Classroom Materials / Supplies and Equipment
> • Disadvantaged Student Supplemental Funding
> • Cooperative Innovative High Schools
> • Low Wealth Supplemental Funding
> • Non-Instructional Support
> • Small County Supplemental Funding
> • Transportation – (may impact efficiency rating)

**Fact:** Limited categories.

> Limited transfers will be allowed for the following categories:
> • Program Enhancement Teachers: Positions allocated for program enhancement teachers
> for kindergarten through fifth grade may be converted into positions allocated for
> classroom teachers for kindergarten through twelfth grade.
> • Classroom Teachers: Transfers out for the conversion for international faculty only.
> • School Health Personnel: Transfers out for the conversion for school psychologist, school
> counseling, school nursing, and school social work contracted services only.
> • Academically & Intellectually Gifted: No funds shall be transferred out of this category.
> • Central Office Administration: Transfers from central office administration are allowable.
> Transfers into this category are not allowed.
> • Children with Disabilities: Funds can be transferred into this category. Funds may not be
> transferred out of this category.
> • Limited English Proficiency – Funds may be transferred to this category. Funds may not
> be transferred out of this category.
> • Position/MOE Allotments - Funds may be transferred out of these categories except where
> prohibited elsewhere in the policy. Funds cannot be transferred into these categories.
> • Teacher Assistant - Funds may transfer into this category. No transfers out.
> Effective July 1, 2026
> • ADM Growth – Funds may be transferred out of this category, except where prohibited
> in this policy. No transfers in.

### A62 Manual, ADM growth and decline

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF page 17 (printed 11).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** ADM contingency reserve (PRC 0094), pro rata; K-3 class size requests.

> The ADM Contingency Reserve provides funding to PSUs which have a higher current year
> ADM than the allotted ADM. Current year ADM is the higher of the first and second month’s
> ADM by grade by school totaled by PSU, in the current fiscal year. Increases will be made as a
> dollars per ADM for the current year ADM that exceeds the allotted ADM. The funds shall be
> allotted into “PRC0094 ADM Growth.
> ” PSUs shall receive a pro rata share if the appropriated
> contingency reserve is not sufficient to provide full dollars per ADM.
> Funding for Increase in Kindergarten to third grade ADM
> If a LEA’s current year ADM in grades Kindergarten to third grade increases, but the total
> current year ADM does not increase to provide sufficient funding to meet legislated class size
> requirements, the LEA may request additional funding. Funds may be provided to meet class
> size, if funds are available.

**Fact:** No reductions for lower ADM.

> No adjustments shall be made if the current year ADM is lower than allotted ADM.

### A63 Manual, apportionment and merged units

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 16-17 (printed 10-11).

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Merger hold-harmless for two years.

> If two or more LEAs are consolidated into one LEA, the following allotments shall not be less
> than those same allotments to the separate LEAs for the first and second full fiscal years of the
> consolidation and shall be used for the continuation of the positions and programs, except as
> specifically authorized by the State Board of Education.
> 1. Central Office Administration
> 2. Career Technical Education Months of Employment
> 3. Children with Disabilities - Preschool
> 4. Limited English Proficiency

### A64 DPI Highlights 2026, funded ADM rule

Type: agency document. DPI, March 2026. PDF page 9.

URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment

Accessed: 2026-12-23

- File: a-dpi-highlights-2026.txt

**Fact:** Allotted (funded) ADM before and after 2025.

> Prior to fiscal year 2025, allotted ADM:
> -For LEAs is the higher of:
> (a) Actual ADM from the prior year, or
> (b) Projected ADM of the current year,
> Final funded ADM for increases and decreases adjusted per legislation.
> -For Charters is the projected ADM. Final funding is month 1 actual ADM.
> After 2025, funded ADM:
> - For all PSUs:
> - the higher of the prior year month 1 or 2 ADM.
> Additional funding provided if actual ADM is higher than prior year ADM.
> No reduction in funding if actual ADM is lower than prior year ADM.


## 6. Charter state share

### A65 G.S. 115C-218.105, state funds

Type: statute. North Carolina General Assembly, G.S. Chapter 115C, online text as served on the access date. Subsection (a) as served does not show S.L. 2026-41, sections 7.57(b) and 7.59.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-218.105.html

Accessed: 2026-12-23

- File: a-gs-115c-218.105.txt

**Fact:** Three state components.

> (a) The State Board of Education shall allocate to each charter school:
> (1) An amount equal to the average per pupil allocation for average daily membership from the local school administrative unit allotments in which the charter school is located for each child attending the charter school except for the allocation for children with disabilities and for the allocation for children with limited English proficiency;
> (2) An additional amount for each child attending the charter school who is a child with disabilities; and
> (3) An additional amount for children with limited English proficiency attending the charter school, based on a formula adopted by the State Board.

**Fact:** Enrollment growth adjustment.

> In accordance with G.S. 115C-218.7 and G.S. 115C-218.8, the State Board shall allow for annual adjustments to the amount allocated to a charter school based on its enrollment growth in school years subsequent to the initial year of operation.

**Fact:** No withholding except as provided.

> (a1) The State Board shall not withhold or reduce distribution of funds to a charter school for any reason except as provided in subsection (a2) of this section.

### A66 S.L. 2026-41, section 7.59 (remote charter academies)

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** From 2027-28, remote charter academies get the statewide average State per pupil amount.

> b. For charter schools approved to operate pursuant to G.S. 115C‑218.120(b)(1), the average State per pupil allocation for average daily membership for each child attending the charter school except for the allocation for children with disabilities and for the allocation for children with limited English proficiency.

**Fact:** Effective date.

> SECTION 7.59.(b) This section is effective when it becomes law and applies beginning with the 2027‑2028 school year.

### A67 Manual, charter schools (PRC 0036)

Type: agency document. DPI, North Carolina Public Schools Allotment Policy Manual, FY 2026-27 (State Board of Education policy). PDF pages 54-55 (printed 48-49). Special provision 1 still describes 60-day movement; see Conflicts.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Basis: LEA dollars per ADM times charter allotted ADM.

> Funding for a charter school, which was in operation in the prior year, is based on the
> Dollars per ADM of the LEA in which the school is located and the allotted ADM of the
> charter school.

**Fact:** Growth added, no reduction.

> The charter school shall receive additional funds if the current year ADM is higher than
> the allotted ADM. These funds shall be allotted consistent with section “Allotment for
> ADM Growth” and shall be allotted in PRC0036. No reductions shall be made if the
> current year ADM is lower than the allotted ADM.

**Fact:** New charters and monthly installments.

> New Charter schools shall receive 50% of the initial allotments based on the projected
> ADM approved in the Office of Charter Schools ready to open report. After the review
> and approval of the current year ADM, the charter school’s funding shall be recalculated
> based on the current year ADM. This may result in lower total funding if the current year
> ADM is lower than the projected ADM.
> Charter schools in financial disciplinary noncompliance may receive their funding in
> monthly installments based on 115C-218.105 (a2).

**Fact:** Other allocations.

> Other Allocations Allotted in PRC 0036
> School Technology Funds Unspent funds will revert June 30.
> Children with Disabilities funding, if they qualify (See PRC0032).
> Limited English Proficiency funding, if they qualify (See PRC0054)
> 1) 2) 3) 4) 5) School Connectivity (See PRC0073)
> Literacy Intervention (See PRC0085)

**Fact:** 60-day provision.

> During the first 60 school days, if a child with disabilities was included in the prior fiscal
> year December 1 child count leaves or returns to an LEA or Charter from another public
> school, the prorated share of funds allocated for that child will be adjusted. In order to
> initiate the transfer of funds, the LEA or charter school receiving the students must enter and
> submit required information for all students in the eCATs system.

### A68 S.L. 2026-41, section 7.56 (2025-26 charter catch-up)

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** One-time carryforward of $4.1 million.

> SECTION 7.56.(a) Notwithstanding any provision of law to the contrary, four million one hundred thousand dollars ($4,100,000) of the unencumbered and unexpended balance of the State Public School Fund shall not revert at the end of the 2025‑2026 fiscal year but instead shall be retained by the Department of Public Instruction (Department) to be allocated in accordance with this section. Funds carried forward and allocated under this section shall only be used for the purpose identified in this section


## 7. Current and prior year figures

### A69 S.L. 2026-41, appropriations, committee report and effective date

Type: public act. S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026; ratified July 2, 2026; approved July 7, 2026.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** Section 2.1(a) appropriates General Fund for 2026-27.

> SECTION 2.1.(a) Appropriations from the General Fund for the budgets of the State departments, institutions, and agencies, and for other purposes, as enumerated, are made for the 2026‑2027 fiscal year, according to the following schedule:

**Fact:** DPI 2026-27 requirements, receipts and net General Fund appropriation.

> Department of Public Instruction
>  Requirements 15,644,285,634
>  Less: Receipts 3,143,924,416
>  Net Appropriation 12,500,361,218

**Fact:** Committee report is part of the act.

> SECTION 45.2.(a) The Joint Conference Committee Report on the Current Operations Appropriations Act of 2026, for Senate Bill 257, dated June 30, 2026, which was distributed in the Senate and the House of Representatives and used to explain this act, shall indicate action by the General Assembly on this act and shall, therefore, be used to construe this act, as provided in the State Budget Act, Chapter 143C of the General Statutes, as appropriate, and for these purposes shall be considered a part of this act and, as such, shall be printed as a part of the Session Laws.

**Fact:** Budget is for 2026-27.

> SECTION 45.2.(b) The budget enacted by the General Assembly is for the maintenance of the various departments, institutions, and other spending agencies of the State for the 2026‑2027 fiscal year budget as provided in G.S. 143C‑3‑5.

**Fact:** Effective July 1, 2026.

> SECTION 45.8. Except as otherwise provided, this act becomes effective July 1, 2026.

### A70 S257 Joint Conference Committee Report, DPI pages

Type: agency document (legislative committee report). Joint Conference Committee Report on the Current Operations Appropriations Act of 2026, Senate Bill 257, June 30, 2026. Pages B13-B25 (PDF pages 32-44).

URL: https://dashboard.ncleg.gov/api/Services/BillDocument/2025/10154/5/S257-BD-NBC-18063

Accessed: 2026-12-23

- File: a-committee-report-s257-dpi.txt

**Fact:** DPI General Fund budget 2026-27: enacted base, changes, revised (B13).

> Public Instruction - General Fund
> Budget Code 13510
> General Fund Budget
> FY 2026-27
> Enacted Budget
> Requirements
> Receipts
> $14,559,643,586
> $2,612,622,303
> Net Appropriation $11,947,021,283
> Legislative Changes
> Requirements
> Receipts
> $1,084,642,048
> $531,302,113
> Net Appropriation
> Revised Budget
> Requirements
> Receipts
> $553,339,935
> $15,644,285,634
> $3,143,924,416
> Net Appropriation
> $12,500,361,218

**Fact:** Fund 101180 K-12 Classroom Instruction, State Public School Fund (B14).

> 101180 K-12 Classroom Instruction - SPSF 12,668,990,858 882,291,160 11,786,699,698
> 87,918,411
> 182,201,512 (94,283,101)
> 12,756,909,269 1,064,492,672
> 11,692,416,597

**Fact:** State Public School Fund block (101008, 101170, 101180) as printed at B19; its column heading is not preserved in extraction.

> State Public School Fund
> Budget Fund: 101008, 101170, 101180
> Requirements $
> Less: Receipts $
> 14,323,351,404
> 2,515,781,222
> $
> Net Appropriation 11,807,570,182

**Fact:** Allotted ADM for 2026-27 (B18).

> Provides funds for an allotted ADM of 1,506,908 students in
> FY 2026-27. This revision includes adjustments to multiple
> position, dollar, and categorical allotments.

**Fact:** Average salary adjustment.

> Adjusts funds to reflect changes in the average salary of
> various public school positions based on actual salary data
> from November 2025. This adjustment does not reduce any
> salary paid to personnel, nor does it reduce the number of
> guaranteed State-funded positions.

**Fact:** Low wealth total $366.5 million.

> Adjusts funds for the Low-Wealth Counties Supplemental
> Funding allotment resulting from changes in the factors
> outlined by the formula in G.S. 115C-472.22, such as county
> per-capita income and local revenue sources. The revised net
> appropriation for this purpose is $366.5 million in FY 2026-27.

**Fact:** Teacher supplement (PRC 0071) $229 million.

> Provides additional funding for the Teacher Supplement
> Assistance Allotment. The revised net appropriation for the
> program is $229 million in FY 2026-27.

**Fact:** Transportation requirements $672.5 million.

> Total requirements for this allotment,
> including technical adjustments, are $672.5 million in FY
> 2026-27

**Fact:** Classroom materials $47.5 million.

> The total requirements for this allotment,
> including technical adjustments, are $47.5 million in FY
> 2026-27

**Fact:** Noninstructional support $509.0 million.

> Eliminates funds provided in the Noninstructional Support
> allotment for clerical assistants for the Textbook Commission.
> The revised total requirements for this allotment, including
> technical adjustments, are $509.0 million in FY 2026-27.

**Fact:** Instructional materials $58.7 million.

> Redirects the transfer from the Indian Gaming Education
> Revenue Fund (63501-601006) to the State Textbook Fund
> (73510-700100) to instead go to the State Public School Fund
> to support the new Instructional Materials allotment. The
> revised total requirements, including technical adjustments,
> for the Instructional Materials allotment, are $58.7 million in FY
> 2026-27.

**Fact:** LEP $157.7 million.

> Provides funds to ensure that no local education agency with
> an ADM below 20,000 experiences a reduction of more than
> $50,000 in its LEP allotment for FY 2026-27 under the revised
> LEP formula. The revised net appropriation for this purpose,
> including technical adjustments, is $157.7 million in FY
> 2026-27.

**Fact:** Driver education receipts $32.5 million (receipts, not total allotment).

> Budgets additional receipts from the Civil Penalty and
> Forfeiture Fund for drivers education. The total receipts
> budgeted for this purpose are $32.5 million in FY 2026-27.

### A71 DPI Budget Comparison 2026-27

Type: agency document. DPI, worksheet "SB 257 2026-27 Conference Budget - 6/30/2026". Columns: category, dollars, recurring/nonrecurring, committee report item, section.

URL: https://www.dpi.nc.gov/documents/fbs/budget/budget-comparison-2026-27xlsx/download?attachment

Accessed: 2026-12-23

- File: a-dpi-budget-comparison-2026-27.txt

**Fact:** Base requirements and receipts.

> Beginning Appropriated Budget (Base) | 14559643586
> Receipts supported  | 2612622303

**Fact:** State Public School Fund continuation adjustments.

> Average Salary Adjustment | -8962716 | R | 50
> Low wealth | 21259750 | R | 52
> Non ADM Adj | 49828963 | R | 51
> Average Daily Membership Adjustment + Avg salary | -104570906 | R | 49
> ADM Contingency
> Exceptional Children Headcount | 4980728 | R | 53

**Fact:** Total requirements.

> Total  Requirements | 15644285634

### A72 DPI Dollars Per ADM, FY 2026-27 initial allotment

Type: agency document. DPI web spreadsheet with 115 LEA rows (counted from the file) and state averages. The 1,347,699 figure is LEA allotted ADM only; the committee report 1,506,908 covers all allotted ADM.

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialdollars-per-admwebxlsx/download?attachment

Accessed: 2026-12-23

- File: a-dpi-dollars-per-adm-fy27.txt

**Fact:** Base for charter and lab dollars per ADM.

> LEA Initial Allotment - Grand Total | 11329318241
> Less Children with Disabilities | -1106341551
> Less Limited English Proficiency | -160438938
> Less Driver Training | -32324361
> Less School Technology | -16078131
> Revised State Funds Allotted (Initial Base) | 10014135260
> FY 2026-27 Allotted ADM (LEA) | 1347699
> State Average | 7430.54
> Plus: Unallotted $/ADM | 128.69999999999999
> Revised State Average | 7559.24
> State $/Funded Headcount (Factor) | 5960.9

**Fact:** State average including categorical and unallotted.

> Dollars Per ADM State Average
> LEA Initial Allotment - Grand Total | 11329318241
> FY 2026-27 Allotted ADM (LEA) | 1347699
> State Average | 8406.42
> Plus: Unallotted $/ADM | 128.69999999999999
> Grand Total State Average | 8535.1200000000008

### A73 DPI Highlights 2026, 2025-26 appropriation by allotment and counts

Type: agency document. DPI, March 2026. PDF pages 4 and 11 (printed 8). These are 2025-26 figures; no 2026-27 edition by allotment was found.

URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment

Accessed: 2026-12-23

- File: a-dpi-highlights-2026.txt

**Fact:** 2025-26 funded ADM and school counts (214 charters; LEA line is number of schools).

> Funded 2025-26 1,533,889
> specific purpose. The local school system pays the educator
> according to the State salary schedule without being restricted to Number of Schools 2025-2026:
> a specific dollar amount. Each district's average salary will reflect LEAs 2,473
> the average experience and education in their district. Charter 214
> Examples of position allotments are: Regional 1
> - Teachers - School Building Administration Lab School 6

**Fact:** General administration and ADM reserve lines.

> Central Office Administration $111,844,999 0.88%
> Noninstructional Support Personnel $515,273,243 4.04%
> ADM Contingency Reserve 97,818,500

**Fact:** Instructional personnel lines (positions and dollars).

> School Building Administration (FTE for Principals and Asst Principals) 4,321.48 $352,667,424
> AP Interns $9,975,739
> Classroom Materials/Instructional Supplies/Equipment $48,047,508
> Textbooks (includes $10m Indian Gaming) $60,246,453
> Performance Bonus\Differential
> $47,855,995
> Annual Leave $51,077,968
> Estimated Matching Benefits $2,242,245,994

**Fact:** Categorical lines.

> Academically & Intellectually Gifted 91,778,692
> At Risk Student Services/Alternative Schools 374,521,939
> Exceptional Children 1,214,032,089
> Disadvantaged Student Supplemental Funding 111,046,592
> Driver Education 31,421,496
> Limited English Proficiency 157,115,875
> Low Wealth Supplemental Funding 345,199,137

**Fact:** Technology, small county, teacher supplement, transportation and CTE lines.

> School Technology 18,000,000
> Small County Supplemental Funding 59,894,888
> Literacy Interventions (EPSA) 31,174,700
> Summer Reading Camp 23,000,000
> Teacher State Supplements 200,172,780
> Transportation Reg Operations 654,190,640
> Career Technical Positions & Support 7,271.95 620,902,832

**Fact:** Total 2025-26 State Public School Fund requirements.

> Total State Public School Fund Requirements $12,754,704,541

### A74 FRD 2026 Budget Brief, enactment

Type: agency document. Fiscal Research Division, "2026 Budget Brief", September 30, 2026.

URL: https://sites.ncleg.gov/frd/wp-content/uploads/sites/7/2026/09/2026_Budget_Brief.pdf

Accessed: 2026-12-23

- File: frd-2026-budget-brief.txt

**Fact:** S.L. 2026-41 is the 2026-27 appropriations act and ended budget continuation.

> S.L. 2026-41 (Senate Bill 257), Current Operations Appropriations Act of 2026: Enacted July 2,
> 2026. This session law enacts the Current Operations Appropriations Act for FY 2026-27. In doing so, it
> supersedes the budget continuation authority found in G.S. 143C-5-4, which had been in effect since
> July 1, 2025.

**Fact:** Later corrections acts.

> S.L. 2026-42 (House Bill 56), Budget Technical Corrections: Enacted July 2, 2026. This session law
> makes a variety of policy and budget corrections to the Act, including reallocating appropriated funds
> between different entities and purposes, resulting in no net change in General Fund appropriations.

### A75 FRD 2025 budget highlights, no 2025-27 appropriations act

Type: agency document. Fiscal Research Division, Budget and Fiscal Policy Highlights, 2025 session, January 23, 2026.

URL: https://sites.ncleg.gov/frd/wp-content/uploads/sites/7/2026/01/Budget_and_Fiscal_Policy_Highlights_2025.pdf

Accessed: 2026-12-23

- File: a-frd-2025-budget-highlights.txt

**Fact:** No Current Operations Appropriation Act for 2025-27 in the 2025 session.

> During the 2025 Long Session, the
> General Assembly did not enact a Current Operations Appropriation Act for the 2025-27 fiscal
> biennium.

**Fact:** S.L. 2025-89 appropriated the base budget plus adjustments for both years.

> S.L. 2025-89 (House Bill 125), Continuing Budget Operations: This session law appropriated the $31.3 billion
> base budget for State agency operations in each year of the biennium and an additional $552 million in FY 2025-
> 26 and $650.8 million in FY 2026-27 in net General Fund appropriations to various State agencies to address
> costs associated with increased service demands such as K-12 and higher education enrollment growth and rising
> Medicaid and State Health Plan expenses.

### A76 S.L. 2025-89 (House Bill 125)

Type: public act. S.L. 2025-89, approved August 6, 2025, effective retroactively to July 1, 2025.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2025-89.html

Accessed: 2026-12-23

- File: a-sl2025-89-excerpts.txt

**Fact:** Base budget appropriated for both years of the biennium.

> SECTION 1.1. State funds, as defined in G.S. 143C‑1‑1(d)(25), are appropriated for each year of the 2025‑2027 fiscal biennium to all budget codes listed in the Governor's Recommended Base Budget for the 2025‑2027 fiscal biennium, as submitted pursuant to G.S. 143C‑3‑5, up to the amounts specified, and as adjusted by the General Assembly in this act or in another act of the General Assembly.

**Fact:** DPI enrollment and technical adjustments, $104,248,624 recurring.

> SECTION 2A.7. There is appropriated from the General Fund to the Department of Public Instruction the sum of one hundred four million two hundred forty‑eight thousand six hundred twenty‑four dollars ($104,248,624) in recurring funds in each year of the 2025‑2027 fiscal biennium for changes in average salaries, special population headcounts, supplemental funding in low‑wealth counties, and other technical adjustments.

**Fact:** Step movement authorized for school employees.

> (4) Public school employees paid on the teacher salary schedule, the principal salary schedule, or any other salary schedule established by State law are authorized to move up or down on applicable salary schedules and receive applicable automatic step increases.

**Fact:** Relationship to G.S. 143C-5-4 and to a later appropriations act.

> SECTION 6.1. If any provision of this act and G.S. 143C‑5‑4 are in conflict, the provisions of this act shall prevail. The appropriations and the authorizations to allocate and spend funds which are set out in this act shall remain in effect until the Current Operations Appropriations Act for the applicable fiscal year becomes law, at which time that act shall become effective and shall govern appropriations and expenditures. When the Current Operations Appropriations Act for that fiscal year becomes law, the Director of the Budget shall adjust allotments to give effect to that act from July 1 of the fiscal year.

**Fact:** Effective date.

> SECTION 7.1. Except as otherwise provided, this act is effective retroactively to July 1, 2025.

### A77 G.S. 143C-5-4(b), budget continuation

Type: statute. G.S. 143C-5-4, online text as served. S.L. 2026-41, section 5.6(f) rewrites the section; the quoted rewrite changes only subdivision (b)(9), with other text elided.

URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_143C/GS_143C-5-4.html

Accessed: 2026-12-23

- File: a-gs-143c-5-4.txt

**Fact:** Continuation level: not to exceed prior year recurring certified budget.

> (1) Authority. - Unless otherwise provided by law, the Director of the Budget may continue to allocate funds from all funds for expenditure by State departments, institutions, and agencies at a level not to exceed the level of those funds in the recurring certified budget for the prior fiscal year. If the Director of the Budget finds that projected revenues for the fiscal year will not support expenditures at the level of recurring expenditures for the prior fiscal year, the Director of the Budget shall allot funds at a lower level.

**Fact:** Appropriation of necessary sums.

> (2) Appropriation of funds necessary to implement. - There is appropriated from the appropriate State funds, cash balances, federal receipts, and departmental receipts sums sufficient to implement the authority described in this subsection for the applicable fiscal year.

**Fact:** Superseded when the act becomes law; allotments adjusted from July 1.

> (3) Relation to Current Operations Appropriations Act. - The appropriations and the authorizations to allocate and spend funds which are set out in this subsection shall remain in effect until the Current Operations Appropriations Act for the applicable fiscal year becomes law, at which time that act shall become effective and shall govern appropriations and expenditures. When the Current Operations Appropriations Act for that fiscal year becomes law, the Director of the Budget shall adjust allotments to give effect to that act from July 1 of the fiscal year.

**Fact:** School employee step freeze (overridden for 2025-27 by S.L. 2025-89).

> (6) School Employee Salaries. - Public school employees paid on the teacher salary schedule, the school-based administrator salary schedule, or any other salary schedule established by State law shall not move up on salary schedules or receive automatic step increases until authorized by the General Assembly.

### A78 DPI FY 2025-26 initial formulas per HB125

Type: agency document. DPI web spreadsheet; evidence that 2025-26 initial allotments were made under H.B. 125.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/fy26-initial-per-hb125stateformulaswebxlsx/download?attachment

Accessed: 2026-12-23

- File: a-dpi-fy26-formulas-hb125.txt

**Fact:** Title.

> State Initial Allotment Formulas Per HB125
> 2025-26
> Initial Allotment per HB125 - Base PRCs


## Leads

- "Funded mainly through separate allotments (positions, dollars and categories) rather than one formula": supported (A4, A5, A3), with one qualification: DPI's CFO described it in 2017 as a "Weighted Funding model" made of weighted pools (A6). No statute was found that says the State does not use a single formula.
- Chapter 115C: confirmed (A1, A13 and others).
- State pays operating, counties facilities: policy statement confirmed (A1). The county side is Part B.
- Allotment names in the owner's list: teacher and other positions, dollar, low wealth, small county, disadvantaged students, children with disabilities, LEP: confirmed.
- Full budget for the current fiscal year (2026-27): confirmed, S.L. 2026-41 (A69, A74). For 2025-26 no full appropriations act was passed (A75); S.L. 2025-89 and other acts plus G.S. 143C-5-4 governed (A76, A77).


## Conflicts

1. Low wealth minimum effort: G.S. 115C-472.22(f) says a rate "at least" 100% of the State average (A39); the manual says "higher than" (A41).
2. Low wealth amount: the statute measures State average appropriation per student minus what the county could provide (A39, (d)); the manual says minus the county's appropriation per student, including supplemental taxes (A41).
3. Small county phase-out: statute and manual say five years (A43, A44); DPI Highlights says four (A45). The 20% limit is measured against the year of ineligibility in the statute and against "the current fiscal year" in the manual.
4. Charter and children with disabilities 60-day transfers: S.L. 2026-41 s. 7.57(b) strikes the statutory sentences (A27); manual PRC 0036 special provision 1 still describes 60-day movement (A67).
5. Online Chapter 115C does not yet show the 2026 changes to sections 105.25(b)(12), 111.05, 218.105, 316.5(a), 472.22 and new 472.30 (read A27, A30, A40, A56, A66, A21 with the statute entries).
6. Instructional materials grades: manual and DPI FAQ say K-13 (A55); formulas file says K-12 (A50).
7. Preschool/school-age disability ages: the in-year adjustment provision says 5 through 12, the formula says 5 through 21 (A28).
8. Instructional support: manual formula sentence omits the ratio (A18); the formulas file gives 1 per 429.00 (A19).
9. Description of the system: "resource allocation model" (PED, A5) and "Weighted Funding model" (DPI CFO, A6).
10. Manual PRC 0019 cites G.S. 115C-472.18; the statute is 115C-472.23.


## Not found or not established

- Final report or recommended formula of the 2017 Joint Legislative Task Force on Education Finance Reform. Two searches and the task force documents on webservices.ncleg.gov showed presentations only (A6). Do not state what the task force concluded.
- A current (2026) official sentence saying the State does not use a single weighted formula. (Superseded: see D5 and D6.)
- A 2026-27 appropriation or allotted total for each full-treatment allotment. Printed totals found: low wealth $366.5M, teacher supplement $229M, LEP $157.7M (A70). For the others only 2025-26 figures (A73) and per-unit factors (A8, A19, A29, A35, A50) were found. A DPI 2026-27 Highlights edition was not found.
- A single 2026-27 statewide State Public School Fund total with a clear label: the report prints 14,323,351,404 requirements under a "State Public School Fund" heading whose column label did not survive extraction; check the PDF page B19 before using it. DPI total requirements 15,644,285,634 and fund 101180 12,756,909,269 are labelled (A70).
- Number of charter schools and LEAs for 2026-27: only 2025-26 charter count (214, A73). 115 LEA rows were counted in the 2026-27 dollars-per-ADM file (A72).
- Statute for the at-risk formula, the school building administration formula, teacher assistant ratios and grades 4-12 teacher ratios: none located in Chapter 115C; they rest on State Board policy and appropriations.
- DPI's current formula for the DSSF "fundable disadvantaged population": only the 2016 PED description (A38).

# Part B. Revenue, counties and reform legislation

Researcher: source-researcher. Accessed 2026-12-23. No page text is drafted here. Plain requests only. Blockquotes are cut by script from the saved text, with whitespace collapsed.

**Currency of the online code (read first).** The online General Statutes include S.L. 2026-50 (approved July 7, 2026) but the pages checked do not yet show S.L. 2026-41: G.S. 115C-431, 115C-218.105 and 115C-546.10 carry no 2026-41 history entry or its text changes. Where S.L. 2026-41 amends a section (B18, B21, B33, B34), take the session law together with the online text. In session-law quotes, `[[STRUCK: ...]]` is deleted text and `[[NEW: ...]]` is inserted text; the marks were added by script from the HTML strike and underline tags and are not words of the act.

## 1. Constitution

### B1. N.C. Const. art. I, sec. 15

- Type: constitution
- Issuer: N.C. General Assembly
- Date: 1969, c. 1258
- URL: https://www.ncleg.gov/Laws/Constitution/Article1
- Accessed: 2026-12-23
- File: b-const-art1.txt

**Fact:** Art. I, s. 15, right to education

> Sec. 15. Education. The people have a right to the privilege of education, and it is the duty of the State to guard and maintain that right. (1969, c. 1258, s. 1.)

### B2. N.C. Const. art. IX, secs. 2, 5, 6, 7

- Type: constitution
- Issuer: N.C. General Assembly
- Date: 1969, c. 1258; s. 7 amended 2003-423
- URL: https://www.ncleg.gov/Laws/Constitution/Article9
- Accessed: 2026-12-23
- File: b-const-art9.txt

**Fact:** s. 2(1) and (2): state system, nine months, equal opportunities; local responsibility and supplements

> Sec. 2. Uniform system of schools. (1) General and uniform system: term. The General Assembly shall provide by taxation and otherwise for a general and uniform system of free public schools, which shall be maintained at least nine months in every year, and wherein equal opportunities shall be provided for all students. (2) Local responsibility. The General Assembly may assign to units of local government such responsibility for the financial support of the free public schools as it may deem appropriate. The governing boards of units of local government with financial responsibility for public education may use local revenues to add to or supplement any public school or post-secondary school program. (1969, c. 1258, s. 1.)

**Fact:** s. 5: State Board powers

> Sec. 5. Powers and duties of Board. The State Board of Education shall supervise and administer the free public school system and the educational funds provided for its support, except the funds mentioned in Section 7 of this Article, and shall make all needed rules and regulations in relation thereto, subject to laws enacted by the General Assembly. (1969, c. 1258, s. 1.)

**Fact:** s. 6: State school fund

> Sec. 6. State school fund. The proceeds of all lands that have been or hereafter may be granted by the United States to this State, and not otherwise appropriated by this State or the United States; all moneys, stocks, bonds, and other property belonging to the State for purposes of public education; the net proceeds of all sales of the swamp lands belonging to the State; and all other grants, gifts, and devises that have been or hereafter may be made to the State, and not otherwise appropriated by the State or by the terms of the grant, gift, or devise, shall be paid into the State Treasury and, together with so much of the revenue of the State as may be set apart for that purpose, shall be faithfully appropriated and used exclusively for establishing and maintaining a uniform system of free public schools. (1969, c. 1258, s. 1.)

**Fact:** s. 7(a) and (b): fines, forfeitures and penalties

> Sec. 7. County school fund; State fund for certain moneys. (a) Except as provided in subsection (b) of this section, all moneys, stocks, bonds, and other property belonging to a county school fund, and the clear proceeds of all penalties and forfeitures and of all fines collected in the several counties for any breach of the penal laws of the State, shall belong to and remain in the several counties, and shall be faithfully appropriated and used exclusively for maintaining free public schools. (b) The General Assembly may place in a State fund the clear proceeds of all civil penalties, forfeitures, and fines which are collected by State agencies and which belong to the public schools pursuant to subsection (a) of this section. Moneys in such State fund shall be faithfully appropriated by the General Assembly, on a per pupil basis, to the counties, to be used exclusively for maintaining free public schools. (1969, c. 1258, s. 1; 2003-423, s. 1.)

### B3. Journal of the Constitutional Convention of North Carolina, 1868: education article as reported by committee

- Type: agency document (official convention journal, university transcription)
- Issuer: Constitutional Convention of 1868; DocSouth, UNC-Chapel Hill
- Date: 1868
- URL: https://docsouth.unc.edu/nc/conv1868/conv1868.html
- Accessed: 2026-12-23
- File: b-const-1868-journal.txt
- Note: This is the committee report printed in the Journal. The final adopted text was not located, so do not present these words as the adopted 1868 Constitution without checking. "whrein" is the transcription.

**Fact:** Committee draft ss. 2 and 3: uniform system, ages 6 to 21, four-month minimum, county liable to indictment

> SEC. 2. The General Assembly at its first session under this Constitution, shall provide for a general and uniform system of Public Schools, whrein tuition shall be free of charge to all the children of the State between the ages of six and twenty-one years. SEC. 3. Each County of the State shall be divided into a convenient number of Districts, in which one or more Primary Public Schools shall be maintained at least four months in every year; and any County which shall fail to comply with the aforesaid requirement of this section shall be liable to indictment.

## 2. Who pays for what

### B4. G.S. 115C-408, state policy on operating costs and facilities

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-408.html
- Accessed: 2026-12-23
- File: b-gs-115c-408.txt

**Fact:** (a): use of State, local and other funds

> (a) It is the policy of the State of North Carolina to create a public school system that graduates good citizens with the skills demanded in the marketplace, and the skills necessary to cope with contemporary society, using State, local and other funds in the most cost-effective manner.

**Fact:** (b): State policy on instructional operating expenses; county facilities; 1983 intent

> (b) To insure a quality education for every child in North Carolina, and to assure that the necessary resources are provided, it is the policy of the State of North Carolina to provide from State revenue sources the instructional expenses for current operations of the public school system as defined in the standard course of study. It is the policy of the State of North Carolina that the facilities requirements for a public education system will be met by county governments. It is the intent of the 1983 General Assembly to further clarify and delineate the specific financial responsibilities for the public schools to be borne by State and local governments.

### B5. G.S. 115C-426, uniform budget format (funds; local current expense; capital outlay)

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-426.html
- Accessed: 2026-12-23
- File: b-gs-115c-426.txt

**Fact:** (c): required funds and other funds

> (c) The uniform budget format shall require the following funds: (1) The State Public School Fund. (2) The local current expense fund. (3) The capital outlay fund. In addition, other funds may be used to account for reimbursements, including indirect costs, fees for actual costs, tuition, sales tax revenues distributed using the ad valorem method pursuant to G.S. 105-472(b)(2), sales tax refunds, gifts and grants restricted as to use, trust funds, federal appropriations made directly to local school administrative units, municipal appropriations made directly to local school administrative units under G.S. 160A-700, and funds received for prekindergarten programs. In addition, the appropriation or use of fund balance or interest income by a local school administrative unit shall not be construed as a local current expense appropriation included as a part of the local current expense fund. Each local school administrative unit shall maintain those funds shown in the uniform budget format that are applicable to its operations.

**Fact:** (d) and (e): State Public School Fund; local current expense fund and its sources

> (d) The State Public School Fund shall include appropriations for the current operating expenses of the public school system from moneys made available to the local school administrative unit by the State Board of Education. (e) The local current expense fund shall include appropriations sufficient, when added to appropriations from the State Public School Fund, for the current operating expense of the public school system in conformity with the educational goals and policies of the State and the local board of education, within the financial resources and consistent with the fiscal policies of the board of county commissioners. These appropriations shall be funded by revenues accruing to the local school administrative unit by virtue of Article IX, Sec. 7 of the Constitution, moneys made available to the local school administrative unit by the board of county commissioners, supplemental taxes levied by or on behalf of the local school administrative unit pursuant to a local act or G.S. 115C-501 to 115C-511, State money disbursed directly to the local school administrative unit, and other moneys made available or accruing to the local school administrative unit for the current operating expenses of the public school system.

**Fact:** (f)(1)-(6): capital outlay fund

> (f) The capital outlay fund shall include appropriations for: (1) The acquisition of real property for school purposes, including but not limited to school sites, playgrounds, athletic fields, administrative headquarters, and garages. (2) The acquisition, construction, reconstruction, enlargement, renovation, or replacement of buildings and other structures, including but not limited to buildings for classrooms and laboratories, physical and career and technical educational purposes, libraries, auditoriums, gymnasiums, administrative offices, storage, and vehicle maintenance. (3) The acquisition or replacement of furniture and furnishings, instructional apparatus, data-processing equipment, business machines, and similar items of furnishings and equipment. (4) The acquisition of school buses as additions to the fleet. (5) The acquisition of activity buses and other motor vehicles. (6) Such other objects of expenditure as may be assigned to the capital outlay fund by the uniform budget format.

**Fact:** (f): site purchases need commissioner approval; disputes go to 115C-431

> No contract for the purchase of a site shall be executed nor any funds expended therefor without the approval of the board of county commissioners as to the amount to be spent for the site; and in case of a disagreement between a board of education and a board of county commissioners as to the amount to be spent for the site, the procedure provided in G.S. 115C-431 shall, insofar as the same may be applicable, be used to settle the disagreement.

**Fact:** (f): capital revenue sources; (g) other funds

> Appropriations in the capital outlay fund shall be funded by revenues made available for capital outlay purposes by the State Board of Education and the board of county commissioners, supplemental taxes levied by or on behalf of the local school administrative unit pursuant to a local act or G.S. 115C-501 to 115C-511, the proceeds of the sale of capital assets, the proceeds of claims against fire and casualty insurance policies, and other sources. (g) Other funds shall include appropriations for such purposes funded from such sources as may be prescribed by the uniform budget format.

### B6. G.S. 115C-426.2, joint planning

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-426.2.html
- Accessed: 2026-12-23
- File: b-gs-115c-426.2.txt

**Fact:** Joint meetings and five-year capital plan encouraged, not required

> In order to promote greater mutual understanding of immediate and long-term budgetary issues and constraints affecting public schools and county governments, local boards of education and boards of county commissioners are strongly encouraged to conduct periodic joint meetings during each fiscal year. In particular, the boards are encouraged to assess the school capital outlay needs, to develop and update a joint five-year plan for meeting those needs, and to consider this plan in the preparation and approval of each year's budget under this Article.

### B7. G.S. 115C-521, erection of school buildings

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-521.html
- Accessed: 2026-12-23
- File: b-gs-115c-521.txt

**Fact:** (b): local boards provide buildings; commissioners have a duty to fund them

> (b) It shall be the duty of the local boards of education to make provisions for the public school term by providing adequate school buildings equipped with suitable school furniture and apparatus. The needs and the cost of those buildings, equipment, and apparatus, shall be presented each year when the school budget is submitted to the respective tax-levying authorities. The boards of commissioners shall be given a reasonable time to provide the funds which they, upon investigation, shall find to be necessary for providing their respective units with buildings suitably equipped, and it shall be the duty of the several boards of county commissioners to provide funds for the same.

**Fact:** (c): construction under board control

> (c) The building of all new school buildings and the repairing of all old school buildings shall be under the control and direction of, and by contract with, the board of education for which the building and repairing is done.

### B8. G.S. 115C-524, repair of school property

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-524.html
- Accessed: 2026-12-23
- File: b-gs-115c-524.txt

**Fact:** (b): duty to keep buildings in repair falls on boards and tax-levying authorities

> (b) It shall be the duty of local boards of education and tax-levying authorities, in order to safeguard the investment made in public schools, to keep all school buildings in good repair to the end that all public school property shall be taken care of and be at all times in proper condition for use.

### B9. G.S. 153A-149, county property tax levy

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_153A/GS_153A-149.html
- Accessed: 2026-12-23
- File: b-gs-153a-149.txt

**Fact:** (b): no rate limit for the listed purposes

> (b) Each county may levy property taxes without restriction as to rate or amount for the following purposes:

**Fact:** (b)(7): schools

> (7) Schools. - To provide for the county's share of the cost of kindergarten, elementary, secondary, and post-secondary public education.

### B10. G.S. 115C-302.1, teacher salary (locally paid teachers)

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-302.1.html
- Accessed: 2026-12-23
- File: b-gs-115c-302.1.txt

**Fact:** (h): local salary schedule for non-State teachers; local supplements

> (h) Teachers Paid From Other Funds. - Every local board of education may adopt, as to teachers not paid out of State funds, a salary schedule similar to the State salary schedule, but it likewise shall recognize a difference in salaries based on different duties, training, experience, professional fitness, and continued service in the same school system. If a local board of education does not adopt a local salary schedule, the State salary schedule shall apply. No teacher shall receive a salary higher than that provided in the salary schedule, unless by action of the board of education a higher salary is allowed for special fitness, special duties, or under extraordinary circumstances. When a higher salary is allowed, the minutes of the board shall show what salary is allowed and the reason. A board of education may authorize the superintendent to supplement the salaries of all teachers from local funds, and the minutes of the board shall show what increase is allowed each teacher.

## 3. Practice: official and secondary figures

### B11. DPI, Overview of Education in North Carolina, By The Numbers

- Type: agency document
- Issuer: N.C. Department of Public Instruction
- Date: undated on saved text; cites 2024 per-pupil spending and 2024-25 salary
- URL: https://www.dpi.nc.gov/documents/overview-education-nc/open
- Accessed: 2026-12-23
- File: b-dpi-overview.txt
- Note: The extraction scrambles the graphic layout. The labels read LOCAL 27.2%, FEDERAL 10.9%, STATE 61.9%; the year and basis of the shares are not printed in the text.

**Fact:** Funding-source graphic (local, federal) (PDF p. 1)

> LOCAL 27.2% FEDERAL 10.9%

**Fact:** Funding-source graphic (state) (PDF p. 1)

> STATE 61.9%

### B12. Fiscal Research Division, Public School Funding: Part I (A. Fratrik, M. McNailen)

- Type: agency document (legislative staff presentation)
- Issuer: N.C. General Assembly Fiscal Research Division
- Date: 2025-02-25
- URL: https://webservices.ncleg.gov/ViewDocSiteFile/94200
- Accessed: 2026-12-23
- File: b-frd-2025-funding-part1.txt
- Note: Expenditures, not revenue.

**Fact:** FY 2023-24 expenditures by source (PDF p. 6)

> FY 2023-24 Expenditures by Source Federal $3.1 B 17% Local $4.2 B 23% State $10.8 B 60% Total = $18B Source: Department of Public Instruction Statistical Profile

**Fact:** 115 LEAs; 89 county-wide units; 11 counties with county and city LEAs (PDF p. 3)

> NC public schools divided into 115 local education agencies (LEAs) – 89 counties where county/LEA boundaries the same – 11 counties with multiple “county” and “city” LEAs

**Fact:** 2023-24 per-pupil expenditure by source: highest, average, lowest LEA values (PDF p. 7)

> 2023-24 Per Pupil Expenditures State Federal Local Highest* $20,476 $6,562 $8,822 Average $7,895 $2,269 $3,058 Lowest* $6,977 $530 $1,137

**Fact:** Local funds: set by commissioners; no required or maximum amount; flexible (PDF p. 10)

> Set by county commissioners in each county, in conversation with the local board of education  Very flexible  No requirements about how much each district has to spend or caps on how much they can spend  Very few prohibitions on the purposes for which local money can be spent  Generally unspent funds carry forward to the next year

**Fact:** Operating and capital split traced to 1933 School Machinery Act (PDF p. 9)

> State and Local Responsibility Delineation of Funding Responsibilities 1933 School Machinery Act State LEAs current expenses (instructional program) capital expenses (buildings & maintenance)

### B13. DPI, Estimated Per-Pupil Local Appropriation by LEA, 2025-26

- Type: agency document
- Issuer: N.C. Department of Public Instruction
- Date: 2025-26
- URL: https://www.dpi.nc.gov/2025-26-estimated-per-pupil-local-current-expense-local-education-agency/download
- Accessed: 2026-12-23
- File: b-dpi-local-ppe-2025-26.txt
- Note: Survey data. The LEA rows range widely; the saved text holds all of them.

**Fact:** Statewide average local current expense per pupil (PDF p. 9)

> 1000-Statewide Avg $2,123.51

**Fact:** Caveat (PDF p. 1)

> The amounts shown are collected via a survey and are for information only. No audit or verification has been performed to assess the accuracy of the numbers.

### B14. DPI, Highlights of the North Carolina Public School Budget, March 2026

- Type: agency document
- Issuer: N.C. Department of Public Instruction
- Date: March 2026
- URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment
- Accessed: 2026-12-23
- File: b-dpi-highlights-2026.txt
- Note: It reports State and federal money. No statewide county current expense total or count of locally paid positions was found in its text.

**Fact:** State funding 2024-25 (PDF p. 4)

> State Funding 2024-25: School districts receive a dollar amount for non certified General Fund 12.00 billion employees and to purchase goods. Total State 12.75 billion

**Fact:** 2025-26 State Aid: receipts that fund part of the State Public School Fund (PDF p. 11)

> Total State Public School Fund Requirements $12,754,704,541 100.00% Funded by Receipts (Civil Penalties, Lottery Fund, Sales Tax Refund, Highway Fund, Surplus Sales) (752,152,589.00) 5.90% Total State Appropriations 12,002,551,952 $ 94.10%

**Fact:** Lottery share of State Public School Fund requirements; uses (PDF p. 47)

> Public School Operations The Education Lottery contributes 4.5% to the State Public School Fund Requirements, which does not include capital. In 2025-26, lottery funds provided funding for public schools supported transportation and noninstructional support personnel.

**Fact:** Lottery capital funds 2025-26 (PDF p. 47)

> Capital Funding from the Lottery The Public School Building Capital Fund is $100 million and distributed to all counties at a dollars per average daily membership (ADM). The Public School Repair and Renovation Fund is $50 million and is distributed to each county at an equal amount of $500 thousand. The Needs-Based Public School Capital Fund is $392.4 million and is distributed based on grants, prioritized per legislation.

### B15. Public School Forum of North Carolina, Local School Finance Study, February 2026

- Type: secondary
- Issuer: Public School Forum of North Carolina
- Date: February 2026 (2023-24 data)
- URL: https://www.ncforum.org/wp-content/uploads/2026/04/Local-Finance-Study-2026-3.8.26.pdf
- Accessed: 2026-12-23
- File: b-forum-lsfs-2026.txt

**Fact:** Purpose and data year (PDF p. 1)

> For more than 30 years, the Public School Forum of North Carolina’s Local School Finance Study has highlighted variations and trends in local spending for public education across our state’s 100 counties. The purpose of this annual study is to isolate local spending from state and federal spending to examine the capacity and actual effort of counties to support public schools. The Local School Finance Study focuses not only on the amount that counties spend on schools, but also on each county’s investment in relation to their taxable resources. Note: the data presented in the most recent study are from the 2023-24 school year.

**Fact:** Wealth gap and tax effort (PDF p. 1)

> We have also found that lower wealth counties tax themselves at higher rates than wealthier counties, but are still unable to generate comparable tax revenue to wealthier counties that make less taxing effort. The ten poorest districts taxed themselves at 1.8 times the average tax rate of the ten wealthiest counties in 2023-24. Residents living in lower wealth districts face substantially greater financial burden to support public education while still finding that their schools are more poorly resourced than those in wealthier counties.

## 4. 1931 and 1933: the State takes over operating costs

### B16. Bridges ex rel. City of Charlotte v. City of Charlotte, 221 N.C. 472 (1942)

- Type: court opinion
- Issuer: Supreme Court of North Carolina (Harvard Caselaw Access Project)
- Date: 1942-06-24
- URL: https://static.case.law/nc/221/cases/0472-01.json
- Accessed: 2026-12-23
- File: b-hcap-bridges-221nc472.txt
- Note: OCR text ("tbe", "cb."); do not carry errors to the page. Art. IX section numbers here are those of the 1868 Constitution as then amended.

**Fact:** 1933 act abolished all school districts

> “All school districts, special tax, special charter or otherwise, as now constituted for school administration or for tax levying purposes, are hereby declared non-existent.

**Fact:** State had performed its duty through the counties for a long period

> For a long period of its history, the State performed this duty by proxy, maintaining the schools through the agency of the counties; and Article IX, section 3, of the Constitution, denounces as a criminal offense the failure of their tax levying bodies to comply with the requirement that the schools he maintained at least six months in the year.

**Fact:** State supports an eight months term under the 1933 Act

> The State does, from its ordinary revenues, support an eight months school term under the 1933 Act

**Fact:** c. 562, Public Laws 1933: statewide uniform eight-month system; county and city units

> In tbe performance of this duty tbe Legislature enacted cb. 562, Public Laws 1933, providing for a State-wide, uniform system of public schools for a term of eight months. This act creates two types of local administrative units — county and city.

**Fact:** Local units could supplement the State term (1933 Act)

> It is true,'as suggested, that the city administrative unit, under the provisions of the School Machinery Act, voluntarily undertook to supplement certain items of State expenditure and thereby undertook to conduct a school of higher standard and longer term than that provided by State support.

### B17. Evans v. Mecklenburg County, 205 N.C. 560 (1934)

- Type: court opinion
- Issuer: Supreme Court of North Carolina (Harvard Caselaw Access Project)
- Date: 1934-01-10
- URL: https://static.case.law/nc/205/cases/0560-01.json
- Accessed: 2026-12-23
- File: b-hcap-evans-205nc560.txt
- Note: OCR text. Cites Public Laws 1931, ch. 430 and 1933, ch. 562; the acts themselves were not opened.

**Fact:** 1931 ch. 430 and 1933 ch. 562 in the chain of State school commission powers

> All the powers and duties conferred by the recent act and those previously conferred by law upon the State Board of Equalization are now vested in the State School Commission. Public Laws, 1927, chap. 256; Public Laws, 1929, chap. 245; Public Laws, 1931, chap. 430; Public Laws, 1933, chap. 562, sec. 2.

**Fact:** 1933 act intended to establish a uniform system

> These and other provisions of the act of 1933 (to which we need not particularly advert) including the clause which repeals all conflicting public, public-local, and private laws, indicate a legislative intent to annul or to subordinate to the new law all statutes relating to the public schools which were in effect at the time of its enactment and to establish a uniform system under which all the public schools of the State shall be conducted.

### B17a. Eugene G. Shaw, Commissioner of Revenue, The Sales Tax: Its History, Growth, Development, Problems, and Possibilities

- Type: agency document
- Issuer: N.C. Department of Revenue (on ncleg.gov file store)
- Date: undated; prepared for Governor W. Kerr Scott (in office 1949-1953)
- URL: https://webservices.ncleg.gov/ViewDocSiteFile/24453
- Accessed: 2026-12-23
- File: b-shaw-sales-tax-study.txt

**Fact:** 1933: local system threatened with collapse; retail sales tax passed as a temporary emergency measure (PDF p. 3)

> In 1933 our public school system in North Carolina, then supported principally on a local level, was threatened with collapse unless the State could take it over and find the money somewhere for its support. The property owners had reached the point where they were obliged to have some relief from ad valorem tax levies which they could not pay and who, by reason of their defaults, were threatened with tax foreclosures and mortgage foreclosures caused in part by tax defaults. Our legislature proceeded courageously but cautiously and in the face of bitter opposition, under the valiant leadership of Governor Ehringhaus, passed the retail sales tax as a temporary emergency measure, as will be indicated by words of preamble, such as “additional and extraordinary taxes” and “supreme emergencies in shrinkage of the ordinary revenues”.

**Fact:** Effective July 1, 1933 (PDF p. 3)

> In North Carolina our first sales tax became effective on July 1, 1933

**Fact:** First-year collections and schools (PDF p. 4)

> As previously stated our sales tax law became effective on July 1, 1933 and on June 30, 1934 we had collected and deposited to the credit of the State the sum of $6,011,700. That money was so badly needed for the support of our public schools

### B17b. Hoke County Board of Education v. State, No. 425A21-3 (2 April 2026), Earls, J., dissenting (history passage only)

- Type: court opinion (DISSENT)
- Issuer: Supreme Court of North Carolina
- Date: 2026-04-02
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=45764
- Accessed: 2026-12-23
- File: c-hoke-2026.txt
- Note: Saved by Part C; see Part C for the opinion URL. This passage is from a dissent, not the holding.

**Fact:** State assumed most school funding in the 1930s (PDF p. 182)

> The expanding constitutional authority of the State Board of Education tracked the State’s increasing role in public education funding. Specifically in the 1930s, when the education system looked unlikely to survive the cataclysmic economic conditions of the Great Depression, the State assumed responsibility for providing most of the funding for public schools. William W. Peek, N.C. Dep’t of Pub. Instruction, The History of Education in North Carolina 13–14 (1993),

## 5. School Budget and Fiscal Control Act

### B18a. S.L. 1975, ch. 437 (H.B. 47), School Budget and Fiscal Control Act, as enacted

- Type: public act
- Issuer: N.C. General Assembly
- Date: ratified 1975-05-29; main sections effective 1976-07-01
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/PDF/1975-1976/SL1975-437.pdf
- Accessed: 2026-12-23
- File: b-sl1975-c437.txt

**Fact:** Title (PDF p. 1)

> AN ACT TO BE KNOWN AS THE SCHOOL BUDGET AND FISCAL CONTROL ACT.

**Fact:** Uniform budgeting intent; local acts superseded (PDF p. 1)

> "§ 115-80. Uniform laws; local acts superseded — It is the intent of the General Assembly by enactment of this Article to prescribe for the public schools a uniform system of budgeting and fiscal control. To this end, all provisions of general laws and local acts in effect as of July 1, 1976, and in conflict with the provisions of this Article are repealed except local acts providing for the levy or for the levy and collection of school supplemental taxes. No local act enacted or taking effect after July 1, 1976, may be construed to modify, amend, or repeal any portion of this Article unless it expressly so provides by specific reference to the appropriate section.

**Fact:** 1975 dispute procedure: joint meeting, clerk of superior court arbitration (PDF p. 2)

> (b) If no agreement is reached at the joint meeting of the two boards, either board may refer the dispute to the clerk of superior court for arbitration within three days after the day of the joint meeting. The clerk shall render his decision on the matters in disagreement within 10 days after the day of the referral.

**Fact:** 1975 dispute procedure: appeal to superior court with jury; judgment ordering appropriation and tax levy (PDF p. 2)

> (c) Within 10 days after the date of award, either board may appeal the clerk's award to the Superior Court Division of the General Court of Justice. The court shall find the facts as to the amount of money necessary to maintain a system of free public schools, and the amount of money needed from the county to make up this total.

**Fact:** Effective date (PDF p. 2)

> Sections 1 through 14 and 15.1 of this act shall take effect on July 1, 1976.

### B19. G.S. 115C-423, definitions, including fiscal year

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-423.html
- Accessed: 2026-12-23
- File: b-gs-115c-423.txt

**Fact:** (4): fiscal year

> (4) "Fiscal year" is the annual period for the compilation of fiscal operations. The fiscal year begins on July 1 and ends on June 30.

### B19a. G.S. 115C-424, uniform system; local acts

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-424.html
- Accessed: 2026-12-23
- File: b-gs-115c-424.txt

**Fact:** Intent; supplemental tax local acts excepted

> It is the intent of the General Assembly by enactment of this Article to prescribe for the public schools a uniform system of budgeting and fiscal control. To this end, all provisions of general laws and local acts in effect as of July 1, 1976, and in conflict with the provisions of this Article are repealed except local acts providing for the levy or for the levy and collection of school supplemental taxes. No local act enacted or taking effect after July 1, 1976, may be construed to modify, amend, or repeal any portion of this Article unless it expressly so provides by specific reference to the appropriate section.

### B19b. G.S. 115C-425, annual balanced budget resolution

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-425.html
- Accessed: 2026-12-23
- File: b-gs-115c-425.txt

**Fact:** (a)-(c)

> (a) Each local school administrative unit shall operate under an annual balanced budget resolution adopted and administered in accordance with this Article. A budget resolution is balanced when the sum of estimated net revenues and appropriated fund balances is equal to appropriations. Appropriated fund balance in any fund shall not exceed the sum of cash and investments minus the sum of liabilities, encumbrances, and deferred revenues arising from cash receipts, as those figures stand at the close of the fiscal year next preceding the budget year. The budget resolution shall cover one fiscal year. (b) It is the intent of this Article that all moneys received and expended by a local school administrative unit should be included in the school budget resolution. Therefore, notwithstanding any other provisions of law, after July 1, 1976, no local school administrative unit may expend any moneys, regardless of their source (including moneys derived from federal, State, or private sources), except in accordance with a budget resolution adopted pursuant to this Article. (c) Subsection (b) of this section does not apply to funds of individual schools, as defined in G.S. 115C-448.

## 6. Budget calendar and county commissioners

### B20a. G.S. 115C-427, preparation and submission of budget

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-427.html
- Accessed: 2026-12-23
- File: b-gs-115c-427.txt

**Fact:** (a) and (b): superintendent, by May 1

> (a) Before the close of each fiscal year, the superintendent shall prepare a budget for the ensuing year for consideration by the board of education. The budget shall comply in all respects with the limitations imposed by G.S. 115C-432. (b) The budget, together with a budget message, shall be submitted to the board of education not later than May 1. The budget and budget message should, but need not, be submitted at a formal meeting of the board. The budget message should contain a concise explanation of the educational goals fixed by the budget for the budget year, should set forth the reasons for stated changes from the previous year in program goals, programs, and appropriation levels, and should explain any major changes in educational or fiscal policy.

### B20b. G.S. 115C-428, filing, publication, hearing

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-428.html
- Accessed: 2026-12-23
- File: b-gs-115c-428.txt

**Fact:** (a) and (b): filing and optional public hearing

> (a) On the same day that he submits the budget to the board of education, the superintendent shall file a copy of it in his office where it shall remain available for public inspection until the budget resolution is adopted. He may also publish a statement in a newspaper qualified under G.S. 1-597 to publish legal advertisements in the county that the budget has been submitted to the board of education, and is available for public inspection in the office of the superintendent of schools. The statement should also give notice of the time and place of the budget hearing authorized by subsection (b) of this section. (b) Before submitting the budget to the board of county commissioners, the board of education may hold a public hearing at which time any persons who wish to be heard on the school budget may appear.

### B20c. G.S. 115C-429, approval; submission to commissioners; commissioners' action

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-429.html
- Accessed: 2026-12-23
- File: b-gs-115c-429.txt
- Note: The page prints two versions. Quotes are from the one marked "Effective June 30, 2023".

**Fact:** (a): to commissioners by May 15 or later date, with school performance data

> (a) Upon receiving the budget from the superintendent and following the public hearing authorized by G.S. 115C-428(b), if one is held, the board of education shall consider the budget, make such changes therein as it deems advisable, and submit the entire budget as approved by the board of education to the board of county commissioners not later than May 15, or such later date as may be fixed by the board of county commissioners. At the time of submission of the budget, the board of education shall also submit to the board of county commissioners in writing the academic performance of the schools in the local school administrative unit, including the school performance grades of each school, any schools identified as low-performing or continually low-performing, and efforts by the local board of education to improve those identified schools' performance. The local board of education shall present the academic performance information at a public meeting upon the request of the board of commissioners.

**Fact:** (b): commissioners act by July 1 or later agreed date; may allocate by purpose, function or project

> (b) The board of county commissioners shall complete its action on the school budget on or before July 1, or such later date as may be agreeable to the board of education. The commissioners shall determine the amount of county revenues to be appropriated in the county budget ordinance to the local school administrative unit for the budget year. The board of county commissioners may, in its discretion, allocate part or all of its appropriation by purpose, function, or project as defined in the uniform budget format.

**Fact:** (c)-(e): records; no duty to fund certain deficits; city appropriations

> (c) The board of county commissioners shall have full authority to call for, and the board of education shall have the duty to make available to the board of county commissioners, upon request, all books, records, audit reports, and other information bearing on the financial operation of the local school administrative unit. (d) Nothing in this Article shall be construed to place a duty on the board of commissioners to fund a deficit incurred by a local school administrative unit through failure of the unit to comply with the provisions of this Article or rules and regulations issued pursuant hereto, or to provide moneys lost through misapplication of moneys by a bonded officer, employee or agent of the local school administrative unit when the amount of the fidelity bond required by the board of education was manifestly insufficient. (e) A local board of education may request appropriations directly from a city, as authorized by G.S. 160A-700.

### B20d. G.S. 115C-430, apportionment among units in one county

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-430.html
- Accessed: 2026-12-23
- File: b-gs-115c-430.txt

**Fact:** Per-membership apportionment and the supplemental-tax exception

> If there is more than one local school administrative unit in a county, all appropriations by the county to the local current expense funds of the units, except appropriations funded by supplemental taxes levied less than countywide pursuant to a local act of G.S. 115C-501 to 115C-511, must be apportioned according to the membership of each unit. County appropriations are properly apportioned when the dollar amount obtained by dividing the amount so appropriated to each unit by the total membership of the unit is the same for each unit. The total membership of the local school administrative unit is the unit's average daily membership for the budget year to be determined by and certified to the unit and the board of county commissioners by the State Board of Education.

### B20e. G.S. 115C-432, budget resolution

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-432.html
- Accessed: 2026-12-23
- File: b-gs-115c-432.txt

**Fact:** (a): adoption after appropriations or capital appeal

> (a) After the board of county commissioners has made its appropriations to the local school administrative unit, or after the appeal procedure set out in G.S. 115C-431 for the capital outlay fund has been concluded, the board of education shall adopt a budget resolution making appropriations for the budget year in such sums as the board may deem sufficient and proper. The budget resolution shall conform to the uniform budget format established by the State Board of Education.

**Fact:** (b)(1)-(9): limits

> (b) The following directions and limitations shall bind the board of education in adopting the budget resolution: (1) If the county budget ordinance allocates appropriations to the local school administrative unit pursuant to G.S. 115C-429(b), the school budget resolution shall conform to that allocation. The budget resolution may be amended to change allocated appropriations only in accordance with G.S. 115C-433. (2) Subject to the provisions of G.S. 115C-429(d), the full amount of any lawful deficit from the prior fiscal year shall be appropriated. (3) Contingency appropriations in a fund may not exceed five percent (5%) of the total of all other appropriations in that fund. Each expenditure to be charged against a contingency appropriation shall be authorized by resolution of the board of education, which resolution shall be deemed an amendment to the budget resolution, not subject to G.S. 115C-429(b) and 115C-433(b), setting up or increasing an appropriation for the object of expenditure authorized. The board of education may authorize the superintendent to authorize expenditures from contingency appropriations subject to such limitations and procedures as it may prescribe. Any such expenditure shall be reported to the board of education at its next regular meeting and recorded in the minutes. (4) Sufficient funds to meet the amounts to be paid during the fiscal year under continuing contracts previously entered into shall be appropriated. (5) The sum of estimated net revenues and appropriated fund balances in each fund shall be equal to appropriations in that fund. (6) No appropriation may be made that would require the levy of supplemental taxes pursuant to a local act or G.S. 115C-501 to 115C-511 in excess of the rate of tax approved by the voters, or the expenditure of revenues for purposes not permitted by law. (7) In estimating revenues to be realized from the levy of school supplemental taxes pursuant to a local act or G.S. 115C-501 to 115C-511, the estimated percentage of collection may not exceed the percentage of that tax actually realized in cash during the preceding fiscal year, or if the tax was not levied in the preceding fiscal year, the percentage of the general county tax levy actually realized in cash during the preceding fiscal year. (8) Amounts to be realized from collection of supplemental taxes levied in prior fiscal years shall be included in estimated revenues. (9) No appropriation may be made to or from the capital outlay fund to or from any other fund, except as permitted by G.S. 115C-433(d).

**Fact:** (c)-(d): local supplemental levy and filing

> (c) If the local school administrative unit levies its own supplemental taxes pursuant to a local act, the budget resolution shall make the appropriate tax levy in accordance with the local act, and the board of education shall notify the county or city that collects the levy in accordance with G.S. 159-14. (d) The budget resolution shall be entered in the minutes of the board of education, and within five days after adoption, copies thereof shall be filed with the superintendent, the school finance officer and the county finance officer.

### B20f. G.S. 115C-433, amendments and transfers

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-433.html
- Accessed: 2026-12-23
- File: b-gs-115c-433.txt

**Fact:** (a)-(b): amendments; commissioner approval for capital projects and 25% changes (threshold may be set as low as 10%)

> (a) Subject to the provisions of subsection (b) of this section, the board of education may amend the budget resolution at any time after its adoption, in any manner, so long as the resolution as amended continues to satisfy the requirements of G.S. 115C-425 and 115C-432. (b) If the board of county commissioners allocates part or all of its appropriations pursuant to G.S. 115C-429(b), the board of education must obtain the approval of the board of county commissioners for an amendment to the budget that (i) increases or decreases expenditures from the capital outlay fund for projects listed in G.S. 115C-426(f)(1) or (2), or (ii) increases or decreases the amount of county appropriation allocated to a purpose or function by twenty-five percent (25%) or more from the amount contained in the budget ordinance adopted by the board of county commissioners: Provided, that at its discretion, the board may in its budget ordinance specify a lesser percentage, so long as such percentage is not less than ten percent (10%).

**Fact:** (c): superintendent transfers

> (c) The board of education may by appropriate resolution authorize the superintendent to transfer moneys from one appropriation to another within the same fund, subject to such limitations and procedures as may be prescribed by the board of education or State or federal law or regulations. Any such transfers shall be reported to the board of education at its next regular meeting and shall be entered in the minutes.

**Fact:** (d): emergency transfers to or from capital outlay; 30 days, silence is approval

> (d) The board of education may amend the budget to transfer money to or from the capital outlay fund to or from any other fund, with the approval of the board of county commissioners, to meet emergencies unforeseen and unforeseeable at the time the budget resolution was adopted. When such an emergency arises, the board of education may adopt a resolution requesting approval from the board of commissioners for the transfer of a specified amount of money to or from the capital outlay fund to or from some other fund. The resolution shall state the nature of the emergency, why the emergency was not foreseen and was not foreseeable when the budget resolution was adopted, what specific objects of expenditure will be added or increased as a result of the transfer, and what objects of expenditure will be eliminated or reduced as a result of the transfer. A certified copy of this resolution shall be transmitted to the board of county commissioners for (its) approval and to the boards of education of all other local school administrative units in the county for their information. The board of commissioners shall act upon the request within 30 days after it is received by the clerk to the board of commissioners or the chairman of the board of commissioners, after having afforded the boards of education of all other local school administrative units in the county an opportunity to comment on the request. The board of commissioners may either approve or disapprove the request as presented. Upon either approving or disapproving the request, the board of commissioners shall forthwith so notify the board of education making the request and any other board of education that exercised its right to comment thereon. Upon receiving such notification, the board of education may proceed to amend the budget resolution in the manner indicated in the request. Failure of the board of county commissioners to act within the time allowed for approval or disapproval shall be deemed approval of the request. The time limit for action by the board of county commissioners may be extended by mutual agreement of the board of county commissioners and the board of education making the request. A budget resolution amended in accordance with this subsection need not comply with G.S. 115C-430.

### B20g. G.S. 115C-434, interim budget

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-434.html
- Accessed: 2026-12-23
- File: b-gs-115c-434.txt

**Fact:** If resolution is delayed past July 1

> In case the adoption of the budget resolution is delayed until after July 1, the board of education shall make interim appropriations for the purpose of paying salaries and the usual ordinary expenses of the local school administrative unit for the interval between the beginning of the fiscal year and the adoption of the budget resolution. Interim appropriations so made and expended shall be charged to the proper appropriations in the budget resolution.

### B20h. G.S. 115C-437, county remittance to the school finance officer

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-437.html
- Accessed: 2026-12-23
- File: b-gs-115c-437.txt

**Fact:** Timing of remittance; collection costs; monthly installments if no agreement

> Revenues accruing to the local school administrative unit by virtue of Article IX, Sec. 7, of the Constitution and taxes levied by or on behalf of the local school administrative unit pursuant to a local act or G.S. 115C-501 to 115C-511 shall be remitted to the school finance officer by the officer having custody thereof within 10 days after the close of the calendar month in which the revenues were received or collected. The clear proceeds of all penalties and forfeitures and of all fines collected for any breach of the penal laws of the State, as referred to in Article IX, Sec. 7 of the Constitution, shall include the full amount of all penalties, forfeitures or fines collected under authority conferred by the State, diminished only by the actual costs of collection, not to exceed ten percent (10%) of the amount collected. Revenues appropriated to the local school administrative unit by the board of county commissioners from general county revenues shall be made available to the school finance officer by such procedures as may be mutually agreeable to the board of education and the board of county commissioners, but if no such agreement is reached, these funds shall be remitted to the school finance officer by the county finance officer in monthly installments sufficient to meet its lawful expenditures from the county appropriation until the county appropriation to the local school administrative unit is exhausted. Each installment shall be paid not later than 10 days after the close of each calendar month. When revenue has been appropriated to the local school administrative unit by the board of county commissioners from funds which carry specific restrictions binding upon the county as recipient, the board of commissioners must inform the local school administrative unit in writing of those restrictions.

## 7. Disputes between school board and county commissioners

### B21. G.S. 115C-431, dispute resolution, as displayed online

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-431.html
- Accessed: 2026-12-23
- File: b-gs-115c-431.txt
- Note: History line ends 2018-83. S.L. 2026-41, s. 7.31(i) (B21b) strikes one statute reference in (b1)(1) and the online page has not been updated. No later-year formula change.

**Fact:** (a): trigger; joint meeting within seven days; mediator

> (a) If the board of education determines that the amount of money appropriated to the local current expense fund, or the capital outlay fund, or both, by the board of county commissioners is not sufficient to support a system of free public schools, the chairman of the board of education and the chairman of the board of county commissioners shall arrange a joint meeting of the two boards to be held within seven days after the day of the county commissioners' decision on the school appropriations. Prior to the joint meeting, the Senior Resident Superior Court Judge shall appoint a mediator unless the boards agree to jointly select a mediator. The mediator shall preside at the joint meeting and shall act as a neutral facilitator of disclosures of factual information, statements of positions and contentions, and efforts to negotiate an agreement settling the boards' differences. At the joint meeting, the entire school budget shall be considered carefully and judiciously, and the two boards shall make a good-faith attempt to resolve the differences that have arisen between them.

**Fact:** (b): mediation; rules

> (b) If no agreement is reached at the joint meeting of the two boards, the mediator shall, at the request of either board, commence a mediation immediately or within a reasonable period of time. The mediation shall be held in accordance with rules and standards of conduct adopted under Chapter 7A of the General Statutes governing mediated settlement conferences but modified as appropriate and suitable to the resolution of the particular issues in disagreement.

**Fact:** (b): working groups

> Unless otherwise agreed upon by both boards, the following individuals shall constitute the two working groups empowered to represent their respective boards during the mediation: (1) The chair of each board or the chair's designee; (2) The superintendent of the local school administrative unit and the county manager or either's designee; (3) The finance officer of each board; and (4) The attorney for each board.

**Fact:** (b): private proceedings, evidence, testimony

> Members of both boards, their chairs, and representatives shall cooperate with and respond to all reasonable requests of the mediator to participate in the mediation. Notwithstanding Article 33C of Chapter 143 of the General Statutes, the mediation proceedings involving the two working groups shall be conducted in private. Evidence of statements made and conduct occurring in a mediation are not subject to discovery and are inadmissible in any court action. However, no evidence otherwise discoverable is inadmissible merely because it is presented or discussed in a mediation. The mediator shall not be compelled to testify or produce evidence concerning statements made and conduct occurring in a mediation in any civil proceeding for any purpose, except disciplinary hearings before the State Bar or any agency established to enforce standards of conduct for mediators. Reports by members of either working group to their respective boards shall be made in compliance with Article 33C of Chapter 143 of the General Statutes.

**Fact:** (b): August 1 end; impasse; continuation and prior-year appropriation

> Unless both boards agree otherwise, or unless the boards have already resolved their dispute, the mediation shall end no later than August 1. The mediator shall have the authority to determine that an impasse exists and to discontinue the mediation. The mediation may continue beyond August 1 provided both boards agree. If both boards agree to continue the mediation beyond August 1, the board of county commissioners shall appropriate to the local school administrative unit for deposit in the local current expense fund a sum of money sufficient to equal the local contribution to this fund for the previous year.

**Fact:** (b): board approval; announcement; no recommendations; costs shared

> If the working groups reach a proposed agreement, the terms and conditions must be approved by each board. If no agreement is reached, the mediator shall announce that fact to the chairs of both boards, the Senior Resident Superior Court Judge, and the public. The mediator shall not disclose any other information about the mediation. The mediator shall not make any recommendations or public statement of findings or conclusions. The local board of education and the board of county commissioners shall share equally the mediator's compensation and expenses. The mediator's compensation shall be determined according to rules adopted under Chapter 7A of the General Statutes.

**Fact:** (b1): first and second disputed years, formula

> (b1) If agreement is not reached in mediation on the amount of money appropriated to the local current expense fund, and the amount to be appropriated has not been calculated pursuant to this subsection for longer than the prior year, the sum to be appropriated for the budget year in dispute shall be calculated as follows: (1) The amount of moneys appropriated to the local current expense fund by the board of county commissioners in the prior fiscal year that are expended in that year by the local school administrative unit or transferred as required by G.S. 115C-75.10, 115C-218.105, 115C-238.70, and 116-239.11 shall be divided by the sum of the following: the average daily membership of the local school administrative unit plus the share of the average daily membership of any innovative, charter, regional, or laboratory school whose students reside in the local school administrative unit for the prior school year. (2) The amount from subdivision (1) of this subsection, rounded to the nearest penny, shall then be multiplied by the sum of one plus the twelve month percent change in the second quarter Employment Cost Index for elementary and secondary school workers as reported by the Federal Bureau of Labor Statistics. (3) The amount from subdivision (2) of this subsection, rounded to the nearest penny, shall then be multiplied by the sum of the following: the allotted average daily membership for the school year plus the share of the average daily membership of any innovative, charter, regional, or laboratory school whose students reside in the local school administrative unit for the budget year in dispute.

**Fact:** (b1): the appropriation sentence

> The board of county commissioners shall appropriate to the local current expense fund the sum from subdivision (3) of this subsection, rounded to the nearest penny, to the local board of education for the budget year in dispute.

**Fact:** (b2): third year after two years of formula: ECI change increased by 3%

> (b2) If agreement is not reached in mediation, and the amount to be appropriated has been calculated pursuant to subsection (b1) of this section to the local current expense fund for the prior two years, the sum to be appropriated for the budget year in dispute shall be calculated as follows: (1) The amount of moneys appropriated to the local current expense fund by the board of county commissioners in the prior fiscal year that are expended in the prior fiscal year by the local school administrative unit and transferred as required by G.S. 115C-75.10, 115C-218.105, 115C-238.70, and 116-239.11 shall be divided by the sum of the following: the average daily membership plus the share of the average daily membership of any innovative, charter, regional, or laboratory school whose students reside in the local school administrative unit for the prior school year. (2) The twelve month percent change in the second quarter Employment Cost Index for elementary and secondary school workers as reported by the Federal Bureau of Labor Statistics shall be increased by three percent (3%). (3) The amount from subdivision (1) of this subsection, rounded to the nearest penny, shall then be multiplied by the sum of one plus the sum from subdivision (2) of this subsection, rounded to the nearest penny. (4) The amount from subdivision (3) of this subsection shall then be multiplied by the sum of the following: the allotted average daily membership for the school year plus the share of the average daily membership of any innovative, charter, regional, or laboratory school whose students reside in the local school administrative unit for the budget year in dispute.

**Fact:** (b2): the appropriation sentence

> The board of county commissioners shall appropriate to the local current expense fund the sum from subdivision (4) of this subsection, rounded to the nearest penny, to the local board of education for the budget year in dispute.

**Fact:** (b3): no lawsuit over the formula amount

> (b3) Neither the local board of education nor the board of county commissioners shall file any legal action challenging the determination as to the funds to be appropriated by the board of county commissioners to the local current expense fund in accordance with the formulas found in subsections (b1) and (b2) of this section.

**Fact:** (c): capital outlay action within five days; jury; findings; judgment

> (c) Within five days after an announcement of no agreement on the amount of money to be appropriated to the capital outlay fund by the mediator, the local board of education may file an action in the superior court division of the General Court of Justice. Either board has the right to have the issues of fact tried by a jury. When a jury trial is demanded, the cause shall be set for the first succeeding term of the superior court in the county, and shall take precedence over all other business of the court. However, if the judge presiding certifies to the Chief Justice of the Supreme Court, either before or during the term, that because of the accumulation of other business, the public interest will be best served by not trying the cause at the term next succeeding the filing of the action, the Chief Justice shall immediately call a special term of the superior court for the county, to convene as soon as possible, and assign a judge of the superior court or an emergency judge to hold the court, and the cause shall be tried at this special term. The judge shall find, or if the issue is submitted to the jury, the jury shall find the amount of money legally necessary from the board of county commissioners to provide the local school administrative units with buildings suitably equipped, as required by G.S. 115C-521, in order to maintain a system of free public schools as defined by State law and State Board of Education policy. In making the finding, the judge or the jury shall consider the educational goals and policies of the State and the local board of education, the budgetary request of the local board of education, the financial resources of the county and the local board of education, and the fiscal policies of the board of county commissioners and the local board of education. All findings of fact in the superior court, whether found by the judge or a jury, shall be conclusive. When the facts have been found, the court shall give judgment ordering the board of county commissioners to appropriate a sum certain to the local school administrative unit for the amount of money to be appropriated to the capital outlay fund and to levy such taxes on property as may be necessary to make up this sum when added to other revenues available for the purpose.

**Fact:** (d): appeal within 10 days; no offset in later years

> (d) An appeal from the judgement entered as provided in subsection (c) of this section may be taken to the appellate division of the General Court of Justice, and notice of appeal shall be given in writing within 10 days after entry of the judgment. All papers and records relating to the case shall be considered a part of the record on appeal. The conclusion of the school or fiscal year shall not be deemed to resolve the question in controversy between the parties while an appeal is still pending. Any final judgment shall be legally binding on the parties at the conclusion of the appellate process. The payment of any final judgment by the county in favor of the local school administrative unit shall not be considered, or used in any manner, to deny or reduce appropriations to the local school administrative unit by the county in fiscal years subsequent to the one at issue to offset such payment of a final judgment.

**Fact:** (e): supplementary tax levy

> (e) If, in an action filed under subsection (c) of this section, the final judgment of the General Court of Justice is rendered after the due date prescribed by law for property taxes, the board of county commissioners is authorized to levy such supplementary taxes as may be required by the judgment,

### B21a. S.L. 2018-83 (H.B. 1031)

- Type: public act
- Issuer: N.C. General Assembly
- Date: approved 2018-06-25
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2017-2018/SL2018-83.html
- Accessed: 2026-12-23
- File: b-sl2018-83.txt

**Fact:** Title: repeals suit over sufficiency, adds formula, on PED oversight committee recommendation

> AN ACT repealing the statutory authority for a local board of education to file a legal action challenging the sufficiency of the funds appropriated by the board of county commissioners, providing a formula for determining the amount of funds to be appropriated in the event A budget dispute cannot be resolved by mediation, and establishing a working group to address fund balances maintained by local boards of education, AS RECOMMENDED BY THE JOINT LEGISLATIVE PROGRAM EVALUATION OVERSIGHT COMMITTEE.

**Fact:** s. 3(a)(2): working group on capital disputes

> (2) Relating to capital outlay funds, a mechanism for calculation by formula or other means to resolve disputes related to capital outlay as alternatives to litigation.

**Fact:** s. 3(b)-4: report date; applies to budget ordinances adopted on or after effective date

> SECTION 3.(b) No later than March 30, 2019, the working group shall report its findings and recommendations, including statutory parameters and any proposed legislation, to the Joint Legislative Education Oversight Committee. SECTION 4. This act is effective when it becomes law. Sections 1 and 2 apply beginning with budget ordinances adopted on or after that date.

### B21b. S.L. 2026-41 (S.B. 257), s. 7.31(i): amendment to 115C-431(b1)(1)

- Type: public act
- Issuer: N.C. General Assembly
- Date: approved 2026-07-07; effective 2026-07-01 unless otherwise provided (s. 45.8)
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html
- Accessed: 2026-12-23
- File: b-sl2026-41-excerpt.txt
- Note: Strikes the reference to 115C-238.70 (regional schools, recodified). (b2)(1) is not amended.

**Fact:** s. 7.31(i)

> SECTION 7.31.(i) G.S. 115C‑431(b1)(1) reads as rewritten: "(1) The amount of moneys appropriated to the local current expense fund by the board of county commissioners in the prior fiscal year that are expended in that year by the local school administrative unit or transferred as required by G.S. 115C‑75.10, 115C‑218.105, [[STRUCK: 115C-238.70, ]] and 116‑239.11 shall be divided by the sum of the following: the average daily membership of the local school administrative unit plus the share of the average daily membership of any innovative, charter, regional, or laboratory school whose students reside in the local school administrative unit for the prior school year."

**Fact:** s. 45.8 effective date

> SECTION 45.8. Except as otherwise provided, this act becomes effective July 1, 2026.

### B22. Program Evaluation Division, Report No. 2017-05, Local Education Funding Dispute Resolution

- Type: agency document (legislative evaluation)
- Issuer: N.C. General Assembly Program Evaluation Division
- Date: 2017-05-01
- URL: https://sites.ncleg.gov/ped/wp-content/uploads/sites/11/2022/07/Dispute_Resolution_Report.pdf
- Accessed: 2026-12-23
- File: b-ped-2017-05.txt

**Fact:** Summary finding (PDF p. 4)

> North Carolina’s dispute resolution process is effective and economical, but the litigation phase could be eliminated. The dispute resolution process is used infrequently and seldom reaches the litigation phase; when the process has been used the outcomes have not historically favored either party and may serve to improve future budgeting efforts. The cost of the process represents a fraction of total county funding for local boards of education, but litigation is costly and time-consuming. North Carolina and Tennessee are the only states with elected school boards that are fiscally dependent on county commissioners; whereas North Carolina has a dispute resolution process that can involve litigation, Tennessee uses a default funding mechanism to avoid litigation.

**Fact:** Use 1997-2015: 40 times, 1.9% of budgets (PDF p. 12)

> Between 1997 and 2015, the local education funding dispute resolution process was used 40 times, or in 1.9% of local K-12 education budget resolutions. Between 1997 and 2015, the 115 Local Education Agencies (LEAs) passed a total of 2,070 local budget resolutions. In that timeframe, the local funding dispute resolution process was initiated 40 times, or for 1.9% of budget resolutions.

**Fact:** Litigation only 4 times (PDF p. 13)

> used, litigation has been necessary on only 4 occasions.

### B22a. PED Report No. 2017-05, recommendations (excerpt file)

- Type: agency document
- Issuer: N.C. General Assembly Program Evaluation Division
- Date: 2017
- URL: https://sites.ncleg.gov/ped/wp-content/uploads/sites/11/2022/07/Dispute_Resolution_Recommendations.pdf
- Accessed: 2026-12-23
- File: b-ped-2017-05-recs.txt
- Note: PED proposed a default mechanism for operating AND capital; S.L. 2018-83 applied a formula to current expense only and left the capital action in place.

**Fact:** Proposed default mechanism: three-year framework (PDF p. 1)

> The default funding mechanism establishes a consecutive three-year framework for settling recurring local education funding disputes. The board of county commissioners would appropriate local education funds as determined by the default funding mechanism once it has been triggered.

**Fact:** First disputed year covered operating and capital (PDF p. 2)

> disputed budget year would be the previous year’s expenditures for operating and capital expenses adjusted by changes in the projected average daily membership (ADM) for the Local Education Agency (LEA) and changes in an employment cost index of salaries and wages for elementary and secondary school personnel.

## 8. Local revenue

### B23. G.S. 115C-501, supplemental school tax elections

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-501.html
- Accessed: 2026-12-23
- File: b-gs-115c-501.txt

**Fact:** (a): supplemental tax by vote; uses

> (a) To Vote a Supplemental Tax. - Elections may be called by the local tax-levying authority to ascertain the will of the voters as to whether there shall be levied and collected a special tax in the several local school administrative units, districts, and other school areas, including districts formed from contiguous counties, to supplement the funds from State and county allotments and thereby operate schools of a higher standard by supplementing any item of expenditure in the school budget. When supplementary funds are authorized by the carrying of such an election, such funds may be used to employ additional teachers other than those allotted by the State, to teach any grades or subjects or for kindergarten instruction, to establish and maintain approved summer schools, to make the contribution to the Teachers' and State Employees' Retirement System of North Carolina for such teachers, or for any object of expenditure: Provided, that elections may be called to ascertain the will of the voters of an entire county, as to whether there shall be levied and collected a special tax on all the taxable property within the county for the purposes enumerated in this subsection. In such event, the supplemental tax shall be apportioned among the local school administrative units in the county pursuant to G.S. 115C-430.

**Fact:** (b) and (e): increase; abolish

> (b) To Increase a Supplemental Tax Rate. - Elections may be called in any school area which has previously voted a supplemental tax of less than the maximum for the purpose of increasing the rate of tax previously voted but not to exceed the maximum.

**Fact:** (e): abolish

> (e) To Abolish a Special School Tax. - Elections may be called in any local school administrative unit, district or other school area which has previously voted a supplemental tax, to ascertain the will of the people as to whether such tax shall be abolished.

### B24. G.S. 115C-502, maximum rate and frequency

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-502.html
- Accessed: 2026-12-23
- File: b-gs-115c-502.txt

**Fact:** (a): 50 cents, or 60 cents where population at least 100,000; (b) six-month wait

> (a) A tax for supplementing the public school budget shall not exceed fifty cents (50¢) on the one-hundred-dollar ($100.00) value of property subject to taxation by the local school administrative unit: Provided, that in any local school administrative unit, district, or other school area having a total population of not less than 100,000 said local annual tax that may be levied shall not exceed sixty cents (60¢) on one-hundred-dollars ($100.00) valuation of said property. (b) If a majority of those who vote in any election called pursuant to the provisions of this Article do not vote in favor of the purpose for which such election is called, another election for the same purpose shall not be called for and held in the same local school administrative unit, district, or area until the lapse of six months after the prior election. However, the foregoing time limitation shall not apply to any election held in a local school administrative unit, district, or other school area which is larger or smaller than the local school administrative unit, district, or area in which the prior election was held, or to any election held for a different purpose than the prior election.

### B25. G.S. 115C-511, levy and collection

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-511.html
- Accessed: 2026-12-23
- File: b-gs-115c-511.txt

**Fact:** (a)-(c): commissioners may approve or disapprove in whole or part

> (a) If a local school administrative unit or district has voted a tax to operate schools of a higher standard than that provided by State and county support, the board of county commissioners of each county in which the local school administrative unit is located is authorized to levy a tax on all property having a situs in the local school administrative unit for the purpose of supplementing the local current expense fund, the capital outlay fund, or both. (b) Before April 15 of each year, the tax supervisor of each county in which the local school administrative unit is located shall certify to the superintendent of schools an estimate of the total assessed value of property in the county subject to taxation on behalf of the local school administrative unit and any districts therein pursuant to this Article. The board of education, in the budget it submits to the board of county commissioners, shall request the rate of ad valorem tax it wishes to have levied on its behalf as a school supplemental tax, not in excess of the rate approved by the voters. The board of county commissioners may approve or disapprove this request in whole or in part, and may levy such rate of supplemental tax as it may find to be in the best interests of the taxpayers and the public schools, not in excess of the rate requested by the board of education. Upon approving a supplemental tax levy pursuant to this section, the board of county commissioners shall cause the school supplemental tax to be computed for all property subject thereto. The taxes thus computed shall be shown separately on the county tax receipts for the fiscal year, and the county shall collect the school supplemental tax in the same manner that county taxes are collected. Collections shall be remitted to the local school administrative unit within 10 days after the close of each calendar month. Partial payments shall be proportionately divided between the county and the local school administrative unit. The board of county commissioners may, in its discretion, deduct from the proceeds of the school supplemental tax the actual additional cost to the county of levying, computing, billing, and collecting the tax. (c) It shall be unlawful for any part of a tax levied pursuant to this Article to be used for any purpose other than those purposes authorized by the election in the unit or district.

### B26. G.S. 115C-452, fines and forfeitures

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-452.html
- Accessed: 2026-12-23
- File: b-gs-115c-452.txt

**Fact:** Court fines go to the county finance officer and are split by projected ADM

> The clear proceeds of all penalties and forfeitures and of all fines collected in the General Court of Justice in each county shall be remitted by the clerk of the superior court to the county finance officer, who shall forthwith determine what portion of the total is due to each local school administrative unit in the county and remit the appropriate portion of the amount to the finance officer of each local school administrative unit. Fines and forfeitures shall be apportioned according to the projected average daily membership of each local school administrative unit as determined by and certified to the local school administrative units and the board of county commissioners by the State Board of Education pursuant to G.S. 115C-430.

### B26a. G.S. 115C-457.1, Civil Penalty and Forfeiture Fund

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-457.1.html
- Accessed: 2026-12-23
- File: b-gs-115c-457.1.txt

**Fact:** (a)-(b)

> (a) There is created the Civil Penalty and Forfeiture Fund. The Fund shall consist of the clear proceeds of all civil penalties, civil forfeitures, and civil fines that are collected by a State agency and that the General Assembly is authorized to place in a State fund pursuant to Article IX, Section 7(b) of the Constitution. (b) The Fund shall be administered by the Office of State Budget and Management. The Fund and all interest accruing to the Fund shall be faithfully used exclusively for maintaining free public schools.

### B26b. G.S. 115C-457.2, remittance

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-457.2.html
- Accessed: 2026-12-23
- File: b-gs-115c-457.2.txt

**Fact:** State agency civil penalties remitted; collection cost cap 20%

> The clear proceeds of all civil penalties, civil forfeitures, and civil fines that are collected by a State agency and that the General Assembly is authorized to place in a State fund pursuant to Article IX, Section 7(b) of the Constitution shall be remitted to the Office of State Budget and Management by the officer having custody of the funds within 10 days after the close of the calendar month in which the revenues were received or collected. Notwithstanding any other law, all such funds shall be deposited in the Civil Penalty and Forfeiture Fund. The clear proceeds of these funds include the full amount of all civil penalties, civil forfeitures, and civil fines collected under authority conferred by the State, diminished only by the actual costs of collection, not to exceed twenty percent (20%) of the amount collected. The collection cost percentage to be used by a State agency shall be established and approved by the Office of State Budget and Management on an annual basis based upon the computation of actual collection costs by each agency for the prior fiscal year.

### B26c. G.S. 115C-457.3, appropriation

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-457.3.html
- Accessed: 2026-12-23
- File: b-gs-115c-457.3.txt

**Fact:** (a)-(b): per pupil through the State Public School Fund

> (a) The General Assembly shall appropriate moneys in the Civil Penalty and Forfeiture Fund in the Current Operations Appropriations Act. These appropriations shall be made to the State Public School Fund for allotment by the State Board of Education, on behalf of the counties, to local school administrative units on a per pupil basis in accordance with Article IX, Section 7(b) of the North Carolina Constitution. (b) In accordance with subsection (a) of this section, the State Board of Education shall allocate these funds according to the allotted average daily membership of each local school administrative unit as determined by and certified to the local school administrative units and the board of county commissioners by the State Board pursuant to G.S. 115C-430.

### B27. G.S. 105-487, Article 40 half-cent: school capital share

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-487.html
- Accessed: 2026-12-23
- File: b-gs-105-487.txt

**Fact:** (a): 40% first five years, 30% after

> (a) Except as provided in subsection (c), forty percent (40%) of the revenue received by a county from additional one-half percent (1/2%) sales and use taxes levied under this Article during the first five fiscal years in which the additional taxes are in effect in the county and thirty percent (30%) of the revenue received by a county from these taxes after the first five fiscal years in which the taxes are in effect in the county may be used by the county only for public school capital outlay purposes as defined in G.S. 115C-426(f) or to retire any indebtedness incurred by the county for these purposes.

**Fact:** (c): petition to use for other purposes

> (c) The Local Government Commission may, upon petition by a county, authorize the county to use part or all its tax revenue, otherwise required by subsection (a) of this section to be used for public school capital needs, for any lawful purpose. The petition shall be in the form of a resolution adopted by the Board of County Commissioners and transmitted to the Local Government Commission. The petition shall demonstrate that the county can provide for its public school capital needs without restricting the use of part or all of the designated amount of the additional one-half percent (½%) sales and use tax revenue for that purpose.

### B28. G.S. 105-502, Article 42 half-cent: school capital share

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-502.html
- Accessed: 2026-12-23
- File: b-gs-105-502.txt

**Fact:** (a): 60% of the specified revenue

> (a) Restriction. - The county must use sixty percent (60%) of the amount of revenue specified in this subsection for public school capital outlay purposes as defined in G.S. 115C-426(f) or to retire any indebtedness incurred by the county for these purposes during the period beginning five years prior to the date the taxes took effect: (1) The amount of revenue the county receives under this Article. (2) If the amount allocated to the county under G.S. 105-486 is greater than the amount allocated to the county under G.S. 105-501(a), the difference between the two amounts.

**Fact:** (b): petition exception

> (b) Exception. - The Local Government Commission may, upon petition by a county, authorize a county to use part or all of the revenue, otherwise required by subsection (a) to be used for public school capital outlay purposes, for any lawful purpose. The petition must be in the form of a resolution adopted by the Board of County Commissioners and transmitted to the Local Government Commission. The petition must demonstrate that the county can provide for its public school capital needs without restricting the use of part or all of the specified revenue for these purposes.

### B29. G.S. 105-538, Article 46 quarter-cent county sales tax (administration)

- Type: statute
- Issuer: N.C. General Assembly
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_105/GS_105-538.html
- Accessed: 2026-12-23
- File: b-gs-105-538.txt
- Note: No school earmark appears in the sections opened (105-535, 105-538). The whole Article was not checked.

**Fact:** Allocation to counties, not divided with municipalities

> The Secretary shall not divide the amount allocated to a county between the county and the municipalities within the county.

### B30. G.S. 115C-440.1, report on county capital spending

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-440.1.html
- Accessed: 2026-12-23
- File: b-gs-115c-440.1.txt

**Fact:** (a): purpose of Article 42 is to add to prior capital spending

> (a) It is the purpose of Article 42 of Chapter 105 of the General Statutes for counties to appropriate funds generated under that Article to increase the level of county spending for public elementary and secondary school capital outlay (including retirement of indebtedness incurred by the county for this purpose) above and beyond the level of spending prior to the levy of the additional tax authorized under that Article.

**Fact:** (c): board petition to Local Government Commission on inadequate capital funds

> (c) Any local board of education may petition the Local Government Commission to make a finding that the funds provided by a county for public school capital outlay purposes are, within the financial resources available and consistent with the fiscal policies of the Board of County Commissioners, inadequate to meet the public school capital outlay needs within that county and that the Board of County Commissioners has not complied with the requirements or intent of this Article. The petition shall be in the form prescribed by the Commission. In making its finding, the Commission shall consider the facts it is required to report under subsection (b) of this section, as well as any other information it deems necessary. The Commission shall report its findings on such petition, together with any recommendations it deems appropriate, to the Joint Legislative Commission on Governmental Operations.

### B31. G.S. 18C-164, lottery net revenue

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_18C-164.html
- Accessed: 2026-12-23
- File: b-gs-18c-164.txt

**Fact:** (b1)-(b3): appropriation, reserve, remainder to Needs-Based Fund

> (b1) Net revenues credited to the Education Lottery Fund shall be appropriated in an amount equal to the amount appropriated from the Education Lottery Fund. (b2) The Office of State Budget and Management shall transfer any net revenues remaining in the Education Lottery Fund after the appropriations made pursuant to subsection (b1) of this section to the Education Lottery Reserve Fund, a special revenue fund, necessary to maintain a minimum balance in an amount equal to five percent (5%) of net revenue credited to the Education Lottery Fund from the State Lottery Fund during the previous fiscal year. (b3) Any net revenues remaining after appropriation pursuant to subsection (b1) of this section and transfer pursuant to subsection (b2) of this section are hereby appropriated to the Needs-Based Public School Capital Fund.

**Fact:** (c): General Assembly appropriates for education purposes

> (c) The General Assembly shall appropriate the remaining net revenue of the Education Lottery Fund annually in the Current Operations Appropriations Act for education-related purposes, based upon estimates of lottery net revenue to the Education Lottery Fund provided by the Office of State Budget and Management and the Fiscal Research Division of the Legislative Services Commission.

### B32a. G.S. 115C-546.1, Public School Building Capital Fund

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-546.1.html
- Accessed: 2026-12-23
- File: b-gs-115c-546.1.txt

**Fact:** (a) and (c)

> (a) There is created the Public School Building Capital Fund. The Fund shall be used to assist county governments in meeting their public school building capital needs.

### B32b. G.S. 115C-546.2, allocations, uses, matching

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-546.2.html
- Accessed: 2026-12-23
- File: b-gs-115c-546.2.txt

**Fact:** (b): permitted uses

> (b) Counties shall use monies previously credited to the Fund by the Secretary of Revenue pursuant to G.S. 115C-546.1(b) for capital outlay projects including the planning, construction, reconstruction, enlargement, improvement, repair, or renovation of public school buildings and for the purchase of land for public school buildings; for equipment to implement a local school technology plan; or for both.

**Fact:** (c): 1 local dollar per 3 State dollars for monies from former 115C-546.1(b)

> (c) Monies in the Fund previously credited to the Fund by the Secretary of Revenue pursuant to G.S. 115C-546.1(b) allocated for capital projects shall be matched on the basis of one dollar of local funds for every three dollars of State funds. Such monies in the Fund transferred to the State Technology Fund do not require a local match.

**Fact:** (d): lottery money per ADM, no match, no technology

> (d) If funds are appropriated from the Education Lottery Fund to the Public School Building Capital Fund, such funds shall be allocated for school capital construction projects on a per average daily membership basis according to the average daily membership for the budget year as determined and certified by the State Board of Education. (1), (2) Repealed by Session Laws 2013-360, s. 6.11(b), effective July 1, 2013. (3) No county shall have to provide matching funds required under subsection (c) of this section. (4) A county may use monies in this Fund to pay for school construction projects in local school administrative units and to retire indebtedness incurred for school construction projects. (5) A county may not use monies in this Fund to pay for school technology needs.

### B33. G.S. 115C-546.10, Needs-Based Public School Capital Fund (online text = S.L. 2026-50 version)

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-546.10.html
- Accessed: 2026-12-23
- File: b-gs-115c-546.10.txt

**Fact:** Priorities (1)-(7)

> There is created the Needs-Based Public School Capital Fund as an interest-bearing, nonreverting special fund in the Department of Public Instruction. The State Treasurer shall be the custodian of the Needs-Based Public School Capital Fund and shall deposit its assets with the North Carolina Investment Authority to invest these assets in accordance with Article 6 of Chapter 147 of the General Statutes. The Department of Public Instruction shall award grants from the Fund to counties to assist with their critical public school building capital needs in accordance with the following priorities: (1) Counties designated as development tier one areas. (2) Counties with greater need and less ability to generate sales tax and property tax revenue. (3) Counties with a high debt-to-tax revenue ratio. (4) The extent to which a project will address critical deficiencies in adequately serving the current and future student population. (5) Projects with new construction or complete renovation of existing facilities. (6) Projects that will consolidate two or more schools into one new facility. (7) Counties that have not received a grant under this Article in the previous three years.

### B33a. G.S. 115C-546.11, matching, uses, maximum awards

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-546.11.html
- Accessed: 2026-12-23
- File: b-gs-115c-546.11.txt

**Fact:** (a): eligibility under $40 billion; match table 0% to 35%

> (a) An eligible county awarded a grant under this Article shall provide local matching funds from county funds, other non-State funds, or a combination of these sources for the grant as provided in this section. An eligible county is a county with an adjusted market value of taxable real property of less than forty billion dollars ($40,000,000,000). The adjusted market value of taxable property in a county is equal to the county's assessed taxable real property value, using the latest available data published by the Department of Revenue, divided by the county's sales assessment ratio determined under G.S. 105-289(h). The amount of matching funds for a county awarded a grant shall be published annually by the Department of Public Instruction prior to any application period. The local match requirement applied to the project shall be based on the match requirement effective at the time of the grant award. The local match requirement is calculated as follows: Adjusted Market Value of Taxable Real Property Over Up to Percentage Match $0 $2 billion 0% $2 billion $10 billion 5% $10 billion $20 billion 15% $20 billion $30 billion 25% $30 billion $40 billion 35%

**Fact:** (b)-(c): permitted uses and maximum awards

> (b) Grant funds shall be used only for the construction of new school buildings and additions, repairs, and renovations. Grant funds shall not be used for real property acquisition or for capital improvements to administrative buildings. Grant funds shall be disbursed in a series of payments based on the progress of the project. To obtain a payment, the grantee shall submit a request for payment along with documentation of the expenditures for which the payment is requested and evidence that the matching requirement contained in subsection (a) of this section has been met. No portion of grant funds may be used to acquire a Leadership in Energy and Environmental Design (LEED) certification. (c) Maximum grant award amounts shall be determined as follows: (1) Up to forty-two million dollars ($42,000,000) for an elementary school. (2) Up to fifty-two million dollars ($52,000,000) for a middle school or a combination of an elementary and middle school. (3) Up to sixty-two million dollars ($62,000,000) for a high school.

### B33b. G.S. 115C-546.12, grant agreement

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-546.12.html
- Accessed: 2026-12-23
- File: b-gs-115c-546.12.txt

### B34. S.L. 2026-41: capital, lottery, Indian gaming and civil penalty appropriations (ss. 4.2-4.5, 5.5(b))

- Type: public act
- Issuer: N.C. General Assembly
- Date: approved 2026-07-07
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html
- Accessed: 2026-12-23
- File: b-sl2026-41-excerpt.txt
- Note: Table cells run together in the text: for each line the figures are FY2025-26 then FY2026-27. Read STRUCK/NEW marks: the earlier figure is replaced.

**Fact:** s. 4.2(a): Education Lottery Fund allocations (the table)

> SECTION 4.2.(a) Section 2A.1(a) of S.L. 2025‑89 reads as rewritten: "SECTION 2A.1.(a) The allocations made from the Education Lottery Fund for the 2025‑2027 fiscal biennium are as follows: FY 2025‑2026 FY 2026‑2027 Noninstructional Support Personnel $385,914,455 $385,914,455 Prekindergarten Program 78,252,110 78,252,110 Public School Building Capital Fund 100,000,000 100,000,000 Needs‑Based Public School Capital Fund 258,252,612 258,252,612 Public School Repair & Renovation 50,000,000 50,000,000 Scholarship Reserve Fund for Public Colleges and Universities 17,748,769 [[STRUCK: 17,748,769]] [[NEW: 2,697,968]] Children of Wartime Veterans Scholarship 11,070,964 11,070,964 School Transportation 182,193,702 [[STRUCK: 186,033,702]] [[NEW: 257,311,891]] TOTAL ALLOCATION $1,083,432,612 [[STRUCK: $1,087,272,612]] [[NEW: $1,143,500,000]] "

**Fact:** s. 4.2(b): FY2025-26 excess net revenue of $56,567,388 to transportation; rest to Needs-Based Fund

> SECTION 4.2.(b) Notwithstanding G.S. 18C‑164(b3), the sum of fifty‑six million five hundred sixty‑seven thousand three hundred eighty‑eight dollars ($56,567,388) in net revenues from the 2025‑2026 fiscal year, after appropriation pursuant to G.S. 18C‑164(b1) and transfer pursuant to G.S. 18C‑164(b2), shall be allocated to and remain available for school transportation for the 2026‑2027 fiscal year. Funds remaining after the allocation described in this subsection shall be appropriated to the Needs‑Based Public School Capital Fund.

**Fact:** s. 4.3(a): added sentence on counties with multiple units

> [[NEW: If a county has multiple local school administrative units, nothing in this section shall prohibit the eligibility for a grant under this Article if the county received a grant for a different local school administrative unit in a prior year.]]

**Fact:** s. 4.3(b): 2026-27 priority for career and technical centers

> SECTION 4.3.(b) For the 2026‑2027 fiscal year Needs‑Based Public School Capital Fund grant cycle, in addition to the priorities identified in G.S. 115C‑546.10, the Department shall prioritize awarding grants to proposed Career and Technical Education Centers that will serve an entire public school unit.

**Fact:** s. 4.4: Indian Gaming Education Revenue Fund

> SECTION 4.4. Section 2A.2(a) of S.L. 2025‑89 reads as rewritten: "SECTION 2A.2.(a) The allocations made from the Indian Gaming Education Revenue Fund for the 2025‑2027 fiscal biennium are as follows: FY 2025‑2026 FY 2026‑2027 [[STRUCK: Textbooks and Digital Resources]] [[NEW: Instructional Materials Allotment]] $10,000,000 $10,000,000 Classroom Materials Allotment 15,500,000 [[STRUCK: 3,500,000]] [[NEW: 9,000,000]] Total Appropriation $25,500,000 [[STRUCK: $13,500,000]] [[NEW: $19,000,000]] "

**Fact:** s. 4.5: Civil Penalty and Forfeiture Fund allocations

> SECTION 4.5. Section 2A.3(a) of S.L. 2025‑89 reads as rewritten: "SECTION 2A.3.(a) The allocations made from the Civil Penalty and Forfeiture Fund for the 2025‑2027 fiscal biennium are as follows: FY 2025‑2026 FY 2026‑2027 School Technology Fund $18,000,000 $18,000,000 Drivers Education 31,493,768 [[STRUCK: 31,493,768]] [[NEW: 32,493,768]] State Public School Fund 186,041,640 [[STRUCK: 166,041,640]] [[NEW: 196,506,232]] Total Appropriation $235,535,408 [[STRUCK: $215,535,408]] [[NEW: $247,000,000]] "

**Fact:** s. 5.5(b): Needs-Based Fund no longer interest-bearing; Treasurer custody struck

> SECTION 5.5.(b) Needs‑Based Public School Capital Fund. G.S. 115C‑546.10 reads as rewritten: " 115C‑546.10. Fund created; purpose; prioritization. There is created the Needs‑Based Public School Capital Fund [[NEW: (the Fund) ]] as [[STRUCK: an interest‑bearing, ]] [[NEW: a ]] nonreverting special fund in the Department of Public Instruction. [[STRUCK: The State Treasurer shall be the custodian of the Needs‑Based Public School Capital Fund and shall invest its assets in accordance with the provisions of G.S. 147‑69.2 and G.S. 147‑69.3. ]]

### B34a. S.L. 2026-50, s. 3.1(j): Needs-Based Fund investment through N.C. Investment Authority

- Type: public act
- Issuer: N.C. General Assembly
- Date: approved 2026-07-07, 9:48 a.m. (S.L. 2026-41 approved 10:30 a.m.)
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-50.html
- Accessed: 2026-12-23
- File: b-sl2026-50-excerpt.txt
- Note: CONFLICT with S.L. 2026-41, s. 5.5(b): one keeps the fund interest-bearing and moves investment to the Investment Authority; the other removes "interest-bearing" and the investment sentence. Codification not yet settled. Do not state whether the fund earns interest without checking.

**Fact:** s. 3.1(j)

> SECTION 3.1.(j) G.S. 115C‑546.10 reads as rewritten: " 115C‑546.10. Fund created; purpose; prioritization. There is created the Needs‑Based Public School Capital Fund as an interest‑bearing, nonreverting special fund in the Department of Public Instruction. The State Treasurer shall be the custodian of the Needs‑Based Public School Capital Fund and shall [[STRUCK: invest ]] [[NEW: deposit ]] its assets [[STRUCK: in accordance with the provisions of G.S. 147‑69.2 and G.S. 147‑69.3. ]] [[NEW: with the North Carolina Investment Authority to invest these assets in accordance with Article 6 of Chapter 147 of the General Statutes. ]]

## 9. Units, mergers

### B35. G.S. 115C-66, administrative units classified

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-66.html
- Accessed: 2026-12-23
- File: b-gs-115c-66.txt

**Fact:** County and city units treated alike

> Each county of the State shall be classified as a county school administrative unit, the schools of which, except in city administrative units, shall be under the general supervision and control of a county board of education with a county superintendent as the administrative officer. A city school administrative unit shall be classified as an area within a county or adjacent parts of two or more contiguous counties which has been or may be approved by the State Board of Education as such a unit for purposes of school administration. The general administration and supervision of a city administrative unit shall be under the control of a board of education with a city superintendent as the administrative officer. All local school administrative units, whether city or county, shall be dealt with by the State school authorities in all matters of school administration in the same way.

### B36. G.S. 115C-68.1, merger of units by commissioners

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-68.1.html
- Accessed: 2026-12-23
- File: b-gs-115c-68.1.txt

**Fact:** (a): merged unit must get at least the highest prior per-ADM local funding of the past five years

> (a) The board of commissioners of a county in which two or more local school administrative units are located, but all are located wholly within the county, may adopt a plan for the consolidation and merger of the units into a single countywide unit. The plan adopted under this subsection shall require that the county adopting the plan provide local funding per average daily membership to the resulting local school administrative unit for subsequent years of at least the highest level of any local school administrative unit in the county during the preceding five fiscal years before the merger.

## 10. Charter local share and state share

### B37. G.S. 115C-218.105, charter school funding, as displayed online

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-218.105.html
- Accessed: 2026-12-23
- File: b-gs-115c-218.105.txt
- Note: History ends 2025-80. S.L. 2026-41 ss. 7.57(b) and 7.59 (B38) are not yet shown.

**Fact:** (a)(1)-(3): State share

> (a) The State Board of Education shall allocate to each charter school: (1) An amount equal to the average per pupil allocation for average daily membership from the local school administrative unit allotments in which the charter school is located for each child attending the charter school except for the allocation for children with disabilities and for the allocation for children with limited English proficiency; (2) An additional amount for each child attending the charter school who is a child with disabilities; and (3) An additional amount for children with limited English proficiency attending the charter school, based on a formula adopted by the State Board.

**Fact:** (a): pro rata disability funds on transfer within first 60 days

> In the event a child with disabilities leaves the charter school and enrolls in a public school during the first 60 school days in the school year, the charter school shall return a pro rata amount of funds allocated for that child to the State Board, and the State Board shall reallocate those funds to the local school administrative unit in which the public school is located. In the event a child with disabilities enrolls in a charter school during the first 60 school days in the school year, the State Board shall allocate to the charter school the pro rata amount of additional funds for children with disabilities.

**Fact:** (a1)-(a2): withholding

> (a1) The State Board shall not withhold or reduce distribution of funds to a charter school for any reason except as provided in subsection (a2) of this section. (a2) The State Board shall withhold or reduce distribution of funds to a charter school if any of the following applies: (1) The change in funding is due to an annual adjustment based on enrollment or is a general adjustment to allocations that is not specific to the charter or actions of that charter school. (2) The Review Board notifies the State Board that the charter school has materially violated a term of its charter, has violated a State statute or federal law, or has had its charter terminated or nonrenewed. (3) The Review Board notifies the State Board that the charter school has failed to meet generally accepted standards of fiscal management or has violated a State or federal requirement for receipt of funds.

**Fact:** (b): use of State funds; no State money for ownership

> (b) Funds allocated by the State Board of Education may be used to enter into operational and financing leases for real property or mobile classroom units for use as school facilities for charter schools and may be used for payments on loans made to charter schools for facilities, equipment, or operations. However, State funds shall not be used to obtain any other interest in real property or mobile classroom units. The school also may own land and buildings it obtains through non-State sources. No indebtedness of any kind incurred or created by the charter school shall constitute an indebtedness of the State or its political subdivisions, and no indebtedness of the charter school shall involve or be secured by the faith, credit, or taxing power of the State or its political subdivisions. Every contract or lease into which a charter school enters shall include the previous sentence.

**Fact:** (b1): county capital funds for charters

> (b1) Counties may provide funds to charter schools by direct appropriation as set forth in G.S. 153A-461. These funds shall be used only for the following purposes: (1) The acquisition of real property for school purposes, including, but not limited to, school sites, playgrounds, and athletic fields. (2) The acquisition, construction, reconstruction, enlargement, renovation, or replacement of buildings and other structures, including, but not limited to, buildings for classrooms and laboratories, physical and vocational educational purposes, libraries, auditoriums, and gymnasiums. (3) The acquisition or replacement of furniture and furnishings, instructional apparatus, technology, data processing equipment, business machines, and similar items of furnishings and equipment.

**Fact:** (c): local per pupil share and 30-day deadlines

> (c) If a student attends a charter school, the local school administrative unit in which the child resides shall transfer to the charter school an amount equal to the per pupil share of the local current expense fund of the local school administrative unit for the fiscal year. The per pupil share of the local current expense fund shall be transferred to the charter school within 30 days of the later of (i) the receipt of monies into the local current expense fund or (ii) the receipt by a local school administrative unit of the enrollment verification and transfer request document as provided under subsections (c2) and (c3) of this section from the charter school. Charter schools shall send the enrollment verification and transfer request document to the local school administrative units on a monthly basis. If the local school administrative unit receives additional monies into the local current expense fund following the initial transfer to the charter school, the local school administrative unit shall transfer the per pupil share of those additional monies to the charter school within 30 days of receipt of those monies.

**Fact:** (c1): late fee 3%, interest 8%, exceptions

> (c1) If a local school administrative unit receives written notice directed to the superintendent and school finance officer from a charter school that the per pupil share of the local current expense fund has not been transferred as required by subsection (c) of this section, the local school administrative unit shall pay a late fee of three percent (3%) on the amount if the monies are not electronically transferred or, if mailed, not postmarked within 15 days of the notice. Interest on the amount owed to the charter school shall accrue at eight percent (8%) annually until the transfer is made. A local school administrative unit shall not owe late fees and interest on (i) any amounts not owed under subsection (c) of this section or (ii) per pupil amounts owed for any student whose information is ultimately shown to be materially incorrect on the enrollment verification and transfer request document shared with the local school administrative unit. A local school administrative unit shall be given an additional 30 days to make the transfer of the per pupil share of the local current expense fund to a charter school for any month in which the charter school fails to send the enrollment verification and transfer request document with the information required by subsection (c2) of this section.

**Fact:** (c4): mediation; disputed amount; supplemental tax only to charter in the district

> (c4) The local school administrative unit and charter school may use the process for mediation of differences between the Review Board and a charter school provided in G.S. 115C-218.95(d) to resolve differences on calculation and transference of the per pupil share of the local current expense fund. In the event the local school administrative unit and the charter school disagree on the amount owed to the charter school, the local school administrative unit may delay transfer of the disputed amount but shall not delay the transfer of the undisputed amount. The amount transferred under this subsection that consists of revenue derived from supplemental taxes shall be transferred only to a charter school located in the tax district for which these taxes are levied and in which the student resides.

**Fact:** (d): information the unit must provide

> (d) The local school administrative unit shall also provide each charter school to which it transfers a per pupil share of its local current expense fund with all of the following information within the 30-day time period provided in subsection (c) of this section: (1) The total amount of monies the local school administrative unit has in each of the funds listed in G.S. 115C-426(c). (2) The student membership numbers used to calculate the per pupil share of the local current expense fund. (3) How the per pupil share of the local current expense fund was calculated. (4) Any additional records requested by a charter school from the local school administrative unit in order for the charter school to audit and verify the calculation and transfer of the per pupil share of the local current expense fund. In addition, the local school administrative unit shall provide to the State Board of Education and the Review Board all of the information required by this subsection for each charter school to which it transfers a per pupil share of its local current expense fund. This information shall be provided to the State Board of Education by November 1 of each year. The State Board shall adopt rules, as recommended by the Review Board, to govern the collection of this information. The State Board shall issue a letter of noncompliance to a local school administrative unit that does not provide the State Board and Review Board with the information required by this subsection.

**Fact:** (e): 15 days' notice before suit; fees; installments within one year

> (e) Prior to commencing an action under subsection (c) of this section, the complaining party shall give the other party 15 days' written notice of the alleged violation. The court shall award the prevailing party reasonable attorneys' fees and costs incurred in an action under subsection (c) of this section. The court shall order any delinquent funds, costs, fees, and interest to be paid in equal monthly installments and shall establish a time for payment in full that shall be no later than one year from the entry of any judgment.

### B37a. S.L. 2023-107, s. 6(b): county capital funds for charters (adds 115C-218.105(b1)-(b2))

- Type: public act
- Issuer: N.C. General Assembly
- Date: 2023
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2023-2024/SL2023-107.html
- Accessed: 2026-12-23
- File: b-sl2023-107.txt

**Fact:** s. 6(b)

> SECTION 6.(b) G.S. 115C‑218.105 is amended by adding the following new subsections to read: " [[NEW: (b1)]] [[NEW: Counties may provide funds to charter schools by direct appropriation as set forth in G.S. 153A‑461. These funds shall be used only for the following purposes:]] [[NEW: (1)]] [[NEW: The acquisition of real property for school purposes, including, but not limited to, school sites, playgrounds, and athletic fields.]] [[NEW: (2)]] [[NEW: The acquisition, construction, reconstruction, enlargement, renovation, or replacement of buildings and other structures, including, but not limited to, buildings for classrooms and laboratories, physical and vocational educational purposes, libraries, auditoriums, and gymnasiums.]] [[NEW: (3)]] [[NEW: The acquisition or replacement of furniture and furnishings, instructional apparatus, technology, data processing equipment, business machines, and similar items of furnishings and equipment.]]

### B37b. S.L. 2025-80, s. 7: amendments to 115C-218.105

- Type: public act
- Issuer: N.C. General Assembly
- Date: 2025
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2025-80.html
- Accessed: 2026-12-23
- File: b-sl2025-80.txt
- Note: The visible changes move duties from the Superintendent of Public Instruction to the Review Board.

**Fact:** s. 7(a2)(3) change

> (3) The [[STRUCK: Superintendent of Public Instruction ]] [[NEW: Review Board ]] notifies the State Board that the charter school has failed to meet generally accepted standards of fiscal management or has violated a State or federal requirement for receipt of funds.

### B38. S.L. 2026-41, ss. 7.56, 7.57, 7.59: charter funding

- Type: public act
- Issuer: N.C. General Assembly
- Date: approved 2026-07-07
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html
- Accessed: 2026-12-23
- File: b-sl2026-41-excerpt.txt

**Fact:** s. 7.56(a): $4.1M to fix missed 2025-26 pro rata disability funds

> SECTION 7.56.(a) Notwithstanding any provision of law to the contrary, four million one hundred thousand dollars ($4,100,000) of the unencumbered and unexpended balance of the State Public School Fund shall not revert at the end of the 2025‑2026 fiscal year but instead shall be retained by the Department of Public Instruction (Department) to be allocated in accordance with this section. Funds carried forward and allocated under this section shall only be used for the purpose identified in this section and shall not be converted for any other use by the Department.

**Fact:** s. 7.57(a): children with disabilities funding, 13% cap and headcount adjustment (115C-111.05)

> SECTION 7.57.(a) G.S. 115C‑111.05 reads as rewritten: " 115C‑111.05. Funding for children with disabilities. To the extent funds are made available for this purpose, the State Board shall allocate funds for children with disabilities to each local school administrative unit on a per child basis. Each local school administrative unit shall receive funds for the lesser of (i) all children who are identified as children with disabilities or (ii) thirteen percent (13%) of its allotted average daily membership in the local school administrative unit for the current school year. [[NEW: The State Board shall adjust the amount of funding for children with disabilities each local school administrative unit receives during the fiscal year based on the headcount of children with disabilities required by 20 U.S.C.

**Fact:** s. 7.59(a)-(b): remote charter academies get the average STATE per pupil allocation, from 2027-28

> SECTION 7.59.(a) G.S. 115C‑218.105(a) reads as rewritten: " 115C‑218.105. State and local funds for a charter school. (a) The State Board of Education shall allocate to each charter school: (1) An amount equal to [[NEW: a.]] [[NEW: Except for charter schools approved to operate pursuant to G.S. 115C‑218.120(b)(1), ]] the average per pupil allocation for average daily membership from the local school administrative unit allotments in which the charter school is located for each child attending the charter school except for the allocation for children with disabilities and for the allocation for children with limited English [[STRUCK: proficiency;]] [[NEW: proficiency.]] [[NEW: b.]] [[NEW: For charter schools approved to operate pursuant to G.S. 115C‑218.120(b)(1), the average State per pupil allocation for average daily membership for each child attending the charter school except for the allocation for children with disabilities and for the allocation for children with limited English proficiency.]] (2) An additional amount for each child attending the charter school who is a child with [[STRUCK: disabilities; and]] [[NEW: disabilities.]] ." SECTION 7.59.(b) This section is effective when it becomes law and applies beginning with the 2027‑2028 school year.

## 11. Opportunity Scholarships (appropriation and public-school link only)

### B39. G.S. 115C-562.8, Opportunity Scholarship Grant Fund Reserve

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-562.8.html
- Accessed: 2026-12-23
- File: b-gs-115c-562.8.txt

**Fact:** (a): money appropriated in one year funds the NEXT school year

> These funds shall be used to award scholarship grants to eligible students for the school year that begins in the fiscal year following the fiscal year in which the appropriation is made to the Reserve.

**Fact:** (b): standing appropriations 2017-18 to 2032-33 and after

> Therefore, there is appropriated from the General Fund to the Reserve the following amounts for each fiscal year to be used for the purposes set forth in this section: Fiscal Year Appropriation 2017-2018 $44,840,000 2018-2019 $54,840,000 2019-2020 $64,840,000 2020-2021 $74,840,000 2021-2022 $84,840,000 2022-2023 $94,840,000 2023-2024 $176,540,000 2024-2025 $191,540,000 2025-2026 $625,000,000 2026-2027 $675,000,000 2027-2028 $700,000,000 2028-2029 $725,000,000 2029-2030 $750,000,000 2030-2031 $775,000,000 2031-2032 $800,000,000 For the 2032-2033 fiscal year and each fiscal year thereafter, there is appropriated from the General Fund to the Reserve the sum of eight hundred twenty-five million dollars ($825,000,000) to be used for the purposes set forth in this section. When developing the base budget, as defined by G.S. 143C-1-1, for each fiscal year specified in this subsection, the Director of the Budget shall include the appropriated amount specified in this subsection for that fiscal year.

**Fact:** (c)-(e): administration; carryforward; up to 30% of reserve

> (c) Of the funds allocated to the Authority to award scholarship grants under this Part, the Authority may retain up to two and one-half percent (2.5%) of the funds appropriated each fiscal year for administrative costs associated with the scholarship grant program. If the actual costs of administering the scholarship grant program are less than the funds authorized for administering the program pursuant to this subsection, the Authority may allocate unused funds for the additional administrative costs of the Personal Education Student Accounts for Children with Disabilities Program in accordance with G.S. 115C-597(d). (d) Any unexpended funds at the end of a fiscal year from the funds appropriated in a particular fiscal year to be used for the award of scholarships in the following fiscal year shall be used as follows: (1) Up to one million dollars ($1,000,000) may be used by the Authority to contract with one or more nonprofit corporations representing parents and families for outreach and scholarship education and application assistance for parents and students pursuant to Part 4A of this Article. (2) Any remaining funds shall be carried forward for one fiscal year pursuant to subsection (a) of this section. (e) The Authority shall make reasonable efforts to ensure the amount of scholarship grants awarded for a school year do not exceed the funds that are available for the awards to eligible students in each fiscal year. However, notwithstanding subsection (a) of this section, to ensure that as many eligible students receive scholarship grants in a timely manner as possible, the Authority may use up to thirty percent (30%) of the unencumbered cash balance in the Reserve in a fiscal year if the funds required to award scholarship grants to eligible students for a school year exceed the funds available for the distribution of those awards. If the Authority expends funds in excess of those available in the Reserve for a particular school year, the Authority shall submit the report required by G.S. 115C-562.7(b1).

### B40. G.S. 115C-562.2, scholarship amounts tied to State per pupil allocation

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-562.2.html
- Accessed: 2026-12-23
- File: b-gs-115c-562.2.txt

**Fact:** (b2): 100/90/60/45 percent of average State per pupil allocation

> (b2) Scholarship grants shall be awarded to eligible students as follows: (1) For students residing in households with an income level not in excess of the amount required for the student to qualify for the federal free or reduced-price lunch program, per year per eligible student, an amount of up to one hundred percent (100%) of the average State per pupil allocation for average daily membership in the prior fiscal year. (2) For students residing in households with an income level between the amount required for the student to qualify for the federal free or reduced-price lunch program and not in excess of two hundred percent (200%) of that amount, per year per eligible student, an amount of up to ninety percent (90%) of the average State per pupil allocation for average daily membership in the prior fiscal year. (3) For students residing in households with an income level of between two hundred percent (200%) of the amount required for the student to qualify for the federal free or reduced-price lunch program and not in excess of four hundred fifty percent (450%) of that amount, per year per eligible student, an amount of up to sixty percent (60%) of the average State per pupil allocation for average daily membership in the prior fiscal year. (4) For all students, per year per eligible student, an amount of up to forty-five percent (45%) of the average State per pupil allocation for average daily membership in the prior fiscal year, unless the student qualifies for a higher amount under this subsection.

### B41. G.S. 115C-562.7, reporting requirements

- Type: statute
- Issuer: North Carolina General Assembly (online General Statutes)
- Date: text as displayed 2026-12-23
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-562.7.html
- Accessed: 2026-12-23
- File: b-gs-115c-562.7.txt

**Fact:** (f): DPI reports the cumulative difference between awards and State per pupil allocation

> (f) The Department of Public Instruction shall report no later than April 1 of each year to the Joint Legislative Education Oversight Committee on the cumulative difference in the current school year between the scholarship grant award amount for each prior public school attendee enrolled in a nonpublic school and the average State per pupil allocation for average daily membership for a student in a public school unit. For purposes of this subsection, a "prior public school attendee" is any scholarship grant recipient who was in membership in a public school unit for a majority of the first or second month of the school year immediately prior to enrollment in a nonpublic school, beginning with students enrolled in a public school unit the 2023-2024 school year or subsequent school years.

### B42. S.L. 2023-134: intent to reinvest savings (s. 7.82(c)) and ADM basis change (s. 7.20) and codification of supplemental funding (s. 7.3)

- Type: public act
- Issuer: N.C. General Assembly
- Date: 2023
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2023-2024/SL2023-134.html
- Accessed: 2026-12-23
- File: b-sl2023-134.txt

**Fact:** s. 7.82(c): reinvestment intent, from 2025-26

> SECTION 7.82.(c) It is the intent of the General Assembly to reinvest in the public schools any savings realized by the State each year, beginning in the 2025‑2026 school year, because of the transfer of a student from a public school unit to a nonpublic school where the student accepts an opportunity scholarship grant award that is less than one hundred percent (100%) of the average State per pupil allocation for average daily membership for a student in a public school unit.

**Fact:** s. 7.3: new Article 32F, Supplemental School Funding (codifies allotment rules)

> SECTION 7.3. Chapter 115C of the General Statutes is amended by adding a new Article to read: " [[NEW: Article 32F.]] " [[NEW: Supplemental School Funding.]]

**Fact:** s. 7.20(a): funding on prior-year actual ADM

> SECTION 7.20.(a) The Department of Public Instruction shall develop a model to fund public school units whose funding is based on average daily membership (ADM) to be based on the actual ADM from the prior school year instead of projections for the upcoming school year.

**Fact:** s. 7.20(b): from 2024-25; ADM Contingency Reserve for growth

> SECTION 7.20.(b) Beginning with the 2024‑2025 school year, the Department of Public Instruction shall distribute funds to public school units whose funding is based on ADM based on the actual ADM from the prior school year in accordance with the model developed pursuant to subsection (a) of this section. The Department shall provide funds from the ADM Contingency Reserve to fund public school units whose actual ADM for the current school year is higher than the actual ADM from the prior school year.

### B43. S.L. 2026-41, s. 7.60: public school reinvestment from Opportunity Scholarship savings; s. 8.22: weighted student funding work group

- Type: public act
- Issuer: N.C. General Assembly
- Date: approved 2026-07-07
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html
- Accessed: 2026-12-23
- File: b-sl2026-41-excerpt.txt

**Fact:** s. 7.60(a): $35,751,409 saved in 2024-25 and 2025-26 and its uses

> SECTION 7.60.(a) The General Assembly finds that the State has realized a savings from students formerly enrolled in a nonpublic school unit of the State using scholarship grants to enroll in a private school due to the expansion of eligibility for the scholarship grants awarded from the Opportunity Scholarship Grant Reserve Fund pursuant to Part 2A of Article 39 of Chapter 115C of the General Statutes. The Department of Public Instruction has identified a savings of thirty‑five million seven hundred fifty‑one thousand four hundred nine dollars ($35,751,409) for the 2024‑2025 and 2025‑2026 fiscal years based on the difference between the total amount of funds used for an opportunity scholarship grant award that is less than one hundred percent (100%) of the average State per pupil allocation for average daily membership for a student in a public school unit. Consistent with the intent of the General Assembly stated in Section 7.82(c) of S.L. 2023‑134, the nonrecurring savings identified by the Department of Public Instruction shall be reinvested to support the following purposes: (1) The sum of seventeen million twenty thousand eight hundred eleven dollars ($17,020,811) for a one‑time bonus of one thousand seven hundred fifty dollars ($1,750) for locally and federally funded school nutrition and custodial personnel. (2) The sum of thirteen million eight hundred thousand dollars ($13,800,000) for middle school literacy professional development. (3) The sum of ten million dollars ($10,000,000) to be used for the North Carolina Collaboratory to acquire mathematics curriculum from another state that has developed its own mathematics curriculum and to conform those materials to align with the North Carolina Standard Course of Study for use in kindergarten through eighth grade mathematics classes in the public schools of the State.

**Fact:** s. 7.60(b): intent for incremental savings from 2027-28

> SECTION 7.60.(b) It is the intent of the General Assembly to reinvest in the public schools any incremental savings realized by the State each year, beginning in the 2027‑2028 school year, because of the transfer of a student from a public school unit to a nonpublic school where the student accepts an opportunity scholarship grant award that is less than one hundred percent (100%) of the average State per pupil allocation for average daily membership for a student in a public school unit.

**Fact:** s. 8.22: study of a move to weighted student funding; report by July 15, 2027

> SECTION 8.22. Of the funds appropriated to The University of North Carolina Board of Governors to be allocated to the North Carolina Collaboratory, the sum of three hundred thousand dollars ($300,000) in nonrecurring funds for the 2026‑2027 fiscal year shall be used for the Office of Learning Research at the North Carolina Collaboratory to establish a work group (Work Group) of experts in public education finance, including the Department of Public Instruction, North Carolina Business Leaders for Education, doing business as BEST NC (Business for Educational Success and Transformation), and other relevant stakeholders, to study and develop a strategy to transition North Carolina to a weighted student funding model for kindergarten through twelfth grade public education.

## 12. Reform history

### B44. S.L. 1985, ch. 479 (S.B. 1), Basic Education Program

- Type: public act
- Issuer: N.C. General Assembly
- Date: 1985
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/PDF/1985-1986/SL1985-479.pdf
- Accessed: 2026-12-23
- File: b-sl1985-c479.txt

**Fact:** Preamble: basic level of programs regardless of location or local economics (PDF p. 1)

> General Assembly that the Basic Education Program be designed to graduate good citizens who have the skills demanded in the marketplace and the skills necessary to cope with and enjoy contemporary society; and Whereas, it is further the intent that the Basic Education Program define a common core of knowledge and skills that each student should master prior to graduation from high school; and Whereas, it is intended that the Basic Education Program provide each student in the North Carolina public schools a basic level of instructional programs and services, regardless of geographic location or local economic factors;

**Fact:** Sec. 55(a): funds to implement the program (PDF p. 2)

> Sec. 55. (a) Funds are appropriated in Section 2 of this act to implement a Basic Education Program. The following information chart shows estimated major increases in State funds over the 1984-85 fiscal year.

### B45. S.L. 1991, ch. 689, ss. 201.1 and 201.2: small school system and low-wealth supplemental funding

- Type: public act
- Issuer: N.C. General Assembly
- Date: 1991
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/PDF/1991-1992/SL1991-689.pdf
- Accessed: 2026-12-23
- File: b-sl1991-c689.txt

**Fact:** s. 201.1(a): small county units under 3,000 students (part before page break) (PDF p. 1)

> Sec. 201.1. (a) The State Board of Education shall allocate funds appropriated for small school system supplemental funding (i) to each county school administrative unit with an average daily membership of less than 3,000 students and (ii) to each county school administrative unit with an average daily membership of from

**Fact:** s. 201.1(a): 3,000 to 4,000 students if below State tax base per student (after page break) (PDF p. 160)

> 3,000 to 4,000 students if the county in which the local school administrative unit is located has a county adjusted property tax base per student that is below the State adjusted property tax base per student.

**Fact:** s. 201.2(a): low-wealth purpose and $6,000,000 per year (PDF p. 161)

> Sec. 201.2. (a) The General Assembly finds that it is appropriate to provide supplemental funds in low-wealth counties to allow those counties to enhance the instructional program and student achievement; therefore, of the funds appropriated to the Department of Public Education, the sum of $6,000,000 for the 1991-92 fiscal year and the sum of $6,000,000 for the 1992-93 fiscal year shall be used for supplemental funds for schools.

**Fact:** s. 201.2(a): eligibility and caveat that formula is not a measure of adequacy (PDF p. 160)

> This formula is solely a basis for distribution of supplemental funding for low-wealth counties and is not intended to reflect any measure of the adequacy of the educational program or funding for public schools. The formula is also not intended to reflect any commitment by the General Assembly to appropriate any additional supplemental funds for low-wealth counties.

### B46. S.L. 1995, ch. 450 (H.B. 6), allotment consolidation and flexibility (ABCs)

- Type: public act
- Issuer: N.C. General Assembly
- Date: 1995
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/1995-1996/SL1995-450.html
- Accessed: 2026-12-23
- File: b-sl1995-c450.txt

**Fact:** Title

> AN ACT TO GRANT ADDITIONAL MANAGEMENT FLEXIBILITY TO LOCAL BOARDS OF EDUCATION, TO ENSURE THAT LOCAL BOARDS OF EDUCATION ARE HELD ACCOUNTABLE FOR THE USE OF THAT FLEXIBILITY, TO ASSESS THE RELATIONSHIP BETWEEN EXPENDITURES FOR PUBLIC SCHOOLS AND STUDENT PERFORMANCE, AND TO MAKE CONFORMING STATUTORY CHANGES.

**Fact:** s. 1(a): allotments consolidated from July 1, 1995

> Section 1. (a) Effective July 1, 1995, funding allotments in the Public School Fund are consolidated as follows to increase flexibility in the use of State funds:

### B47. PED Report No. 2016-11, K-12 allotments (DSSF history passage)

- Type: agency document (legislative evaluation)
- Issuer: N.C. General Assembly Program Evaluation Division
- Date: 2016-11-14
- URL: https://sites.ncleg.gov/ped/wp-content/uploads/sites/11/2022/07/K12_Report.pdf
- Accessed: 2026-12-23
- File: b-ped-2016-11.txt

**Fact:** DSSF: 2004 pilot, 16 districts, $22.4 million; expanded to all LEAs 2006-07 (PDF p. 40)

> In 2004, the Governor and the State Board of Education established DSSF as a pilot program. In total, they selected 16 school districts and provided them with $22.4 million.45 The original DSSF pilot lasted for two years, ending with the 2005–06 school year. When the General Assembly expanded the DSSF allotment to include all LEAs in 2006–07, the LEAs that did not participate in the original pilot were funded based on the disadvantaged student population in their district.

### B48. S.L. 2005-276, s. 7.8: Disadvantaged Student Supplemental Funding

- Type: public act
- Issuer: N.C. General Assembly
- Date: 2005
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2005-2006/SL2005-276.html
- Accessed: 2026-12-23
- File: b-sl2005-276.txt

**Fact:** s. 7.8(a): plan and permitted uses

> SECTION 7.8.(a) Funds are appropriated in this act to address the capacity needs of local school administrative units to meet the needs of disadvantaged students. Each local school administrative unit shall use funds allocated to it for disadvantaged student supplemental funding to implement a plan jointly developed by the unit and the LEA Assistance Program team. The plan shall be based upon the needs of students in the unit not achieving grade-level proficiency. The plan shall detail how these funds shall be used in conjunction with all other supplemental funding allotments such as Low-Wealth, Small County, At-Risk Student Services/Alternative Schools, and Improving Student Accountability, to provide instructional and other services that meet the educational needs of these students. Prior to the allotment of disadvantaged student supplemental funds, the plan shall be approved by the State Board of Education. Funds received for disadvantaged student supplemental funding shall be used, consistent with the policies and procedures adopted by the State Board of Education, only to: (1) Provide instructional positions or instructional support positions and/or professional development; (2) Provide intensive in-school and/or after-school remediation; (3) Purchase diagnostic software and progress-monitoring tools; and (4) Provide funds for teacher bonuses and supplements. The State Board of Education shall set a maximum percentage of the funds that may be used for this purpose. The State Board of Education may require districts receiving funding under the Disadvantaged Student Supplemental Fund to purchase the Education Value Added Assessment System in order to provide in-depth analysis of student performance and help identify strategies for improving student achievement. This data shall be used exclusively for instructional and curriculum decisions made in the best interest of children and for professional development for their teachers and administrators.

### B49. S.L. 2016-94, s. 8.33: K-3 class size tied to funded ratios

- Type: public act
- Issuer: N.C. General Assembly
- Date: 2016
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2015-2016/SL2016-94.html
- Accessed: 2026-12-23
- File: b-sl2016-94.txt

**Fact:** Maximum class size tied to funded allotment ratio

> Maximum Class Size for Kindergarten Through Third Grade. The average class size for kindergarten through third grade in a local school administrative unit shall at no time exceed the funded allotment ratio of teachers to students in kindergarten through third grade. At the end of the second school month and for the remainder of the school year, the size of an individual class in kindergarten through third grade shall not exceed the allotment ratio by more than three students. [[NEW: The funded class size allotment ratio for kindergarten through third grade shall be as follows:]]

**Fact:** s. 8.33(b): applies from 2017-18

> SECTION 8.33.(b) Notwithstanding G.S. 115C‑301, as amended by this section, and any other provision of law, for the 2016‑2017 school year, class size requirements in kindergarten through third grade shall remain unchanged. The class size requirements set forth in G.S. 115C‑301 shall apply beginning with the 2017‑2018 school year.

### B50. S.L. 2017-9 (H.B. 13): class size phase-in

- Type: public act
- Issuer: N.C. General Assembly
- Date: 2017
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2017-2018/SL2017-9.html
- Accessed: 2026-12-23
- File: b-sl2017-9.txt

**Fact:** s. 1(b): 2017-18 transition limits

> SECTION 1.(b) Notwithstanding G.S. 115C‑301, as amended by this act and any other provision of law, for the 2017‑2018 school year, the average class size for kindergarten through third grade in a local school administrative unit shall not exceed 20 students. At the end of the second school month and for the remainder of the school year, the size of an individual class in kindergarten through third grade shall not exceed 23 students. The class size requirements set forth in G.S. 115C‑301, as amended by this act, shall apply beginning with the 2018‑2019 school year.

### B51. S.L. 2018-2 (H.B. 90): four-year phase-in and program enhancement allotment

- Type: public act
- Issuer: N.C. General Assembly
- Date: 2018
- URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2017-2018/SL2018-2.html
- Accessed: 2026-12-23
- File: b-sl2018-2.txt

**Fact:** Title

> AN ACT TO PROVIDE ADDITIONAL FUNDS TO SCHOOLS LOCATED IN COUNTIES THROUGH WHICH THE ATLANTIC COAST PIPELINE RUNS; TO PHASE IN CLASS SIZE REQUIREMENTS OVER FOUR YEARS; TO CREATE AN ALLOTMENT FOR PROGRAM ENHANCEMENT TEACHERS;

**Fact:** ss. 2(b)-(d): 2019-20 and 2020-21 limits; full from 2021-22

> SECTION 2.(b) Notwithstanding G.S. 115C‑301, as amended by this act, and any other provision of law, for the 2019‑2020 school year, the average class size for kindergarten through third grade in a local school administrative unit shall not exceed one teacher per 19 students. At the end of the second school month and for the remainder of the school year, the size of an individual class in kindergarten through third grade shall not exceed one teacher per 22 students. SECTION 2.(c) Notwithstanding G.S. 115C‑301, as amended by this act, and any other provision of law, for the 2020‑2021 school year, the average class size for kindergarten through third grade in a local school administrative unit shall not exceed one teacher per 18 students. At the end of the second school month and for the remainder of the school year, the size of an individual class in kindergarten through third grade shall not exceed one teacher per 21 students. SECTION 2.(d) The class size requirements set forth in G.S. 115C‑301, as amended by this act, shall apply beginning with the 2021‑2022 school year.

### B52. FRD 2026 Budget Brief (saved by the main session): 2026 changes to LEP and low-wealth allotments

- Type: agency document
- Issuer: N.C. General Assembly Fiscal Research Division
- Date: September 2026
- URL: https://sites.ncleg.gov/frd/wp-content/uploads/sites/7/2026/09/2026_Budget_Brief.pdf
- Accessed: 2026-12-23
- File: frd-2026-budget-brief.txt

**Fact:** LEP and low-wealth formula revisions; net savings $37.5 million; Opportunity Scholarship savings redirected (PDF p. 12)

> In addition, the Act revises two K-12 allotment formulas, streamlining the Limited English Proficient (LEP) allotment and reducing volatility in the Low-Wealth allotment, while capping future Low-Wealth funding at FY 2026-27 levels. All other public school allotment formulas are funded at legislatively mandated levels, including adjustments based on enrollment and average salaries. Collectively, funding the new and revised formulas results in a net General Fund savings of $37.5 million.

## 13. Revenue shares

### B53. NCES, Revenues and Expenditures for Public Elementary and Secondary Education: FY 2024 (NCES 2026-008)

- Type: agency document
- Issuer: National Center for Education Statistics
- Date: 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-23
- File: b-nces-2026008-fy24.txt
- Note: Same file and method as Kansas. Thousands of dollars; table 1 columns: total, local, state, federal, then expenditures.

**Fact:** Table 1, North Carolina (PDF p. 11)

> North Carolina 20,426,659 5,234,227 11,574,146 3,618,286

**Fact:** Table 1, United States (PDF p. 11)

> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060

**Fact:** Table 2 header (columns: FY22, FY23, change, FY24, change) (PDF p. 13)

> Table 2. Amounts and percentage changes of inflation-adjusted total revenues per pupil, by year and state or jurisdiction: FY 2022 through FY 2024

**Fact:** Table 2, United States (PDF p. 13)

> United States3 $20,273 $20,548 4 1.4 $21,065

**Fact:** Table 2, North Carolina (PDF p. 13)

> North Carolina 14,238 13,635 -4.2 13,227 -3.0

**Fact:** Table 4, students, United States (PDF p. 17)

> United States6 49,286,224 $17,644

**Fact:** Table 4, students, North Carolina (PDF p. 17)

> North Carolina 1,544,289 12,885

Derived by division (not quoted; table 1 by table 4). North Carolina: total $20,426,659 thousand; local 25.6% ($3,389 per pupil), state 56.7% ($7,495), federal 17.7% ($2,343); total $13,227. United States: local 42.5% ($8,954), state 45.8% ($9,651), federal 11.7% ($2,460); total $21,065.

### B54. USAFacts, How are public schools in North Carolina funded?

- Type: secondary
- Issuer: USAFacts
- Date: updated 2026-09-30
- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/north-carolina/
- Accessed: 2026-12-23
- File: b-usafacts-nc.txt

**Fact:** 2023-24 shares

> In the 2023–2024 school year, the most recent year of available data, about 56.7% of North Carolina public school funding came from state sources. Another 25.6% came through local programs, and the federal government provided the remaining 17.7%. Altogether, public schools in North Carolina received $20.4 billion in funding, or $13,200 per student.

### B55. Albert Shanker Institute et al., North Carolina school finance profile, 2022-23

- Type: secondary
- Issuer: Albert Shanker Institute / University of Miami / Rutgers (schoolfinancedata.org)
- Date: 2026 edition (2022-23 data)
- URL: https://www.schoolfinancedata.org/sites/default/files/data/profiles26_nc.pdf
- Accessed: 2026-12-23
- File: b-shanker-nc-2026.txt
- Note: This is the Shanker profile URL requested.

**Fact:** Summary and rank (PDF p. 1)

> This 2022-23 profile of North Carolina's public K-12 school finance system focuses on three core indicators: fiscal effort, statewide adequacy, and equal opportunity. On a weighted average of these three measures, with performance assessed relative to that of other states (see back), North Carolina scores 11 out of 100, which ranks 47th out of the 47 states with possible ratings.

**Fact:** State share 2022-23 (differs from NCES FY24 by year) (PDF p. 1)

> Percent revenue from state sources 55.9 44.7

## Conflicts

- Source shares differ by year and basis: NCES revenue FY2024 state 56.7 / local 25.6 / federal 17.7 (B53); FRD expenditures FY2023-24 state 60 / local 23 / federal 17 (B12); DPI overview state 61.9 / local 27.2 / federal 10.9, year not printed (B11); Shanker 2022-23 state 55.9 (B55). Federal shares in 2022-2024 include COVID relief.
- Needs-Based Fund investment: S.L. 2026-41 s. 5.5(b) against S.L. 2026-50 s. 3.1(j) (B34, B34a).
- G.S. 115C-431(b1)(1): online text still names 115C-238.70; S.L. 2026-41 strikes it (B21, B21b).
- Needs-Based amount: DPI Highlights gives $392.4 million for 2025-26 (B14); the S.L. 2026-41 table gives $258,252,612 in lottery allocation for each year (B34), plus residual net revenue under 18C-164(b3). The two are not the same measure.
- The DPI S.L. 2026-41 summary (dpi-sl2026-41-summary.txt) lists a "Needs Based Public School Capital Fund $100,000,000" line that in the act is the Public School Building Capital Fund. Follow the act.

## Not found or not opened

- Statewide count or share of locally paid positions: not found. DPI Statistical Profile (apps.schools.nc.gov/ords/f?p=145:1) returned 403 and was not retried; it also holds the statewide county current expense tables. NEEDED: the owner downloads Statistical Profile tables on personnel by source of funds and current expense by source.
- Official statewide county current expense TOTAL in dollars from a published DPI table: only the FRD figure of $4.2 billion local expenditures (B12) and the DPI per-pupil survey average (B13).
- UNC School of Government (www.sog.unc.edu) returned 403 and NCpedia returned 403; neither was used or retried.
- Public Laws 1931 ch. 430 and 1933 ch. 562 themselves: ncleg.gov PDF addresses returned 404; 1931 state takeover of the six-month term is not confirmed from an opened source (B17 only cites ch. 430).
- Final adopted text of the 1868 Constitution (only the committee report, B3).
- The session law that first created the 2004 DSSF pilot: none found in S.L. 2004-124; PED (B47) attributes it to the Governor and State Board.
- Act establishing the Public School Building Capital Fund (1987, c. 622) and the 1996 school bond history: not opened. Not requested in the task list.
- Statute or appropriation tying lottery money to a specific operating amount beyond the annual allocation table: none.

## Owner leads

- Const. art. I, s. 15 and art. IX, s. 2: confirmed (B1, B2).
- Chapter 115C including the School Budget and Fiscal Control Act: confirmed (B5, B18a-B20h).
- State pays operating, counties buildings: confirmed as statutory POLICY (B4), with a duty on commissioners for buildings (B7) and repair (B8). It is not exclusive: the local current expense fund (B5), county tax authority (B9), supplemental taxes (B23) and local salaries (B10) expressly provide for county operating money.
- Depression-era origin: confirmed for 1933 (B16, B17, B17a; B12 cites the 1933 School Machinery Act). 1931 step: only the citation of ch. 430.
- How far practice departs: local money is 23% of expenditures (B12) or 25.6% of revenue (B53); these include capital and other items differently, so neither is a pure measure of county operating support. Partly confirmed.
- County appropriations, local supplements, dispute process: confirmed (B10, B20c, B21, B23-B25).
- Charter funding and Opportunity Scholarships effects: confirmed (B37-B43).
- Leandro line and budget enactment: Part A and Part C scope; S.L. 2026-41 is the Current Operations Appropriations Act of 2026 (approved 2026-07-07).

# Part C. Court cases

Researched 2026-12-23. Cases run from C1. Pinpoints "at N" are reporter pages taken from the Harvard Caselaw Access Project (HCAP) page markers; "PDF p. N" is the page of the court's PDF. "Held" marks a ruling; "Said" marks reasoning or remarks not needed to the ruling; "Separate" marks a concurrence or dissent. Status after each case is in the closing table.

## Leandro (1996, 1997)

### C1. Leandro v. State (N.C. App. 1996), reversed in part

- Title: Leandro v. State, 122 N.C. App. 1, 468 S.E.2d 543 (No. COA95-321)
- Type: opinion, N.C. Court of Appeals, 19 March 1996. Arnold, C.J.; Lewis and Walker, JJ., concur (3-0)
- Posture: certiorari from an order denying the State's motions to dismiss
- Funding effect: would have ended the case; none after the Supreme Court decision (C2)
- URL: https://static.case.law/nc-app/122/html/0001-01.html
- Accessed: 2026-12-23
- File: c-nc-app-122-1.txt

**Fact:** Held: no qualitative (adequacy) standard in the constitutional right to education (reversed in 1997). (at 11)

> We hold that under Sneed and Britt, the fundamental educational right under the North Carolina Constitution is limited to one of equal access to education, and it does not embrace a qualitative standard.

**Fact:** Held: the "general and uniform" clause concerns uniformity of the system, not of spending. (at 8)

> We agree with the State that the uniformity required is system uniformity, not spending or programming uniformity, as plaintiff parties contend.

**Fact:** Held: the equal opportunities claim was foreclosed by Britt. (at 9-10)

> The same is true for plaintiffs’ equal opportunities claim, and we find that their claim under the “equal opportunities” clause of Article IX, § 2(1) of the Constitution is foreclosed by our decision in Britt.

**Fact:** Held: G.S. 115C-408, which names counties for facilities, gives plaintiffs no enforceable right. (at 14)

> Finally, G.S. § 115C-408 simply declares the State’s policy to provide from state revenue the instructional expenses for current operations of the public school system and indicates that “the facilities requirements for a public education system will be met by county governments.” As a policy statement, the statutory provision confers no actionable right upon plaintiff parties, and their claims under this statute also fail.

### C2. Leandro v. State (N.C. 1997)

- Title: Leandro v. State, 346 N.C. 336, 488 S.E.2d 249 (No. 179PA96)
- Type: opinion, Supreme Court of North Carolina, 24 July 1997. Mitchell, C.J., for the Court; Orr, J., dissenting in part and concurring in part. The HCAP text names no other separate opinion
- Posture: review of the Court of Appeals decision on the State's motion to dismiss; no facts found
- Disposition: reversed in part, affirmed in part, remanded to Superior Court, Wake County
- Funding effect: created the enforceable right to a sound basic education; rejected any right to equal funding; upheld county supplements; let the low-wealth/small-county supplemental funding challenge by urban districts and certain chapter 115C claims proceed. Ordered no money
- URL: https://static.case.law/nc/346/html/0336-01.html
- Accessed: 2026-12-23
- File: c-nc-346-336.txt

**Fact:** Held: the challenge is justiciable. (at 345)

> Therefore, it is the duty of this Court to address plaintiff-parties’ constitutional challenge to the state’s public education system. Defendants’ argument is without merit.

**Fact:** Held: the right and its four-part definition. (at 347)

> We conclude that Article I, Section 15 and Article IX, Section 2 of the North Carolina Constitution combine to guarantee every child of this state an opportunity to receive a sound basic education in our public schools. For purposes of our Constitution, a “sound basic education” is one that will provide the student with at least: (1) sufficient ability to read, write, and speak the English language and a sufficient knowledge of fundamental mathematics and physical science to enable the student to function in a complex and rapidly changing society; (2) sufficient fundamental knowledge of geography, history, and basic economic and political systems to enable the student to make informed choices with regard to issues that affect the student personally or affect the student’s community, state, and nation; (3) sufficient academic and vocational skills to enable the student to successfully engage in post-secondary education or vocational training; and (4) sufficient academic and vocational skills to enable the student to compete on an equal basis with others in further formal education or gainful employment in contemporary society.

**Fact:** Held: no right to substantially equal funding; county-funding provisions are constitutional. (at 349)

> Although we have concluded that the North Carolina Constitution requires that access to a sound basic education be provided equally in every school district, we are convinced that the equal opportunities clause of Article IX, Section 2(1) does not require substantially equal funding or educational advantages in all school districts. We have considered the language and history underlying this and other constitutional provisions concerned with education as well as former opinions by this Court. As a result, we conclude that provisions of the current state system for funding schools which require or allow counties to help finance their school systems and result in unequal funding among the school districts of the state do not violate constitutional principles.

**Fact:** Held: local supplements are expressly authorized. (at 349)

> Because the North Carolina Constitution expressly states that units of local governments with financial responsibility for public education may provide additional funding to supplement the educational programs provided by the state, there can be nothing unconstitutional about their doing so or in any inequality of opportunity occurring as a result.

**Fact:** Held: no equal protection claim from disparities due to local supplements. (at 352)

> Any disparity in school funding among the districts resulting from local subsidies is directly attributable to Article IX, Section 2(2) itself. Plaintiffs are essentially reduced to arguing that one section of the North Carolina Constitution violates another. It is axiomatic that the terms or requirements of a constitution cannot be in violation of the same constitution — a constitution cannot violate itself. This argument is without merit.

**Fact:** Held: the State may fund poor districts specially, but not arbitrarily. (at 353)

> This power would include the power to create a supplemental state funding program which has as its purpose the provision of additional state funds to poor districts so that they can provide their students access to a sound basic education. However, a funding system that distributed state funds to the districts in an arbitrary and capricious manner unrelated to such educational objectives simply would not be a valid exercise of that constitutional authority and could result in a denial of equal protection or due process.

**Fact:** Held: the urban districts' claim that the supplemental funding is arbitrary could go on. (at 353)

> We conclude that the Court of Appeals erred in reversing the trial court’s denial of the motion to dismiss this claim by plaintiffintervenors. Plaintiff-intervenors have made sufficient allegations in their complaint to entitle them to proceed to attempt to prove that the state supplemental funding system in question is unrelated to legitimate educational objectives and, therefore, is arbitrary and capricious.

**Fact:** Held: the chapter 115C statutes require no equal opportunities across districts, but violations that deprive children of a sound basic education may be proved. (at 354)

> We conclude that none of the statutes relied upon by plaintiff-parties requires that substantially equal educational opportunities be offered in each of the school districts of the state. Instead, those statutes, at most, reiterate the constitutional requirement that every child in the state have equal access to a sound basic education. To the extent that plaintiff-parties can produce evidence tending to show that defendants have committed the violations of chapter 115C alleged in the complaints and that those violations have deprived children of some districts of the opportunity to receive a sound basic education, plaintiff-parties are entitled to do so.

**Fact:** Said (guidance for remand): spending level is a relevant but not decisive factor. (at 357)

> Courts, however, should not rely upon the single factor of school funding levels in determining whether a state is failing in its constitutional obligation to provide a sound basic education to its children.

**Fact:** Held: deference and the clear-showing standard. (at 357)

> Therefore, the courts of the state must grant every reasonable deference to the legislative and executive branches when considering whether they have established and are administering a system that provides the children of the various school districts of the state a sound basic education. A clear showing to the contrary must be made before the courts may conclude that they have not.

**Fact:** Said (the remedy stage, conditional): if a violation is found and not justified, the court grants relief with minimal encroachment. (at 357)

> If defendants are unable to do so, it will then be the duty of the court to enter a judgment granting declaratory relief and such other relief as needed to correct the wrong while minimizing the encroachment upon the other branches of government.

**Fact:** Disposition. (at 358)

> For the foregoing reasons, the decision of the Court of Appeals is reversed in part and affirmed in part. This case is remanded to the Court of Appeals for further remand to the Superior Court, Wake County, for proceedings not inconsistent with this opinion.

**Fact:** Separate (Orr, J.): would have held that the equal opportunities clause requires substantially equal opportunities. (at 361)

> Thus, the phrase “equal opportunities,” in practical terms, means substantially equal opportunities.

**Fact:** Separate (Orr, J.): responsibility stays with the State even when duties are assigned to counties. (at 364)

> The state’s ultimate responsibility for education under the Constitution cannot be delegated. The specific duties implementing the responsibility are assignable, but the responsibility per se is not.

## Hoke County (2004) and pre-kindergarten (2012, 2013)

### C3. Hoke County Board of Education v. State (2004)

- Title: Hoke County Board of Education v. State, 358 N.C. 605, 599 S.E.2d 365 (No. 530PA02)
- Type: opinion, Supreme Court of North Carolina, 30 July 2004. Orr, J., for the Court; the HCAP text carries no separate opinion
- Posture: bypass review of Judge Manning's orders and 4 April 2002 judgment after a trial of about fourteen months limited to Hoke County and, in effect, its at-risk students
- Disposition: affirmed in part as modified, reversed in part; remanded
- Funding effect: held the State liable for the Hoke violation and ordered it to assess and correct its allocations; reversed the pre-kindergarten mandate; set no dollar amount
- URL: https://static.case.law/nc/358/html/0605-01.html
- Accessed: 2026-12-23
- File: c-nc-358-605.txt

**Fact:** Posture: the trial was limited to Hoke County; the urban intervenors' claims were left for a later trial. (at 613)

> Second, the trial court ruled that the evidence presented in the rural districts’ trial should be further limited to claims as they pertain to a single district. The net effect of this ruling was two-fold: (1) that Hoke County would be designated as the representative plaintiff district, and (2) that evidence in the case would be restricted to its effect on Hoke County.

**Fact:** Held: school boards were proper parties, though they hold no right to a sound basic education. (at 617)

> While it is true that the school boards are not among those endowed with such a right, and thus they have no justiciable claims based on its infringement or denial, in our view, the school boards were properly maintained as parties because the ultimate decision of the trial court was likely to: (1) be based, in significant part, on their role as education providers; and (2) have an effect on that role in the wake of the proceedings.

**Fact:** Held: the right is vested in children of all ages. (at 620)

> We read Leandro and our state Constitution, as argued by plaintiffs, as according the right at issue to all children of North Carolina, regardless of their respective ages or needs. Whether it be the infant Zoe, the toddler Riley, the preschooler Nathaniel, the “at-risk” middleschooler Jerome, or the not “at-risk” seventh-grader Louise, the constitutional right articulated in Leandro is vested in them all.

**Fact:** Held (on an abandoned issue): Level III is the proficiency standard. (at 625)

> As a consequence, we find no error in the trial court’s ruling that a showing of Level III proficiency is the proper standard for demonstrating compliance with the Leandro decision.

**Fact:** Held: outputs showed students failing to obtain a sound basic education. (at 630)

> In the realm of “outputs” evidence, we hold that the trial court properly concluded that the evidence demonstrates that over the past decade, an inordinate number of Hoke County students have consistently failed to match the academic performance of their statewide public school counterparts and that such failure, measured by their performance while attending Hoke County schools, their dropout rates, their graduation rates, their need for remedial help, their inability to compete in the job markets, and their inability to compete in collegiate ranks, constitute a clear showing that they have failed to obtain a Leandrocomporting education.

**Fact:** Trial court finding, affirmed: the statewide funding delivery system was not shown to be inadequate. (at 634-635)

> In addition to finding that, as a general proposition, the State’s Funding Delivery System for education was adequate, the trial court also concluded that it “is not yet convinced by the evidence that the State of North Carolina is not presently putting sufficient funds in place to provide each child with the equal opportunity to obtain a sound basic education.”

**Fact:** Held: unequal local money is acceptable only above the floor; the State must fund every district enough for a sound basic education. (at 634)

> Thus, in the trial court’s view, LEAs are entitled to funding by the State sufficient to provide all students, irrespective of their LEA, with at a minimum, the opportunity to obtain a sound basic education. We concur with the trial court’s view.

**Fact:** Held: the State is responsible for local school boards' failings. (at 635)

> By holding the State accountable for the failings of local school boards, the trial court did not limit either: (1) the State’s authority to create and empower local school boards through legislative or administrative enactments, or (2) the extent of any powers granted to such local school boards by the State. Thus, the power of the State to create local agencies to administer educational functions is unaffected by the trial court’s ruling

**Fact:** Trial court guidelines for a compliant allocation, described and left in place: teachers, principals, resources. (at 636)

> it ultimately provided general guidelines for a Leandro-compliant resource allocation system, including the requirements: (1) that “every classroom be staffed with a competent, certified, well-trained teacher”; (2) “that every school be led by a well-trained competent principal”; and (3) “that every school be provided, in the most cost effective manner, the resources necessary to support the effective instructional program within that school so that the educational needs of all children, including at-risk children, to have the equal opportunity to obtain a sound basic education, can be met.”

**Fact:** Held: violation affirmed for Hoke's students, and the order to assess allocations affirmed. (at 638)

> As a consequence, we affirm those portions of the trial court’s order that conclude that there has been a clear showing of a denial of the established right of Hoke County students to gain their opportunity for a sound basic education and those portions of the order that require the State .to assess its education-related allocations to the county’s schools so as to correct any deficiencies that presently prevent the county from offering its students the opportunity to obtain a Leandro-conforming education.

**Fact:** Said and limited: the holding covers at-risk students only; the Court decided nothing about other students. (at 626)

> As a consequence, we conclude that while the findings and conclusions of the instant case are confined to the circumstances of “at-risk” students, non “at risk” students are not-. (1) held or presumed to be obtaining a sound basic education, oí (2) precluded from pursuing future claims that they are not being afforded the opportunity to obtain a sound basic education.

**Fact:** Held: the school entry age belongs to the General Assembly. (at 639)

> First, our state’s constitutional provisions and corresponding statutes serve to establish the issue as the exclusive province of the General Assembly and, second, there was no evidence at trial indicating the trial court had satisfactory or manageable criteria that would justify modifying legislative efforts.

**Fact:** Held: no separate right to pre-kindergarten under Leandro. (at 626)

> We agree with the State’s contention and declare that no such attendant right was established within the parameters of Leandro.

**Fact:** Said: a specific remedy is available against a recalcitrant branch. (at 642)

> Certainly, when the State fails to live up to its constitutional duties, a court is empowered to order the deficiency remedied, and if the offending branch of government or its agents either fail to do so or have consistently shown an inability to do so, a court is empowered to provide relief by imposing a specific remedy and instructing the recalcitrant state actors to implement it.

**Fact:** Held: the pre-kindergarten mandate was premature and was reversed. (at 645)

> Thus, we conclude that the trial court erred when it imposed at this juncture of the litigation and on this record the requirement that the State must provide pre-kindergarten classes for all “at-risk” prospective enrollees in Hoke County.

**Fact:** Held: federal funds may count toward the State's provision. (at 646)

> In addition, we hold that the relevant provisions of the North Carolina Constitution do not forbid the State from including federal funds in its formula for providing the state’s children with the opportunity to obtain a sound basic education.

**Fact:** Left open: the other rural districts' claims. (at 649)

> With regard to the claims of named plaintiffs from the other four rural districts, the case is remanded to the trial court for further proceedings that include, but are not necessarily limited to, presentation of relevant evidence by the parties, and findings and conclusions of law by the trial court.

**Fact:** Left open: the urban districts' supplemental-funding claim. (at 649)

> Thus, the Court will neither address nor decide in this opinion whether plaintiff-intervenors have shown that the State’s supplemental school funding system is unrelated to legitimate educational objectives.

**Fact:** Closing summary of holdings. (at 647-648)

> Initially, this Court affirms the trial court’s conclusion that plaintiffs have made a clear showing that an inordinate number of students in Hoke County are failing to obtain a sound basic education and that defendants have failed in their constitutional duty to provide such students with the opportunity to obtain a sound basic education. In addition, this Court affirms the trial court’s ruling that the State must act to correct those deficiencies that were deemed by the trial court as contributing to the State’s failure of providing a Leandro-comporting educational opportunity.

### C4. Hoke County Board of Education v. State (N.C. App. 2012), later vacated

- Title: Hoke County Board of Education v. State, 222 N.C. App. 406, 731 S.E.2d 691 (No. COA11-1545)
- Type: opinion, N.C. Court of Appeals, 21 August 2012. Elmore, J.; Martin, C.J., and Steelman, J., concur (3-0)
- Posture: State's appeal from Judge Manning's 18 July 2011 pre-kindergarten order
- Disposition: affirmed in part, dismissed in part
- Funding effect: none; vacated by C5
- URL: https://static.case.law/nc-app/222/html/0406-01.html
- Accessed: 2026-12-23
- File: c-nc-app-222-406.txt

**Fact:** The trial court order under review. (at 410)

> 1) The State of North Carolina shall not deny any eligible at-risk four year old admission to the North Carolina Pre-Kindergarten Program (NCPK) and shall provide the quality services of the NCPK to any eligible at risk four year old that applies.

**Fact:** Held (vacated): the State could be ordered to admit every eligible at-risk four-year-old to the program it had chosen. (at 412)

> Thus, we do not deem it inappropriate or premature at this time to uphold an order mandating the State to not deny any eligible “at-risk” four year old admission to the North Carolina Pre-Kindergarten Program. Under Leandro II, the State has a duty to prepare all “at-risk” students to avail themselves of an opportunity to obtain a sound basic education. Pre-kindergarten is the method in which the State has decided to effectuate its duty, and the State has not produced or developed any alternative plan or method. Accordingly, we affirm the trial court’s order.

**Fact:** Held (vacated): statewide reach. (at 415)

> Accordingly, based on the record before us, we hold that the trial court acted within its authority to mandate the unrestricted acceptance of all “at risk” four year old prospective enrollees who seek to enroll in existing pre kindergarten programs across the State.

### C5. Hoke County Board of Education v. State (2013)

- Title: Hoke County Board of Education v. State, 367 N.C. 156, 749 S.E.2d 451 (No. 5PA12-2)
- Type: per curiam opinion, Supreme Court of North Carolina, 8 November 2013; no separate opinion in the text
- Posture: review of C4; the General Assembly had amended the 2011 pre-kindergarten provisions in 2012
- Disposition: appeal dismissed as moot; Court of Appeals opinion vacated; remanded to vacate the 18 July 2011 order
- Funding effect: ordered nothing; no ruling on the amended statute
- URL: https://static.case.law/nc/367/html/0156-01.html
- Accessed: 2026-12-23
- File: c-nc-367-156.txt

**Fact:** The challenged provisions, as the Court described them. (at 158)

> In its order, the trial court faulted two of the changes made by the General Assembly to the prekindergarten program, finding that subsection 10.7(f), which purportedly capped the percentage of “at-risk” children permitted in the prekindergarten program, and subsection 10.7(h), which instituted a co-payment requirement for certain students enrolled in the program, were unconstitutional.

**Fact:** Held: the amendments made the appeal moot. (at 159-160)

> Accordingly, we conclude that the questions originally in controversy between the parties are no longer at issue and that this appeal is moot.

**Fact:** Said: nothing decided about the new law; Leandro and Hoke remain. (at 160)

> We express no opinion on the legislation now in effect because questions of its constitutionality are not before us. Id. at 407, 185 S.E.2d at 872. Our mandates in Leandro and Hoke County remain in full force and effect.

**Fact:** Disposition. (at 160)

> We dismiss this appeal as moot ex mero mo tu and vacate the opinion of the Court of Appeals. This case is remanded to the Court of Appeals with instructions to vacate the 18 July 2011 order of Superior Court, Wake County.

## County funding disputes and local funding

### C6. Britt v. North Carolina State Board of Education (N.C. App. 1987)

- Title: Britt v. N.C. State Bd. of Educ., 86 N.C. App. 282, 357 S.E.2d 432; review denied and appeal dismissed, 320 N.C. 790 (1987), as recited in C2
- Type: opinion, N.C. Court of Appeals, 7 July 1987. Martin, J.; Becton and Cozort, JJ., concur (3-0)
- Posture: appeal from dismissal of a challenge (Robeson County) to the school finance statutes and the county's separate school systems
- Disposition: affirmed (complaint dismissed)
- Funding effect: no right to substantially equal funding; left the flat per-pupil grants and county facilities responsibility in place. Leandro (C2) agreed on unequal funding from local supplements but recognized a qualitative right
- URL: https://static.case.law/nc-app/86/html/0282-01.html
- Accessed: 2026-12-23
- File: c-nc-app-86-282.txt

**Fact:** The system challenged: state flat grants by attendance, county-linked facilities responsibility. (at 285)

> According to their argument, the present system is constitutionally impermissible because it requires the State to provide flat rate grants to local school administrative units based solely upon the average number of pupils in attendance, without taking into account other factors affecting the units’ needs for financial assistance.

**Fact:** Said (history): the 1970 constitution preserved the existing financing method, under which county commissioners had to fund buildings. (at 287)

> The commentary, then, makes manifest the framers’ intention that the new Constitution would not alter, but rather would reflect and preserve, the then current method of financing the State’s public schools.

**Fact:** Held: local supplements and county fines and forfeitures preclude exact equality. (at 288)

> Moreover, the Constitution itself contains provisions that contradict plaintiffs’ arguments. The governing boards of units of local government having financial responsibility for public education are expressly authorized to “use local revenues to add to or supplement any public school or post-secondary school program.” N. C. Const., Article IX, § 2(2). Clearly then, a county with greater financial resources will be able to supplement its programs to a greater degree than less wealthy counties, resulting in enhanced educational opportunity for its students. Furthermore, Article IX, § 7 of the Constitution requires that “the clear proceeds of all penalties and forfeitures and of all fines collected in the several counties for any breach of the penal laws of the State, shall belong to and remain in the several counties, and shall be faithfully appropriated and used exclusively for maintaining free public schools,” creating yet another disparity between counties as to the financial resources available for supplementing the programs of the public schools. Both of these provisions obviously preclude the possibility that exactly equal educational opportunities can be offered throughout the State.

**Fact:** Held: the fundamental right is equal access. (at 289)

> The fundamental right that is guaranteed by our Constitution, then, is to equal access to our public schools —that is, every child has a fundamental right to receive an education in our public schools.

**Fact:** Held: the funding method is a legislative question; dismissal affirmed. (at 290)

> Both of plaintiffs’ claims for relief are premised upon the violation of a right which we have concluded does not exist in the context alleged by plaintiffs. Since no constitutional infirmity appears from the complaint, the only questions which it raises relate to the wisdom of the Legislature in providing for the present method of funding public education and in providing for and permitting five separate school systems to be maintained in Robeson County. These are matters of purely legislative concern.

### C7. Beaufort County Board of Education v. Beaufort County Board of Commissioners (2009)

- Title: Beaufort Cnty. Bd. of Educ. v. Beaufort Cnty. Bd. of Comm'rs, 363 N.C. 500, 681 S.E.2d 278
- Type: opinion, Supreme Court of North Carolina, 28 August 2009. Martin, J., for the Court; Newby, J., concurring; Hudson, J., dissenting, joined by Timmons-Goodson, J.
- Posture: school board sued the county under G.S. 115C-431 over the 2006-07 local current expense fund; jury verdict; Court of Appeals (188 N.C. App. 399, 2008) found no error
- Disposition: reversed and remanded for a new trial
- Funding effect: upheld court resolution of county budget disputes but limited a jury to what state law requires of the county. The current-expense court route was later replaced by a statutory formula (see C9)
- URL: https://static.case.law/nc/363/html/0500-01.html
- Accessed: 2026-12-23
- File: c-nc-363-500.txt

**Fact:** Facts. (at 501)

> The School Board requested $12,106,304 and the County Commission allocated $9,434,217.

**Fact:** Held: the judicial dispute procedure does not violate separation of powers. (at 504)

> Since the General Assembly has so exhaustively defined its desired system, the section 431(c) procedure does no more than invite the courts to adjudicate a disputed fact: the annual cost of providing a countywide system of education under the policies chosen by the legislature and the State Board. Such fact-finding falls within the historic and proper role of the judiciary.

**Fact:** Held: the county must supply the minimum state law requires, and may give more. (at 506)

> So construed, section 431(c)’s requirement that county commissions provide the minimum level of funding required by state law does not abrogate their discretionary authority to contribute more.

**Fact:** Held: the instruction on "needed" was wrong; the correct measure and factors. (at 507)

> At that trial, the trial court should instruct the jury that section 431(c) requires the County Commission to provide that appropriation legally necessary to support a system of free public schools, as defined by Chapter 115C and the policies of the State Board. The trial court should also instruct the jury, in arriving at its verdict, to consider the educational goals and policies of the state, the budgetary request of the local board of education, the financial resources of the county, and the fiscal policies of the board of county commissioners. See N.C.G.S. § 115C-426(e) (2007). Anything beyond this measure of damages impermissibly infringes upon the discretionary authority of the County Commission under Article IX, Section 2(2) of the State Constitution and may not be awarded by a jury.

**Fact:** Held: counties are assigned current expenses as well as capital. (at 507)

> We therefore reject the argument that the General Assembly has not assigned responsibility for current expenses to local governments.

**Fact:** Separate (Newby, J.): current-expense instruction should be substantially equal per student statewide; calls for a statewide determination. (at 513)

> In summation, I believe the natural consequence of the General Assembly’s constitutional duty to ensure an equally sound basic education for all public school students in North Carolina is a need for a statewide determination of the amount of money that must be expended per student to achieve that constitutional minimum.

**Fact:** Separate (Hudson, J.): would have affirmed the jury verdict. (at 514)

> For that reason, I would affirm the Court of Appeals decision finding no error in the trial court’s entry of judgment based upon the jury’s verdict. As such, I respectfully dissent.

### C8. Union County Board of Education v. Union County Board of Commissioners (N.C. App. 2015)

- Title: Union Cnty. Bd. of Educ. v. Union Cnty. Bd. of Comm'rs, No. COA14-633 (no reporter citation appeared in a fetched document)
- Type: opinion, N.C. Court of Appeals, 7 April 2015. McCullough, J.; Calabria and Stroud, JJ., concur (3-0)
- Posture: appeal from a judgment on a jury verdict ordering the county to add $4,973,134 (current expense) and $86,184,005 (capital) for 2013-14
- Disposition: new trial
- Funding effect: a budget dispute is confined to the school board's proposed budget for that year; unfunded requests do not carry over. No money ordered on appeal
- URL: https://appellate.nccourts.org/opinions/?c=2&pdf=32328
- Accessed: 2026-12-23
- File: c-union-2015.txt

**Fact:** The verdict appealed. (PDF p. 6)

> The jury also found that an additional $4,973,134 in current expense funding and an additional $86,184,005 in capital outlay funding, beyond the amounts already appropriated by defendant, was legally necessary from defendant in order to maintain a system of free public schools.

**Fact:** Note on the statute: amended in 2013 to reflect Beaufort. (PDF p. 10)

> Subsequent to the Beaufort decision and during the pendency of the current budget dispute, prior to the filing of this case, the General Assembly amended N.C. Gen. Stat. § 115C-431(c) to reflect the Court’s holding in Beaufort.

**Fact:** Held: the dispute is limited to the proposed budget for the year. (PDF p. 21)

> We hold N.C. Gen. Stat. § 115C- 431(c) was never intended to open the door to allow the fact finder to consider evidence outside the scope of the proposed budget and award funding beyond that requested by the board of education, whose duty it is to request sufficient funding to maintain a system of free public schools.

**Fact:** Held: unfunded prior-year requests do not carry forward. (PDF p. 20)

> By implication, if plaintiff does not initiate the dispute resolution process in N.C. Gen. Stat. § 115C-431, it has accepted that the appropriations by defendant were sufficient for that year. Unfunded requests from prior year’s proposed budgets are not automatically carried forward and considered in subsequent years.

**Fact:** Held: an instruction equating below-grade-level performance with denial of a sound basic education was error. (PDF p. 25)

> School funding cannot guarantee student performance; but only the opportunity for students to receive a sound basic education.

**Fact:** Disposition. (PDF p. 26)

> Having determined the budget dispute resolution process outlined in N.C. Gen. Stat. § 115C-431 concerns plaintiff’s proposed budget for the 2013-2014 fiscal year, we hold the trial court erred in allowing evidence outside the scope of the proposed budget for the 2013-2014 fiscal year into evidence and remand for a new trial.

### C9. G.S. 115C-431 as it now reads (county budget disputes)

- Title: N.C. Gen. Stat. § 115C-431, history note ending 2013-141, s. 1; 2018-83, s. 1
- Type: statute, N.C. General Assembly (current codified text)
- Funding effect: since the 2018 amendment in the history note (inferred from the note; the act was not opened) a current-expense impasse is settled by formula and only capital outlay may go to court
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-431.html
- Accessed: 2026-12-23
- File: c-gs-115C-431.txt

**Fact:** Current-expense impasse: prior-year county money per student, raised by the Employment Cost Index change.

> (2) The amount from subdivision (1) of this subsection, rounded to the nearest penny, shall then be multiplied by the sum of one plus the twelve month percent change in the second quarter Employment Cost Index for elementary and secondary school workers as reported by the Federal Bureau of Labor Statistics.

**Fact:** No court challenge to the formula result.

> (b3) Neither the local board of education nor the board of county commissioners shall file any legal action challenging the determination as to the funds to be appropriated by the board of county commissioners to the local current expense fund in accordance with the formulas found in subsections (b1) and (b2) of this section.

**Fact:** Court action is for capital outlay.

> (c) Within five days after an announcement of no agreement on the amount of money to be appropriated to the capital outlay fund by the mediator, the local board of education may file an action in the superior court division of the General Court of Justice.

### C10. Silver v. Halifax County Board of Commissioners (2018)

- Title: Silver v. Halifax Cnty. Bd. of Comm'rs, No. 338A17, 371 N.C. 855 (citation as given in the Court's filing list)
- Type: opinion, Supreme Court of North Carolina, 21 December 2018. Jackson, J., for the Court; the slip opinion carries no separate opinion
- Posture: appeal of right from a divided Court of Appeals decision affirming dismissal of students' claims against the county commissioners (three school systems in Halifax County)
- Disposition: affirmed (dismissal stands)
- Funding effect: the constitutional duty to provide a sound basic education is the State's alone; county duties are statutory
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=37755
- Accessed: 2026-12-23
- File: c-silver-2018.txt

**Fact:** Held: the State, not the county, is solely responsible. (PDF p. 2)

> Because we conclude that the State—and not a board of county commissioners—is solely responsible for guarding and preserving the right of every child in North Carolina to receive a sound basic education pursuant to the North Carolina Constitution, we affirm the decision of the Court of Appeals.

**Fact:** Said: statutes make counties responsible for facilities and supplies. (PDF p. 13)

> Indeed, the General Assembly has chosen to enact many statutes making county boards of commissioners responsible for certain costs associated with LEA operations. See, e.g., N.C.G.S. § 115C-408(b) (2017) (“[T]he facilities requirements for a public education system will be met by county governments.”); id. §§ 115C-521(b), -524(b) (2017) (requiring boards of commissioners to provide funds for the erection of “school buildings equipped with suitable school furniture and apparatus” and to ensure that these buildings are in “good repair” and

**Fact:** Held: the duty cannot be delegated to a county. (PDF p. 19)

> If, according to Leandro II, the General Assembly may not delegate or shift some of its responsibility to provide an opportunity for a sound basic education to a local school board, an agency of the State, then it follows that the General Assembly also may not pass this same responsibility on to a county board of commissioners, also an agency of the State.

**Fact:** Said: counties must still obey statutes, and the State must correct a county that hinders. (PDF p. 21)

> Nothing in this opinion should be read to suggest that a county board of commissioners, or any other local entity with duties imposed by General Assembly enactments, may ignore statutory requirements laid out by the legislature. Furthermore, to the extent that a county, as an agency of the State, hinders the opportunity for children to receive a sound basic education, it is the State’s constitutional burden to take corrective action.

**Fact:** Holding applied: the remedy for harms lies against the State. (PDF p. 23)

> The allegations in plaintiffs’ complaint, if true, are precisely the type of harm Leandro I and its progeny are intended to address. In keeping with Leandro, however, the duty to remedy these harms rests with the State, and the State alone.

## Charter school share of local money

### C11. Francine Delany New School for Children v. Asheville City Board of Education (N.C. App. 2002)

- Title: Francine Delany New School for Children, Inc. v. Asheville City Bd. of Educ., 150 N.C. App. 338, 563 S.E.2d 92; review denied, 356 N.C. 670 (2003), as recited in C12
- Type: opinion, N.C. Court of Appeals, 21 May 2002. Bryant, J.; Martin and Timmons-Goodson, JJ., concur (3-0)
- Posture: appeal from summary judgment for the charter school
- Disposition: affirmed
- Funding effect: charter schools share supplemental school tax revenue and fines and forfeitures, not only the county appropriation
- URL: https://static.case.law/nc-app/150/html/0338-01.html
- Accessed: 2026-12-23
- File: c-nc-app-150-338.txt

**Fact:** Held: "local current expense appropriation" means the local current expense fund. (at 347)

> we hold that the trial court did not err in concluding that the phrase “local current expense appropriation” in the Charter School Funding Statute, N.C.G.S. § 115C-238.29H(b), is synonymous with the phrase “local current expense fund” in the School Budget and Fiscal Control Act, N.C.G.S. § 115C-426(e).

**Fact:** Held: the charter school gets its share of supplemental taxes and fines. (at 347)

> We further hold that the trial court did not err in concluding that Delany School is entitled to a share of supplemental school taxes and penal fines and forfeitures received by the Board.

### C12. Sugar Creek Charter School v. Charlotte-Mecklenburg Board of Education (N.C. App. 2008) ("Sugar Creek I")

- Title: Sugar Creek Charter Sch., Inc. v. Charlotte-Mecklenburg Bd. of Educ., 188 N.C. App. 454, 655 S.E.2d 850; review denied, 362 N.C. 481 (2008), as recited in C13
- Type: opinion, N.C. Court of Appeals, 5 February 2008. Stephens, J.; McCullough and Calabria, JJ., concur (3-0)
- Posture: cross-appeals from summary judgment on 2001-02 to 2004-05 funding
- Disposition: reversed and remanded with instructions in part, affirmed in part
- Funding effect: county money for pre-kindergarten and a high school program that sat in the local current expense fund had to be shared; the per-pupil figure must be computed the same way for both sides
- URL: https://static.case.law/nc-app/188/html/0454-01.html
- Accessed: 2026-12-23
- File: c-nc-app-188-454.txt

**Fact:** Held: everything in the local current expense fund is shared per pupil. (at 460)

> Thus, the Charter Schools are entitled to an amount equal to the per pupil amount of all money contained in the local current expense fund.

**Fact:** Held: the per-pupil calculation must be consistent. (at 464)

> Accordingly, we hold the trial court correctly determined that CMS’s method of calculating the local per pupil funding was inconsistent with N.C. Gen. Stat. § 115C-238.29H, and the trial court correctly ordered CMS to allocate the funds to the Charter Schools and CMS on the same basis.

### C13. Sugar Creek Charter School v. Charlotte-Mecklenburg Board of Education (N.C. App. 2009) ("Sugar Creek II")

- Title: Sugar Creek Charter Sch., Inc. v. Charlotte-Mecklenburg Bd. of Educ., 195 N.C. App. 348, 673 S.E.2d 667; appeal dismissed and review denied, 363 N.C. 663 (2009), as recited in C15
- Type: opinion, N.C. Court of Appeals, 17 February 2009. McGee, J.; Bryant and Geer, JJ., concur (3-0)
- Posture: appeal from a $1,295,857 summary judgment for 2003-04 to 2006-07
- Disposition: reversed as to State textbooks, remanded; otherwise affirmed
- Funding effect: fund balance, hurricane relief, sales tax refunds, preschool money and donations held in the current expense fund were shared; State textbooks were not
- URL: https://static.case.law/nc-app/195/html/0348-01.html
- Accessed: 2026-12-23
- File: c-nc-app-195-348.txt

**Fact:** Held: charter schools may sue; superior court has jurisdiction. (at 357)

> We hold that § 115C-238.29H(b) creates an implied cause of action in favor of Plaintiffs when they allege violation of the mandatory provisions of this statute.

**Fact:** Held: fund balance is shared (narrowed by C14). (at 360)

> We hold the trial court did not err in including the fund balance in its calculation of its award.

**Fact:** Disposition. (at 362)

> We reverse the trial court’s award insofar as it requires Defendants to share moneys with Plaintiffs related to the textbooks Defendants receive from the BOE and remand for further action consistent with this holding. We affirm the judgment of the trial court in every other respect.

### C14. Charter Day School v. New Hanover County Board of Education (N.C. App. 2014)

- Title: Charter Day Sch., Inc. v. New Hanover Cnty. Bd. of Educ., 232 N.C. App. 339
- Type: opinion, N.C. Court of Appeals, 18 February 2014. McCullough, J.; Elmore and Davis, JJ., concur (3-0)
- Posture: appeal from judgment for the charter school on 2007-08 to 2009-10
- Disposition: reversed in part, affirmed in part
- Funding effect: only appropriated fund balance is shared; pre-kindergarten children are left out of the pupil count
- URL: https://static.case.law/nc-app/232/html/0339-01.html
- Accessed: 2026-12-23
- File: c-nc-app-232-339.txt

**Fact:** Held: only appropriated fund balance is shared. (at 345-347)

> Therefore, only that portion of the fund balance that is actually appropriated in a particular year is to be included in the local current expense fund and subject to pro rata allocation pursuant to the Charter School Funding Statute.

**Fact:** Held: pre-kindergarten children are not counted. (at 348-349)

> we hold pre-K students should not be included in the pupil count for purposes of calculating the per pupil local current expense appropriation.

### C15. Thomas Jefferson Classical Academy v. Cleveland County Board of Education (N.C. App. 2014, on rehearing)

- Title: 236 N.C. App. 207, 763 S.E.2d 288 (replacing the opinion of 3 June 2014, 234 N.C. App. 318, after rehearing)
- Type: opinion, N.C. Court of Appeals, 2 September 2014. Stroud, J.; Dillon, J., concurs; Robert N. Hunter, Jr., J., concurs in part and dissents in part
- Posture: appeal from a judgment that money moved to a special revenue fund was shareable (2009-10)
- Disposition: remanded in part, reversed in part (attorney fees)
- Funding effect: defined "restricted" money that may be kept out of the shared fund
- URL: https://static.case.law/nc-app/236/html/0207-01.html
- Accessed: 2026-12-23
- File: c-nc-app-236-207.txt

**Fact:** Held: the definition of restricted funds. (at 213)

> Based on the prior cases and the language of the applicable statutes, we define “restricted” funds as those funds which have been designated by the donor for some specific program or purpose, rather than for the general K-12 population of the local school system.

**Fact:** Held: restricted money should sit in a separate fund or may lose that status. (at 213-214)

> The local school administrative unit should place such restricted funds into a fund separate and apart from the local current expense fund, and if it fails to do so, the funds may lose their “restricted” status.

**Fact:** Held: a school board is not a state agency for attorney fees. (at 216)

> We hold that the trial court erred in awarding plaintiff attorney’s fees under N.C. Gen. Stat. § 6-19.1 because defendant is not an agency for purposes of that statute.

### C16. Thomas Jefferson Classical Academy v. Cleveland County Board of Education (N.C. App. 2015), affirmed (N.C. 2016)

- Title: No. COA15-464 (N.C. App. 3 November 2015), affirmed per curiam, No. 400A15 (N.C. 10 June 2016)
- Type: opinions. Court of Appeals: Tyson, J.; McCullough, J., concurs; Bryant, J., concurs in part and dissents in part. Supreme Court: per curiam, "AFFIRMED"
- Posture: appeal of a $54,527.80 judgment after the remand in C15
- Disposition: affirmed at both levels
- Funding effect: tuition, indirect cost, Medicaid, E-Rate and several grant reimbursements found unrestricted on this record and shared
- URL: https://appellate.nccourts.org/opinions/?c=2&pdf=33355
- Accessed: 2026-12-23
- File: c-tj-2015.txt

**Fact:** Court of Appeals conclusion. (PDF p. 27)

> The trial court properly concluded certain funds, discussed supra, were not restricted.

### C17. Thomas Jefferson Classical Academy v. Cleveland County Board of Education (N.C. 2016)

- Title: No. 400A15, per curiam
- Type: opinion, Supreme Court of North Carolina, 10 June 2016
- Funding effect: left C16 in place; no reasoning given
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=34401
- Accessed: 2026-12-23
- File: c-tj-2016.txt

**Fact:** The whole disposition. (PDF p. 1)

> Appeal pursuant to N.C.G.S. § 7A-30(2) from the decision of a divided panel of the Court of Appeals, ___ N.C. App. ___, 778 S.E.2d 295 (2015), affirming a judgment entered on 29 January 2015 by Judge Jesse B. Caldwell, III in Superior Court, Cleveland County.

**Fact:** Result. (PDF p. 1)

> PER CURIAM. AFFIRMED.

### C18. G.S. 115C-218.105 as it now reads (charter school funds)

- Title: N.C. Gen. Stat. § 115C-218.105, history note ending 2025-80, s. 7
- Type: statute, N.C. General Assembly
- Funding effect: replaces the former G.S. 115C-238.29H construed in C11 to C16; now uses "per pupil share of the local current expense fund"
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-218.105.html
- Accessed: 2026-12-23
- File: c-gs-115C-218.105.txt

**Fact:** Local share.

> (c) If a student attends a charter school, the local school administrative unit in which the child resides shall transfer to the charter school an amount equal to the per pupil share of the local current expense fund of the local school administrative unit for the fiscal year.

**Fact:** Supplemental tax money stays in its tax district.

> The amount transferred under this subsection that consists of revenue derived from supplemental taxes shall be transferred only to a charter school located in the tax district for which these taxes are levied and in which the student resides.

### C19. G.S. 115C-426(c) as it now reads (funds kept outside the shared fund)

- Title: N.C. Gen. Stat. § 115C-426, uniform budget format
- Type: statute, N.C. General Assembly
- Funding effect: lists money that may be held outside the shared fund, including several items the cases above required to be shared (comparison is mine)
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-426.html
- Accessed: 2026-12-23
- File: c-gs-115C-426.txt

**Fact:** The list of other funds and the fund balance rule.

> other funds may be used to account for reimbursements, including indirect costs, fees for actual costs, tuition, sales tax revenues distributed using the ad valorem method pursuant to G.S. 105-472(b)(2), sales tax refunds, gifts and grants restricted as to use, trust funds, federal appropriations made directly to local school administrative units, municipal appropriations made directly to local school administrative units under G.S. 160A-700, and funds received for prekindergarten programs. In addition, the appropriation or use of fund balance or interest income by a local school administrative unit shall not be construed as a local current expense appropriation included as a part of the local current expense fund.

## Fines, penalties and forfeitures

### C20. North Carolina School Boards Association v. Moore (2005)

- Title: N.C. Sch. Bds. Ass'n v. Moore, 359 N.C. 474, 614 S.E.2d 504
- Type: opinion, Supreme Court of North Carolina, 1 July 2005. Parker, J., for the Court; Newby, J., did not participate; the HCAP text carries no separate opinion
- Posture: review of a divided Court of Appeals decision (160 N.C. App. 253) on which state-collected payments go to schools under art. IX, § 7, and on the statutes pooling them
- Disposition: affirmed in part, reversed in part, remanded
- Funding effect: punitive (not remedial) payments belong to the schools; the legislature may pool them statewide and earmark them (then, to school technology)
- URL: https://static.case.law/nc/359/html/0474-01.html
- Accessed: 2026-12-23
- File: c-nc-359-474.txt

**Fact:** Held: tax penalties go to schools. (at 491)

> Based on the foregoing, we conclude that the penalties assessed pursuant to Chapter 105 of the General Statutes are imposed as a monetary payment for a taxpayer’s noncompliance with a mandate of the Revenue Act and that under this Court’s decision in Mussallam, they are subject to Article IX, Section 7.

**Fact:** Held: the unauthorized substances excise tax does not. (at 493)

> Applying the test established in Mussallam, we hold that the excise tax on unauthorized substances is not a penalty subject to the provisions of Article IX, Section 7

**Fact:** Held: university parking and traffic penalties do. (at 497)

> What is in question are civil penalties collected under N.C.G.S. § 116-44.4(h), and they belong to the public schools under Article IX, Section 7.

**Fact:** Held: university library fines do not. (at 499)

> We conclude, therefore, that the monies collected for library materials are remedial and, thus, not subject to Article IX, Section 7.

**Fact:** Held: overweight-vehicle penalties do. (at 502-503)

> We hold, therefore, that payments under N.C.G.S. § 20-118(e) are subject to Article IX, Section 7 and belong to the public schools.

**Fact:** Held: insurance-lapse penalties do. (at 503)

> We hold that the penalties imposed under N.C.G.S. § 20-309(e) are subject to Article IX, Section 7 and belong to the public schools.

**Fact:** Held: unemployment insurance penalties do. (at 505)

> We hold that the penalties collected under N.C.G.S. § 96-10 are subject to Article IX, Section 7 and are payable for the benefit of the public schools.

**Fact:** Held: late license renewal fees do not. (at 507)

> Inasmuch as these late fees or penalties are not intended to punish the licensee, they are not subject to Article IX, Section 7.

**Fact:** Held: environmental project payments in lieu of penalties do. (at 510)

> We affirm the holding of the Court of Appeals that monies paid to fund a SEP, including the money paid by the City of Kinston to Lenoir Community College, are subject to Article IX, Section 7.

**Fact:** Held: the pooled fund statutes are constitutional. (at 512)

> The statutory scheme described in N.C.G.S. § 115C-457.1 through -457.3 does not violate Article IX, Section 7 of the North Carolina Constitution.

**Fact:** Held: penalties paid by school systems go into the pool and back to all systems. (at 515)

> Accordingly, we hold that monies received from civil penalties paid by public schools must be deposited into the Civil Penalty Fund, after which the monies will be distributed to all local public school systems statewide as mandated by statute.

**Fact:** Note: the constitution was amended effective 1 January 2005 to authorize the State fund. (at 481)

> The General Assembly may place in a State fund the clear proceeds of all civil penalties, forfeitures, and fines which are collected by State agencies and which belong to the public schools pursuant to subsection (a) of this section. Moneys in such State fund shall be faithfully appropriated by the General Assembly, on a per pupil basis, to the counties, to be used exclusively for maintaining free public schools.

### C21. G.S. 115C-457.1 to -457.3 as they now read (the pooled fund)

- Title: N.C. Gen. Stat. § 115C-457.3
- Type: statute, N.C. General Assembly
- Funding effect: the current use of the pooled money differs from the technology earmark Moore described
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-457.3.html
- Accessed: 2026-12-23
- File: c-gs-115C-457.3.txt

**Fact:** Appropriated to the State Public School Fund.

> (a) The General Assembly shall appropriate moneys in the Civil Penalty and Forfeiture Fund in the Current Operations Appropriations Act. These appropriations shall be made to the State Public School Fund for allotment by the State Board of Education, on behalf of the counties, to local school administrative units on a per pupil basis in accordance with Article IX, Section 7(b) of the North Carolina Constitution.

**Fact:** Allocated by allotted average daily membership.

> (b) In accordance with subsection (a) of this section, the State Board of Education shall allocate these funds according to the allotted average daily membership of each local school administrative unit as determined by and certified to the local school administrative units and the board of county commissioners by the State Board pursuant to G.S. 115C-430.

### C22. G.S. 115C-457.2 (collection cost cap)

- Title: N.C. Gen. Stat. § 115C-457.2
- Type: statute
- Funding effect: caps what a collecting agency may keep (20%, against the 10% Moore described)
- URL: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_115C/GS_115C-457.2.html
- Accessed: 2026-12-23
- File: c-gs-115C-457.2.txt

**Fact:** Collection cost cap.

> The clear proceeds of these funds include the full amount of all civil penalties, civil forfeitures, and civil fines collected under authority conferred by the State, diminished only by the actual costs of collection, not to exceed twenty percent (20%) of the amount collected.

## Public money and private schools

### C23. Hart v. State (2015)

- Title: Hart v. State, 368 N.C. 122, 774 S.E.2d 281, No. 372A14
- Type: opinion, Supreme Court of North Carolina, 23 July 2015. Martin, C.J., for the Court (4-3); Hudson, J., dissents, joined by Beasley and Ervin, JJ.; Beasley, J., also dissents separately
- Posture: facial taxpayer challenge to the Opportunity Scholarship Program; trial court had enjoined it; heard by the Supreme Court before the Court of Appeals decided it
- Disposition: reversed; injunction dissolved
- Funding effect: general revenue may pay private school scholarships; the school fund provisions of art. IX and the Leandro standard do not reach that spending
- URL: https://static.case.law/nc/368/html/0122-01.html
- Accessed: 2026-12-23
- File: c-nc-368-122.txt

**Fact:** The program as then funded (facts). (at 129)

> The Opportunity Scholarship Program is funded by appropriations from general revenues to the Board of Governors of the University of North Carolina, which provides administrative support for the Authority. In fiscal year 2014-15, the General Assembly appropriated a total of $10,800,000 to the program.

**Fact:** Held: art. IX, § 6 does not bar general revenue for other educational programs. (at 133)

> Insofar as the General Assembly appropriates a portion of the State’s general revenues for the public schools, Section 6 mandates that those funds be faithfully used for that purpose. Article IX, Section. 6 does not, however, prohibit the General Assembly from appropriating general revenue to support other educational initiatives.

**Fact:** Held: the program used general revenue, not reserved school funds. (at 133)

> Because the Opportunity Scholarship Program was funded from general revenues, not from sources of funding that Section 6 reserves for our public schools, plaintiffs are not entitled to relief under this provision.

**Fact:** Held: the uniformity clause reaches only public schools. (at 134)

> The uniformity clause applies exclusively to the public school system and does not prohibit the General Assembly from funding educational initiatives outside of that system.

**Fact:** Held: the spending is for a public purpose. (at 138)

> Accordingly, the appropriations made by the General Assembly for the Opportunity Scholarship Program were for a public purpose under Article V, Sections 2(1) and 2(7).

**Fact:** Held: Leandro does not reach private schools. (at 139)

> It is axiomatic that the responsibility Leandro places on the State to deliver a sound basic education has no applicability outside of the education delivered in our public schools.

**Fact:** Separate opinion (Hudson, J.), not the holding. (at 149)

> Without meaningful standards meant to ensure that this or any minimum threshold is met, public funds cannot be spent constitutionally through this Opportunity Scholarship Program.

**Fact:** Separate opinion (Beasley, J.), not the holding. (at 155)

> In setting education policy, the danger posed by the General Assembly in designating general funds for nonpublic education and a non-public puipose is that it effectively undermines the support the legislature is constitutionally obligated to provide to the public school system.

## The judicial power to order money: the Richmond County cases

### C24. Richmond County Board of Education v. Cowell (N.C. App. 2015)

- Title: No. COA14-1115, cited in C25 as 776 S.E.2d 244
- Type: opinion, N.C. Court of Appeals, 1 September 2015. Dillon, J.; Stroud and Davis, JJ., concur (3-0)
- Posture: appeal from summary judgment for the school board on a $50 motor vehicle surcharge sent to a county jail fund
- Disposition: affirmed
- Funding effect: a punitive surcharge labelled a cost still belonged to the schools under art. IX, § 7(a)
- URL: https://appellate.nccourts.org/opinions/?c=2&pdf=32602
- Accessed: 2026-12-23
- File: c-richmond-cowell-2015.txt

**Fact:** Held: the surcharge belongs to the schools. (PDF p. 4)

> We hold that the trial court correctly concluded that the $50.00 surcharge falls within the ambit of Article IX, Section 7(a).

### C25. Richmond County Board of Education v. Cowell (N.C. App. 2017)

- Title: No. COA17-112, cited in C26 as 254 N.C. App. 422
- Type: opinion, N.C. Court of Appeals, 18 July 2017. Dietz, J.; Elmore and Arrowood, JJ., concur (3-0)
- Posture: appeal from a writ of mandamus ordering state officers to pay the $272,300 judgment from the treasury
- Disposition: reversed
- Funding effect: a court may declare that school money was diverted and enter judgment, but may not order payment of unappropriated money; the Supreme Court endorsed this reasoning on 18 December 2026 (C40)
- URL: https://appellate.nccourts.org/opinions/?c=2&pdf=35570
- Accessed: 2026-12-23
- File: c-richmond-cowell-2017.txt

**Fact:** Held: the general rule. (PDF p. 2)

> Under the Separation of Powers Clause in our State constitution, no court has the power to order the legislature to appropriate funds or to order the executive branch to pay out money that has not been appropriated.

**Fact:** Held: no order to draw money from the treasury. (PDF p. 9)

> Thus, when the courts enter a judgment against the State, and no funds already are available to satisfy that judgment, the judicial branch has no power to order State officials to draw money from the State treasury to satisfy it.

**Fact:** Said: where the remedy lies. (PDF p. 12)

> We have pronounced our judgment. If the other branches of government still ignore it, the remedy lies not with the courts, but at the ballot box.

### C26. Richmond County Board of Education v. Folwell (N.C. App. 2025)

- Title: No. COA24-827
- Type: opinion, N.C. Court of Appeals, 2 April 2025. Dillon, C.J.; Collins, J., concurs; Flood, J., dissents (2-1)
- Posture: interlocutory appeal from denial of a motion to dismiss an action renewing the unpaid judgment
- Disposition: affirmed; reversed by the Supreme Court (C40)
- Funding effect at the time: the judgment could be renewed but not collected without an appropriation. Reversed on 18 December 2026 (C40)
- URL: https://appellate.nccourts.org/opinions/?c=2&pdf=44328
- Accessed: 2026-12-23
- File: c-richmond-folwell-2025.txt

**Fact:** Held: the judgment remains uncollected. (PDF p. 7)

> In sum, Plaintiff obtained a valid judgment in the prior action, though Plaintiff at present cannot collect, as our General Assembly has not appropriated the money to pay the judgment.

**Fact:** Held: it may be renewed (the sentence begins on the previous page with "a party with a valid judgment against the State"). (PDF p. 8)

> to bring a renewal action on that judgment under G.S. 1-47.

## The remedial phase (2017 to 2022)

The trial court orders of 2018 to 2022 and the Court of Appeals writ were not opened. C27 gives the Supreme Court's own account of them, from the 2022 opinion. C33 (2026) later declared every court decision entered after 24 July 2017 void.

### C27. Trial court orders and the writ of prohibition, as recounted in Hoke III (2022)

- Title: Account of orders of the Superior Court, Wake County, and of the Court of Appeals (P21-511), in Hoke Cnty. Bd. of Educ. v. State, 382 N.C. 386
- Type: secondhand account of court orders inside an opinion of the Supreme Court of North Carolina, 4 November 2022
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=41895
- Accessed: 2026-12-23
- File: c-hoke-2022.txt

**Fact:** State Board motion for relief (majority dates it 10 July 2017; the 2022 dissent and 2026 opinion also use other July dates). (PDF p. 32)

> On 10 July 2017, the State Board of Education filed a Motion for Relief Pursuant to Rule 60 and Rule 12 requesting that the trial court relinquish jurisdiction over the case.

**Fact:** WestEd report (majority date). (PDF p. 37)

> On 4 October 2019, WestEd submitted its final report to the trial court.

**Fact:** WestEd conclusions as described. (PDF p. 37)

> Accordingly, the WestEd Report issued eight primary findings and recommendations. These recommendations included revising the state funding model to provide adequate and equitable resources

**Fact:** January 2020 consent order. (PDF p. 40)

> the trial court ordered “the State Defendants to work expeditiously and without delay to take all necessary actions to create and fully implement” a comprehensive remedial plan

**Fact:** Remedial plan timetable (September 2020 consent order). (PDF p. 42)

> Comprehensive Remedial Plan to be fully implemented by the end of 2028 with the objective of fully satisfying the Defendant’s Leandro obligations by the end of 2030.”

**Fact:** June 2021 order. (PDF p. 43)

> the trial court ordered that “the [CRP] shall be implemented in full and in accordance with the timelines set forth therein,

**Fact:** 10 November 2021 transfer order: amounts. (PDF p. 52)

> (a) Department of Health and Human Services (“DHHS”): $189,800,000.00; (b) Department of Public Instruction (“DPI”): $1,522,058,000.00; and (c) University of North Carolina System: $41,300,000.00

**Fact:** The 2021 budget funded part of the plan (State evidence). (PDF p. 58)

> the Budget Act funded approximately 60 percent of year 2 CRP programs and 49 percent of year three programs.”

**Fact:** 30 November 2021: Court of Appeals writ of prohibition. (PDF p. 55)

> also on 30 November 2021, the Court of Appeals issued a writ of prohibition restraining the trial court from proceeding in the matter.

**Fact:** April 2022 order: shortfall. (PDF p. 59)

> the total underfunding of CRP programs during years 2 and 3 . . . is $785,106,248 in the aggregate.

**Fact:** April 2022 order: transfer directive removed because of the writ. (PDF p. 59)

> the 10 November Order should be amended to remove a directive that State officers or employees transfer funds from the State treasury to fully fund the CRP

### C28. Hoke County Board of Education v. State (2022) ("Hoke III", called "Leandro IV" by its authors' side)

- Title: Hoke Cnty. Bd. of Educ. v. State, 382 N.C. 386, 879 S.E.2d 193, 2022-NCSC-108, No. 425A21-2 (reporter citation as given in C33)
- Type: opinion, Supreme Court of North Carolina, 4 November 2022. Hudson, J., for a four-justice majority; Berger, J., dissents, joined by Newby, C.J., and Barringer, J. (4-3)
- Posture: bypass review of the 10 November 2021 and 26 April 2022 orders
- Disposition: November 2021 transfer directive affirmed and reinstated; April 2022 order vacated in part and reversed in part; remanded to recalculate and order the transfer; writ stayed (by separate order)
- Status: declared void for lack of subject matter jurisdiction on 2 April 2026 (C33)
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=41895
- Accessed: 2026-12-23
- File: c-hoke-2022.txt

**Fact:** Holding and remand. (PDF p. 6)

> Accordingly, we affirm and reinstate the trial court’s 10 November 2021 Order’s directive instructing certain State officials to transfer the funds necessary to comply with Years 2 and 3 of the State’s Comprehensive Remedial Plan. We vacate in part and reverse in part the trial court’s April 2022 Order removing that transfer directive. We remand the case to the trial court for the narrow purpose of recalculating the amount of funds to be transferred in light of the State’s 2022 Budget.

**Fact:** Holding: the appropriations power is bound by the education provisions. (PDF p. 84)

> we hold that our Constitution requires the General Assembly to exercise its power under the Appropriations Clause in contemporaneous compliance with its duties under the Education Provisions.

**Fact:** Holding: a court may order a transfer. (PDF p. 89)

> we hold that because the Constitution itself requires the General Assembly to adequately fund the state’s system of public education, in exceedingly rare and extraordinary circumstances, a court may remedy an ongoing violation of the constitutional right to the opportunity to a sound basic education by ordering the transfer of adequate available state funds.

**Fact:** Stated limits. (PDF p. 118)

> Before doing so, however, the court must first exhaust all established alternative procedural methods. Alamance, 329 N.C. at 100– 01. Further, a court exercising such extraordinary authority must minimize its encroachment by seeking the least intrusive remedy.

**Fact:** Stated scope. (PDF p. 121)

> today’s ruling creates precedent for the exercise of this type of judicial remedial power in exactly one circumstance: when the recalcitrant inaction of the legislative or executive branch indefinitely violates the fundamental constitutional rights of the people after years of judicial deference.

**Fact:** Holding: the violation was statewide. (PDF p. 115)

> properly concluded based on an abundance of clear and convincing evidence that the State’s Leandro violation was statewide.

**Fact:** Remand instructions (first). (PDF p. 124)

> First, we order the trial court to recalculate the funding required for full compliance with years two and three of the CRP in light of the 2022 Budget Act.

**Fact:** Remand instructions (third). (PDF p. 125)

> Third, we order the trial court to retain jurisdiction over the case in order to monitor compliance with its order and with future years of the CRP.

**Fact:** The majority on its own remedy. (PDF p. 125)

> We recognize that the remedy decreed by the trial court’s November 2021 Order and reinstated by this Court today is extraordinary. It exercises powers at the outer bounds of the reach of the judiciary and encroaches into the traditional responsibilities of our coequal branches of government.

**Fact:** Dissent (Berger, J.), not the holding: no statewide finding. (PDF p. 166)

> Thus, this case as refined by our opinions in Leandro and Hoke County did not present a statewide claim that the education system in North Carolina was deficient, and there has never been any such holding.

**Fact:** Dissent, not the holding: disposition it would have ordered. (PDF p. 227)

> The trial court orders dated November 10, 2021 and April 26, 2022 should be vacated, and this matter should be remanded for a remedial hearing on the Hoke County claims as required by our decision in Hoke County.

**Fact:** Dissent gives a different DPI figure from the majority (see C27). (PDF p. 183)

> (b) Department of Public Instruction (“DPI”): $1,522,053,000.00

## After the 2022 opinion

### C29. Order staying the writ of prohibition (4 November 2022)

- Title: Order, Nos. 425A21-1 and 425A21-2
- Type: order, Supreme Court of North Carolina. Berger, J., dissents, joined by Newby, C.J., and Barringer, J.
- URL: https://appellate.nccourts.org/orders.php?t=A&court=1&id=409974&pdf=1&a=0&docket=1&dev=1
- Accessed: 2026-12-23
- File: c-order-stay-2022-11-04.txt

**Fact:** Stay. (PDF p. 3)

> we hereby stay the Writ of Prohibition pending any further filings in 425A21-1 pertaining to issues not already addressed in the opinion filed on this day in 425A21-2.

### C30. Order reinstating the writ of prohibition (3 March 2023)

- Title: Order, No. 425A21-1
- Type: order, Supreme Court of North Carolina, signed Allen, J.; Morgan and Earls, JJ., dissent
- Effect: the transfer could not be carried out while the writ stood
- URL: https://appellate.nccourts.org/orders.php?t=A&court=1&id=414305&pdf=1&a=0&docket=1&dev=1
- Accessed: 2026-12-23
- File: c-order-lift-stay-2023-03-03.txt

**Fact:** Ruling. (PDF p. 3)

> we lift the stay, thereby reinstating the writ of prohibition, until this Court has an opportunity to address the remaining issues in this case.

**Fact:** Dissent (Earls, J.), not the ruling. (PDF p. 5)

> Today’s order abandons the concepts of respect for precedent, law of the case, stare decisis, and the rule of law all in the name of preventing the State from complying with its constitutional duty to provide a sound basic education to the children of this state.

### C31. Trial court order of 17 April 2023, as recounted in 2026

- Title: Account in Hoke Cnty. Bd. of Educ. v. State, No. 425A21-3 (2026); the order itself was not opened
- Type: secondhand account of a Superior Court order (Ammons, J.)
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=45764
- Accessed: 2026-12-23
- File: c-hoke-2026.txt

**Fact:** Recalculated, but no transfer ordered. (PDF p. 81)

> On 17 April 2023, the trial court entered an order with recalculated figures. Because this Court had reinstated the writ of prohibition, the trial court did not carry out Hoke County III’s directive to order the applicable state officials to transfer the funds as an appropriation under law.

### C32. Order allowing bypass review (20 October 2023)

- Title: Order, No. 425A21-3
- Type: order, Supreme Court of North Carolina (entered in conference 18 October 2023, certified 20 October 2023). Berger, J., concurs (Dietz and Allen, JJ., join); Earls, J., dissents
- URL: https://appellate.nccourts.org/orders.php?t=A&court=1&id=423841&pdf=1&a=0&docket=1&dev=1
- Accessed: 2026-12-23
- File: c-order-bypass-2023-10-20.txt

**Fact:** Review limited to jurisdiction. (PDF p. 2)

> the Court hereby allows the petition solely on the question of whether the trial court lacked subject matter jurisdiction to enter its order of 17 April 2023.

### C33. Hoke County Board of Education v. State (decided 2 April 2026)

- Title: Hoke Cnty. Bd. of Educ. v. State, 389 N.C. 198, No. 425A21-3 (2 April 2026), slip opinion, 244 pages; the reporter citation was seen in C40
- Type: opinion, Supreme Court of North Carolina; heard 22 February 2024. Newby, C.J., "Opinion of the Court"; Berger, J., concurs; Earls, J., dissents (Riggs, J., joins); Dietz, J., dissents; Riggs, J., dissents (Earls, J., joins)
- Vote: 4-3 on disposition. This is inferred from three dissents on a seven-justice court; the slip opinion does not list who joined the Chief Justice
- Posture: bypass review of the 17 April 2023 order, on subject matter jurisdiction only
- Disposition: order vacated; entire action dismissed with prejudice
- Funding effect: no court order in this case now directs money to schools or finds a violation after 24 July 2017; the 2022 transfer ruling is void
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=45764
- Accessed: 2026-12-23
- File: c-hoke-2026.txt

**Fact:** Answer to the question presented. (PDF p. 3)

> We conclude that the answer is no. Rather, litigants are required to properly invoke the trial court’s subject matter jurisdiction over claims they want resolved.

**Fact:** Holding: void from 24 July 2017, including Hoke III. (PDF p. 10)

> Consequently, we hold that any court decision entered in this matter after 24 July 2017 was entered without subject matter jurisdiction and is void ab initio, meaning it is “a nullity anywhere, at any time, for any purpose.” High v. Pearce, 220 N.C. 266, 271, 17 S.E.2d 108, 112 (1941) (first citing Clark v. Carolina Homes, Inc., 189 N.C. 703, 128 S.E. 20 (1925); and then citing Carter v. Rountree, 109 N.C. 29, 13 S.E. 716 (1891)). This includes this Court’s opinion in Hoke County Board of Education v. State (Hoke County III), 382 N.C. 386, 879 S.E.2d 193 (2022), and the 17 April 2023 Order. The trial court order of 17 April 2023 is vacated, and this matter is dismissed with prejudice.

**Fact:** Why with prejudice. (PDF p. 10)

> Dismissal with prejudice is appropriate because the various complaints and amended complaints presented as-applied constitutional challenges to the education system of 1994, which no longer exists.

**Fact:** Ground: unpled facial challenge. (PDF p. 93)

> We hold that by no later than the Attorney General’s filing of the State Board’s motion for relief from the Hoke County judgment on 24 July 2017, the litigation had been so transformed that a proper invocation of the trial court’s subject matter jurisdiction over a facial challenge to the current system was required. Because no proper invocation was ever made, the trial court did not have subject matter jurisdiction to consider such a claim. Accordingly, any order entered after that date, including the trial court’s decision of 17 April 2023 and this Court’s decision in Hoke County III, are void ab initio.

**Fact:** Second ground: facial challenges go to a three-judge panel. (PDF p. 106)

> since 2014, the General Statutes have vested the subject matter jurisdiction to invalidate acts of the General Assembly as facially unconstitutional only in three-judge panels of the Superior Court, Wake County.

**Fact:** Left standing: Leandro and Hoke I described as important principles. (PDF p. 10)

> several of this Court’s decisions throughout this litigation have established important principles concerning the education rights in the constitution. Leandro v. State, 346 N.C. 336, 488 S.E.2d 249 (1997); Hoke Cnty. Bd. of Educ. v. State (Hoke County I), 358 N.C. 605, 599 S.E.2d 365 (2004).

**Fact:** Left standing: the 1994 system was facially constitutional, and the one established violation. (PDF p. 98)

> public education system of 1994, both in terms of its substance and funding, was indisputably facially constitutional. These acknowledgements from Leandro and Hoke County I were (and remain) the law of the case. The only established as-applied violation of defendants’ constitutional duty to provide schoolchildren with an opportunity for a sound basic education was a resource allocation issue impacting at-risk students in Hoke County.

**Fact:** Abandoned claims. (PDF p. 98)

> The remaining participants in this lawsuit are not actively litigating the original as-applied claims.

**Fact:** Courts and policy (reasoning in the conclusion). (PDF p. 109)

> the people did not vest the judicial branch with the power to resolve policy disputes between the other branches of government or to set education policy.

**Fact:** Final disposition line. (PDF p. 111)

> VACATED; ACTION DISMISSED WITH PREJUDICE.

**Fact:** Concurrence (Berger, J.), not the holding: Hoke III reasoning not expressly disavowed. (PDF p. 112)

> I therefore can only concur that the order below be vacated, this matter be dismissed, and any court action after July 2017 is void ab initio.

**Fact:** Concurrence, not the holding. (PDF p. 113)

> Consequently, the reasoning of Hoke III will remain as persuasive authority

**Fact:** Dissent (Earls, J.): the pleadings were statewide. (PDF p. 117)

> For the record, plaintiffs’ pleadings did challenge the statewide system. This Court several times confirmed that students and the school districts could and did bring a statewide challenge to the adequacy of the public education system and its funding.

**Fact:** Dissent (Earls, J.): no party asked for dismissal on this ground. (PDF p. 117)

> Specifically, no party asked this Court to dismiss this case because it was an improper “facial” challenge.

**Fact:** Dissent (Earls, J.): amount calculated after 2022 (compare the $785,106,248 of April 2022 in C27). (PDF p. 118)

> We ordered the trial court to calculate the final amount by which the Plan was underfunded for its initial stages—which the court did, in the amount of $678 million—and to order the State to honor the Plan’s terms by transferring the missing funds.

**Fact:** Dissent (Dietz, J.): no fatal jurisdictional defect. (PDF p. 194)

> I do not agree with the majority that there are fatal jurisdictional defects in this case.

**Fact:** Dissent (Dietz, J.): the remedy he would order. (PDF p. 208)

> I would remand this case to the trial court with instructions to stay the implementation of the comprehensive remedial plan, to pursue the procedural steps I outlined above, and to put this landmark case back on a path to a prompt, fair, and comprehensive judgment.

**Fact:** Dissent (Riggs, J.): dismissal should be without prejudice. (PDF p. 227)

> even when this Court has held that subject matter jurisdiction does not exist, the proper disposition has been dismissal without prejudice, permitting plaintiffs to refile if they remedy the jurisdictional defect, not dismissal with prejudice.

### C34. After the decision: rehearing and the older docket

- Title: Order on petition for rehearing, No. 425A21-3 (15 May 2026)
- Type: order, Supreme Court of North Carolina
- URL: https://appellate.nccourts.org/orders.php?t=A&court=1&id=469454&pdf=1&a=0&docket=1&dev=1
- Accessed: 2026-12-23
- File: c-order-rehearing-2026-05-15.txt

**Fact:** Plaintiffs' petition denied. (PDF p. 1)

> Upon consideration of the petition filed by Plaintiffs on the 7th day of May 2026 for rehearing of the decision of this Court pursuant to Rule 31, N. C. Rules of Appellate Procedure, the following order was entered and is hereby certified to the North Carolina Court of Appeals: Petition denied.

**Fact:** Two justices dissent. (PDF p. 1)

> Earls, J., and Riggs, J., dissent from this order.

### C35. Remaining 2021 filings dismissed as moot (17 June 2026)

- Title: Order, No. 425A21-1, certified 25 June 2026
- Type: order, Supreme Court of North Carolina
- Note: the order opened dismisses the appeal; it does not say the writ of prohibition is dissolved
- URL: https://appellate.nccourts.org/orders.php?t=A&court=1&id=396026&pdf=1&a=0&docket=1&dev=1
- Accessed: 2026-12-23
- File: c-order-dismiss-2026-06-25.txt

**Fact:** Appeal dismissed. (PDF p. 1)

> Upon consideration of the notice of appeal based on a substantial constitutional question filed by Plaintiffs on the 15th day of December 2021, the following order was entered and is hereby certified to the North Carolina Court of Appeals: Appeal dismissed as moot.

### C36. Docket sheet, No. 425A21-3 (read 23 December 2026)

- Title: Docket Sheet, Hoke County Board of Education v. State
- Type: the clerk's public docket
- Note: shows rehearing denied 15 May 2026 and no later filing; the decision's mandate date of 22 April 2026 was seen on the Court's 2026 filing list, not on this sheet
- URL: https://appellate.nccourts.org/dockets.php?court=1&docket=1-2021-0425-003&pdf=1&a=0&dev=1
- Accessed: 2026-12-23
- File: c-docket-425A21-3.txt

**Fact:** Case closed.

> Case Closed: | Yes

### C37. Opinion filing list, Supreme Court, 2026 (mandate date)

- Title: Supreme Court of North Carolina, opinions filed 2026
- Type: court web listing
- Note: the Hoke opinion is in the 2 April 2026 batch, whose heading gives the mandate date
- URL: https://appellate.nccourts.org/opinion-filings/?c=sc&year=2026
- Accessed: 2026-12-23
- File: c-sc-filings-2026.txt

**Fact:** Filing and mandate date of the 2 April 2026 batch.

> Filed: 2 April 2026 Mandate: 22 April 2026

**Fact:** Filing and mandate date of the 18 December 2026 batch, which includes C40.

> Filed: 18 December 2026 Mandate: 7 January 2027

## Related 2026 decisions

### C38. K.H. v. Dixon (2026): the education right is still enforced

- Title: K.H. v. Dixon, No. 290A24 (N.C. 14 August 2026), slip opinion
- Type: opinion, Supreme Court of North Carolina. Earls, J., for the Court; Allen, J., concurs (Newby, C.J., and Barringer, J., join; Dietz, J., concurs in that opinion without joining the majority); Berger, J., dissents
- Posture: appeal from dismissal of a student's state constitutional claim against a school board
- Disposition: reversed and remanded
- Funding effect: none; decided after C33, it applies Leandro's right in a discipline case
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=46063
- Accessed: 2026-12-23
- File: c-kh-dixon-2026.txt

**Fact:** The right, restated after the dismissal of Hoke. (PDF p. 15)

> The North Carolina Constitution vests in every schoolchild a right to the opportunity to access a sound basic education. Leandro v. State, 346 N.C. 336, 345, 347 (1997).

**Fact:** Holding. (PDF p. 21)

> Because Katherine’s complaint states a colorable constitutional claim that a government actor failed to guard and maintain her right to access a sound basic education as a result of its deliberate indifference to a severe instance of misconduct, and because she lacks another adequate state law remedy, the trial court erred by dismissing her Corum claim against the Board on a Rule 12(b)(6) motion.

**Fact:** Concurrence, not the holding: narrowness. (PDF p. 23)

> I write separately to emphasize the narrowness of today’s decision.

### C39. Randolph County Board of Education v. Stein (N.C. App. 2026)

- Title: No. COA25-130, filed 7 January 2026
- Type: opinion, N.C. Court of Appeals. Collins, J.; Carpenter and Flood, JJ., concur (3-0)
- Posture: appeal from summary judgment that money paid by Smithfield Foods under a 2000 agreement with the Attorney General belonged to public schools
- Disposition: reversed and remanded for judgment for the State defendants (further review not checked)
- Funding effect: those payments are not required to go to schools
- URL: https://appellate.nccourts.org/opinions/?c=2&pdf=44947
- Accessed: 2026-12-23
- File: c-randolph-stein-2026.txt

**Fact:** Holding. (PDF p. 16)

> Because the funds were not placed into the Civil Penalty and Forfeiture Fund authorized by Article IX, Section 7 and N.C. Gen. Stat. §§ 115C-457.1 to -475.3, the trial court erred by concluding that the EEG funds must be used exclusively for public schools.

## The newest ruling on court-ordered spending

### C40. Richmond County Board of Education v. Briner (N.C. 18 December 2026): Hoke III's reasoning disavowed

- Title: Richmond Cnty. Bd. of Educ. v. Briner, No. 146PA13-3 (N.C. 18 December 2026), slip opinion; no reporter citation seen
- Type: opinion, Supreme Court of North Carolina. Berger, J., for the Court; Earls, J., dissents, joined by Riggs, J.; Dietz, J., did not participate (4-2, inferred from those notes)
- Posture: discretionary review of C26, a school board's action to renew its unpaid $272,300 judgment for misdirected fee revenue
- Disposition: Court of Appeals reversed; remanded for dismissal
- Status: decided five days before the access date; the Court's filing list gives a mandate date of 7 January 2027 (C37), so rehearing and mandate were still open
- Funding effect: no North Carolina court may order payment from the state treasury without an appropriation; the school board cannot renew the judgment
- URL: https://appellate.nccourts.org/opinions/?c=1&pdf=46512
- Accessed: 2026-12-23
- File: c-richmond-briner-2026.txt

**Fact:** Holding. (PDF p. 8)

> Accordingly, the reasoning in Hoke III is expressly disavowed, and we unambiguously hold that the separation of powers clause of the North Carolina Constitution prohibits the judiciary from ordering disbursements from the state treasury absent an appropriation from the General Assembly.

**Fact:** Why the claim failed. (PDF p. 8)

> Because the relief plaintiff seeks is outside the scope of the judiciary’s authority, plaintiff’s complaint failed to state a claim upon which relief could be granted and was subject to dismissal under Rule 12(b)(6) of the North Carolina Rules of Civil Procedure.

**Fact:** On appropriated money. (PDF p. 8)

> While courts are certainly within their power to order disbursements from appropriated monies, only the legislature possesses the authority to appropriate money from the treasury.

**Fact:** How the majority describes the 2026 Hoke decision. (PDF p. 6)

> However, the lead opinion in Hoke IV “le[ft] the reasoning of Hoke III untouched.

**Fact:** Disposition. (PDF p. 8)

> the Court of Appeals erred in affirming that order. We therefore reverse the Court of Appeals and remand to the trial court for dismissal of plaintiff’s action.

**Fact:** Dissent (Earls, J.), not the holding: the statement is dicta. (PDF p. 25)

> Such irrelevant pronouncements about legal issues which are not presented or necessarily involved in determining the case are nonbinding dicta.

**Fact:** Dissent, not the holding: the question was not argued. (PDF p. 14)

> No party has ever argued that this case is about the scope of judicial power to execute a duly owed money judgment against the State.

## Summary table

The table is this researcher's synthesis of the entries above. "Void" and "disavowed" are the Court's words; other status notes rest only on what was read here. No general check for later overruling or amendment (citator) was run.

| Case | What it changed in funding | Later overruled, vacated or superseded? By what |
|---|---|---|
| Leandro v. State (N.C. App. 1996) (C1) | Would have limited the right to access, with no qualitative standard | Reversed in part by Leandro 1997 (C2) |
| Leandro v. State (N.C. 1997) (C2) | Right to the opportunity for a sound basic education; no right to equal funding; local supplements allowed | Stands. The 2026 opinion calls it law of the case and keeps its principles (C33) |
| Hoke Cnty. v. State (N.C. 2004) (C3) | Violation found for Hoke County at-risk students; pre-K remedy reversed | Not vacated by date. The 2026 opinion keeps it as law of the case but ends the action in which it was entered (C33) |
| Hoke Cnty. v. State (N.C. App. 2012) (C4) | Upheld an order against pre-K enrollment limits | Vacated as moot by the 2013 decision (C5) |
| Hoke Cnty. v. State (N.C. 2013) (C5) | Pre-K appeal moot after statutory change | Predates 24 July 2017, so outside the 2026 voidness ruling |
| Britt v. State Bd. (N.C. App. 1987) (C6) | No claim to identical funding among districts | No overruling seen; Leandro 1997 reached the equal-funding question itself (C2) |
| Beaufort County (N.C. 2009) (C7) | Standard for what a county must appropriate in a budget dispute | Current-expense court route replaced by statutory formula (C9); capital disputes still go to court |
| Union County (N.C. App. 2015) (C8) | Jury award on county appropriation; new trial | Same statutory change (C9) |
| Silver v. Halifax County (N.C. 2018) (C10) | Counties are not liable for the Leandro duty; the State is | Predates 2026 and is a separate case; not vacated. The Earls 2026 dissent relies on it (C33) |
| Delany; Sugar Creek I and II; Charter Day; Thomas Jefferson (C11 to C17) | Which local current expense money charter schools share | Partly superseded by statute: see the accounts that may be kept separate in G.S. 115C-426(c) and G.S. 115C-218.105 (C18, C19) |
| N.C. School Boards Ass'n v. Moore (N.C. 2005) (C20) | Which civil penalties go to public schools, through the Civil Penalty and Forfeiture Fund | Holding not seen overruled; the collection-cost cap it describes (10%) is 20% in the current statute (C22) |
| Hart v. State (N.C. 2015) (C23) | Opportunity Scholarships constitutional | No overruling seen; later amendments to the program are outside this file |
| Richmond Cnty. v. Cowell (N.C. App. 2015) (C24) | Diverted fee money belonged to schools | Payment order later reversed (C25); renewal of the judgment ended by Briner (C40) |
| Richmond Cnty. v. Cowell (N.C. App. 2017) (C25) | No court order to pay unappropriated money | Endorsed by Briner (C40) |
| Richmond Cnty. v. Folwell (N.C. App. 2025) (C26) | Allowed renewal of the judgment | Reversed by Briner (C40) |
| Hoke III (N.C. 2022) (C28) | Ordered a transfer of state funds for the remedial plan | Void for lack of jurisdiction (C33); reasoning "expressly disavowed" (C40) |
| Stay of writ (N.C. Nov. 2022) (C29) | Let the transfer proceed | Stay lifted and writ reinstated, March 2023 (C30) |
| Trial order of 17 April 2023 (C31) | Recalculated the shortfall, no transfer | Vacated, 2026 (C33) |
| Hoke Cnty. v. State (N.C. 2026) (C33) | Ended the Leandro action with prejudice; voided orders after 24 July 2017 | Rehearing denied (C34) |
| K.H. v. Dixon (N.C. 2026) (C38) | None; student may sue a school board over access to education | Recent |
| Randolph County v. Stein (N.C. App. 2026) (C39) | Smithfield agreement money need not go to schools | Further review not checked |
| Richmond Cnty. v. Briner (N.C. 2026) (C40) | Courts may not order money from the treasury without an appropriation | Mandate not due until 7 January 2027 |

## Current status of the Leandro litigation (as of 23 December 2026)

The action is over. The 2 April 2026 decision dismissed it with prejudice (C33), rehearing was denied on 15 May 2026 (C34), the remaining filings were dismissed as moot in June (C35), and the docket is marked closed (C36). No court order now in force in this case directs state money to schools. On 18 December 2026 the Court, in a different case, disavowed the 2022 reasoning and held that courts may not order disbursements without an appropriation (C40). Leandro 1997's statement of the right was not overruled, and the Court applied it in August 2026 (C38).

What the courts have not ordered: any statewide funding level, any change to the allotment system, equal funding among districts, or any county liability for the Leandro duty.

## Not found or not verified

- The trial court's consent orders, the WestEd report, the Comprehensive Remedial Plan, the June 2021, November 2021, April 2022 and April 2023 orders, and the Court of Appeals writ of prohibition were not opened. C27 and C31 give the Supreme Court's accounts.
- Whether the writ of prohibition was ever formally dissolved: the June 2026 orders read do not say.
- A new lawsuit or refiled claim after dismissal: none found on the dockets read for this case or in a web search on 23 December 2026. The search is not proof that none has been filed in a trial court.
- A reporter citation for Union County (2015): none seen on a fetched page.
- Further review of Richmond County v. Folwell is resolved by C40; further review of Randolph County v. Stein was not checked.
- static.case.law did not hold the volumes for 240 N.C. App., 371 N.C. or 382 N.C. (HTTP 404); those opinions were read from appellate.nccourts.org.
- The 2022 remand order of 21 March 2022 is an image-only PDF and was not transcribed.

## Conflicts between sources

- WestEd report date: the 2022 majority says 4 October 2019 (C27); the 2022 dissent and the 2026 lead opinion say December 2019.
- State Board motion for relief: the 2022 majority says 10 July 2017 (C27); the 2022 dissent and 2026 opinion also use other July 2017 dates. The 2026 cutoff is 24 July 2017.
- November 2021 transfer, Department of Public Instruction figure: $1,522,058,000 in the majority account and $1,522,053,000 in the dissent (C27, C28).
- Shortfall after the 2021 budget: $785,106,248 in the April 2022 order (C27); $678 million calculated in April 2023, as stated in the 2026 Earls dissent (C33).
- Civil penalty collection costs: 10% as described in Moore (C20); 20% in the current statute (C22).

## Leads from the brief

- State runs operating costs and counties fund buildings, with practice departing from that: confirmed in outline (C2, C6, C7, C9, C10), with local current-expense supplements expressly allowed.
- County funding disputes: confirmed; the court route for current expense has been replaced by formula (C7, C9).
- Leandro line and current status: confirmed; dismissed with prejudice in 2026 (C2, C3, C28, C33 to C36, C40).
- Constitution, article I, section 15 and article IX, section 2: confirmed as the basis of the right (C2, C38).
- Charter school share of local money: confirmed (C11 to C19).
- Fines and forfeitures to schools: confirmed (C20 to C22, C39).
- Opportunity Scholarships and public funds: confirmed as to Hart (C23).

# Part D. Additions by the main session

### D1 Harris v. Board of Commissioners of Washington County, 274 N.C. 343 (1968)

Type: court opinion (primary). Supreme Court of North Carolina, October 9, 1968, via Harvard Caselaw Access Project. Used for the court's account of the 1933 act, not as a key case. The act itself was not opened.

URL: https://static.case.law/nc/274/html/0343-01.html

Accessed: 2026-12-23

- File: d-nc-274-343.txt

**Fact:** 1933 act: a new policy of State-supported operation; the term extended from six to eight months.

> The General Assembly, by the enactment of Chapter 562, Public Laws of 1933, adopted an entirely new policy with reference to the operation and support of the schools. The 1933 Act provided for a uniform system of State-supported operation of public schools for the entire State. Board of Education v. Comrs. of Onslow, supra. It repealed or subordinated all statutes relating to the public schools in conflict with its provisions. Evans v. Mecklenburg County, supra. It was provided, inter alia, “(t)hat the six months school term required by Article IX of the Constitution is hereby extended to embrace a total of one hundred and sixty days of school in order that there shall be operated in every county and district in the State which shall request the same a uniform term of eight months.”

**Fact:** 1933 act, section 17: local supplements to operate schools of a higher standard, by election.

> Section 17 of the 1933 Act, which was re-enacted in 1935 and in 1939, contained the following provision: “That the county board of education in any county administrative unit and the board of trustees in any city administrative unit, with the approval of the tax levying authorities in said county or city administrative unit and the State School Commission, in order to operate the schools of a higher standard than those provided for by State support, but in no event to provide for a term of more than 180 days, may supplement any object or item of school expenditure: Provided, that before making any levy for supplementing State budget allotments an election shall be held in each administrative unit to determine whether there shall be levied a tax to provide said supplemental funds, and to determine the maximum rate which may be levied therefor.” The quoted provisions were in force when Bridges v. Charlotte, 221 N.C. 472, 20 S.E. 2d 825, which considered the factual situation stated below, was decided.

### D2 DPI Highlights 2026, tables printed as images

Type: agency document. DPI, Highlights of the North Carolina Public School Budget, March 2026, PDF pages 7 and 18 (printed 4 and 15). Transcribed by the main session from the page images; the quote check compares against that transcription.

URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment

Accessed: 2026-12-23

- File: d-dpi-highlights-2026-tables.txt

**Fact:** Source of expenditures, 2024-25: State 59.8, local 28.0, federal 12.2 percent.

> Source of Expenditures, Child Nutrition and Covid Funds included, FY 2024-25: Federal 12.2%; Local 28.0%; State 59.8%

**Fact:** Full-time personnel by fund source, 2025-26: teachers.

> Teachers 79,397 | 4,608 | 6,255 | 90,260

**Fact:** Full-time personnel by fund source, 2025-26: assistant principals and instructional support.

> Assistant Principals 2,361 | 15 | 790 | 3,166

> Instructional Support 12,589 | 1,538 | 4,068 | 18,195

**Fact:** Full-time personnel by fund source, 2025-26: all staff; 28,045 locally paid, 16.4 percent.

> Total 2026 131,926 | 11,492 | 28,045 | 171,463
> Percent of Total 76.9% | 6.7% | 16.4% | 100.0%

### D3 S257 Joint Conference Committee Report, p. B 14

Type: agency document (legislative committee report), June 30, 2026. Transcribed by the main session from the page image.

URL: https://dashboard.ncleg.gov/api/Services/BillDocument/2025/10154/5/S257-BD-NBC-18063

Accessed: 2026-12-23

- File: d-s257-report-b14.txt

Note: the 14,323,351,404 printed at p. B 19 under "State Public School Fund" is the sum of the ENACTED requirements of funds 101008, 101170 and 101180, before the 2026 changes and including federal aid. It is not the 2026-27 total. The revised amount for fund 101180 leaves out technical adjustments and pay reserves, which the report lists on separate lines. For a 2026-27 total use the whole department (A70): requirements 15,644,285,634; receipts 3,143,924,416; net appropriation 12,500,361,218.

**Fact:** Fund 101180, K-12 Classroom Instruction, enacted and revised.

> 101180 K-12 Classroom Instruction - SPSF Enacted 12,668,990,858 | 882,291,160 | 11,786,699,698; Revised 12,756,909,269 | 1,064,492,672 | 11,692,416,597

### D4 Hoke County Board of Education v. State (2026): the concurring vote

Type: court opinion (primary). Supreme Court of North Carolina, No. 425A21-3, April 2, 2026, 389 N.C. 198; Berger, J., concurring, slip op. p. 112; Dietz, J., dissenting, pp. 194-208.

URL: https://appellate.nccourts.org/opinions/?c=1&pdf=45764

Accessed: 2026-12-23

- File: c-hoke-2026.txt

Note: Newby, C.J., wrote the opinion. Berger, J., concurred only in the points quoted here and calls it "the lead opinion"; Richmond County v. Briner (C40) does the same. Three justices dissented (Earls, Dietz and Riggs, JJ.). The outcome therefore had four votes of seven: the order vacated, the action dismissed, and court action after July 2017 void. Dietz, J., would have kept the case and paused the remedial plan.

**Fact:** Berger, J., concurs only in the result and the voidness point.

> But before the ink is dry on this decision, countless lawsuits over
> education policy and funding will be filed across North Carolina because the lead
> opinion leaves the reasoning of Hoke III untouched. I therefore can only concur that
> the order below be vacated, this matter be dismissed, and any court action after July
> 2017 is void ab initio.

**Fact:** Dietz, J., dissenting: the lawsuit ends, the right does not.

> This is the end of Leandro as a lawsuit, but not Leandro as a promise
> to public school students.

**Fact:** Dietz, J., would have remanded and stayed the plan.

> I would remand this case to the trial court with
> instructions to stay the implementation of the comprehensive remedial plan, to
> pursue the procedural steps I outlined above, and to put this landmark case back on
> a path to a prompt, fair, and comprehensive judgment.

**Fact:** Lead opinion: the governor and legislative leaders formed a commission on public education.

> On that point, we note that just recently, the Governor, President Pro Tempore
> of the Senate, and Speaker of the House formed a bipartisan Blue Ribbon Commission
> on Public Education.

### D5 S.L. 2026-41, section 8.22: "the current allotment-based funding model"

Type: public act. S.L. 2026-41, approved July 7, 2026.

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: d-sl2026-41-s8.22.txt

**Fact:** The act contrasts the current model with a weighted student formula; report due July 15, 2027.

> No later than July 15, 2027, the Work Group shall report to the Joint Legislative Education Oversight Committee on a three‑year strategy to transition from the current allotment‑based funding model to a weighted student funding formula model, including policy, funding, messaging, and technical assistance needed for leaders of local school administrative units and schools within those units.

**Fact:** What the work group must examine: teacher pay.

> b. Transition teacher pay from a position allotment to a dollar allotment based on average daily membership in order to maintain student‑based funding with greater average teacher pay transparency and flexibility.

### D6 Program Evaluation Division Report No. 2016-11: allotments compared with a weighted student formula

Type: agency document (legislative evaluation), November 2016. Printed pages 55-58 (PDF pages 59-62).

URL: https://sites.ncleg.gov/ped/wp-content/uploads/sites/11/2022/07/K12_Report.pdf

Accessed: 2026-12-23

- File: a-ped-2016-11-k12.txt

**Fact:** North Carolina uses a resource allocation model, not a weighted student formula. PDF p. 61.

> North Carolina currently uses a resource allocation model instead of a
> weighted student formula. Resource allocation models primarily differ
> from weighted student formulas based on the structure of the system and
> the locus of control. Resource allocation models identify and then fund the
> components necessary for providing public education at the state level.

**Fact:** Position allotments were 59 percent of state resources in 2014-15. PDF p. 61.

> Position allotments accounted for 59% of
> total state resources allotted in Fiscal Year 2014–15.

**Fact:** How a weighted student formula works. PDF p. 59.

> All weighted student formulas contain a base amount per student, which is
> assigned a weight of 1.0. Students are then counted and weights are used
> to provide additional funding based on counts of students with certain
> characteristics.

**Fact:** How a weighted student formula works: the calculation. PDF p. 59.

> The total weighted student count would then be multiplied by the
> base amount per student.

**Fact:** At-risk and disadvantaged allotments are not tied to headcounts. PDF p. 62.

> these funds are
> not tied to actual students that meet a set of criteria defining them as at-
> risk or disadvantaged.

**Fact:** These allotments are not weighted relative to a base amount. PDF p. 62.

> these allotments are
> not weighted relative to a base amount of funding provided per student.

### D7 DPI Highlights 2026: position lines and teacher comparison

Type: agency document. DPI, March 2026, PDF pages 11 and 16 (printed 8 and 13).

URL: https://www.dpi.nc.gov/documents/fbs/budget/highlights-2026-finalpdf/download?attachment

Accessed: 2026-12-23

- File: a-dpi-highlights-2026.txt

**Fact:** 2025-26 positions and salaries, matching benefits budgeted on a separate line.

> Classroom Teachers 69,165.90 $3,698,288,203
> Program Enhancement Teachers 3,603.00 $193,020,249
> Teacher Assistants $508,144,522
> Instructional Support (includes Military Counselors) 3,607.50 $213,507,386
> School Health Professionals 3,637.00 $222,611,735

**Fact:** Teacher experience changes State cost: Wake and Hyde.

> Ex: Teacher in Wake with 5 years experience, versus Hyde with 20 years
> experience.
> – Cost per ADM for Hyde is greater.
> – Both schools have a teacher.

### D8 DPI, Summary of S.L. 2026-41 (July 27, 2026)

Type: agency document. DPI Financial and Business Services.

URL: https://www.dpi.nc.gov/documents/fbs/budget/sl20264107242026summarypdf/download

Accessed: 2026-12-23

- File: dpi-sl2026-41-summary.txt

**Fact:** Teacher supplement funds: all units but those in Wake and Mecklenburg counties.

> All
> PSUs are eligible with the exception of those in Wake and Mecklenburg counties.

**Fact:** At-risk allotment reduced by $7 million from 2027-28 for grants.

> Effective 2027-28, reduces At Risk Allotment (PRC0069) by $7m to fund the ELISS grants
> (PRC0052).

### D9 S.L. 2026-41, section 7.5(a): remaining limits on low-wealth changes

Type: public act. New G.S. 115C-472.22(d1)(1)-(3); applies from 2027-28 (A40).

URL: https://www.ncleg.gov/EnactedLegislation/SessionLaws/HTML/2025-2026/SL2026-41.html

Accessed: 2026-12-23

- File: a-sl2026-41-excerpts.txt

**Fact:** Newly eligible county.

> (1) If a county that is determined to be eligible was ineligible during the prior school year, the county shall receive the full amount calculated by the Department pursuant to subsection (d) of this section.

**Fact:** Second year of ineligibility; 30 percent limit up or down for others.

> b. If a county remains ineligible for two or more consecutive school years, the county shall not receive funds pursuant to this section beginning with the second school year that the county is ineligible.
> (3) For all other counties that receive funds pursuant to this section, the Department shall not reduce or increase allocations by greater than thirty percent (30%) when compared to the prior school year.

### D10 DPI Dollars Per ADM, 2026-27: district rows

Type: agency document. DPI web spreadsheet. The main session sorted all 115 rows: lowest Mooresville City, highest Tyrrell County.

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialdollars-per-admwebxlsx/download?attachment

Accessed: 2026-12-23

- File: a-dpi-dollars-per-adm-fy27.txt

**Fact:** Hoke County.

> 470 | Hoke County | 8576.75 | 5551.37

**Fact:** Hyde County.

> 480 | Hyde County | 16469.740000000002 | 3614.59

**Fact:** Mooresville City.

> 491 | Mooresville City | 6880.26 | 5804.65

**Fact:** Mecklenburg County.

> 600 | Mecklenburg County | 7022.37 | 5960.9

**Fact:** Tyrrell County.

> 890 | Tyrrell County | 17087.690000000002 | 3998.17

**Fact:** Wake County.

> 920 | Wake County | 7105.79 | 5960.9

### D11 DPI Allotment Policy Manual 2026-27: separate allotments for children with disabilities

Type: agency document. DPI, 2026-27 manual, PRC 0032.

URL: https://www.dpi.nc.gov/documents/fbs/allotments/allotment-policy-manual-fy-202710-2026pdf/download

Accessed: 2026-12-23

- File: dpi-allotment-manual-2026-27.txt

**Fact:** Four smaller allotments are kept separate.

> Funds for Community Residential Centers are allotted in PRC 0092,
> Group Homes, Foster Homes, or similar facilities are allotted in PRC
> 0090, Special State Reserve approvals are allotted in PRC 0089, and
> funds for Developmental Day Centers are allotted in PRC 0063.

### D12 DPI FY 2026-27 formulas: limited English proficiency amount

Type: agency document. DPI web spreadsheet.

URL: https://www.dpi.nc.gov/documents/fbs/resources/fy27-initialstateformulaswebxlsx/download?attachment

Accessed: 2026-12-23

- File: dpi-fy27-initial-state-formulas.txt

**Fact:** Amount per student and three-year average.

> Limited English Proficiency (PRC 0054) | $1,003.84 per funded child count. Formula change in SB257 establishes the full allotment will be based on a three-year average of eligible students.

### D13 Richmond County Board of Education v. Briner (2026): the judgment amount

Type: opinion, Supreme Court of North Carolina, 18 December 2026.

URL: https://appellate.nccourts.org/opinions/?c=1&pdf=46512

Accessed: 2026-12-23

- File: c-richmond-briner-2026.txt

**Fact:** The amount the board won.

> that $272,300.00 in improper equipment fees had been collected in Richmond County

### D14 Hoke County (2022): how the remedial phase became statewide

Type: opinion, Supreme Court of North Carolina.

URL: https://appellate.nccourts.org/opinions/?c=1&pdf=41895

Accessed: 2026-12-23

- File: c-hoke-2022.txt

**Fact:** Hearings after 2004. PDF p. 26.

> ¶ 42 Following Leandro II, the trial court diligently undertook its responsibilities
> on remand and initiated the remedial phase of the Leandro litigation. For over a
> decade, through more than a dozen hearings, the trial court took evidence and heard
> arguments from the parties regarding the State’s various efforts to achieve

**Fact:** Evidence statewide. PDF p. 27.

> constitutional compliance. In alignment with its 2002 Judgment and Leandro II, the
> trial court took evidence and rendered factual finding and legal conclusions regarding
> the constitutional adequacy of educational opportunities not just in Hoke County, but
> statewide. For instance, at different points during this period, the trial court reviewed

**Fact:** March 2018 denial of the State Board motion. PDF p. 33.

> jurisdiction. First, the court stated its factual findings, including expressly finding
> that “[t]he court record is replete with evidence that the Leandro right continues to

**Fact:** Consultant proposed by the State and plaintiffs. PDF p. 35.

> Consultant. In January 2018, the State and plaintiffs filed a joint motion in which
> they proposed to nominate, for the court’s consideration and appointment, an
> independent, non-party consultant to assess the current state of Leandro compliance
> in North Carolina and to make subsequent comprehensive recommendations for
> specific actions necessary to achieve sustained constitutional compliance. In its
> subsequent Order, the court agreed to the parties’ request and stated that the

### D15 Hoke County (2026): the July 24, 2017 motion

Type: opinion, Supreme Court of North Carolina.

URL: https://appellate.nccourts.org/opinions/?c=1&pdf=45764

Accessed: 2026-12-23

- File: c-hoke-2026.txt

**Fact:** The motion. PDF p. 6.

> On 24 July 2017, the then-Attorney General of North Carolina filed a motion

**Fact:** Its argument. PDF p. 7.

> motion and supporting documents, the Attorney General highlighted that the original
> claims, which were stated in the pleadings and refined by this Court’s decisions, were
> no longer the focus of this case. The subject of the original complaints—the education
> system of the 1990s and early 2000s—no longer existed. The litigation had instead
> become a statewide challenge to a “future school system,” exceeding the jurisdiction
> of the original pleadings. Therefore, the Attorney General argued that the trial court
> did not have jurisdiction to address this question.

**Fact:** The opinion agrees. PDF p. 7.

> We agree. By 24 July 2017, the remaining participants in the litigation and the
> trial court officially transformed this case into one addressing matters never pled.

### D16 Briner (2026): why the 2022 reasoning was addressed

Type: opinion, Supreme Court of North Carolina.

URL: https://appellate.nccourts.org/opinions/?c=1&pdf=46512

Accessed: 2026-12-23

- File: c-richmond-briner-2026.txt

**Fact:** April 2026 ruling was on jurisdiction. PDF p. 6.

> This Court recently revisited the Hoke County matter and concluded that “any
> order or opinion issued after 24 July 2017, including . . . Hoke County III, was entered
> without subject matter jurisdiction and is void ab initio.” Hoke Cnty. Bd. of Educ. v.

### D17 Program Evaluation Division Report 2017-05, exhibit 19: the third-year increase

Type: agency document (legislative evaluation), 2017. The proposal later adopted for current expense in S.L. 2018-83; the statute itself has no example.

URL: https://sites.ncleg.gov/ped/wp-content/uploads/sites/11/2022/07/Dispute_Resolution_Recommendations.pdf

Accessed: 2026-12-23

- File: b-ped-2017-05-recs.txt

**Fact:** Three percent is added to the index change. PDF p. 2.

> adds an additional 3% growth rate to the mechanism used during the
> previous two years.

**Fact:** Worked example. PDF p. 3.

> 1.52% + 3.0%

### D18 WestEd, Sound Basic Education for All (2019)

Type: report by the trial court's consultant; secondary.

URL: https://wested2024.s3.us-west-1.amazonaws.com/wp-content/uploads/2024/07/11170223/Sound-Basic-Education-for-All-An-Action-Plan-for-North-Carolina.pdf

Accessed: 2026-12-23

- File: d-wested-2019.txt

**Fact:** Keep allotments; lift transfer restrictions. PDF p. 64.

> Keep the allotment system due to widespread popularity, particularly the teacher allotments, but lift the
> »
> transfer restrictions to allow more flexibility for school districts.

**Fact:** Add weights to position allotments. PDF p. 64.

> Add weights to the position allotments to account for higher-need student groups.

**Fact:** Phase in a student-weighted formula apart from position allotments. PDF p. 65.

> Phase in a student-weighted funding formula, collapsing all remaining allotments aside from the position
> »
> allotments.

**Fact:** Added State funding, total, in billions. PDF p. 62.

> Exhibit 33. Additional funding beyond current state spending: Ongoing A and
> Short‑term C implemented over eight-year period

**Fact:** The sum of the two scenarios. PDF p. 62.

> Ongoing A + Short-term C $6.86 $4,710 $0.86 $589

### D19 DPI allotment data site: Alamance-Burlington (LEA 010), 2026-27

Type: agency data. The owner opened the site, which blocks automated requests, and pasted these rows on 2026-12-23. Column marks added.

URL: http://apps.schools.nc.gov/publicschoolsallotmentdata

Accessed: 2026-12-23

- File: d-dpi-allotments-lea010-fy27.txt
- Check (computed): the rows add to $156,802,089. Divided by 22,083 students that is $7,100.58; adding the $128.70 unallotted amount gives $7,229.28, DPI's published figure for this district (A72 file).
- The district figures in the dollars-per-ADM file therefore include the $128.70. Compare them with the revised State average, $7,559.24, not $7,430.54.
- Position amounts include benefits ($81,582,296 for 989.50 teachers is $82,448 each), so they are not comparable with the 2025-26 salary-only lines (A73). Children with disabilities, limited English proficiency, driver training and school technology are not in this list.

**Fact:** Every State allotment listed for the district.

> ALLOTTED ADM: 22,083
> STATE: STATE PUBLIC SCHOOL FUND
> Fiscal Year | LEA | PRC | DESCRIPTION | Position | Month | Amount
> 2026-27 | 010 | 001 | Classroom Teachers | 989.50 | | 81,582,296.00
> 2026-27 | 010 | 133 | Instructional Materials | | | 820,383.00
> 2026-27 | 010 | 003 | Non-Instructional Support Personnel | | | 7,836,634.00
> 2026-27 | 010 | 004 | K-5 Program Enhancement Teachers | 50.00 | | 4,196,550.00
> 2026-27 | 010 | 005 | School Building Administration | | 680.00 | 7,314,740.00
> 2026-27 | 010 | 006 | School Health Personnel-Position | 51.00 | | 4,704,546.00
> 2026-27 | 010 | 007 | Instructional Support Personnel - Certified | 52.00 | | 4,767,048.00
> 2026-27 | 010 | 013 | Career Technical Education - Months of Employment | | 1,065.00 | 9,085,515.00
> 2026-27 | 010 | 014 | Career Technical Education - Program Support | | | 362,694.00
> 2026-27 | 010 | 024 | Disadvantage Students Supplemental Funding | | | 1,591,153.00
> 2026-27 | 010 | 027 | Teacher Assistants | | | 7,334,239.00
> 2026-27 | 010 | 031 | Low Wealth Counties Supplemental Funding | | | 7,683,697.00
> 2026-27 | 010 | 034 | Academically or Intellectually Gifted | | | 1,405,057.00
> 2026-27 | 010 | 056 | Transportation of Pupils | | | 6,272,908.00
> 2026-27 | 010 | 061 | Classroom Materials/Instructional Supplies/Equipment | | | 697,233.00
> 2026-27 | 010 | 069 | At-Risk Student Services/Alternative Schools | | | 6,337,717.00
> 2026-27 | 010 | 071 | Supplemental Funds for Teacher Compensation | | | 3,413,202.00
> 2026-27 | 010 | 002 | Central Office Administration | | | 1,396,477.00
> GRAND TOTAL: | | | | 1,142.50 | 1,745.00 | 156,802,089.00
