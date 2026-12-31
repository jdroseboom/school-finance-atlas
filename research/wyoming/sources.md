# Wyoming source packet

Built December 31, 2026. Four parts: A formula; B revenue, history and other topics; C constitution and courts; D district data and NCES revenue (main session). Read in parts with `node scripts/sources/packet.mjs`.

## Retrieval notes

- Downloads went through `dl/get.py`, which reads robots.txt, waits between requests and stops after a refusal.
- The court sites refuse scripts. The six Supreme Court school finance opinions were read from the Legislature's copies on wyoleg.gov.
- The education and revenue departments keep data files on Google Drive, which bars scripts. Nothing was downloaded from it. The 2025 payment model and the 2026 revenue report (D6 to D8) were read in the owner's Chrome, as was the scholarship ruling (C19).
- The enrolled acts' text may run struck and new words together. Quote the statutes, not the act, for codified law.

## Cautions

- **Two models:** figures through 2025-26 come from the old model. LSO's March 2025 flow chart (A23) and the February 2026 district estimates describe the old model or the committee's bill, not the enacted law.
- **Spending discretion:** the 2026 opinion and the department's slides describe full local choice. W.S. 21-13-309.1(d) now limits money for instructional positions (A12).
- **Teacher salary:** $75,863 is the statute's figure; $68,277 is the department's baseline after the lowest regional index; $76,579 is in LSO's memo with no stated basis.
- **Total guarantee, 2026-27:** LSO estimates $1,329,139,963 before reimbursements (A19); the department shows $1,434,212,930 without saying what it includes (A21).
- **First inflation adjustment:** W.S. 21-13-309(o) reads as barring one until after 2027-28; the October 2026 minutes discuss one for 2027-28 (A11, A26, B49).
- **Recapture dates:** W.S. 21-13-102(b) still says August 15 and March 1; subsection (e), amended in 2026, says September 1 and May 31 (B1).
- **Recapture cap:** three-fourths until the 2006 amendment (B6 to B9). Campbell I and II describe the old rule.
- **Who pays recapture:** nine districts in fiscal year 2025 (D6), under the old model. D2 shows cash payments to seven of them that year, unexplained. No list for 2026-27.
- **Statewide row in D6:** it omits Fremont #21. Use the Atlas sums.
- **Scholarship ruling (C19):** it lifted an injunction. It did not decide whether the program is constitutional.
- **2026 ruling:** follow the majority (C8), not the dissent (C9), on strict scrutiny. The court did not decide whether Senate File 81 is constitutional.
- **Homeowner exemption:** the 2024 act was vetoed (B14); the 2025 act is the law (B15). Its fiscal note (B17) describes the bill as introduced.
- **4 percent property tax cap:** struck down by a district court on December 29, 2026, according to WyoFile only (B13); an appeal is expected.
- **Scholarship program:** enrollment and the Governor's recommendation rest on news reports (B39, C15).
- **LSO district estimates (D1):** the total per student includes special education and retirement, so it is not the guarantee.
- **State payment reports:** D3 covers part of a year.

## Part A. Formula

Built December 31, 2026. School year 2026-27 is state fiscal year (FY) 2027. "Old model" means the model used through school year 2025-26. "LSO" is the Legislative Service Office; "WDE" is the Wyoming Department of Education. Notes marked "Atlas" are the researcher's reading or arithmetic, not source text.

## A: Findings to read first

- **The 2026-27 numbers are in statute (A3 to A11).** W.S. 21-13-309.1 states every ratio, per-student amount and base salary. A district rebuild still lacks each district's regional cost index, 2024-25 utility spending, building square footage and acreage, health plan participants and the prior-year reimbursements (see Not found).
- **Order of salary math (A8, A9):** statute salary x external cost adjustment x lowest hedonic index = baseline; baseline x district rebased index (minimum 100) = district salary; then 8.41 percent payroll costs. Health insurance and retirement are separate.
- **"Spend as they choose" now has one limit (A12):** money for the positions in (c)(ii) through (x) may be spent only on instructional purposes. The 2026 WY 99 opinion (A25) and WDE slides (A21) still describe general discretion.
- **Retirement left the block grant in FY 2027 (A15, A20).**
- **Inflation adjustment timing needs a ruling (see Conflicts 1).**

### Atlas summary: old model and 2026-27 (old figures quoted in A22 to A24; new in A3 to A9)

| Item | Through 2025-26 | From 2026-27 |
|---|---|---|
| Student count | greater of prior year or 3-year average | greater of prior year or 2-year average |
| Core class size | 16 (K-5), 21 (6-12) | 16 (K-3), 22 (4-8), 25 (9-12) |
| Career and technical weight / divisor | 29 percent / 21 | 34 percent / 25 |
| Minimum teachers (elementary, middle, high) | 6, 8, 10 (ADM above 49) | 6, 7, 9 (ADM above 50); 17 per K-12 district |
| Small schools | 1 teacher per 7 ADM (49 or fewer), separate prototype | pro rata share of 6, 7 or 9 (50 or fewer) |
| Instructional facilitators | 0.45 per 288 / 315 | 1.5 per 330 / 315, district minimum 1.0 |
| Instructional materials per ADM | $291.89 | $300.00 |
| Gifted and talented per ADM | $61.26 | $25.00 |
| Central office nonpersonnel per ADM | $556.27 | $606.00 |
| Substitute daily salary | $118.26 | $185.00 |
| Retirement | 12.69 percent in model, 2.25 percent reimbursed | 15.191 percent, all outside model |

## A: Part A sources

### A1. W.S. 21-9-101: the educational program (the "basket")

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-9-101(b), (c), (d), (f)
- File: m-title21.txt
- Note: The statute does not use the phrase "basket of goods and services"; A21 and A24 do.

**Fact:** Uniform program; content areas set by the state board

> (a) The board of trustees of each school district within the state shall cause the schools under its jurisdiction to provide an educational program in accordance with uniform standards defined under this section and rules and regulations promulgated by the state board of education pursuant to W.S. 21-2-304(a). (b) Each school district within the state shall provide educational programs sufficient to meet uniform student content and performance standards at the level established by the state board of education in the following areas of knowledge and skills: (i) Common core of knowledge: (A) Reading/language arts; (B) Social studies;

**Fact:** Rest of the common core of knowledge and the common core of skills

> (C) Mathematics; (D) Science; (E) Fine arts and performing arts; (F) Physical education; (G) Health and safety; (H) Humanities; (J) Career and technical education; (K) World cultures and languages; (M) Repealed by Laws 2018, ch. 123, § 2. (N) Government and civics including state and federal constitutions pursuant to W.S. 21-9-102; (O) Computer science. (ii) For grades one (1) through eight (8), reading, writing and mathematics shall be emphasized under the common core of knowledge specified under paragraph (b)(i) of this section; (iii) Common core of skills: (A) Problem solving; (B) Interpersonal communications; (C) Computational thinking and computer applications; (D) Critical thinking; (E) Creativity; (F) Life skills, including personal financial management skills.

**Fact:** Special needs programs: disabilities

> (c) In addition to subsection (b) of this section, each school district within this state shall provide programs designed for the special needs of those student populations specified within this subsection. Programs under this subsection shall be provided and shall identify special student populations in accordance with rules and regulations of the state board of education.

**Fact:** Class size goal in kindergarten through grade 3

> (d) In addition to subsections (b) and (c) of this section, each school district within this state shall endeavor to maintain when practicable, in kindergarten through grade three (3) within the district, an average class size of no more than sixteen (16) students per teacher, excluding children with disabilities who spend more than fifty percent (50%) of their time outside of regular classroom instruction.

**Fact:** Funding is meant to encourage smaller classes

> (f) It is the intent of the legislature that the funding mechanism established by law for schools encourage school districts to achieve the goal of reduced class sizes.

### A2. W.S. 21-13-101: definitions

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-101(a)(i), (v), (xiv), (xvi)
- File: m-title21.txt

**Fact:** Average daily membership (ADM)

> (i) "Average daily membership" or "ADM" means the aggregate number of pupils present plus the aggregate number of pupils absent, divided by the actual number of days the school is in session for the year. Pupils who attend at least eighty percent (80%) of a full time equivalency basis shall be considered full time. For pupils enrolled in school on less than eighty percent (80%) of a full time equivalency basis, the school district shall calculate the pupil's contribution to the ADM on a prorated basis with the hours or class periods of enrollment being the numerator and the hours or class periods of full time equivalency being the denominator. Pupils who have withdrawn from school or who have been absent for more than ten (10) consecutive calendar days shall not be counted as members;

**Fact:** Foundation program

> (v) "Foundation program" means the level of funding which is to be made available to each district under this title so that each district is able to comply with the state uniform educational program standards imposed under W.S. 21-9-101 and 21-9-102 and the uniform state student content and performance standards prescribed by the state board of education under W.S. 21-2-304(a)(iii);

**Fact:** The block grant model: defined by the 2025 study as modified, includes spreadsheets enacted into law

> (xiv) "Education resource block grant model" means the block grant model for Wyoming school finance contained within the enumeration of model components summarizing and executing the 2025 cost of education study as modified by the legislature and as contained in W.S. 21-13-309.1. "Education resource block grant model" or "model" includes model spreadsheets updated with technical corrections, all of which are enacted into law, on file with the secretary of state and are maintained and made available for public inspection by the state superintendent under W.S. 21-2-202(e), and as may be subsequently modified by the legislature prior to future model recalibration required under W.S. 21-13-309(t);

**Fact:** Prototype school sizes

> (A) Elementary school - kindergarten through grade five (5) modeled at cost and resource levels for: (I) Repealed by Laws 2026, ch. 82, § 3. (II) One hundred ten (110) ADM; (III) Two hundred twenty (220) ADM; and (IV) Three hundred thirty (330) ADM. (B) Middle school - grades six (6) through eight (8) modeled at cost and resource levels for: (I) Repealed by Laws 2026, ch. 82, § 3. (II) One hundred five (105) ADM; (III) Two hundred ten (210) ADM; and (IV) Three hundred fifteen (315) ADM. (C) High school - grades nine (9) through twelve (12) modeled at cost and resource levels for: (I) Repealed by Laws 2026, ch. 82, § 3. (II) One hundred five (105) ADM; (III) Two hundred ten (210) ADM; (IV) Three hundred fifteen (315) ADM; and (V) Six hundred thirty (630) ADM.

### A3. W.S. 21-13-309(m), (o), (p): counting students and building the guarantee

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309(m)(iv), (m)(v)(A), (D), (E), (p); 21-3-314(a); 21-4-501(b)
- File: m-title21.txt

**Fact:** ADM used: greater of prior year or two-year average, school by school

> (A) If the district's average ADM for the two (2) immediately preceding school years is greater than the district's ADM from the previous school year, each reported school shall be computed based upon the average of the school's ADM counts completed at the end of the two (2) immediately preceding school years, otherwise each reported school within the district shall be computed based on the school's ADM for the previous school year;

**Fact:** Grade configuration uses the preceding year

> (B) For each school year, the configuration of grades for each school shall be based upon the ADM reported for each grade in which students were enrolled for the immediately preceding school year;

**Fact:** At-risk students, counted once

> (A) At-risk students, for purposes of model computations, shall include students within a school who are eligible for participation in the free and reduced price lunch program under the national school lunch program established by 42 U.S.C. 1751 et seq., who are identified as limited English proficiency in accordance with rules and regulations of the department of education or who are mobile students as defined by department rule and regulation and enrolled in grades six (6) through twelve (12) for the applicable school year. A student shall be counted only once for purposes of computing school at-risk student populations even though that student may simultaneously be eligible to participate in the free and reduced price lunch program, in programs serving students with limited English proficiency or is defined as a mobile student;

**Fact:** Career and technical student count

> (I) The number of students enrolled in grades nine (9) through twelve (12) participating in career and technical education programs on a full-time equivalency (FTE) basis, as computed in accordance with guidelines established by the department of education;

**Fact:** Career and technical programs need a sequence of three courses

> (II) Career and technical education programs offered in grades nine (9) through twelve (12) consisting of a sequence of three (3) or more career and technical courses in an occupational area or career cluster that provides students with the technical knowledge, skills or proficiencies necessary to obtain employment in current or emerging occupations or to pursue advanced skill training.

**Fact:** Charter students are counted in the district where the school sits

> (a) Each student attending a charter school shall be counted among the average daily membership of the school district in which the school is located and the school shall be included in the district's configuration of schools reported to the state superintendent under W.S. 21-13-309(m)(iv). Average daily membership of the charter school shall be calculated as follows:

**Fact:** Charter school second and third years: prior year adjusted by October 1 count

> (iv) Notwithstanding W.S. 21-13-309(m)(iv)(A), in the second and third year of charter school operation, the average daily membership of a charter school shall be based upon the prior school year average daily membership adjusted by the enrollment count taken on October 1 of the applicable school year;

**Fact:** Guarantee is school amounts plus district amounts

> (p) Except as otherwise provided by law and following the computation and application of any adjustment under subsection (o) of this section, the amount computed for each school within each district shall be combined with the amount computed and provided on a district level for that district, as prescribed by the education resource block grant model, to determine the foundation program amount for each district.

### A4. W.S. 21-13-309.1(b), (c)(i)-(x): grade bands and instructional positions

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309.1(b)(iii)-(v), (c)(i)-(x)
- File: m-title21.txt
- Note: Atlas: schools of 50 ADM or less get the (c)(v)(B) minimums in place of the core teacher ratios, which apply only above 50.

**Fact:** Grade bands

> (v) "Grade band" means a school grade configuration that falls within one (1) of the following configurations: (A) An elementary school grade band that includes grades kindergarten through grade six (6) or any combination of those grades; (B) A middle school grade band that includes grades five (5) through eight (8) or grade six (6) through grades nine (9) or any combination of grades within those ranges; (C) A high school grade band that includes grades eight (8) through grade twelve (12) or any combination of those grades.

**Fact:** Full-day kindergarten; core teacher ratios 16, 22, 25 for schools above 50 ADM

> (i) Full day kindergarten. Funded for all elementary school grade bands; (ii) Core teachers. For any school with greater than fifty (50) ADM, one (1.0) FTE for every sixteen (16) ADM for grades kindergarten through three (3), one (1.0) FTE for every twenty-two (22) ADM for grades four (4) through eight (8) and one (1.0) FTE for every twenty-five (25) ADM for grades nine (9) through twelve (12);

**Fact:** Elective and specialist teachers: 20 percent, 33 1/3 percent, 33 1/3 percent

> (iii) Elective/specialist teachers: (A) Elementary school grade bands. FTE equal to twenty percent (20%) of the core teachers calculated pursuant to paragraph (ii) of this subsection; (B) Middle school grade bands. FTE equal to thirty-three and one-third percent (33 1/3%) of the core teachers calculated pursuant to paragraph (ii) of this subsection; (C) High school grade bands. FTE equal to thirty-three and one-third percent (33 1/3%) of the core teachers calculated pursuant to paragraph (ii) of this subsection.

**Fact:** Extra career and technical teachers: 34 percent of students divided by 25

> (iv) For any school with greater than fifty (50) ADM, additional career and technical education teachers. FTE equal to thirty-four percent (34%) of each school's career and technical education students as determined pursuant to W.S. 21-13- 309(m)(v)(D)(I), divided by twenty-five (25);

**Fact:** Minimum teachers above 50 ADM: 6, 7, 9 by grade band

> (v) Minimum teachers. Resourced at the highest prototypical school model: (A) For any school with greater than fifty (50) ADM, if the combined total FTE calculated pursuant to paragraphs (ii), (iii) and (iv) of this subsection is less than the applicable minimum specified in subdivisions (I) through (III) of this subparagraph, the grade band shall be provided the applicable minimum teacher FTEs as follows: (I) For an elementary school grade band with greater than fifty (50) ADM, six (6) FTE and for an elementary school grade band with fifty (50) ADM or less, six (6) FTE reduced on a pro rata basis, calculated by multiplying six (6) teacher FTEs by a fraction, the numerator of which is the elementary school grade band ADM and the denominator of which is fifty (50); (II) For a middle school grade band with greater than fifty (50) ADM, seven (7) FTE and for a middle school grade band with fifty (50) ADM or less, seven (7) FTE reduced on a pro rata basis, calculated by multiplying seven (7) teacher FTEs by a fraction, the numerator of which is the middle school grade band ADM and the denominator of which is fifty (50); (III) For a high school grade band with greater than fifty (50) ADM, nine (9) FTE and for a high school grade band with fifty (50) ADM or less, nine (9) FTE reduced on a pro rata basis, calculated by multiplying nine (9) teacher FTEs by a fraction, the numerator of which is the high school grade band ADM and the denominator of which is fifty (50).

**Fact:** Minimum teachers above 50 ADM: middle and high school

> (II) For a middle school grade band with greater than fifty (50) ADM, seven (7) FTE and for a middle school grade band with fifty (50) ADM or less, seven (7) FTE reduced on a pro rata basis, calculated by multiplying seven (7) teacher FTEs by a fraction, the numerator of which is the middle school grade band ADM and the denominator of which is fifty (50); (III) For a high school grade band with greater than fifty (50) ADM, nine (9) FTE and for a high school grade band with fifty (50) ADM or less, nine (9) FTE reduced on a pro rata basis, calculated by multiplying nine (9) teacher FTEs by a fraction, the numerator of which is the high school grade band ADM and the denominator of which is fifty (50).

**Fact:** Schools of 50 ADM or less: pro rata, never below 1.0

> (B) For any school with fifty (50) ADM or less, the minimum teacher FTEs shall be provided as follows: (I) For an elementary school, six (6) FTE reduced on a pro rata basis, calculated by multiplying six (6) teacher FTEs by a fraction, the numerator of which is the school's ADM and the denominator of which is fifty (50); (II) For a middle school, seven (7) FTE reduced on a pro rata basis, calculated by multiplying seven (7) teacher FTEs by a fraction, the numerator of which is the school's ADM and the denominator of which is fifty (50); (III) For a high school, nine (9) FTE reduced on a pro rata basis, calculated by multiplying nine (9) teacher FTEs by a fraction, the numerator of which is the school's ADM and the denominator of which is fifty (50); (IV) Notwithstanding subdivisions (I) through (III) of this subparagraph, each school shall receive a minimum of one (1.0) FTE.

**Fact:** District floor of 17 teachers for a kindergarten through grade 12 district

> (C) For any school district that includes grades kindergarten through grade twelve (12), if the combined total FTE calculated pursuant to paragraphs (ii), (iii) and (iv) of this subsection and subparagraphs (A) and (B) of this paragraph is less than seventeen (17) for the school district, additional FTEs shall be provided to ensure the total teacher FTE for the school district is equal to seventeen (17).

**Fact:** Summer school, extended day and English learner teachers

> (vi) Summer school teachers. One (1.0) FTE for every one hundred twenty (120) at-risk students identified pursuant to W.S. 21-13-309(m)(v)(A);

**Fact:** Extended day and English learner ratios

> (vii) Extended day school teachers. One (1.0) FTE for every one hundred twenty (120) at-risk students identified pursuant to W.S. 21-13-309(m)(v)(A);

**Fact:** English language learner teachers: 1 per 100

> (viii) English language learner teachers. One (1.0) FTE for every one hundred (100) students identified as limited English proficient in accordance with rules enacted by the department of education pursuant to W.S. 21-13-309(m)(v)(A);

**Fact:** Instructional facilitators: 1.5 per prototype, district minimum 1.0

> (ix) Instructional facilitators. Resourced at the highest prototypical school model using total school ADM: (A) Elementary schools. One and one-half (1.5) FTE for every three hundred thirty (330) ADM; (B) Middle schools. One and one-half (1.5) FTE for every three hundred fifteen (315) ADM; (C) High schools. One and one-half (1.5) FTE for every three hundred fifteen (315) ADM; (D) Notwithstanding subparagraphs (A) through (C) of this paragraph, each school district shall receive a minimum of one (1.0) FTE.

**Fact:** Tutors: 1 per 100 at-risk students plus 1 per prototype school

> (x) At-risk/core tutors. Resourced at the highest prototypical school model using total school ADM. One (1.0) FTE for every one hundred (100) at-risk students identified pursuant to W.S. 21-13-309(m)(v)(A), plus: (A) Elementary schools. One (1.0) FTE for every three hundred thirty (330) ADM; (B) Middle schools. One (1.0) FTE for every three hundred fifteen (315) ADM; (C) High schools. One (1.0) FTE for every three hundred fifteen (315) ADM.

### A5. W.S. 21-13-309.1(c)(xi)-(xx): other school staff

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309.1(c)(xi)-(xx)
- File: m-title21.txt

**Fact:** Substitutes: 5.715 percent of teacher-type positions, plus 7.65 percent

> (xi) Substitute teachers. An amount equal to: (A) For FTEs, five and seven hundred fifteen thousandths percent (5.715%) of the combined total FTEs generated by paragraphs (ii) through (x) of this subsection; (B) For employer paid social security and Medicare benefits, the amount calculated in subparagraph (A) of this paragraph multiplied by a daily salary as specified in subparagraph (xxxiv)(P) of this subsection, multiplied by seven and sixty-five hundredths percent (7.65%).

**Fact:** Counselors

> (xii) Counselors. Resourced at each grade band: (A) Elementary school grade bands. One (1.0) FTE for every three hundred thirty (330) ADM; (B) Middle school grade bands. One (1.0) FTE for every two hundred fifty (250) ADM; (C) High school grade bands. One (1.0) FTE for every two hundred fifty (250) ADM; (D) Notwithstanding subparagraphs (A) through (C) of this paragraph, each school district shall receive a minimum of one (1.0) FTE.

**Fact:** Pupil support and nurses

> (xiii) Pupil support positions. One (1.0) FTE for every one hundred (100) at-risk students computed under W.S. 21- 13-309(m)(v)(A); (xiv) Nurses. Resourced at the highest prototypical school model using total school ADM: (A) Elementary schools. One (1.0) FTE for every three hundred thirty (330) ADM; (B) Middle schools. One (1.0) FTE for every three hundred fifteen (315) ADM; (C) High schools. One (1.0) FTE for every three hundred fifteen (315) ADM; (D) Notwithstanding subparagraphs (A) through (C) of this paragraph, each school district shall receive a minimum of one-half (0.5) FTE.

**Fact:** Supervisory aides

> (xv) Supervisory aides. Resourced at the highest prototypical school model using total school ADM: (A) Elementary schools. Two (2.0) FTE for every three hundred thirty (330) ADM; (B) Middle schools. Two (2.0) FTE for every three hundred fifteen (315) ADM; (C) High schools. Three (3.0) FTE for every six hundred thirty (630) ADM.

**Fact:** Librarians

> (xvi) Librarians. Resourced at the highest prototypical school model using total school ADM: (A) Elementary schools. One (1.0) FTE for every three hundred thirty (330) ADM up to three hundred thirty (330) ADM; (B) Middle schools. One (1.0) FTE for every three hundred fifteen (315) ADM up to three hundred fifteen (315) ADM; (C) High schools. One (1.0) FTE for every six hundred thirty (630) ADM up to six hundred thirty (630) ADM; (D) Notwithstanding subparagraphs (A) through (C) of this paragraph, each school district shall receive a minimum of one-half (0.5) FTE.

**Fact:** Library aides

> (xvii) Library aides. Resourced at the highest prototypical school model using total school ADM: (A) Elementary schools. One (1.0) FTE for each additional three hundred thirty (330) ADM above three hundred thirty (330) ADM; (B) Middle schools. One (1.0) FTE for each additional three hundred fifteen (315) ADM above three hundred fifteen (315) ADM; (C) High schools. One (1.0) FTE for each additional six hundred thirty (630) ADM above six hundred thirty (630) ADM.

**Fact:** Principals

> (xviii) Principals. Resourced at the highest prototypical school model using total school ADM: (A) Elementary schools. One (1.0) FTE for each school with at least one hundred ten (110) ADM; (B) Middle schools. One (1.0) FTE for each school with at least one hundred five (105) ADM; (C) High schools. One (1.0) FTE for each school with at least one hundred five (105) ADM.

**Fact:** Assistant principals, elementary (and for small schools)

> (xix) Assistant principals. Resourced at the highest prototypical school model using total school ADM: (A) Elementary schools. The greater of: (I) One (1.0) FTE for each additional three hundred thirty (330) ADM above three hundred thirty (330) ADM; or (II) One (1.0) FTE for schools with less than one hundred ten (110) ADM.

**Fact:** Assistant principals, middle and high

> (B) Middle schools. The greater of: (I) One (1.0) assistant principal position for each additional three hundred fifteen (315) ADM above three hundred fifteen (315) ADM; or (II) One (1.0) FTE for schools with less than one hundred five (105) ADM. (C) High schools. The greater of: (I) One (1.0) assistant principal position for each additional three hundred fifteen (315) ADM above three hundred fifteen (315) ADM; or (II) One (1.0) FTE for schools with less than one hundred five (105) ADM. (xx)

**Fact:** School secretaries, elementary and middle

> (xx) School site secretaries. Resourced at the highest prototypical school model using total school ADM: (A) Elementary schools. Two (2) FTE for three hundred thirty (330) ADM, prorated down to one and one-half (1.5) FTE for two hundred twenty (220) ADM, prorated down to one (1.0) FTE for one hundred ten (110) ADM, one (1.0) FTE prorated below one hundred ten (110) ADM. For schools with greater than three hundred thirty (330) ADM, one (1.0) additional FTE for each additional one hundred sixty-five (165) ADM; (B) Middle schools. Two (2.0) FTE for three hundred fifteen (315) ADM, prorated down to one and one-half (1.5) FTE for two hundred ten (210) ADM, prorated down to one (1.0) FTE for one hundred five (105) ADM, one (1.0) FTE prorated below one hundred five (105) ADM. For schools with ADM greater than three hundred fifteen (315) ADM, one (1.0) additional FTE for each additional one hundred fifty-seven and one-half (157.5) ADM;

**Fact:** School secretaries, high school

> (C) High schools. Three (3.0) FTE for six hundred thirty (630) ADM, prorated down to two (2.0) FTE for three hundred fifteen (315) ADM, prorated down to one and one- half (1.5) FTE for two hundred ten (210) ADM, prorated down to one (1.0) FTE for one hundred five (105) ADM, one (1.0) FTE prorated below one hundred five (105) ADM. For schools with ADM greater than six hundred thirty (630) ADM, one (1.0) additional FTE for each additional two hundred ten (210) ADM.

### A6. W.S. 21-13-309.1(c)(xxi)-(xxvi): dollars per student

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309.1(c)(xxi)-(xxvi)
- File: m-title21.txt

**Fact:** Materials $300, technology $250, gifted $25 per ADM

> (xxi) Instructional and library materials. Three hundred dollars ($300.00) per ADM; (xxii) Technology and equipment. Two hundred fifty dollars ($250.00) per ADM; (xxiii) Gifted and talented students. Twenty-five dollars ($25.00) per ADM.

**Fact:** Student activities by district size: 2,000 or more, 500, and 150 or fewer ADM

> (xxiv) Student activities: (A) School districts with two thousand (2,000) or more ADM: eight hundred thirty-three dollars ($833.00) per high school grade band ADM, four hundred forty-seven dollars ($447.00) per middle school grade band ADM and thirty-five dollars ($35.00) per elementary school grade band ADM;

**Fact:** Student activities at 500 ADM and at 150 or fewer

> (B) School districts with five hundred (500) ADM: two thousand eighty-two dollars and fifty cents ($2,082.50) per high school grade band ADM, one thousand one hundred seventeen dollars and fifty cents ($1,117.50) per middle school grade band ADM and eighty-seven dollars and fifty cents ($87.50) per elementary school grade band ADM; (C) School districts with one hundred fifty (150) or fewer ADM: two thousand four hundred ninety-nine dollars ($2,499.00) per high school grade band ADM, one thousand three hundred forty-one dollars ($1,341.00) per middle school grade band ADM and one hundred five dollars ($105.00) per elementary school grade band ADM;

**Fact:** Linear proration between the size points

> (D) For school districts with less than two thousand (2,000) ADM and more than five hundred (500) ADM the per ADM amounts specified in subparagraph (A) of this paragraph shall be proportionally adjusted on a linear per ADM basis to the per ADM amounts specified in subparagraph (B) of this paragraph; (E) For school districts with less than five hundred (500) ADM and more than one hundred fifty (150) ADM the per ADM amounts specified in subparagraph (B) of this paragraph shall be proportionally adjusted on a linear per ADM basis to the per ADM amounts specified in subparagraph (C) of this paragraph.

**Fact:** Professional development $191.43 and assessments $25 per ADM

> (xxv) Professional development. One hundred ninety- one dollars and forty-three cents ($191.43) per ADM; (xxvi) Short cycle and formative assessments. Twenty- five dollars ($25.00) per ADM;

### A7. W.S. 21-13-309.1(c)(xxvii)-(xxviii): central office

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309.1(c)(xxvii)-(xxviii)
- File: m-title21.txt

**Fact:** 500 ADM or less

> (A) For school districts with five hundred (500) ADM or less: (I) One (1.0) FTE for a superintendent position; (II) One and one-half (1.5) FTE for deputy/assistant superintendent positions; (III) Two (2.0) FTE for secretary/accounting positions; (IV) One (1.0) FTE for a computer technician position.

**Fact:** 501 to 1,000 ADM

> (B) For school districts with more than five hundred (500) ADM and less than or equal to one thousand (1,000) ADM: (I) One (1.0) FTE for a superintendent position; (II) Two (2.0) FTE for deputy/assistant superintendent positions at one thousand (1,000) ADM prorated down to one and one-half (1.5) FTE for five hundred (500) ADM; (III) Three (3.0) FTE for secretary/accounting positions at one thousand (1,000) ADM prorated down to two (2.0) FTE for five hundred (500) ADM; (IV) Two (2.0) FTE for computer technician positions at one thousand (1,000) ADM prorated down to one (1.0) FTE for five hundred (500) ADM.

**Fact:** 1,001 to 2,000 ADM

> (C) For school districts with more than one thousand (1,000) ADM and less than or equal to two thousand (2,000) ADM: (I) One (1.0) FTE for a superintendent position; (II) Three (3.0) FTE for deputy/assistant superintendent positions at two thousand (2,000) ADM prorated down to two (2.0) FTE for one thousand (1,000) ADM; (III) Six and one-half (6.5) FTE for secretary/accounting positions at two thousand (2,000) ADM prorated down to three (3.0) FTE for one thousand (1,000) ADM; (IV) Two and one-half (2.5) FTE for computer technician positions at two thousand (2,000) ADM prorated down to two (2.0) FTE for one thousand (1,000) ADM.

**Fact:** 2,001 to 4,000 ADM

> (D) For school districts with more than two thousand (2,000) ADM and less than or equal to four thousand (4,000) ADM: (I) One (1.0) FTE for a superintendent position; (II) Four (4.0) FTE for deputy/assistant superintendent positions at four thousand (4,000) ADM prorated down to three (3.0) FTE for two thousand (2,000) ADM; (III) Ten (10.0) FTE for secretary/accounting positions at four thousand (4,000) ADM prorated down to six and one-half (6.5) FTE for two thousand (2,000) ADM; (IV) Five (5.0) FTE for computer technician positions at four thousand (4,000) ADM prorated down to two and one-half (2.5) FTE for two thousand (2,000) ADM; (V) Three (3.0) FTE for director/coordinator positions at four thousand (4,000) ADM prorated down to zero (0.0) FTE for two thousand (2,000) ADM; (VI) One (1.0) FTE for a network supervisor position at four thousand (4,000) ADM prorated down to zero (0.0) FTE for two thousand (2,000) ADM; (VII) One (1.0) FTE for a software manager position at four thousand (4,000) ADM prorated down to zero (0.0) FTE for two thousand (2,000) ADM.

**Fact:** 4,001 to 12,000 ADM

> (E) For school districts with more than four thousand (4,000) ADM and less than or equal to twelve thousand (12,000) ADM: (I) One (1.0) FTE for a superintendent position; (II) Four (4.0) FTE for deputy/assistant superintendent positions; (III) Twenty (20.0) FTE for secretary/accounting positions at twelve thousand (12,000) ADM prorated down to ten (10.0) FTE for four thousand (4,000) ADM; (IV) Fifteen (15.0) FTE for computer technician positions at twelve thousand (12,000) ADM prorated down to five (5.0) FTE for four thousand (4,000) ADM; (V) Nine (9.0) FTE for director/coordinator positions at twelve thousand (12,000) ADM prorated down to three (3.0) FTE for four thousand (4,000) ADM; (VI) Two (2.0) FTE for network supervisor positions at twelve thousand (12,000) ADM prorated down to one (1.0) FTE for four thousand (4,000) ADM; (VII) Two (2.0) FTE for software manager positions at twelve thousand (12,000) ADM prorated down to one (1.0) FTE for four thousand (4,000) ADM; (VIII) Ten (10.0) FTE for other central office professional positions at twelve thousand (12,000) ADM prorated down to zero (0.0) FTE for four thousand (4,000) ADM.

**Fact:** Above 12,000 ADM: prorated up

> (F) For school districts with more than twelve thousand (12,000) ADM: (I) One (1.0) FTE for a superintendent position; (II) Four (4.0) FTE for deputy/assistant superintendent positions; (III) Twenty (20.0) FTE for secretary/accounting positions prorated up from twelve thousand (12,000) ADM; (IV) Fifteen (15.0) FTE for computer technician positions prorated up from twelve thousand (12,000) ADM; (V) Nine (9.0) FTE for director/coordinator positions prorated up from twelve thousand (12,000) ADM; (VI) Two (2.0) FTE for network supervisor positions prorated up from twelve thousand (12,000) ADM; (VII) Two (2.0) FTE for software manager positions prorated up from twelve thousand (12,000) ADM; (VIII) Ten (10.0) FTE for other central office professional positions prorated up from twelve thousand (12,000) ADM. (xxviii)

**Fact:** Central office nonpersonnel: $606 per ADM

> (xxviii) Central office nonpersonnel resources. Six hundred six dollars ($606.00) per ADM;

### A8. W.S. 21-13-309(m)(v)(G) and 21-13-309.1(c)(xxix)-(xxxiii): operations

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309(m)(v)(G); 21-13-309.1(c)(xxix)-(xxxiii)
- File: m-title21.txt

**Fact:** Square footage counted: lesser of actual or adequacy standard space

> (G) Amounts within the education resource block grant model for maintenance and operations shall be based upon the lesser of the actual educational gross square footage of school buildings and facilities or the education space prescribed by statewide adequacy standards under W.S. 21-15-115 subject to the following:

**Fact:** Space above 115 percent of standard is not counted

> (II) Actual gross square footage of education space shall be the gross square footage prescribed by statewide building adequacy standards promulgated pursuant to W.S. 21-15-115. Education space capacity in excess of one hundred fifteen percent (115%) of the standard space level shall not be included in actual gross square footage computations under this subdivision.

**Fact:** School and district custodians

> (xxix) School custodians. Resourced at the highest prototypical school model for each school operating for the immediately preceding school year: (A) For schools with more than fifty (50) ADM, calculated using the average of the four (4) factors specified under subdivisions (I) through (IV) of this subparagraph, plus an additional one-half (0.5) FTE for middle or high schools: (I) One (1.0) FTE for every thirteen (13) FTE resourced under paragraphs (ii) through (v) of this subsection; (II) One (1.0) FTE for every three hundred twenty-five (325) ADM; (III) One (1.0) FTE for every thirteen (13) classrooms; (IV) One (1.0) FTE for every eighteen thousand (18,000) square feet of authorized education space, as determined by W.S. 21-13-309(m)(v)(G). (B) District custodians. One (1.0) FTE for every eighteen thousand (18,000) square feet of authorized education space, multiplied by ten percent (10%) of the total authorized education space for all school buildings in the district, as determined under W.S. 21-13-309(m)(v)(G).

**Fact:** District custodians

> (B) District custodians. One (1.0) FTE for every eighteen thousand (18,000) square feet of authorized education space, multiplied by ten percent (10%) of the total authorized education space for all school buildings in the district, as determined under W.S. 21-13-309(m)(v)(G).

**Fact:** Maintenance workers: average of four factors

> (xxx) Maintenance workers. Resourced at the highest prototypical school model for each school operating for the immediately preceding school year: (A) A base FTE resourced using the average of the four (4) factors specified under subdivisions (I) through (IV) of this subparagraph, plus the additional adjustments to the base FTE amount as provided in subdivision (V) of this subparagraph: (I) One and one-tenth (1.1) FTE per school building; (II) One (1.0) FTE for every sixty thousand (60,000) square feet of authorized education space, as determined under W.S. 21-13-309(m)(v)(G), multiplied by one and two-tenths (1.2);

**Fact:** Maintenance worker adjustments: school level, building age, small district

> (V) The base FTE calculated under this subparagraph for each school building shall be adjusted as follows: (1) A school level adjustment for elementary schools equal to the product of the base FTE multiplied by a factor of eight-tenths (0.8) less the base FTE and for high schools equal to the product of the base FTE multiplied by two (2) less the base FTE; (2) A building age adjustment for a school building that is less than ten (10) years old equal to the product of the base FTE multiplied by a factor of ninety- five hundredths (0.95) less the base FTE and for a school building that is more than thirty (30) years old equal to the product of the base FTE multiplied by a factor of one and one- tenth (1.1) less the base FTE; (3) A small district adjustment for a school district with less than one thousand (1,000) ADM equal to the base FTE plus the adjustments under subdivisions (1) and (2) of this subdivision, then multiplied by a factor of one and one- tenth (1.1) less the base FTE and the adjustments under subdivisions (1) and (2) of this subdivision. (xxxi)

**Fact:** Groundskeepers

> (C) A base groundskeeper FTE for each school site for the immediately preceding school year shall be equal to the authorized acreage computed under subparagraphs (A) and (B) of this paragraph multiplied by ninety-three (93) hours per acre divided by two thousand eight (2,008) hours of work per year. The base groundskeeper FTE shall be adjusted by a factor equal to the base groundskeeper FTE multiplied by one and five-tenths (1.5) for middle school sites and two and five-tenths (2.5) for high school sites; (D) Groundskeeper FTE positions for district level sites shall be equal to ten percent (10%) of the school level groundskeeper FTE positions calculated under subparagraph (C) of this paragraph.

**Fact:** Supplies: $1.02 per square foot times 1.1

> (xxxii) Operations and maintenance supplies. The authorized education space for each school building, as determined under W.S. 21-13-309(m)(v)(G), multiplied by one dollar and two cents ($1.02) per square foot and adjusted by a factor of one and one-tenth (1.1);

**Fact:** Utilities: actual 2024-25 spending, adjusted for inflation and added or removed space

> (xxxiii) Utilities. Actual school year 2024-2025 general fund expenditures by school district excluding amounts reimbursed under W.S. 21-13-320 and 21-13-321 adjusted by the external cost adjustment in accordance with W.S. 21-13-309(o). For additional buildings added or removed from school district building inventories after school year 2024-2025, one hundred percent (100%) of 2024-2025 district average utility expenditures per gross square foot for district school buildings as adjusted by the external cost adjustment in accordance with W.S. 21-13-309(o) multiplied by the additional or removed square footage;

### A9. W.S. 21-13-309.1(c)(xxxiv)-(xxxvii) and 21-13-309(m)(v)(F): salaries, payroll costs, health insurance

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309.1(c)(xxxiv)-(xxxvii); 21-13-309(m)(v)(F)
- File: m-title21.txt

**Fact:** Base salaries: administrators and central office

> (xxxiv) Salaries. The average salaries for the positions specified in this subsection shall be as follows: (A) Superintendents: one hundred sixty-four thousand three hundred sixty-seven dollars ($164,367.00); (B) Deputy/assistant superintendents: one hundred twenty-four thousand nine hundred ninety-four dollars ($124,994.00); (C) Director/coordinators: one hundred fifteen thousand nine hundred five dollars ($115,905.00); (D) Other central office professional personnel: ninety thousand dollars ($90,000.00); (E) Network supervisor/software managers: sixty- eight thousand five hundred sixteen dollars ($68,516.00); (F) Computer technicians: sixty thousand three hundred fifty-eight dollars ($60,358.00); (G) Principals: one hundred fifteen thousand nine hundred five dollars ($115,905.00); (H) Assistant principals: one hundred eight thousand nine hundred fifty-one dollars ($108,951.00);

**Fact:** Base salaries: teachers and other staff; substitute daily rate

> (J) Teachers, including instructional facilitators, tutors, counselors, pupil support, librarians and nurses: seventy-five thousand eight hundred sixty-three dollars ($75,863.00); (K) Secretary/accounting personnel: forty-seven thousand four hundred thirty-two dollars ($47,432.00); (M) Supervisory/library aides: twenty-nine thousand four hundred thirty-four dollars ($29,434.00); (N) Maintenance workers: fifty-three thousand seven hundred twenty-four dollars ($53,724.00); (O) Groundskeepers/custodians: thirty-seven thousand six hundred five dollars ($37,605.00); (P) Substitute teachers: one hundred eighty-five dollars ($185.00) per day.

**Fact:** Order of adjustments: inflation, lowest regional index, district index

> (xxxv) In determining the resources allocated to each school district, each salary specified in paragraph (xxxiv) of this subsection shall be adjusted in the following order: (A) Multiplied by the external cost adjustment adopted by the legislature pursuant to W.S. 21-13-309(o) and in accordance with paragraph (xxxviii) of this subsection; (B) Multiplied by the lowest regional cost adjustment specified in subsection (f) of this section for the applicable school year to establish a baseline salary; (C) The baseline salary for each position computed in subparagraph (B) of this paragraph shall be further multiplied by each school district's rebased regional cost adjustment determined in subsection (f) of this section for the applicable school year to determine the salary for each school district for each position.

**Fact:** Payroll costs 8.41 percent

> (xxxvi) Employer-paid payroll costs. In determining the resources allocated to each school district, each salary shall be multiplied by eight and forty-one hundredths percent (8.41%), including: (A) Social security equal to six and two-tenths percent (6.2%). Social security benefits shall be limited to each salary up to the maximum taxable earnings amount as of January 1 of the immediately preceding school year; (B) Medicare equal to one and forty-five hundredths percent (1.45%); (C) Workers' compensation equal to seven-tenths percent (0.7%); (D) Unemployment insurance equal to six- hundredths percent (0.06%).

**Fact:** Health insurance: actual participants by coverage tier

> (F) Amounts provided within the model for health insurance shall be based upon: (I) The actual participants, for each month of the prior year, of full-time equivalent (FTE) employees funded with amounts allocated from the education resource block grant model in district health insurance plans categorized into employee only, split contracts, employee plus spouse, employee plus children and family coverage.

**Fact:** Participants are multiplied by the state group plan contribution rate

> (II) Each reported employee under subdivision (I) of this subparagraph shall be multiplied by the annualized state contribution rate as of January 1 of the preceding school year, on behalf of each employee and official enrolled in the state group health insurance plan, for employee only, split contracts, employee plus spouse, employee plus children and family coverage except as provided in subdivision (IV) of this subparagraph; and

**Fact:** From 2027-28, unspent health money is subtracted

> (IV) For school year 2027-2028 and each school year thereafter, the amount provided to school districts for health insurance shall be computed as follows: (1) The amount calculated pursuant to subdivision (II) of this subparagraph, subject to subdivision (2) of this subdivision; (2) If the actual prior school year health insurance expenditures for employees funded with amounts allocated from the education resource block grant model is less than the amount calculated under subdivision (II) of this subparagraph for that school year, the difference shall be subtracted from the amount calculated pursuant to subdivision (II) of this subparagraph.

### A10. W.S. 21-13-309.1(f): regional cost adjustment and the 33-point rule

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309.1(f)(i)-(ii)
- File: m-title21.txt

**Fact:** Hedonic wage index from the 2025 study; lowest value sets the baseline; district rebased index floor of 100

> (f) The salary for each staffing category shall be further adjusted for regional cost differences as follows: (i) By the hedonic wage index as computed in the 2025 cost of education study. For school year 2027-2028 and each year thereafter, the hedonic wage index shall be updated annually by the legislative service office until it is recalibrated in accordance with W.S. 21-13-309(t). Each salary under paragraph (c)(xxxiv) of this section shall be adjusted by the lowest annual hedonic wage index to establish a baseline state average salary for each position in the education resource block grant model. The baseline state average salary shall be further adjusted by each school district's rebased hedonic wage index with a minimum of one hundred (100) as the index value or an adjusted rebased hedonic wage index as computed in paragraph (ii) of this subsection;

**Fact:** 33-point rule using the Wyoming cost-of-living index

> (ii) If the difference between a school district's rebased Wyoming cost-of-living index and its rebased hedonic wage index is greater than thirty-three (33) percentage points, the difference, less thirty-three (33) percentage points, shall be added to a district's rebased hedonic wage index. The version of the Wyoming cost-of-living index used under this paragraph for any school year shall be the average of the six (6) consecutive semi-annual index reports completed by January 1 of the immediately preceding school year and each semi-annual index report shall be rebased with the minimum of one (100) as the index value.

### A11. W.S. 21-13-309(o), (t), (u): inflation adjustment and recalibration

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309(o), (t), (u); 21-13-309.1(c)(xxxviii)
- File: m-title21.txt

**Fact:** External cost adjustment (ECA): only as the legislature provides; excluded components; when it may first apply; recommendation by November 1

> (o) To the extent specifically provided by the legislature, and between periods of model recalibration required under subsection (t) of this section, the amount computed for each district under subsection (m) of this section shall be adjusted to provide for the effects of inflation, excluding those amounts specified under subparagraphs (m)(v)(E) and (F) of this section, the technology and equipment component as specified in W.S. 21-13-309.1(c)(xxii), the gifted and talented students component as specified in W.S. 21-13-309.1(c)(xxiii) and the short cycle and formative assessment component as specified in W.S. 21-13-309.1(c)(xxvi). The adjustment under this subsection shall not be applied until the expiration of the school year immediately following the first school year of application of the recalibrated model, and shall be adjusted on a cumulative basis each school year thereafter and until the first school year of application of a subsequent model recalibration. Following analysis of information reported under subsection (u) of this section, the joint appropriations committee shall submit a recommendation to the legislature and the governor not later than November 1 of each applicable year on an external cost adjustment for purposes of this subsection.

**Fact:** Recalibration at least every five years

> (t) Not less than once every five (5) years, the legislature shall provide for the recalibration of the education resource block grant model to determine if modifications are necessary to ensure it remains cost-based in light of changing conditions and modifications to law.

**Fact:** The four cost categories: materials and energy

> (xxxviii) External cost adjustment. The following categories of model components shall be adjusted by the external cost adjustment adopted by the legislature pursuant to W.S. 21- 13-309(o): (A) "Education materials category" including the following components: (I) Instructional and library materials component resourced under paragraph (xxi) of this subsection; (II) Student activities component resourced under paragraph (xxiv) of this subsection; (III) Professional development component determined under paragraph (xxv) of this subsection; (IV) Central office nonpersonnel resources under paragraph (xxviii) of this subsection; (V) Operations and maintenance supplies resources under paragraph (xxxii) of this subsection. (B) "Energy category" includes the utilities component resourced under paragraph (xxxiii) of this subsection;

**Fact:** Nonprofessional and professional labor categories

> (C) "Nonprofessional labor category" includes salaries for secretaries and accounting staff, supervisory and library aides, groundskeepers and custodians and maintenance workers identified under paragraph (xxxiv) of this subsection; (D) "Professional labor category" including salaries for superintendents, deputy and assistant superintendents, directors and coordinators, other central office professional personnel, network supervisors and software managers, computer technicians, principals, assistant principals and teachers identified under paragraph (xxxiv) of this subsection.

### A12. Instructional spending limit, reserve account and variance report

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309.1(d); 21-13-340; 21-3-110(a)(xlv)
- File: m-title21.txt

**Fact:** Instructional positions money may be spent only on instruction

> (d) Amounts resourced through the education resource block grant model for FTE generated pursuant to paragraphs (c)(ii) through (x) of this section shall only be expended by a school district for instructional purposes and shall not be expended or transferred for any other purpose. As used in the subsection, "instructional purposes" includes individual, group or class instructional activities to provide educational programs required under W.S. 21-9-101 by teachers, tutors, paraeducators or instructional aides or any combination thereof, the use of instructional facilitators or any other instructional activity to assist in the instructional process. Nothing in this subsection shall prohibit a district from hiring fewer or more positions than resourced under paragraphs (c)(ii) through (x) of this section, prohibit a district from hiring paraeducators or instructional aides for instructional purposes or prohibit a district from contracting to deliver the educational program. Expenditures related to technology and equipment or instructional materials are not appropriate expenditures for instructional purposes under this subsection.

**Fact:** Instructional reserve account

> (a) Each school district may establish an instructional reserve account. (b) The account shall consist of any unexpended and unencumbered funds resourced through the education resource block grant model, pursuant to W.S. 21-13-309.1(c)(ii) through (x), for instructional purposes, as defined by W.S. 21-13- 309.1(d). Interest and other earnings shall be credited to the account. Unexpended and unencumbered monies within the account at the end of each fiscal year shall not lapse but shall remain in the account. These funds shall be excluded from the school district's operating balance and cash reserves calculated pursuant to W.S. 21-13-313(e). In no event shall these funds be transferred or expended for any other purpose, except as authorized by subsection (c) of this section. (c) Funds within the instructional reserve account may be expended by school districts for instructional purposes as defined by W.S. 21-13-309.1(d), to mitigate the fiscal impact of declining enrollment or to recruit, hire and retain instructional personnel.

**Fact:** Budgets must explain variances of 7.5 percent or more from each component, from 2027-28

> (xlv) Commencing with the budget prepared and adopted for school year 2027-2028 in accordance with W.S. 16-4-109 and 16-4-111, the budget shall contain a section to report staffing and expenditure variances from each component contained within the education resource block grant model as defined under W.S. 21-13-101(a)(xiv). Any variance plus or minus seven and one-half percent (7.5%) shall be reported in each budget with an explanation for each variance, by component of the education resource block grant model. The variances calculated and reported under this paragraph shall be on a dollar and position basis;

### A13. Co-located schools, alternative schools and grade reconfiguration

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309.1(b)(iii), (e); 21-13-309(m)(v)(B), (m)(vi)
- File: m-title21.txt

**Fact:** Definition of co-located school

> (iii) "Co-located school" means two (2) or more schools, each with its own administrative structure, that operate within the same physical facility, regardless of whether the schools serve the same or different grade bands;

**Fact:** Co-located schools are one school for funding

> (e) Notwithstanding any other provision of law, co-located schools shall be treated as a single school for purposes of funding, staffing and resource allocation through the education resource block grant model. The ADM for co-located schools shall be aggregated, and no component of the education resource block grant model, or any categorical allocation shall be calculated or distributed on a separate or duplicative basis for co-located schools, unless expressly authorized by law.

**Fact:** One alternative school per district

> (III) Unless otherwise authorized by the state superintendent, be restricted to not more than one (1) alternative school within any school district;

**Fact:** Reconfiguring grades needs state approval

> (vi) Except for charter schools established under W.S. 21-3-301 through 21-3-314 and alternative schools approved under subdivision (v)(B)(IV) of this subsection, any alteration of the configuration of grades within a district, school or school facility which differs from the configuration of grades during the immediately preceding school year as reported under paragraph (iv) of this subsection shall be considered a reconfiguration and shall be documented by the district and reported to the state superintendent and the director of the state construction department. Following review and evaluation, the state superintendent and the director of the state construction department shall, each acting independently, approve or deny the reconfiguration

### A14. Amounts added to the guarantee

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-309(m)(v)(E); 21-13-320(b); 21-13-324; 21-4-401; 21-4-501(d); 21-4-504; 21-13-331
- File: m-title21.txt
- Note: Atlas: 309(o) excludes (m)(v)(E) amounts from the inflation adjustment.

**Fact:** Transportation, extra teacher pay, isolation and maintenance, tuition

> (E) Amounts computed under the education resource block grant model for each school district based upon amounts generated by each school within the district and based upon amounts generated at the district level for that district within the block grant model, shall be adjusted by adding the following amounts: (I) An amount for district transportation of school children as provided under W.S. 21-13-320; (II) Repealed by Laws 2023, ch. 111, § 2. (III) An amount for any extra compensation payments to district teachers as provided under W.S. 21-13-324; (IV) An amount for any isolation and maintenance payments by the district as provided under W.S. 21-4-401; (V) An amount for any tuition and maintenance payments made by the district pursuant to W.S. 21-4-501(d) and 21-4-504.

**Fact:** Transportation: prior year actual spending on routes and activities

> (b) There shall be an amount computed for each school district equal to the amount actually expended by the district during the previous school year for: (i) The maintenance and operation of transportation routes for transporting school children to and from school; and

**Fact:** Activity trips beyond 150 miles outside Wyoming are not reimbursed

> No reimbursement shall be made for transportation expenses for student activities for expenses for transportation in excess of one hundred fifty (150) miles from the Wyoming border into another state.

**Fact:** Extra teacher compensation: prior year amount added

> (c) Upon application by a district upon a form prescribed and provided by the state department, the department shall reimburse the district from the foundation account for extra compensation paid pursuant to subsection (a) of this section, administered as if the district's total foundation program amount computed under W.S. 21-13-309(p) was increased by the amount of extra compensation paid during the preceding year.

**Fact:** Isolated pupils: state mileage rate, first two miles each way excluded

> The total round trip miles shall be multiplied by the applicable mileage rate prescribed under W.S. 9-3-103(a)(iii) to compute the daily mileage reimbursement amount. Where combined transportation is provided for two (2) or more isolated pupils being transported to the same school, only one (1) reimbursement shall be made. Payments to parents or guardians for transporting students to and from school shall be computed excluding the first two (2) miles traveled each way.

**Fact:** Isolation payments reimbursed in full

> A district shall be reimbursed for the full amount of isolation or maintenance payments it makes under this section.

**Fact:** Shared-service incentive: 50 percent of savings, up to $50,000, above the guarantee

> (ii) This additional incentive shall be equal to fifty percent (50%) of the total savings but shall not exceed fifty thousand dollars ($50,000.00) for any one (1) combined service arrangement; and

### A15. Amounts paid outside the block grant

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-320(g); 21-13-321(b); 21-13-337 to -339, -341; 21-4-505; 21-7-501; 21-12-105
- File: m-title21.txt

**Fact:** Special education: 100 percent of prior-year spending, outside the model

> (b) Except for expenditures for out-of-district special education placements, the amount provided to a school district for special education shall be equal to one hundred percent (100%) of the amount actually expended by the district during the previous school year for special education programs and services, which shall include the amount actually expended by the district during the previous school year for reasonable administrative costs to bill for authorized Medicaid services under subsection (h) of this section. Amounts provided under this section shall be in addition to and shall not be considered in determining the school foundation program amount under the education resource block grant model pursuant to W.S. 21-13-309.

**Fact:** Out-of-district placements reimbursed in the year incurred, quarterly

> Expenditures by a district for out-of-district special education placements shall be reimbursed in the year in which the costs are incurred and shall be distributed to each school district on a quarterly basis in accordance with rules adopted by the department of education.

**Fact:** School buses: purchases reimbursed outside the guarantee

> (g) In addition to amounts provided pursuant to subsection (b) of this section, in a manner consistent with department rules, the department shall reimburse each school district for the amount expended for the purchase of school buses and other vehicles used primarily for the transportation of students to and from school and to and from school activities. Amounts provided under this subsection shall be in addition to and shall not be considered in determining the school foundation program amount under the education resource block grant model pursuant to W.S. 21-13-309.

**Fact:** Bus reimbursement: within three months, at base price

> (v) Reimbursement for the purchase of buses and other student transportation vehicles authorized under this subsection shall be paid by the department not later than three (3) months after the month in which the school district expends the funds for the purchase and shall be in an amount equal to: (A) The base price established under subsection (f) of this section for each school bus or other student transportation vehicle purchased by the district;

**Fact:** Retirement: state employee rate on model-funded, transportation and special education salaries

> 21-13-339. Retirement; K-12 public school employees. In addition to amounts resourced and computed by the education resource block grant model and amounts reimbursed under W.S. 21- 13-320 and 21-13-321, the department of education shall reimburse each school district for retirement benefits equal to the percentage paid for state employee members under W.S. 9-3- 413 and 9-3-413.1, but only for those employees' salaries paid from amounts specified by W.S. 21-13-309.1, 21-13-320 or 21-13- 321. If a portion of an employee's total salary is paid from funds other than those amounts specified by W.S. 21-13-309.1, 21-13-320 or 21-13-321, only the proportional amount shall be subject to reimbursement.

**Fact:** Dual enrollment: up to $10,000,000 a year, prorated

> (a) In addition to funding generated by the education resource block grant model, the department of education shall reimburse each school district for amounts expended for student enrollment in and completion of dual enrollment courses pursuant to an agreement with the University of Wyoming or a community college under W.S. 21-20-201. From amounts appropriated by the legislature, the department of education shall distribute funds not to exceed ten million dollars ($10,000,000.00) each school year from the public school foundation program account pursuant to this section.

**Fact:** Career and technical supplies: $14,336 per career and technical teacher, minimum $28,672 per school

> (i) Except as provided in paragraph (ii) of this subsection, the product of each school's FTE career and technical education teachers reported under subsection (b) of this section multiplied by fourteen thousand three hundred thirty-six dollars ($14,336.00); (ii) If a school's FTE career and technical education teachers reported in subsection (b) of this section is less than two (2), the amount of funding for the school's career and technical education supplies, materials, equipment and repair of equipment funding shall be equal to twenty-eight thousand six hundred seventy-two dollars ($28,672.00);

**Fact:** Career and technical equipment grants: two years, up to $75,000 a year

> (b) A grant awarded under this section shall be for a period of two (2) years and shall not exceed seventy-five thousand dollars ($75,000.00) per year.

**Fact:** Career and technical demonstration grants: $150,000 then $200,000

> A grant awarded under this section shall be for a period of two (2) years and shall not exceed one hundred fifty thousand dollars ($150,000.00) for the first year of demonstration project planning, and not more than two hundred thousand dollars ($200,000.00) for project implementation in year two (2) of the project grant.

**Fact:** National board certified teachers: $4,000 a year, reimbursed

> (i) For each year the certificate is valid, the district provides each teacher employed by the district and holding certification by the national board for professional teaching standards a lump sum payment of four thousand dollars ($4,000.00) which is in addition to the teacher's annual salary as determined by the board, and which is paid to each certified teacher between December 1 and December 31 of the school year for which application is made;

**Fact:** Out-of-state tuition: reimbursed in full; pupil not in ADM

> The Wyoming district shall be reimbursed for the full amount of tuition assessed by the out of state district during the current school year subject to the following:

### A16. W.S. 21-13-311 and -312: state payment and proration

- Type: statute
- Issuing body: Wyoming Legislature
- Date: title 21 compilation as amended by 2026 Wyo. Sess. Laws ch. 82
- URL: https://wyoleg.gov/statutes/compress/title21.pdf
- Accessed: 2026-12-31
- Pinpoint: W.S. 21-13-311(a); 21-13-312(a)
- File: m-title21.txt
- Note: Part B covers local revenue, recapture and payment dates.

**Fact:** State payment is the guarantee minus district revenue

> (a) The amount of money which shall be distributed to each district in accordance with this article from the public school foundation program account shall be determined by subtracting the sum of the district revenues computed in accordance with W.S. 21-13-310 from the total amount of the foundation program computed in accordance with W.S. 21-13-309.

**Fact:** If the foundation account falls short, every guarantee is cut by a uniform percentage

> (a) To preserve the integrity of the foundation account for the biennium and so that payments can be made during the full school year for each year of the biennium, if it appears to the state superintendent that the income available to the foundation account is not sufficient to meet the payments as provided by law: (i) The state superintendent shall determine a uniform percentage by which the amount guaranteed to each district under W.S. 21-13-309 shall be reduced so that available revenues in the foundation account for that school year are as nearly as possible equal to the amount necessary to fund payments to districts under W.S. 21-13-313; and

### A17. 2026 Senate File 81, enrolled: teacher salary schedules and appropriation (sections not codified)

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2026 Budget Session; became law without signature (A19)
- URL: https://wyoleg.gov/2026/Enroll/SF0081.pdf
- Accessed: 2026-12-31
- Pinpoint: Enrolled Act 56, 2026 Wyo. Sess. Laws ch. 82, sections 6, 7, 8
- File: m-sf81-enrolled.txt

**Fact:** Teacher salary schedules, school years 2026-27 through 2028-29

> Section 6. (a) Notwithstanding any other law, for school years 2026-2027 through 2028-2029, each school district shall establish a teacher salary schedule, including pay tables, experience steps and educational lanes, that ensures that teacher salaries paid by the school district are equal to the greater of: (i) The average teacher salary for each school district as calculated pursuant to W.S. 21-13-309.1; or (ii) Up to one hundred ten percent (110%) of the average teacher salary paid by the district for the preceding school year.

**Fact:** Appropriation of $275,065,955 from the foundation account

> Section 7. Two hundred seventy-five million sixty- five thousand nine hundred fifty-five dollars ($275,065,955.00)

**Fact:** Effective July 1, 2026; sections 5, 6 and 8 immediately

> Section 8. (a) Except as provided in subsection (b) of this section, this act is effective July 1, 2026. (b) Sections 5, 6 and 8 are effective immediately upon completion of all acts necessary for a bill to become law as provided by Article 4, Section 8 of the Wyoming Constitution.

### A18. LSO, The Wyoming School Foundation Program: A Brief Review

- Type: agency document
- Issuing body: Wyoming Legislative Service Office
- Date: April 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/SFPBriefReview.pdf
- Accessed: 2026-12-31
- Pinpoint: pp. 2, 3, 7, 10, 13, 15
- File: m-sfp-brief-2026.txt

**Fact:** New formula effective 2026-27

> During the 2026 Budget Session, the Legislature recalibrated the K-12 funding model's formula. The new K-12 funding model formula is effective beginning school year 2026-27.

**Fact:** Guarantee is paid from district revenue plus state entitlement; excess is recaptured

> The "guarantee" amount is paid through a combination of school district revenues and State "entitlement" payments and is derived primarily through the K-12 funding model's formula set out in W.S. 21-13-309 and 21-13- 309.1. School district revenues exceeding the "guarantee" are "recaptured" and remitted to the State by a school district. Funding outside the K-12 funding model is also paid by the State to a school district.

**Fact:** Model funds do not dictate spending

> To expand, the K-12 funding model determines the majority of the School Foundation Program funding made available to a district, but it does not entirely determine how that funding is spent or allocated. School districts also receive further instructional and operational resources outside of the K-12 funding model making up the remaining amount of funding for the School Foundation Program.

**Fact:** Student count used

> ADM used for funding components based upon the greater of the two-year average of the district’s ADM counts completed at the end of the two immediately preceding school years or the district’s ADM for the previous school year, whichever is greater.

### A19. LSO memo, 2026 K-12 School Finance and Capital Construction Summary

- Type: agency document
- Issuing body: Wyoming Legislative Service Office
- Date: March 11, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/20260311_K-12SchoolFinanceEndofSessionSummary_FINAL.pdf
- Accessed: 2026-12-31
- Pinpoint: pp. 1-2, 4-5
- File: m-lso-eos-2026.txt
- Note: All dollar figures are estimates.

**Fact:** Act number and Governor

> The Wyoming Legislature enacted 2026 Senate File 81, K-12 public school finance-2 (2026 Wyo. Sess. Laws, Ch. 82), implementing the 2025 cost of education study, as modified by the Legislature, which recalibrates the Wyoming education resource block grant model (K-12 funding model) beginning school year (SY) 2026-27. The Governor allowed the legislation to go into law without his signature, as detailed in his March 9, 2026 letter.

**Fact:** Estimated increase of $114.1 million; $1.95 billion total; $22,626 per student

> The recalibrated K-12 funding model increases SY 2026-27 funding by approximately $114.1 million (8.6 percent). (See Appendix A.) Total School Foundation Program funding made available by the Wyoming Legislature to Wyoming school districts in SY 2026-27 will total an estimated $1.95 billion and equate to an estimated $22,626 in per student funding.

**Fact:** Main changes

> Notable changes to the recalibrated K-12 funding model include: (i) increasing model salaries for teachers by an estimated 20.7 percent ($76,579); (ii) increasing instructional resources2 by an estimated $123.1 million and 260 teacher positions; (iii) providing a minimum of 17 teachers for each school district; (iv) allocating counselor positions for elementary schools; (v) resourcing school nurses as a standalone component; (vi) smoothing transitions for school level staffing resources; (vii) basing average daily membership on the greater of the two-year average or the prior year; and (viii) allocating health insurance funding based on the actual employees participating in a school district's health insurance plan.

**Fact:** Estimated guarantee before reimbursements

> Foundation Program Guarantee before Other Funding and Reimbursements 11,966.97 $1,234,198,094 12,168.32 $1,329,139,963 201.35 $94,941,869

### A20. WDE, 2026 Recalibration: preliminary questions and answers

- Type: agency document
- Issuing body: Wyoming Department of Education
- Date: entries dated May 11 to July 24, 2026
- URL: https://edu.wyoming.gov/transparency/2026-recalibration/
- Accessed: 2026-12-31
- Pinpoint: General, Section 6, Retirement, Health Insurance and Restricted Instructional Resources FAQs
- File: m-wde-recal.txt
- Note: The department says the answers are preliminary, not formal policy or rule.

**Fact:** Status of the answers

> This information is being provided solely as early guidance to assist districts in understanding the ways that this bill may affect their operations when it becomes effective on July 1, 2026.

**Fact:** Teacher baseline salary $68,277

> The baseline state average salary for teachers in the K-12 funding model is $68,277. This number is established by using 85% of the projected average salary ($89,250 x 85% = $75,863) for other professional and technical workers in Wyoming contained in the 2025 cost of education study and then “rebased” by the lowest 2025 Hedonic Wage index, which is 0.90 ($75,863 x 0.90 = $68,277). The baseline state average salary for teachers, $68,277, is then further adjusted by a district-specific Regional Cost Adjustment to determine each district’s average teacher salary.

**Fact:** Section 6 applies to base salary only

> Only base salary.

**Fact:** Retirement moves entirely outside the block grant

> Retirement funding is moving entirely outside the block grant model in FY27. The Wyoming Retirement System is increasing the employer contribution by 0.251% beginning July 1, 2026, to 15.191%, and the employee share will be increased by 0.249%. Prior to SY 2026-27, 12.69% was allocated through the block grant, and 2.25% reimbursed outside the block grant. The full 15.191% will be reimbursed for eligible employees, including special education and transportation positions, and will be funded outside the block grant.

**Fact:** Health insurance adjustments begin FY 2027

> No. Districts will not be required to return unused funds in FY26. Adjustments will begin in FY27.

**Fact:** Only listed staffing categories get health insurance funding

> Yes, only staffing categories named within the model are included. Paraprofessionals and instructional aides are included as they are explicitly mentioned in 21-13-309.1.

### A21. WDE, School Foundation page and "Understanding the School District Budget" slides

- Type: agency document
- Issuing body: Wyoming Department of Education
- Date: slides May 2026; page undated
- URL: https://edu.wyoming.gov/transparency/school-foundation-2/ and https://edu.wyoming.gov/wp-content/uploads/2026/05/Funding-Facts-.pdf
- Accessed: 2026-12-31
- Pinpoint: page; slides 3, 9, 12
- File: m-wde-funding-facts.txt

**Fact:** The basket and the two steps

> The basket legally defines what must be provided at all schools in Wyoming. ● Step 1: Define the educational program every student must receive. ● Step 2: Determine the cost of providing that program.

**Fact:** Department slides on board discretion (made after enactment; does not mention the instructional limit)

> "Wyoming uses a 'Block Grant' model. The state calculates how much a district needs based on many formulas—like one teacher for every 16 students in K-3. However, once the district gets that 'block' of money, the local School Board has the power to decide how to spend it. They might choose to spend more on a robust art program and less on something else. The state provides the funding; the local board provides the priorities."

**Fact:** Estimated 2026-27 guarantee $1,434,212,930

> Estimated FY 2026-27 Guarantee = $1,434,212,930

- File: m-wde-sf.txt

**Fact:** Department definition of the guarantee

> The Wyoming School Foundation Program provides a guaranteed level of funding to every Wyoming public school district. This “guarantee” is a block grant and is based on a number of factors, the most important of which is the number of students enrolled in membership in the district in the prior year.

### A22. LSO, K-12 Education Resource Block Grant Model Comparisons (old law against the committee proposal)

- Type: agency document
- Issuing body: Wyoming Legislative Service Office
- Date: January 22-23, 2026
- URL: https://wyoleg.gov/InterimCommittee/2026/SSR-2026012206-01_20260109_ERBGMComparisons_FINAL-Updated.pdf
- Accessed: 2026-12-31
- Pinpoint: pp. 3, 7-11, 13, 15
- File: m-lso-erbgm.txt
- Note: "Current Law" means the model in force through 2025-26. The "Select Committee" column is a proposal, not the enacted act. Use this source only for old figures.

**Fact:** Old class sizes: 16 elementary, 21 middle and high

> 2) *Elementary Core Teachers / Class Size 1.0 FTE per 16 Elementary ADM Grades K-3: 1.0 FTE per 15 Elementary ADM Grades 4-5/6: 1.0 FTE per 25 Elementary ADM 3) *Secondary Core Teachers / Class Size 1.0 FTE per 21 Middle and High School ADM 1.0 FTE per 25 Middle and High School ADM

**Fact:** Old career and technical weight 29 percent divided by 21

> 5) *Additional CTE Teachers Student Level Weight of 29% for CTE Students in Grades 9-12 Weighted CTE Student Divided by High School Class Size of 21 Student Level Weight of 34% for CTE Students in Grades 9-12 Weighted CTE Student Divided by High School Class Size of 25

**Fact:** Old minimum teachers: 6, 8, 10 above 49 ADM; 1 per 7 ADM in small schools

> 6) Minimum Teachers (If Core, Elective / Specialist, and Additional CTE Teachers for schools with ADM greater than 50 are less than Minimum) School ADM Greater than 49 Elementary School: 6 Teachers Middle School: 8 Teachers High School: 10 Teachers Each Grade Band Alternative or Small School / Grade Band ADM 49 or Less 1 Teacher for Every 7 ADM Small School District 243 ADM or Less Each school with a student enrolled in each grade Elementary School: 1.2 Teachers Middle school: 1.33 Teachers, High School: 1.33 Teachers 16.51 teachers for K-12 school with a student in each grade. School ADM Greater than 50 Elementary School: 6 Teachers Middle School: 7 Teachers High School: 9 Teachers Highest Grade Band Level School ADM 50 or Less

**Fact:** Old facilitator ratio 0.45

> 7) *Instructional Facilitators / Coaches 0.45 FTE per 288 Elementary ADM 0.45 FTE per 315 Middle / High School ADM 1.5 FTE per 330 Elementary ADM 1.5 FTE per 315 Middle / High School ADM Minimum of 1.0 FTE per District

**Fact:** Old substitute rate

> Daily average salary equal to $118.26 plus 7.65% for social security and Medicare benefits ($127.31).

**Fact:** Old per-student amounts: gifted $61.26, materials $291.89

> 15) Gifted and Talented Students $61.26 per ADM $25.00 per ADM, not subject an ECA 16) Intensive Professional Development $191.43 per ADM $191.43 per ADM 17) Instructional and Library Materials $291.89 per ADM $300.00 per ADM

**Fact:** Old central office nonpersonnel $556.27

> 23) Central Office Non-personnel Resources $556.27 per ADM $606.00 per ADM

**Fact:** Estimated 2026-27 average salary under old law and under the proposal (teacher: $63,564 old)

> Teacher $70,785 $63,564 $7,221 11.36%

### A23. LSO, School Foundation Program Flow Chart (old model)

- Type: agency document
- Issuing body: Wyoming Legislative Service Office
- Date: March 2025
- URL: https://wyoleg.gov/docs/SchoolFinance/20250320_SchoolFoundationProgramFlowChart_FINAL.pdf
- Accessed: 2026-12-31
- Pinpoint: pp. 4-9 of the chart
- File: m-lso-flow-2025.txt
- Note: Superseded from 2026-27.

**Fact:** Old student count: greater of 3-year average or prior year

> ADM used for funding components at each school computed based upon the greater of the average of the district’s ADM counts completed at the end of the three immediately preceding school years or the district’s ADM for the previous school year, whichever is greater.

**Fact:** Old retirement split

> * Retirement provided as follows: 12.69% of salary within the funding model (7.12% employer share and 5.57% employee share) and reimbursed 2.25% employer share based on actual expenditures reported to the Wyoming Department of Education.

**Fact:** Old regional cost rule: greater of 2005 index, cost-of-living index or 100

> The RCA is applied, by district, to all FTE positions Greater of the 2005 HWI, WCLI, or minimum of 100

### A24. 2025 recalibration cost of education study, final report

- Type: secondary
- Issuing body: Picus Odden & Associates, consultants to the Wyoming Legislature
- Date: February 6, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WYEBReport.pdf
- Accessed: 2026-12-31
- Pinpoint: report pp. 1-2, 7-8, 88; appendix pp. A-3 to A-4; report p. 170
- File: m-wyeb-report.txt
- Note: Labelled secondary: consultants' recommendations. The legislature modified them (A2). "EB" means evidence-based.

**Fact:** The study updates the evidence-based (EB) model that underlies the Wyoming model

> The purpose of this document is to provide the Wyoming Legislature with an update of the Evidence-Based Model that is the basis of the Wyoming Funding Model, as part of the 2025 recalibration effort.

**Fact:** Legislature defines, costs and funds the basket

> The Wyoming Legislature’s obligation is to define a “proper” education, commonly referred to as the educational basket of goods and services; estimate the cost of that basket; and fund the cost required to deliver the basket to all public-school students across Wyoming.

**Fact:** Names: EB Model is the consultants'; Wyoming Funding Model is what the legislature adopted

> To avoid confusion throughout this document, the Evidence-Based Model will be referred to as the EB Model. The model adopted by the Legislature and utilized to distribute funds to school districts will be referred to as the Wyoming Funding Model.

**Fact:** Consultants' earlier recalibrations

> Picus Odden & Associates have served as consultants to the Wyoming Legislature for recalibrations conducted in 2005, 2010, 2015 and 2020.

**Fact:** Study footnote: EB model held compliant in 2008

> The EB Model was found to be constitutionally compliant by the Wyoming Supreme Court in 2008. See State v. Campbell County School District, 2008 WY 2, 181 P.3d 43 (Wyo. 2008) (Campbell IV).

**Fact:** Old student count and at-risk definition

> ADM used in the Wyoming Funding Model is defined as the greater of the district's prior year or the three-year average. At-risk students are defined as the unduplicated count of ELL students, free and reduced lunch eligible students in grades K-12, and mobile students in grades 6-12.

**Fact:** Prototypes used before 2026-27

> In Wyoming the current school size prototypes used in the model are: ● Elementary Schools: 288 students ● Middle Schools: 315 students ● High Schools: 630 students

**Fact:** Illinois: the only comparison sentence on Illinois's model

> Illinois. Illinois adopted the EB Model in 2017 but has not fully funded it. They have identified per pupil amounts by building type: $135 for elementary, $269 for middle, and $926 for high school.

**Fact:** Study's recommended teacher salary of $70,560 and the $89,250 comparison wage

> A days-of-work adjustment of the salaries for professional and technical workers in Wyoming produces an average salary of $70,560 in 2025/26. This is based on 185 annual days of work for teachers, 234 annual days of work for professional and technical workers, resulting in a days-of-work adjustment of 79 percent. Annual wages of professional and technical workers are projected to be $89,250 in May 2026, assuming a 3 percent growth rate.

**Fact:** Panel participants on the block grant (stakeholder views)

> Key Takeaway: Panelists reported that the flexibility of the block grant is integral to the success of the funding model, allowing each district to serve the unique needs of their communities. Panelists fear the increased usage of categorical funding will harm this flexibility.

### A25. State v. Wyoming Education Association, 2026 WY 99: description of the model

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: September 17, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf
- Accessed: 2026-12-31
- Pinpoint: paragraphs 26, 27, 29
- File: m-c-wea-2026.txt
- Note: Describes the model as litigated (before the 2026 act). Holdings are in part C.

**Fact:** Resource cost model: resources times prices

> The LM is a resource cost model. Under the model, the legislature starts “with the end first,” by identifying the goal, outcome, or target.

**Fact:** Prototype resources multiplied by costs

> The LM identifies the number of resources necessary for a prototypical school to accomplish the goal and multiplies that number by reasonable estimates of the costs of those resources.

**Fact:** Salaries are 80 to 85 percent

> Personnel salaries make up 80 to 85 percent of total school funding.

**Fact:** District discretion over block grant money

> The foundation program guarantee is provided to the districts through block grant funding. Wyo. Stat. Ann. § 21-13-306 (public school foundation program); Wyo. Stat. Ann. § 21-13-309 (block grant). Each district has discretion to use its block grant funding as it sees fit and can reallocate funds for a particular LM component to other district needs.

### A26. Select Committee on School Finance Recalibration, summary of proceedings

- Type: agency document
- Issuing body: Wyoming Legislative Service Office
- Date: October 21, 2026
- URL: https://wyoleg.gov/InterimCommittee/2026/SSR-20261021830MeetingMinutes.pdf
- Accessed: 2026-12-31
- Pinpoint: p. 3
- File: m-ssr-20261021830.txt

**Fact:** Recommended 2027-28 adjustment of 3.892 percent for education materials

> He stated the Joint Education Committee and Joint Appropriations Committee had recommended a 3.892 percent increase for education materials component of the education resource block grant model, which, if enacted, would further increase student activities funding.

## A: Not found

- **Enacted 2026-27 model workbook** and therefore each district's rebased regional cost index, cost-of-living difference, authorized square footage, acreage, health insurance participants and 2024-25 utility spending. Tried the saved LSO memo, guide, district estimates and study (searches for "hedonic", "rebased", "RCA"). The study's maps show the 2025-26 index only (100 to 170).
- **Codified pre-2026 text of W.S. 21-13-309.** Old figures come from A22 and A23; the enrolled act runs struck and new words together.
- **A source comparing Wyoming's model with Illinois's as a whole.** The study only says Illinois adopted the EB model in 2017 (A24); searched "Illinois" throughout. Nothing opened here compares Wyoming with Texas.
- **Distance education grant and innovative program grant rates.** Only named in the LSO guide (p. 15, W.S. 21-2-202(a)(xxxi), 21-22-107); not opened.
- **Rules (WDE chapter 8)** for ADM, FTE and mobile students: rules.wyo.gov not requested.

## A: Needed from the owner

- Department payment models (enacted 2026-27 workbook), linked from https://edu.wyoming.gov/transparency/school-foundation-2/ under "Statewide Payment Models" (hosted on drive.google.com, closed to scripts).
- LSO school finance page, for the preliminary enacted model the March 11 memo mentions: https://www.wyoleg.gov/stateFinances/SchoolFinance (address as printed in the study; claims.md says the model is no longer listed).

## A: Conflicts

1. **When inflation adjustment may start.** W.S. 21-13-309(o) (A11): "The adjustment under this subsection shall not be applied until the expiration of the school year immediately following the first school year of application of the recalibrated model". Read literally, with 2026-27 first, that is after 2027-28. The Select Committee minutes of October 21, 2026 report that education committees recommended an adjustment for school year 2027-28 (quoted below). A later act can override; confirm before writing.
2. **Teacher salary figures.** Statute $75,863 (A9); department baseline $68,277 after the 0.90 index (A20); LSO memo "increasing model salaries for teachers by an estimated 20.7 percent ($76,579)" (A19, apparently a statewide average after regional adjustment, the memo does not say); committee-proposal average $70,785 (A22, not enacted).
3. **Discretion.** A21 and A25 describe full discretion; A12 limits instructional position money from 2026-27.
4. **Guarantee estimate.** LSO $1,329,139,963 before reimbursements (A19); WDE slides $1,434,212,930 (A21). Neither states that they use the same definition.
5. **"260 teacher positions".** The memo (A19) counts "instructional resources"; its appendix A shows classroom teachers falling by 747.95 and all instructional resources rising by 259.50.

## Part B. Revenue, history and other topics

Gathered 2026-12-31. Current year: FY 2027 (school year 2026-27). Statutes are as compiled after the 2026 session. Figures are marked by stage. LM = legislative model; EB = evidence-based; ECA = external cost adjustment; SFP = School Foundation Program account.

## B: 1. Levies and assessment

### B1. W.S. 21-13-102, district 25 mills and recapture

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title21.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 21-13-102(a), (b), (e)
- File: m-title21.txt

**Fact:** 25 mills in a unified district.

> (i) In a unified school district: (A) Twenty-five (25) mills shall be levied for combined elementary, junior high and high school purposes.

**Fact:** Recapture: revenues above the guarantee by more than 300 percent, 50 percent rebated by January 15.

> (i) A school district whose revenues from the sources provided by W.S. 21-13-310 exceed the foundation program costs determined under W.S. 21-13-309 by more than three hundred percent (300%), as estimated to the districts on or before August 15 and as subsequently certified to the districts on or before March 1 of the current fiscal year under subsection (e) of this section, shall rebate fifty percent (50%) of the excess revenues to the department of education by January 15 of the applicable school year. The balance of the excess revenues shall be rebated to the department on or before June 25 of that school year;

**Fact:** Recapture at 300 percent or less: 40 percent by January 15, balance June 25.

> (ii) A school district whose revenues specified under W.S. 21-13-310 for any school year exceed the foundation program costs determined under W.S. 21-13-309 by three hundred percent (300%) or less, as estimated and certified under subsection (e) of this section, shall rebate forty percent (40%) of the excess revenues to the department by January 15 of the applicable school year. The balance of the excess revenues shall be rebated to the department on or before June 25 of the applicable school year;

**Fact:** Recaptured money goes to the foundation account.

> (iii) Amounts rebated under paragraphs (i) and (ii) of this subsection shall be credited to the public school foundation program account defined in W.S. 21-13-101(a)(ix).

**Fact:** Estimate by September 1, certification by May 31.

> (e) Annually on or before September 1 the department shall notify each district subject to recapture of the estimated amount due to the state during the current fiscal year, using data from the previous school year. Upon receipt of the state assessed values by school districts, and not later than May 31 of the current fiscal year, the department shall certify to each district subject to recapture the amount of recapture for the fiscal year to be remitted to the state.

### B2. W.S. 21-13-201 and 21-13-303, county 6 mills and state 12 mills

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title21.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 21-13-201(a), (b); 21-13-303(a), (c)
- File: m-title21.txt

**Fact:** County levy of 6 mills.

> (a) Pursuant to article XV, section 17 of the constitution of the state of Wyoming, there shall be levied each year, by the county commissioners in each county in the state, a tax of six (6) mills on the dollar of assessed valuation of the property within the county for the support and maintenance of the public schools.

**Fact:** Split among the county's districts by prior-year average daily membership (ADM).

> The computation of the distribution of the countywide six (6) mill levy shall be made by the department of education on the basis of the average daily membership (ADM) for the previous year.

**Fact:** State levy of 12 mills.

> (a) For the support of the public elementary and secondary schools of the state, there shall be assessed and levied each year a state tax of twelve (12) mills on the dollar of the

**Fact:** The 12 mills can be reduced when the general fund balance is high.

> (c) Between July 1 and July 10 of each year the state auditor and the state treasurer shall determine if the unobligated average daily general fund balance over the preceding fiscal year exceeds twenty percent (20%) of the amount of the general fund appropriations for the present biennium. If the unobligated average daily general fund balance exceeds twenty percent (20%) of the amount appropriated, the excess is appropriated and shall be transferred into the public school foundation program account as soon as possible.

### B3. W.S. 39-11-101(a)(xvii), assessment ratios

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title39.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 39-11-101(a)(xvii)
- File: m-title39.txt

The same three ratios are repeated at W.S. 39-13-103(b)(iii).

**Fact:** Taxable value: 100 percent for mineral production, 11.5 percent industrial, 9.5 percent all other.

> (xvii) "Taxable value" means a percent of the fair market value of property in a particular class as follows: (A) Gross product of minerals and mine products, one hundred percent (100%); (B) Property used for industrial purposes, eleven and one-half percent (11.5%); (C) All other property, real and personal, including property valued and assessed under W.S. 39-13-102(m)(vi) and (ix), nine and one-half percent (9.5%).

### B4. W.S. 39-13-104(d), school district levies, including voter-approved and local ones

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title39.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 39-13-104(a)(iv), (d)
- File: m-title39.txt

**Fact:** State school levy capped at 12 mills.

> (iv) Not to exceed twelve (12) mills for school purposes as certified by the board as provided by W.S. 21-13-303.

**Fact:** Every school district levy: the 21-13-102 mills, up to 2.5 mills vocational and adult education, 1 mill recreation, debt service, building fund.

> (d) There shall be annually levied and assessed upon the taxable value of property within the limits of Wyoming school districts the following school taxes when applicable: (i) Not to exceed the number of mills provided by W.S. 21-13-102; (ii) Not to exceed two and one-half (2 1/2) mills for vocational and adult education as provided by W.S. 21-12-103; (iii) Not to exceed one (1) mill for recreation purposes as provided by W.S. 18-9-201; (iv) The number of mills necessary for the payment of the school district debt plus interest thereon not to exceed the limitation prescribed by article 16, section 5, Wyoming constitution; (v) The number of mills necessary for a school building fund as provided by W.S. 21-13-501 through 21-13-503.

### B5. W.S. 21-20-109 and 21-12-104, other local school levies

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title21.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 21-20-109(a); 21-12-104(a)
- File: m-title21.txt

W.S. 21-20-110 (up to 2 more mills for post-secondary programs, by election) is in the same file.

**Fact:** Cooperative educational services levy of up to 1/2 mill, no election.

> (a) For the purpose of maintaining programs offered by a board of cooperative educational services, the school districts comprising the board may levy a special school district tax not to exceed one-half (1/2) mill on the assessed value of the member districts. The vote of the electors within the member districts shall not be required for the tax levy.

**Fact:** Adult education levy requires an election.

> (a) The election shall be conducted under the law governing school elections and on an election date authorized under W.S. 22-21-103. The ballot shall state the proposition to be voted upon, the amount of the proposed special levy and shall contain a form for voting substantially as follows: "Shall an additional special tax of not to exceed .... mills be levied for the purpose of maintaining a program of adult education?"

## B: 2. Recapture cap and its removal (coordinator lead 1)

### B6. Senate Joint Resolution 1 of 2006, amending art. 15, sec. 17

- Type: bill
- Issuing body: Wyoming Legislature
- Date: 2006 Budget Session
- URL: https://wyoleg.gov/2006/Enroll/SJ0001.pdf (accessed 2026-12-31)
- Pinpoint: Enrolled Joint Resolution No. 1, secs. 1-2
- File: b-sj1-2006.txt

Checked on the page image: in Section 1 the words "of not more than three-fourths" are struck through (the text extract loses the strike, so it is not quoted).

**Fact:** The statement printed with the ballot question: the amendment repeals the limit on recapture.

> The Wyoming Supreme Court has held that school funding must be equalized among all school districts in the state. The adoption of this amendment would repeal the current limitation on the amount of property tax revenues that may be redistributed by the state through the School Foundation Program Account from school districts with greater property tax revenues to other school districts in the state.

### B7. LSO Research Memo 06 RM 054RR, 2006 constitutional amendments

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: October 12, 2006 (before the election)
- URL: https://wyoleg.gov/LSOResearch/2006/06RM054RR.pdf (accessed 2026-12-31)
- Pinpoint: Constitutional Amendment B, pages 2-3
- File: b-06rm054.txt

**Fact:** The measure was Constitutional Amendment B; the old limit was 75 percent of the excess.

> • Current constitutional provisions limit the amount of school district tax revenues which may be recaptured by the state and redistributed to school districts through the School Foundation Program (SFP). • The constitutional limitation is at 75 percent of the excess (a separate computation based upon the district's assessed valuation per ADM (average daily membership) compared to the statewide average). • The proposed constitutional amendment eliminates this limitation, which would allow all "excess" to be recaptured and redistributed to school districts.

**Fact:** Origin of the limit.

> This aspect of the constitutional provision originated from early 1980 education reform legislation enacted to address wealth neutrality concerns of the Supreme Court expressed in the 1980 Washakie decision (a system of school finance must be a function of the wealth of the state as a whole), and was included in the reform package to enable adoption of recapture legislation.

**Fact:** A 2004 version got more yes than no votes but not a majority of all votes cast.

> A similar amendment was offered on the 2004 General Election ballot as 2004 Amendment A. In 2004, the amendment received 122,038 votes in favor and 96,762 votes against. However, in order to be adopted, a constitutional amendment must receive a majority of the total votes cast in the election. The total votes cast was 245,789, according to the Secretary of State's Office. Thus, although Amendment A received 25,276 more votes in favor of the amendment than votes against the amendment, it fell short of a majority of the total votes cast.

**Fact:** Recapture money returned to districts under the cap before repeal.

> In School Year 2005-2006, $51.4 million was rebated under the 75% constitutional limit to five recapture school districts. Preliminary estimates for School Year 2006-2007 indicate six recapture districts will receive $73.7 million in rebates.

### B8. Wyoming Constitution art. 15, sec. 17 (current)

- Type: statute
- Issuing body: State of Wyoming
- Date: current compilation
- URL: https://wyoleg.gov/statutes/compress/title97.pdf (accessed 2026-12-31)
- Pinpoint: art. 15, sec. 17
- File: m-title97.txt

**Fact:** The current text allows redistribution of "any revenue".

> The legislature may also provide for the distribution among one (1) or more school districts of any revenue from the special school district property tax in excess of a state average yield, which shall be calculated each year, per average daily membership.

### B9. 2008 Senate Enrolled Act 36 (SF0054), 2008 Wyo. Sess. Laws ch. 94, rebated recapture

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2008 Budget Session
- URL: https://wyoleg.gov/2008/Enroll/SF0054.pdf (accessed 2026-12-31)
- Pinpoint: secs. 2, 3(a)-(b); chapter number from 2008 Session Laws index
- File: b-sf54-2008.txt

Chapter number: the 2008 Session Laws (https://wyoleg.gov/2008/Session%20Laws.pdf, raw copy dl/b/sl2008.pdf) lists "SF0054 94 School finance-rebated recapture." W.S. 21-13-102 shows "(c) Repealed By Laws 2008, Ch. 94, § 2." The 2006 general election vote count was not obtained.

**Fact:** Repeals the statutory cap, W.S. 21-13-102(c).

> Section 2. W.S. 21-13-102(c) and 2006 Wyoming Session Laws, Chapter 37, Section 6(b) are repealed.

**Fact:** The 2006 amendment was adopted, certified and proclaimed, and had already superseded the cap statute.

> (a) By adopting this act, the legislature clarifies application of the 2006 amendment to Article 15, Section 17 of the Wyoming Constitution, as adopted by the Wyoming electorate, certified by the state canvassing board and proclaimed adopted by the governor in accordance with W.S. 22-20-108. It is the understanding and intent of the legislature that at the time the 2006 amendment to Wyoming Constitution, Article 15, Section 17 was certified and proclaimed adopted, W.S. 21-13-102(c), 2006 Wyoming Session Laws, Chapter 37, Section 6(b) and the provision within W.S. 21-13-313(g) repealed by section 1 of this act were all superseded and effectively repealed by such adoption.

**Fact:** Full recapture applies from school year 2006-07.

> sections 1 and 2 of this act apply to school district revenues for school year 2006-2007 and each school year thereafter.

## B: 3. Property tax changes, 2024 to 2026

### B10. 2024 House Enrolled Act 54 (HB0045), 4 percent cap on residential assessed value

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2024 Budget Session
- URL: https://wyoleg.gov/2024/Enroll/HB0045.pdf (accessed 2026-12-31)
- Pinpoint: sec. 1, W.S. 39-11-105(a)(xliii)-(xliv)
- File: b-hb45-2024.txt

**Fact:** Title of the act.

> AN ACT relating to taxation; establishing a property tax exemption for single family residential structures based on the prior year assessed value;

### B11. Digest, 2024 HB0045

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: 2024
- URL: https://wyoleg.gov/2024/Digest/HB0045.pdf (accessed 2026-12-31)
- Pinpoint: last page
- File: b-d-hb45-2024.txt

**Fact:** Session law chapter.

> Chapter No. 107 Session Laws of Wyoming 2024

### B12. W.S. 39-11-105(a)(xliii) and (xliv), the cap as codified

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title39.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 39-11-105(a)(xliii)(A), (xliv)(A)
- File: m-title39.txt

**Fact:** House: assessed value above last year's plus 4 percent is exempt.

> (A) Subject to subparagraph (B) of this paragraph, the amount of the exemption under this paragraph shall be any assessed value of the single family residential structure that is in excess of the prior year assessed value less any exemption authorized under this paragraph in the prior year, plus four percent (4%);

**Fact:** Land: same rule.

> (A) Subject to subparagraph (B) of this paragraph, the amount of the exemption under this paragraph shall be any assessed value of improved land associated with a residential structure that is in excess of the prior year assessed value less any exemption authorized under this paragraph in the prior year, plus four percent (4%);

### B13. WyoFile, "Court nullifies 4% limit on Wyoming property tax increases"

- Type: secondary
- Issuing body: WyoFile (Angus M. Thuermer Jr.)
- Date: December 30, 2026
- URL: https://wyofile.com/court-nullifies-4-limit-on-wyoming-property-tax-increases-upending-levies-statewide/ (accessed 2026-12-31)
- Pinpoint: paragraphs 1-3; appeal paragraph
- File: c-wyofile-4pct.txt

Saved by part C. The ruling itself was not opened.

**Fact:** A district judge ruled the cap unconstitutional on December 29, 2026.

> Wyoming’s 4% limit on residential property assessment and tax increases is unconstitutional, a judge ruled Tuesday, upending county property tax programs statewide. A 17-page ruling by Laramie County District Judge Nathaniel Hibben concluded that the 2024 law arising from House Bill 45, “Property tax exemption-residential structures and land,” clashed with the requirement “that residential property be uniformly valued at its full value and assessed at a uniform rate.”

**Fact:** Appeal expected.

> involved parties indicated that any ruling would likely be appealed

### B14. 2024 Senate Enrolled Act 70 (SF0054), homeowner exemption, VETOED

- Type: bill
- Issuing body: Wyoming Legislature
- Date: 2024
- URL: https://wyoleg.gov/2024/Digest/SF0054.pdf (accessed 2026-12-31)
- Pinpoint: last page
- File: b-d-sf54.txt

Do not say Wyoming enacted a 25 percent homeowner exemption in 2024. W.S. 39-11-105(a)(xliii) now holds the 4 percent cap from HB0045.

**Fact:** The 2024 25 percent homeowner exemption with state backfill did not become law.

> Governor Vetoed SEA No. 0070

### B15. 2025 Senate Enrolled Act 60 (SF0069), 25 percent homeowner exemption

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2025 General Session; 2025 Wyo. Sess. Laws ch. 106
- URL: https://wyoleg.gov/2025/Enroll/SF0069.pdf (accessed 2026-12-31)
- Pinpoint: secs. 1-3
- File: b-sf69-2025.txt

The enrolled act has three sections and no appropriation to replace lost revenue. Now W.S. 39-11-105(a)(xlvi).

**Fact:** 25 percent of the first $1,000,000 of a home and its land.

> (A) The amount of the exemption under this paragraph shall be twenty‑five percent (25%) of the fair market value of a single family residential structure and the associated improved land, provided that the exemption shall only apply to the first one million dollars ($1,000,000.00) of the fair market value of the single family residential structure and associated improved land.

**Fact:** First applies to tax year 2025.

> Section 2. The exemption provided by this act shall first apply to the tax year beginning January 1, 2025.

### B16. LSO summary, 2025 SF0069

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: 2025
- URL: https://wyoleg.gov/2025/Summaries/SF0069.pdf (accessed 2026-12-31)
- Pinpoint: header
- File: b-sum-sf69-2025.txt

**Fact:** Chapter number.

> Chapter No.: 106

### B17. Fiscal note, 2025 SF0069 AS INTRODUCED

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: 2025
- URL: https://wyoleg.gov/2025/Fiscal/SF0069.pdf (accessed 2026-12-31)
- Pinpoint: Description of appropriation; Non-administrative impact
- File: b-fn-sf69-2025.txt

**Fact:** How a homeowner exemption reaches schools: the loss falls on the 43 school mills. Figures are for the introduced bill ($2.0 million cap, with backfill), NOT the enacted one.

> The SFP will experience a revenue decrease from the 43 mills supporting K-12 public education, which include the statewide 12 mill levy, the school district 25 mill SF0069 Homeowner property tax exemption. 25LSO-0171, 1.0 levy, and the countywide 6 mill levy.

**Fact:** Introduced-bill estimate of the school share (proposed, FY 2026 and FY 2027).

> Of the estimated total impact, the decreased revenue from the 43 mills supporting the SFP is approximately $89.5 million per year in tax years 2025 and 2026 (FY 2026 and FY 2027).

### B18. WyoFile, "No new property tax cut: Wyoming voters defeat Proposition 1"

- Type: secondary
- Issuing body: WyoFile
- Date: November 2026
- URL: https://wyofile.com/no-new-property-tax-cut-wyoming-voters-defeat-proposition-1/ (accessed 2026-12-31)
- Pinpoint: article body
- File: b-wf-prop1b.txt

Official canvass not obtained: sos.wyo.gov is closed to us.

**Fact:** Proposition 1 (50 percent homeowner exemption, citizen initiative) was defeated.

> Wyoming voters on Tuesday defeated Proposition 1, a sweeping tax relief ballot initiative that opponents warned would devastate budgets for local county governments, special districts and education.

**Fact:** What it would have done.

> Proposition 1 would have exempted 50% of a primary residence’s assessed value from property taxation, resulting in annual property tax revenue decreases estimated at anywhere from $92.6 million to $124.8 million.

**Fact:** The 2025 exemption shrank school revenue (reporter's statement).

> That 25% exemption shrank revenue pools for public education

### B19. 2026 House Enrolled Act 23 (HB0045), long-term homeowner exemption

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2026; 2026 Wyo. Sess. Laws ch. 83
- URL: https://wyoleg.gov/2026/Enroll/HB0045.pdf (accessed 2026-12-31)
- Pinpoint: secs. 2-3
- File: b-hb45-2026.txt, m-title39.txt

**Fact:** Who qualifies and how much (W.S. 39-11-105(a)(xlv)(A), current text).

> (A) For residential real property used as a primary residence, if the owner or their spouse is sixty-five (65) years of age or older and the owner or their spouse has paid residential property tax in Wyoming for twenty-five (25) years or more on any residential property, the amount of the exemption shall be fifty percent (50%) of the fair market value of the residential real property, provided that the exemption shall only apply to the first three million dollars ($3,000,000.00) of the fair market value of the residential real property;

**Fact:** Repeals the sunset (2024 Wyo. Sess. Laws ch. 106, sec. 2); effective July 1, 2026.

> Section 2. 2024 Wyoming Session Laws, Chapter 106, Section 2 is repealed.

**Fact:** Effective date.

> Section 3. This act is effective July 1, 2026.

### B20. Digest, 2026 HB0045

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: 2026
- URL: https://wyoleg.gov/2026/Digest/HB0045.pdf (accessed 2026-12-31)
- Pinpoint: last page
- File: b-d-hb45.txt

**Fact:** Chapter number.

> Chapter No. 83 Session Laws of Wyoming 2026

## B: 4. Local revenue, entitlement, payment dates, reserves, prorating

### B21. W.S. 21-13-310 and 21-13-311, local revenue and the entitlement

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title21.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 21-13-310(a), (xvi); 21-13-311(a)
- File: m-title21.txt

**Fact:** Listed revenues are treated as state revenue.

> the revenues specified under this subsection shall be deemed state revenues and shall be considered in determining the amount to be distributed to each district under W.S. 21-13-311.

**Fact:** Catch-all and exclusions: gifts, bond revenue, building sales, fees.

> (xvi) All other revenues received or collected by the district during the previous school year, but excluding any amount received from private contributions and gifts, excluding any revenues dedicated by law to the payment of bonded indebtedness, and any revenues from the disposition of school buildings and land pursuant to W.S. 21-15-123(f)(vi), and excluding fees or other charges imposed by the district for goods or services, such as rental fees and the price paid for admission into any place for recreation, entertainment or an athletic event.

**Fact:** State payment = guarantee minus district revenues.

> (a) The amount of money which shall be distributed to each district in accordance with this article from the public school foundation program account shall be determined by subtracting the sum of the district revenues computed in accordance with W.S. 21-13-310 from the total amount of the foundation program computed in accordance with W.S. 21-13-309.

### B22. LSO, The Wyoming School Foundation Program: A Brief Review

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: April 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/SFPBriefReview.pdf (accessed 2026-12-31)
- Pinpoint: pages 17-22
- File: m-sfp-brief-2026.txt

**Fact:** 43 school mills: 31 collected by districts, 12 by the state.

> There are 43 mills levies for the purpose of the School Foundation Program operations funding, of which 31 mills are collected by school districts and the remaining 12 mills collected by the State.

**Fact:** Other local revenues excluded include federal revenue and Impact Aid.

> Federal revenue, including federal Impact Aid payments.

**Fact:** Federal mineral royalties.

> Federal Mineral Royalties (FMRs): Revenue generated from federal payments, distributed under federal law, to the state for mining activity within the state.

**Fact:** State royalties on school lands.

> State Royalties on School Lands: One-third of revenue generated from the production or sale of minerals or any depletable resource from state school lands.

**Fact:** Strategic investments account share.

> Strategic Investments and Projects Account (SIPA): An amount equal to 45 percent of the maximum amount which may be credited to the SIPA pursuant to W.S. 9-4- 719(q). (W.S. 9-4-220(b))

**Fact:** Common school land income account.

> Common School Land Income Account: Interest, dividends, and net realized capital gains on the Common School Account within the Permanent Land Fund (CSPLF). The CSLIA also receives revenue from non-depletable activities on common school account lands, including revenue streams such as grazing leases, and oil or coal bonus payments. (W.S. 21-13-301)

**Fact:** Reserve account backstop for investment income.

> Common School Permanent Fund Reserve Account (CSPLF Reserve Account): If investment income is less than the statutory spending policy amount (SPA), the difference is transferred from the CSPLF Reserve Account to the CSLIA to "guarantee" an amount equal to the statutory SPA is available. This only occurs if revenue is available in the CSPLF Reserve Account. (W.S. 9-4-719(f))

**Fact:** Cash flow loans.

> Cash Flow Loans: For cash flow purposes, a loan may be made from the Legislative Stabilization Reserve Account (LSRA) or the CSPLF to the Public School Foundation Program Account, which is then repaid to the LSRA or CSPLF. (W.S. 21-13-316)

**Fact:** Transfer from the stabilization reserve account to restore a $100 million June 30 balance.

> To the extent the balance of the LSRA, is not less than $500 million, a transfer is made from the LSRA to the Public School Foundation Program Account to restore the unobligated, unencumbered balance within the Public School Foundation Program Account to $100 million on June 30 of each fiscal year. (W.S. 9-4-219(b))

**Fact:** The foundation account now also pays for school construction and major maintenance.

> The Public School Foundation Program Account is now also the primary fund responsible for K-12 school district capital construction and major maintenance payments to school districts. Prior to the fiscal year 2025-2026 biennium, the School Capital Construction Account was the primary fund responsible for K-12 school district capital construction and major maintenance funding.

### B23. W.S. 21-13-313, payment dates and cash reserve limit

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title21.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 21-13-313(c), (e), (g)
- File: m-title21.txt

**Fact:** Entitlement schedule.

> (c) Ten percent (10%) of each district's entitlement shall be paid to the district on or before July 15 of each year and subject to any adjustment under subsections (d) and (e) of this section, nine percent (9%) of each district's entitlement shall be paid on or about the fifteenth day of each month through April of each year. The final payment for the balance of each district's entitlement shall be distributed on or before May 15 of each year.

**Fact:** Statutory limit of 20 percent; excess counts as local revenue.

> (e) Not later than January 31 of each fiscal year, and except where a different percentage is otherwise specified in this subsection, the department shall compute the amount by which each district's operating balance and cash reserves at the end of the preceding fiscal year exceed twenty percent (20%) of the total foundation program amount computed under W.S. 21-13- 309, 21-13-309.1, 21-13-321 and 21-13-339 for the preceding fiscal year. Revenues from

**Fact:** 30 percent applies through the fiscal year ending June 30, 2028.

> For the fiscal year ending June 30, 2022 through the fiscal year ending June 30, 2028, the department shall compute the amount by which each district's operating balance and cash reserves at the end of the preceding fiscal year exceed thirty percent (30%) of the total foundation program amount computed under W.S. 21-13-309, 21-13-309.1, 21-13-321 and 21-13-339 for the preceding fiscal year.

**Fact:** Advance payments of up to one-fifth for recapture and low-entitlement districts, repaid by June 15.

> payments from the public school foundation program account in an amount not to exceed one-fifth (1/5) of the foundation program amount computed for that district for that school year in accordance with W.S. 21-13-309.

### B24. W.S. 21-13-312, prorating

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title21.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 21-13-312(a)
- File: m-title21.txt

**Fact:** If account income is short, every guarantee is cut by the same percentage and recapture is adjusted to match.

> (a) To preserve the integrity of the foundation account for the biennium and so that payments can be made during the full school year for each year of the biennium, if it appears to the state superintendent that the income available to the foundation account is not sufficient to meet the payments as provided by law: (i) The state superintendent shall determine a uniform percentage by which the amount guaranteed to each district under W.S. 21-13-309 shall be reduced so that available revenues in the foundation account for that school year are as nearly as possible equal to the amount necessary to fund payments to districts under W.S. 21-13-313; and (ii) The revenue to be rebated by a district under W.S. 21-13-102(b) shall be adjusted based upon the guaranteed amount for that district determined under paragraph (a)(i) of this section.

## B: 5. Mineral wealth and the foundation account: forecast

### B25. Consensus Revenue Estimating Group (CREG), Wyoming State Government Revenue Forecast, October 2026

- Type: agency document
- Issuing body: CREG
- Date: October 2026
- URL: https://wyoleg.gov/budget/CREG/Reports/OctoberCREG2026.pdf (accessed 2026-12-31)
- Pinpoint: cover memo pp. iii-iv; Table XVII; Table 9
- File: b-creg-oct2026.txt

Minerals were about 41 percent of total assessed value for production year 2025 (11,698,832,228 / 28,526,188,025, Atlas arithmetic). This is a share of all assessed value, not an official mineral share of school property tax.

**Fact:** FY 2027-2028 foundation account revenue forecast up $221.9 million (estimated).

> The SFP revenue outlook for the FY 2027-2028 biennium improved by $221.9 million. Revisions to CREG’s forecast and the K-12 funding models are led by a $135.9 million net increase in forecast K-12 school-related ad valorem tax revenues: $83.5 million in additional school district recapture payments and $52.4 million in additional receipts from the statewide 12-mill levy.

**Fact:** Total foundation account revenue: $2,692.6 million (October 2026) against $2,470.7 million (January 2026).

> TOTAL SFP $2,470.7 million $2,692.6 million $221.9 million

**Fact:** CREG does not forecast recapture itself.

> **CREG does not specifically forecast several revenue streams for the SFP including school district recapture payments, vehicle registrations, etc. LSO incorporates those revenues after updating the K-12 funding model checked against the Wyoming Department of Education.

**Fact:** Mineral assessed value is forecast to decline after production year 2026.

> Mineral assessed valuation for production year 2026 is projected to exceed the January 2026 CREG forecast because the higher oil prices discussed previously more than offset forecast declines in the assessed valuations of other minerals. Thereafter, mineral assessed valuation declines throughout the forecast period as oil prices stabilize and the assessed valuations of other minerals continue to weaken.

**Fact:** Table 9, production year 2025 (historical). Columns: oil, gas, coal, trona, other minerals, minerals total, other property, grand total.

> 2025 $5,886,626,890 $2,883,011,593 $2,254,345,492 $518,172,044 $156,676,209 $11,698,832,228 $16,827,355,797 $28,526,188,025

### B26. LSO Fiscal Profile for 2025-26 (2027-28), October 2026 CREG forecast

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: October 30, 2026
- URL: https://wyoleg.gov/budget/fiscal/profile.pdf (accessed 2026-12-31)
- Pinpoint: pages 1 and 4
- File: b-fiscal-profile.txt

**Fact:** School Foundation Program (SFP) account. Columns: 2025-26 at 2026 session; 2025-26 at October CREG; 2027-28 at 2026 session; 2027-28 at October CREG (estimates).

> School Foundation Program (SFP) Beginning Balance 7-1-24 (7-1-26) $522,745,580 $522,745,580 $306,574,471 $410,131,540 Ad Valorem (State 12 mill) and School District Recapture $1,156,173,758 $1,163,479,039 $1,077,115,700 $1,213,200,000 CSLIA Investment Income, Fees, Leases, and Bonuses $725,344,229 $838,195,876 $597,000,000 $619,700,000 Federal Mineral Royalties $401,846,949 $401,297,457 $378,300,000 $408,500,000 State Royalties on School Lands $71,253,615 $76,552,091 $73,000,000 $77,000,000 Other Revenue $129,748,944 $140,530,691 $90,700,000 $110,700,000 Transfers and other adjustments $277,186,798 $431,381,757 $478,000,110 $352,242,177 Net Revenues Available after Transfers $3,284,299,873 $3,574,182,491 $3,000,690,281 $3,191,473,717 Appropriations ($2,977,725,402) ($3,164,050,951) ($2,900,690,281) ($2,901,641,387) Total Balance Available $306,574,471 $410,131,540 $100,000,000 $289,832,330

**Fact:** Foundation program reserve account.

> School Foundation Program Reserve Account (SFPRA) Beginning Balance 7-1-24 (7-1-26) $88,742,176 $88,742,176 $88,742,176 $96,070,434 Net Revenues Available after Transfers $0 $7,328,258 ($88,742,176) ($88,742,176) Appropriations $0 $0 $0 $0 Total Balance Available $88,742,176 $96,070,434 $0 $7,328,258

**Fact:** Permanent mineral trust and common school spending policy reserve accounts.

> PWMTF Spending Policy Reserve Account Beginning Balance 7-1-24 (7-1-26) $698,033,975 $698,033,975 $891,941,529 $1,269,400,034 Net Revenues Available after Transfers $393,307,554 $716,133,940 $54,700,000 $90,100,000 Appropriations ($199,400,000) ($144,767,881) ($496,700,000) ($476,100,000) Total Balance Available $891,941,529 $1,269,400,034 $449,941,529 $883,400,034 CSPLF Spending Policy Reserve Account Beginning Balance 7-1-24 (7-1-26) $550,316,805 $550,316,805 $876,577,273 $1,014,199,537 Net Revenues Available after Transfers $381,960,468 $463,882,732 $58,800,000 $80,500,000 Appropriations ($55,700,000) $0 ($181,600,000) ($174,700,000) Total Balance Available $876,577,273 $1,014,199,537 $753,777,273 $919,999,537

**Fact:** Legislative stabilization reserve account (LSRA).

> Beginning Balance 7-1-24 (7-1-26) $1,869,921,711 $1,869,921,711 $1,626,711,711 $1,747,246,986 Net Revenues Available after Transfers $15,540,000 $168,632,277 ($265,991,869) $22,000,000 Appropriations ($258,750,000) ($291,307,003) ($71,000,000) ($36,000,000) Total Balance Available $1,626,711,711 $1,747,246,986 $1,289,719,842 $1,733,246,986

**Fact:** 2026 session appropriations from the account: construction bill and Senate File 81.

> HB 105 K-12 school facilities appropriations-2 ($39,530,042) ($39,530,042) ($354,187,583) ($354,187,583)

**Fact:** Senate File 81 cost.

> SF 81 K-12 public school finance-2 $0 $0 ($275,065,955) ($275,065,955)

## B: 6. 2027-28 biennium appropriations

### B27. 2026 budget act, Senate Enrolled Act 27 (SF0001), Section 205 and Section 300(d)

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2026 Budget Session; 2026 Wyo. Sess. Laws ch. 44
- URL: https://wyoleg.gov/2026/Enroll/SF0001.pdf (accessed 2026-12-31)
- Pinpoint: Sec. 205; Sec. 300(d)
- File: b-hb1-2026.txt

The saved file is named b-hb1-2026.txt but holds the budget act, SF0001 (the raw download dl/m/hb1-2026.pdf is misnamed). Chapter 44 is from the CREG footnote citing "2026 Wyoming Session Laws, Chapter 44, Section 300(b)". HB0045 was enacted (B19), so the footnote condition is met.

**Fact:** School Foundation Program appropriation, FY 2027-2028 (appropriated, before Senate File 81).

> School Foundation Program 1. 2,187,278,262 S5 2,187,278,262

**Fact:** Court ordered placements and Foundation-Specials.

> Court Ordered Placements 17,183,639 S5 17,183,639 Foundation-Specials 5,765,000 S5 5,765,000 TOTALS 0 0 2,210,226,901 2,210,226,901

**Fact:** Footnote: $21.9 million of it is for entitlement payments, conditional on 2026 HB0045 or SF0039.

> 1. Of this other funds appropriation, twenty-one million nine hundred thousand dollars ($21,900,000.00)S5 is appropriated for school district

**Fact:** Footnote continued.

> entitlement payments paid in accordance with W.S. 21-13-313(c). This appropriation shall only be effective if 2026 House Bill 0045 or 2026 Senate File 0039 is enacted into law.

**Fact:** Transfer of the foundation reserve account into the foundation account.

> (d) The state auditor shall transfer eighty-eight million seven hundred forty-two thousand one hundred seventy-six dollars ($88,742,176.00) from the school foundation program reserve account to the public school foundation program account.

### B28. Senate File 81, Section 7

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2026; ch. 82
- URL: https://wyoleg.gov/2026/Enroll/SF0081.pdf (accessed 2026-12-31)
- Pinpoint: sec. 7
- File: m-sf81-enrolled.txt

**Fact:** $275,065,955 added from the foundation account, on top of the budget act.

> Section 7. Two hundred seventy-five million sixty- five thousand nine hundred fifty-five dollars ($275,065,955.00) is appropriated from the public school foundation program account to the department of education- school finance for purposes of making payments to school districts in accordance with this act and to supplement amounts otherwise appropriated by the 2026 legislature in 2026 Senate File 0001 for the school foundation program.

## B: 7. School construction and major maintenance

### B29. 2026 House Enrolled Act 10 (HB0105), school facilities appropriations

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2026; 2026 Wyo. Sess. Laws ch. 39
- URL: https://wyoleg.gov/2026/Enroll/HB0105.pdf (accessed 2026-12-31)
- Pinpoint: secs. 1(j), 2(a), 3(a)
- File: b-hb105-2026.txt

**Fact:** Projects are funded from the foundation account through the School Facilities Commission.

> (j) For K-12 school facility projects, the following amounts are appropriated from the public school foundation program account to the school facilities commission for the following purposes:

**Fact:** Component major maintenance projects, $31,661,322.

> (i) For component level major maintenance projects, thirty-one million six hundred sixty-one thousand three hundred twenty-two dollars ($31,661,322.00).

**Fact:** Charter school leases, $6,332,928.

> (ii) For charter school leases, six million three hundred thirty-two thousand nine hundred twenty-eight dollars ($6,332,928.00).

**Fact:** Safety and security, $10,000,000.

> projects, ten million dollars ($10,000,000.00) is appropriated to the school facilities commission, from the public school foundation program account, for design of security vestibules and vehicle barricades and approved prioritized school district safety and security remedies.

**Fact:** Major maintenance payments to districts, $237,865,123.

> (a) There is appropriated two hundred thirty-seven million eight hundred sixty-five thousand one hundred twenty-three dollars ($237,865,123.00) from the public school foundation program account to the state construction department for major maintenance payments to school districts in accordance with W.S. 21-15-109.

### B30. Digest, 2026 HB0105

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: 2026
- URL: https://wyoleg.gov/2026/Digest/HB0105.pdf (accessed 2026-12-31)
- Pinpoint: last page
- File: b-d-hb105.txt

**Fact:** Chapter number.

> Chapter No. 39 Session Laws of Wyoming 2026

### B31. WDE slides, Understanding the school district budget

- Type: agency document
- Issuing body: Wyoming Department of Education (WDE)
- Date: May 2026
- URL: https://edu.wyoming.gov/wp-content/uploads/2026/05/Funding-Facts-.pdf (accessed 2026-12-31)
- Pinpoint: slide 14
- File: m-wde-funding-facts.txt

**Fact:** Who handles buildings.

> ● The State of Wyoming - State Construction Department is responsible for school buildings and facilities. ● School Districts receive funding within the block grant for Routine Maintenance. ● School districts receive funding from the State Construction Department for 1) Major Maintenance and 2) Capital Construction.

### B32. State v. Wyoming Education Association, 2026 WY 99, facilities background

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: September 17, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf (accessed 2026-12-31)
- Pinpoint: ¶55
- File: m-c-wea-2026.txt

**Fact:** The School Facilities Commission has overseen capital construction since 2002.

> [¶55] As it has since 2002, the School Facilities Commission oversees school capital construction.

## B: 8. Charter schools

### B33. W.S. 21-3-314, charter school counting and funding

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended through 2026
- URL: https://wyoleg.gov/statutes/compress/title21.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 21-3-314(a), (c)(i)-(ii)
- File: m-title21.txt

Paragraph (vi), not quoted here, gives a charter a share of certain district amounts by ADM.

**Fact:** Charter students count in the resident-of-location district's ADM.

> (a) Each student attending a charter school shall be counted among the average daily membership of the school district in which the school is located and the school shall be included in the district's configuration of schools reported to the state superintendent under W.S. 21-13-309(m)(iv).

**Fact:** A charter school gets 100 percent of its computed foundation amount, less listed components.

> (i) Except as provided in paragraph (vi) of this subsection, one hundred percent (100%) of the foundation program amount computed under W.S. 21-13-309(m) and 21-13-309.1 based upon the average daily membership of the charter school, less amounts generated by the charter school's membership under W.S. 21-13-309.1(c)(xxiv) and (xxvii) and less amounts specified under W.S. 21-13-309(m)(v)(E)(III) through (V);

**Fact:** And 100 percent of its square-footage share of major maintenance.

> (ii) One hundred percent (100%) of the amount to be contributed to the school district under major maintenance payments pursuant to W.S. 21-15-109 based upon the proportion that the charter school educational building gross square footage contributes to the district educational building gross square footage;

## B: 9. Steamboat Legacy Scholarship (education savings accounts)

### B34. 2024 House Enrolled Act 53 (HB0166), Wyoming Education Savings Accounts Act

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2024; 2024 Wyo. Sess. Laws ch. 108
- URL: https://wyoleg.gov/2024/Enroll/HB0166.pdf (accessed 2026-12-31)
- Pinpoint: sec. 1
- File: b-hb166-2024.txt

**Fact:** Original act.

> This act shall be known as the "Wyoming Education Savings Accounts Act."

### B35. 2025 House Enrolled Act 52 (HB0199), Steamboat Legacy Scholarship Act

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2025; 2025 Wyo. Sess. Laws ch. 107
- URL: https://wyoleg.gov/2025/Enroll/HB0199.pdf (accessed 2026-12-31)
- Pinpoint: title; sec. 3
- File: b-hb199-2025.txt

**Fact:** Renames and expands the program.

> AN ACT relating to education; modifying the education savings accounts program; changing the name of the program to the steamboat legacy scholarship act; creating the steamboat legacy scholarship program account; modifying definitions; increasing the maximum scholarship award; modifying eligibility requirements;

**Fact:** $30,000,000 general fund appropriation.

> Section 3. There is appropriated thirty million dollars ($30,000,000.00) from the general fund to the steamboat legacy scholarship program account created by section 1 of this act for the purposes of the Steamboat Legacy Scholarship Act.

### B36. Digests, 2024 HB0166 and 2025 HB0199

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: 2024, 2025
- URL: https://wyoleg.gov/2025/Digest/HB0199.pdf (accessed 2026-12-31)
- Pinpoint: last page
- File: b-d-hb199.txt

2024 chapter number: https://wyoleg.gov/2024/Digest/HB0166.pdf, saved b-d-hb166.txt ("Chapter No. 108 Session Laws of Wyoming 2024").

**Fact:** 2025 chapter number.

> Chapter No. 107 Session Laws of Wyoming 2025

### B37. W.S. 21-2-901 to -909

- Type: statute
- Issuing body: Wyoming Legislature
- Date: as amended 2025
- URL: https://wyoleg.gov/statutes/compress/title21.pdf (accessed 2026-12-31)
- Pinpoint: W.S. 21-2-903(a), (b), (d); 21-2-904(a), (b)(ii)(C); 21-2-906(a)(xiii)
- File: m-title21.txt

**Fact:** $7,000 a year; an income test (250 percent of poverty) only for the pre-kindergarten group.

> (a) For school year 2025-2026 and each school year thereafter, the total amount to be deposited in an education savings account each year shall be as follows: (i) For students eligible for an ESA under W.S. 21-2- 904(a)(i), seven thousand dollars ($7,000.00); (ii) For students eligible for an ESA under W.S. 21- 2-904(a)(ii), whose household income is equal to or less than two hundred fifty percent (250%) of the federal poverty level using the student's household income compared to the federal poverty guidelines for the student's household size and income, seven thousand dollars ($7,000.00).

**Fact:** The 250 percent test.

> (ii) For students eligible for an ESA under W.S. 21- 2-904(a)(ii), whose household income is equal to or less than two hundred fifty percent (250%) of the federal poverty level using the student's household income compared to the federal poverty guidelines for the student's household size and income, seven thousand dollars ($7,000.00).

**Fact:** Paid from a separate account funded by transfers and appropriations.

> (b) Payments to ESAs under this act shall be made by the state superintendent of public instruction from the steamboat legacy scholarship program account, which is hereby created. The steamboat legacy scholarship program account shall consist of funds transferred to the account and other funds appropriated by the legislature to the account.

**Fact:** No county, city or school district tax money.

> (d) The ESA program shall not be funded with county, city or school district tax revenues.

**Fact:** Eligibility is subject to appropriated funds.

> (a) Subject to the availability of funds as determined by the legislature, any child who is a Wyoming resident, who meets one (1) of the following qualifications, and subject to W.S. 21- 2-903(a), shall be eligible to receive an ESA subject to the provisions of this act:

**Fact:** A school-age recipient may not be enrolled in a public school district.

> (C) Certifies that the ESA student is not, or will not be, enrolled in a public school district upon receipt of the ESA and releases the applicable school district from all obligations to educate the ESA student.

**Fact:** Administrative withholding.

> (xiii) If the state superintendent determines it is necessary, withhold from the funds to be deposited in ESAs, a maximum of five percent (5%) annually

### B38. WDE, Education Savings Accounts page

- Type: agency document
- Issuing body: WDE
- Date: accessed December 31, 2026
- URL: https://edu.wyoming.gov/parents/education-savings-accounts/ (accessed 2026-12-31)
- Pinpoint: program description and FAQ
- File: b-esa.txt

**Fact:** Program description.

> The program allows eligible students to receive up to $7,000 annually for various educational expenses, including private school tuition, curriculum, tutoring, extracurricular activities, and other approved education-related costs.

**Fact:** 2027-28 application window.

> The 2027-28 application window announcement

**Fact:** Funds from 2025-26 after the injunction.

> Because the lifting of the injunction is not retroactive, full costs from the year cannot be reimbursed.

### B39. WyoFile, "Parents, educators, students tell lawmakers to restore state money for private schools"

- Type: secondary
- Issuing body: WyoFile (Katie Klingsporn)
- Date: December 11, 2026
- URL: https://wyofile.com/parents-educators-students-tell-lawmakers-to-restore-state-money-for-private-schools/ (accessed 2026-12-31)
- Pinpoint: article body
- File: b-wf-esa.txt

**Fact:** Enrollment: 4,200 students.

> Because of a 2025 court injunction, the Steamboat Legacy Scholarship implementation was delayed a year. It opened to students and families this fall, and 4,200 students enrolled.

**Fact:** The Governor recommended $0 of a $32.5 million request for 2027-28 (proposed).

> Gordon released what will be the final supplemental budget of his term in November. In his budget book, he recommended funding $0 of the $32.5 million the Wyoming Department of Education requested to operate the Steamboat Legacy Program for 2027-28.

**Fact:** The appropriations committee did not act in December.

> Following the public hearing, the committee did not act on the funding request.

## B: 10. Reform history, 1983 to 2026

### B40. Campbell I, 907 P.2d 1238 (1995), quoting 1983 Wyo. Sess. Laws ch. 136

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: 1995
- URL: https://wyoleg.gov/docs/SchoolFinance/Campbell_I.pdf (accessed 2026-12-31)
- Pinpoint: ¶¶10-11
- File: m-c-campbell1.txt

The preamble is cited by the court as "1983 WYO.SESSION LAWS, Ch. 136, p. 399-400." The act itself was not opened.

**Fact:** 1983: a transitional system.

> [¶10] In 1983, legislation implemented financing's redesign. The legislature declared, however, the redesigned system was only transitional and ultimately would be succeeded by a new system designed to more accurately measure costs of education.

**Fact:** The 1983 system became permanent.

> [¶11] The legislature never studied, enacted, or implemented a new cost-based system and the 1983 interim system became permanent.

### B41. LSO Issue Brief 15 IB 001, School Foundation Program Overview and School Finance Trends

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: May 11, 2015
- URL: https://wyoleg.gov/LSOResearch/2015/15IB001.pdf (accessed 2026-12-31)
- Pinpoint: pages 1-2, 4, 7-9
- File: b-lso-15ib001.txt

**Fact:** Classroom units before 1998-99; block grant after Campbell I.

> Prior to school year (SY) 1998-99, funding to school districts was determined by using a classroom units (CRUs) methodology. Following the 1995 Court decision, a new approach was derived, using a cost- based block grant model.

**Fact:** Recalibrations to 2015.

> Since SY 1998-99, three recalibrations of the education resource block grant funding model have occurred (2001, 2005, and 2010).

**Fact:** The 1997 and 2005 recalibrations raised funding 23 and 24 percent.

> Funding to school districts increased 23% in SY 1998-99 over the prior year as a result of the 1997 recalibration. Funding then increased gradually until the 2005 recalibration, which again saw a dramatic increase of 24% in SY 2006-07 over the prior year.

**Fact:** Districts may spend the grant flexibly (2015 statement; see the new 2026 limit in part A).

> School districts do not have to expend the resources in the same manner they are derived in the Model. School districts have flexibility to expend the resources to meet local needs and priorities.

**Fact:** Until 2015 some recapture districts kept a small amount under the former 21-13-102(g).

> For school year 2014-15, the excess mill levy rebate was in effect and two recapture school districts were able to keep $129,633 of their local resources and are required to put these funds toward their bonded indebtedness pursuant to W.S. 21-13- 102(g). However, during the 2015 General Session, the Legislature repealed this law. (See 2015 Laws, Chapter 29.)

### B42. State v. Wyoming Education Association, 2026 WY 99, history

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: September 17, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf (accessed 2026-12-31)
- Pinpoint: ¶¶17-54
- File: m-c-wea-2026.txt

Court materials and the 2025 trial ruling are part C's.

**Fact:** 1995-97: the legislature hired Management Analysis & Planning (MAP).

> [¶17] The legislature immediately responded to Campbell I. It retained a well-known public school finance consultant, Management Analysis & Planning Associates, LLC (MAP), to develop a constitutionally compliant school funding model.

**Fact:** 1997: adopted in the budget.

> The legislature accepted most, but not all, of MAP’s recommendations in adopting its 1997 budget.

**Fact:** Five-year review ordered in 2001.

> to meet constitutional requirements, we instructed the legislature to “conduct a review of all components of the model in 2001 and every five years thereafter to assure it remain[ed] an accurate reflection of the cost of education.”

**Fact:** 2005 recalibration by Picus, effective 2006-07.

> [¶31] In 2005, while Campbell IV was pending, the legislature performed a recalibration.4 The legislature did not use MAP for the 2005 recalibration; instead, it retained Lawrence O. Picus & Associates (Picus) to conduct the recalibration.

**Fact:** 2005 salary reset.

> [¶34] During the 2005 recalibration, LM teacher salaries were set at statewide average actual salaries, based on Picus’s finding that the actual salaries being paid by districts were “adequate[.]” The starting base salary was $29,716, and the statewide weighted average teacher salary was $42,007.

**Fact:** 2010 recalibration: funding left level.

> [¶39] Because the legislature believed the LM overfunded education by exceeding the EB cost-based estimates, it “adopted the approach of holding funding constant, allowing inflationary pressures on the cost-basis to cause a convergence with the funding level over time.”

**Fact:** 2015 recalibration.

> [¶40] The legislature performed another recalibration in 2015. At that time, the LM funding exceeded the EB Model estimates by approximately $92 million.

**Fact:** 2017-18 extra recalibration by APA.

> [¶42] In 2017–18, the legislature, in an attempt to find a lower cost alternative to the LM and EB models, commissioned an additional recalibration report outside the usual five- year schedule. See Wyo. Stat. Ann. § 21-13-309(t). The legislature engaged a different consultant, Augenblick, Palaich & Associates (APA), to conduct the recalibration.

**Fact:** APA recommendations not accepted; ECAs removed.

> [¶44] The legislature did not accept APA’s recommendations. Instead, “after the 2017 recalibration, the Legislature amended the [LM] for school year 2017–18 to eliminate the ECAs previously provided in school year 2016–17 for professional and non-professional staff.”

**Fact:** 2020 recalibration.

> [¶45] The legislature had Picus perform the regularly scheduled recalibration in 2020. Total LM funding for the 2020–21 school year was $20 million below the EB model.

**Fact:** 2020: teacher salaries left unchanged.

> [¶47] In 2020-21, LM salaries fell below the average for adjacent states and North Dakota, which was the first time that had happened in the LM’s history. Nevertheless, the legislature elected to leave LM teacher salaries unchanged in the 2020 recalibration.

**Fact:** No external cost adjustments 2010-11 to 2013-14.

> Because of the perceived overfunding, the legislature declined to apply any ECAs from 2010–11 through 2013–14, choosing instead to let inflationary pressures bring the LM funding closer to convergence with the EB model.

**Fact:** ECAs from 2018 to 2022 were not consistent or cumulative.

> [¶54] As the LSO report reflects, the legislature did not adopt consistent and cumulative ECAs from 2018–22.

### B43. Campbell II, 2001 WY 19, statutory chain after 1997

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: February 2001
- URL: https://wyoleg.gov/docs/SchoolFinance/Campbell_II.pdf (accessed 2026-12-31)
- Pinpoint: footnote citing session laws
- File: m-c-campbell2.txt

**Fact:** Acts: 1997 Special Session ch. 3; 1998 ch. 2; 1999 ch. 110.

> 1997 Wyo. Spec. Sess. Laws ch. 3, § 303; 1998 Wyo. Sess. Laws ch. 2, § 701; 1999 Wyo. Sess. Laws ch. 110, § 102.

### B44. 2006 House Enrolled Act 23 (HB0139), 2005 recalibration

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2006 Budget Session; 2006 Wyo. Sess. Laws ch. 37
- URL: https://wyoleg.gov/2006/Enroll/HB0139.pdf (accessed 2026-12-31)
- Pinpoint: title
- File: b-hb139-2006.txt

**Fact:** Title.

> AN ACT relating to school finance; implementing 2005 recalibration modifications to the Wyoming education resource block grant model;

### B45. Campbell IV, 2008 WY 2, identifying HB0139 as chapter 37

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: 2008
- URL: https://wyoleg.gov/docs/SchoolFinance/Campbell_IV.pdf (accessed 2026-12-31)
- Pinpoint: discussion of school activities
- File: m-c-campbell4.txt

**Fact:** HB 139 is 2006 Wyo. Sess. Laws ch. 37.

> H.B. 139, 2006 Sess. Laws

**Fact:** Chapter 37 and teacher salaries.

> 2006 Sess. Laws, Ch. 37.

### B46. 2017 House Enrolled Act 125 (HB0236), omnibus school finance act

- Type: public act
- Issuing body: Wyoming Legislature
- Date: 2017; 2017 Wyo. Sess. Laws ch. 205
- URL: https://wyoleg.gov/2017/Enroll/HB0236.pdf (accessed 2026-12-31)
- Pinpoint: title; sec. 8(a)
- File: b-hb236-2017.txt

**Fact:** Revised the formula and found other revenue.

> an omnibus bill addressing education funding; revising the existing education funding formula; providing additional revenue for education by transferring existing revenues;

**Fact:** Cuts meant to be temporary; select recalibration committee created.

> (a) The reductions implemented by this act are intended to be temporary, pending a recalibration of the education resource block grant model.

### B47. Digest, 2017 HB0236

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: 2017
- URL: https://wyoleg.gov/2017/Digest/HB0236.pdf (accessed 2026-12-31)
- Pinpoint: last page
- File: b-d-hb236-2017.txt

**Fact:** Chapter number.

> Chapter No. 205 Session Laws of Wyoming 2017

### B48. Senate File 81 digest, 2026 recalibration

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: 2026
- URL: https://wyoleg.gov/2026/Digest/SF0081.pdf (accessed 2026-12-31)
- Pinpoint: last page
- File: m-sf81-digest.txt

**Fact:** 2026 recalibration act: 2026 Wyo. Sess. Laws ch. 82.

> Chapter No. 82 Session Laws of Wyoming 2026

## B: 11. Pending for 2027

### B49. Select Committee on School Finance Recalibration, minutes, October 21, 2026

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: October 21, 2026
- URL: https://wyoleg.gov/InterimCommittee/2026/SSR-20261021830MeetingMinutes.pdf (accessed 2026-12-31)
- Pinpoint: pages 2-5
- File: m-ssr-20261021830.txt

**Fact:** Joint Education and Joint Appropriations recommended a 3.892 percent external cost adjustment (ECA) on the materials component for 2027-28 (proposed).

> He stated the Joint Education Committee and Joint Appropriations Committee had recommended a 3.892 percent increase for education materials component of the education resource block grant model

**Fact:** Student activities bill sponsored (about $10.9 million a year).

> He estimated the proposal would increase annual expenditures by approximately $10.9 million.

**Fact:** Sponsorship vote.

> Senator Rothfuss moved that the Committee sponsor 27LSO-0192, K-12 school finance-student activities. The motion passed by a roll call vote

**Fact:** Technology bill failed.

> Senator Rothfuss moved that the Committee sponsor 27LSO-0190, K-12 school finance-technology. The motion failed by a roll call vote

**Fact:** Safety and nutrition moved to the general fund after the court decision.

> The Committee discussed the Wyoming Supreme Court's recent decision and deferred consideration of the bill drafts related to funding for school nutrition programs and school safety and security. The Committee agreed to pursue revised bill drafts funding the programs from the general fund rather than the public school foundation program account.

### B50. Select Committee minutes, December 14, 2026

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: December 14, 2026
- URL: https://wyoleg.gov/InterimCommittee/2026/SSR-20261214100MeetingMinutes.pdf (accessed 2026-12-31)
- Pinpoint: pages 2-3
- File: m-ssr-20261214100.txt

**Fact:** School resource officer reimbursement bill failed.

> Representative Yin moved that the Committee sponsor 27LSO-0310, School resource officer reimbursements. The motion failed by a roll call vote

**Fact:** Food service reimbursement bill: up to one-third, $19.6 million general fund.

> She explained the bill draft would establish a program administered by the Department of Family Services (DFS), in coordination with the Department of Education (WDE), to reimburse school districts for up to one-third of qualifying food service expenditures.

**Fact:** Committee sponsored it.

> Senator Schuler moved that the Committee sponsor 27LSO-0311, School food service reimbursement program. The motion passed by a roll call vote

### B51. Powell Tribune, "Lawmakers eye $29.9M increase for K-12 schools"

- Type: secondary
- Issuing body: Powell Tribune
- Date: September 22, 2026
- URL: https://www.powelltribune.com/stories/lawmakers-eye-299m-increase-for-k-12-schools,177802 (accessed 2026-12-31)
- Pinpoint: article body
- File: b-pt-eca.txt

**Fact:** The consultant's recommended ECA could add $29.9 million (proposed).

> Her latest recommendations could add $29.9 million to education funding if lawmakers approve them as proposed.

**Fact:** Joint Education advanced it on September 15.

> the Education Committee unanimously voted to advance the consultants’ recommendations to the Joint Appropriations Committee for consideration.

**Fact:** One year only if passed.

> If the Legislature passes the recommended ECA, or any variation of it, it will only apply to the 2027-2028 school year.

## B: Not found

- Vote count for the 2006 amendment (Constitutional Amendment B). Adoption is shown by B9. sos.wyo.gov is closed; wyoleg.gov/2007/Session%20Laws.pdf returned an empty shell.
- Official mineral share of school property tax. Only total assessed value by mineral/other (B25).
- Official 2026 election canvass for Proposition 1.
- The Governor's 2027-28 supplemental budget book or letter. Two guessed wyoleg.gov addresses returned empty shells; ai.wyo.gov budget page 404. The $0 scholarship recommendation rests on B39 (secondary).
- LSO 2026 model monitoring report, the September 15, 2026 joint minutes and the Joint Appropriations ECA recommendation itself. The 3.892 percent materials figure is from B49; percentages for the other three categories were not found. wyoleg.gov calendar and minutes pages returned empty shells.
- Supplemental budget effect on the foundation account: not opened (see above).
- Acts implementing the 2001-02, 2010 and 2015 recalibrations (chapter numbers). HB0236 cites "2012 Wyoming Session Laws, Chapter 99" for component categories; that act was not opened. Whether the 2020 recalibration had its own act was not established. The 1983 and 1997 acts were not opened; cited through B40 and B43.
- Enrollment or spending for the scholarship from a WDE source (only B39).
- Any bill filed for the 2027 session beyond the committee drafts in B49 and B50.

## B: Needed from the owner

- https://wyoleg.gov/InterimCommittee/2026 (Joint Education / Joint Appropriations, September 15, 2026 meeting: ECA monitoring report and minutes), via https://wyoleg.gov/Calendar/20260920/Meeting?type=committee&id=15137
- Governor's 2027-28 supplemental budget, Department of Education (agency 205 and 206), from https://ai.wyo.gov/ or the Joint Appropriations Committee's December 2026 materials on wyoleg.gov
- 2006 and 2026 general election results: https://sos.wyo.gov/Elections/
- The December 29, 2026 Laramie County District Court ruling on the 4 percent cap (State ex rel. Gordon v. Board of Equalization); no address found.

## B: Conflicts and cautions

- **Homeowner exemption, 2024 vs 2025:** the 2024 25 percent exemption (SF0054) was vetoed (B14). The enacted 25 percent exemption is 2025 (B15). Its fiscal note (B17) describes the introduced bill, with a $2 million cap and backfill; the act has a $1 million cap and no backfill.
- **Proposition 1 vote share:** WyoFile's election-night story (B18) gives 42 percent yes on partial returns; its later story says less than 42 percent. Search summaries showed 43.2 percent; not verified.
- **ECA total:** $29.9 million is the consultant's recommendation as reported in September (B51). The October minutes give only the materials percentage (B49).
- **Cash reserve limit:** statute says 20 percent, with 30 percent through FY 2028 (B23). The SFP brief (B22) mentions 30 percent only.
- **Recalibration years:** LSO (2015) lists 2001, 2005, 2010 (B41); the court and the 2025 study list 2005, 2010, 2015, 2020, with 2017-18 extra.
- **4 percent cap:** struck down by a district court on December 29, 2026 (B13, secondary only); appeal expected. Do not call it settled either way.

## Part C. Constitution and courts

Built December 31, 2026. Notes marked "Atlas" are the researcher's reading, not a source. Court paragraph numbers are the court's own. Washakie pinpoints are 606 P.2d reporter pages from the star pagination in the saved copy. Every opinion here is the copy the Legislature posts on wyoleg.gov; none was checked against the Pacific Reporter or HCAP (static.case.law is closed to scripts).

## C: Findings to read first

- **The latest word is State v. Wyoming Education Association, 2026 WY 99 (September 17, 2026), decided 3 to 2 (C7 to C10).** The majority affirmed on teacher salaries and inflation adjustments, reversed on one-to-one technology, nutrition programs, school resource officers and the statewide suitability assessment, and said no court needs to keep jurisdiction.
- **Not appealed (C7):** the order to fund elementary school mental health counselors, and the finding that unequal and inadequate facilities were allowed to exist too long.
- **Standard of review (C8, C9).** Majority: strict scrutiny applies once plaintiffs prove the model's components are not cost-based and that disparities resulted. Dissent: after Campbell IV, strict scrutiny is for wealth-based disparities only, and adequacy claims need concrete harm to students. The dissent is not the law. For innovations, the majority declined to say what level of scrutiny would apply.
- **Senate File 81 (2026).** The majority does not name it. It says the State pointed to actions taken and that the court assumes good faith (¶168). Only the dissent cites the new section, W.S. 21-13-309.1 (¶225). Atlas: the appeal reviewed a February 2025 order, so the court did not decide whether the 2026 act is constitutional.
- **Recapture and local optional mills.** 1995 struck down both the 109 percent retention rule and the optional mills (C3). 2001 addressed them only as background and as limits on capital funding (C4). 2008 and 2026 did not rule on recapture; 2026 says the case did not present local-funding disparity (¶107).
- **The recapture clause has changed since 1995.** Campbell I quotes art. 15, sec. 17 with a three-fourths cap; the current text has none (C1, C3). See Conflicts.

## C: Constitution

### C1. Wyoming Constitution (title 97)

- Type: statute (state constitution)
- Issuing body: State of Wyoming; compiled by the Wyoming Legislature
- Date: current compilation
- URL: https://wyoleg.gov/statutes/compress/title97.pdf
- Accessed: 2026-12-31
- Pinpoint: article and section as labeled
- File: m-title97.txt

**Fact:** Art. 1, sec. 23, opportunities for education
> The right of the citizens to opportunities for education should have practical recognition. The legislature shall suitably encourage means and agencies calculated to advance the sciences and liberal arts.

**Fact:** Art. 1, sec. 28, taxation by consent
> No tax shall be imposed without the consent of the people or their authorized representatives.

**Fact:** Art. 1, sec. 34, uniform operation (the equal protection provision the school cases use)
> All laws of a general nature shall have a uniform operation.

**Fact:** Art. 3, sec. 36, prohibited appropriations
> No appropriation shall be made for charitable, industrial, educational or benevolent purposes to any person, corporation or community not under the absolute control of the state, nor to any denominational or sectarian institution or association.

**Fact:** Art. 7, sec. 1, legislature to provide public schools
> The legislature shall provide for the establishment and maintenance of a complete and uniform system of public instruction, embracing free elementary schools of every needed kind and grade, a university with such technical and professional departments as the public good may require and the means of the state allow, and such other institutions as may be necessary.

**Fact:** Art. 7, sec. 7, application of school funds
> The income arising from the funds mentioned in the preceding section, together with all the rents of the unsold school lands and such other means as the legislature may provide, shall be exclusively applied to the support of free schools in every county in the state.

**Fact:** Art. 7, sec. 8, equitable allocation and the bar on aid to private or sectarian schools
> Provision shall be made by general law for the equitable allocation of such income among all school districts in the state.

> public school fund ever be used to support or assist any private school, or any school, academy, seminary, college or other institution of learning controlled by any church or sectarian organization or religious denomination whatsoever.

**Fact:** Art. 7, sec. 9, thorough and efficient system
> The legislature shall make such further provision by taxation or otherwise, as with the income arising from the general school fund will create and maintain a thorough and efficient system of public schools, adequate to the proper instruction of all youth of the state, between the ages of six and twenty-one years, free of charge;

**Fact:** Art. 15, sec. 15, state school tax of up to 12 mills
> For the support of the public schools in the state there may be levied each year a state tax not exceeding twelve mills on the dollar of the assessed valuation of the property in the state.

**Fact:** Art. 15, sec. 17, county 6 mills, optional district tax and recapture (current text)
> There shall be levied each year in each county of the state a tax of not to exceed six (6) mills on the dollar of the assessed valuation of the property in each county for the support and maintenance of the public schools. This tax shall be collected by the county treasurer and disbursed among the school districts within the county as the legislature shall provide. The legislature may authorize boards of trustees of school districts to levy a special tax on the property of the district. The legislature may also provide for the distribution among one (1) or more school districts of any revenue from the special school district property tax in excess of a state average yield, which shall be calculated each year, per average daily membership.

**Fact:** Art. 21, sec. 28
> The legislature shall make laws for the establishment and maintenance of systems of public schools which shall be open to all the children of the state and free from sectarian control.

Art. 7, sec. 2 (school revenue funds) was read; part B quotes revenue sources.

## C: Cases

### C2. Washakie County School District No. One v. Herschler, 606 P.2d 310 (Wyo. 1980)

- Type: court opinion
- Issuing body: Wyoming Supreme Court (Raper, C.J.)
- Date: January 15, 1980; rehearing denied February 7, 1980
- URL: https://wyoleg.gov/docs/SchoolFinance/Washakiev.State606P.2d310.pdf
- Accessed: 2026-12-31
- Pinpoint: docket No. 5145; 606 P.2d at 319, 335-337, 340
- File: m-c-washakie-1980.txt
- Parties: Washakie No. 1, Uinta No. 6, Fremont No. 25, board members, students (Uinta No. 6 did not take part in the appeal) v. Governor Herschler, the state superintendent, treasurer, State Board of Education and several school districts.
- Claim and posture: declaratory judgment that the system, resting mainly on local property taxes, denied equal educational opportunity; appeal from dismissal by the District Court, Hot Springs County. No trial.
- What changed: Atlas: see C3 (¶¶9-10) for the 1983 statutes and the recapture amendment.
- Dissent: none appears in the saved copy.
- Not decided: whether the optional 25 mill district levy was itself unconstitutional (not argued).
- Note: the saved copy is a Westlaw printout. Headnotes are not the court's words; the quotes below are from the opinion and rehearing order.

**Fact:** Hinkle background
> This court has previously considered school fi- nancing in the State of Wyoming and at that time recog- nized that ad valorem taxes for school purposes were not equalized

**Fact:** The court examined the whole system, not one statute
> We are not attempting to isolate any particular statute as unconstitutional because it denies equal protection but we examine the entire system from organization of school districts through tax bases and levies and distribution of foundation funds, all of which have a bearing upon the disparity which exists.

**Fact:** The district levy was the suspect source of disparity, but its validity was not argued
> That a 25 mill special school district levy is unconstitutional has not been argued by any party to this case. It is that tax, however, which creates an opportunity for some school districts to have greater financial resources for all school purposes including capital school building construction than do others.

**Fact:** The standard the court set (606 P.2d at 336)
> [29] We only express the constitutional standard and hold that whatever system is adopted by the legislature, it must not create a level of spending which is a function of wealth other than the wealth of the state as a whole.

**Fact:** Equal dollars were not required
> We do not purport to exhaustedly list the factors or method- ology that should be employed. We only proscribe any system which makes the quality of a child's education a function of district wealth. We hold that exact or absolute equality is not required.

**Fact:** Buildings are included
> [30] We see no reason to give particular attention to the question of finances for the physical facilities with which to carry on the process of education. It is a part of the total educational package and tarred with the same brush of disparate tax resources.

**Fact:** Order and first deadline
> We con- sider and order that the conversion be in effect and un- derway not later than July 1, 1982.

**Fact:** On rehearing the ruling was made prospective and the deadline moved to July 1, 1983
> ORDERED that the relief granted and direction of the court's opinion handed down on January 15, 1980, are prospective.

> FURTHER ORDERED that the time in which to convert to constitutional compliance be, and is, extended to July 1, 1983.

### C3. Campbell County School District v. State, 907 P.2d 1238, 1995 WY 184 (Campbell I)

- Type: court opinion
- Issuing body: Wyoming Supreme Court (Golden, C.J.; Golden, C.J., Thomas, Macy, Taylor and Lehman, JJ.; Thomas, J., concurring specially)
- Date: November 8, 1995; order on rehearing December 5, 1995
- URL: https://wyoleg.gov/docs/SchoolFinance/Campbell_I.pdf
- Accessed: 2026-12-31
- Pinpoint: Nos. 94-136 to 94-138 and 94-140; ¶¶1-3, 9-11, 15-18, 90-101, 119, 123, 144-158
- File: m-c-campbell1.txt
- Parties: Campbell No. 1, Uinta No. 1, Sweetwater Nos. 1 and 2 (suit filed January 1992), with Laramie No. 1 and the Wyoming Education Association (WEA) as intervening plaintiffs v. the State, state superintendent, State Board of Education and intervening defendant districts. District Court, Laramie County (Kalokathis, J.); three-week trial, October 1993.

**Fact:** Challenged features
> the challengers attacked five components of the school finance system: the divisor feature, the municipal divisor feature, the recapture feature, the optional mills feature, and the capital construction feature.

**Fact:** Holding
> [¶3] We affirm the district court's decision that the municipal divisor, recapture and optional mills features of the school finance system are unconstitutional. We reverse the district court's decision that the divisor and capital construction features are constitutional. In other words, we hold Wyoming's public school finance system is unconstitutional.

**Fact:** How the system after Washakie worked, including recapture by constitutional amendment
> enacted statutes to redesign financing, including a mandated local twenty-five mill levy,4 a state twelve mill levy and a county six mill levy.5 In response to Washakie's holding that school funding must depend upon state wealth and not local wealth, the select committee proposed solutions to redistribute some local wealth to other districts. Those solutions culminated in an amendment to the state constitution authorizing the legislature to "recapture" revenues generated by the local twenty-five mill school levy which exceeded an amount determined by formula.

**Fact:** Guarantee, entitlement and recapture before 1997
> When local revenues are less than the guarantee, that difference is paid to the school district as a foundation entitlement. When local revenues exceed the guarantee, then the school district does not receive a state entitlement. In some cases, excessive local revenues result in the school district's rebating a certain amount to the state. That amount is known as foundation recapture and is rebated to the foundation fund for eventual redistribution to the rest of the school districts.

**Fact:** Recapture as it stood: 75 percent of excess, districts kept 109 percent of the guarantee
> The constitution was amended to permit the legislature to collect and redistribute to other school districts up to but no more than 75% of the revenue in excess of the state average yield. WYO. CONST. ART. 15, § 17. In 1992, the legislature permitted school districts to keep only 9% of local revenue which exceeded the foundation guarantee.36

**Fact:** Why the recapture statute failed
> [¶95] Recapture affords the legislature a mechanism to redistribute revenue and allows districts to retain local wealth. It is entirely permissible for the legislature to compensate for greater social costs; however, the district court correctly determined only cost-justified funding variations are permitted. Washakie, 606 P.2d at 336. The legislature is mandated to take into consideration various balancing factors and devise a state formula which will weight the calculation to compensate for special needs and educational cost differentials. Id. The challenged recapture statute, however, is not based upon a formula. No evidence produced at trial revealed the 109% retention level was the product of any calculation; instead, it is an arbitrarily derived amount in violation of Washakie.

**Fact:** Optional mills (up to six, outside the program) struck down
> [¶101] We affirm that legal conclusion based once again upon Washakie. This particular finance system component creates wealth-driven disparity in opportunity for quality education in violation of Washakie.

**Fact:** A local enhancement mechanism could be permissible once a cost-based system existed
> [¶119] The constitution requires the legislature to create and maintain a system providing an equal opportunity to a quality education. That system must be a function of state wealth. Once the legislature achieves the constitutional mandate of a cost-based, state-financed proper education, then assuming the legislature has a compelling reason for providing a mechanism by which local districts may tax themselves in order to enhance their programs in an equitable manner,40 that appears to be constitutionally permissible.

**Fact:** Capital construction
> [¶123] We hold deficient physical facilities deprive students of an equal educational opportunity and any financing system that allows such deficient facilities to exist is unconstitutional. The present capital construction scheme is infirm and fails to pass muster.

**Fact:** Cost study ordered
> A cost of education study42 and analysis must be conducted and the results must inform the creation of a new funding system.

**Fact:** Package, cost, funding; money is no defense (¶146)
> The cost of that educational package must then be determined and the legislature must then take the necessary action to fund that package. Because education is one of the state's most important functions, lack of financial resources will not be an acceptable reason for failure to provide the best educational system. All other financial considerations must yield until education is funded.

**Fact:** Deadline and retained jurisdiction
> We order that the legislature shall achieve that compliance not later than July 1, 1997. [¶149] We remand to the district court with directions to enter judgment consistent with this opinion and retain jurisdiction until a constitutional body of legislation is enacted and in effect, taking such action as may be necessary to assure conformity.

**Fact:** Special concurrence suggested a statewide levy would avoid the local levy and recapture problems
> [¶153] As the majority suggests, it may be essential to "a complete and uniform system of public education" to depart from the traditional tax methodology for school financing and simply implement a statewide levy that will be adequate to satisfy the constitutional mandates. That would readily avoid the wealth-based complications represented by the local mill levies and the recapture provisions.

**Fact:** Rehearing order: prospective only
> ORDERED that the relief granted and direction of the court's opinion handed down on November 8, 1995, are prospective.

### C4. State v. Campbell County School District, 2001 WY 19, 19 P.3d 518 (Campbell II)

- Type: court opinion
- Issuing body: Wyoming Supreme Court (Kite, J.; Lehman, C.J., Golden and Kite, JJ., and Spangler, D.J. (ret.))
- Date: February 23, 2001
- URL: https://wyoleg.gov/docs/SchoolFinance/Campbell_II.pdf
- Accessed: 2026-12-31
- Pinpoint: Nos. 00-120 to 00-123; ¶¶1-3, 7-8, 66-67, 123-129, 137-141
- File: m-c-campbell2.txt
- Parties: the State (appellants) and Campbell County School District and other districts, with the WEA (cross-appeals).
- Claims: the post-1995 cost-based block grant model (by the consultant Management Analysis & Planning Associates, MAP) was not adequate or cost-based; the capital construction statutes were not constitutional.
- What changed: see ¶¶2-3 (modifications due July 1, 2002) and C6 for how the 2008 court judged the response.
- Dissent: none in this opinion (see C5 for the dissent on rehearing).

**Fact:** Overall result
> This court reluctantly concludes that, while great effort has been made by many and some improvement has been achieved, the constitutional mandate for a fair, complete, and equal education “appropriate for the times” in Wyoming has not been fully met.

**Fact:** The cost-based model was acceptable
> The cost-based model approach chosen by the legislature which relies upon past statewide average expenditures is capable of supporting a constitutional school finance system.

**Fact:** Inflation adjustment and five-year recalibration
> The model and statute must be adjusted for inflation each biennium, with 1996-97 as the base year, utilizing the Wyoming cost-of-living index (WCLI), beginning in 2002-03, so long as a cost of education model using historic costs is relied upon for the basis of education funding. The legislature shall conduct a review of all components of the model in 2001 and every five years thereafter to assure it remains an accurate reflection of the cost of education.

**Fact:** Teacher salaries and review
> Therefore, we hold that, in order for teacher salaries, which comprise 80 percent of the total cost of education, and the school financing system as a whole to maintain cost-based validity, the legislature shall conduct a review of the components in 2001 and at least every five years.

**Fact:** Levies then required, and the constitutional recapture limit as the court described it (¶124)
> Presumably because of these requirements and limitations, the present school financing statutes require a 12 mill statewide levy, a 6 mill county levy, and a 25 mill school district levy be imposed for funding of school finance operations. The levies are uniformly imposed by school district, meaning that each school district imposes a minimum of 43 mills.

> Since Washakie, the constitution was amended to authorize the legislature to “recapture” 75 percent of revenues generated by the local 25 mill school levy which exceeded an amount determined by formula.48

**Fact:** Capital construction must come from statewide revenue (¶129)
> [¶129] We hold the legislature must fund the facilities deemed required by the state for the delivery of the “full basket” to Wyoming students in all locations throughout the state through either a statewide tax or through other revenue raising mechanisms equally imposed on all taxpayers.

**Fact:** Districts may still fund enhancements locally (¶129)
> Individual districts may fund additional facilities deemed appropriate enhancements to the delivery of education in their respective districts with locally raised revenues.

**Fact:** Qualified approval of the operations system (¶139)
> We conclude the state carried its burden to establish the school finance system is capable of fulfilling Wyoming children’s fundamental constitutional right to an education “appropriate for the times.” But this holding is qualified as the adequacy of the finance system is wholly dependent on the state taking action to accomplish the modifications of the operational finance system as outlined in this opinion as soon as possible but, in any event, no later than July 1, 2002.

**Fact:** Disposition and retained jurisdiction
> [¶141] Affirmed in part, reversed in part, and remanded for further proceedings consistent with this opinion. The trial court shall retain jurisdiction over this matter until the legislature has shown compliance with this court’s order on or before July 1, 2002.

### C5. State v. Campbell County School District, 2001 WY 90, 32 P.3d 325 (Campbell III, on rehearing)

- Type: court opinion
- Issuing body: Wyoming Supreme Court (Lehman, C.J.; Voigt, J., dissenting)
- Date: October 2, 2001
- URL: https://wyoleg.gov/docs/SchoolFinance/Campbell_III.pdf
- Accessed: 2026-12-31
- Pinpoint: No. 00-120; ¶¶1-2, 15, 20, 24-28, 49-50, 68
- File: m-c-campbell3.txt
- Parties: State's petition for rehearing; Laramie No. 1, Natrona No. 1 and the WEA argued.
- Scope: capital construction. Atlas: it did not reopen the operations rulings.

**Fact:** All parties agreed the capital construction financing method was not constitutional
> At oral argument upon the Petition for Rehearing, all parties agreed that the present method for financing capital construction is not constitutional, and further agreed that capital construction financing cannot be based upon local wealth, but must be based upon the wealth of the state as a whole.

**Fact:** Test for capital funding
> the test of whether capital construction funding is needed must be whether the facilities are in a condition where only routine maintenance is required.

**Fact:** No order for statewide taxation
> Despite voiced concerns that the court overstepped its bounds by ordering statewide taxation, clearly our opinion contained no such order.

**Fact:** The State need not fund above state standards
> If a local school district seeks funding in excess of that required to meet state stan- dards, the State is not obligated to provide such funding, and the local school district can seek it from other sources.

**Fact:** Jurisdiction kept at the request of all parties
> However, all parties have requested that this court retain jurisdiction. While it is our expectation that our continued jurisdiction will not be necessary, we will accept petitions for resolution of constitutional or statutory interpretations should the parties reach an impasse.

**Fact:** Dissent: took no position on the merits of school funding
> In authoring this dissent, I am not taking a position one way or the other on the constitutionality of the state’s school funding system.

### C6. Campbell County School District v. State, 2008 WY 2, 181 P.3d 43 (Campbell IV)

- Type: court opinion
- Issuing body: Wyoming Supreme Court (Kite, J.; Voigt, C.J., Golden and Kite, JJ., Donnell and Young, D.JJ.)
- Date: January 2008 (opinion 2008 WY 2; the court's summary is dated January 8, 2008)
- URL: https://wyoleg.gov/docs/SchoolFinance/Campbell_IV.pdf
- Accessed: 2026-12-31
- Pinpoint: Nos. 06-74 and 06-75 among the appeals; ¶¶4-9, 66, 68-70, 79, 92-93, 136-140
- File: m-c-campbell4.txt
- Parties and claims: 30 school districts, the WEA and the Wyoming School Board Association claimed the State had not complied with Campbell II on operations or capital construction. District court trial in 2005; all parties appealed.
- Dissent: none appears in the saved copy.
- The court's front summary says not to cite it; no quote comes from it.

**Fact:** Who sued and why
> Thirty school districts, the Wyoming Education Association and the Wyoming School Board Association (challengers) filed a Petition for Resolution of Constitutional Questions in the district court. The challengers claimed that the state had failed to comply with the mandate of Campbell II for both operations and capital construction funding.

**Fact:** Holding: system constitutional, supervision ended
> [¶4] This case presents the issue of whether the legislature‟s efforts meet the constitutional mandate. We hold that the system is constitutional. Some deficiencies exist, some changes are required and new issues will arise; however, this Court is satisfied that the legislature has in place a thorough and efficient educational structure funded from state wealth as required by our state constitution. This Court‟s jurisdiction, retained since 2001, is ended.

**Fact:** Block grant and local discretion
> [¶3] Having fulfilled its constitutional duty to define what constitutes a “thorough and efficient education,” the legislature entrusted local school districts with the task of delivering it by developing appropriate educational programs, hiring quality teachers, reducing class size, and designing appropriate facilities. The legislature passed laws to fund education from state wealth and then delivered that funding to local school districts in a block grant.

**Fact:** Regional cost adjustment may not push salaries below the model's (¶66)
> [¶66] We hold that, so long as the state relies upon a cost of education model, regional cost of living adjustments cannot reduce salaries below those which the state‟s model establishes as the statewide cost of hiring personnel.

**Fact:** Inflation: no required index
> While the adoption of one index may make the adjustments easier to track, the legislature has the discretion to determine how to make the necessary adjustments. The only constitutional requirement is, so long as a model based upon historic costs is used, those costs must be escalated for inflation in order to assure education funding continues to adequately support the actual cost of education.

**Fact:** Good-faith statement (¶79)
> While perfection is not required or expected, a good faith effort to preserve and protect our constitution‟s commitment to a sound public education system is.

**Fact:** Courts and appropriations (¶92)
> We view judicial involvement in the legislature‟s appropriation decisions as an absolute last resort limited to instances where the state itself admits it failed to fund a specific cost of education by mistake

**Fact:** Compliance found, with items left to fix (¶136)
> [¶136] We hold the state has demonstrated compliance with the mandates of Campbell II as described in detail herein. Certain action has been identified in the area of capital construction which needs to be taken to fairly and constitutionally implement the system chosen by the state to fund construction of school facilities. Additionally, we have addressed problems with application of the WCLI that must be corrected.

**Fact:** Release of jurisdiction (¶138)
> Because this Court is confident of the legislature‟s good faith and genuine commitment to address the adjustments which remain, we conclude there is no reason to retain, and therefore we herewith release, continuing jurisdiction of the matter before us.

### C7. State v. Wyoming Education Association, 2026 WY 99: parties, claims, result, what was not appealed

- Type: court opinion
- Issuing body: Wyoming Supreme Court (Boomgaarden, C.J., for the Court, with Fenn and Jarosh, JJ.; Gray, J., concurring in part and dissenting in part, joined by Eames, D.J.)
- Date: September 17, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf
- Accessed: 2026-12-31
- Pinpoint: No. S-25-0136; ¶¶4-7, 25, 29, 60, 62-64, 107, 165-169
- File: m-c-wea-2026.txt
- Parties: State (appellant) v. WEA and intervening plaintiffs Albany No. 1, Campbell No. 1, Carbon No. 1, Laramie No. 1, Lincoln No. 1, Sweetwater Nos. 1 and 2, Uinta No. 1. Appeal from the District Court of Laramie County (Froelicher, J.).
- The opinion is marked subject to formal revision before publication in Pacific Reporter Third. No P.3d citation was seen.

**Fact:** Claims
> [¶4] In 2022, fourteen years after we found the legislature’s methods of funding school operations and facilities constitutional, the Wyoming Education Association (WEA) and several school districts (collectively Plaintiffs) brought this suit. Plaintiffs claimed the legislature was no longer fulfilling its constitutional duties to Wyoming students. They alleged the legislative model for funding school operations was not cost-based, was not adjusted for inflation, and did not include funding for innovations that should be part of the basket of goods and services, including elementary school counselors, student resource officers, and nutrition services.

**Fact:** What the State did not contest at ¶6
> [¶6] The State appealed. It challenged most of the district court’s ruling, but it did not contest the court’s finding that the State must include funding for elementary school counselors in the funding model or the court’s finding that the legislature was failing to properly address necessary capital construction.

**Fact:** What the State did not appeal (¶64)
> [¶64] The State appealed, but in its opening brief expressly declined to challenge the district court’s conclusion that the legislature had allowed unequal and inadequate facilities to exist for too long. In addition, it did not contest the court’s order requiring the legislature to fund elementary school mental health counselors.

**Fact:** Affirmed: teacher salaries and external cost adjustments (ECAs)
> We affirm the district court’s decision that Plaintiffs proved by a preponderance of the evidence that the legislature violated students’ rights to equal protection by failing to fund the estimated true cost of teacher salaries.

> by failing to follow our precedent and its own statutes on external cost adjustments (ECAs), which require yearly evaluations of, and appropriate action to address, the effects of inflation on school funding.

**Fact:** Reversed: devices, nutrition, resource officers, statewide suitability assessment
> We reverse the district court’s order requiring funding of a one-to-one technology ratio. The issue was not raised by the pleadings, and the record does not show it was tried by consent of the parties under W.R.C.P. 15(b)(2).

> We reverse the district court’s decision requiring the legislature to include funding, as innovations, for nutrition services and school resource officers. Plaintiffs did not meet their burden of showing that under our precedent these innovations require statewide funding.

> We reverse the district court’s order requiring statewide assessment of school facilities for educational suitability. The State has discretion to establish the mechanism to evaluate facilities and determine priorities for repair and replacement of school facilities, and the administrative process set out in the School Facilities Commission Rules, Chapter 3, section 8 is a constitutionally sound mechanism.

**Fact:** Local-funding disparity was not at issue (¶107)
> Though the case before us does not present issues of disparity based on local funding, see Campbell I, 907 P.2d at 1266–67, Plaintiffs did claim disparities existed and students were harmed because the funding model did not reflect the true costs of the components necessary to educate students across the state.

**Fact:** Block grant discretion (¶29)
> Each district has discretion to use its block grant funding as it sees fit and can reallocate funds for a particular LM component to other district needs.

**Fact:** Conclusion on operations (¶165)
> [¶165] The district court correctly ruled that the legislature failed to maintain a constitutional system for financing public school operations because it did not fund teacher salaries or make inflation adjustments to the LM at levels approximating the true costs of education. The legislature’s failure to ensure it was funding the cost basis of each component of the LM created disparity between school districts in a manner that violated equal protection and did not fulfill students’ fundamental right to an adequate public school education.

**Fact:** Supervision ended and no specific remedy written (¶168)
> [¶168] The district court retained jurisdiction over this case pending State compliance with its orders. Because we affirm in part and reverse in part the district court’s decision, we take this opportunity to review the order retaining jurisdiction. In its briefing, the State

> points to actions the legislature has taken to address the cost basis of the LM. As in Campbell IV, we assume the legislature will act in good faith to fulfill its constitutional obligations as outlined in this opinion and our prior precedent by making required changes to the LM and engaging in the statutorily mandated process for considering ECAs. Consequently, it is unnecessary for any court to retain jurisdiction over this matter. As in the past, if stakeholders believe the legislature has not enacted school funding laws that comply with constitutional and statutory dictates, we are certain they will bring legal action to obtain judicial review.

**Fact:** Disposition
> [¶169] Affirmed in part and reversed in part.

### C8. 2026 WY 99, majority reasoning on salaries, inflation and standard of review

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: September 17, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf
- Accessed: 2026-12-31
- Pinpoint: ¶¶65-66, 85, 88, 94, 100-101, 110-111, 120
- File: m-c-wea-2026.txt

**Fact:** Review of findings is for clear error
> [¶65] We review the district court’s findings after a bench trial for clear error.

**Fact:** One component not cost-based is enough (¶85)
> If one component of the model is not cost-based, the model is not cost-based, and unconstitutional disparities will exist.

**Fact:** Salaries (¶88)
> [¶88] The record supports the district court’s conclusion that Plaintiffs demonstrated by a preponderance of the evidence that the LM salaries have not reflected the true costs of recruiting and retaining qualified teachers and that this failing has created funding disparities between districts.

**Fact:** Some years may need no inflation adjustment (¶94)
> there may be years where no inflationary pressures exist and no ECA will be required.

**Fact:** ECAs are not optional under the statute (¶¶99-100)
> If the legislature could in its discretion refuse an ECA when inflationary pressures were present, the model would not remain cost-based, contrary to the legislature’s clearly expressed intent.

**Fact:** Comparing total funding with the evidence-based model does not replace component review (¶101)
> The constitutional touchstone is whether each individual component of the LM is cost-based, which requires review for inflationary pressures on each component, regardless of overall funding.

**Fact:** Why Campbell IV did not apply strict scrutiny and this case does (¶110)
> [¶110] In other words, based on the evidence, the district court in Campbell IV found that for the most part the State’s funding of its model had not created disparities between the school districts. That being the case, strict scrutiny did not apply. In contrast, in this case, the district court found Plaintiffs had proven the LM was not cost-based and that disparities had resulted. Importantly, again, the State has not challenged any of the court’s factual findings as clearly erroneous.

**Fact:** Rule applied (¶120)
> [¶120] The district court thus correctly ruled that if Plaintiffs established disparities by proving the LM’s funding of its components was not cost-based, strict scrutiny would apply to their claims. Because the court found Plaintiffs met this burden, and because the State made no effort to meet its burden under strict scrutiny, the court likewise correctly ruled in Plaintiffs’ favor on their claims related to personnel salaries and ECAs.

### C9. 2026 WY 99, majority on innovations and facilities

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: September 17, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf
- Accessed: 2026-12-31
- Pinpoint: ¶¶132, 139, 142-143, 153, 158, 163-167
- File: m-c-wea-2026.txt

**Fact:** Devices: not properly raised (¶132)
> [¶132] On this record, we cannot find that the State was on notice that one-to-one technology as an innovation was an issue being tried or that it impliedly consented to trial of the issue. The district court thus abused its discretion by addressing the issue and ordering the funding.

**Fact:** Rule on innovations (¶139)
> [¶139] In summary, our caselaw establishes: 1) the legislature is constitutionally required to define an adequate education, determine the resources necessary to deliver that education, and provide sufficient funding; 2) local districts are encouraged to innovate; 3) as educational needs evolve, the legislature must evaluate whether innovations developed by local school districts have become components necessary to meet state educational standards; and 4) if the legislature determines an innovation is necessary to an adequate education, it must fund the innovation on a statewide basis.

**Fact:** Level of scrutiny for innovations left open (¶142)
> We therefore decline to address what level of constitutional scrutiny would apply if the required showing had been made.18

**Fact:** Facilities timeliness ruling stands unappealed (¶153)
> The district court ruled in Plaintiffs’ favor on this issue, concluding that the legislature had not maintained a constitutionally compliant school facilities finance system because it had allowed unequal and inadequate school facilities to exist for too long. Although the State asserts that it disagrees, it has not appealed that aspect of the court’s ruling.

**Fact:** Nutrition and resource officers: no constitutional injury shown; no statewide assessment required (¶¶166-167)
> [¶166] The district court erred by requiring the legislature to fund one-to-one technology, nutrition programs, and school resource officer programs. Plaintiffs did not properly plead one-to-one technology as an innovation, and it was not tried by consent under W.R.C.P. 15(b). Applying our precedent, the record does not demonstrate that the nutrition and school resource officer programs qualified as innovations that require statewide funding. Applying our precedent, the record does not demonstrate that the failure to fund nutrition and school resource officer programs resulted in constitutional injury. [¶167] The district court also erred by ordering the State to conduct statewide assessment of school facilities for educational suitability. The administrative process adopted by the School Facilities Commission provides an acceptable means to identify and address concerns with the educational suitability of a school building.

### C10. 2026 WY 99, dissent (Gray, J., joined by Eames, D.J.)

- Type: court opinion (dissent in part; not the law)
- Issuing body: Wyoming Supreme Court
- Date: September 17, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf
- Accessed: 2026-12-31
- Pinpoint: ¶¶179-180, 182, 193, 197, 209, 223, 225, 228, 229
- File: m-c-wea-2026.txt

**Fact:** Where the dissent agreed and disagreed
> [¶179] I concur with the Majority that the district court erred in requiring the legislature to provide statewide funding for one-to-one technology, nutrition programs, and SROs; in requiring a statewide assessment of school facilities for educational suitability; and in finding the Chapter 3, section 8 process constitutionally unsound. [¶180] I respectfully dissent in all other respects.

> I would reverse the district court’s decision in its entirety.

**Fact:** No funding disparity between districts, in the dissent's view (¶197)
> There is, in fact, no funding disparities between the school districts from any cause.

**Fact:** Strict scrutiny only for wealth-based disparity (¶193)
> Under Campbell IV, strict scrutiny applies only to funding disparities between school districts caused by local wealth, i.e., wealth-based disparity.

**Fact:** The dissent's account of the trial findings (footnote 23)
> district court did not find funding disparities between the school districts. It found the legislature’s actions resulted in “disparities in the education being provided to Wyoming students

**Fact:** Proposed adequacy test (¶209)
> To be inadequate, the level of funding must prevent the school districts from providing their students a good or service in the education basket or cause a significant, systemic decline in students’ ability to meet state standards, such as a substantial, systemic decline in graduation rates or test scores.

**Fact:** ECA statute is discretionary, in the dissent's view (¶223)
> The statute expressly grants the legislature discretion to determine whether and to what extent to enact an ECA, as evidenced by the phrase “[t]o the extent specifically provided by the legislature.” The “extent” may be zero.

**Fact:** The only mention of the new statute (¶225)
> We can also take judicial notice that the LM average teacher salary increased to $75,863, effective July 1, 2026. Wyo. Stat. Ann. § 21-13-309.1(c)(xxxiv)(J) (2026).

### C11. Findings of Fact, Conclusions of Law, and Order, Wyoming Education Association v. State (district court, 2025)

- Type: court opinion (trial court order; affirmed in part and reversed in part by C7)
- Issuing body: District Court, First Judicial District, Laramie County (Froelicher, J.)
- Date: February 26, 2025
- URL: https://wyoleg.gov/Docs/SchoolFinance/123-FOF-COLFinalOrder.pdf
- Accessed: 2026-12-31
- Pinpoint: No. 2022-CV-0200788, Doc. 200-788, 186 pages; pp. 12, 182-185
- File: c-district-order.txt

**Fact:** Recapture and entitlement as the court described them (p. 12)
> When local funding resources available to a school district exceed the Funding Model guarantee, then the State recaptures the excess. Examples of local funding include revenue from property taxes and from fines and forfeitures. If the Funding Model guarantee exceeds local resources, the State makes entitlement payments to the school district to cover the difference

**Fact:** Disparity finding (p. 182). See Conflicts
> The Court finds the Plaintiffs proved the existence of disparities arising from the Funding Model and the State’s school facilities system.

**Fact:** Order (p. 185)
> IT IS THEREFORE ORDERED that the State shall modify the Funding Model and the school facilities financing system in manners consistent with this Order to assure the school financing system for operations and for school facilities are constitutional.

**Fact:** Jurisdiction retained (ended on appeal, C7 ¶168)
> IT IS FURTHER ORDERED that this Court shall maintain jurisdiction over this case until such time as the constitutional violations have been fully remedied.

### C12. Select Committee on School Finance Recalibration, October 2026 minutes (after the ruling)

- Type: agency document
- Issuing body: Wyoming Legislature, Legislative Service Office
- Date: October 2026 meeting
- URL: https://wyoleg.gov/InterimCommittee/2026/SSR-20261021830MeetingMinutes.pdf
- Accessed: 2026-12-31
- Pinpoint: p. 5
- File: m-ssr-20261021830.txt

**Fact:** Committee response: nutrition and safety drafts to be funded from the general fund (drafts, not enacted)
> The Committee discussed the Wyoming Supreme Court's recent decision and deferred consideration of the bill drafts related to funding for school nutrition programs and school safety and security. The Committee agreed to pursue revised bill drafts funding the programs from the general fund rather than the public school foundation program account.

### C13. Hinkle: Sweetwater County Planning Committee v. Hinkle, 491 P.2d 1234 (Wyo. 1971), as later opinions describe it

- Type: court opinion (quoted through later opinions; the 1971 opinion was not opened)
- Issuing body: Wyoming Supreme Court
- Date: 1971
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf
- Accessed: 2026-12-31
- Pinpoint: 2026 WY 99, ¶10; Campbell II ¶4
- File: m-c-wea-2026.txt, m-c-campbell2.txt
- No full parties, docket or order were confirmed from the 1971 opinion itself. The dispute, per Campbell II ¶4, was two school districts contesting which would include the Bairoil school district.

**Fact:** Holding as summarized in 2026
> [¶10] In 1971, we recognized Wyoming’s system of funding public schools with local property (ad valorem) taxes resulted in dramatic disparities in the educational opportunities available to students living in poorer and wealthier districts, and those disparities violated the equal protection provisions of the Wyoming Constitution.

> We held that to address these disparities, statewide wealth must fund all school districts and the legislature must divide funds derived from statewide ad valorem taxes on an equal basis between school districts.

**Fact:** Facts
> Hinkle, which involved two school districts fighting over inclusion of the Bairoil school district in their districts in order to enhance their tax bases.

## C: Scholarship suit (Degenfelder v. Wyoming Education Association)

### C19. Degenfelder v. Wyoming Education Association, 2026 WY 54 (opinion)

- Type: court opinion
- Issuing body: Wyoming Supreme Court
- Date: May 14, 2026
- URL: https://stwjbopinions.blob.core.usgovcloudapi.net/wsc-opinions/S-25-0203%200204%20Degenfelder%20v.%20WEA%20final.pdf
- Accessed: 2026-12-31
- Pinpoint: paras. 1, 3, 36-40, 42
- File: c-degenfelder-2026wy54.txt
- Note: The court's official copy, primary. Quotes were transcribed from screen images, so the quote check compares them with that transcription, not with the PDF; reread them against the PDF before publishing. Scope: the court reversed a preliminary injunction because the plaintiffs had not shown possible irreparable injury. It formed no final opinion on the merits. No dissent appears in the 17 pages.

**Fact:** What the case was, and the result

> [¶1] The Steamboat Legacy Scholarship Act (the Act) allows any parent with school-aged children in Wyoming to apply for an education savings account (ESA), which provides funds to assist with paying tuition and other educational expenses if parents choose not to send their children to public school. The Wyoming Education Association (WEA) and a group of individual plaintiffs (collectively Plaintiffs) brought a facial constitutional challenge to the Act and sought a preliminary injunction preventing its implementation and operation during the lawsuit. The district court granted the preliminary injunction, finding the Act likely violates the Wyoming Constitution and Plaintiffs would suffer an irreparable injury if the State began funding ESAs under the Act. We reverse and remand.

**Fact:** The program and its money

> [¶3] In 2025, the legislature passed the Steamboat Legacy Scholarship Act. 2025 Wyo. Sess. Laws 216–20. The Act allows eligible students, upon a parent’s application, to receive an “education savings account” (ESA) funded with up to $7,000 annually via quarterly payments from the Wyoming Superintendent of Public Instruction (the Superintendent). Wyo. Stat. Ann. § 21-2-903(a)–(c) (2025). ESAs are to be funded with money from the steamboat legacy scholarship program account, and cannot be funded with county, city, or school district tax revenues. Id. § 21-2-903(b), (d). The legislature appropriated $30 million from the general fund to fund the newly created account, 2025 Wyo. Sess. Laws 220, and the Superintendent intended to deposit money into ESAs beginning July 1, 2025.

**Fact:** Scholarship money and the funding model

> [¶36] This case is different. The funds for ESAs come from the general fund and do not affect the school funding model or the permanent school fund. See 2025 Wyo. Sess. Laws 220.

**Fact:** Not a school funding case

> [¶37] However, this case arises in a different context; it is not a school funding case. There are no allegations that funding the Act somehow constitutionally compromises public school funding. In other words, there is no possible injury to Plaintiffs simply because the legislature could have spent this money on public schools—the same could be said of any legislative appropriation that does not go toward public education.

**Fact:** Holding on injury

> [¶38] We conclude Plaintiffs did not clearly show they would suffer possible irreparable injury without an injunction preventing funds from being placed into ESAs under the Act.

**Fact:** No ruling on the merits

> [¶39] Plaintiffs’ failure to show possible irreparable harm is all that is needed to reverse the district court’s preliminary injunction ruling. There are two reasons, however, to briefly address the second preliminary injunction requirement. First, at oral argument, Intervenors asked us to hold that Plaintiffs’ arguments fail on the merits. We will not go that far.

**Fact:** No final opinion

> [¶40] Second, though we form no final opinion on the merits of Plaintiffs’ constitutional claims, two aspects of the district court’s legal analysis warrant mention.

**Fact:** Strict scrutiny

> [¶40] There are two difficulties with this approach: 1) the Act is separately funded and access to public schools remains available to all school-aged children in Wyoming; and 2) we have declined to apply strict scrutiny to every legislative measure that may affect education.

**Fact:** Disposition

> [¶42] Plaintiffs failed to clearly show they might be irreparably and personally injured absent an injunction. The district court therefore abused its discretion in granting the preliminary injunction. We reverse and remand for further proceedings consistent with this opinion.

### C14. Degenfelder v. Wyoming Education Association, 2026 WY 54, as cited in 2026 WY 99

- Type: court opinion (cited through C10; not opened)
- Issuing body: Wyoming Supreme Court
- Date: 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/WEA2026.pdf
- Accessed: 2026-12-31
- Pinpoint: 2026 WY 99, ¶207 (dissent), giving 2026 WY 54, ¶40, 589 P.3d 346, 357
- File: m-c-wea-2026.txt

**Fact:** Strict scrutiny does not reach every education measure
> [¶207] We have recently confirmed what has long been true—strict scrutiny does not necessarily apply simply because a fundamental right is involved. Degenfelder v. Wyo. Educ. Ass’n, 2026 WY 54, ¶ 40, 589 P.3d 346, 357 (Wyo. 2026) (“[W]e have declined to apply strict scrutiny to every legislative measure that may affect education.”

### C15. WyoFile, May 14, 2026: injunction reversed

- Type: secondary (news)
- Issuing body: WyoFile (Joshua Wolfson)
- Date: May 14, 2026
- URL: https://wyofile.com/wyoming-supreme-court-ends-block-on-public-money-for-private-education/
- Accessed: 2026-12-31
- File: c-wyofile-esa-may.txt

**Fact:** Unanimous reversal of the preliminary injunction
> In a unanimous ruling, the justices found that a group of parents challenging the case “failed to clearly show they might be irreparably and personally injured” if the state began funding education savings accounts under a law passed last year by the Wyoming Legislature.

**Fact:** Merits not decided
> The courts must still decide the broader legal challenge against education savings accounts. The Supreme Court ruling only affected an injunction blocking the allocation of funds amid legal proceedings.

**Fact:** What plaintiffs allege
> The lawsuit alleges that the universal voucher program violates the Wyoming Constitution by “funding private education that is not uniform and that meets none of the required constitutional standards for education.” Additionally, the plaintiffs maintain the program is unconstitutional because it allows the state to spend public money on private entities beyond the necessary support of the poor.

### C16. WyoFile, December 30, 2026: writ of review denied; case headed to trial

- Type: secondary (news)
- Issuing body: WyoFile (Katie Klingsporn)
- Date: December 30, 2026
- URL: https://wyofile.com/wyoming-supreme-court-declines-to-review-school-choice-lawsuit/
- Accessed: 2026-12-31
- File: m-wyofile-esa-dec.txt

**Fact:** December 22 denial
> In the Dec. 22 decision, the high court denied a writ of review request filed in November by defendants after District Court Judge Peter Froelicher refused for a second time to dismiss the lawsuit against Wyoming’s Steamboat Legacy Scholarship Program. That decision moved the case closer to a trial.

**Fact:** Status and Governor's recommendation
> more than 4,000 students are currently enrolled and accruing expenses — even as the court case determining its fate has yet to be resolved.

> The outpouring of testimony came in response to Gov. Mark Gordon’s recommendation to deny 2027-28 funding for the school-choice program.

## C: Other news (secondary)

### C17. WyoFile, February 26, 2025: the trial ruling

- Type: secondary (news)
- Issuing body: WyoFile (Andrew Graham)
- Date: February 26, 2025
- URL: https://wyofile.com/judge-finds-wyoming-unconstitutionally-underfunded-public-schools-orders-remedy/
- Accessed: 2026-12-31
- File: c-wyofile-trial-2025.txt

**Fact:** Ruling reported
> A Laramie County District Court judge on Wednesday ruled that the Wyoming Legislature has been unconstitutionally underfunding the state’s public schools, and ordered the state to remodel its spending on education.

### C18. WyoFile, December 30, 2026: 4 percent residential tax cap ruled unconstitutional

- Type: secondary (news). Not a school finance suit; pass to part B
- Issuing body: WyoFile (Angus M. Thuermer Jr.)
- Date: December 30, 2026
- URL: https://wyofile.com/court-nullifies-4-limit-on-wyoming-property-tax-increases-upending-levies-statewide/
- Accessed: 2026-12-31
- File: c-wyofile-4pct.txt

**Fact:** District court ruling, reported as likely to be appealed
> Wyoming’s 4% limit on residential property assessment and tax increases is unconstitutional, a judge ruled Tuesday, upending county property tax programs statewide.

> In the workup to Hibben’s decisions, involved parties indicated that any ruling would likely be appealed to the Wyoming Supreme Court.

## C: Not found

- **The 1971 Hinkle opinion** (and the 1972 order at 493 P.2d 1050). Two searches found only Justia, vLex and commercial copies; Justia refuses scripts. No wyoleg.gov copy surfaced. Page statements about Hinkle rest on C13 and C2.
- **Any rehearing petition, mandate or post-September 17, 2026 court filing in the WEA school funding case.** Two searches found none. This is not proof there is none.
- **Any other pending school finance suit** besides the scholarship suit. Two searches found none.
- **District court docket number and pleadings in the scholarship suit; the district court's November 2026 order and the December 22, 2026 order.**

## C: Needed from the owner

- Hinkle: https://law.justia.com/cases/wyoming/supreme-court/1972/119232.html (search lead, not opened; check which decision it is).
- Optional: the court docket for S-25-0136 on https://www.wyocourts.gov, to confirm no petition for rehearing and whether the opinion was revised.

## C: Conflicts

1. **Did the trial court find funding disparity between districts?** The majority says disparities had resulted (¶110). The dissent says the district court made no finding of funding disparity (¶182), only disparities in the education provided. The trial order says it found "disparities arising from the Funding Model and the State's school facilities system" (C11, p. 182), in a passage that discusses disparities in education and facilities. Attribute, do not settle.

2. **Recapture cap in art. 15, sec. 17.** Campbell I (1995) quotes a sentence limiting redistribution to not more than three-fourths of revenue above the state average yield; Campbell II (¶124) repeats 75 percent. The current constitution says "any revenue" (C1). Atlas: the clause was evidently amended after 2001; the amendment's year and text were not confirmed. Do not state a 75 percent cap as current.
3. **Campbell IV and strict scrutiny:** majority (¶¶110-117) and dissent (¶¶191-206) read it differently.
4. **Scholarship injunction date:** WyoFile (C15) says it was imposed in June; a search result (not opened) said July 2025. Use the year only.

## Part D. District data and NCES revenue

Built December 31, 2026 by the main session. Notes marked "Atlas" are the Atlas's arithmetic or reading, not a source.

### D1. Estimated SY 2026-27 School Foundation Program funding by district (LSO memo, March 11, 2026, appendix B)

- Type: agency document
- Issuing body: Wyoming Legislative Service Office (LSO)
- Date: March 11, 2026
- URL: https://wyoleg.gov/docs/SchoolFinance/20260311_K-12SchoolFinanceEndofSessionSummary_FINAL.pdf
- Accessed: 2026-12-31
- Pinpoint: appendix B, pages 6 and 7
- File: d-lso-appb-rows.txt
- Note: Estimated, before actual payments; LSO says not to budget from it. Read by table position, because the plain extraction scrambles rows. Columns in order: district; city; model ADM; school level resources; central office resources; routine maintenance and operations resources; utilities; health insurance; other foundation program funding and reimbursements; total; total per model ADM. The column names are confirmed: each statewide total equals the sum of its parts in appendix A. Atlas: the first five dollar columns add to the model amount before transportation and other reimbursements: Laramie #1 $187,315,386; Washakie #1 $17,378,805; Sublette #1 $15,821,442; Teton #1 $57,312,772; Sheridan #3 $3,353,519; Wyoming Total $1,329,139,962. The total includes money outside the guarantee (special education, retirement), so it is not the guarantee.

**Fact:** Laramie #1

> Laramie #1 | Cheyenne | 12,865 | $135,128,632 | $13,341,067 | $10,468,521 | $6,385,920 | $21,991,246 | $79,061,103 | $266,376,489 | $20,705

**Fact:** Washakie #1

> Washakie #1 | Worland | 1,058 | $11,788,032 | $1,394,702 | $1,319,106 | $571,274 | $2,305,691 | $9,680,893 | $27,059,698 | $25,582

**Fact:** Sublette #1

> Sublette #1 | Pinedale | 991 | $10,304,003 | $1,304,190 | $1,109,358 | $575,195 | $2,528,696 | $7,170,192 | $22,991,635 | $23,208

**Fact:** Teton #1

> Teton #1 | Jackson | 2,786 | $42,553,165 | $3,969,065 | $3,271,430 | $1,022,163 | $6,496,949 | $22,713,046 | $80,025,817 | $28,724

**Fact:** Sheridan #3

> Sheridan #3 | Clearmont | 80 | $2,077,857 | $592,416 | $233,745 | $106,807 | $342,694 | $1,097,201 | $4,450,720 | $55,972

**Fact:** Wyoming Total

> Wyoming Total | 86,183 | $934,030,787 | $104,648,858 | $86,836,039 | $44,316,597 | $159,307,681 | $620,884,640 | $1,950,024,603 | $22,626

### D2. State payments to districts, fiscal year 2025 (full year)

- Type: agency document
- Issuing body: Wyoming Department of Education spending report, posted by the Legislature for its December 8, 2025 meeting
- Date: fiscal year 2025
- URL: https://wyoleg.gov/InterimCommittee/2025/02-20251208205-SFP-144-FY25600900SeriesReport.pdf
- Accessed: 2026-12-31
- Pinpoint: series 600, unit 4101
- File: d-sfp-600900-fy25.txt
- Note: Actual payments. Atlas count: 46 of 48 districts received an entitlement payment (unit 4101). None is listed for Converse #1 or Sublette #1. A payment can also settle a prior year, so a small one does not prove that a district was below its guarantee. The report shows money out only, not recapture paid in.

**Fact:** Laramie County School Dist #1, entitlement payments

> 4101 LARAMIE COUNTY SCHOOL DIST #1 $97,985,213.13 W.S. 21-13-101 through W.S. 21-13-331

**Fact:** Washakie County School Dist #1, entitlement payments

> 4101 WASHAKIE COUNTY SCHOOL DIST #1 $11,092,986.41 W.S. 21-13-101 through W.S. 21-13-331

**Fact:** Teton County School Dist #1, entitlement payments

> 4101 TETON COUNTY SCHOOL DIST #1 $12,986,326.56 W.S. 21-13-101 through W.S. 21-13-331

**Fact:** Sheridan County School Dist #3, entitlement payments

> 4101 SHERIDAN COUNTY SCHOOL DIST #3 $2,701,493.15 W.S. 21-13-101 through W.S. 21-13-331

### D3. State payments to districts, fiscal year 2026 (part year)

- Type: agency document
- Issuing body: Wyoming Department of Education spending report, posted by the Legislature for its December 8, 2025 meeting
- Date: fiscal year 2026, to about late 2025
- URL: https://wyoleg.gov/InterimCommittee/2025/02-20251208205-SFP-145-FY26600900SeriesReport.pdf
- Accessed: 2026-12-31
- Pinpoint: series 600, unit 4101
- File: m-sfp-600900.txt
- Note: Part of a year; do not print as an annual amount. Atlas count: 43 of 48 districts. None is listed for Converse #1, Converse #2, Sublette #1, Sublette #9 or Sweetwater #2.

**Fact:** Laramie County School Dist #1, entitlement payments

> 4101 LARAMIE COUNTY SCHOOL DIST #1 $60,414,473.55 W.S. 21-13-101 through W.S. 21-13-331

**Fact:** Washakie County School Dist #1, entitlement payments

> 4101 WASHAKIE COUNTY SCHOOL DIST #1 $5,433,874.61 W.S. 21-13-101 through W.S. 21-13-331

**Fact:** Teton County School Dist #1, entitlement payments

> 4101 TETON COUNTY SCHOOL DIST #1 $1,372,162.97 W.S. 21-13-101 through W.S. 21-13-331

**Fact:** Sheridan County School Dist #3, entitlement payments

> 4101 SHERIDAN COUNTY SCHOOL DIST #3 $1,311,629.50 W.S. 21-13-101 through W.S. 21-13-331

### D4. 2025-26 student counts and shares of the county 6-mill levy

- Type: agency document
- Issuing body: Wyoming Department of Education
- Date: August 28, 2026
- URL: https://edu.wyoming.gov/wp-content/uploads/2025/08/FY27-6-Mill-Distribution-and-Cross-County-Calculation-8-28-2026.pdf
- Accessed: 2026-12-31
- Pinpoint: pages 1 and 2
- File: m-wde-6mill-fy27.txt
- Note: Average daily membership (ADM) for 2025-26, reported by districts as of August 26, 2026. Columns: ADM, cross-county adjustment, adjusted ADM, percent of the county levy.

**Fact:** Laramie #1

> Laramie #1 12,657.721 0.000 12,657.721 92.68%

**Fact:** Washakie #1

> Washakie #1 1,041.688 0.000 1,041.688 90.61%

**Fact:** Sublette #1

> Sublette #1 961.399 0.000 961.399 76.37%

**Fact:** Teton #1

> Teton #1 2,781.448 0.000 2,781.448 100%

**Fact:** Sheridan #3

> Sheridan #3 70.147 0.000 70.147 1.50%

**Fact:** Total State

> Total State ADM 84,722.902 84,722.902

### D5. Revenues and Expenditures for Public Elementary and Secondary Education: School Year 2023-24 (FY 2024), NCES 2026-008

- Type: agency document
- Issuing body: National Center for Education Statistics (NCES)
- Date: April 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-31
- Pinpoint: tables 1, 2, 4
- File: d-nces-fy24.txt
- Note: Table 1 is in thousands: total, local, state, federal. Wyoming: total $2,094,515,000; local $798,829,000; state $964,939,000; federal $330,746,000. Atlas shares: local 38.1, state 46.1, federal 15.8 percent. Atlas per student (amount / 91,036): total $23,008; local $8,775; state $10,600; federal $3,633. The total matches table 2. NCES sorts money by its own rules; Wyoming law calls district levies "state revenues" (W.S. 21-13-310(a)), so say which measure is used.

**Fact:** Table 1, Wyoming

> Wyoming 2,094,515 798,829 964,939 330,746 2,103,071 1,870,092 220,264 12,715

**Fact:** Table 2, Wyoming (last amount is FY 2024 revenue per student)

> Wyoming 24,221 22,773 -6.0 17 23,008 1.0

**Fact:** Table 4, Wyoming (membership, then current spending per student)

> Wyoming 91,036 20,542 11,985 7,919 1,449 982 428 1,032 2,020 1,033 976 628 9

### D6. Final Statewide Payment Model, fiscal year 2025: guarantee, local revenue, entitlement and recapture by district

- Type: agency document
- Issuing body: Wyoming Department of Education
- Date: fiscal year 2025 (school year 2024-25), Funding Model Version 3(d)
- URL: https://drive.google.com/file/d/1072raA71pkok-VWWpKVbPiquJOecqxcf/view
- Accessed: 2026-12-31
- Pinpoint: worksheet "Payment sheet details"
- File: d-wde-payment-fy25.txt
- Note: OLD model, before the 2026 recalibration. Read in the owner's Chrome. The file is named "Final", but its columns are headed "Estimated". Columns in order: district number; district; model resources before reimbursements; reimbursements; guarantee; local revenues; entitlement; entitlement as percent of guarantee; recapture. Atlas check (`check_payments.py`): in all 48 rows the guarantee equals resources plus reimbursements, and guarantee minus local revenue equals the entitlement or recapture, within a cent or so. The printed statewide row leaves out Fremont #21 for reimbursements, guarantee, local revenue and entitlement, so use the Atlas sums: guarantee $1,366,022,313.59; local revenue $1,032,345,220.97; entitlements $576,242,569.89 to 39 districts; recapture $242,565,477.27 from 9 districts. The nine: Teton #1, Converse #1, Campbell #1, Sublette #1, Converse #2, Sublette #9, Laramie #2, Sweetwater #2, Lincoln #1. D2 shows cash entitlement payments to seven of these nine in the same fiscal year; the two documents do not explain the difference.

**Fact:** Laramie #1

> 1101000 | Laramie #1 | $178,405,786.74 | $9,634,799.60 | $188,040,586.34 | $91,551,997.06 | $96,488,589.28 | 51.31% | $-

**Fact:** Washakie #1

> 2201000 | Washakie #1 | $15,573,332.35 | $758,737.43 | $16,332,069.78 | $5,506,945.96 | $10,825,123.82 | 66.28% | $-

**Fact:** Sheridan #3

> 1703000 | Sheridan #3 | $3,020,770.08 | $389,377.15 | $3,410,147.22 | $735,971.70 | $2,674,175.52 | 78.42% | $-

**Fact:** Sublette #1

> 1801000 | Sublette #1 | $15,163,441.74 | $1,608,417.92 | $16,771,859.66 | $45,107,803.38 | $- | 0.00% | $28,335,943.72

**Fact:** Teton #1

> 2001000 | Teton #1 | $50,419,738.17 | $3,815,107.32 | $54,234,845.49 | $134,030,654.73 | $- | 0.00% | $79,795,809.24

**Fact:** Converse #1

> 0501000 | Converse #1 | $22,755,664.83 | $2,031,432.84 | $24,787,097.67 | $93,462,789.81 | $- | 0.00% | $68,675,692.14

**Fact:** Campbell #1

> 0301000 | Campbell #1 | $113,076,268.15 | $12,665,955.53 | $125,742,223.68 | $162,338,493.39 | $- | 0.00% | $36,596,269.71

**Fact:** Converse #2

> 0502000 | Converse #2 | $9,462,349.37 | $847,837.31 | $10,310,186.68 | $24,897,011.46 | $- | 0.00% | $14,586,824.78

**Fact:** Sublette #9

> 1809000 | Sublette #9 | $8,328,449.14 | $518,880.19 | $8,847,329.33 | $18,480,243.30 | $- | 0.00% | $9,632,913.97

**Fact:** Laramie #2

> 1102000 | Laramie #2 | $16,165,537.77 | $2,051,667.71 | $18,217,205.48 | $20,285,332.87 | $- | 0.00% | $2,068,127.39

**Fact:** Sweetwater #2

> 1902000 | Sweetwater #2 | $31,240,260.58 | $2,328,769.74 | $33,569,030.31 | $35,606,379.90 | $- | 0.00% | $2,037,349.59

**Fact:** Lincoln #1

> 1201000 | Lincoln #1 | $9,331,483.18 | $813,373.56 | $10,144,856.74 | $10,981,403.47 | $- | 0.00% | $836,546.73

**Fact:** Fremont #21

> 0721000 | Fremont #21 | $7,588,686.66 | $544,582.69 | $8,133,269.35 | $860,833.01 | $7,272,436.34 | 89.42% | $-

**Fact:** Wyoming (printed statewide row; omits Fremont #21 in four columns)

> 7700000 | Wyoming | $1,263,851,402.10 | $101,626,328.79 | $1,357,889,044.24 | $1,031,484,387.96 | $568,970,133.55 | | $242,565,477.27

### D7. Final Statewide Payment Model, fiscal year 2025: what makes up local revenue

- Type: agency document
- Issuing body: Wyoming Department of Education
- Date: fiscal year 2025
- URL: https://drive.google.com/file/d/1072raA71pkok-VWWpKVbPiquJOecqxcf/view
- Accessed: 2026-12-31
- Pinpoint: worksheet "School District Local Revenues"
- File: d-wde-localrev-fy25.txt
- Note: Columns in order: estimated 2024-25 collections from the 25 and 6 mills; other prior-year revenue counted; prior-year mill excess counted; prior-year mill shortfall (shown, not subtracted in the total); total. Atlas: the first three amounts add to the total for each district shown.

**Fact:** Laramie #1

> Laramie #1 | $79,017,723.00 | $12,534,274.06 | $0.00 | $363,410.01 | $91,551,997.06

**Fact:** Washakie #1

> Washakie #1 | $4,312,500.00 | $1,194,445.96 | $0.00 | $37,408.18 | $5,506,945.96

**Fact:** Sublette #1

> Sublette #1 | $42,378,096.27 | $2,562,918.26 | $166,788.85 | $0.00 | $45,107,803.38

**Fact:** Teton #1

> Teton #1 | $126,817,660.49 | $7,212,994.24 | $0.00 | $1,481,889.53 | $134,030,654.73

**Fact:** Sheridan #3

> Sheridan #3 | $629,936.38 | $106,035.32 | $0.00 | $12,140.02 | $735,971.70

### D8. Department of Revenue, 2026 Annual Report

- Type: agency document
- Issuing body: Wyoming Department of Revenue
- Date: file dated September 29, 2026
- URL: https://drive.google.com/file/d/16k2mqwVfabA8AleQYQkHvgGmM2HAivaY/view
- Accessed: 2026-12-31
- Pinpoint: PDF pages 35, 47, 48, 51, 54 (printed 26, 38, 39, 42, 45)
- File: d-dor-2026.txt
- Note: School levies are listed by COUNTY, not by school district. Campbell and Teton counties each have one district, so those rows are also district figures. Page 35 columns: 12 state mills; 6 county mills; 25 district mills; then smaller levies; total. Atlas: oil, natural gas, coal, trona, bentonite, sand and gravel, other minerals and uranium sum to 41.011 percent of 2026 taxable value, which agrees with B25. Pages 50 and 51 give slightly different Laramie County mill rates (71.833 and 71.633), so their statewide totals differ; page 51 is quoted. Exemption amounts are for all property taxes, not school taxes.

**Fact:** Statewide school levies, 2026

> Totals 342,314,258 171,157,129 713,154,707 13,693,397 1,858,106 25,917,022 4,243,142 1,272,337,761

**Fact:** Teton County

> Teton 49,332,468 24,666,234 102,775,974 1,027,760 2,055,519 179,857,955

**Fact:** Campbell County

> Campbell 58,698,367 29,349,184 122,288,266 2,445,765 4,891,531 217,673,113

**Fact:** Laramie County

> Laramie 31,157,545 15,578,773 64,911,552 2,596,462 114,244,332

**Fact:** Sublette County

> Sublette 24,456,639 12,228,320 50,951,332 1,515,754 2,038,054 91,190,099

**Fact:** Washakie County

> Washakie 1,957,782 978,891 4,078,712 163,148 7,178,533

**Fact:** Total assessed value

> Total Assessed Valuation 28,526,188,025

**Fact:** Foundation program levy

> Foundation Program Fund Levy, in Mills 12.000

**Fact:** Residential share of taxable value

> 1 Residential 33.299

**Fact:** Oil share

> 2 Oil 20.636

**Fact:** Statewide exemptions and estimated tax

> Totals -860,192,502 -$53,660,307 -462,091,214 -$31,600,132 -797,179,845 -$53,252,764 -$138,513,203

## D: Not found

- The enacted 2026-27 model workbook.
- Assessed value by school district. The 2026 revenue report gives it by county only.

## D: Needed from the owner

- The enacted 2026-27 model workbook, by request to the Legislative Service Office.

