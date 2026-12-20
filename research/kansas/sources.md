# Kansas source packet

State: Kansas (KS)
Packet compiled: 2026-12-19 (all sources accessed that day)
Compiled by: three source-researcher runs (Part A, formula and current figures; Part B, revenue and reform legislation; Part C, court cases) and additions by the main session (Part D). No page text is drafted here.

## How these sources were retrieved

- Plain requests only: no browser headers, proxies or fetch services. kscourts.gov and kslpa.gov (Legislative Post Audit) refuse plain requests and were not requested.
- **Gannon IV to VII, the 2024 order and the mandate:** the court's official copies, downloaded by the owner. Pinpoints are PDF pages.
- **Earlier opinions:** Harvard Caselaw Access Project (static.case.law). Pinpoints are reporter pages.
- `File:` names the text in `research/kansas/source-text/` that each quote was checked against.

## Cautions for drafting

- **OCR errors.** HCAP opinion text has misread words ("die" or "tire" for "the"). Quotes here keep them so the script can match. Never carry such an error onto the page: paraphrase, or check the word against the opinion.
- **Struck language.** Enrolled bills and session-law pages print deleted and inserted words together. Quotes labelled "struck" are not law. Take current law from the K.S.A. sections.
- **Transcribed by eye.** D4 and D5 come from image-only PDFs. The script checks them only against the transcription; the owner confirmed both against the PDFs on 2026-12-20.
- **Conflicts.** Each part ends with a list of what was not found and where sources disagree. Read all four lists before drafting.

## Verification

- **Quotes:** `node research/kansas/tools/check-quotes.mjs research/kansas/sources.md` compares each blockquote with its source text after collapsing whitespace. Result on 2026-12-19: 776 checked, 0 missing (Part A 179, Part B 180, Part C 396, Part D 21). The script was tested on a copy with two altered quotes and caught both.
- **Court page numbers:** `python3 -I research/kansas/tools/check-pages.py research/kansas/sources.md research/kansas/source-text` compares each opinion quote with the page cited. 376 match. 5 print as differing because the same opening words also appear on an earlier page; the cited pages were checked and are right. 30 could not be tested by script.

---

# Kansas source packet, Part A: the formula and current figures

Researcher: source-researcher. Accessed 2026-12-19. No page text is drafted here. Statute pages are the ksrevisor.gov text displayed on 2026-12-19 (they cite "K.S.A. 2026 Supp."); each entry gives the history line printed on the page.

## Part A: Formula, weightings, special education, expiration, current figures

# Stage 1: K.S.A. 72-5131 to 72-5176 (the act)

### A1. K.S.A. 72-5131, citation of act

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0031.html
- Accessed: 2026-12-19
- File: ksa-72-5131.txt

**Fact:** 72-5131 — Name of the act

> 72-5131. Citation of act. K.S.A. 72-5131 et seq., and amendments thereto, shall be known and may be cited as the Kansas school equity and enhancement act.

**Fact:** 72-5131 history — History line

> History: L. 2017, ch. 95, § 3; L. 2019, ch. 19, § 9; L. 2021, ch. 114, § 17; July 1.

### A2. K.S.A. 72-5132, definitions

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0032.html
- Accessed: 2026-12-19
- File: ksa-72-5132.txt
- Note: The page prints BASE amounts only through 2022-23 and then the CPI rule. Definitions (d),(q),(f),(u),(r),(gg),(ll),(dd),(b),(j) each point to the section that computes the weighting.

**Fact:** 72-5132(a) — Adjusted enrollment; the eleven weightings named

> (a) "Adjusted enrollment" means the enrollment of a school district, excluding the remote enrollment determined pursuant to K.S.A. 2026 Supp. 72-5180, and amendments thereto, adjusted by adding the following weightings, if any, to the enrollment of a school district: At-risk student weighting; bilingual weighting; career technical education weighting; high-density at-risk student weighting; high enrollment weighting; low enrollment weighting; school facilities weighting; ancillary school facilities weighting; cost-of-living weighting; special education and related services weighting; and transportation weighting.

**Fact:** 72-5132(e) — BASE aid defined; amounts 2018-19 to 2022-23; CPI rule from 2023-24

> (e) "Base aid for student excellence" or "BASE aid" means an amount appropriated by the legislature in a fiscal year for the designated year. The amount of BASE aid shall be as follows: (1) For school year 2018-2019, $4,165; (2) for school year 2019-2020, $4,436; (3) for school year 2020-2021, $4,569; (4) for school year 2021-2022, $4,706; (5) for school year 2022-2023, $4,846; and (6) for school year 2023-2024, and each school year thereafter, the BASE aid shall be the BASE aid amount for the immediately preceding school year plus an amount equal to the average percentage increase in the consumer price index for all urban consumers in the midwest region as published by the bureau of labor statistics of the United States department of labor during the three immediately preceding school years rounded to the nearest whole dollar amount.

**Fact:** 72-5132(kk) — Total foundation aid

> (kk) "Total foundation aid" means an amount equal to the product obtained by multiplying the BASE aid by the adjusted enrollment of a school district.

**Fact:** 72-5132(ii) — State foundation aid

> (ii) "State foundation aid" means the amount of aid distributed to a school district as determined by the state board pursuant to K.S.A. 72-5134, and amendments thereto.

**Fact:** 72-5132(t) — Local foundation aid (seven components)

> (t) "Local foundation aid" means the sum of the following amounts: (1) An amount equal to any unexpended and unencumbered balance remaining in the general fund of the school district, except moneys received by the school district and authorized to be expended for the purposes specified in K.S.A. 72-5168, and amendments thereto; (2) an amount equal to any remaining proceeds from taxes levied under authority of K.S.A. 72-7056 and 72-7072, prior to their repeal; (3) an amount equal to the amount deposited in the general fund in the current school year from moneys received in such school year by the school district under the provisions of K.S.A. 72-3123(a), and amendments thereto; (4) an amount equal to the amount deposited in the general fund in the current school year from moneys received in such school year by the school district pursuant to contracts made and entered into under authority of K.S.A. 72-3125, and amendments thereto; (5) an amount equal to the amount credited to the general fund in the current school year from moneys distributed in such school year to the school district under the provisions of articles 17 and 34 of chapter 12 of the Kansas Statutes Annotated, and amendments thereto, and under the provisions of articles 42 and 51 of chapter 79 of the Kansas Statutes Annotated, and amendments thereto; (6) an amount equal to the amount of payments received by the school district under the provisions of K.S.A. 72-3423, and amendments thereto; and (7) an amount equal to the amount of any grant received by the school district under the provisions of K.S.A. 72-3425, and amendments thereto.

**Fact:** 72-5132(l) — Enrollment: greater-of choices (current year, preceding year, military, 2024-25), kindergarten, foreign exchange

> (l) (1) "Enrollment" means, except as provided in K.S.A. 2026 Supp. 72-5180, and amendments thereto, whichever is the greater of: (A) The number of students regularly enrolled in kindergarten and grades one through 12 in the school district on September 20 of the current school year plus the number of preschool-aged at-risk students regularly enrolled in the school district on September 20 of the current school year; (B) the number of students regularly enrolled in kindergarten and grades one through 12 in the school district on September 20 of the preceding school year plus the number of preschool-aged at-risk students regularly enrolled in the school district on September 20 of the current school year; (C) for any school district that has a military student, as that term is defined in K.S.A. 72-5139, and amendments thereto, enrolled in such district, and that received federal impact aid for the preceding school year, if the enrollment in such school district in the preceding school year has decreased from enrollment in the second preceding school year, the enrollment of the school district in the current school year means whichever is the greater of: (i) The enrollment amounts determined under subparagraphs (A) or (B); or (ii) the sum of the number of preschool-aged at-risk students regularly enrolled in the school district on September 20 of the preceding school year and the arithmetic mean of the sum of: (a) The number of students regularly enrolled in kindergarten and grades one through 12 in the school district on September 20 of the preceding school year; (b) the number of students regularly enrolled in kindergarten and grades one through 12 in the school district on September 20 of the second preceding school year; and (c) the number of students regularly enrolled in kindergarten and grades one through 12 in the school district on September 20 of the third preceding school year; or (D) for school year 2024-2025, the number of preschool-aged at-risk students regularly enrolled in the school district on September 20 of the current school year and the arithmetic mean of the sum of: (i) The number of students regularly enrolled in kindergarten and grades one through 12 in the school district on September 20 of the preceding school year; and (ii) the number of students regularly enrolled in kindergarten and grades one through 12 in the school district on September 20 of the second preceding school year. (2) When enrollment is determined under paragraph (1), if the school district begins to offer kindergarten on a full-time basis in such school year, students regularly enrolled in kindergarten in the school district in the preceding school year shall be counted as one student regardless of actual attendance during such preceding school year. (3) A foreign exchange student shall not be counted in the enrollment of a school district unless such student was regularly enrolled on September 20 and attending kindergarten or any of the grades one through 12 maintained by the district for at least one semester or two quarters, or the equivalent thereof.

**Fact:** 72-5132(c) — At-risk student

> (c) (1) "At-risk student" means a student who is eligible for free meals under the national school lunch act, and who is enrolled in a school district that maintains an approved at-risk student assistance program. (2) "At-risk student" does not include any student enrolled in any of the grades one through 12 who is in attendance less than full time, or any student who is over 19 years of age. The provisions of this paragraph shall not apply to any student who has an individualized education program.

**Fact:** 72-5132(x) — Preschool-aged at-risk student

> (x) "Preschool-aged at-risk student" means an at-risk student who has attained the age of three years, is under the age of eligibility for attendance at kindergarten, and has been selected by the state board in accordance with guidelines governing the selection of students for participation in head start programs.

**Fact:** 72-5132(jj) — Student: how students are counted (full time, 1/2 counts, part-time, postsecondary, CTE, virtual, remote, nonresident)

> (jj) (1) "Student" means any person who is regularly enrolled in a school district and attending kindergarten or any of the grades one through 12 maintained by the school district or who is regularly enrolled in a school district and attending kindergarten or any of the grades one through 12 in another school district in accordance with an agreement entered into under authority of K.S.A. 72-13,101, and amendments thereto, or who is regularly enrolled in a school district and attending special education services provided for preschool-aged exceptional children by the school district. (2) (A) Except as otherwise provided in this subsection, the following shall be counted as one student: (i) A student in attendance full time; and (ii) a student enrolled in a school district and attending special education and related services, provided for by the school district. (B) The following shall be counted as 1/2 student: (i) A student enrolled in a school district and attending special education and related services for preschool-aged exceptional children provided for by the school district; and (ii) a preschool-aged at-risk student enrolled in a school district and receiving services under an approved at-risk student assistance plan maintained by the school district. (C) A student in attendance part-time shall be counted as that proportion of one student, to the nearest 1/10, that the student's attendance bears to full-time attendance. (D) A student enrolled in and attending an institution of postsecondary education that is authorized under the laws of this state to award academic degrees shall be counted as one student if the student's postsecondary education enrollment and attendance together with the student's attendance in either of the grades 11 or 12 is at least 5/6 time, otherwise the student shall be counted as that proportion of one student, to the nearest 1/10, that the total time of the student's postsecondary education attendance and attendance in grades 11 or 12, as applicable, bears to full-time attendance. (E) A student enrolled in and attending a technical college, a career technical education program of a community college or other approved career technical education program shall be counted as one student, if the student's career technical education attendance together with the student's attendance in any of grades nine through 12 is at least 5/6 time, otherwise the student shall be counted as that proportion of one student, to the nearest 1/10, that the total time of the student's career technical education attendance and attendance in any of grades nine through 12 bears to full-time attendance. (F) A student enrolled in a school district and attending a non-virtual school and also attending a virtual school shall be counted as that proportion of one student, to the nearest 1/10, that the student's attendance at the non-virtual school bears to full-time attendance. (G) A student enrolled in a school district and attending special education and related services provided for by the school district and also attending a virtual school shall be counted as that proportion of one student, to the nearest 1/10, that the student's attendance at the non-virtual school bears to full-time attendance. (H) A student enrolled in a school district and attending school on a part-time basis through remote learning and also attending school in person on a part-time basis shall be counted as that proportion of one student, to the nearest 1/10, that the student's in-person attendance bears to full-time attendance. (I) A student enrolled in a school district who is not a resident of Kansas shall be counted as 1/2 of a student. This subparagraph shall not apply to: (i) A student whose parent or legal guardian is an employee of the school district where such student is enrolled; or (ii) a student who attended public school in Kansas during school year 2016-2017 and who attended public school in Kansas during the immediately preceding school year. (3) The following shall not be counted as a student: (A) An individual residing at the Flint Hills job corps center; (B) except as provided in paragraph (2), an individual confined in and receiving educational services provided for by a school district at a juvenile detention facility; and (C) an individual enrolled in a school district but housed, maintained and receiving educational services at a state institution or a psychiatric residential treatment facility. (4) A student enrolled in virtual school pursuant to K.S.A. 72-3711 et seq., and amendments thereto, shall be counted in accordance with the provisions of K.S.A. 72-3715, and amendments thereto. (5) A student enrolled in a school district who attends school through remote learning shall be counted in accordance with the provisions of this section and K.S.A. 2026 Supp. 72-5180, and amendments thereto.

**Fact:** 72-5132(aa)-(bb) — Remote enrollment; remote learning

> (aa) (1) "Remote enrollment" means the number of students regularly enrolled in kindergarten and grades one through 12 in the school district who attended school through remote learning in excess of the remote learning limitations provided in K.S.A. 2026 Supp. 72-5180, and amendments thereto. (2) This subsection shall not apply in any school year prior to the 2021-2022 school year. (bb) (1) "Remote learning" means a method of providing education in which the student, although regularly enrolled in a school district, does not physically attend the attendance center such student would otherwise attend in person on a full-time basis and curriculum and instruction are prepared, provided and supervised by teachers and staff of such school district to approximate the student learning experience that would take place in the attendance center classroom. (2) "Remote learning" does not include virtual school as such term is defined in K.S.A. 72-3712, and amendments thereto. (3) This subsection shall not apply in any school year prior to the 2021-2022 school year.

**Fact:** 72-5132(d) — At-risk student weighting defined

> (d) "At-risk student weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5151(a), and amendments thereto, on the basis of costs attributable to the maintenance of at-risk educational programs by such school districts.

**Fact:** 72-5132(q) — High-density at-risk weighting defined

> (q) "High-density at-risk student weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5151(b), and amendments thereto, on the basis of costs attributable to the maintenance of at-risk educational programs by such school districts.

**Fact:** 72-5132(f) — Bilingual weighting defined

> (f) "Bilingual weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5150, and amendments thereto, on the basis of costs attributable to the maintenance of bilingual educational programs by such school districts.

**Fact:** 72-5132(u) — Low enrollment weighting defined

> (u) "Low enrollment weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5149(a), and amendments thereto, on the basis of costs attributable to maintenance of educational programs by such school districts.

**Fact:** 72-5132(r) — High enrollment weighting defined

> (r) "High enrollment weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5149(b), and amendments thereto, on the basis of costs attributable to maintenance of educational programs by such school districts.

**Fact:** 72-5132(gg) — Special education and related services weighting defined

> (gg) "Special education and related services weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5157, and amendments thereto, on the basis of costs attributable to the maintenance of special education and related services by such school districts.

**Fact:** 72-5132(ll) — Transportation weighting defined

> (ll) "Transportation weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5148, and amendments thereto, on the basis of costs attributable to the provision or furnishing of transportation.

**Fact:** 72-5132(dd) — School facilities weighting defined

> (dd) "School facilities weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5156, and amendments thereto, on the basis of costs attributable to commencing operation of one or more new school facilities by such school districts.

**Fact:** 72-5132(b) — Ancillary school facilities weighting defined

> (b) "Ancillary school facilities weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5158, and amendments thereto, on the basis of costs attributable to commencing operation of one or more new school facilities by such school districts.

**Fact:** 72-5132(j) — Cost-of-living weighting defined

> (j) "Cost-of-living weighting" means an addend component assigned to the enrollment of school districts pursuant to K.S.A. 72-5159, and amendments thereto, on the basis of costs attributable to the cost of living in such school districts.

**Fact:** 72-5132(mm) — Virtual school

> (mm) "Virtual school" means the same as such term is defined in K.S.A. 72-3712, and amendments thereto.

**Fact:** 72-5132 history — History line

> History: L. 2017, ch. 95, § 4; L. 2018, ch. 57, § 2; L. 2018, ch. 70, § 4; L. 2019, ch. 19, § 10; L. 2021, ch. 114, § 18; L. 2022, ch. 94, § 22; L. 2024, ch. 62, § 1; July 1.

### A3. K.S.A. 72-5133, state school district finance fund

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0033.html
- Accessed: 2026-12-19
- File: ksa-72-5133.txt

**Fact:** 72-5133(a)-(c) — Fund contents, purpose, and distribution as state foundation aid

> 72-5133. Same; state school district finance fund. (a) The state school district finance fund, established by K.S.A. 1991 Supp. 72-7081, prior to its repeal, is hereby continued in existence and shall consist of: (1) All moneys credited to such fund under K.S.A. 2017 Supp. 72-6463 through 72-6481, prior to July 1, 2017; and (2) all amounts transferred to such fund under K.S.A. 72-5136, 72-5142, 72-5143, 72-5158, 72-5159 and 72-5160, and amendments thereto. (b) The state school district finance fund shall be used for the purpose of school district finance and for no other governmental purpose. It is the intent of the legislature that the fund shall remain intact and inviolate for such purpose, and moneys in the fund shall not be subject to the provisions of K.S.A. 75-3722, 75-3725a and 75-3726a, and amendments thereto. (c) Amounts in the state school district finance fund shall be allocated and distributed to school districts as a portion of state foundation aid provided for under this act.

**Fact:** 72-5133 history — History line

> History: L. 2017, ch. 95, § 5; L. 2018, ch. 57, § 3; July 1.

### A4. K.S.A. 72-5134, determination of state foundation aid

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0034.html
- Accessed: 2026-12-19
- File: ksa-72-5134.txt

**Fact:** 72-5134 — Entitlement: state foundation aid is total foundation aid minus local foundation aid; zero if local exceeds total

> 72-5134. Same; determination of state foundation aid. In each school year, the state board shall determine the amount of state foundation aid for each school district for such school year. The state board shall determine the amount of the school district's local foundation aid for the school year. If the amount of the school district's local foundation aid is greater than the amount of total foundation aid determined for the school district for the school year, the school district shall not receive state foundation aid in any amount. If the amount of the school district's local foundation aid is less than the amount of total foundation aid determined for the school district for the school year, the state board shall subtract the amount of the school district's local foundation aid from the amount of total foundation aid. The remainder is the amount of state foundation aid the school district shall receive for the school year.

**Fact:** 72-5134 history — History line

> History: L. 2017, ch. 95, § 6; July 1.

### A5. K.S.A. 72-5135, distribution of state foundation aid

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0035.html
- Accessed: 2026-12-19
- File: ksa-72-5135.txt

**Fact:** 72-5135(a)-(c) — Monthly payments July to May by need; June pays the balance

> 72-5135. Distribution of state foundation aid. (a) The distribution of state foundation aid under this act shall be made in accordance with appropriation acts each year as provided in this section. (b) (1) In the months of July through May of each school year, the state board shall determine the amount of state foundation aid that will be required by each school district to maintain operations in each such month. In making such determination, the state board shall take into consideration the school district's access to local foundation aid and the obligations of the general fund that must be satisfied during the month. The amount determined by the state board under this provision is the amount of state foundation aid that will be distributed to the school district in the months of July through May. (2) In the month of June of each school year, payment shall be made of the full amount of the state foundation aid determined for the school year less the sum of the monthly payments made in the months of July through May pursuant to subsection (b)(1). (c) Payments of state foundation aid shall be distributed to school districts once each month on the dates prescribed by the state board. The state board shall certify to the director of accounts and reports the amount due as state foundation aid to each school district in each of the months of July through June. Such certification, and the amount of state foundation aid payable from the state general fund, shall be approved by the director of the budget. The director of accounts and reports shall draw warrants on the state treasurer payable to the school district treasurer of each school district, pursuant to vouchers approved by the state board. Upon receipt of such warrant, each school district treasurer shall deposit the amount of state foundation aid in the general fund of the school district.

**Fact:** 72-5135 history — History line

> History: L. 2017, ch. 95, § 7; L. 2022, ch. 94, § 23; July 1.

### A6. K.S.A. 72-5137, certification of enrollment

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0037.html
- Accessed: 2026-12-19
- File: ksa-72-5137.txt

**Fact:** 72-5137 — Enrollment report due October 10, by category

> 72-5137. Certification of enrollment and budget. On or before October 10 of each school year, the clerk or superintendent of each school district shall certify under oath to the state board a report showing the total enrollment of the school district by grades maintained in the schools of the school district and such other reports as the state board may require. Each such report shall show postsecondary education enrollment, career technical education enrollment, special education enrollment, bilingual education enrollment, at-risk student enrollment and virtual school enrollment in such detail and form as is specified by the state board.

### A7. K.S.A. 72-5138 and 72-5139, enrollment adjustments (disaster, military)

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0038.html
- Accessed: 2026-12-19
- File: ksa-72-5138.txt
- Note: 72-5139 is at https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0039.html (file ksa-72-5139.txt); quoted in the next entry.

**Fact:** 72-5138(a)-(b) — Disaster enrollment decline: greater of four-year average or enrollment

> 72-5138. Same; enrollment adjustments due to decreases resulting from disasters. (a) If the state board determines that the enrollment of a school district in the preceding school year decreased from the enrollment in the second preceding school year and that a disaster contributed to such decrease, the enrollment of such school district in the second school year following the school year in which the enrollment of the school district was first affected by the disaster shall be the greater of: (1) The enrollment of preschool-aged at-risk students, if any, plus the average of the enrollment for the current and the preceding three school years, excluding the enrollment of preschool-aged at-risk students in each such year; or (2) the enrollment of the school district, as defined in K.S.A. 72-5132, and amendments thereto. (b) As used in this section, "disaster" means the occurrence of widespread or severe damage, injury or loss of life or property resulting from flood, earthquake, tornado, wind, storm, drought, blight or infestation.

### A8. K.S.A. 72-5139, enrollment adjustment for military students

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0039.html
- Accessed: 2026-12-19
- File: ksa-72-5139.txt

**Fact:** 72-5139(a)-(c) — Military students enrolled by February 20 added to enrollment (25 or more, or 1%)

> 72-5139. Same; enrollment adjustment for military students. (a) Each school year, the state board shall: (1) Determine the number of students enrolled in each school district on September 20; and (2) determine the number of military students enrolled in each school district on February 20, who were not enrolled on the preceding September 20. (b) If the number obtained under subsection (a)(2) is 25 or more, or such number is at least 1% of the number determined under subsection (a)(1), an amount equal to the number obtained under subsection (a)(2) shall be added to the number determined under subsection (a)(1). The resulting sum is the enrollment of the school district. (c) The state board shall recompute the adjusted enrollment of the school district and the general fund budget of the school district based on the enrollment as determined under this section.

### A9. K.S.A. 72-5141, total foundation aid after consolidation (transition guarantee)

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0041.html
- Accessed: 2026-12-19
- File: ksa-72-5141.txt

**Fact:** 72-5141(a)(1)-(2) — Consolidated district: sum of former districts; hold-harmless for two years if a former district had under 150 students

> 72-5141. Same; school district formed by consolidation or disorganization, determination of total foundation aid. (a) (1) For the purposes of this act, the total foundation aid for any school district formed by consolidation in accordance with the statutory provisions contained in article 7 of chapter 72 of the Kansas Statutes Annotated, and amendments thereto, shall be computed by the state board by determining the amount of the total foundation aid each of the former school districts that comprise the consolidated school district received in the school year preceding the date the consolidation was completed, and calculating the sum of such amounts. The sum is the total foundation aid of the consolidated school district for the school year in which the consolidation was completed. (2) If any of the former school districts had an enrollment of less than 150 students in the school year preceding the consolidation, the total foundation aid of the newly consolidated school district for the two school years following the school year in which the consolidation was completed shall be the greater of: (A) The amount received in the school year in which the consolidation was completed; or (B) the amount the school district would receive under this act.

### A10. K.S.A. 72-5142, statewide levy

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0042.html
- Accessed: 2026-12-19
- File: ksa-72-5142.txt
- Note: Only as far as it supplies local foundation money inside the formula; the levy and residential exemption belong to Part B.

**Fact:** 72-5142(a)-(c) — Statewide levy: purpose, 20 mills in 2025-26 and 2026-27, proceeds remitted to the state fund

> 72-5142. School district ad valorem tax levy; purposes; rate; disposition of proceeds. (a) The board of education of each school district shall levy an ad valorem tax upon the taxable tangible property of the school district in the school years specified in subsection (b) for the purpose of: (1) Financing that portion of the school district's general fund budget that is not financed from any other source provided by law; (2) paying a portion of the costs of operating and maintaining public schools in partial fulfillment of the constitutional obligation of the legislature to finance the educational interests of the state; and (3) with respect to any redevelopment school district established prior to July 1, 1997, pursuant to K.S.A. 12-1771, and amendments thereto, paying a portion of the principal and interest on bonds issued by cities under authority of K.S.A. 12-1774, and amendments thereto, for the financing of redevelopment projects upon property located within the school district. (b) The tax required under subsection (a) shall be levied at a rate of 20 mills in the school years 2025-2026 and 2026-2027. (c) The proceeds from the tax levied by a district under authority of this section, except the proceeds of such tax levied for the purpose described in subsection (a)(3), shall be remitted to the state treasurer in accordance with the provisions of K.S.A. 75-4215, and amendments thereto. Upon receipt of each such remittance, the state treasurer shall deposit the entire amount in the state treasury to the credit of the state school district finance fund.

**Fact:** 72-5142 history — History line

> History: L. 2017, ch. 95, § 14; L. 2019, ch. 19, § 11; L. 2021, ch. 115, § 3; L. 2023, ch. 98, § 15; L. 2025, ch. 128, § 1; May 8.

### A11. K.S.A. 72-5148, transportation weighting

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0048.html
- Accessed: 2026-12-19
- File: ksa-72-5148.txt

**Fact:** 72-5148(a)(1) — Calculation steps

> 72-5148. Same; transportation weighting. (a) (1) The transportation weighting of each school district shall be determined by the state board as follows: (A) Divide the BASE aid amount for the current school year by the BASE aid amount for school year 2018-2019*; (B) multiply the number of transported students by the per capita allowance that corresponds to the density figure for the school district as determined in subsection (a)(2); (C) multiply the product obtained under subsection (a)(1)(B) by 1.00; (D) multiply the product obtained under subsection (a)(1)(C) by the quotient obtained under subsection (a)(1)(A); (E) divide the product obtained under subsection (a)(1)(D) by the current year BASE amount. The result is the transportation weighting of the school district.

**Fact:** 72-5148(a)(2) — Per capita allowance chart (density figure to dollars)

> Density Figure Range Per Capita Allowance 0.000 - 0.059 $1,620 0.060 - 0.069 $1,580 0.070 - 0.079 $1,540 0.080 - 0.089 $1,500 0.090 - 0.099 $1,480 0.100 - 0.109 $1,450 0.110 - 0.119 $1,430 0.120 - 0.129 $1,410 0.130 - 0.139 $1,390 0.140 - 0.149 $1,370 0.150 - 0.159 $1,350 0.160 - 0.169 $1,340 0.170 - 0.179 $1,320 0.180 - 0.199 $1,300 0.200 - 0.209 $1,290 0.210 - 0.219 $1,270 0.220 - 0.239 $1,250 0.240 - 0.269 $1,230 0.270 - 0.289 $1,210 0.290 - 0.319 $1,190 0.320 - 0.349 $1,170 0.350 - 0.389 $1,150 0.390 - 0.429 $1,130 0.430 - 0.469 $1,110 0.470 - 0.519 $1,090 0.520 - 0.579 $1,070 0.580 - 0.639 $1,050 0.640 - 0.709 $1,030 0.710 - 0.789 $1,010 0.790 - 0.879 $990 0.880 - 0.989 $970 0.990 - 1.109 $950 1.110 - 1.249 $930 1.250 - 1.399 $910 1.400 - 1.589 $890 1.590 - 1.799 $870 1.800 - 2.039 $850 2.040 - 2.319 $830 2.320 - 2.659 $810 2.660 - 3.049 $790 3.050 - 3.509 $770 3.510 - 4.049 $750 4.050 - 4.699 $730 4.700 - 5.469 $710 5.470 - 6.399 $690 6.400 - 7.519 $670 7.520 - 8.879 $650 8.880 - 10.549 $630 10.550 - 12.589 $610 12.590 - 15.129 $590 15.130 - 18.289 $570 18.290 + $550

**Fact:** 72-5148(b) — Phase-out of 2016-17 floor; 110 percent cap

> (b) (1) For school years 2017-2018 through 2020-2021, the transportation weighting of the school district shall be either the product determined under subsection (a)(1)(E), or that portion of such school district's general state aid for school year 2016-2017 that was attributable to the school district's transportation weighting, whichever is greater. (2) For school year 2021-2022, and each school year thereafter, the transportation weighting of the school district shall be the product determined under subsection (a)(1)(E). (3) In no event shall the transportation weighting of the school district result in the portion of such school district's state foundation aid attributable to the transportation weighting being in excess of 110% of such school district's total expenditures from all funds for transporting students for the immediately preceding school year.

**Fact:** 72-5148(d) — Density figure and transported students defined

> (d) As used in this section: (1) "Density figure" means the area of the school district in square miles divided by the number of transported students. (2) "Transported students" means the number of students who were included in the enrollment of the school district in the preceding year who resided 21/2 miles or more by the usually traveled road from the school building such students attended and for whom transportation was made available.

**Fact:** 72-5148 history — History line

> History: L. 2017, ch. 95, § 20; L. 2018, ch. 57, § 6; July 1.

### A12. K.S.A. 72-5149, low and high enrollment weightings

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0049.html
- Accessed: 2026-12-19
- File: ksa-72-5149.txt

**Fact:** 72-5149(a)-(c) — Low enrollment (under 1,622), high enrollment (1,622 and over), and the attachment/closed-building exception

> 72-5149. Low enrollment weighting; high enrollment weighting. (a) Except as provided in subsection (c), the low enrollment weighting of each school district shall be determined by the state board as follows: (1) For school districts with an enrollment of fewer than 100 students, multiply the enrollment of the school district by 1.014331. The resulting product is the low enrollment weighting of the school district; (2) for school districts with an enrollment of at least 100 students, but fewer than 300 students: (A) Subtract 100 from the enrollment of the school district; (B) multiply the difference obtained under subsection (a)(2)(A) by 9.655; (C) subtract the product obtained under subsection (a)(2)(B) from 7,337; (D) divide the difference obtained under subsection (a)(2)(C) by 3,642.4; (E) subtract one from the quotient obtained under subsection (a)(2)(D); and (F) multiply the difference obtained under subsection (a)(2)(E) by the enrollment of the school district. The resulting product is the low enrollment weighting of the school district; (3) for school districts with an enrollment of at least 300 students, but fewer than 1,622 students: (A) Subtract 300 from the enrollment of the school district; (B) multiply the difference obtained under subsection (a)(3)(A) by 1.2375; (C) subtract the product obtained under subsection (a)(3)(B) from 5,406; (D) divide the difference obtained under subsection (a)(3)(C) by 3,642.4; (E) subtract one from the quotient obtained under subsection (a)(3)(D); and (F) multiply the difference obtained under subsection (a)(3)(E) by the enrollment of the school district. The resulting product is the low enrollment weighting of the school district. (b) For school districts with an enrollment of at least 1,622 students, multiply the enrollment of the school district by 0.03504. The resulting product is the high enrollment weighting of the school district. (c) Any school district that receives the low enrollment weighting and attaches territory of all or part of a disorganized school district or accepts students in the current school year who attended a school building that was closed by another school district pursuant to K.S.A. 72-1431, and amendments thereto, in the preceding school year shall maintain the low enrollment weighting factor such school district received in the school year immediately preceding such attachment or acceptance for the next three succeeding school years or may receive the low enrollment weighting factor determined pursuant to subsection (a), whichever is greater.

**Fact:** 72-5149 history — History line

> History: L. 2017, ch. 95, § 21; L. 2018, ch. 57, § 7; L. 2023, ch. 98, § 16; July 1.

### A13. K.S.A. 72-5150, bilingual weighting

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0050.html
- Accessed: 2026-12-19
- File: ksa-72-5150.txt

**Fact:** 72-5150(a)-(c) — Greater of FTE x 0.395 or headcount x 0.185

> 72-5150. Same; bilingual weighting. The bilingual weighting of each school district shall be determined by the state board as follows: (a) Determine the full-time equivalent enrollment in approved programs of bilingual education and multiply such enrollment by 0.395; (b) determine the number of students enrolled in approved programs of bilingual education and multiply such enrollment by 0.185; and (c) the bilingual weighting shall be either the amount determined under subsection (a) or (b), whichever is greater.

**Fact:** 72-5150 history — History line

> History: L. 2017, ch. 95, § 22; L. 2018, ch. 57, § 8; April 26.

### A14. K.S.A. 72-5151, at-risk and high-density at-risk weightings

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0051.html
- Accessed: 2026-12-19
- File: ksa-72-5151.txt

**Fact:** 72-5151(a) — At-risk weighting: free-meal students x 0.484

> 72-5151. At-risk student weighting; high-density at-risk student weighting; expenditure limitations; purpose. (a) The at-risk student weighting of each school district shall be determined by the state board as follows: (1) Determine the number of at-risk students included in the enrollment of the school district; and (2) multiply the number determined under subsection (a)(1) by 0.484. The resulting sum is the at-risk student weighting of the school district.

**Fact:** 72-5151(b)(1)-(3) — High-density at-risk: district or building level; 35% to under 50%, and 50% or more

> (b) Except as provided in subsection (b)(4), the high-density at-risk student weighting of each school district shall be determined by the state board as follows: (1) (A) If the enrollment of the school district is at least 35% at-risk students, but less than 50% at-risk students: (i) Subtract 35% from the percentage of at-risk students included in the enrollment of the school district; (ii) multiply the difference determined under subsection (b)(1)(A)(i) by 0.7; and (iii) multiply the product determined under subsection (b)(1)(A)(ii) by the number of at-risk students included in the enrollment of the school district; or (B) if the enrollment of the school district is 50% or more at-risk students, multiply the number of at-risk students included in the enrollment of the school district by 0.105; or (2) (A) if the enrollment of a school in the school district is at least 35% at-risk students, but less than 50% at-risk students: (i) Subtract 35% from the percentage of at-risk students included in the enrollment of such school; (ii) multiply the difference determined under subsection (b)(2)(A)(i) by 0.7; and (iii) multiply the product determined under subsection (b)(2)(A)(ii) by the number of at-risk students included in the enrollment of such school; or (B) if the enrollment of a school in the school district is 50% or more at-risk students, multiply the number of at-risk students included in the enrollment of such school by 0.105; and (C) add the products determined under subsections (b)(2)(A)(iii) and (b)(2)(B) for each such school in the school district, respectively. (3) The high-density at-risk student weighting of the school district shall be the greater of the product determined under subsection (b)(1) or the sum determined under subsection (b)(2)(C).

**Fact:** 72-5151(b)(4)-(5) — High-density money must go to at-risk best practices; repayment; sunset July 1, 2027

> (4) School districts that qualify to receive the high-density at-risk student weighting pursuant to this section shall spend any money attributable to the school district's high-density at-risk student weighting on the at-risk best practices developed by the state board pursuant to K.S.A. 72-5153(d), and amendments thereto. If a school district that qualifies for the high-density at-risk student weighting does not spend such money on such best practices, the state board shall notify the school district that it shall repay such money to the school district's at-risk education fund. On or before January 15 of each year, the state board shall notify the house and senate standing committees on education, or any successor committees, which school districts had to repay such money and the amount of money such school district repaid for the preceding school year. If a school district does not spend such money on such best practices for three consecutive years, the school district shall not qualify to receive the high-density at-risk student weighting in the succeeding school year. (5) The provisions of this subsection shall expire on July 1, 2027.

**Fact:** 72-5151(c)-(d) — Purpose; transfer of attributable aid to the at-risk education fund

> (c) The purpose of the at-risk student weighting and the high-density at-risk student weighting is to provide students identified as eligible to receive at-risk programs and services with evidence-based educational services in addition to regular instructional services. (d) Upon a school district's receipt of state foundation aid, that portion of such state foundation aid that is directly attributable to such school district's at-risk student weighting and high-density at-risk student weighting, if any, shall be transferred to the district's at-risk education fund established under K.S.A. 72-5153, and amendments thereto.

**Fact:** 72-5151 history — History line

> History: L. 2017, ch. 95, § 23; L. 2018, ch. 57, § 9; L. 2021, ch. 114, § 19; L. 2023, ch. 98, § 17; July 1.

### A15. K.S.A. 72-5152, adjustment of at-risk enrollment

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0052.html
- Accessed: 2026-12-19
- File: ksa-72-5152.txt

**Fact:** 72-5152(a)-(b) — Recomputation when a free-meal application is found ineligible; January 14 documentation rule

> 72-5152. Same; adjustment of at-risk student enrollment. (a) If a student submits an application for free meals under the national school lunch act on or before the date on which the enrollment of the school district is calculated and it is later determined by the school district or the department of education that the student should not have been eligible for free meals, the school district or the department shall notify the state board of such determination. Except as provided in subsection (b), upon receipt of such notice, the state board shall recompute the adjusted enrollment of the school district and the general fund budget of the school district based on the adjusted enrollment of the school district excluding the at-risk student weighting and high-density at-risk student weighting, if any, assigned to such student. (b) If a student becomes ineligible to receive free meals under the national school lunch act for failure to submit, in a timely manner, any documentation necessary for verification of eligibility as required by the national school lunch act, but subsequently submits such documentation, such student shall not be excluded from the calculation of the adjusted enrollment of the school district if the school district forwards a copy of such documentation to the state board no later than January 14 of the school year.

### A16. K.S.A. 72-5153, at-risk education fund and approved programs

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0053.html
- Accessed: 2026-12-19
- File: ksa-72-5153.txt

**Fact:** 72-5153(a)-(c) — Fund, carry-forward, and the four permitted expenditures

> 72-5153. At-risk education fund; allowable expenditures; identification of best practices; provisional at-risk programs; definitions. (a) There is hereby established in every school district an at-risk education fund that shall consist of all moneys deposited therein or transferred thereto according to law. The expenses of a school district directly attributable to providing at-risk student assistance or programs shall be paid from the at-risk education fund. (b) Any balance remaining in the at-risk education fund at the end of the budget year shall be carried forward into the at-risk education fund for succeeding budget years. Such fund shall not be subject to the provisions of K.S.A. 79-2925 through 79-2937, and amendments thereto. In preparing the budget of such school district, the amounts credited to and the amount on hand in the at-risk education fund, and the amount expended therefrom shall be included in the annual budget for the information of the residents of the school district. Interest earned on the investment of moneys in any such fund shall be credited to that fund. (c) Expenditures from the at-risk education fund of a school district shall only be made for the following purposes: (1) At-risk and provisional at-risk educational programs that are provided above and beyond regular educational services to students who are identified as at-risk; (2) personnel providing educational services in conjunction with such programs; (3) support for instructional classroom personnel designed to provide training for evidence-based best practices for at-risk educational programs; or (4) services contracted for by the school district to provide such at-risk and provisional at-risk educational programs.

**Fact:** 72-5153(d) — State board approved list; no spending off the list except provisional programs

> (d) (1) The state board shall identify, approve and provide a list of at-risk educational programs that provide best practices and evidence-based instruction to students who are identified as eligible to receive at-risk programs and services that school districts shall use to provide at-risk educational programs to students who are identified as eligible to receive at-risk programs and services above and beyond that of a regular education. Such list of approved at-risk educational programs shall include, but not be limited to, programs and services provided by: (A) State-based national nonprofit organizations that: (i) Focus on students who are identified as students eligible to receive at-risk program services or who face other identifiable barriers to success; (ii) provide evidence-based instruction and support services to such students inside and outside the school setting; and (iii) evaluate outcomes data for students, including, but not limited to, school attendance, academic progress, graduation rates, pursuit of postsecondary education or career advancement; and (B) any other nonprofit organization that is accredited by the international multisensory structured language education council. (2) The state board shall review and update such online at-risk best practices list as necessary. The department shall publish such list of approved at-risk educational programs on the department's website with a link to such list prominently displayed on the department's website homepage. (3) (A) No expenditure shall be made from a school district's at-risk education fund for any program or service that is not included on the list of approved at-risk educational programs unless the expenditure is made for a provisional at-risk educational program. (B) The state board of education may authorize a school district to make expenditures from the school district's at-risk education fund to commence and implement a provisional at-risk educational program. The state board shall approve any provisional at-risk educational program prior to the implementation of the provisional at-risk educational program by a school district. Any provisional at-risk educational program approved by the state board and implemented by a school district shall be subject to school district review while such program is implemented in the school district to evaluate whether the program is producing or likely to produce measurable success. If any provisional at-risk educational program is determined by the state board to provide evidence-based instruction, the state board shall include such program or service on the list of approved at-risk educational programs. (C) If the state board removes any program or service from the state board's list of approved at-risk educational programs and services, a school district that is implementing any such program or service may apply to the state board to continue to make expenditures from the school district's at-risk education fund for such program or service. When considering any such application, the state board shall require such school district to demonstrate that any of the following improvements are directly attributable to the program or service: (i) Academic improvement in either mathematics or English language arts; or (ii) an improvement in attendance, college and career readiness measures or the educational climate through a measurable decrease in detentions, expulsions, tardiness or other behavioral issues that hinder student learning. (4) School districts shall provide at-risk educational programs and services to provide students identified as eligible to receive at-risk programs and services with additional educational opportunities, interventions and evidence-based instructional services above and beyond regular educational services.

**Fact:** 72-5153(e) — Definitions: above and beyond, evidence-based instruction, provisional program

> (e) As used in this section: (1) "Above and beyond" means an at-risk educational program or evidence-based instruction or practice that is provided in excess of regular educational services and based on the needs of students identified as eligible to receive at-risk educational programs and services and may provide a collateral benefit to students who are not so identified without any additional cost. (2) "At-risk educational program" means an at-risk program or service that is identified and approved by the state board as providing evidence-based instruction to students who are identified as eligible to receive at-risk educational programs and services above and beyond regular educational services. (3) "Evidence-based instruction" means an education delivery practice based on peer reviewed research that consistently produces better student outcomes over a one-year period than would otherwise be achieved by the same students who are identified as eligible to receive at-risk educational programs and services. (4) "Provisional at-risk educational program" means an education delivery practice that is identified or developed by a school district as a program or service that is: (A) Provided to students who are identified as eligible to receive at-risk educational programs and services above and beyond regular educational services; (B) producing or likely to produce better student outcomes; (C) subject to school district review to evaluate whether such program provides evidence-based instruction; and (D) is placed on the state board of education's list of approved at-risk educational programs if the provisional at-risk educational program is shown to provide evidence-based instruction to students who are identified as eligible to receive at-risk educational programs and services.

**Fact:** 72-5153 history — History line

> History: L. 2017, ch. 95, § 25; L. 2019, ch. 19, § 12; L. 2021, ch. 114, § 20; L. 2024, ch. 111, § 17; L. 2025, ch. 105, § 1; July 1.

### A17. K.S.A. 72-5154, preschool-aged at-risk education fund

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0054.html
- Accessed: 2026-12-19
- File: ksa-72-5154.txt

**Fact:** 72-5154(a) — Fund established in every district

> 72-5154. Same; preschool-aged at-risk education fund; use; reports to the state board. (a) There is hereby established in every school district a preschool-aged at-risk education fund, which shall consist of all moneys deposited therein or transferred thereto according to law. The expenses of a school district directly attributable to providing preschool-aged at-risk assistance or programs shall be paid from the preschool-aged at-risk education fund.

### A18. K.S.A. 72-5155, career technical education weighting

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0055.html
- Accessed: 2026-12-19
- File: ksa-72-5155.txt

**Fact:** 72-5155 — FTE in approved CTE programs x 0.5

> 72-5155. Same; career technical education weighting. The career technical education weighting of each school district shall be determined by the state board by multiplying the full-time equivalent enrollment in approved career technical education programs by 0.5. The resulting product is the career technical education weighting of the school district.

**Fact:** 72-5155 history — History line

> History: L. 2017, ch. 95, § 27; L. 2018, ch. 57, § 10; April 26.

### A19. K.S.A. 72-5156, school facilities weighting

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0056.html
- Accessed: 2026-12-19
- File: ksa-72-5156.txt

**Fact:** 72-5156(a)-(c) — Students in a new facility x 0.25; 2014-15 LOB and bond conditions; two years

> 72-5156. Same; school facilities weighting; limitations. (a) For each school year in which the school facilities weighting may be assigned to the enrollment of the school district, such weighting of such school district shall be determined by the state board as follows: (1) Determine the number of students included in the enrollment of the school district who are attending a new school facility; (2) multiply the number of students determined under subsection (a)(1) by 0.25. The resulting product is the school facilities weighting of the school district. (b) The school facilities weighting may be assigned to the enrollment of a school district only if: (1) The school district adopted a local option budget for school year 2014-2015 in an amount equal to at least 25% of the amount of the state financial aid determined for the school district in such school year pursuant to K.S.A. 72-6433, prior to its repeal; (2) the contractual bond obligations incurred by the school district were approved by the electors of the school district at an election held on or before July 1, 2015; and (3) (A) the school district commences operation of a new school facility and the construction of such facility was financed primarily with such contractual bond obligations; or (B) the school district commences operation of a new school facility and the construction of such facility was financed primarily with federal funds and such facility is located on a military reservation. (c) The school facilities weighting may be assigned to the enrollment of the school district only in the school year in which operation of a new school facility is commenced and in the next succeeding school year.

### A20. K.S.A. 72-5157, special education and related services weighting

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0057.html
- Accessed: 2026-12-19
- File: ksa-72-5157.txt

**Fact:** 72-5157(a)-(b) — Special education payments plus catastrophic grants, divided by BASE

> 72-5157. Same; special education and related services weighting. The special education and related services weighting of each school district shall be determined by the state board as follows: (a) Add the amount of payments received by the school district under the provisions of K.S.A. 72-3423, and amendments thereto, to the amount of any grants received by the school district under the provisions of K.S.A. 72-3425, and amendments thereto; and (b) divide the sum obtained under subsection (a) by the BASE aid. The resulting quotient is the special education and related services weighting of the school district.

### A21. K.S.A. 72-5158, ancillary school facilities weighting

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0058.html
- Accessed: 2026-12-19
- File: ksa-72-5158.txt

**Fact:** 72-5158(a)(1) — Locally levied tax financing the state cost of the weighting; state board of tax appeals authorizes

> 72-5158. Same; ancillary school facilities weighting; ad valorem tax levy authorized; limitations; disposition of proceeds. (a) (1) The board of education of a school district to which the provisions of this section apply may levy an ad valorem tax on the taxable tangible property of the school district each year for a period of time not to exceed two years in an amount not to exceed the amount authorized by the state board of tax appeals under this subsection for the purpose of financing the costs incurred by the state that are directly attributable to assignment of ancillary school facilities weighting to the enrollment of the school district. The state board of tax appeals may authorize the school district to make a levy that will produce an amount that is not greater than the difference between the amount of costs directly attributable to commencing operation of one or more new school facilities and the amount that is financed from any other source provided by law for such purpose. If the school district is not eligible, or will be ineligible, for ancillary school facilities weighting in any one or more years during the two-year period for which the school district is authorized to levy a tax under this subsection, the state board of tax appeals may authorize the school district to make a levy, in such year or years of ineligibility, that will produce an amount that is not greater than the actual amount of costs attributable to commencing operation of the facility or facilities.

**Fact:** 72-5158(d) — Weighting equals the levy amount divided by BASE; eligibility requires the levy

> (d) The ancillary school facilities weighting may be assigned to the enrollment of a school district only if the school district has levied a tax under the authority of subsection (a), and remitted the proceeds from such tax to the state treasurer. The ancillary school facilities weighting of each school district shall be determined in each school year in which such weighting may be assigned to the enrollment of the school district as follows: (1) Add the amount to be produced by a tax levy as authorized under subsection (a) and certified to the state board by the state board of tax appeals to the amount computed under subsection (b) to be produced by a tax levy, if any; and (2) divide the sum obtained under subsection (d)(1) by the BASE aid. The resulting quotient is the ancillary school facilities weighting of the school district.

**Fact:** 72-5158(e) — Districts to which the section applies

> (e) The provisions of this section apply to any school district that: (1) Commenced operation of one or more new school facilities in the school year preceding the current school year or has commenced or will commence operation of one or more new school facilities in the current school year; (2) adopted a local option budget; and (3) is experiencing extraordinary enrollment growth as determined by the state board.

### A22. K.S.A. 72-5159, cost-of-living weighting

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0059.html
- Accessed: 2026-12-19
- File: ksa-72-5159.txt

**Fact:** 72-5159(a)-(b) — Eligibility: average home value over 1.15 times state average; LOB of at least 31% of total foundation aid

> 72-5159. Cost-of-living weighting; ad valorem tax levy authorized; limitations; protest petition; disposition of proceeds. (a) Subject to subsection (b), the board of education of a school district may levy a tax on the taxable tangible property within the school district for the purpose of financing the costs incurred by the state that are attributable directly to assignment of the cost-of-living weighting to the enrollment of the school district. (b) The state board shall determine whether a school district may levy a tax under this section as follows: (1) Determine the statewide average appraised value of single family residences for the calendar year preceding the current school year; (2) multiply the amount determined under subsection (b)(1) by 1.15; (3) determine the average appraised value of single family residences in each school district for the calendar year preceding the current school year; and (4) subtract the amount determined under subsection (b)(2) from the amount determined under subsection (b)(3). If the amount determined for the school district is a positive number and the school district has adopted a local option budget in an amount equal to at least 31% of the total foundation aid for the school district, the school district qualifies for assignment of cost-of-living weighting and may levy a tax on the taxable tangible property of the school district for the purpose of financing the costs that are attributable directly to assignment of the cost-of-living weighting to the enrollment of the school district.

**Fact:** 72-5159(f) — Calculation (0.115 factor) and the cap (0.07 in 2023-24, then CPI-adjusted)

> (f) The cost-of-living weighting of a school district shall be determined by the state board in each school year in which such weighting may be assigned to the enrollment of the school district as follows: (1) Divide the amount determined under subsection (b)(4) by the amount determined under subsection (b)(2); (2) multiply the quotient determined under subsection (f)(1) by 0.115; (3) multiply the school district's total foundation aid for the current school year, excluding the amount determined under this provision, by the lesser of the product determined under subsection (f)(2) or the cost-of-living weighting cap which shall be: (A) 0.07 in school year 2023-2024; and (B) for school year 2024-2025, and each school year thereafter, the amount of the cost-of-living weighting cap for the immediately preceding school year plus an amount equal to the average percentage increase in the consumer price index for all urban consumers in the midwest region as published by the bureau of labor statistics of the United States department of labor during the three immediately preceding school years rounded to the nearest 10th of a percentage; and (4) divide the product determined under subsection (f)(3) by the BASE aid for the current school year. The quotient is the cost-of-living weighting of the school district.

**Fact:** 72-5159 history — History line

> History: L. 2017, ch. 95, § 31; L. 2023, ch. 98, § 18; July 1.

### A23. K.S.A. 72-5161, no weightings for KAMS students

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0061.html
- Accessed: 2026-12-19
- File: ksa-72-5161.txt

**Fact:** 72-5161 — Kansas Academy of Mathematics and Science students receive no weightings

> 72-5161. Same; weightings not assigned to students enrolled in KAMS; computation of local option budget. For the purpose of determining the general fund budget of a school district, weightings shall not be assigned to a student enrolled in and attending KAMS. Moneys in the general fund that are attributable to a student enrolled in and attending KAMS shall not be included in the computation of the local option budget of the school district.

### A24. K.S.A. 72-5169, overspending deducted

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0069.html
- Accessed: 2026-12-19
- File: ksa-72-5169.txt

**Fact:** 72-5169 — Operating expenditures above the general fund budget are deducted from next year's aid

> 72-5169. Same; operating expenditures in excess of general fund budget. If in any school year a school district expends an amount for operating expenses that exceeds its general fund budget, the state board shall determine the excess and deduct the same from amounts of state foundation aid payable to the school district during the next succeeding school year.

### A25. K.S.A. 72-5171, school district financial accountability report contents

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0071.html
- Accessed: 2026-12-19
- File: ksa-72-5171.txt
- Note: 72-5132(a) lists eleven weightings and does not include a declining enrollment weighting; the term appears here only.

**Fact:** 72-5171(c)(8) — General fund categories reported, including "declining enrollment weighting" and virtual school state aid

> (8) general fund moneys attributable to the following: (A) BASE aid; (B) high enrollment weighting; (C) low enrollment weighting; (D) school facilities weighting; (E) transportation weighting; (F) at-risk student weighting; (G) preschool-aged at-risk student weighting; (H) high-density at-risk student weighting; (I) career technical education weighting; (J) special education and related services weighting; (K) bilingual weighting; (L) ancillary school facilities weighting; (M) cost-of-living weighting; (N) declining enrollment weighting; and (O) virtual school state aid;

### A26. K.S.A. 72-5172, legislative review schedule

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0072.html
- Accessed: 2026-12-19
- File: ksa-72-5172.txt

**Fact:** 72-5172(a)-(b) — Required reviews of BASE, enrollment weightings, virtual aid, at-risk, bilingual; review dates 2018 to 2026

> 72-5172. Same; review of act by legislature and certain committees; required reviews. (a) On or before July 1, 2021, the legislature shall: (1) Consider the information reviewed pursuant to subsection (b), and determine if any provisions of this act are not reasonably calculated to provide adequate educational opportunities to every K-12 public education student in Kansas. (2) (A) Review the school year 2020-2021 BASE aid amount and evaluate whether such BASE aid amount is reasonably calculated to have all students meet or exceed the educational goal set forth in K.S.A. 72-3218(c), and amendments thereto. (B) Such evaluation shall be based on a successful school model that identifies successful school districts based on the percentage of at-risk students in such districts in relation to the following outcomes: (i) The percentage of students at grade level on state math and English/language arts assessments; (ii) the percentage of students that are college and career ready on state math and English/language arts assessments; (iii) the average composite ACT score; and (iv) the four-year graduation rate. (C) Such evaluation shall identify school districts that exceed expected outcomes and shall also identify school districts that have an average scaled difference on the outcome measures greater than or equal to one standard deviation from the average scaled difference of all districts. Those school districts that are identified as successful school districts in relation to other similarly situated districts may be used to evaluate whether the BASE aid amount is reasonably calculated to ensure that students will continue to meet or exceed the educational goal set forth in K.S.A. 72-3218(c), and amendments thereto. (b) (1) On or before July 1, 2018, the house and senate standing committees on education shall review the low enrollment weighting and the high enrollment weighting, as such terms are defined in K.S.A. 72-5132, and amendments thereto, and alternatives to such weightings, including, but not limited to, a sparsity weighting. Such review shall be to ensure that the weightings are reasonably calculated to have students meet or exceed the educational goal set forth in K.S.A. 72-3218(c), and amendments thereto. (2) On or before July 1, 2019, the house and senate standing committees on education shall review the following: (A) Reports submitted to the legislature pursuant to K.S.A. 72-5170, 72-5171 and 72-296, and amendments thereto; and (B) the legislative post audit reports conducted pursuant to K.S.A. 72-5173, and amendments thereto, that were completed prior to July 1, 2019. (3) On or before July 1, 2020, the house and senate standing committees on education shall review virtual school programs and the virtual school state aid calculation as described in K.S.A. 72-3715, and amendments thereto. (4) On or before July 1, 2021, the house and senate standing committees on education shall review the at-risk student weighting, as such term is defined in K.S.A. 72-5132, and amendments thereto, to ensure that such weighting is reasonably calculated to have students meet or exceed the educational goal set forth in K.S.A. 72-3218(c), and amendments thereto. (5) On or before July 1, 2023, and on or before July 1, 2026, the house and senate standing committees on education shall review the successful school model described in this subsection (a) to review whether it is an effective model in determining successful schools and to ensure the BASE aid amount is reasonably calculated to meet or exceed the educational goal set forth in K.S.A. 72-3218(c), and amendments thereto. (6) On or before July 1, 2024, the house and senate standing committees on education shall review the bilingual student weighting, as such term is defined in K.S.A. 72-5132, and amendments thereto, to ensure that such weighting is reasonably calculated to have students meet or exceed the educational goal set forth in K.S.A. 72-3218(c), and amendments thereto.

**Fact:** 72-5172 history — History line

> History: L. 2017, ch. 95, § 44; July 1.

### A27. K.S.A. 72-5173, performance audits

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0073.html
- Accessed: 2026-12-19
- File: ksa-72-5173.txt

**Fact:** 72-5173(f) — Cost-of-education performance audit due January 15, 2024

> (f) (1) A performance audit to provide a reasonable estimate of the cost of providing educational opportunities for every public school student in Kansas to achieve the performance outcome standards adopted by the state board of education. This performance audit shall be conducted during fiscal year 2024, and the final report submitted to the legislature on or before January 15, 2024. (2) The performance audit required under this subsection shall: (A) Include reasonable estimates of the costs of providing specialized education services as required by law, including, but not limited to, bilingual education and at-risk programs; and (B) account for other factors which may contribute to variations in costs incurred by school districts, including, but not limited to, total district enrollment and geographic location within the state.

**Fact:** 72-5173(g) — Special education cost audit due January 15, 2019

> (g) A performance audit to provide a reasonable estimate of the costs of providing special education and related services, including, but not limited to, other factors which may contribute to variations in costs incurred by school districts. This performance audit shall be conducted during fiscal year 2019, and the final audit report shall be submitted to the legislature on or before January 15, 2019.

**Fact:** 72-5173(h) — At-risk expenditures audit due January 15, 2024

> (h) A performance audit of at-risk education expenditures. The audit should evaluate how school districts are expending moneys provided for at-risk education, whether those expenditures comply with statutory provisions and whether the state board of education and the department of education are acting in accordance with statutory provisions related to at-risk expenditures and programs. This audit should also evaluate the trends in the academic outcomes of students receiving at-risk education program services. This performance audit shall be conducted during calendar year 2023, and the final audit report shall be submitted to the legislature on or before January 15, 2024.

### A28. K.S.A. 72-5175, nonseverability

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0075.html
- Accessed: 2026-12-19
- File: ksa-72-5175.txt

**Fact:** 72-5175 — Act is not severable; invalidity voids all provisions

> 72-5175. Same; nonseverability. The provisions of the Kansas school equity and enhancement act, K.S.A. 72-5131 et seq., and amendments thereto, shall not be severable. If any provision of the Kansas school equity and enhancement act, K.S.A. 72-5131 et seq., and amendments thereto, is held to be invalid or unconstitutional by court order, all provisions of the Kansas school equity and enhancement act, K.S.A. 72-5131 et seq., and amendments thereto, shall be null and void.

### A29. K.S.A. 72-5176, expiration

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0076.html
- Accessed: 2026-12-19
- File: ksa-72-5176.txt

**Fact:** 72-5176 — Act expires July 1, 2027

> 72-5176. Same; expiration. The Kansas school equity and enhancement act, K.S.A. 72-5131 through 72-5176, and amendments thereto, shall expire on July 1, 2027.

**Fact:** 72-5176 history — History line (no later amendment printed)

> History: L. 2017, ch. 95, § 48; July 1.

### A30. K.S.A. 72-5180, remote learning and remote enrollment state aid

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0080.html
- Accessed: 2026-12-19
- File: ksa-72-5180.txt

**Fact:** 72-5180(e)(1),(3),(5) — Remote enrollment aid is $5,000 per remotely enrolled student; excluded from adjusted enrollment

> (e) (1) Any student who attends a school of a school district through remote learning in excess of the remote learning limitations provided pursuant to this section shall be deemed a remote learning student and shall be counted as a remotely enrolled student for state aid purposes. (2) On or before June 30 of each school year: (A) A school district that offers remote learning during the school year shall determine the remote enrollment of the district based on the number of students remotely enrolled in accordance with this section; (B) the clerk or superintendent of each school district shall certify under oath to the state board a report showing the remote enrollment of the school district determined pursuant to this subsection by the grades maintained in the schools of the school district. The state board shall examine such reports upon receipt, and if the state board finds any errors in any such report, the state board shall consult with the school district officer furnishing the report and make any necessary corrections in the report; and (C) the state board shall determine the number of students who were included in the remote enrollment of each school district and recompute the enrollment of the school district as required pursuant to this subsection. (3) A school district that offers remote learning and is determined to have remotely enrolled students pursuant to this section shall receive remote enrollment state aid. The state board shall determine the amount of remote enrollment state aid a school district is to receive by multiplying the remote enrollment of the school district by $5,000. No remote enrollment state aid shall be provided for any student who participates in remote learning on a part-time basis during the school day. (4) The state board shall notify each school district of the amount of remote enrollment state aid the district shall receive pursuant to this section and, pursuant to K.S.A. 72-5136, and amendments thereto, shall: (A) Require the district to remit any such amount of overpayment made to the district in the current school year; or (B) deduct the excess amounts paid to the district from future payments made to the school district. (5) If a student is included in the remote enrollment of a district pursuant to this subsection, such student shall not be included in the adjusted enrollment of the district in the current school year.

# Stage 2: special education state aid, virtual school aid, at-risk accountability

### A31. K.S.A. 72-3422, special education state aid

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_034_0022.html
- Accessed: 2026-12-19
- File: ksa-72-3422.txt
- Note: Subsection (c)(4)(D)-(E) on interlocals and cooperatives is in the file between the first and second quotes.

**Fact:** 72-3422(a)-(b) — Statewide excess-cost formula; 92 percent; "subject to appropriation acts"

> 72-3422. Special education state aid; computation of amounts; apportionment; limitations; special education fund. (a) Each year, the state board of education shall determine the amount of state aid for the provision of special education and related services each school district shall receive for the ensuing school year. The amount of such state aid shall be computed by the state board as provided in this section. (b) (1) The state board shall determine the total amount of special education state aid to be provided to school districts for the provision of special education and related services as follows: (A) Determine the total weighted full-time equivalent student enrollment as provided on the legal maximum general fund calculation data computed by the state department of education excluding the special education and related services weighting, bilingual weighting, transportation weighting, career technical education weighting and at-risk student weighting; (B) multiply the amount determined in paragraph (1)(A) by the base aid for student excellence established pursuant to K.S.A. 72-5132, and amendments thereto; (C) divide the amount obtained in paragraph (1)(B) by the total number of unweighted full-time equivalent students enrolled in all school districts on September 20; (D) determine the total full-time equivalent enrollment of exceptional children receiving special education and related services provided by all school districts; (E) multiply the amount of the quotient obtained in paragraph (1)(C) by the full-time equivalent enrollment determined in paragraph (1)(D); (F) multiply the amount of the product obtained in paragraph (1)(E) by the statewide average local option budget authorized percent; (G) add the amount determined in paragraph (1)(E) to the amount determined in paragraph (1)(F); (H) determine the amount of federal funds received by all school districts for the provision of special education and related services; (I) determine the amount of revenue received by all school districts for medicaid reimbursements and rendered under contracts with the state institutions for the provisions of special education and related services by the state institution; (J) add the amounts determined under paragraphs (1)(G) through (1)(I); (K) determine the total amount of expenditures of all school districts for the provision of special education and related services; (L) subtract the amount of the sum obtained under paragraph (1)(J) from the amount determined under paragraph (1)(K); and (M) multiply the amount determined under paragraph (1)(L) by 92%. (2) Subject to appropriation acts of the legislature, the computed amount is the total amount of state aid that shall be received for the provision of special education and related services by school districts for the ensuing school year.

**Fact:** 72-3422(c) — Distribution: travel, transportation, and maintenance reimbursement at 80 percent; teacher-FTE share

> (c) Except as provided in subsection (e), each school district shall receive: (1) Reimbursement for actual travel allowances paid to special teachers at not to exceed the rate specified under K.S.A. 75-3203, and amendments thereto, for each mile actually traveled during the school year in connection with duties in providing special education or related services for exceptional children. Such reimbursement shall be computed by the state board by ascertaining the actual travel allowances paid to special teachers by the school district for the school year and shall be in an amount equal to 80% of such actual travel allowances; (2) reimbursement in an amount equal to 80% of the actual travel expenses incurred for providing transportation for exceptional children to special education or related services; (3) reimbursement in an amount equal to 80% of the actual expenses incurred for the maintenance of an exceptional child at some place other than the residence of such child for the purpose of providing special education or related services. Such reimbursement shall not exceed $600 per exceptional child per school year; and (4) (A) after subtracting the amounts of reimbursement under paragraphs (1), (2) and (3) from the total amount appropriated for special education and related services under this act, an amount proportional to the number of full-time equivalent special teachers who provide approved special education or related services to exceptional children with IEPs administered by the school district compared to the total number of full-time equivalent special teachers who provide approved special education or related services to exceptional children with IEPs administered by all school districts. This subparagraph shall not apply to school districts that receive reimbursement pursuant to subparagraph (D) or (E). (B) Each special teacher who is qualified to assist in the provision of special education or related services to exceptional children shall be counted as 2 / 5 full-time equivalent special teacher who is qualified to provide special education or related services to exceptional children.

**Fact:** 72-3422(d)-(e) — Minimum appropriation from FY 2025; $528,018,516 under the statutory schedule; excess distributed by an equalization schedule

> (d) For fiscal year 2025, and each fiscal year thereafter, the legislature shall appropriate from the state general fund in the special education services aid account of the state department of education an amount that is equal to or greater than $601,018,818. (e) (1) In fiscal year 2025, and each fiscal year thereafter, the state department of education shall distribute from the special education services aid account of the state general fund an amount equal to $528,018,516, to school districts pursuant to the statutory distribution schedule established pursuant to subsection (c). (2) For fiscal year 2025, and each fiscal year thereafter, the state board of education shall establish a special education services aid equalization distribution schedule that prioritizes equalizing special education services aid distributions to school districts. When establishing or revising the special education services aid equalization distribution schedule, the state board of education shall give consideration to the discrepancies between each school district's excess cost as determined pursuant to K.S.A. 2026 Supp. 72-3422a, and amendments thereto. The purpose of such special education services aid equalization distribution schedule shall be to provide for a more equitable distribution of special education state aid among school districts based on each school district's excess costs. (3) Notwithstanding the provisions of subsection (c), for fiscal year 2025, and each fiscal year thereafter, the state department of education shall: (A) Determine the total amount appropriated for such fiscal year from the state general fund in the special education services aid account of the state department of education; (B) subtract $528,018,516 from the amount determined pursuant to paragraph (3)(A); and (C) distribute the amount of the difference determined under paragraph (3)(B) to school districts pursuant to the special education services aid equalization distribution schedule established by the state board of education pursuant to paragraph (2).

**Fact:** 72-3422 history — History line (L. 2026, ch. 117, § 4 is the latest)

> History: L. 1974, ch. 290, § 19; L. 1976, ch. 307, § 1; L. 1986, ch. 265, § 1; L. 1987, ch. 270, § 1; L. 1992, ch. 280, § 39; L. 1996, ch. 229, § 120; L. 1997, ch. 156, § 84; L. 1999, ch. 116, § 26; L. 2002, ch. 196, § 1; L. 2003, ch. 72, § 3; L. 2005, ch. 152, § 10; L. 2005, ch. 2, § 17 (Special Session); L. 2006, ch. 197, § 7; L. 2010, ch. 4, § 3; L. 2010, ch. 155, § 21; L. 2011, ch. 107, § 3; L. 2012, ch. 155, § 1; L. 2013, ch. 133, § 25; L. 2015, ch. 4, § 28; L. 2017, ch. 95, § 60; L. 2024, ch. 111, § 14; L. 2026, ch. 117, § 4; July 1.

### A32. K.S.A. 72-3422a, district excess cost determination

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_034_0022a.html
- Accessed: 2026-12-19
- File: ksa-72-3422a.txt

**Fact:** 72-3422a(a) — Each district's excess cost computed before distribution

> 72-3422a. Determination of school district excess costs; publication of such costs by state department of education. (a) Each year, prior to making any special education state aid distributions to school districts pursuant to K.S.A. 72-3422, and amendments thereto, the state board of education shall determine each school district's excess cost as follows: (1) Determine the school district's weighted full-time equivalent student enrollment excluding the special education weighted full-time equivalent as provided on the legal maximum general fund calculation data computed by the state department of education excluding the special education and related services weighting, bilingual weighting, transportation weighting, career technical education weighting and at-risk student weighting; (2) multiply the amount determined in paragraph (1) by the base aid for student excellence established pursuant to K.S.A. 72-5132, and amendments thereto; (3) divide the amount obtained in paragraph (2) by the total number of unweighted full-time equivalent students enrolled in the school district on September 20; (4) determine the total full-time equivalent enrollment of exceptional children receiving special education and related services provided by all school districts*; (5) multiply the amount of the quotient obtained in paragraph (3) by the full-time equivalent enrollment determined in paragraph (4); (6) multiply the amount of the product obtained in paragraph (5) by the school district's local option budget authorized percent; (7) add the amount determined in paragraph (5) to the amount determined in paragraph (6); (8) determine the amount of federal funds received by the school district for the provision of special education and related services; (9) determine the amount of revenue received by the school district for medicaid reimbursements and rendered under contracts with the state institutions for the provision of special education and related services by the state institution; (10) add the amounts determined under paragraphs (7) through (9); (11) determine the total amount of expenditures of the school district for the provision of special education and related services; and (12) subtract the amount of the sum obtained under paragraph (10) from the amount determined under paragraph (11). The amount determined under this paragraph shall be the school district's excess cost.

**Fact:** 72-3422a history — History line

> History: L. 2024, ch. 111, § 5; L. 2026, ch. 54, § 6; July 1.

### A33. K.S.A. 72-3423, payment, proration

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_034_0023.html
- Accessed: 2026-12-19
- File: ksa-72-3423.txt

**Fact:** 72-3423(a) (last sentence) — If the appropriation is insufficient the state board prorates among all districts

> If the amount of appropriations for state aid for the provision of special education and related services is insufficient to pay in full the amount of state aid each school district is entitled to receive for the school year, the state board shall prorate the amount appropriated among all school districts.

### A34. K.S.A. 72-3425, catastrophic state aid

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_034_0025.html
- Accessed: 2026-12-19
- File: ksa-72-3425.txt

**Fact:** 72-3425(a) — Catastrophic aid: 75 percent of cost above twice the prior-year aid per special teacher

> 72-3425. Catastrophic state aid; computation of amounts; apportionment; limitations. (a) In school year 2010-2011 and in each school year thereafter, to the extent that appropriations are available, each school district which has provided special education or related services for an exceptional child is eligible to receive catastrophic state aid in an amount determined by the state board. The state board shall: (1) Determine the cost of providing special education and related services to an exceptional child in the school district for which an application for catastrophic state aid has been submitted; (2) determine the amount of state aid the district received under K.S.A. 72-3422, and amendments thereto, in the current school year for such exceptional child; (3) subtract the amount determined under (2) from the amount determined under (1); (4) determine the amount of state aid paid per special teacher under K.S.A. 72-3422, and amendments thereto, in the preceding school year; (5) multiply the amount determined under (4) by 2; (6) subtract the product obtained under (5) from the difference obtained under (3); (7) multiply the difference obtained under (6) by .75. The product is the amount of catastrophic state aid the district is eligible to receive for such exceptional child.

**Fact:** 72-3425(g) — Catastrophic aid is determined before aid under 72-3422

> (g) The state board shall determine the amount of moneys each school district is eligible to receive under this section prior to determining the amount of moneys each school district is eligible to receive under K.S.A. 72-3422, and amendments thereto.

### A35. K.S.A. 72-3440, Medicaid replacement state aid

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_034_0040.html
- Accessed: 2026-12-19
- File: ksa-72-3440.txt

**Fact:** 72-3440(b)-(c) — Designated portion capped at $9,000,000; allocated by Medicaid children on March 1

> (b) The state board shall designate a portion of the amount of moneys appropriated as special education services state aid as medicaid replacement state aid. The amount designated by the state board shall not exceed $9,000,000 in any school year. (c) Subject to the limitations of this section and appropriations therefor, each school district shall be entitled to medicaid replacement state aid. The amount of such state aid shall be computed by the state board as provided in this section. The state board shall: (1) Determine the total number of medicaid children in all school districts on March 1 of each school year; (2) divide the amount of moneys designated as medicaid replacement state aid by the amount determined under paragraph (1); and (3) multiply the quotient determined under paragraph (2) by the number of medicaid children in each school district on March 1 of each school year. The product is the amount of medicaid replacement state aid the district is entitled to receive.

**Fact:** 72-3440(f) — Distributed before aid under 72-3422

> (f) The state board shall make the distribution of moneys under this section prior to determining the amount of state aid to be distributed under K.S.A. 72-3422, and amendments thereto.

### A36. K.S.A. 72-3715, virtual school state aid

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_037_0015.html
- Accessed: 2026-12-19
- File: ksa-72-3715.txt

**Fact:** 72-3715(d) — Virtual aid: $5,600 per FTE; $709 per credit course (adults and dropout diploma completion)

> (d) Subject to the availability of appropriations and within the limits of any such appropriations, each school year, a school district that offers a virtual school shall receive virtual school state aid. The state board of education shall determine the amount of virtual school state aid a school district is to receive as follows: (1) Determine the full-time equivalent enrollment of students enrolled in virtual school, excluding those students who are over 19 years of age who qualify for virtual school state aid pursuant to paragraph (2) and those students who are 19 years of age or younger who qualify for virtual school state aid pursuant to paragraph (3), and multiply the total full-time equivalent enrollment of such students by $5,600; (2) for students enrolled in a virtual school who are over 19 years of age on or before September 20, the state board of education shall: (A) Determine the number of one-hour credit courses reported on the Kansas collection KCAN report that such students have passed to meet the minimum graduation requirements established by the state board of education or the local school district board of education; (B) validate such course completion using official student transcripts; and (C) multiply the total number of such courses by $709, not to exceed six credit courses per school year; (3) for students who are 19 years of age or younger who enroll in a virtual school as a dropout diploma completion virtual student, the state board shall: (A) Determine the number of one-hour credit courses reported on the Kansas collection KCAN report that such students have passed to meet the minimum graduation requirements established by the state board of education or the local school district board of education; (B) validate such course completion using official student transcripts; and (C) multiply the total number of such courses by $709, not to exceed six credit courses per school year; and (4) add the amounts calculated under subsections (d)(1) through (d)(3). The resulting sum is the amount of virtual school state aid the school district shall receive.

**Fact:** 72-3715 history — History line

> History: L. 2008, ch. 147, § 5; L. 2011, ch. 107, § 5; L. 2012, ch. 155, § 6; L. 2013, ch. 121, § 5; L. 2015, ch. 4, § 36; L. 2015, ch. 92, § 6; L. 2017, ch. 95, § 66; L. 2022, ch. 94, § 20; L. 2024, ch. 111, § 15; July 1.

### A37. K.S.A. 72-3712, virtual school defined

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_037_0012.html
- Accessed: 2026-12-19
- File: ksa-72-3712.txt

**Fact:** 72-3712(a) — Virtual school definition

> (a) "Virtual school" means any school or educational program that: (1) Is offered for credit; (2) uses distance-learning technologies which predominately use internet-based methods to deliver instruction; (3) involves instruction that occurs asynchronously with the teacher and student in separate locations; (4) requires the student to make academic progress toward the next grade level and matriculation from kindergarten through high school graduation; (5) requires the student to demonstrate competence in subject matter for each class or subject in which the student is enrolled as part of the virtual school; and (6) requires age-appropriate students to complete state assessment tests.

### A38. K.S.A. 72-3574, at-risk student accountability plans (link to the at-risk weightings)

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-19
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_035_0074.html
- Accessed: 2026-12-19
- File: ksa-72-3574.txt
- Note: (g)(1)(B) is the second half of the quoted (A)-(B) passage; its text ends "(2) commencing in school year 2030-2031" in the file.

**Fact:** 72-3574(g)(1) — From 2030-31 a district whose cohort misses its goal has at-risk and high-density at-risk aid recomputed at a lower BASE

> (g) (1) Commencing in school year 2030-2031, if an identified student cohort group does not meet or exceed the quantitative academic improvement goal established for such cohort group at the end of the one additional school year that the school district is authorized to evaluate such cohort group pursuant to subsection (f)(2), notwithstanding the provisions of K.S.A. 72-5131 et seq., and amendments thereto, the school district's at-risk student weighting and high-density at-risk student weighting entitlements in the school year following such one additional school year shall be determined and adjusted by the state board as follows:

**Fact:** 72-3574(g)(1)(A)-(B) — One cohort missing: prior BASE plus 0.50 of the change; both missing: prior BASE

> (A) If only one student cohort group identified on the school district's at-risk accountability plan fails to meet or exceed the quantitative academic improvement goal established by the school district board of education at the end of the one additional school year that the school district is authorized to evaluate such cohort group pursuant to subsection (f)(2), the state board of education shall: (i) Determine the BASE aid amount that was in effect in the final year of the five-year evaluation period of such cohort group; (ii) determine the difference between the BASE aid amount in the current school year pursuant to K.S.A. 72-5132, and amendments thereto, and the BASE aid amount determined pursuant to subsection (g)(1)(A)(i); (iii) multiply the amount determined pursuant to subsection (g)(1)(A)(ii) by 0.50; (iv) add the amount determined pursuant to subsection (g)(1)(A)(i) to the amount determined pursuant to subsection (g)(1)(A)(iii); and (v) multiply the sum determined pursuant to subsection (g)(1)(A)(iv) by the school district's at-risk student weighting and high-density at-risk student weighting determined pursuant to K.S.A. 72-5151, and amendments thereto. The computed amount is the amount of state aid attributable to the at-risk student weighting and high-density at-risk weighting that the school district shall be entitled to receive in the current school year; or (B) if both student cohort groups identified on the school district's at-risk accountability plan fail to meet or exceed the quantitative academic improvement goals established by the school district board of education at the end of the one additional school year that the school district is authorized to evaluate such cohort groups pursuant to subsection (f)(2), the state board of education shall: (i) Determine the BASE aid amount that was in effect in the final year of the five-year evaluation period of such cohort groups; and (ii) multiply the amount determined pursuant to subsection (g)(1)(B)(i) by the school district's at-risk student weighting and high-density at-risk student weighting determined pursuant to K.S.A. 72-5151, and amendments thereto. The computed amount is the amount of state aid attributable to the at-risk student weighting and high-density at-risk student weighting that the school district shall be entitled to receive in the current school year; and

**Fact:** 72-3574(i) — All districts under the plan from 2026-27

> (i) Commencing in school year 2026-2027, the provisions of subsections (a) through (h) shall be implemented by all school districts, including the school districts that participated in the pilot program during the immediately two preceding school years.

**Fact:** 72-3574 history — History line

> History: L. 2024, ch. 111, § 6; L. 2026, ch. 128, § 7; L. 2026, ch. 155, § 18; July 1.

# Stage 3: expiration, bills, task force, history of the sunsets

### A39. Senate Bill 19 (2017), enrolled: Kansas school equity and enhancement act, sec. 48 and the original high-density sunset

- Type: bill (enrolled; L. 2017, ch. 95)
- Issuer: Kansas Legislature
- Date: 2017 session (enrolled)
- URL: https://www.kslegislature.gov/li/b2017_18/measures/documents/sb19_enrolled.pdf
- Accessed: 2026-12-19
- File: bill-2017-sb19-enrolled.txt
- Note: L. 2017, ch. 95 is SB 19 per the Secretary of State chapter list (sos-sessionlaws-chapter-list-2017-2017BillChapterList.txt: "SENATE BILL | 19 | 95").

**Fact:** New Sec. 48 — Original expiration date of the act

> New Sec. 48. The Kansas school equity and enhancement act, sec- tions 3 through 48, and amendments thereto, shall expire on July 1, 2027.

**Fact:** New Sec. 23(b)(5) (as enacted) — Original sunset of the high-density at-risk weighting

> If a school district does not spend such money on such best practices and does not show improvement within five years, the school district shall not qualify to receive the high-density at-risk weighting in the succeeding school year. (5) The provisions of this subsection shall expire on July 1, 2019.

### A40. 2023 Session Laws, ch. 98 (House Sub. for SB 113), secs. 17 and 18

- Type: session law
- Issuer: Kansas Secretary of State (Session Laws of Kansas)
- Date: 2023
- URL: https://sos.ks.gov/publications/sessionlaws/2023/Chapter-98-SB-113.html
- Accessed: 2026-12-19
- File: sos-sessionlaw-2023-ch98-sb113.txt
- Note: The Secretary of State page shows deleted and inserted text side by side, so both numbers appear in one line (stricken text first, new text second); the current statute (72-5151(b)(5); 72-5159(f)(2)) prints 2027 and 0.115.

**Fact:** sec. 17, K.S.A. 72-5151(b)(5) — High-density sunset moved from 2024 to 2027

> The provisions of this subsection shall expire on July 1, 2024 2027.

**Fact:** sec. 18, K.S.A. 72-5159(f)(2) — COLA factor changed from 0.095 to 0.115

> (2) multiply the quotient determined under subsection (f)(1) by 0.095 0.115;

### A41. House Substitute for Senate Bill 387 (2024), enrolled (L. 2024, ch. 111): education funding task force

- Type: bill (enrolled)
- Issuer: Kansas Legislature
- Date: 2024 session
- URL: https://www.kslegislature.gov/li/b2023_24/measures/documents/sb387_enrolled.pdf
- Accessed: 2026-12-19
- File: sb387-2024-enrolled.txt
- Note: The chapter number (ch. 111) is taken from HB 2513 sec. 87(c) ("section 3(a) of chapter 111 of the 2024 Session Laws of Kansas") and from the history lines of K.S.A. 72-3422, 72-3715, 72-5143 and 72-5153.

**Fact:** title (p. 1) — Title: task force to recommend before the act expires

> AN ACT concerning education; making and concerning appropriations for the fiscal years ending June 30, 2024, June 30, 2025, and June 30, 2026, for the state department of education; establishing the education funding task force and requiring such task force to review and make recommendations regarding the state's school finance system prior to the expiration of the Kansas school equity and enhancement act;

**Fact:** New Sec. 4(a)-(d), p. 10 — Task force created: 11 voting members, 4 non-voting; what it reviews

> New Sec. 4. (a) There is hereby established the education funding task force. The task force shall be composed of the following 11 voting members: (1) Two members of the house of representatives appointed by the speaker of the house of representatives; (2) one member of the house of representatives appointed by the minority leader of the house of representatives; (3) two members of the senate appointed by the president of the senate; (4) one member of the senate appointed by the minority leader of the senate; (5) one member of the state board of education appointed by the state board of education; (6) one member, who shall be a parent of a student who attends kindergarten or any of the grades one through 12 at a school district in the state, appointed by the speaker of the house of representatives; (7) one member, who shall be a current or retired public school teacher, appointed by the president of the senate; (8) one member, who shall be a superintendent of a rural school district, appointed by the state board of education; and (9) one member, who shall be a superintendent of an urban school district, appointed by the state board of education. (b) The task force shall consist of the following four ex officio members who shall be nonvoting members: (1) The deputy commissioner of fiscal and administrative services of the state department of education or the deputy commissioner's designee; (2) the chairperson of the Kansas children's cabinet or the chairperson's designee; (3) the director of the division of the budget or the director's designee; and (4) the director of special education and title services of the state department of education or the director's designee. (c) Any superintendent who is appointed as a member of the task force pursuant to subsection (a)(8) or (a)(9) may designate another individual to attend any or all meetings of the task force as such member's designee. (d) The education funding task force shall review the: (1) Current school finance system in Kansas, including, but not limited to, the Kansas school equity and enhancement act; (2) current methods for determining and disbursing special education state aid; (3) inputs of the current school finance system, including, but not limited to, funding levels, funding sources and funding impacts; (4) outputs of the current school finance system, including, but not limited to, academic achievement outcomes and other measures of student success; (5) current academic reporting requirements with respect to state assessments and student achievement; and (6) achievement goals established by the state department of education in the consolidated state plan submitted to the federal department of education pursuant to the elementary and secondary education act of 1965, as amended by the every student succeeds act, including, but not limited to, the goal to have 75% of all students and student subgroups achieve proficiency on the statewide assessments in English language arts and mathematics by 2030, which has been defined by the state board of education as requiring students to score in performance levels 3 and 4 combined on such statewide assessments.

**Fact:** New Sec. 4(e)-(g), p. 11 — Report due January 11, 2027; goals for the replacement formula; section expires July 1, 2027

> (e) The task force shall prepare and submit a report to the legislature and the governor on or before January 11, 2027. Such report shall include recommendations regarding: (1) The establishment of a school finance formula that will replace the Kansas school equity and enhancement act after its expiration. When making such recommendations, the task force shall pursue the following goals for such school finance formula: (A) The formula shall be reasonably calculated to have all students meet or exceed the educational goal established in K.S.A. 72- 3218(c), and amendments thereto; (B) the formula shall provide adequate, consistent and reliable school funding; (C) the formula shall provide equitable school funding; and (D) the formula shall provide meaningful accountability measures; (2) whether revisions to the current methods for determining and disbursing special education state aid are advisable or necessary; and (3) any other recommendations related to school finance. (f) (1) Members shall be appointed to the education funding task force on or before November 30, 2024. In even-numbered years, the chairperson of the task force shall be designated by the speaker of the house of representatives and the vice chairperson shall be designated by the president of the senate. In odd-numbered years, the chairperson of the task force shall be designated by the president of the senate and the vice chairperson shall be designated by the speaker of the house of representatives. Any vacancy in the membership of the task force shall be filled by appointment in the same manner prescribed by this section for the original appointment. (2) A quorum of the task force shall be six voting members. All actions of the task force may be taken by a majority of members present when there is a quorum. (3) If approved by the legislative coordinating council, members of the task force attending meetings authorized by the task force shall be paid amounts for expenses, mileage and subsistence as provided in K.S.A. 75-3223(e), and amendments thereto. (4) The staff of the office of revisor of statutes, the legislative research department and the division of legislative administrative services shall provide such assistance as may be requested by the task force. (5) The task force may meet at any time and at any place within the state upon the call of the chairperson. (g) This section shall expire on July 1, 2027.

**Fact:** New Sec. 3(a), p. 9 — FY 2026 appropriations: state foundation aid; supplemental state aid; special education services aid

> New Sec. 3. DEPARTMENT OF EDUCATION (a) There is appropriated for the above agency from the state general fund for the fiscal year ending June 30, 2026, the following: State foundation aid (652-00-1000-0820)........................$3,027,848,697 Provided, That any unencumbered balance in the state foundation aid account in excess of $100 as of June 30, 2025, is hereby reappropriated for fiscal year 2026. Supplemental state aid (652-00-1000-0840).......................$601,800,000 Provided, That any unencumbered balance in the supplemental state aid account in excess of $100 as of June 30, 2025, is hereby reappropriated for fiscal year 2026. Special education services aid (652-00-1000-0700)...........$601,018,818

### A42. Senate Bill 342 (2026), as introduced: extend the act to July 1, 2028

- Type: bill
- Issuer: Kansas Legislature (Senate Committee on Education)
- Date: Introduced 2026-01-20
- URL: https://www.kslegislature.gov/li/b2025_26/measures/documents/sb342_00_0000.pdf
- Accessed: 2026-12-19
- File: sb342-2026-introduced.txt
- Note: Strike and insert appear on one line: 2027 (stricken) then 2028 (inserted).

**Fact:** title and sec. 1 — Extends expiration from 2027 to 2028

> AN ACT concerning education; relating to school finance; extending the expiration date of the Kansas school equity and enhancement act from 2027 to 2028; amending K.S.A. 72-5176 and repealing the existing section. Be it enacted by the Legislature of the State of Kansas: Section 1. K.S.A. 72-5176 is hereby amended to read as follows: 72- 5176. The Kansas school equity and enhancement act, K.S.A. 72-5131 through 72-5176, and amendments thereto, shall expire on July 1, 2027 2028.

### A43. Senate Bill 342 (2026), bill status record

- Type: bill status (KLISS API)
- Issuer: Kansas Legislature
- Date: Retrieved 2026-12-19
- URL: https://www.kslegislature.gov/li/api/v13/rev-1/bill_status/sb342/
- Accessed: 2026-12-19
- File: sb342-2026-bill-status-api.json.txt
- Note: The legislature's own machine interface; the bill page itself loads its history by script. Date of the final action: occurred_datetime 2026-04-29, session_date 2026-04-10 (see file).

**Fact:** HISTORY — Final recorded action: died in committee

> "status": "Died in Committee"

**Fact:** STATUS — Status field

> "STATUS": "dead"

### A44. Substitute for Senate Bill 315 (2026): Senate floor amendment s_3988 on school year 2027-2028 funding

- Type: bill amendment text
- Issuer: Kansas Legislature (Senate)
- Date: 2026 session
- URL: https://kslegislature.gov/li/b2025_26/measures/documents/fa_2026_sb315_s_3988.pdf
- Accessed: 2026-12-19
- File: sb315-2026-floor-amendment-s3988.txt
- Note: Whether this amendment was adopted is not shown by the document. The bill status record below lists amendments adopted and rejected but does not identify this one by number.

**Fact:** amendment text — Directs KSDE to keep using the act, including the high-density weighting, for school year 2027-2028

> (a) Notwithstanding the provisions of K.S.A. 72-5151 and 72-5176, and amendments thereto, or any other statute, in addition to the other purposes for which expenditures may be made by the above agency from moneys appropriated from the state general fund or from any special revenue fund or funds for fiscal year 2028, as authorized by this or any other appropriation act of the 2026 or 2027 regular session of the legislature, expenditures shall be made by the above agency from such moneys for fiscal year 2028 to continue to use the provisions of the Kansas school equity and enhancement act to provide funding to school districts for school year 2027-2028: Provided, That, as part of such funding, the above agency shall continue to use the high-density at-risk student weighting under K.S.A. 72-5151(b), and amendments thereto.

### A45. Substitute for Senate Bill 315 (2026), bill status record

- Type: bill status (KLISS API)
- Issuer: Kansas Legislature
- Date: Retrieved 2026-12-19
- URL: https://www.kslegislature.gov/li/api/v13/rev-1/bill_status/sb315/
- Accessed: 2026-12-19
- File: sb315-2026-bill-status-api.json.txt

**Fact:** HISTORY — Passed the Senate; died in House committee

> "status": "Died in House Committee"

**Fact:** HISTORY — Senate final action

> "status": "Final Action - Substitute passed as amended; Yea: 21 Nay: 19"

### A46. KLRD Briefing Book 2027: Overview of Kansas School Finance System (December 18, 2026)

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: 2026-12-18
- URL: https://klrd.gov/2026/12/18/briefing-book-2027-overview-of-kansas-school-finance-system/
- Accessed: 2026-12-19
- File: klrd-overview-school-finance-2027.html.txt

**Fact:** "History" — Act replaced the CLASS Act; expires July 1, 2027

> The 2017 Legislature passed the KSEEA to replace the Classroom Learning Assuring Student Success (CLASS) Act as part of the Legislature’s response to the Gannon v. State court cases, which started in 2010[2]. By statute, KSEEA will expire on July 1, 2027[3].

**Fact:** "History" — Task force; January 11, 2027 deadline (KLRD says the 2025 Legislature established it)

> In light of KSEEA’s pending expiration, the 2025 Legislature established the Education Funding Task Force to review the current school finance system and provide recommendations regarding the school finance formulas, including but not limited to, KSEEA, Special Education State Aid, and any other school finance issues on or before January 11, 2027.

**Fact:** "State Foundation Aid" — Total foundation aid = BASE x weighted FTE; state aid = total minus local

> The total amount of aid a school district is entitled to is determined by multiplying the BASE by the district’s weighted FTE enrollment. The resulting total is called Total Foundation Aid. The formula is as follows: Total Foundation Aid = BASE x Weighted FTE Enrollment. After a district’s Total Foundation Aid is determined, the amount of State Foundation Aid the district is entitled to is determined by subtracting the district’s Local Foundation Aid from its Total Foundation Aid. The formula is as follows: State Foundation Aid = Total Foundation Aid – Local Foundation Aid.

**Fact:** "BASE" — BASE for 2025-26 and 2026-27

> BASE. As of school year (SY) 2023-2024, BASE funding is calculated by increasing the previous year’s BASE amount using the three-year average percentage change in the Consumer Price Index for the Midwest region (CPI-U Midwest). In SY 2025-2026, BASE was $5,615 per student and for SY 2026-2027, BASE is $5,778 per student.

**Fact:** "Weightings" — Eleven weightings listed; each student evaluated separately

> There are currently 11 weightings: At-risk students; High-density at-risk students; Bilingual students; Low enrollment; High enrollment; New school facilities; Ancillary school facilities; Cost-of-living; Career technical education; Special education; and Transportation. Each weighting has its own separate requirements and formulas to consider. Each student is evaluated separately for each weighting.

**Fact:** "Weightings" note — Special education weighting: computed from aid divided by BASE

> Note: While Special Education is listed as a weighting, the weighting is determined by dividing a school district’s Special Education State Aid amount by BASE. The inclusion of the Special Education Weighting is primarily for the calculation of Total Foundation Aid[4] for the purposes of local option budget calculations.

**Fact:** "Special Education State Aid" — 92.0 percent of total state excess costs; prorating

> Special Education State Aid is calculated as reimbursement for the “excess costs” associated with providing special education services. The State Department of Education determines the excess cost both statewide and, as of SY 2024-2025, for each individual school district before distributing Special Education State Aid. Statute requires a reimbursement rate for Special Education State Aid at 92.0 percent of total state excess costs[10] but provides for prorating state aid if the appropriation for Special Education State Aid does not equal 92.0 percent of excess costs.

**Fact:** "Distribution" — $601.0 million minimum; $528.0 million by existing schedule; remainder by State Board schedule

> During the 2024 Legislative Session, the Legislature amended law governing the distribution of state aid for special education to require the Legislature to appropriate at least $601.0 million for special education for FY 2025 and every year thereafter. It also requires $528.0 million to be distributed based upon the existing statewide distribution system. This distribution includes four areas: Medicaid Replacement State Aid; Catastrophic Aid; Transportation Aid; and Special Education Teacher Aid. The Special Education State Aid funding which is in excess of $528.0 million has its own distribution formula, which is established by the State Board of Education. Currently, that funding is distributed proportionally based on each school district’s local effort towards special education expenses.

### A47. Education Funding Task Force, committee page (kslegislature.gov)

- Type: agency document (legislature web page)
- Issuer: Kansas Legislature
- Date: Page showed "Data updated ... 12/19/2026"
- URL: https://www.kslegislature.gov/li/b2025_26/committees/ctte_tf_edu_fund_task_force_1/
- Accessed: 2026-12-19
- File: ks-leg-edu-funding-task-force-page.txt

**Fact:** Leadership — Chair and vice chair as listed on the page

> Chair person Sen. Renee Erickson Vice Chair person Rep. Susan Estes

**Fact:** Members — Legislator members listed

> Members person Sen. Scott Hill person Sen. Pat Pettey person Rep. Jason Goetz person Rep. Nikki McDonald person Rep. Megan Steele person Rep. Kristey Williams

**Fact:** Non-Legislative Members — Non-legislative members listed

> person_outlineCory Gibson person_outlineFrank Harwood person_outlineBert Moore person_outlineBrad Neuenswander person_outlineJim Porter person_outlineAdam Proffitt person_outlineMelissa Rooker

### A48. KCTV5, "Kansas education task force sends 13 recommendations to lawmakers" (Dec. 11, 2026)

- Type: secondary (news)
- Issuer: KCTV5 (Chandler Watkins)
- Date: 2026-12-11
- URL: https://www.kctv5.com/2026/12/12/ks-education-funding-task-force-makes-recommendations-special-education-funding-other-items/
- Accessed: 2026-12-19
- File: kctv5-2026-12-12-task-force-recommendations.html.txt
- Note: News report of a committee vote, not a committee document. The task force's own recommendation text was not found on kslegislature.gov as of 2026-12-19.

**Fact:** recommendation 1 — Extend the act one year

> 1st recommendation: the task force would recommend that the Kansas School Equity and Enhancement Act be extended for one year to ensure funding stability for school districts

**Fact:** recommendations 3-4 — Virtual aid and CTE reimbursement

> 3rd recommendation: recommend that the state aid for full- and part-time virtual students be changed from $5,600 to base state aid. 4th recommendation: recommend that the reimbursement method for the excel and CTE program be changed from a full reimbursement model to a tiered and non-tiered model with the funding difference being used to increase special education state aid.

**Fact:** recommendations 10-13 — Special education model; 4-year phase-in to 92 percent by FY 2031; 10-year sunset; keep weightings

> 10th recommendation: recommend the legislature adopt a special education funding model that utilizes full-time equivalent and exceptionality for the purpose of accurately funding special education services. 11th recommendation: recommend the legislature consider the State Board of Education’s recommendation for a 4-year phase-in of increased special education funding to reach 92% of excess cost funding by fiscal year 2031. 12th recommendation: recommend that for any formula change that occurs as a result of the Kansas State Equity and Enhancement Act expiring, there be a 10-year sunset and a 5-year review, and consider the establishment of an oversight committee to guide the implementation of such changes. Kansas board finds Olathe school closures ‘reasonable’ 13th recommendation: recommend that any new funding formula or changes to the funding formula maintain the use of weightings and its structure.

**Fact:** closing paragraph — Report due January 11

> The task force report is due to the state legislature and governor by Jan. 11.

### A49. HPPR / States Newsroom, "Kansas Legislature's task force won't back 4-year surge in special education budget" (Dec. 15, 2026)

- Type: secondary (news)
- Issuer: High Plains Public Radio (States Newsroom)
- Date: 2026-12-15
- URL: https://www.hppr.org/hppr-news/2026-12-15/kansas-legislatures-task-force-wont-back-4-year-surge-in-special-education-budget
- Accessed: 2026-12-19
- File: hppr-2026-12-15-task-force-special-education.html.txt

**Fact:** para. 1-3 — Task force did not "endorse" the four-year plan; statutory 92 percent; coverage "no more than 70%"

> TOPEKA — The Kansas Legislature’s education funding task force declined to endorse a four-year plan to raise state appropriations to compensate local districts that are filling a $225 million annual gap in the special education budget. Kansas law mandates the state pay 92% of excess costs of special programs for disabled and gifted students, but the state hasn’t met that requirement since 2011 and consistently covered no more than 70%. That left local districts to deal with a $225 million shortfall in 2026. The gap could grow to $250 million in 2027. The Republican majority on the task force agreed Friday to ask the Legislature to “consider” the four-year plan but not formally “endorse” the idea.

**Fact:** para. on delay — Recommend delay of an overhauled formula until July 2028; 10-year sunset

> The state’s school finance formula expires July 1. On Friday, after more than a year of debate, the task force agreed to recommend the Legislature delay implementation of an overhauled formula until July 2028. That would give school districts more time to prepare for adjustments to the $7.3 billion K-12 education budget. In addition, the task force said the report to be delivered by Jan. 11 to the Legislature and Gov.-elect Cindy Holscher should include a 10-year sunset on the new school finance law.

**Fact:** chair — Rep. Susan Estes described as chairwoman

> Rep. Susan Estes, R-Wichita and chairwoman of the task force

# Stage 4: current figures (appropriations acts, KLRD consensus estimates, KSDE data)

### A50. Senate Bill 125 (2025), enrolled (L. 2025, ch. 117): appropriations for FY 2026 and FY 2027

- Type: bill (enrolled appropriations act)
- Issuer: Kansas Legislature
- Date: 2025 session
- URL: https://www.kslegislature.gov/li/b2025_26/measures/documents/sb125_enrolled.pdf
- Accessed: 2026-12-19
- File: sb125-2025-enrolled.txt
- Note: The chapter number (ch. 117) is from HB 2513 sec. 87(a) ("section 96(a) of chapter 117 of the 2025 Session Laws of Kansas"). Sec. 96(i) quote ends at the first lapse; (j) ($601,800,000 supplemental state aid account, $4,000,000 lapsed) is in the file.

**Fact:** sec. 96(a), p. 147 — FY 2026 special education services aid: additional $10,000,000 line

> Special education services aid (652-00-1000-0700).............$10,000,000

**Fact:** sec. 96(i)-(j), p. 151 — FY 2026 lapses from the amounts appropriated in 2024 ch. 111

> (i) On July 1, 2025, of the $3,027,848,697 appropriated for the above agency for the fiscal year ending June 30, 2026, by section 3(a) of chapter 111 of the 2024 Session Laws of Kansas from the state general fund in the state foundation aid account (652-00-1000-0820), the sum of $156,085,651 is hereby lapsed.

**Fact:** sec. 97(a), pp. 153-154 — FY 2027 appropriations: state foundation aid, supplemental state aid, special education services aid

> State foundation aid (652-00-1000-0820)........................$2,921,724,116 Provided, That any unencumbered balance in the state foundation aid account in excess of $100 as of June 30, 2026, is hereby reappropriated for fiscal year 2027. Supplemental state aid (652-00-1000-0840).......................$637,000,000 Provided, That any unencumbered balance in the supplemental state aid account in excess of $100 as of June 30, 2026, is hereby reappropriated for fiscal year 2027. Special education services aid (652-00-1000-0700)...........$611,018,818

### A51. House Bill 2513 (2026), enrolled: FY 2026 supplemental and FY 2027 appropriations

- Type: bill (enrolled appropriations act)
- Issuer: Kansas Legislature
- Date: 2026 session (approved by Governor 2026-04-08 with line-item vetoes; overrides 2026-04-10)
- URL: https://www.kslegislature.gov/li/b2025_26/measures/documents/hb2513_enrolled.pdf
- Accessed: 2026-12-19
- File: hb2513-2026-enrolled.txt
- Note: The Governor line-item vetoed "88(l) 88(a) portions" (bill status record); the House and Senate votes on 87(f), 87(g), 88(a) and 88(l) are recorded in the status record. Which portions of 88(a) were vetoed was not read; the Fall 2026 consensus memo below confirms the $617.0 million FY 2027 special education figure.

**Fact:** sec. 87(c), p. 145 — FY 2026 lapse from the state foundation aid account

> (c) On the effective date of this act, of the $3,027,848,697 appropriated for the above agency for the fiscal year ending June 30, 2026, by section 3(a) of chapter 111 of the 2024 Session Laws of Kansas from the state general fund in the state foundation aid account (652-00-1000-0820), the sum of $97,451,831 is hereby lapsed.

**Fact:** sec. 88(a), p. 149 — FY 2027 special education services aid: $6,000,000 line, conditioned on the special education funding report

> Special education services aid (652-00-1000-0700)...............$6,000,000 Provided, however, That the $6,000,000 appropriated to the above agency in such account shall not be expended until the above agency demonstrates compliance with the following provisos:

**Fact:** sec. 88(g), p. 153 — FY 2027 lapse from the state foundation aid account

> (g) On the effective date of this act, of the $2,921,724,116 appropriated for the above agency for the fiscal year ending June 30, 2027, by section 97(a) of chapter 117 of the 2025 Session Laws of Kansas from the state general fund in the state foundation aid account (652-00-1000-0820), the sum of $71,240,302 is hereby lapsed.

**Fact:** sec. 88(h), p. 153 — FY 2027 lapse from the supplemental state aid account

> (h) On the effective date of this act, of the $637,000,000 appropriated for the above agency for the fiscal year ending June 30, 2027, by section 97(a) of chapter 117 of the 2025 Session Laws of Kansas from the state general fund in the supplemental state aid account (652-00-1000-0840), the sum of $24,000,000 is hereby lapsed.

### A52. KLRD, 2026 Summary of Legislation (June 2026)

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: June 2026
- URL: https://klrd.gov/wp-content/uploads/2026/06/bill_summary_2026-z.pdf
- Accessed: 2026-12-19
- File: klrd-2026-summary-of-legislation.txt
- Note: The education chapter (PDF pp. 118-155) was read by section title; no 2026 act amending K.S.A. 72-5176 or 72-5132 is listed there. SB 382 is the 2026 act that amended 72-3422 (history line "L. 2026, ch. 117, § 4"); that match of bill to chapter was not confirmed.

**Fact:** State Budget bill, FY 2027 (PDF p. 295) — $6.0 million SGF added to Special Education State Aid, total $617.0 million, contingent on reports

> $6.0 million SGF for Special Education State Aid, for a total of $617.0 million contingent on the SY 2025-2026 statewide and district-level financial accountability reports, including the report on special education funding, being posted by June 30, 2026, and that when publishing the SY 2026-2027 financial accountability reports, the special education funding report portion must be published at the same time;

**Fact:** Education, SB 382 (PDF p. 120) — 2026 change to the special education distribution (special teacher definition; FTE basis)

> Distribution of Special Education State Aid Definition of special teacher. The bill amends the definition of “special teacher,” as used in the distribution calculations, to include persons employed by a third party that has a contract with a school district to provide special education or related services. [Note: The bill maintains all other elements of the definition of “special teacher” found in continuing law.] Distribution of state aid. The bill also amends the distribution calculation of Special Education State Aid for school districts that are not part of an interlocal agreement or cooperative to be based on a school district’s full-time equivalent (FTE) of special teachers providing approved services to students with individualized education plans (IEPs) administered by the school district. [Note: Prior law used the FTE total of special teachers employed by a school district who are qualified to provide special education or related services for the distribution calculation.]

### A53. KLRD, Kansas School Finance System memo (Aug. 21, 2025)

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: 2025-08-21
- URL: https://klrd.gov/wp-content/uploads/2025/09/KLRD-Kansas-School-Finance-System-Memo-Aug2025.pdf
- Accessed: 2026-12-19
- File: klrd-school-finance-system-memo-aug2025.txt
- Note: Conflicts with the statute on the COLA factor (0.115 in K.S.A. 72-5159(f)(2), after L. 2023, ch. 98, § 18); see Conflicts.

**Fact:** p. 3 — Proration: State Board lowers BASE when the appropriation is short

> If the appropriation in a school year for State Foundation Aid is insufficient to pay school districts’ computed entitlements, the Kansas State Board of Education (KSBOE) will prorate State Foundation Aid payments—effectively lowering the BASE —as necessary to match state aid payments with the available funding.

**Fact:** p. 4 — BASE by school year, 2017-18 to 2026-27 (2026-27 an estimate in this memo)

> School Year BASE 2017-2018 $ 4,006 2018-2019 4,165 2019-2020 4,436 2020-2021 4,569 2021-2022 4,706 2022-2023 4,846 2023-2024 5,088 2024-2025 5,378 2025-2026 5,615 2026-2027* 5,777 * This is an estimate from the Spring 2025 Education Consensus Estimate. It will not be finalized until the Spring 2026 Estimate.

**Fact:** p. 9 — School facilities weighting: no district currently qualifies

> Currently, no school districts qualify for this weighting.

**Fact:** p. 11 — COLA formula step 4 prints a different factor than the statute (see Conflicts)

> Step 4: C x 0.095 = D;

**Fact:** p. 25-27 — Excess cost formula, 92 percent; aid funded at about 74 to 80 percent of excess costs over past several years

> Total Excess Costs x 0.92 = Statutory Special Education State Aid.

**Fact:** p. 27 — Percent of excess costs funded

> Over the past several years, Special Education State Aid has been funded at approximately 74 percent to 80 percent of statewide excess costs.

**Fact:** pp. 25-26 — Distribution above the $528.0 million

> Additional State Aid Above $528.0 Million Distribution As of school year 2024-2025, any Special Education State Aid appropriated above the $528.0 million is to be distributed under a new equalization schedule created by the KSBOE. The State Board of Education chose to develop its formula based on each district’s local effort towards special education expenses.

### A54. KLRD and Division of the Budget, Spring 2026 Education Consensus Estimates (May 21, 2026)

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department / Division of the Budget
- Date: 2026-05-21
- URL: https://klrd.gov/wp-content/uploads/2026/05/2026SpringEdConsensusEst_5-21-26_updated.pdf
- Accessed: 2026-12-19
- File: klrd-spring-2026-education-consensus-estimate.txt

**Fact:** p. 2 — BASE for FY 2026 (school year 2025-26)

> The Base Aid for Student Excellence (BASE) in FY 2026 is $5,615 per student. As of FY 2024, the BASE increases yearly by the average CPI-U Midwest inflation rate from the last three years. In FY 2026, this was a 4.4 percent increase from the previous fiscal year, where the BASE was $5,378.

**Fact:** p. 3 — BASE for FY 2027 (school year 2026-27); no more adjustments

> The BASE for FY 2027 is $5,778 per student. This is an increase of $163, or 2.9 percent, from FY 2026. There will be no more adjustments to the BASE amount for FY 2027.

**Fact:** p. 4 — FY 2028 BASE estimate

> The BASE estimate for FY 2028 is $5,940 per student. For FY 2028, this is estimated to be an increase of $162, or 2.8 percent, from FY 2027. This amount will be revisited in both the Fall 2026 and the Spring 2027 Education Consensus meetings.

**Fact:** p. 2 — FY 2026 supplemental state aid and special education aid as approved

> Both Supplemental State Aid ($595.0 million SGF) and Special Education State Aid ($611.2 million SGF) remain at the amounts approved by the 2026 Legislature.

**Fact:** p. 3 — FY 2027 special education aid as approved

> Both Supplemental State Aid ($613.0 million SGF) and Special Education State Aid ($617.0 million SGF) remain at the amounts approved by the 2026 Legislature.

### A55. KLRD and Division of the Budget, Fall 2026 Education Consensus Estimates (Nov. 10, 2026)

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department / Division of the Budget
- Date: 2026-11-10 (presented to the task force 2026-11-17)
- URL: https://www.kslegislature.gov/li/b2025_26/committees/testimony/pdf/?apn=b2025_26/year2/other_committees/ctte_tf_edu_fund_task_force_1/testimony/published/ctte_tf_edu_fund_task_force_1_20261117_02_testimony.html
- Accessed: 2026-12-19
- File: tf-2026-11-17-fall-2026-education-consensus-memo.txt
- Note: Dollars in the chart are in thousands, as the chart states. The chart extraction does not show which of the four percentages belongs to which column; they follow the column order approved FY 2027, Fall 2026 FY 2027, FY 2028, FY 2029, but the owner should confirm on the PDF page. Chart BASE "Approved" $5,782 differs from the $5,778 the memo states for FY 2027.

**Fact:** p. 1 — KSEEA expires July 1, 2027; later-year estimates are based on the act

> With the Kansas School Equity and Enhancement Act (KSEEA) expiring on July 1, 2027, the Education Consensus Group’s practice of following current law would typically lead to only estimations for FY 2027. However, to provide for budget planning, the Fall 2026 Education Consensus Estimate does include estimates for FY 2028 and FY 2029 based on KSEEA.

**Fact:** p. 2 — FY 2027 state foundation aid estimate ($3.8 billion; $2.8 billion SGF)

> For State Foundation Aid, the estimate includes expenditures of $3.8 billion from all funding sources, including $2.8 billion SGF, in FY 2027. This is an all funds decrease of $97.8 million, including an SGF decrease of $110.2 million, below the FY 2027 approved amount.

**Fact:** p. 2 — FY 2027 BASE $5,778 (from $5,615)

> The Base Aid for Student Excellence (BASE) in FY 2027 is $5,778 per student. As of FY 2024, the BASE increases yearly by the average CPI-U Midwest inflation rate from the last three years. In FY 2027, this was a 2.9 percent increase from the previous fiscal year, where the BASE was $5,615.

**Fact:** p. 2 — Special education aid: $617.0 million to $617.2 million

> Special Education State Aid increases slightly from $617.0 million SGF to $617.2 million SGF, due to reappropriations.

**Fact:** p. 3 — FY 2028 BASE estimate $5,952

> The BASE for FY 2028 is estimated to be $5,952 per student. This is an increase of $174, or 3.0 percent, from FY 2027. This amount will be revisited in the Spring 2027 Education Consensus meeting.

**Fact:** p. 5, chart — BASE: approved, Fall 2026 estimate (FY 2027), FY 2028, FY 2029

> BASE $ 5,782 $ 5,778 (4) -0.1% $ 5,952 174 3.0% $ 6,129 $ 177 3.0% $ 347 6.0%

**Fact:** p. 5, chart — Weighted FTE enrollment estimates

> Weighted FTE Enrollment 664,000 651,000 (13,000) -2.0% 646,000 (5,000) -0.8% 646,000 - 0.0% (18,000) -2.8%

**Fact:** p. 5, chart — Virtual state aid ($ thousands)

> Virtual State Aid $ 72,000 $ 89,000 17,000 23.6% $ 80,000 (9,000) -10.1% $ 82,000 2,000 2.5% 10,000 11.2%

**Fact:** p. 5, chart — Statewide 20 mills ($ thousands)

> 20 Mills 929,200 941,700 12,500 1.3% 979,500 37,800 4.0% 1,016,900 37,400 3.8% 87,700 9.3%

**Fact:** p. 5, chart — Special education state aid SGF ($ thousands) and printed percent of excess costs

> Special Education State Aid State General Fund $ 617,019 $ 617,169 $ 150 0.0% $ 617,019 (150) 0.0% $ 617,019 $ - 0.0% $ - 0.0% Percent of Excess Costs 65.3% 64.7% 61.3% 58.4%

### A56. KSDE, Base State Aid and Weightings History (Kansas School Finance)

- Type: agency document
- Issuer: Kansas State Department of Education
- Date: Undated; tables to 2026-27
- URL: https://www.ksde.gov/docs/default-source/sf/school-finance-historyeab4d8a2-28dd-4020-b797-00ba7d1def5c.pdf?sfvrsn=5d987fa3_2
- Accessed: 2026-12-19
- File: ksde-school-finance-history.txt

**Fact:** p. 4 — KSDE: BASE adjusted by CPI-U Midwest from 2023-24; State Board reduces BASE if aid is short

> Beginning in SY 2023-2024, the BASE will be adjusted by the average percentage increase in the Consumer Price Index for all urban consumers (CPI-U) in the Midwest region during the three immediately preceding school years. The Kansas School Equity and Enhancement Act (KSEEA) includes a provision that if appropriations in any school year for State Foundation Aid is not sufficient to pay school districts’ computed entitlements, then the State Board of Education (State Board) will reduce the BASE to the amount necessary to match State Foundation Aid entitlements of school districts with the amount of State Foundation Aid available.

**Fact:** p. 4, table — BASE and "Supp General" (artificial BASE), 2026-27 and 2025-26

> 2026-2027 $5,778 $5,857 2025-2026 $5,615 $5,692

**Fact:** p. 7 — The 10 percent minimum at-risk weighting was removed in 2018 after Gannon V

> A 2018 amendment eliminated the language that provided for a 10.0 percent minimum for the at-risk student weighting in response to the Kansas Supreme Court’s fifth ruling in Gannon v. State (Gannon V).

### A57. KSDE payment file: FY 2026 state foundation aid payments, state total (Net SFA column)

- Type: agency document
- Issuer: Kansas State Department of Education (payment information page)
- Date: Payments through 2026-06 (FY 2026)
- URL: https://www.ksde.gov/docs/default-source/sf/total-state-foundation-aid-fy26749cdd70-f236-47c1-98f9-e2806894312f.pdf?sfvrsn=478af091_2
- Accessed: 2026-12-19
- File: ksde-total-sfa-fy26.txt

**Fact:** first page, "State Total" row — FY 2026 state foundation aid payments, state total (Net SFA column)

> FY 2026 State Foundation Aid Payments (GSA) SDFF - School SDFF - School District Mill District Mill Code 06 Levy Levy General Fund USD County District Name July August September October November December January February March April May June Split June Split SFA Refunded Net SFA Deposit Date 7/11/2025 8/1/2025 9/2/2025 10/2/2025 11/3/2025 12/1/2025 1/2/2026 2/2/2026 3/2/2026 4/1/2026 5/1/2026 6/15/2026 6/22/2026 State Total 240,436,119 226,380,994 311,858,385 354,132,668 332,761,014 335,797,891 334,987,891 410,207,568 245,758,880 255,281,867 202,427,504 264,160,967 252,127,822 0 3,766,319,570

### A58. KSDE payment file: FY 2026 special education state aid payments, state total

- Type: agency document
- Issuer: Kansas State Department of Education (payment information page)
- Date: Payments through 2026-06 (FY 2026)
- URL: https://www.ksde.gov/docs/default-source/sf/total-sped-fy26289a5961-501e-4037-9b4a-430ba47511b8.pdf?sfvrsn=4c89bc5f_2
- Accessed: 2026-12-19
- File: ksde-total-sped-fy26.txt

**Fact:** first page, "State Total" row — FY 2026 special education state aid payments, state total

> FY 2026 Special Education State Aid Payments USD October December January March April June Total Refunded Net Total Deposit Date 10/15/2025 12/15/2025 1/15/2026 3/13/2026 4/15/2026 6/1/2026 State Total 113,438,373 105,887,569 83,000,302 64,457,620 68,225,820 176,014,767 611,024,451 0 611,024,451

### A59. KSDE payment file: FY 2027 state foundation aid payments, July to December 2026 only

- Type: agency document
- Issuer: Kansas State Department of Education (payment information page)
- Date: Payments through 2026-12-02
- URL: https://www.ksde.gov/docs/default-source/sf/total-state-foundation-aid-fy27cd2fc1a0f63847689b7d63188a4b3258.pdf?Status=Master&sfvrsn=58178690_3
- Accessed: 2026-12-19
- File: ksde-total-sfa-fy27.txt
- Note: A partial-year payment file, not an annual total.

**Fact:** first page, "State Total" row — Payments made July to December 2026; later months show 0

> FY 2027 State Foundation Aid Payments (GSA) SDFF - School SDFF - School District Mill District Mill Code 06 Levy Levy June General Fund USD County District Name July August September October November December January February March April May June Split June Split Correction SFA Refunded Net SFA Deposit Date 7/17/2026 8/3/2026 9/1/2026 10/1/2026 11/2/2026 12/2/2026 1/1/2027 2/1/2027 3/1/2027 4/1/2027 5/3/2027 6/17/2027 6/23/2027 State Total 252,372,491 233,242,510 322,299,936 370,119,301 332,943,630 340,625,391 0 0 0 0 0 0 0 0 0 1,851,603,259

### A60. KSDE Legal Max General Fund, FY 2026 (Final): statewide totals extracted from the workbook

- Type: agency document (spreadsheet; text extracted by script)
- Issuer: Kansas State Department of Education
- Date: Workbook listed as "FY 2026 Legal Max (Final)"
- URL: https://www.ksde.gov/docs/default-source/sf/2026-legalmax64133635-366a-45fc-bd3d-2384f1830ee0.xlsm?sfvrsn=65925dac_2
- Accessed: 2026-12-19
- File: ksde-legal-max-fy2026-state-totals.txt
- Note: The text file was written by script from the workbook (header text in row 3, value in row 4); verify against the workbook. "Special Education State Aid" in column AO ($598,091,275) differs from the KSDE payment total above ($611,024,451); the reason is not stated in the workbook.

**Fact:** sheet "2026 Legal Max", row 4 — Adjusted enrollment and preschool-aged at-risk count

> Column S | Adjusted Enrollment | 442752.8 Column T | Preschool-Aged At-Risk | 5950 Column U | Total Adjusted Enrollment (incl Pre-K AR) | 448702.8

**Fact:** row 4 — Free-lunch headcount, at-risk weighted FTE, high-density at-risk weighted FTE

> Column AE | Free Lunch (9/20 + 2/20) | 189707 Column AF | At-Risk (Free Lunch) WTD FTE | 91818.7 Column AG | High Density At-Risk (USD) | 12602.9 Column AH | High Density At-Risk (School) | 13291.3 Column AI | High Density At-Risk WTD FTE | 13857.5

**Fact:** row 4 — Bilingual, CTE, low/high enrollment weighted FTE

> Column V | Low and High Enrollment WTD FTE | 53780.3 Column X | Bilingual Contact Hours WTD FTE | 7690.1 Column Z | Bilingual Headcount WTD FTE | 8054.8 Column AA | Bilingual (max Hrs or Hdct) WTD FTE | 8692.5 Column AB | Career / Tech Ed Contact Hours (9/20 + 2/20) | 113103.2 Column AC | Career / Tech Ed WTD FTE | 9426.6

**Fact:** row 4 — Transportation, ancillary, COLA, special education weighted FTE

> Column AJ | Transportation FTE > = 2.5 Miles (9/20 + 2/20) | 127141.8 Column AK | Transportation State Aid | 120933306 Column AL | Transportation WTD FTE | 21537.599999999999 Column AM | Ancillary WTD FTE | 1416.2 Column AN | Cost of Living WTD FTE | 9463.1 Column AO | Special Education State Aid | 598091275 Column AP | Special Education WTD FTE | 106516.5

**Fact:** row 4 — Total weighted FTE, virtual FTE and virtual state aid

> Column AR | WTD FTE (excl COLA; incl SPED) | 755784.7 Column AS | WTD FTE (excl SPED) | 658731.30000000005 Column AT | Virtual Full-Time FTE ($5,600) | 10263 Column AU | Virtual Part-Time FTE ($5,600) | 1912.3 Column AV | Virtual Credits (20yrs & Older) ($709) | 7413.5 Column AW | Virtual Credits (Dropout 19 & Under) ($709) | 148 Column AX | Virtual State Aid | 73542793

**Fact:** sheet "Weighting Factors" — BASE used (FY 2026) and factors

> Current BASE GF | 5615 Career/Tech Ed Factor | 0.5 Biling Hrs Factor | 0.39500000000000002 Biling Hdct Factor | 0.185 Free Lunch Factor | 0.48399999999999999 New Facilities Factor | 0.25 | BASE LOB | 5692

### A61. KSDE Legal Max General Fund, FY 2027: statewide totals extracted from the workbook

- Type: agency document (spreadsheet; text extracted by script)
- Issuer: Kansas State Department of Education
- Date: Workbook listed as "FY 2027 Legal Max (Audited)"
- URL: https://www.ksde.gov/docs/default-source/sf/2027-legalmax42796d52711a496aab76909c685e4367.xlsm?Status=Master&sfvrsn=a363245f_3
- Accessed: 2026-12-19
- File: ksde-legal-max-fy2027-state-totals.txt
- Note: Same extraction method and caveat as the FY 2026 entry.

**Fact:** sheet "2027 Legal Max", row 4 — Adjusted enrollment and preschool-aged at-risk count

> Column S | Adjusted Enrollment | 434269.4 Column T | Preschool-Aged At-Risk | 6165.6 Column U | Total Adjusted Enrollment (incl Pre-K AR) | 440435

**Fact:** row 4 — Free-lunch headcount, at-risk weighted FTE, high-density at-risk weighted FTE

> Column AE | Free Lunch (9/20 + 2/20) | 184886 Column AF | At-Risk (Free Lunch) WTD FTE | 89484.9 Column AG | High Density At-Risk (USD) | 12314.8 Column AH | High Density At-Risk (School) | 13026.1 Column AI | High Density At-Risk WTD FTE | 13522.4

**Fact:** row 4 — Total weighted FTE, virtual FTE and virtual state aid

> Column AR | WTD FTE (excl COLA; incl SPED) | 752276.6 Column AS | WTD FTE (excl SPED) | 648452.6 Column AT | Virtual Full-Time FTE ($5,600) | 12598 Column AU | Virtual Part-Time FTE ($5,600) | 2401.6999999999998 Column AV | Virtual Credits (20yrs & Older) ($709) | 7600.39 Column AW | Virtual Credits (Dropout 19 & Under) ($709) | 178.5 Column AX | Virtual State Aid | 89513555

**Fact:** sheet "Weighting Factors" — BASE used (FY 2027)

> Current BASE GF | 5778 Career/Tech Ed Factor | 0.5 Biling Hrs Factor | 0.39500000000000002 Biling Hdct Factor | 0.185 Free Lunch Factor | 0.48399999999999999 New Facilities Factor | 0.25 | BASE LOB | 5857

### A62. Revisor of Statutes memo to the Education Funding Task Force: history of the statewide excess cost formula and 92 percent rate in K.S.A. 72-3422 (Aug. 13, 2025)

- Type: legislative staff analysis
- Issuer: Kansas Office of Revisor of Statutes
- Date: 2025-08-13
- URL: https://www.kslegislature.gov/li/b2025_26/committees/testimony/pdf/?apn=b2025_26/year2/other_committees/ctte_tf_edu_fund_task_force_1/testimony/published/ctte_tf_edu_fund_task_force_1_20250813_07_testimony.html
- Accessed: 2026-12-19
- File: tf-2025-08-13-history-excess-cost-72-3422-revisor.txt
- Note: The same memo is also posted for the Dec. 10, 2026 meeting (20261210_19).

**Fact:** p. 3 — Rate set in 2005: 85, 88, then 91 percent; amended in the 2005 special session to 92 percent from 2006-07

> SY 2005-2006 = 85% of statewide excess cost. • SY 2006-2007 = 88% of statewide excess cost. • SY 2007-2008 and each school year thereafter = 91% of statewide excess cost.10 In Montoy III, the Kansas supreme court evaluated whether the legislature achieved constitutional compliance. The Kansas supreme court held that the Legislative response "falls short of providing constitutionally adequate funding for public education."11 Regarding special education, the court took note of the legislature's plan to increase special education state aid funding and found that the increase for the 2005-2006 school year would only result in an additional $17.7 million for special education state aid. 12 The Court noted that such increase stands in contrast to the 2001 Augenblick & Myers study which recommended an increase of nearly $102.9 million for special education state aid. 13 In response to Montoy III, during the 2005 special legislative session, the legislature further increased school funding levels, including for special education state aid. As part of such response, the legislature amended its statutory plan to increase special education state aid as follows: • For SY 2005-2006 = 89.3% of statewide excess cost. • For SY 2006-2007 and each school year thereafter = 92% of statewide excess cost.

**Fact:** p. 4 — 92 percent kept in 2006 and in statute since

> In the 2006 regular session, the legislature maintained the 92% funding rate in K.S.A. 72- 3422 for the ensuing 2006-2007 school year and each school year thereafter.17 Such funding rate has remained in statute since.

**Fact:** p. 4 — 2024 revision of the excess cost formula (SB 387, section 14)

> The most noteworthy statutory revision to such formula occurred in 2024 through the enactment of section 14 of 2024 SB 387.

### A63. KLRD memo: Overview of Excess Cost and Special Education Reimbursements (May 6, 2025)

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: 2025-05-06
- URL: https://www.kslegislature.gov/li/b2025_26/committees/testimony/pdf/?apn=b2025_26/year2/other_committees/ctte_tf_edu_fund_task_force_1/testimony/published/ctte_tf_edu_fund_task_force_1_20250506_18_testimony.html
- Accessed: 2026-12-19
- File: tf-2025-05-06-klrd-overview-excess-cost-special-ed-reimbursements.txt

**Fact:** p. 1 — "Excess costs" is not defined in statute; how it is computed

> The term “excess costs” is not defined in statute; however, it refers to the cost of providing special education and related services after the per-pupil cost of regular education, federal special education aid, Medicaid reimbursements, and state hospital administrative costs have been subtracted from the total special education expenditures. [Note: The Kansas Department of Education (KSDE) is responsible for calculating excess costs and the statutory state aid amount, using the formula provided in KSA 2024 Supp. 72-3422. KSDE estimates the current year total special education expenditures by applying an inflationary factor to the prior year’s actual expenditures.] Excess Costs = Total Expenditures – Per-pupil Cost of Regular Education – Federal Special Education Aid – Medicaid Reimbursements – State Hospital Administrative Costs

### Part A: Not found / conflicts

**Not found (what was tried)**

- The task force's own adopted recommendations or draft report: the committee's testimony list on kslegislature.gov (fragment pages for Nov. 17, Nov. 18 and Dec. 10, 2026) and its minutes list (minutes only through May 6, 2025) were read; nothing dated Dec. 11, 2026 or later is posted. The 13 recommendations are known only from the news reports in A48 and A49 (secondary). The report is due Jan. 11, 2027.
- Any 2025 or 2026 enacted act that amends, extends or replaces K.S.A. 72-5176 or the formula: the KLISS bill-status feed for the 2025-26 biennium (1,522 bills) was searched by title and by cited statute numbers; only SB 342 (A42-A43, died in committee) and the SB 315 floor amendment (A44-A45; SB 315 died in House committee) touch the expiration. The 72-5176 page prints no history after 2017 (A29). Bill text was not read for bills whose titles and statute citations do not mention the act. The Revisor's August 2026 list of amended sections shows no 2026 amendment to 72-5176 or the weighting sections: see D3.
- Whether the SB 315 amendment s_3988 was adopted in the Senate: the status record lists adopted and rejected amendments by senator but not by number (A45).
- A statute that makes the State Board prorate or lower BASE when the appropriation is short: not in K.S.A. 72-5131 to 72-5176 as displayed. KLRD (A53) and KSDE (A56) state the practice; K.S.A. 72-5132(e) defines BASE aid as "an amount appropriated by the legislature" (A2).
- The text of which portions of HB 2513 sec. 88(a) the Governor line-item vetoed (A51 note); the final enacted FY 2027 special education figure is confirmed only by KLRD (A52, A54, A55).
- KSDE "Explanation of Legal Max (Form 150)" guide: the page links an SDFQPA-era document (not read as obsolete). The KSDE page www.ksde.gov/Agency/Division-of-Fiscal-and-Administrative-Services/School-Finance returned 404; current pages are under /policy-and-funding/funding/school-finance.
- A KLRD or KSDE table of special education state aid as a percent of excess cost for each past year: not found. Available: the Fall 2026 chart line (A55, columns confirmed in D1) and KLRD's "74 percent to 80 percent" (A53). The April 21, 2026 KLRD weighting table is image-only; its FY 2024 rows are transcribed in D4.
- 2021 step in the high-density sunset (2019 to 2024): A39 gives the original (2019) and A40 shows 2024 changed to 2027; the 2021 act was not opened.

**Conflicts**

1. Who created the task force and when. KLRD (A46): "the 2025 Legislature established the Education Funding Task Force." The enrolled bill (A41): New Sec. 4, L. 2024, ch. 111, with members to be appointed "on or before November 30, 2024." The statute text controls; KLRD's wording is wrong or loose.
2. Task force chair. The legislature's committee page (A47) lists Sen. Renee Erickson as chair and Rep. Susan Estes as vice chair; HPPR (A49) calls Estes "chairwoman" in Dec. 2026. SB 387 sec. 4(f) alternates the chair by year (speaker designates in even years). Page may be stale; not resolved.
3. Special education percent of excess cost actually funded. KLRD Aug. 2025 (A53): "approximately 74 percent to 80 percent" over the past several years. Fall 2026 consensus chart (A55): 65.3%, 64.7%, 61.3%, 58.4%. HPPR (A49): the state has "consistently covered no more than 70%" and has not met 92 percent since 2011 (secondary). Different years and bases; not reconciled.
4. Special education aid FY 2026. KSDE payment file (A58): 611,024,451 paid; KSDE Legal Max FY 2026 column AO (A60): 598,091,275; KLRD Spring 2026 (A54): $611.2 million approved. FY 2027: KLRD $617.0 million (A54, A55) vs Legal Max FY 2027 column AO 657,883,503 (A61; see file). The workbook does not say what column AO measures.
5. BASE for 2026-27. KLRD Aug. 2025 (A53): $5,777 (an estimate); KLRD Spring and Fall 2026 (A54, A55) and KSDE (A56, A61): $5,778; the Fall 2026 chart (A55) shows the "Approved" (HB 2513 basis) figure as $5,782 and the estimate as $5,778.
6. COLA factor. Statute K.S.A. 72-5159(f)(2) (A22) and the 2023 session law (A40): 0.115. KLRD Aug. 2025 memo (A53), step 4: "C x 0.095". The memo is out of date.
7. Task force recommendation on the special education phase-in. KCTV (A48), rec. 11: "consider the State Board of Education's recommendation for a 4-year phase-in ... to reach 92% of excess cost funding by fiscal year 2031." HPPR (A49): the task force "declined to endorse" the plan and agreed only to ask the Legislature to "consider" it. These are consistent in substance (consider, not endorse) but the headlines differ.
8. Delay language. KCTV rec. 1: extend the act "for one year"; HPPR: delay an overhauled formula "until July 2028." Consistent in effect.
9. Evidence-based instruction period. KSDE history (A56, describing 2019 SB 16) says a five-year period; current K.S.A. 72-5153(e)(3) (A16) says a one-year period. Not conflicting laws, but KSDE's text is older.


---

## Part B: Where the money comes from, and reform legislation

### B1. K.S.A. 72-5142 (statewide school district ad valorem tax levy)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes (official code compilation)
- Date: Version as displayed 2026-12-19; history ends L. 2025, ch. 128, § 1; May 8
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0042.html
- Accessed: 2026-12-19
- File: ksa-72-5142.txt
- Note: The text shown on the Revisor site names only two school years for the 20-mill rate. No other year is printed in the section.

**Fact:** (a)-(b) — levy purposes; rate; school years named

> 72-5142. School district ad valorem tax levy; purposes; rate; disposition of proceeds. (a) The board of education of each school district shall levy an ad valorem tax upon the taxable tangible property of the school district in the school years specified in subsection (b) for the purpose of: (1) Financing that portion of the school district's general fund budget that is not financed from any other source provided by law; (2) paying a portion of the costs of operating and maintaining public schools in partial fulfillment of the constitutional obligation of the legislature to finance the educational interests of the state; and (3) with respect to any redevelopment school district established prior to July 1, 1997, pursuant to K.S.A. 12-1771, and amendments thereto, paying a portion of the principal and interest on bonds issued by cities under authority of K.S.A. 12-1774, and amendments thereto, for the financing of redevelopment projects upon property located within the school district. (b) The tax required under subsection (a) shall be levied at a rate of 20 mills in the school years 2025-2026 and 2026-2027.

**Fact:** (c) — proceeds remitted to state treasurer and credited to the state school district finance fund

> (c) The proceeds from the tax levied by a district under authority of this section, except the proceeds of such tax levied for the purpose described in subsection (a)(3), shall be remitted to the state treasurer in accordance with the provisions of K.S.A. 75-4215, and amendments thereto. Upon receipt of each such remittance, the state treasurer shall deposit the entire amount in the state treasury to the credit of the state school district finance fund.

**Fact:** (d) — prohibition on proceeding under three other sections

> (d) No school district shall proceed under K.S.A. 79-1964, 79-1964a or 79-1964b, and amendments thereto.

**Fact:** history line and cross reference — session law history; cross reference to the residential exemption

> History: L. 2017, ch. 95, § 14; L. 2019, ch. 19, § 11; L. 2021, ch. 115, § 3; L. 2023, ch. 98, § 15; L. 2025, ch. 128, § 1; May 8.

> Cross References to Related Sections: Residential property tax exemption, see 79-201x.

### B2. K.S.A. 79-201x (residential property exempt from the statewide school levy)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history ends L. 2024, ch. 1, § 9 (Special Session); June 27
- URL: https://www.ksrevisor.gov/statutes/chapters/ch79/079_002_0001x.html
- Accessed: 2026-12-19
- File: ksa-79-201x.txt
- Note: The current section is one sentence. It has no subsection providing an annual adjustment of the dollar amount. See the 2024 Special Session ch. 1 (SB 1) entry below for the adjustment language that act struck.

**Fact:** 79-201x — exemption amount and years

> 79-201x. Property exempt from taxation; residential property exempt from statewide school levy. For taxable year 2024, and all taxable years thereafter, the following described property, to the extent herein specified, shall be and is hereby exempt from the property tax levied pursuant to the provisions of K.S.A. 72-5142, and amendments thereto: Property used for residential purposes to the extent of $75,000 of its appraised valuation.

**Fact:** history line and cross reference — session law history; transfer cross reference

> History: L. 1997, ch. 42, § 1; L. 1998, ch. 130, § 26; L. 1999, ch. 165, § 9; L. 2001, ch. 215, § 9; L. 2003, ch. 147, § 36; L. 2005, ch. 152, § 43; L. 2007, ch. 152, § 8; L. 2009, ch. 97, § 2; L. 2011, ch. 110, § 3; L. 2013, ch. 99, § 9; L. 2015, ch. 4, § 73; L. 2017, ch. 95, § 103; L. 2019, ch. 19, § 19; L. 2021, ch. 115, § 5; L. 2022, ch. 63, § 32; L. 2024, ch. 1, § 9 (Special Session); June 27.

> Cross References to Related Sections: State general fund transfer to state school district finance fund, 72-5133a.

### B3. K.S.A. 72-5133 and 72-5133a (state school district finance fund; transfers when the exemption increases)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Versions as displayed 2026-12-19; 72-5133 history ends L. 2018, ch. 57, § 3; 72-5133a history L. 2024, ch. 1, § 3 (Special Session)
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0033.html ; https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0033a.html
- Accessed: 2026-12-19
- File: ksa-72-5133.txt, ksa-72-5133a.txt
- Note: Both files were also saved by another researcher; they are the same pages.

**Fact:** 72-5133 (a)-(c) — what is credited to the state school district finance fund; its use

> 72-5133. Same; state school district finance fund. (a) The state school district finance fund, established by K.S.A. 1991 Supp. 72-7081, prior to its repeal, is hereby continued in existence and shall consist of: (1) All moneys credited to such fund under K.S.A. 2017 Supp. 72-6463 through 72-6481, prior to July 1, 2017; and (2) all amounts transferred to such fund under K.S.A. 72-5136, 72-5142, 72-5143, 72-5158, 72-5159 and 72-5160, and amendments thereto. (b) The state school district finance fund shall be used for the purpose of school district finance and for no other governmental purpose. It is the intent of the legislature that the fund shall remain intact and inviolate for such purpose, and moneys in the fund shall not be subject to the provisions of K.S.A. 75-3722, 75-3725a and 75-3726a, and amendments thereto. (c) Amounts in the state school district finance fund shall be allocated and distributed to school districts as a portion of state foundation aid provided for under this act.

**Fact:** 72-5133a — general fund transfer to the finance fund if the exemption rises above $42,049

> 72-5133a. Transfers to state school district finance fund from state general fund. On August 15, 2024, and each August 15 thereafter, the director of the budget, in consultation with the director of property valuation, shall certify to the director of accounts and reports if the exemption provided by K.S.A. 79-201x, and amendments thereto, is increased from $42,049 for any tax year. The director of the budget shall certify to the director of accounts and reports and shall transfer a copy of such certification to the director of legislative research the amount of revenue that the increase in the exemption provided by K.S.A. 79-201x, and amendments thereto, would have generated for the tax year if the exemption amount was $42,049. Upon receipt of such certification, or as soon thereafter as moneys are available, the director of accounts and reports shall transfer such certified amount from the state general fund to the state school district finance fund of the department of education.

### B4. K.S.A. 72-5132 (definitions: local foundation aid, state foundation aid, total foundation aid) and 72-5134 (determination of state foundation aid)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Versions as displayed 2026-12-19; 72-5132 history ends L. 2024, ch. 62, § 1; 72-5134 history L. 2017, ch. 95, § 6
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0032.html ; https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0034.html
- Accessed: 2026-12-19
- File: ksa-72-5132.txt, ksa-72-5134.txt
- Note: Part A also covers these sections for the formula. They are quoted here only for how the statewide levy relates to local and state foundation aid.

**Fact:** definitions section, (t) — definition of local foundation aid (the 20-mill levy is not listed among its items)

> (t) "Local foundation aid" means the sum of the following amounts: (1) An amount equal to any unexpended and unencumbered balance remaining in the general fund of the school district, except moneys received by the school district and authorized to be expended for the purposes specified in K.S.A. 72-5168, and amendments thereto; (2) an amount equal to any remaining proceeds from taxes levied under authority of K.S.A. 72-7056 and 72-7072, prior to their repeal; (3) an amount equal to the amount deposited in the general fund in the current school year from moneys received in such school year by the school district under the provisions of K.S.A. 72-3123(a), and amendments thereto; (4) an amount equal to the amount deposited in the general fund in the current school year from moneys received in such school year by the school district pursuant to contracts made and entered into under authority of K.S.A. 72-3125, and amendments thereto; (5) an amount equal to the amount credited to the general fund in the current school year from moneys distributed in such school year to the school district under the provisions of articles 17 and 34 of chapter 12 of the Kansas Statutes Annotated, and amendments thereto, and under the provisions of articles 42 and 51 of chapter 79 of the Kansas Statutes Annotated, and amendments thereto; (6) an amount equal to the amount of payments received by the school district under the provisions of K.S.A. 72-3423, and amendments thereto; and (7) an amount equal to the amount of any grant received by the school district under the provisions of K.S.A. 72-3425, and amendments thereto.

**Fact:** definitions section, (ii) and (kk) — definitions of state foundation aid and total foundation aid

> (ii) "State foundation aid" means the amount of aid distributed to a school district as determined by the state board pursuant to K.S.A. 72-5134, and amendments thereto.

> (kk) "Total foundation aid" means an amount equal to the product obtained by multiplying the BASE aid by the adjusted enrollment of a school district.

**Fact:** 72-5134 — state foundation aid is total foundation aid minus local foundation aid

> 72-5134. Same; determination of state foundation aid. In each school year, the state board shall determine the amount of state foundation aid for each school district for such school year. The state board shall determine the amount of the school district's local foundation aid for the school year. If the amount of the school district's local foundation aid is greater than the amount of total foundation aid determined for the school district for the school year, the school district shall not receive state foundation aid in any amount. If the amount of the school district's local foundation aid is less than the amount of total foundation aid determined for the school district for the school year, the state board shall subtract the amount of the school district's local foundation aid from the amount of total foundation aid. The remainder is the amount of state foundation aid the school district shall receive for the school year.

### B5. K.S.A. 72-5143 (local option budget; supplemental general fund)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history ends L. 2024, ch. 111, § 16; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0043.html
- Accessed: 2026-12-19
- File: ksa-72-5143.txt
- Note: Subsection (f) (transition from pre-July 1, 2017 resolutions) is not quoted.

**Fact:** (a)-(b) — required LOB (15% of total foundation aid) and board-only authority up to the prior-year statewide average

> 72-5143. Local option budget; authority to adopt; limitations; supplemental general fund. (a) In each school year, the board of education of a school district shall adopt, by resolution, a local option budget equal to 15% of the school district's total foundation aid. (b) If the board of education of a school district desires local option budget authority above the amount required under subsection (a), the board may adopt, by resolution, a local option budget in an amount that does not exceed the statewide average for the preceding school year as determined by the state board pursuant to subsection (j). The adoption of a resolution pursuant to this section shall require a majority vote of the members of the board. Such resolution shall be effective upon adoption and shall require no other procedure, authorization or approval.

**Fact:** (c), first part — board resolution above the (b) amount, up to the state prescribed percentage; publication; protest petition form (10% of electors, 40 days)

> (c) If the board of a school district desires local option budget authority above the amount authorized under subsection (b), the board may adopt, by resolution, such budget in an amount not to exceed the state prescribed percentage. The adoption of a resolution pursuant to this subsection shall require a majority vote of the members of the board. The resolution shall be published at least once in a newspaper having general circulation in the school district. The resolution shall be published in substantial compliance with the following form: Unified School District No. _______, ____________ County, Kansas. RESOLUTION Be It Resolved that: The board of education of the above-named school district shall be authorized to adopt a local option budget in each school year in an amount not to exceed ____% of the amount of total foundation aid. The local option budget authorized by this resolution may be adopted, unless a petition in opposition to the same, signed by not less than 10% of the qualified electors of the school district, is filed with the county election officer of the home county of the school district within 40 days after publication of this resolution. If a petition is filed, the county election officer shall submit the question of whether adoption of the local option budget shall be authorized to the electors of the school district at an election called for the purpose or at the next general election, as is specified by the board of education of the school district.

**Fact:** (c), second part — petition and election procedure; abandonment

> All of the blanks in the resolution shall be filled appropriately. If a sufficient petition is not filed, the board may adopt a local option budget. If a sufficient petition is filed, the board may notify the county election officer of the date of an election to be held to submit the question of whether adoption of a local option budget shall be authorized. Any such election shall be noticed, called and held in the manner provided by K.S.A. 10-120, and amendments thereto. If the board fails to notify the county election officer within 30 days after a sufficient petition is filed, the resolution shall be deemed abandoned and no like resolution shall be adopted by the board within the nine months following publication of the resolution.

**Fact:** (d)-(e) — authority continuous and permanent unless the resolution says otherwise; renewal or increase

> (d) Unless specifically stated otherwise in the resolution, the authority to adopt a local option budget shall be continuous and permanent. The board of any school district that is authorized to adopt a local option budget may adopt a budget in an amount less than the amount authorized, provided the board adopts a local option budget in an amount equal to or greater than the amount required under subsection (a). (e) The board of any school district may initiate procedures to renew or increase the authority to adopt a local option budget at any time during a school year after the tax levied pursuant to K.S.A. 72-5147, and amendments thereto, is certified to the county clerk under any existing authorization.

**Fact:** (g)-(h) — maximum under all resolutions; April 1 notice of intent to increase

> (g) Any resolution adopted pursuant to this section may revoke or repeal any resolution previously adopted by the board. If the resolution does not revoke or repeal previously adopted resolutions, all resolutions that are in effect shall expire on the same date. The maximum amount of the local option budget of a school district under all resolutions in effect shall not exceed the state prescribed percentage in any school year. (h) For school year 2019-2020 and each school year thereafter, the board of any school district that desires to increase its local option budget authority for the immediately succeeding school year shall submit written notice of such intent to the state board by April 1 of the current school year. Such notice shall include the local option budget authority, expressed as a percentage of the school district's total foundation aid, to be adopted for the immediately succeeding school year. The board of a school district shall not adopt a local option budget in excess of the authority stated in a notice submitted pursuant to this subsection.

**Fact:** (i) — supplemental general fund; required transfers to at-risk, bilingual and special education funds; use; unexpended balances

> (i) (1) There is hereby established in each school district that adopts a local option budget a supplemental general fund, which shall consist of all amounts deposited therein or credited thereto according to law. (2) (A) Of the moneys deposited in or otherwise credited to the supplemental general fund of a school district pursuant to K.S.A. 72-5147, and amendments thereto, an amount that is proportional to that amount of such school district's total foundation aid attributable to the at-risk student weighting as compared to such district's total foundation aid shall be transferred to the at-risk education fund of such school district and shall be expended in accordance with K.S.A. 72-5153, and amendments thereto. (B) Of the moneys deposited in or otherwise credited to the supplemental general fund of a school district pursuant to K.S.A. 72-5147, and amendments thereto, an amount that is proportional to that amount of such school district's total foundation aid attributable to the bilingual weighting as compared to such district's total foundation aid shall be transferred to the bilingual education fund of such school district and shall be expended in accordance with K.S.A. 72-3613, and amendments thereto. (C) Of the moneys deposited in or otherwise credited to the supplemental general fund of a school district pursuant to K.S.A. 72-5147, and amendments thereto, an amount that is proportional to that amount of such school district's total foundation aid attributable to the special education weighting as compared to such school district's total foundation aid shall be transferred to the special education fund of such school district and expended in accordance with K.S.A. 72-3422, and amendments thereto. (3) Subject to the limitations imposed under paragraph (4), amounts in the supplemental general fund may be expended for any purpose for which expenditures from the general fund are authorized or may be transferred to any categorical fund of the school district. Amounts in the supplemental general fund attributable to any percentage over 25% of total foundation aid determined for the current school year may be transferred to the capital improvements fund of the school district and the capital outlay fund of the school district if such transfers are specified in the resolution authorizing the adoption of a local option budget in excess of 25%. (4) Amounts in the supplemental general fund may not be expended for the purpose of making payments under any lease-purchase agreement involving the acquisition of land or buildings that is entered into pursuant to the provisions of K.S.A. 72-1149, and amendments thereto. (5) (A) Except as provided in subparagraph (B), any unexpended moneys remaining in the supplemental general fund of a school district at the conclusion of any school year in which a local option budget is adopted shall be maintained in such fund. (B) If the school district received supplemental state aid in the school year, the state board shall determine the ratio of the amount of supplemental general state aid received to the amount of the local option budget of the school district for the school year and multiply the total amount of the unexpended moneys remaining by such ratio. An amount equal to the amount of the product shall be transferred to the general fund of the school district or remitted to the state treasurer in accordance with the provisions of K.S.A. 75-4215, and amendments thereto. Upon receipt of any such remittance, the state treasurer shall deposit the same in the state treasury to the credit of the state school district finance fund.

**Fact:** (j)-(l) — state board determines statewide average percentage; definitions including "state prescribed percentage" (33%)

> (j) Each year, the state board shall determine the statewide average percentage of local option budgets legally adopted by school districts for the preceding school year. (k) The provisions of this section shall be subject to the provisions of K.S.A. 72-5144, and amendments thereto. (l) As used in this section: (1) "Authorized to adopt a local option budget" means that a school district has adopted a resolution pursuant to subsection (c). (2) "State prescribed percentage" means 33% of the total foundation aid of the school district in the current school year. (3) "Total foundation aid" means the same as defined in K.S.A. 72-5132, and amendments thereto.

**Fact:** history line — session law history

> History: L. 2017, ch. 95, § 15; L. 2018, ch. 57, § 4; L. 2018, ch. 70, § 5; L. 2024, ch. 111, § 16; July 1.

### B6. K.S.A. 72-5144 (alternative calculation of local option budget)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history L. 2018, ch. 70, § 2; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0044.html
- Accessed: 2026-12-19
- File: ksa-72-5144.txt

**Fact:** (a)-(e) — alternative LOB calculation using a BASE of $4,490 (adjusted by CPI) and 2008-2009 special education aid

> 72-5144. Same; alternative calculation of local option budget. (a) (1) Subject to the provisions of subsection (e), the provisions of this subsection shall apply in any school year in which the amount of BASE aid is $4,490 or less. (2) The board of education of a school district may adopt a local option budget that does not exceed the local option budget calculated as if the BASE aid was $4,490, or that does not exceed the local option budget as calculated pursuant to K.S.A. 72-5143, and amendments thereto, whichever is greater. (b) The board of education of a school district may adopt a local option budget that does not exceed the local option budget calculated as if the school district received state aid for special education and related services equal to the amount of state aid for special education and related services received in school year 2008-2009, or that does not exceed the local option budget as calculated pursuant to K.S.A. 72-5143, and amendments thereto, whichever is greater. (c) The board of any school district may exercise the authority granted under subsection (a) or (b) or both subsections (a) and (b). (d) To the extent that the provisions of K.S.A. 72-5143, and amendments thereto, conflict with this section, this section shall control. (e) For school year 2019-2020, and each school year thereafter, the specified dollar amount used in subsection (a) for purposes of determining the local option budget of a school district shall be the specified dollar amount used for the immediately preceding school year plus an amount equal to the average percentage increase in the consumer price index for all urban consumers in the midwest region as published by the bureau of labor statistics of the United States department of labor during the three immediately preceding school years.

**Fact:** history line and revisor note — history; section number reassigned

> History: L. 2018, ch. 70, § 2; July 1.

> Revisor's Note: Former section 72-5144 was repealed by L. 2018, ch.57, § 18, and the number reassigned to the current text. The history for the previous section would be as follows: L. 2017, ch. 95, § 16; Repealed, L. 2018, ch. 57, § 18; July 1.

### B7. K.S.A. 72-5145 (determination of supplemental state aid; distribution)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history ends L. 2018, ch. 57, § 5; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0045.html
- Accessed: 2026-12-19
- File: ksa-72-5145.txt

**Fact:** (a)-(b) — eligibility; three-year average assessed valuation per student; 81.2 percentile; aid computation

> 72-5145. Same; determination of supplemental state aid; distribution. (a) In each school year, each school district that has adopted a local option budget is eligible to receive supplemental state aid. Except as provided by K.S.A. 72-5146, and amendments thereto, supplemental state aid shall be determined by the state board as provided in subsection (b). (b) The state board shall: (1) Determine the average assessed valuation per student of each school district by adding the assessed valuation per student for each of the three immediately preceding school years and dividing the resulting sum by three; (2) rank the school districts from low to high on the basis of the amounts of assessed valuation per student determined under subsection (b)(1); (3) identify the amount of the assessed valuation per student located at the 81.2 percentile of the amounts ranked under subsection (b)(2); (4) divide the assessed valuation per student of the school district as determined under subsection (b)(1) by the amount identified under subsection (b)(3); and (5) (A) if the quotient obtained under subsection (b)(4) equals or exceeds one, the school district shall not receive supplemental state aid; or (B) if the quotient obtained under subsection (b)(4) is less than one, subtract the quotient obtained under subsection (b)(4) from one, and multiply the difference by the amount of the local option budget of the school district. The resulting product is the amount of supplemental state aid the school district is to receive for the school year.

**Fact:** (c)-(d) — payment and fund credit; state money

> (c) Payments of supplemental state aid shall be distributed to school districts on the dates prescribed by the state board. The state board shall certify to the director of accounts and reports the amount due each school district, and the director of accounts and reports shall draw a warrant on the state treasurer payable to the treasurer of the school district. Upon receipt of the warrant, the treasurer of the school district shall credit the amount thereof to the supplemental general fund of the school district to be used for the purposes of such fund. (d) For the purposes of determining the total amount of state moneys paid to school districts, all moneys appropriated as supplemental state aid shall be deemed to be state moneys for educational and support services for school districts.

**Fact:** history line and case annotation 1 — history; annotation citing Gannon (2017)

> History: L. 2017, ch. 95, § 17; L. 2018, ch. 57, § 5; July 1. Source or Prior Law: 72-6434. CASE ANNOTATIONS 1. Use of the prior school year's local option budget authority to calculate the current school year's supplemental state aid amount exacerbates wealth-based disparities among school districts in violation of the equity component of section 6 of article 6 of the constitution of the state of Kansas. Gannon v. State, 306 K. 1170, 1230-32, 402 P.3d 513 (2017).

### B8. K.S.A. 72-5146 (supplemental state aid for districts formed by consolidation or attachment)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history L. 2017, ch. 95, § 18; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0046.html
- Accessed: 2026-12-19
- File: ksa-72-5146.txt

**Fact:** (a)-(c) — ranking rule after consolidation or attachment (districts consolidated or disorganized on and after July 1, 2004)

> 72-5146. Same; determination of supplemental state aid for school districts formed by consolidation or attachment of territory. (a) (1) For the purposes of determining the amount of supplemental state aid, the state board shall determine the ranking of each of the former school districts of which the school district is composed as required by K.S.A. 72-5145(b)(2), and amendments thereto, for the school year prior to the effectuation of the consolidation or attachment. (2) For the school year in which the consolidation or attachment is effectuated and the next succeeding two school years, the ranking of the school district for the purposes of K.S.A. 72-5145(b)(2), and amendments thereto, shall be the ranking of the school district receiving the highest amount of supplemental state aid determined under subsection (a)(1). (b) The provisions of this section shall apply to school districts that have consolidated or disorganized on and after July 1, 2004. (c) As used in this section, "school district" means: (1) Any school district formed by consolidation in accordance with article 7 of chapter 72 of the Kansas Statutes Annotated, and amendments thereto; or (2) any school district formed by disorganization and attachment in accordance with article 6 of chapter 72 of the Kansas Statutes Annotated, and amendments thereto, if all the territory which comprised a disorganized school district is attached to a single school district.

### B9. K.S.A. 72-5147 (ad valorem tax levy for the local option budget; disposition of proceeds)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history L. 2017, ch. 95, § 19; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0047.html
- Accessed: 2026-12-19
- File: ksa-72-5147.txt

**Fact:** (a)-(c) — local levy authorized for the LOB; proceeds go to the supplemental general fund

> 72-5147. Same; ad valorem tax levy authorized for local option budget; disposition of proceeds. (a) In each school year, the board of each school district that has adopted a local option budget may levy an ad valorem tax on the taxable tangible property of the school district for the purposes of: (1) Financing that portion of the school district's local option budget that is not financed from any other source provided by law; (2) paying a portion of the principal and interest on bonds issued by cities under authority of K.S.A. 12-1774, and amendments thereto, for the financing of redevelopment projects upon property located within the school district; and (3) funding transfers to the capital improvement fund of the school district and the capital outlay fund of the school district if such transfers are specified in the resolution authorizing the adoption of a local option budget in excess of 25% of the total foundation aid determined for the current school year. (b) The proceeds from the tax levied by a school district under authority of this section, except the proceeds of such tax levied for the purpose of paying a portion of the principal and interest on bonds issued by cities under authority of K.S.A. 12-1774, and amendments thereto, for the financing of redevelopment projects upon property located within the school district, shall be deposited in the supplemental general fund of the school district. (c) No school district shall proceed under K.S.A. 79-1964, 79-1964a or 79-1964b, and amendments thereto.

### B10. K.S.A. 72-53,113 (capital outlay levy, use of proceeds; procedure; protest; petition and election; definitions)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history ends L. 2018, ch. 57, § 14; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_053_0113.html
- Accessed: 2026-12-19
- File: ksa-72-53-113.txt
- Note: Subsection (b)(3)-(5) (asbestos definitions) is not quoted.

**Fact:** (a) — board may levy up to the statutorily prescribed mill rate; resolution form; 10% protest petition within 40 calendar days; publication; procedure

> 72-53,113. Capital outlay levy, use of proceeds; procedure; protest; petition and election; definitions. (a) The board of education of any school district may make an annual tax levy at a mill rate not to exceed the statutorily prescribed mill rate upon the taxable tangible property in the school district for the purposes specified in this act and, with respect to any redevelopment district established prior to July 1, 2017, pursuant to K.S.A. 12-1771, and amendments thereto, for the purpose of paying a portion of the principal and interest on bonds issued by cities under the authority of K.S.A. 12-1774, and amendments thereto, for the financing of redevelopment projects upon property located within the school district. No levy shall be made under this act until a resolution is adopted by the board of education in the following form: Unified School District No. ______, ______________ County, Kansas. RESOLUTION Be It Resolved that: The above-named school board shall be authorized to make an annual tax levy in an amount not to exceed ______ mills upon the taxable tangible property in the school district for the purpose of acquisition, construction, reconstruction, repair, remodeling, additions to, furnishing, maintaining and equipping of school district property and equipment necessary for school district purposes, including: (1) Computer software; (2) performance uniforms; (3) housing and boarding pupils enrolled in an area vocational school operated under the board; (4) architectural expenses; (5) building sites; (6) undertaking and maintenance of asbestos control projects; (7) school buses; and (8) other fixed assets, and with respect to any redevelopment district established prior to July 1, 2017, pursuant to K.S.A. 12-1771, and amendments thereto, for the purpose of paying a portion of the principal and interest on bonds issued by cities under the authority of K.S.A. 12-1774, and amendments thereto, for the financing of redevelopment projects upon property located within the school district. The tax levy authorized by this resolution may be made, unless a petition in opposition to the same, signed by not less than 10% of the qualified electors of the school district, is filed with the county election officer of the home county of the school district within 40 calendar days after the last publication of this resolution. In the event a petition is filed, the county election officer shall submit the question of whether the tax levy shall be authorized to the electors in the school district at an election called for that purpose or at the next general election, as is specified by the board of education of the above school district. CERTIFICATE This is to certify that the above resolution was duly adopted by the board of education of Unified School District No. ______, ____________ County, Kansas, on the ____ day of _________, ____. _____________________________ Clerk of the board of education. All of the blanks in the above resolution shall be appropriately filled. The blank preceding the word "mills" shall be filled with a specific number. The resolution shall be published once a week for two consecutive weeks in a newspaper having general circulation in the school district. If no petition as specified above is filed in accordance with the provisions of the resolution, the board of education may make the tax levy specified in the resolution. If a petition is filed as provided in the resolution, the board of education may notify the county election officer of the date of an election to be held to submit the question of whether the tax levy shall be authorized. If the board of education fails to notify the county election officer within 60 calendar days after a petition is filed, the resolution shall be deemed abandoned and no like resolution shall be adopted by the board of education within the nine months following the first publication of the resolution.

**Fact:** (b)(1)-(2) — definitions: unconditionally authorized; statutorily prescribed mill rate (eight mills or higher grandfathered rate)

> (b) As used in this act: (1) "Unconditionally authorized to make a capital outlay tax levy" means that the school district has adopted a resolution under this section, has published the same, and either that the resolution was not protested or that it was protested and an election has been held by which the tax levy specified in the resolution was approved; (2) "statutorily prescribed mill rate" means: (A) Eight mills; (B) the mill levy rate in excess of eight mills if the resolution fixing such rate was approved at an election prior to the effective date of this act; or (C) the mill levy rate in excess of eight mills if no petition or no sufficient petition was filed in protest to a resolution fixing such rate in excess of eight mills and the protest period for filing such petition has expired;

**Fact:** history line — session law history

> History: L. 1969, ch. 353, § 1; L. 1974, ch. 320, § 1; L. 1975, ch. 386, § 1; L. 1979, ch. 52, § 184; L. 1981, ch. 286, § 2; L. 1988, ch. 285, § 1; L. 1991, ch. 229, § 6; L. 2005, ch. 152, § 25; L. 2013, ch. 99, § 5; L. 2015, ch. 4, § 79; L. 2017, ch. 95, § 89; L. 2018, ch. 57, § 14; July 1.

### B11. K.S.A. 72-53,126 (capital outlay state aid; distribution)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history L. 2017, ch. 95, § 50; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_053_0126.html
- Accessed: 2026-12-19
- File: ksa-72-53-126.txt

**Fact:** (a)-(b) — fund and eligibility

> 72-53,126. Capital outlay state aid; distribution. (a) There is hereby established in the state treasury the school district capital outlay state aid fund. Such fund shall consist of all moneys transferred thereto under the provisions of subsection (d). (b) Each school district that levies a tax pursuant to K.S.A. 72-53,113 et seq., and amendments thereto, shall receive payment from the school district capital outlay state aid fund in an amount determined by the state board of education as provided in this section.

**Fact:** (c) — computation: median assessed valuation per student; one percentage point per $1,000; 25% at the median; 100% cap; eight-mill cap on amount levied

> (c) The state board shall: (1) Determine the amount of the assessed valuation per student of each school district in the state for the preceding school year and round such amount to the nearest $1,000. The rounded amount is the assessed valuation per student of a school district for the purposes of this subsection; (2) determine the median assessed valuation per student of all school districts; (3) prepare a schedule of dollar amounts using the amount of the median assessed valuation per student of all school districts as the point of beginning. The schedule of dollar amounts shall range upward in equal $1,000 intervals from the point of beginning to and including an amount that is equal to the amount of the assessed valuation per student of the school district with the highest assessed valuation per student of all school districts and shall range downward in equal $1,000 intervals from the point of beginning to and including an amount that is equal to the amount of the assessed valuation per student of the school district with the lowest assessed valuation per student of all school districts; (4) determine a state aid percentage factor for each school district by assigning a state aid computation percentage to the amount of the median assessed valuation per student shown on the schedule, decreasing the state aid computation percentage assigned to the amount of the median assessed valuation per student by one percentage point for each $1,000 interval above the amount of the median assessed valuation per student, and increasing the state aid computation percentage assigned to the amount of the median assessed valuation per student by one percentage point for each $1,000 interval below the amount of the median assessed valuation per student. The state aid percentage factor of a school district is the percentage assigned to the schedule amount that is equal to the amount of the assessed valuation per student of the school district, except that the state aid percentage factor of a school district shall not exceed 100%. The state aid computation percentage is 25%; (5) determine the amount levied by each school district pursuant to K.S.A. 72-53,113 et seq., and amendments thereto; and (6) multiply the amount computed under subsection (c)(5), but not to exceed eight mills, by the applicable state aid percentage factor. The resulting product is the amount of payment the school district is to receive from the school district capital outlay state aid fund in the school year.

**Fact:** (d)-(e) — demand transfer from the state general fund; payment

> (d) The state board shall certify to the director of accounts and reports the amount of school district capital outlay state aid determined under the provisions of subsection (c), and an amount equal thereto shall be transferred by the director from the state general fund to the school district capital outlay state aid fund for distribution to school districts. All transfers made in accordance with the provisions of this subsection shall be considered to be demand transfers from the state general fund. (e) Payments from the school district capital outlay state aid fund shall be distributed to school districts at times determined by the state board of education. The state board of education shall certify to the director of accounts and reports the amount due each school district, and the director of accounts and reports shall draw a warrant on the state treasury payable to the treasurer of the school district. Upon receipt of the warrant, the treasurer of the school district shall credit the amount thereof to the capital outlay fund of the school district to be used for the purposes of such fund.

**Fact:** history line — session law history

> History: L. 2017, ch. 95, § 50; July 1.

### B12. K.S.A. 72-5462 (school district capital improvements; state aid entitlement)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history ends L. 2026, ch. 54, § 12; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_054_0062.html
- Accessed: 2026-12-19
- File: ksa-72-5462.txt
- Note: Quoted in full through subsection (e). The displayed version has no subsection (f); see HB 2618 (2026) below.

**Fact:** (a) — fund established

> 72-5462. School district capital improvements; state aid entitlement; determination; amount; payments; applicability. (a) There is hereby established in the state treasury the school district capital improvements fund. The fund shall consist of all amounts transferred thereto under the provisions of subsection (c).

**Fact:** (b) lead-in — entitlement for districts obligated to make payments from the capital improvements fund

> (b) In each school year, each school district that is obligated to make payments from its capital improvements fund shall be entitled to receive payment from the school district capital improvements fund in an amount determined by the state board of education as provided in this subsection.

**Fact:** (b)(1) — bonds approved at an election held before July 1, 2015: median-based schedule; 25% at the median

> (1) For general obligation bonds approved for issuance at an election held prior to July 1, 2015, the state board of education shall: (A) Determine the amount of the assessed valuation per pupil (AVPP) of each school district in the state for the preceding school year and round such amount to the nearest $1,000. The rounded amount is the AVPP of a school district for the purposes of this subsection (b)(1); (B) determine the median AVPP of all school districts; (C) prepare a schedule of dollar amounts using the amount of the median AVPP of all school districts as the point of beginning. The schedule of dollar amounts shall range upward in equal $1,000 intervals from the point of beginning to and including an amount that is equal to the amount of the AVPP of the school district with the highest AVPP of all school districts and shall range downward in equal $1,000 intervals from the point of beginning to and including an amount that is equal to the amount of the AVPP of the school district with the lowest AVPP of all school districts; (D) determine a state aid percentage factor for each school district by assigning a state aid computation percentage to the amount of the median AVPP shown on the schedule, decreasing the state aid computation percentage assigned to the amount of the median AVPP by one percentage point for each $1,000 interval above the amount of the median AVPP, and increasing the state aid computation percentage assigned to the amount of the median AVPP by one percentage point for each $1,000 interval below the amount of the median AVPP. Except as provided by K.S.A. 72-5463, and amendments thereto, the state aid percentage factor of a school district is the percentage assigned to the schedule amount that is equal to the amount of the AVPP of the school district. The state aid percentage factor of a school district shall not exceed 100%. The state aid computation percentage is 25%; (E) determine the amount of payments that a school district is obligated to make from its bond and interest fund attributable to general obligation bonds approved for issuance at an election held prior to July 1, 2015; and (F) multiply the amount determined under subsection (b)(1)(E) by the applicable state aid percentage factor.

**Fact:** (b)(2) — bonds approved on or after July 1, 2015 but before July 1, 2022: lowest-AVPP schedule; 75%

> (2) For general obligation bonds approved for issuance at an election held on or after July 1, 2015, but prior to July 1, 2022, the state board of education shall: (A) Determine the amount of the AVPP of each school district in the state for the preceding school year and round such amount to the nearest $1,000. The rounded amount is the AVPP of a school district for the purposes of this subsection (b)(2); (B) prepare a schedule of dollar amounts using the amount of the AVPP of the school district with the lowest AVPP of all school districts as the point of beginning. The schedule of dollar amounts shall range upward in equal $1,000 intervals from the point of beginning to and including an amount that is equal to the amount of the AVPP of the school district with the highest AVPP of all school districts; (C) determine a state aid percentage factor for each school district by assigning a state aid computation percentage to the amount of the lowest AVPP shown on the schedule and decreasing the state aid computation percentage assigned to the amount of the lowest AVPP by one percentage point for each $1,000 interval above the amount of the lowest AVPP. Except as provided by K.S.A. 72-5463, and amendments thereto, the state aid percentage factor of a school district is the percentage assigned to the schedule amount that is equal to the amount of the AVPP of the school district. The state aid computation percentage is 75%; (D) determine the amount of payments that a school district is obligated to make from its bond and interest fund attributable to general obligation bonds approved for issuance at an election held on or after July 1, 2015, but prior to July 1, 2022; and (E) multiply the amount determined under subsection (b)(2)(D) by the applicable state aid percentage factor.

**Fact:** (b)(3) — bonds approved on or after July 1, 2022: lowest-AVPP schedule; 51%

> (3) For general obligation bonds approved for issuance at an election held on or after July 1, 2022, the state board of education shall: (A) Except as provided in subsection (b)(9), determine the amount of the AVPP of each school district in the state for the preceding school year and round such amount to the nearest $1,000. The rounded amount is the AVPP of a school district for the purposes of this subsection (b)(3); (B) except as provided in subsection (b)(9), prepare a schedule of dollar amounts using the amount of the AVPP of the school district with the lowest AVPP of all school districts as the point of beginning. The schedule of dollar amounts shall range upward in equal $1,000 intervals from the point of beginning to and including an amount that is equal to the amount of the AVPP of the school district with the highest AVPP of all school districts; (C) determine a state aid percentage factor for each school district by assigning a state aid computation percentage to the amount of the lowest AVPP shown on the schedule and decreasing the state aid computation percentage assigned to the amount of the lowest AVPP by one percentage point for each $1,000 interval above the amount of the lowest AVPP. Except as provided by K.S.A. 72-5463, and amendments thereto, the state aid percentage factor of a school district is the percentage assigned to the schedule amount that is equal to the amount of the AVPP of the school district. The state aid computation percentage is 51%; (D) determine the amount of payments that a school district is obligated to make from its bond and interest fund attributable to general obligation bonds approved for issuance at an election held on or after July 1, 2022; and (E) multiply the amount determined under subsection (b)(3)(D) by the applicable state aid percentage factor.

**Fact:** (b)(4)-(6) — combination of tiers; cap on payments for bonds approved on or after July 1, 2016 at the six-year average; state board priorities; prior approval of aid before the bond election

> (4) For general obligation bonds approved for issuance at an election held on or before June 30, 2016, the sum of the amount determined under subsection (b)(1)(F) and the amount determined under subsection (b)(2)(E) is the amount of payment the school district is entitled to receive from the school district capital improvements fund in the school year.

**Fact:** (b)(7)-(9) — districts under 260 students; extracurricular facilities exclusion; Fort Leavenworth and virtual school exclusions for bonds approved on or after July 1, 2022

> (7) A school district that had an enrollment of less than 260 students in the school year immediately preceding the school year in which an election is held to approve the issuance of general obligation bonds shall not be entitled to receive payments from the school district capital improvements fund unless such school district applied for and received approval from the state board of education to issue such bonds prior to holding an election to approve such bond issuance. The provisions of this paragraph shall apply to general obligation bonds approved for issuance at an election held on or after July 1, 2017, that are issued for the purpose of financing the construction of new school facilities. (8) For general obligation bonds approved for issuance at an election held on or after July 1, 2017, in determining the amount under subsection (b)(2)(D) and (b)(3)(D), the state board shall exclude payments for any capital improvement project, or portion thereof, that proposes to construct, reconstruct or remodel a facility that would be used primarily for extracurricular activities, unless the construction, reconstruction or remodeling of such facility is necessary due to concerns relating to the safety of the current facility or disability access to such facility as demonstrated by a state fire marshal report, an inspection under the Americans with disabilities act, 42 U.S.C. § 12101 et seq., or other similar evaluation. (9) For general obligation bonds approved for issuance at an election held on or after July 1, 2022, the state board of education shall: (A) In preparing the schedule of dollar amounts pursuant to subsection (b)(3)(B), exclude unified school district No. 207, Fort Leavenworth, from such schedule and determine the point of beginning based on the amount of the AVPP of the school district with the lowest AVPP of the remaining school districts; and (B) in determining the amount of the AVPP of a school district, exclude the number of students enrolled in a virtual school, as defined in K.S.A. 72-3712, and amendments thereto, that is offered by such school district from the determination of the AVPP of such school district.

**Fact:** (c) — demand transfers from the state general fund; fiscal year 2023 transfers were revenue transfers

> (c) The state board of education shall certify to the director of accounts and reports the entitlements of school districts determined under the provisions of subsection (b), and an amount equal thereto shall be transferred by the director from the state general fund to the school district capital improvements fund for distribution to school districts. All transfers made in accordance with the provisions of this subsection shall be considered to be demand transfers from the state general fund, except that all such transfers during the fiscal year ending June 30, 2023, shall be considered to be revenue transfers from the state general fund.

**Fact:** (d)-(e) — payment to the bond and interest fund; applies to bonds approved by a majority of electors

> (d) Payments from the school district capital improvements fund shall be distributed to school districts at times determined by the state board of education to be necessary to assist school districts in making scheduled payments pursuant to contractual bond obligations. The state board of education shall certify to the director of accounts and reports the amount due each school district entitled to payment from the fund, and the director of accounts and reports shall draw a warrant on the state treasurer payable to the treasurer of the school district. Upon receipt of the warrant, the treasurer of the school district shall credit the amount thereof to the bond and interest fund of the school district to be used for the purposes of such fund. (e) The provisions of this section apply only to contractual obligations incurred by school districts pursuant to general obligation bonds issued upon approval of a majority of the qualified electors of the school district voting at an election upon the question of the issuance of such bonds.

**Fact:** history line — session law history

> History: L. 1992, ch. 284, § 1; L. 1993, ch. 55, § 1; L. 2002, ch. 204, § 160; L. 2003, ch. 138, § 124; L. 2004, ch. 123, § 170; L. 2005, ch. 174, § 179; L. 2006, ch. 197, § 29; L. 2007, ch. 195, § 41; L. 2010, ch. 165, § 145; L. 2011, ch. 118, § 180; L. 2012, ch. 175, § 157; L. 2013, ch. 136, § 269; L. 2015, ch. 4, § 72; L. 2015, ch. 92, § 9; L. 2016, ch. 83, § 3; L. 2017, ch. 95, § 102; L. 2019, ch. 19, § 17; L. 2021, ch. 98, § 175; L. 2022, ch. 94, § 26; L. 2023, ch. 98, § 19; L. 2026, ch. 54, § 12; July 1.

### B13. K.S.A. 72-5463 (state aid percentage factor for districts formed by consolidation or disorganization)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Version as displayed 2026-12-19; history L. 2006, ch. 165, § 6; July 1
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_054_0063.html
- Accessed: 2026-12-19
- File: ksa-72-5463.txt

**Fact:** (b)-(c) — highest former-district percentage factor for the year of consolidation and two more years

> (b) (1) For the purposes of determining the amount of the payment from the school district capital improvements fund under K.S.A. 72-5462, and amendments thereto, the state board shall determine the state aid percentage factor of each of the former school districts of which the district is composed for the school year prior to the effectuation of the consolidation or attachment. (2) For the school year in which the consolidation or attachment is effectuated and the next succeeding two school years, the state aid percentage factor of the district shall be the highest state aid percentage factor determined under paragraph (1). (c) The provisions of this section shall apply to districts which have consolidated or disorganized on and after July 1, 2004.

### B14. K.S.A. 72-5158(a)(1) and (c) (ancillary school facilities weighting: levy authority and proceeds) and 72-5159(a) and (d) (cost-of-living weighting: levy authority and proceeds)

- Type: statute
- Issuer: Kansas Legislature; Office of the Revisor of Statutes
- Date: Versions as displayed 2026-12-19; 72-5158 history L. 2017, ch. 95, § 30; 72-5159 history L. 2017, ch. 95, § 31; L. 2023, ch. 98, § 18
- URL: https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0058.html ; https://www.ksrevisor.gov/statutes/chapters/ch72/072_051_0059.html
- Accessed: 2026-12-19
- File: ksa-72-5158.txt, ksa-72-5159.txt
- Note: Local tax authority only. The weightings themselves are Part A.

**Fact:** ancillary section, (a)(1) — ancillary school facilities: levy authority, up to two years, amount authorized by the state board of tax appeals

> 72-5158. Same; ancillary school facilities weighting; ad valorem tax levy authorized; limitations; disposition of proceeds. (a) (1) The board of education of a school district to which the provisions of this section apply may levy an ad valorem tax on the taxable tangible property of the school district each year for a period of time not to exceed two years in an amount not to exceed the amount authorized by the state board of tax appeals under this subsection for the purpose of financing the costs incurred by the state that are directly attributable to assignment of ancillary school facilities weighting to the enrollment of the school district. The state board of tax appeals may authorize the school district to make a levy that will produce an amount that is not greater than the difference between the amount of costs directly attributable to commencing operation of one or more new school facilities and the amount that is financed from any other source provided by law for such purpose. If the school district is not eligible, or will be ineligible, for ancillary school facilities weighting in any one or more years during the two-year period for which the school district is authorized to levy a tax under this subsection, the state board of tax appeals may authorize the school district to make a levy, in such year or years of ineligibility, that will produce an amount that is not greater than the actual amount of costs attributable to commencing operation of the facility or facilities.

**Fact:** ancillary section, (c) — ancillary school facilities levy proceeds remitted to the state treasurer and credited to the state school district finance fund

> (c) The proceeds from any tax levied by a school district under authority of this section shall be remitted to the state treasurer in accordance with the provisions of K.S.A. 75-4215, and amendments thereto. Upon receipt of each such remittance, the state treasurer shall deposit the entire amount in the state treasury to the credit of the state school district finance fund.

**Fact:** cost-of-living section, (a) — cost-of-living: levy authority for costs attributable to the weighting

> 72-5159. Cost-of-living weighting; ad valorem tax levy authorized; limitations; protest petition; disposition of proceeds. (a) Subject to subsection (b), the board of education of a school district may levy a tax on the taxable tangible property within the school district for the purpose of financing the costs incurred by the state that are attributable directly to assignment of the cost-of-living weighting to the enrollment of the school district.

**Fact:** cost-of-living section, (d) — cost-of-living fund; levy proceeds remitted to the state treasurer and credited to the state school district finance fund

> (d) There is hereby established in every school district a cost-of-living fund, which shall consist of all moneys deposited therein or transferred thereto in accordance with law. All moneys derived from a tax imposed pursuant to this section shall be credited to the cost-of-living fund. The proceeds from the tax levied by a school district credited to the cost-of-living fund shall be remitted to the state treasurer in accordance with the provisions of K.S.A. 75-4215, and amendments thereto. Upon receipt of each such remittance, the state treasurer shall deposit the entire amount in the state treasury to the credit of the state school district finance fund.


### B15. Shanker Institute / University of Miami / Rutgers, Kansas School Finance Profile 2022-23 (publ. 2026)

- Type: secondary
- Issuer: Albert Shanker Institute, School Finance Indicators Database (secondary)
- Date: 2022-23 school year profile, published 2026
- URL: https://schoolfinancedata.org/sites/default/files/data/profiles26_ks.pdf
- Accessed: 2026-12-19
- File: shanker-profile-ks-2026.txt
- Note: The profile prints one revenue-share figure, the state share. It prints no local share and no federal share (searched the extracted text for "federal", "local share", "local revenue"; the only hits are unrelated). The state share is labeled FY 2023 and sourced to the Census Annual Survey of School System Finances.

**Fact:** page 1, Contextual Stats table — state share of revenue, KS and U.S.
Page: PDF p. 1

> 2022-23 SCHOOL YEAR KANSAS CONTEXTUAL STATS KS U.S. Summary: This 2022-23 profile of Kansas's public K-12 school finance system focuses on three core indicators: fiscal effort, statewide adequacy, and equal opportunity. On a weighted average of these three measures, with performance assessed relative to that of other states (see back), Kansas scores 67 out of 100, which ranks 11th out of the 47 states with possible ratings. Child (5-17yo) poverty rate (%) 12.0 15.3 Public school coverage (%) 84.1 85.1 Percent revenue from state sources 61.4 44.7

**Fact:** page 2, notes on data and measures — source and year of the state-share figure
Page: PDF p. 2

> 3) percent of total (FY 2023) revenue from state sources from the U.S. Census Bureau Annual Survey of School System Finances;

### B16. Kansas State Department of Education, Total Expenditures 2024-2025 (state totals history)

- Type: agency document
- Issuer: Kansas State Department of Education, School Finance
- Date: 2024-2025 report (figures through school year 2024-2025)
- URL: https://www.ksde.gov/Portals/0/School%20Finance/reports_and_publications/Expenditures/Total_Expenditures/Total%20Expenditures%202024-2025.pdf
- Accessed: 2026-12-19
- File: ksde-total-expenditures-2024-25.txt
- Note: Pupil FTE for 2024-2025 is printed as 458,941.1 on page 10 and 458,940.1 on page 11 of this report; see conflicts. Local revenue is a residual in this report, not a separately reported figure. Figures are actual expenditures by source as reported on district budgets. Federal aid for 2020-21 through 2023-24 includes ESSER funds per the report footnote.

**Fact:** page 8 — definition of local revenue as a residual
Page: PDF p. 8

> Total Expenditures – (State Aid + Federal Aid) = Local Revenue

**Fact:** page 10, State Totals History — table column headings
Page: PDF p. 10

> School Local Total Year Pupil FTE State Aid Federal Aid* Revenue Expenditures

**Fact:** page 10, State Totals History — 2024-2025 row: state aid, federal aid, local revenue, total expenditures
Page: PDF p. 10

> 2024-2025 458,941.1 $5,678,896,449 $717,763,408 $2,258,236,141 $8,654,474,884

**Fact:** page 10, State Totals History — 2023-2024 row
Page: PDF p. 10

> 2023-2024 461,901.6 $5,448,911,246 $993,359,978 $2,024,066,618 $8,463,917,269

**Fact:** page 11, Expenditures per Pupil by Type — 2024-2025 per-pupil by source (same report; pupil FTE printed as 458,940.1 here)
Page: PDF p. 11

> 2024-2025 458,940.1 $12,374 $1,564 $4,921 $18,858

**Fact:** page 10, State Totals History — ESSER footnote
Page: PDF p. 10

> *Districts received CARES Act – ESSER funds during 2020-2021, 2021-2022, 2022-2023 and 2023-2024 school years.

### B17. KLRD, Briefing Book 2027: Overview of Kansas School Finance System

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: 2026-12-18
- URL: https://klrd.gov/2026/12/18/briefing-book-2027-overview-of-kansas-school-finance-system/
- Accessed: 2026-12-19
- File: klrd-overview-kansas-school-finance-system-2026-12-18.txt
- Note: The overview does not mention the statewide 20-mill levy or the residential exemption (searched the text for "20", "mill levy" and "exemption"; "mill" appears only in the capital outlay and LOB passages). The KLRD August 2025 memo (klrd-school-finance-system-memo-2025-08.txt, https://klrd.gov/wp-content/uploads/2025/09/KLRD-Kansas-School-Finance-System-Memo-Aug2025.pdf) was also searched and does not state the 20-mill levy either.

**Fact:** Introduction — six areas of state funding

> The State’s current school finance system is governed by the Kansas School Equity and Enhancement Act (KSEEA) and several other statutes, all of which address six areas of focus: State Foundation Aid; Supplemental State Aid; Capital Outlay State Aid; Capital Improvement State Aid; Special Education State Aid; and Kansas Public Employees Retirement System (KPERS) employer contributions. Each area of state funding contains its own unique funding formula or formulas[1].

**Fact:** State Foundation Aid — state foundation aid equals total foundation aid minus local foundation aid; items listed in local foundation aid

> After a district’s Total Foundation Aid is determined, the amount of State Foundation Aid the district is entitled to is determined by subtracting the district’s Local Foundation Aid from its Total Foundation Aid. The formula is as follows: State Foundation Aid = Total Foundation Aid – Local Foundation Aid. Local Foundation Aid (formerly known as local effort) includes the following items: The unencumbered balance of a district’s general fund on July 1; Certain grants received by the district; Special Education State Aid; and Any tuition for non-resident pupils of the district.

**Fact:** Local Option Budgets — LOB required, 15.0 to 33.0 percent of total foundation aid; funded by local property taxes and supplemental state aid

> Kansas statute requires every school district to adopt a Local Option Budget (LOB) in addition to the annual State Foundation Aid a district receives from the State each school year. The adopted LOB must be at least 15.0 percent but no more than 33.0 percent of the school district’s Total Foundation Aid.[5] LOB revenues are generated from a combination of local property taxes and Supplemental State Aid.

**Fact:** Supplemental State Aid — purpose; how the local levy is the remainder

> Because property valuations vary widely between school districts in Kansas, Supplemental State Aid is provided by the State as a form of equalization aid. The lower a school district’s property valuation per student is, the more Supplemental State Aid it receives for its LOB. Once the Supplemental State Aid amount is determined, districts are then responsible for funding the remainder of the LOB with local property taxes. Equalization, therefore, effectively serves as property tax relief for school districts with smaller tax bases. For example, if a school district has a LOB of $2.5 million and receives $1.5 million in Supplemental State Aid, then the local school board must fund the remaining $1.0 million with property taxes. As such, the school board would determine the mill rate needed to raise $1.0 million, rather than the $2.5 million authorized, and that would be the property tax levy for the LOB for that school year.

**Fact:** Equalization Formula (LOB) — 81.2 percentile steps

> Equalization Formula. State equalization for the LOB is calculated using each school district’s assessed valuation per pupil (AVPP). Any district with an AVPP in the 81.2 percentile or above of the highest school district AVPP will receive no Supplemental State Aid. Supplemental State Aid is calculated as the percentage difference between a school district’s AVPP and the 81.2 percentile threshold. Before calculating equalization aid, all 286 districts must be ranked based on the average AVPP from the 3 immediately preceding years. After that, the formula is as follows: Step 1: School district’s average AVPP from 3 immediately preceding years / average AVPP of district at 81.2 percentile = A; If A is greater than 1.0, the school district receives no equalization aid; If A is less than 1.0, the school district receives equalization aid and the equalization rate must be determined; Step 2: 1 – A = equalization rate; and Step 3: School district’s LOB x equalization rate = Supplemental State Aid.

**Fact:** Capital Outlay State Aid — up to eight mills; permitted uses; formula

> Districts may levy a local property tax of up to eight mills for the purpose of funding capital outlay expenditures. These funds may be used for the “acquisition, construction, reconstruction, repair, remodeling, additions to, furnishing, maintaining, and equipping of school district property and equipment necessary for school district purposes.”[8] Specifically, this includes: Computer software; Performance uniforms; Housing and boarding pupils enrolled in an area vocational school operated under the board of education; Architectural expenses; Building sites; Undertaking and maintenance of asbestos control projects; School buses; and Other fixed assets. Additionally, some school districts are eligible to receive Capital Outlay State Aid in a manner similar to Supplemental State Aid. However, Capital Outlay State Aid does not replace local property taxes but instead supplements local property taxes. Equalization Formula To determine a district’s Capital Outlay State Aid entitlement, all districts are ranked from highest to lowest based on their AVPP, as rounded to the nearest $1,000. The median district is eligible to receive 25.0 percent state aid. For every $1,000 in AVPP below the median district, state aid increases by 1.0 percent. For every $1,000 in AVPP above the median district, state aid decreases by 1.0 percent. After determining a district’s state aid rate, the amount of state aid is determined by multiplying the property tax revenue raised by the district’s capital outlay mill levy by the state aid rate. The formula is as follows: Revenue from mill levy x State Aid rate = Capital Outlay State Aid.

**Fact:** Capital Improvement State Aid — bonding limit and State Board approval

> Districts can issue bonds to finance construction of school facilities[9]. A district may bond up to 14.0 percent of its assessed valuation with the approval of the majority of electors in the district. To exceed the 14.0 percent threshold, a school district must receive permission from the Kansas State Board of Education (State Board) before an election can be held.

**Fact:** Capital Improvement State Aid, equalization — four rate categories by election date

> Under current law, some school districts are eligible to receive Capital Improvement State Aid to help pay the costs associated with capital improvements bonds. This state aid is another form of equalization aid which provides property tax relief. Like the LOB, local property taxes are responsible for funding the portion of costs not covered by state aid State Aid rates for these bonds are broken down into four different rate categories, which are: Bonds approved by voters prior to July 1, 2015; Bonds approved by voters on or after July 1, 2015, but prior to July 1, 2017; Bonds approved by voters on or after July 1, 2017, but prior to July 1, 2022; and Bonds approved by voters on or after July 1, 2022. Each of these rates have different calculations for state aid, although all four rates are based on school districts’ assessed valuation per pupil (AVPP), which is calculated yearly. A district’s state aid may be calculated using multiple rates depending on when the bonds were approved by voters.

**Fact:** History — KSEEA replaced CLASS; expiration

> The 2017 Legislature passed the KSEEA to replace the Classroom Learning Assuring Student Success (CLASS) Act as part of the Legislature’s response to the Gannon v. State court cases, which started in 2010[2]. By statute, KSEEA will expire on July 1, 2027[3].

### B18. Division of the Budget, FY 2027 Comparison Report: The FY 2027 Governor's Budget Report with Legislative Authorizations (report dated July 30, 2026)

- Type: agency document
- Issuer: Kansas Division of the Budget
- Date: 2026-07-30
- URL: https://budget.kansas.gov/wp-content/uploads/FY2027_Comparison_Report-07.30.2026.pdf
- Accessed: 2026-12-19
- File: budget-fy2027-comparison-report-2026-07-30.txt
- Note: Schedule 4.1 pages: the PDF page printed with the heading FY 2026 FY 2026 carries the earlier-year rows and the page headed FY 2027 FY 2027 carries the later-year rows (page numbers shown under each Fact; verify against the PDF). These are legislatively approved (enacted) amounts, FY 2025 actual, FY 2026 and FY 2027. In Schedule 4.1 the Governor's Vetoes column shows "--" on these lines. PDF text extraction interleaves row labels and values on the consensus-table page; quote 4 gives the FY 2025 actual column with labels interleaved, in thousands of dollars. The state foundation aid row on p. 69 shows the total in the second value of each pair.

**Fact:** page 69 table heading — columns
Page: PDF p. 69

> Aid & Other Assistance of Elementary & Secondary Education in Kansas--State & Federal Sources (Dollars in Thousands) FY 2025 Actuals FY 2026 Legislative Approved FY 2027 Legislative Approved Program SGF All Funds SGF All Funds SGF All Funds

**Fact:** page 69, Bond & Interest Aid row — actual year and two approved years, thousands (capital improvement state aid appears under this name)
Page: PDF p. 69

> Bond & Interest Aid 188,115 188,115 195,000 195,000

**Fact:** page 69, Capital Outlay State Aid row — same columns
Page: PDF p. 69

> Capital Outlay State Aid 103,121 103,121 109,000 109,000 112,000 112,000

**Fact:** page 69, Supplemental General State Aid row — same columns
Page: PDF p. 69

> Supplemental General State Aid 582,962 582,962 595,000 595,000 613,000 613,000

**Fact:** page 69, State Foundation Aid row — same columns
Page: PDF p. 69

> State Foundation Aid 2,693,515 3,667,017 2,761,633 3,798,942 2,850,484 3,917,448

**Fact:** Schedule of aid to local governments, earlier-year page — capital improvement and capital outlay aid, dollars
Page: PDF p. 142

> Department of Education 21st Century Community Learning 6,666,079 -- -- -- 6,666,079 Bond & Interest Aid 195,000,000 -- -- -- 195,000,000 Capital Outlay State Aid 109,000,000 -- -- -- 109,000,000

**Fact:** Schedule of aid to local governments, earlier-year page — supplemental general state aid, dollars
Page: PDF p. 144

> State Foundation Aid 3,798,942,468 -- -- -- 3,798,942,468 Student Support--Academic Enrich. 10,696,766 -- -- -- 10,696,766 Supplemental General State Aid 595,000,000 -- -- -- 595,000,000

**Fact:** Schedule of aid to local governments, later-year page — capital improvement and capital outlay aid, dollars
Page: PDF p. 143

> Department of Education 21st Century Community Learning 5,761,006 -- -- -- 5,761,006 Bond & Interest Aid 195,000,000 -- -- -- 195,000,000 Capital Outlay State Aid 112,000,000 -- -- -- 112,000,000

**Fact:** Schedule of aid to local governments, later-year page — state foundation and supplemental general state aid, dollars
Page: PDF p. 145

> State Foundation Aid 3,917,447,814 -- -- -- 3,917,447,814 Student Support--Academic Enrich. 10,017,299 -- -- -- 10,017,299 Supplemental General State Aid 613,000,000 -- -- -- 613,000,000

**Fact:** page 68, Spring 2026 Education Consensus table (FY 2025 actual column, thousands) — statewide mill levy line within state foundation aid funding
Page: PDF p. 68

> Spring 2026 Education Consensus Major Categories of State Aid for K-12 Education in Kansas (Dollars in Thousands) FY 2025 Actual FY 2026 Prior Year Spring Cons. Difference FY 2027 Prior Year Spring Cons. Difference FY 2028 Prior Year Spring Cons. Difference Unweighted FTE Enrollment* 455,556 Weighted FTE Enrollment 671,428 Base Aid for Student Excellence 5,378 $ State Foundation Aid (SFA) State General Fund 2,693,515 $ SDFF--Statwide Mill Levy 830,409 SDFF--Local Weightings 66,228 SDFF--SGF Rev. Replace. 67,488 Mineral Production Fund 9,376 Total--SFA 3,667,017 $

### B19. 2026 House Bill 2513, as enrolled (appropriations for FY 2026 through FY 2030)

- Type: bill
- Issuer: Kansas Legislature (enrolled; veto overridden in part per the Legislature's bill page)
- Date: 2026 regular session
- URL: https://kslegislature.gov/li/b2025_26/measures/documents/hb2513_enrolled.pdf ; bill page https://www.kslegislature.gov/li/b2025_26/measures/hb2513/
- Accessed: 2026-12-19
- File: hb2513-2026-enrolled.txt, kslegis-hb2513-page.txt
- Note: Section 87 lapses amounts from earlier appropriations (2025 ch. 117, 2024 ch. 111). The bill does not print the net FY 2027 amounts for supplemental state aid; the net amount is in the Division of the Budget report above. I did not reconcile the figures. The enrolled text shows the capital improvement and capital outlay state aid funds as "No limit" funds. The date the Governor acted is not printed on the bill page text I saved; not recorded.

**Fact:** bill page, title — what the bill is

> Making and concerning supplemental appropriations for fiscal year 2026 and appropriations for fiscal years 2027, 2028, 2029 and 2030 for various state agencies

**Fact:** bill page, status — veto status

> verified Veto overridden by House

**Fact:** Sec. 87(d) — FY 2026 lapse from the supplemental state aid account
Page: PDF p. 145-146

> (d) On the effective date of this act, of the $601,800,000 appropriated for the above agency for the fiscal year ending June 30, 2026, by section 3(a) of chapter 111 of the 2024 Session Laws of HOUSE BILL No. 2513—page 146 Kansas from the state general fund in the supplemental state aid account (652-00-1000-0840), the sum of $38,038,104 is hereby lapsed.

**Fact:** Sec. 87(g)-(h) — lapses from the later-year appropriations in the the state foundation aid and supplemental state aid accounts
Page: PDF p. 153

> (g) On the effective date of this act, of the $2,921,724,116 appropriated for the above agency for the fiscal year ending June 30, 2027, by section 97(a) of chapter 117 of the 2025 Session Laws of Kansas from the state general fund in the state foundation aid account (652-00-1000-0820), the sum of $71,240,302 is hereby lapsed. (h) On the effective date of this act, of the $637,000,000 appropriated for the above agency for the fiscal year ending June 30, 2027, by section 97(a) of chapter 117 of the 2025 Session Laws of Kansas from the state general fund in the supplemental state aid account (652-00-1000-0840), the sum of $24,000,000 is hereby lapsed.

**Fact:** Sec. 87(b) — special revenue funds with no expenditure limit (capital improvement, capital outlay state aid)
Page: PDF p. 150

> School district capital improvement fund....................................No limit School district capital outlay state aid fund.................................No limit

### B20. KLRD and Division of the Budget, Spring 2026 Education Consensus Estimates for FY 2026, FY 2027, and FY 2028 (May 21, 2026)

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department and Division of the Budget
- Date: 2026-05-21
- URL: https://klrd.gov/2026/05/28/spring-2026-education-consensus-estimates/ ; https://klrd.gov/wp-content/uploads/2026/05/2026SpringEdConsensusEst_5-21-26_updated.pdf
- Accessed: 2026-12-19
- File: klrd-spring-2026-education-consensus-estimate.txt
- Note: These are estimates, not enacted amounts. The narrative total for FY 2027 capital outlay state aid is $105.5 million; the chart in the same memo shows $105,000 (thousands). See conflicts.

**Fact:** page 1 — estimate starts from the budget approved in 2026 HB 2513
Page: PDF p. 1

> The starting point for the Spring 2026 estimate was the budget approved by the 2026 Legislature, as represented in 2026 HB 2513. The estimate for FY 2026 is a decrease of $41.3 million, including a decrease of $40.9 million State General Fund (SGF), as compared with the FY 2026 approved amount. The estimate for FY 2027 is a decrease of $47.0 million, including a decrease of $51.0 million SGF, as compared with the FY 2027 approved amount. The combined estimate for FY 2026 and FY 2027 is a decrease of $88.3 million, including a decrease of $91.9 million SGF, from the amount approved by the 2026 Legislature.

**Fact:** page 2, earlier year — estimated capital outlay, capital improvement and supplemental state aid
Page: PDF p. 2

> Outside of State Foundation Aid (discussed below), there is a decrease of $15.9 million for Capital Outlay State Aid, for a total of $93.1 million SGF, and a decrease of $15.0 million for Capital Improvement State Aid, for a total of $180.0 million SGF. Both Supplemental State Aid ($595.0 million SGF) and Special Education State Aid ($611.2 million SGF) remain at the amounts approved by the 2026 Legislature.

**Fact:** page 2, FY 2026 state foundation aid — statewide 20-mill levy estimate
Page: PDF p. 2

> The statewide 20-mill levy estimate also dropped by $400,000, which is primarily attributable to final property valuations being slightly lower than preliminary valuations in FY 2026.

**Fact:** page 3, later year — estimated capital outlay, capital improvement and supplemental state aid
Page: PDF p. 3

> Outside of State Foundation Aid (discussed below), there is a decrease of $7.0 million for Capital Outlay State Aid, for a total of $105.5 million SGF, and a decrease of $20.0 million for Capital Improvement State Aid, for a total of $175.0 million SGF. Both Supplemental State Aid ($613.0 million SGF) and Special Education State Aid ($617.0 million SGF) remain at the amounts approved by the 2026 Legislature.

**Fact:** page 3, later-year state foundation aid — statewide 20-mills levy revenue estimate and state general fund
Page: PDF p. 3

> The SGF decrease is also partially due to increased revenue estimates for the statewide 20-mills levy, which reduces the amount of SGF needed for State Foundation Aid.

### B21. KSDE, 2026-2027 State Aid Rates (generated 6/29/2026)

- Type: agency document
- Issuer: Kansas State Department of Education, School Finance
- Date: 2026-06-29
- URL: https://www.ksde.gov/docs/default-source/sf/state-aid-rates-2026-2027.pdf?sfvrsn=dcae0889_2
- Accessed: 2026-12-19
- File: ksde-state-aid-rates-2026-2027.txt
- Note: The extraction splits the column headings across lines. The State Averages row has five values; the heading lines list "LOB Aid Rate", "B&I Prior 7/1/2015", "B&I After 7/1/2015", "B&I After 7/1/2022" and "Capital Outlay". The column order was confirmed against the rendered page by the main session.

**Fact:** page 1, column headings — as extracted
Page: PDF p. 1

> Generated 6/29/2026 LOB Aid Rate USD# USD Name County Name B&I Prior B&I After 7/1/2015 7/1/2015 B&I After 7/1/2022 Capital Outlay

**Fact:** page 1, State Averages row — five state-average rates
Page: PDF p. 1

> D0999 State Averages 0.3253 0.2909 0.0292 0.0425 0.2954


### B22. Kansas Constitution, Article 6, sections 1 and 6

- Type: constitution
- Issuer: State of Kansas; Office of the Revisor of Statutes (official compilation)
- Date: Adopted 1859; Article 6 sections 1 and 6 revised by amendment ratified November 8, 1966
- URL: https://www.ksrevisor.gov/kanconst/093_006_0001.html ; https://www.ksrevisor.gov/kanconst/093_006_0006.html
- Accessed: 2026-12-19
- File: ks-constitution-art6-sec1.txt, ks-constitution-art6-sec6.txt
- Note: The history lines give the 1966 adoption: L. 1966, ch. 10 (Special Session); November 8, 1966.

**Fact:** section 1 text — legislature to establish and maintain public schools

> § 1. Schools and related institutions and activities. The legislature shall provide for intellectual, educational, vocational and scientific improvement by establishing and maintaining public schools, educational institutions and related activities which may be organized and changed in such manner as may be provided by law.

**Fact:** section 1 history — 1966 revision

> History: Adopted by convention, July 29, 1859; ratified by electors, October 4, 1859; L. 1861, p. 58; original subject matter stricken and new subject substituted, L. 1966, ch. 10 (Special Session); November 8, 1966.

> Revisor's Note: Prior to 1966 revision, this section related to state and county superintendent of public instruction. For ----CASE ANNOTATIONS to original section, see Volume 6 of the Kansas Statutes Annotated, p. 936; dated 1964.

**Fact:** section 6(b) text — suitable provision for finance of the educational interests of the state

> § 6. Finance. (a) The legislature may levy a permanent tax for the use and benefit of state institutions of higher education and apportion among and appropriate the same to the several institutions, which levy, apportionment and appropriation shall continue until changed by statute. Further appropriation and other provision for finance of institutions of higher education may be made by the legislature. (b) The legislature shall make suitable provision for finance of the educational interests of the state. No tuition shall be charged for attendance at any public school to pupils required by law to attend such school, except such fees or supplemental charges as may be authorized by law. The legislature may authorize the state board of regents to establish tuition, fees and charges at institutions under its supervision. (c) No religious sect or sects shall control any part of the public educational funds.

**Fact:** section 6 history — 1966 revision

> History: Adopted by convention, July 29, 1859; ratified by electors, October 4, 1859; L. 1861, p. 59; original subject matter stricken and new subject substituted, L. 1966, ch. 10 (Special Session); November 8, 1966.

> Revisor's Note: Prior to 1966 revision, this section related to moneys from various sources to be applied to support of common schools.

### B23. U.S.D. No. 229 v. State, 256 Kan. 232, 885 P.2d 1170 (1994) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuer: Kansas Supreme Court
- Date: 1994-12-02
- URL: https://static.case.law/kan/256/cases/0232-01.json
- Accessed: 2026-12-19
- File: usd-229-v-state-256-kan-232-1994.txt
- Note: Quoted only for what it says about legislation before and in 1992. Holdings are Part C.

**Fact:** 1965 Act — State School Foundation Fund Act at the time of ratification of Article 6
Page: Kan. p. 241-242

> At the time of the ratification of Article 6, school finance was controlled by the State School Foundation Fund Act. L. 1965, ch. 402. This Act was the most comprehensive school finance legislation to that point in Kansas history. Fundamental to the legislation was an indexing of a geographic area’s ability to fund public education. Money was then distributed commensurate with the “index” and other factors. Each county assessed a levy to finance the state aid. School districts were also empowered to levy ad valorem taxes to fund operating expenses, but were restricted from increasing the budget to no more than 104 percent of the operating expenses per pupil in the preceding school year. L. 1965, ch. 402, § 15. If a district found this inadequate, a school budget review board could authorize additional expenditures in certain specified situations, such as where there had been “unusual occurrences.” The review board consisted of the state superintendent, the state controller, and the state budget director. Hence, districts did not have the ability to raise budgets beyond the statutory limits without state authorization, even if the voters of the district wished to do so. L. 1965, ch. 402, §§ 15, 16.

**Fact:** 1973 Act — School District Equalization Act in 1973
Page: Kan. p. 242

> Responding to this decision, the legislature enacted the School District Equalization Act (SDEA) in 1973. L. 1973, ch. 292. Seeking resource equalization, SDEA distributed state aid based upon district wealth. The higher the assessed valuation and taxable income of the district, which were the measures of the district’s wealth, the lower the state aid. The lower the wealth, the higher the aid. A district below the spending median was given authority to increase the district budget, upon voter approval, to the level of the median budget per pupil within the district’s enrollment category or a maximum of 15 percent. L. 1973, ch. 292, § 26.

**Fact:** 1992 Act — repeal of the SDEA; enactment of the School District Finance and Quality Performance Act
Page: Kan. p. 243, 234

> In 1992, the legislature repealed the SDEA and enacted the School District Finance and Quality Performance Act. L. 1992, ch. 280.

> The 1992 legislature enacted Senate Substitute for H.B. 2892 (L. 1992, ch. 280).

**Fact:** 1992 Act summary: statewide levy — statewide ad valorem levy rates and recapture
Page: Kan. p. 243-244

> Under the Act, the school board of each school district in the state of Kansas must levy an ad valorem tax upon the taxable tangible property of the district at the rate of 32 mills for the 1992-93 school year, 33 mills for the 1993-94 school year, and 35 mills for the 1994-95 school year and succeeding years. K.S.A. 72-6431(a), (b). (The provision for 1994-95 and later years was held invalid by the district court herein and then legislatively corrected. L. 1994, ch. 7.) Except for portions of the tax which pay for principal and interest on redevelopment project bonds issued pursuant to K.S.A. 12-1774, the proceeds from the tax are deposited in the general fund of the district. K.S.A. 72-6431(c). On June 1 of each year, the district remits to the Kansas State Treasurer those revenues from the district’s “local effort” which exceed the district’s “state financial aid.” K.S.A. 72-6431(d). The funds which are remitted are often referred to as “recapture” funds.

**Fact:** Act summary: base state aid — BSAPP set at $3,600
Context: 1992 Act summary: base state aid — BSAPP set at $3,600
Page: Kan. p. 244

> The district’s “state financial aid” is determined by a formula of the legislatively-designated BSAPP multiplied by the district’s adjusted or weighted enrollment. K.S.A. 72-6410(b)(l). The BSAPP was set at $3,600. K.S.A. 72-6410(d).

**Fact:** Act summary: LOB — LOB cap at 25 percent of state financial aid
Context: 1992 Act summary: LOB — LOB cap at 25 percent of state financial aid
Page: Kan. p. 246

> School districts may adopt a local option budget in an amount which in no situation can exceed 25 percent of a district’s state financial aid.

**Fact:** Act summary: supplemental general state aid — 75th percentile equalization
Context: 1992 Act summary: supplemental general state aid — 75th percentile equalization
Page: Kan. p. 247-248

> In addition, a district may receive supplemental general state aid if the district’s “assessed valuation per pupil” is at or below the 75th percentile of the assessed valuation per pupil statewide for the prior year. The supplemental general state aid is based upon an equalization methodology known as a “guaranteed tax base”. A district under the 75th percentile of the assessed valuation per pupil statewide for the prior year receives supplemental general state aid in the pro portion of the district’s assessed valuation per pupil for the prior year to the 75th percentile of assessed valuation per pupil statewide for the prior year. K.S.A. 72-6434.

### B24. Montoy v. State, 282 Kan. 9, 138 P.3d 755 (2006) (Montoy IV) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuer: Kansas Supreme Court
- Date: 2006-07-28
- URL: https://static.case.law/kan/282/cases/0009-01.json
- Accessed: 2026-12-19
- File: montoy-iv-282-kan-9-2006-07-28.txt
- Note: Quoted only for 2005 and 2006 legislation. Holdings are Part C. The opinion text has OCR errors ("tire", "ehminated"); quotes are verbatim.

**Fact:** 2005 H.B. 2247 and S.B. 43 — enactment date, chapters, funding increase
Page: Kan. p. 10-11

> The legislature responded by enacting changes to the school finance formula on March 30, 2005. (2005 H.B. 2247 [L. 2005, ch. 152], modified by 2005 S.B. 43 [L. 2005, ch. 194] [collectively referred to as H.B. 2247].) See Montoy v. State, 279 Kan. 817, 819, 112 P.3d 923 (2005) (Montoy Ill). H.B. 2247 provided a funding increase of approximately $142 million for the 2005-06 school year.

**Fact:** H.B. 2247 — formula and local revenue changes
Context: 2005 H.B. 2247 — formula and local revenue changes
Page: Kan. p. 11

> The changes made by H.B. 2247 included modifications to the weighting components of the finance formula and changes to the authority of certain districts to raise revenue through local ad valorem property taxes. H.B. 2247 modified the funding formula by increasing the Base State Aid Per Pupil (BSAPP), bilingual, and at-risk weightings; phasing in increases in special education funding; eliminating the correlation weighting (while retaining the low enrollment weighting); and providing for annual adjustments to general state aid funding levels in accordance with the Consumer Price Index-Urban (CPI-U). With respect to local revenue generating provisions, H.B. 2247 provided for incremental increases in the 25 percent cap on local option budgets (LOB) over the following 3 years to 30 percent in the 2007-08 school year; authorized districts with high housing costs to levy a “cost-of-living” ad valorem tax to pay enhanced teacher salaries; and authorized districts with extraordinary declining enrollment to apply to the Board of Tax Appeals (BOTA) for permission to levy an additional ad valorem tax.

**Fact:** 2005 S.B. 3 (special session) — enactment; BSAPP; 81.2 percentile
Page: Kan. p. 14-15

> Thereafter, on July 6, 2005, the legislature enacted S.B. 3 (L. 2005 Special Session, ch. 2), which provided a funding increase of $147 million over the $142 million provided by H.B. 2247. With respect to the various components of the formula, S.B. 3 increased the BSAPP by another $35 to $4,257; increased the at-risk weighting from .145 to .193; increased funding for special education by raising the excess cost reimbursement from 88 percent in 2006-07 to 92 percent; lowered the enrollment cut-off for the low enrollment weighting from 1,725 students to 1,662; restored the correlation weighting with a threshold of 1,622 students; eliminated the cap on LOB equalizing supplemental state aid and increased access to LOB equalization for districts with lower prop erty valuations by raising the AVPP entitlement from the 75th percentile to the 81.2 percentile; replaced the extraordinary declining enrollment (EDE)-BOTA provision with a similar declining enrollment provision that applies more broadly to any district with a decline in enrollment from the previous year; and provided for matching state aid for districts with lower property valuations.

**Fact:** 2006 S.B. 549 — enactment and signing
Page: Kan. p. 16

> Thereafter, the legislature enacted changes to the school finance formula in S. B. 549 (L. 2006, ch. 197), which was signed by the governor on May 19, 2006.

**Fact:** 2006 S.B. 549, LOB — LOB cap raised to 30 and 31 percent
Page: Kan. p. 17

> Second, tire 25 percent LOB cap on supplemental general state aid was ehminated. See S.B. 3, sec. 12(b). In S.B. 549, the LOB authority was increased to 30 percent for the 2006-07 school year and 31 percent for 2007-08 and thereafter. An election would be required to adopt an LOB in excess of 31 percent.

**Fact:** 2006 S.B. 549, BSAPP — scheduled base amounts
Page: Kan. p. 17

> In addition, S.B. 549 increases the BSAPP from $4,257 to $4,316 in 2006-07; to $4,374 in 2007-08; and to $4,433 in 2008-09.

### B25. Gannon v. State, 305 Kan. 850 (2017) (Gannon IV), official copy of the Kansas courts

- Type: court opinion
- Issuer: Kansas Supreme Court (copy downloaded by owner from the court website)
- Date: 2017-03-02
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-iv-2017-03-02.txt
- Note: Quoted for its history of the formula and the funding cuts. Holdings are Part C. The opinion gives the scheduled fiscal year 2009 BSAPP as $4,433 on PDF p. 36 and as $4,443 on PDF p. 37; Montoy IV prints $4,433 for 2008-09. See conflicts.

**Fact:** Issue discussion, "U.S.D. No. 229" — 1992 formula; 20-mill statewide levy; general state aid; remittance of excess
Page: PDF p. 34

> Since 1992, the SDFQPA had established the formula and mechanism through which most funds for K-12 public education were obtained by Kansas school districts. See U.S.D. No. 229 v. State, 256 Kan. 232, 885 P.2d 170 (1994). The formula provided a fixed amount of funding for each student through "base state aid per pupil," also known as BSAPP. A district's full-time equivalent enrollment was adjusted by adding various weightings based on the recognition that the needs of some students require more resources for their education than others. These included such things as low enrollment, special education, vocational, bilingual education, and at-risk student weighting factors. Once a school district's enrollment was adjusted per the weightings, that figure was multiplied by the BSAPP. The resulting product was the amount of state financial aid to which the school district was entitled. Funding for the BSAPP was derived from two sources: local effort and state financial aid. The majority of school districts' local effort consisted of property tax funds, as each district was statutorily required to impose a mill levy—currently 20 mills per K.S.A. 2016 Supp. 72-6470—upon taxable tangible property in its territory. Because property values vary widely throughout the state, the amount of money each district could raise by the required mill levy also varied widely. So the State provided additional funds to less wealthy districts through "general state aid." If a district's local effort funds equaled its state financial aid entitlements, it received no additional money from the State, i.e., general state aid. And if a district's local effort funds exceeded its state financial aid entitlement, the excess was remitted to the State. For those districts qualifying for general state aid, their amount was what remained after subtracting their local effort funds from their state financial aid entitlement.

**Fact:** Issue discussion — LOB levy and supplemental general state aid; capital outlay levy and aid
Page: PDF p. 35

> First, a local school board could impose an additional mill levy on property in its district to fund a local option budget (LOB) to augment the funds that were distributed through the BSAPP. After application of a statutory formula, in order to account for differences in property wealth among the districts, the less wealthy ones could also qualify for, and receive from the State, "supplemental general state aid." Second, a local board could also impose an additional mill levy on property in its district to fund capital outlay expenses such as purchasing certain equipment. After application of a statutory formula, the less wealthy districts could also qualify for, and receive from the State, "school district capital outlay state aid."

**Fact:** Issue discussion, "Montoy" — BSAPP at $3,600 in 1992 and $3,890 in 2002
Page: PDF p. 35

> This litigation acknowledged that the BSAPP when the SDFQPA was first implemented in 1992 was $3,600. Montoy III, 279 Kan. at 830. The State gradually increased BSAPP through small yearly increments until it reached $3,890 in 2002.

**Fact:** Issue discussion — 2006 increase to the BSAPP
Page: PDF p. 36

> In response to our Montoy III decision as well as the results of the LPA study, in 2006 the State increased education funding by $466.2 million stretching over the upcoming 3 years which, when combined with the previous increases, totaled $755.6 million. Gannon I, 298 Kan. at 1114. This funding increase included raising the BSAPP for fiscal year 2007 from $4,257 to $4,316; to $4,374 for fiscal year 2008; and up to $4,433 for fiscal year 2009.

**Fact:** Issue discussion — BSAPP reductions in fiscal years 2009 to 2012
Page: PDF p. 37

> Several years after Montoy was dismissed, the State began making significant cuts to Kansas' education funding, initially in response to the national economic downturn. In Fiscal Year 2009 the BSAPP appropriation was reduced from the 2006 legislature's statutorily specified amount of $4,443 to $4,400. And although the 2009 legislature had initially established BSAPP at $4,492 for fiscal year 2010 and beyond, the actual appropriation for fiscal year 2010 was reduced to $4,012. After Gannon was filed in November 2010, legislative reductions in BSAPP- calculated spending continued. By fiscal year 2012—July 1, 2011 to June 30, 2012—the legislature had reduced BSAPP to $3,780. In total, the reduction to education funding through these BSAPP reductions constituted a loss of more than $511 million to local districts. Gannon I, 298 Kan. at 1114-15.

**Fact:** Introduction — CLASS Act repealed and replaced the SDFQPA
Page: PDF p. 6

> Soon thereafter the 2015 legislature enacted the Classroom Learning Assuring Student Success Act (CLASS) which repealed and replaced the SDFQPA. L. 2015, ch. 4, secs. 4-22; K.S.A. 2015 Supp. 72-6463 et seq. CLASS operates as a "block grant" to school districts, essentially freezing K-12 funding levels for fiscal years 2016 and 2017 at the fiscal year 2015 level until the Act expires on June 30, 2017, by which time a replacement financing formula was to have been studied, designed, and put in place by the legislature.

### B26. Gannon v. State, 303 Kan. 682, 368 P.3d 1024 (2016) (Gannon II) (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuer: Kansas Supreme Court
- Date: 2016-02-11
- URL: https://static.case.law/kan/303/cases/0682-01.json
- Accessed: 2026-12-19
- File: gannon-ii-303-kan-682-2016.txt
- Note: Quoted only for the 2014 legislation. The Legislature's bill page prints "Approved by Governor on Monday, 21 April 2014" (kslegis-page-hb2506-2014.txt); the opinion says the bill "became law on May 1, 2014". See conflicts.

**Fact:** Senate Substitute for House Bill No. 2506 — 2014 response to Gannon I; chapter citation
Page: Kan. p. 689

> In response to the Gannon I equity directive of March 7, 2014, the 2014 legislature quickly enacted Senate Substitute for House Bill No. 2506 (H.B. 2506). Among other things, H.B. 2506 purported to fund both capital outlay state aid and supplemental general state aid at the full statutory level for fiscal year 2015—which would begin a few months later on July 1, 2014. L. 2014, ch. 93, secs. 7, 47.

**Fact:** H.B. 2506 funding — capital outlay state aid and supplemental general state aid provisions
Page: Kan. p. 690

> For capital outlay state aid, the legislature made a “no limit” appropriation for fiscal year 2015 and struck language in K.S.A. 2013 Supp. 72-8814(c) banning transfers from the state general fund to the school district capital outlay state aid fund. L. 2014, ch. 93, secs. 7(j), 47(c). The transfer authorized for that year was set at $25,200,786, but it was not scheduled to occur until February 2015. Conf. Comm. Rpt. Br. Sen. Sub. H.B. 2506, April 6,2014, p. 3. For supplemental general state aid, the 2014 legislature appropriated an additional $109,265,000 for fiscal year 2015 to supplement the $339,212,000 that already had been appropriated for that purpose. L. 2014, ch. 93, sec. 7(a); L. 2013, ch. 136, sec. 144(a).

**Fact:** H.B. 2506 effective date — date the opinion gives
Page: Kan. p. 691

> After H.B. 2506 became law on May 1, 2014, several events caused it to fall short of the amount required to fully fund both formulas for fiscal year 2015.

### B27. Legislature bill pages and Secretary of State chapter lists: approval dates and session law chapters, 2014 to 2022

- Type: agency document
- Issuer: Kansas Legislature (bill history pages); Kansas Secretary of State (Index of Bills and Session Law Chapters)
- Date: Pages and lists as displayed 2026-12-19
- URL: https://www.kslegislature.gov/li/b2013_14/measures/hb2506/ ; https://www.kslegislature.gov/li/b2015_16/measures/sb7/ ; https://www.kslegislature.gov/li/b2015_16/measures/hb2655/ ; https://www.kslegislature.gov/li_2016s/b2015_16/measures/hb2001/ ; https://www.kslegislature.gov/li/b2017_18/measures/sb19/ ; https://www.kslegislature.gov/li/b2017_18/measures/sb423/ ; https://www.kslegislature.gov/li/b2017_18/measures/sb61/ ; https://www.kslegislature.gov/li/b2019_20/measures/sb16/ ; https://kslegislature.gov/li/b2021_22/measures/hb2567 ; chapter lists at https://www.sos.ks.gov/publications/sessionlaws/2015/2015_Bill_Chapter_List.xlsx (and 2016/2016BillChapterList.xlsx, 2016/2016_Special_Session_Bill_Chapter_List.xlsx, 2017/2017BillChapterList.xlsx, 2018/2018BillChapterList.xlsx, 2019/2019BillChapterList.xlsx)
- Accessed: 2026-12-19
- File: kslegis-page-hb2506-2014.txt, kslegis-page-sb7-2015.txt, kslegis-page-hb2655-2016.txt, kslegis-page-hb2001-2016s.txt, kslegis-page-sb19-2017.txt, kslegis-page-sb423-2018.txt, kslegis-page-sb61-2018.txt, kslegis-page-sb16-2019.txt, kslegis-page-hb2567-2022.txt, sos-sessionlaws-chapter-list-2015-2015_Bill_Chapter_List.txt, sos-sessionlaws-chapter-list-2016-2016BillChapterList.txt, sos-sessionlaws-chapter-list-2016-2016_Special_Session_Bill_Chapter_List.txt, sos-sessionlaws-chapter-list-2017-2017BillChapterList.txt, sos-sessionlaws-chapter-list-2018-2018BillChapterList.txt, sos-sessionlaws-chapter-list-2019-2019BillChapterList.txt
- Note: Where a chapter list prints the signing date as a spreadsheet number (for example 42088) I copy it as printed and do not convert it; the Legislature bill page gives the approval date in words. The 2014 chapter number for HB 2506 (ch. 93) comes from Gannon II, not a chapter list. No chapter list was opened for 2022; the chapter for HB 2567 is not confirmed (see not found).

**Fact:** HB (2014), Bill History — approval date
Context: HB 2506 (2014), Bill History — approval date

> Approved by Governor on Monday, 21 April 2014

**Fact:** 2015 House Substitute for SB 7, Bill History — approval date

> Approved by Governor on Wednesday, March 25, 2015

**Fact:** chapter list row — chapter number for House Substitute for SB 7
Context: 2015 chapter list row — chapter number for House Substitute for SB 7

> House Substitute for Senate Bill No. | 7 | 4 | 42088 | Kansas Register | 42096

**Fact:** 2016 Senate Substitute for HB Bill History — approval date
Context: 2016 Senate Substitute for HB 2655, Bill History — approval date

> Approved by Governor on Wednesday, April 06, 2016

**Fact:** 2016 chapter list row — chapter number for Senate Substitute for HB 2655

> Senate Substitute for HOUSE BILL | 2655 | 45 | 4/6/2016 | Statute Book |

**Fact:** 2016 Special Session Substitute for HB Bill History — approval date
Context: 2016 Special Session Substitute for HB 2001, Bill History — approval date

> Approved by Governor on Monday, June 27 , 2016

**Fact:** Special Session chapter list row — chapter number
Context: 2016 Special Session chapter list row — chapter number

> Substitute for HOUSE BILL | 2001 | 1 | 42548 | Statute Book |

**Fact:** 2017 SB 19, Bill History — approval date

> Approved by Governor on Thursday, June 15, 2017

**Fact:** chapter list row — chapter number for SB 19
Context: 2017 chapter list row — chapter number for SB 19

> SENATE BILL | 19 | 95 | 42901 | Statute Book |

**Fact:** 2018 Substitute for SB Bill History — approval date
Context: 2018 Substitute for SB 423, Bill History — approval date

> Approved by Governor on Tuesday, April 17, 2018

**Fact:** chapter list row — chapter number for Substitute for SB 423
Context: 2018 chapter list row — chapter number for Substitute for SB 423

> Substitute for SENATE BILL | 423 | 57 | 43207 | Kansas Register | 43216

**Fact:** 2018 House Substitute for SB 61, Bill History — approval date

> Approved by Governor on Monday, May 7, 2018

**Fact:** chapter list row — chapter number for House Substitute for SB 61
Context: 2018 chapter list row — chapter number for House Substitute for SB 61

> House Substitute for SENATE BILL | 61 | 70 | 43227 | Statute Book |

**Fact:** 2019 House Substitute for SB 16, Bill History — approval date

> Approved by Governor on Saturday, April 6, 2019

**Fact:** chapter list row — chapter number for House Substitute for SB 16
Context: 2019 chapter list row — chapter number for House Substitute for SB 16

> House Substitute for SENATE BILL | 16 | 19 | 43561 | Statute Book |

**Fact:** 2022 Senate Substitute for HB Bill History — approval date
Context: 2022 Senate Substitute for HB 2567, Bill History — approval date

> Approved by Governor on Monday, May 16, 2022

### B28. 2015 House Substitute for Senate Bill No. 7 (Classroom Learning Assuring Student Success Act), as enrolled

- Type: bill
- Issuer: Kansas Legislature (enrolled)
- Date: 2015 session; approved March 25, 2015 per bill page
- URL: http://kslegislature.org/li_2016/b2015_16/measures/documents/sb7_enrolled.pdf
- Accessed: 2026-12-19
- File: bill-2015-sb7-enrolled.txt
- Note: Session law: L. 2015, ch. 4 (see chapter list above and Gannon IV).

**Fact:** title — creates the classroom learning assuring student success act
Page: PDF p. 1

> AN ACT concerning education; relating to the financing and instruction thereof; making and concerning appropriations for the fiscal years ending June 30, 2015, June 30, 2016, and June 30, 2017, for the department of education; creating the classroom learning assuring student success act;

**Fact:** legislative declaration — block grant for school years 2015-2016 and 2016-2017 based on 2014-2015 state financial support
Page: PDF p. 10-13

> To meet this legislative intent, state financial support for elementary and secondary public education will be met by providing a block grant for school years 2015-2016 and 2016-2017 to each school district. Each school district’s block grant will be based in part on, and be at least equal to, the total state financial support as determined for school year 2014- 2015 under the school district finance and quality performance act, prior House Substitute for SENATE BILL No. 7—page 11 to its repeal. All school districts will be held harmless from any decreases to the final school year 2014-2015 amount of total state financial support. (c) The legislature further declares that the guiding principles for the development of subsequent legislation for the finance of elementary and secondary public education should consist of the following: (1) Ensuring that students’ educational needs are funded; (2) providing more funding to classroom instruction; (3) maximizing flexibility in the use of funding by school district boards of education and administrators; and (4) achieving the goal of providing students with those education ca- pacities established in K.S.A. 72-1127, and amendments thereto. (d) The provisions of this section shall be effective from and after July 1, 2015, through June 30, 2017. New Sec. 5. (a) As used in sections 4 through 22, and amendments thereto: (1) (A) ‘‘At-risk pupils’’ means pupils who are eligible for free meals under the national school lunch act and who are enrolled in a district which maintains an approved at-risk pupil assistance plan. (B) The term ‘‘at-risk pupils’’ shall not include any pupil: (i) Enrolled in any of the grades one through 12 who is in attendance less than full time; or (ii) who is over 19 years of age. The provisions of this paragraph shall not apply to any pupil who has an individualized education program. (2) ‘‘Board’’ means the board of education of a school district. (3) ‘‘Current school year’’ means the school year during which general state aid is determined by the state board under section 6, and amend- ments thereto. (4) ‘‘Enrollment’’ means: (A) (i) Subject to the provisions of subsec- tion (a)(4)(A)(ii), for school districts scheduling the school days or school hours of the school term on a trimestral or quarterly basis, the number of pupils regularly enrolled in the district on September 20 plus the num- ber of pupils regularly enrolled in the school district on February 20 less the number of pupils regularly enrolled on February 20 who were counted in the enrollment of the school district on September 20; (ii) for school districts not described in subsection (a)(4)(A)(i), the number of pupils regularly enrolled in the school district on September 20; and (iii) a pupil who is a foreign exchange student shall not be counted unless such student is regularly enrolled in the school district on Septem- ber 20 and attending kindergarten or any of the grades one through 12 maintained by the school district for at least one semester or two quarters or the equivalent thereof; (B) if enrollment in a school district in any school year has decreased from enrollment in the preceding school year, enrollment of the school district in the current school year means whichever is the greater of: (i) Enrollment in the preceding school year minus enrollment in such school year of preschool-aged at-risk pupils, if any such pupils were en- rolled, plus enrollment in the current school year of preschool-aged at- risk pupils, if any such pupils are enrolled; or (ii) the sum of enrollment in the current school year of preschool- aged at-risk pupils, if any such pupils are enrolled and the average of the sum of: (a) Enrollment of the school district in the current school year minus enrollment in such school year of preschool-aged at-risk pupils, if any such pupils are enrolled; (b) enrollment in the preceding school year minus enrollment in such school year of preschool-aged at-risk pupils, if any such pupils were en- rolled; and (c) enrollment in the school year next preceding the preceding school year minus enrollment in such school year of preschool-aged at-risk pu- pils, if any such pupils were enrolled. (5) ‘‘February 20’’ has its usual meaning, except that in any year in which February 20 is not a day on which school is maintained, it shall mean the first day after February 20 on which school is maintained. (6) ‘‘Preceding school year’’ means the school year immediately be- fore the current school year. (7) ‘‘Preschool-aged at-risk pupil’’ means an at-risk pupil who has at- tained the age of four years, is under the age of eligibility for attendance House Substitute for SENATE BILL No. 7—page 12 at kindergarten, and has been selected by the state board in accordance with guidelines consonant with guidelines governing the selection of pu- pils for participation in head start programs. (8) ‘‘Preschool-aged exceptional children’’ means exceptional chil- dren, except gifted children, who have attained the age of three years but are under the age of eligibility for attendance at kindergarten. (9) ‘‘Pupil’’ means any person who is regularly enrolled in a district and attending kindergarten or any of the grades one through 12 main- tained by the district, or who is regularly enrolled in a district and at- tending kindergarten or any of the grades one through 12 in another district in accordance with an agreement entered into under authority of K.S.A. 72-8233, and amendments thereto, or who is regularly enrolled in a district and attending special education services provided for preschool- aged exceptional children by the district. (10) ‘‘School district’’ means a unified school district organized and operated under the laws of this state. (11) ‘‘School year’’ means the 12-month period ending June 30. (12) ‘‘September 20’’ has its usual meaning, except that in any year in which September 20 is not a day on which school is maintained, it shall mean the first day after September 20 on which school is maintained. (13) ‘‘State board’’ means the state board of education. (b) The provisions of this section shall be effective from and after July 1, 2015, through June 30, 2017. New Sec. 6. (a) For school year 2015-2016 and school year 2016- 2017, the state board shall disburse general state aid to each school district in an amount equal to: (1) Subject to the provisions of subsections (b) through (e), the amount of general state aid such school district received for school year 2014-2015, if any, pursuant to K.S.A. 72-6416, prior to its repeal, as pro- rated in accordance with K.S.A. 72-6410, prior to its repeal, less: (A) The amount directly attributable to the ancillary school facilities weighting as determined for school year 2014-2015 under K.S.A. 72-6443, prior to its repeal; (B) the amount directly attributable to the cost of living weighting as determined for school year 2014-2015 under K.S.A. 2014 Supp. 72-6450, prior to its repeal; (C) the amount directly attributable to declining enrollment state aid as determined for school year 2014-2015 under K.S.A. 2014 Supp. 72- 6452, prior to its repeal; and (D) the amount directly attributable to virtual school state aid as de- termined for school year 2014-2015 under K.S.A. 2014 Supp. 72-3715, and amendments thereto, plus; (2) the amount of supplemental general state aid such school district received for school year 2014-2015, if any, pursuant to K.S.A. 72-6434, prior to its repeal, as prorated in accordance with K.S.A. 72-6434, prior to its repeal, plus; (3) the amount of capital outlay state aid such school district received for school year 2014-2015, if any, pursuant to K.S.A. 2014 Supp. 72-8814, prior to its repeal, plus; (4) (A) an amount that is directly attributable to the proceeds of the tax levied by the school district pursuant to section 14, and amendments thereto, provided, the school district has levied such tax; (B) an amount that is directly attributable to the proceeds of the tax levied by the school district pursuant to section 15, and amendments thereto, provided, the school district has levied such tax; (C) an amount that is directly attributable to the proceeds of the tax levied by the school district pursuant to section 16, and amendments thereto, provided, the school district has levied such tax, plus; (5) the amount of virtual school state aid such school district is to receive under K.S.A. 2014 Supp. 72-3715, and amendments thereto, plus; (6) an amount certified by the board of trustees of the Kansas public employees retirement system which is equal to the participating em- ployer’s obligation of such school district to the system, less; (7) an amount equal to 0.4% of the amount determined under sub- section (a)(1). (b) For any school district whose school financing sources exceeded its state financial aid for school year 2014-2015 as calculated under the House Substitute for SENATE BILL No. 7—page 13 school district finance and quality performance act, prior to its repeal, the amount such school district is entitled to receive under subsection (a)(1) shall be the proceeds of the tax levied by the school district pursuant to section 11, and amendments thereto, less the difference between such school district’s school financing sources and its state financial aid for school year 2014-2015 as calculated under the school district finance and quality performance act, prior to its repeal.

**Fact:** legislative declaration, duration — effective through June 30, 2017
Page: PDF p. 11

> (d) The provisions of this section shall be effective from and after July 1, 2015, through June 30, 2017.

**Fact:** New Sec. 11 — 20-mill levy for school years 2015-2016 and 2016-2017
Page: PDF p. 15

> New Sec. 11. (a) The board of education of each school district shall levy an ad valorem tax upon the taxable tangible property of the district at a rate of 20 mills in school year 2015-2016 and school year 2016-2017

### B29. 2016 Senate Substitute for House Bill No. 2655, as enrolled

- Type: bill
- Issuer: Kansas Legislature (enrolled)
- Date: 2016 session; approved April 6, 2016 per bill page
- URL: http://kslegislature.org/li_2016/b2015_16/measures/documents/hb2655_enrolled.pdf
- Accessed: 2026-12-19
- File: bill-2016-hb2655-enrolled.txt
- Note: Session law: L. 2016, ch. 45.

**Fact:** title — relates to the classroom learning assuring student success act
Page: PDF p. 1

> AN ACT concerning education; relating to the financing and instruction thereof; making and concerning appropriations for the fiscal year ending June 30, 2017, for the department of education; relating to the classroom learning assuring student success act;

**Fact:** preamble — Legislature records the February 11, 2016 ruling on LOB and capital outlay equalization
Page: PDF p. 1

> On February 11, 2016, the supreme court ruled that funds provided to the school districts under the existing school finance legislation for local option budget equalization and capital outlay equalization were not equitably distributed among the school dis- tricts; and

**Fact:** Sec. 1(a) — fiscal year supplemental general state aid and school district equalization state aid appropriations
Context: Sec. 1(a) — fiscal year 2017 supplemental general state aid and school district equalization state aid appropriations
Page: PDF p. 1

> Supplemental general state aid ..................................... $367,582,721 School district equalization state aid.............................. $61,792,947

### B30. 2016 Special Session, Substitute for House Bill No. 2001, as enrolled

- Type: bill
- Issuer: Kansas Legislature (enrolled)
- Date: 2016 special session; approved June 27, 2016 per bill page
- URL: http://kslegislature.org/li_2016s/b2015_16/measures/documents/hb2001_enrolled.pdf
- Accessed: 2026-12-19
- File: bill-2016s-hb2001-enrolled.txt
- Note: Session law: L. 2016 Special Session, ch. 1.

**Fact:** title — appropriations act
Page: PDF p. 1

> AN ACT making and concerning appropriations for the fiscal years ending June 30, 2017, and June 30, 2018, for certain agencies; authorizing certain transfers, imposing certain restrictions and limitations, and directing or authorizing certain receipts, disbursements, procedures and acts incidental to the foregoing.

**Fact:** Sec. 2(a) — supplemental general state aid computation using the 81.2 percentile
Page: PDF p. 1

> for the purpose of providing supplemental general state aid to each school district that has adopted a local option budget in accordance with K.S.A. 2015 Supp. 72-6471, and amendments thereto, as follows: Provided fur- ther, That for each school district, the state board of education shall: (1) Determine the amount of the assessed valuation per pupil in the preced- ing school year of each school district in the state; (2) rank the districts from low to high on the basis of the amounts of assessed valuation per pupil determined under (1); (3) identify the amount of the assessed val- uation per pupil located at the 81.2 percentile of the amounts ranked under (2); (4) divide the assessed valuation per pupil of the district in the preceding school year by the amount identified under (3); and (5) if the quotient obtained under (4) is less than one, subtract the quotient ob- tained under (4) from one, and multiply such difference by the amount of the local option budget of the school district: And provided further, That the resulting product is the amount of supplemental general state aid the above agency shall distribute to such school district: And provided further, That if the quotient obtained under (4) equals or exceeds one, the above agency shall not distribute supplemental general state aid in any amount to such school district

### B31. 2017 Senate Bill No. 19 (Kansas School Equity and Enhancement Act), as enrolled

- Type: bill
- Issuer: Kansas Legislature (enrolled)
- Date: 2017 session; approved June 15, 2017 per bill page
- URL: http://kslegislature.org/li_2018/b2017_18/measures/documents/sb19_enrolled.pdf
- Accessed: 2026-12-19
- File: bill-2017-sb19-enrolled.txt
- Note: Session law: L. 2017, ch. 95. Quotes are from new sections only; the enrolled text prints amended sections with deleted and inserted words run together, so amended-section quotes (for example the 79-201x exemption in Sec. 103) are not used. Words broken by line-end hyphens appear as printed. Part A covers the formula.

**Fact:** title — creates the Kansas school equity and enhancement act
Page: PDF p. 1

> AN ACT concerning education; relating to the instruction and financing thereof; making and concerning appropriations for the fiscal years ending June 30, 2018, and June 30, 2019, for the department of education; creating the Kansas school equity and enhancement act;

**Fact:** New Sec. 3 — short title
Page: PDF p. 11

> New Sec. 3. Sections 3 through 48, and amendments thereto, shall be known and may be cited as the Kansas school equity and enhancement act.

**Fact:** New Sec. 4(e) — BASE aid of $4,006 for 2017-2018 and $4,128 for 2018-2019, then CPI-based
Page: PDF p. 11

> The amount of BASE aid shall be as follows: (1) For school year 2017-2018, $4,006; (2) for school year 2018-2019, $4,128; and (3) for school year 2019-2020, and each school year thereafter, the BASE aid shall be the BASE aid amount for the immediately preceding school year plus an amount equal to the average percentage increase in the consumer price index for all urban consumers in the midwest region as published by the bureau of labor statistics of the United States de- partment of labor during the three immediately preceding school years.

**Fact:** New Sec. 14 — statewide 20-mill levy for 2017-2018 and 2018-2019
Page: PDF p. 19

> New Sec. 14. (a) The board of education of each school district shall levy an ad valorem tax upon the taxable tangible property of the school district in the school years specified in subsection (b) for the purpose of: (1) Financing that portion of the school district’s general fund budget that is not financed from any other source provided by law; (2) paying a portion of the costs of operating and maintaining public schools in partial fulfillment of the constitutional obligation of the legis- lature to finance the educational interests of the state; and (3) with respect to any redevelopment school district established prior to July 1, 1997, pursuant to K.S.A. 12-1771, and amendments thereto, paying a portion of the principal and interest on bonds issued by cities under authority of K.S.A. 12-1774, and amendments thereto, for the financing of redevelopment projects upon property located within the school district. (b) The tax required under subsection (a) shall be levied at a rate of 20 mills in the school years 2017-2018 and 2018-2019.

**Fact:** New Sec. 48 — expiration date
Page: PDF p. 38

> New Sec. 48. The Kansas school equity and enhancement act, sec- tions 3 through 48, and amendments thereto, shall expire on July 1, 2027.

### B32. 2018 Substitute for Senate Bill No. 423 and House Substitute for Senate Bill No. 61, as enrolled

- Type: bill
- Issuer: Kansas Legislature (enrolled)
- Date: 2018 session; SB 423 approved April 17, 2018 and SB 61 approved May 7, 2018 per bill pages
- URL: http://kslegislature.org/li_2018/b2017_18/measures/documents/sb423_enrolled.pdf ; http://kslegislature.org/li_2018/b2017_18/measures/documents/sb61_enrolled.pdf
- Accessed: 2026-12-19
- File: bill-2018-sb423-enrolled.txt, bill-2018-sb61-enrolled.txt
- Note: Session laws: L. 2018, ch. 57 (SB 423) and ch. 70 (SB 61). The BASE schedule in the enrolled SB 423 and SB 61 prints struck and inserted figures together, so BASE figures are taken from Gannon VI and VII quoted below, not from the bills.

**Fact:** SB 423 title — amends the Kansas school equity and enhancement act; appropriations for fiscal year 2019
Page: PDF p. 1

> Substitute for SENATE BILL No. 423 AN ACT concerning education; relating to the instruction and financing thereof; Kansas school equity and enhancement act; making and concerning appropriations for the fiscal year ending June 30, 2019, for the department of education;

**Fact:** SB 61 title — amends the act; BASE aid amounts; local option budgets
Page: PDF p. 1

> House Substitute for SENATE BILL No. 61 AN ACT concerning education; relating to the Kansas school equity and enhancement act; BASE aid amounts; school district local option budgets;

**Fact:** SB 61 New Section 1(a) — minimum local option budget of 15% of total foundation aid from 2018-2019
Page: PDF p. 1

> New Section 1. (a) It is the public policy of the state of Kansas to require school districts to adopt a local option budget pursuant to K.S.A. 2017 Supp. 72-5143, and amendments thereto, as part of the system for finance of the educational interests of the state. Commencing in school year 2018-2019, all school districts shall have a local option budget that is at least 15% of such school district’s total foundation aid.

### B33. Gannon v. State (Gannon VI), June 25, 2018, official copy of the Kansas courts: description of 2018 legislation

- Type: court opinion
- Issuer: Kansas Supreme Court (copy downloaded by owner from the court website)
- Date: 2018-06-25
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-vi-2018-06-25.txt
- Note: Quoted only for what the 2018 acts did and cost. Holdings are Part C. The dollar figures are the State's as the Court reports them.

**Fact:** Remedial legislation — 2018 acts passed and signed
Page: PDF p. 9

> During the 2018 legislative session, S.B. 423 and S.B. 61 were passed. The governor signed both into law.

**Fact:** Remedial legislation — shares of 2016-17 expenditure by source
Page: PDF p. 9

> As mentioned, during SY 2016-17, the State spent $4.652 billion in federal, local, and state funding on K-12 education. The figures fluctuate, but around 66% came from state aid, 26% was local revenue, and 8% was federal money.

**Fact:** Remedial legislation — State's scheduled new money through S.B. 19, S.B. 423, S.B. 61
Page: PDF p. 9

> According to a May 1, 2018, KLRD memo to legislative counsel, through the combination of 2017 S.B. 19, 2018 S.B. 423, and 2018 S.B. 61, the legislature scheduled adding a total of approximately $854 million in new money to the "state aid" portion of school funding. The first part of this scheduled funding increase—now estimated to be $317 million—was enacted through S.B. 19 for the recently ended 2017-18 school year and for the upcoming 2018-19 school year. The remainder was partially added by S.B. 19 but was primarily to be attributed to S.B. 423 and S.B. 61, and it is "phased-in" during the next five years: SY 2018-19 to SY 2022-23.

**Fact:** 2018 S.B. and S.B. 61 — BASE schedule set by S.B. 61
Context: 2018 S.B. 423 and S.B. 61 — BASE schedule set by S.B. 61
Page: PDF p. 13

> With S.B. 61, the 2018 legislature increased S.B. 19's base aid for upcoming SY 2018-19 from $4,128 to $4,165. As for later years, it also enacted the following annual base aid increases: $4,302 for SY 2019-20; $4,439 for SY 2020-21; $4,576 for SY 2021- 22; and $4,713 for SY 2022-23. S.B. 61, § 4(e). Beginning in SY 2023-24, the base aid is to increase by the three-year rolling average of the consumer price index for all urban consumers (CPI-U) in the Midwest region as published by the bureau of labor statistics of the United States Department of Labor during the three immediately preceding school years. S.B. 61, § 4(e)(6).

### B34. Gannon v. State (Gannon VII), June 14, 2019, official copy of the Kansas courts: description of 2017 to 2019 BASE legislation

- Type: court opinion
- Issuer: Kansas Supreme Court (copy downloaded by owner from the court website)
- Date: 2019-06-14
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-vii-2019-06-14.txt
- Note: Part A covers the formula; Part C the holding. Quoted for legislative history only.

**Fact:** 2019: S.B. 16 — 2019 act passed and signed
Page: PDF p. 10

> Following our June 25, 2018 decision in Gannon VI, the 2019 Legislature passed S.B. 16 in an effort to cover inflation with additional funding and thus complete its safe harbor remediation plan. On April 6, 2019, Governor Kelly signed S.B. 16 into law.

**Fact:** analysis, S.B. 19 and S.B. 61 base aid — BASE amounts by year
Page: PDF p. 17-18

> In 2017, the Legislature enacted S.B. 19, which set the base aid per pupil for SY 2017-18 at $4,006 and for SY 2018-19 at $4,128. The Legislature determined that after SY 2018-19, the base aid simply would increase by an average of the consumer price index (CPI) for the Midwest region for the preceding three school years. S.B. 19 (2017). In 2018—through S.B. 61—the Legislature again increased base aid amounts to try to help bring school funding up to adequate levels under its Montoy safe harbor plan. In a departure from S.B. 19's method, the Legislature increased the base aid by specific amounts every year for a five-year remedial period, i.e., ending in SY 2022-23. Later years would have annual base aid general increases based on a particular CPI. S.B. 61 provides: "'Base aid for student excellence' or 'BASE aid' means an amount appropriated by the legislature in a fiscal year for the designated year. The amount of BASE aid shall be as follows: (1) For school year 2018-2019, $4,165 [increase of $37 from 2017 S.B. 19's $4,128]; (2) for school year 2019-2020, $4,302; (3) for school year 2020-2021, $4,439; (4) for school year 2021-2022, $4,576; (5) for school year 2022-2023, $4,713; and

**Fact:** analysis, S.B. 16 — S.B. 16 raised the specific BASE figure for each of four remaining years
Page: PDF p. 19

> In 2019—through S.B. 16—the Legislature tried to account for the inflation problems we identified in Gannon VI. It made the adjustment by increasing the specific base aid figure for each of the remaining four years of the remediation plan—SY 2019-20 through SY 2022-23. Later years' annual inflation adjustments were general, again following a particular CPI.

### B35. KLRD, Briefing Book 2027: Gannon v. State Overview and Timeline

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: 2026-12-18
- URL: https://klrd.gov/2026/12/18/briefing-book-2027-gannon-v-state-overview-and-timeline/
- Accessed: 2026-12-19
- File: klrd-gannon-v-state-overview-timeline-2026-12-18.txt
- Note: Used only for the legislative entries of the timeline. Court entries are Part C.

**Fact:** Timeline, 2015 — CLASS Act

> 2015 Session: House Sub. for SB 7 , which repeals SDFQPA formula and enacts the Classroom Learning Assuring Student Success (CLASS) Act (also known as Block Grants), is enacted.

**Fact:** Timeline, 2016 — capital outlay and supplemental aid formulas; special session

> 2016 Session: Senate Sub. for HB 2655, which amends the capital outlay and Supplemental General State Aid formulas, is enacted.

> 2016 Special Session: Sub. for HB 2001, which addresses Supplemental State Aid inequities, is enacted.

**Fact:** Timeline, 2017 — KSEEA

> 2017 Session: SB 19 is enacted, creating the Kansas School Equity and Enhancement Act (KSEEA), with a structure similar to that of the SDFQPA. The Legislature also adds approximately $217.0 million in additional funding for school year (SY) 2017-2018 and SY 2018-2019.

**Fact:** Timeline, 2018 — SB 423 and SB 61

> 2018 Session: Sub. for SB 423 and House Sub. for SB 61, which address the issues raised in Gannon V, are enacted. The Legislature adds $522.0 million in additional funding over five years starting in SY 2018-2019 through annual increases in BASE (Base Aid for Student Excellence) aid. The Legislature also addresses equity issues within capital outlay, Supplemental State Aid, at-risk weightings, and local option budgets for school districts.

**Fact:** Timeline, 2019 — SB 16

> 2019 Session: House Sub. for SB 16 is enacted, which further increases BASE aid amounts for the subsequent four years, adding approximately $90.0 million per year for those four years and subsequently providing for adjustments based on the three-year average of the Consumer Price Index for all urban consumers (CPI-U) Midwest Index.

### B36. 2022 Senate Substitute for House Bill No. 2567, as enrolled (school finance provisions)

- Type: bill
- Issuer: Kansas Legislature (enrolled)
- Date: 2022 session; approved May 16, 2022 per bill page
- URL: https://kslegislature.gov/li_2022/b2021_22/measures/documents/hb2567_enrolled.pdf
- Accessed: 2026-12-19
- File: bill-2022-hb2567-enrolled.txt
- Note: K.S.A. 72-5462 history cites L. 2022, ch. 94, § 26; the enrolled bill's Sec. 26 amends 72-5462 on and after July 1, 2022. I did not open a source that ties HB 2567 to chapter 94 (see not found).

**Fact:** title (part) — federal impact aid removed from local foundation aid; Fort Leavenworth and virtual students excluded from capital improvement aid; bond limitation extended
Page: PDF p. 1

> relating to state aid; removing federal impact aid from the determination of local foundation aid; requiring the state department of education to provide an annual written report on academic achievement outcomes; excluding Fort Leavenworth school district and virtual school students from the capital improvement state aid determination; extending the general obligation bond limitation;

**Fact:** Sec. 26 — amends 72-5462 on and after July 1, 2022
Page: PDF p. 35

> Sec. 26. On and after July 1, 2022, K.S.A. 2021 Supp. 72-5462 is hereby amended to read as follows:

### B37. Session laws of Kansas, 2023 to 2026 (Secretary of State pages): 2023 ch. 98 (HB Sub for SB 113), 2024 ch. 111 (HB Sub for SB 387), 2024 Special Session ch. 1 (SB 1), 2025 ch. 128 (SB Sub for HB 2125), 2026 ch. 54 (HB 2618)

- Type: session law
- Issuer: Kansas Secretary of State
- Date: Approval dates as printed in each quote
- URL: https://www.sos.ks.gov/publications/sessionlaws/2023/Chapter-98-SB-113.html ; https://www.sos.ks.gov/publications/sessionlaws/2024/Chapter-111-SB-387.html ; https://www.sos.ks.gov/publications/sessionlaws/2024/Special-Chapter-01-SB-1.html ; https://www.sos.ks.gov/publications/sessionlaws/2025/Chapter-128-HB-2125.html ; https://www.sos.ks.gov/publications/sessionlaws/2026/Chapter-54-HB-2618.html
- Accessed: 2026-12-19
- File: sos-sessionlaw-2023-ch98-sb113.txt, sos-sessionlaw-2024-ch111-sb387.txt, sos-sessionlaw-2024s-ch01-sb1.txt, sos-sessionlaw-2025-ch128-hb2125.txt, sos-sessionlaw-2026-ch54-hb2618.txt
- Note: The saved text does not show strike-through. In the 2024 Special Session SB 1 page the HTML marks subsection (b) of 79-201x with strike tags (68 strike tags in the page; the subsection sits inside a strike tag), so the quote labeled "struck" is deleted language. The current K.S.A. 79-201x has no such subsection.

**Fact:** 2023 ch. 98 — approval date; amended 72- (history line lists L. 2023, ch. 98, § 19)
Context: 2023 ch. 98 — approval date; amended 72-5462 (history line lists L. 2023, ch. 98, § 19)

> Approved May 18, 2023.

**Fact:** ch. title — creates education funding task force; special education transfer from the supplemental general fund; amends 72-
Context: 2024 ch. 111, title — creates education funding task force; special education transfer from the supplemental general fund; amends 72-5143

> establishing the education funding task force and requiring such task force to review and make recommendations regarding the state’s school finance system prior to the expiration of the Kansas school equity and enhancement act;

> requiring each school district to transfer the amount attributable to the special education and related services weighting from the supplemental general fund to the school district’s special education fund;

> Approved May 15, 2024.

**Fact:** Special Session ch. 1, title — residential exemption from the statewide school levy increased; transfers to the state school district finance fund
Context: 2024 Special Session ch. 1, title — residential exemption from the statewide school levy increased; transfers to the state school district finance fund

> increasing the extent of exemption for residential property from the statewide school levy; providing for certain transfers to the state school district finance fund;

> Approved June 20, 2024. Published in the Kansas Register June 27, 2024.

**Fact:** Special Session ch. 1, Sec. 9(b), struck language — annual adjustment of the exemption by 10-year average residential valuation change, deleted by this act
Context: 2024 Special Session ch. 1, Sec. 9(b), struck language — annual adjustment of the exemption by 10-year average residential valuation change, deleted by this act

> (b) For taxable year 2023, and all taxable years thereafter, the dollar amount of the extent of appraised valuation that is exempt pursuant to subsection (a) shall be adjusted to reflect the average percentage change in statewide residential valuation of all residential real property for the preceding 10 years. Such average percentage change shall not be less than zero. The director of property valuation shall calculate the average percentage change for purposes of this annual adjustment and calculate the dollar amount of the extent of appraised valuation that is exempt pursuant to this section each year.

**Fact:** ch. title and approval — continuation of the 20-mill levy
Context: 2025 ch. 128, title and approval — continuation of the 20-mill levy

> authorizing the continuation of the 20-mill statewide property tax levy for schools;

> Approved April 24, 2025. Published in the Kansas Register May 8, 2025.

**Fact:** ch. 54, title and approval — education reports; amends 72-
Context: 2026 ch. 54, title and approval — education reports; amends 72-5462

> An Act concerning education; relating to required reports of the state board of education and the state department of education; requiring the state board of education to report to the legislature on the federal financial assistance that is accepted, received or distributed by the state board; ending certain educational reporting requirements

> Approved April 6, 2026.

**Fact:** ch. 54, Sec. 12, struck language — 72- subsection (f) annual report on bond elections, deleted by this act
Context: 2026 ch. 54, Sec. 12, struck language — 72-5462 subsection (f) annual report on bond elections, deleted by this act

> (f) Each year, the state board of education shall prepare and submit a report to the legislature that includes information on school district elections held on or after July 1, 2016, to approve the issuance of general obligation bonds and the amount of payments school districts were approved to receive from the school district capital improvements fund pursuant to subsection (b)(5)(D).


### Part B: Not found / conflicts

**Not found or not confirmed**

- Residential exemption "adjustment" (brief asked for its adjustment): the current K.S.A. 79-201x prints only the $75,000 amount; the annual adjustment subsection in the 2024 bill was struck by the same act (quoted above as struck language). No other adjustment found. Searched the Revisor text and the SOS session law page.
- Statewide 20-mill levy after school year 2026-2027: K.S.A. 72-5142(b) names only 2025-2026 and 2026-2027. No source opened states what happens afterward beyond the act's expiry in K.S.A. 72-5176 (Part A). The KLRD December 2026 overview and the KLRD August 2025 memo do not mention the levy at all (searched for "20", "mill levy", "exemption").
- Statewide dollar proceeds of the 20-mill levy for FY 2026 as a printed enacted or actual figure: not quoted. The FY 2027 approved amount and the FY 2027 to FY 2029 estimates were found in the Fall 2026 chart: see D1.
- The statewide average LOB percentage that the state board determines under K.S.A. 72-5143(j): not found under that name. KLRD prints a statewide LOB percentage by year: see D5 and its caution. The State Averages row of the aid-rate sheet (B21) was confirmed by eye: see "Part D: Checks made".
- KSDE total revenue by source for 2025-26: not published in anything opened.
- HB 2567 (2022) session law chapter: identified as L. 2022, ch. 94 by matching four section numbers: see D6.
- HB 2513 (2026): the net FY 2026 and FY 2027 amounts are in the Division of the Budget report; the date the Governor acted is not in saved text. HB 2513 lapse amounts were not reconciled to the approved amounts.
- 2021 ch. 115 (HB 2313) and other 2019 to 2021 amendments to the levy and exemption: not opened. The 2017 and 2018 exemption amount ($20,000 in 2017) is not quoted because the enrolled SB 19 text prints deleted and new words together.
- Gannon opinions after 304 Kan.: quoted from the owner-downloaded court copies (gannon-iv, -vi, -vii).
- Pre-1992 school finance beyond U.S.D. No. 229 (for example Knowles, 1976): not needed; the 1965 and 1973 acts are quoted from U.S.D. No. 229.
- Sites blocked: none encountered in Part B (kscourts.gov, kslpa.gov not requested).

**Conflicts and inconsistencies (both sources quoted above)**

- Scheduled fiscal year 2009 BSAPP: Gannon IV prints $4,433 (PDF p. 36) and $4,443 (PDF p. 37); Montoy IV prints $4,433 for 2008-09.
- HB 2506 (2014) effective date: the Legislature bill page says approved by the Governor April 21, 2014; Gannon II says the bill "became law on May 1, 2014". These may refer to approval versus effect; the sources do not say.
- Pupil FTE for 2024-2025: the KSDE Total Expenditures report prints 458,941.1 (PDF p. 10) and 458,940.1 (PDF p. 11).
- Capital outlay state aid, FY 2027 estimate: the Spring 2026 consensus narrative prints $105.5 million and its chart prints $105,000 (thousands).
- Capital improvement rate categories: K.S.A. 72-5462(b) has three election-date tiers (before July 1, 2015; July 1, 2015 to before July 1, 2022; on or after July 1, 2022) plus a separate cap rule for bonds approved on or after July 1, 2016; the KLRD December 2026 overview lists four categories (before July 1, 2015; July 1, 2015 to before July 1, 2017; July 1, 2017 to before July 1, 2022; on or after July 1, 2022). The statute does separate July 1, 2017 in (b)(7) and (b)(8). The KSDE rate sheet headings list three B&I columns.
- Local foundation aid items: K.S.A. 72-5132(t) lists seven items; the KLRD overview lists four, one of which is Special Education State Aid. The statute controls.


---

## Part C: Court cases

Reading notes. HCAP text carries reporter page numbers; a pinpoint "at 770" is the page where the quoted passage begins (or "at 770-71" where it runs over). The HCAP copy has no syllabus or headnotes for these opinions. For the court-site PDFs (Gannon IV to VII, the 2024 order and mandate) a pinpoint "PDF p. 5" is the page of the PDF, which is also the slip-opinion page. Quotes that cross a page are joined as one passage; a word split across a page break prints with a space (for example "Consti tution"). OCR errors in the HCAP and PDF text are copied as they are.

### C1. Knowles v. State Board of Education, 219 Kan. 271 (1976), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (opinion of the court by Fromme, J.)
- Date: March 6, 1976 (HCAP "Opinion filed March 6, 1976")
- URL: https://static.case.law/kan/219/html/0271-01.html
- Accessed: 2026-12-19
- File: knowles-v-state-board-of-education-219-kan-271-1976.txt
- Note: HCAP metadata: https://static.case.law/kan/219/CasesMetadata.json (citation 219 Kan. 271, 547 P.2d 699, decision date 1976-03-06). Docket No. 48,033. The Supreme Court did not decide the constitutional questions; it reversed a mootness dismissal.

**Fact:** 219 Kan. at 272 — Nature of the action and the Act challenged

> This is an action for a declaratory judgment that the Kansas School District Equalization Act of 1973 (K. S. A. 1974 Supp. 72-7030 et seq.) violates the Bill of Rights and the Constitution of the State of Kansas as well as the equal protection clause contained in the 14th Amendment to the Constitution of the United States.

**Fact:** 219 Kan. at 272-273 — Trial court posture and ruling

> The case was tried to the court. The record on appeal sets forth 48 stipulated exhibits together with 31 separate stipulations of fact. The case was tried in January, 1975. The parties submitted proposed findings of fact and conclusions of law. The court adopted the 50 findings of fact and seven conclusions of law proposed by the plaintiffs and declared the 1973 School District Equalization Act unconstitutional. As might be expected the judgment created statewide concern among various school boards who were relying on these state funds to meet their budget requirements. In general it may be said the 1973 Act was struck down because the court found the distribution of state funds under the formula provided in the Act resulted in unequal benefits to certain school districts and an unequal burden of ad valorem school taxes on taxpayers in various districts with no rational classification or basis. It was further held that this provision for state finance of schools was not sufficient to enable the plaintiffs to provide a fundamental education for the students within these respective districts on a rationally equal basis with students of other school districts within the state as required in the state constitution.

**Fact:** 219 Kan. at 273 — Constitutional text pleaded (Art. 6 secs. 1, 5, 6(b); Art. 11 sec. 1)

> The constitutional basis for plaintiffs’ attack appears in the Constitution of the State of Kansas as follows: “The legislature shall provide for intellectual, educational, vocational and scientific improvement by establishing and maintaining public schools, educational institutions and related activities which may be organized and changed in such manner as may be provided by law.” (Article 6, § 1.) “Local public schools under the general supervision of the state board of education shall be maintained, developed and operated by locally elected boards. When authorized by law, such boards may make and carry out agreements for cooperative operation and administration of educational programs under the general supervision of the state board of education, but such agreements shall be subject to limitation, change or termination by the legislature.” (Article 6, § 5.) “The legislature shall make suitable provision for finance of the educational interests of the state. . . .” (Article 6, § 6 [h].) “The legislature shall provide for a uniform and equal rate of assessment and taxation, . . .” (Article 11, § 1.)

**Fact:** 219 Kan. at 273 — District court set a delayed effective date for the injunction

> However, the district judge took judicial notice that the Kansas Legislature was in session when his judgment was entered in February, 1975, and he set July 1, 1975, as the effective date for the injunction in order to give the Legislature time to correct the inequalities.

**Fact:** 219 Kan. at 274 — 1975 amendments; district court dismissed as moot and dissolved the injunction

> Thereafter the Kansas Legislature repealed and amended various sections of the 1973 School District Equalization Act effective July 1, 1975. When the 1975 law was approved by the governor the defendants filed a motion in the district court asking that they be permitted to introduce testimony and evidence as to the changes wrought by the 1975 amendments. A copy of the new bill (House Substitute for Senate Bill No. 480) was attached to the motion. Arguments were had on the motion on June 10, 1975. Although the judge took judicial notice of the 1975 amendments, he refused to hear further testimony and evidence and dismissed the case as moot.

**Fact:** 219 Kan. at 274 — Journal entry of dismissal (date of the earlier judgment)

> Thereupon, the Court announced its decision that by reason of the action taken by the 1975 Kansas Legislature, the law as it existed on February 25, 1975, no longer existed; that any determination concerning the constitutionality of the old law is moot; that the constitutionality of the 1975 amendments is an entirely new matter and must be litigated in a new action; that the injunction heretofore entered in the above case should be dissolved and that the above entitled case be dismissed. Costs to defendants.

**Fact:** 219 Kan. at 276 — Stipulated per-pupil spending range, 1973-74 (dollar figures as printed)

> For instance the parties stipulated that in the 1973-74 school year the 309 school districts in Kansas had different operating expenditures per pupil ranging from a low in Galena (U. S. D. No. 499) of $609.23 per pupil with an enrollment of 975 pupils to a high in Kendall (U. S. D. No. 478) of $2,210.68 per pupil with an enrollment of only 85 pupils. The stipulated charts indicated that local school district levies necessary to maintain the schools after considering state equalization monies for 1973, would vary from a low of 13.69 mill in the Moscow district (U. S. D. No. 209) to a high of 43.87 mill in the Reloit district (U-S. D. No. 273). In addition it was stipulated that distribution of Equalization funds in the 1973-74 school year under the formula in the 1973 Act "would vary from zero in several of the districts to a high of 77% of the total operating budget of Elwood (U. S. D. No. 486).

**Fact:** 219 Kan. at 278 — Court declined to decide the constitutional questions on the record before it

> The present case is one where the presumption of constitutionality which attends every legislative act can be overcome only by the most explicit demonstration that the method of classification and the payments made results in a hostile and oppressive discrimination against particular persons and classes. The facts and figures necessary to demonstrate such a discrimination are not available in our present record as to the 1975 Act. Therefore, we must decline to examine and decide the constitutional questions raised by the plaintiffs in light of the limited record before us.

**Fact:** 219 Kan. at 279 — Mootness rejected; amendments did not change the design of the Act

> It is true that the 1973 Act which was the target of plaintiffs’ action has been amended. To the extent of funds to be distributed under the 1973 Act any decision by a court on this prior law would be unavailing. However the amendments in 1975 did not change the design of the Act. The distribution of state funds to local school districts will still depend upon a complicated formula which seeks to arrive at local need. The ultimate effect of the formula depends upon the use of similar factors contained in the prior law such as district wealth, local effort, budget per pupil and sales ratio to local assessed valuations. We should not be understood to imply that these are not proper factors to be used. All we say is that the constitutional issues bearing upon plaintiffs’ rights still remain unresolved.

**Fact:** 219 Kan. at 279 — Remand: plaintiffs may pursue the constitutional issues; parties may reframe issues

> We cannot determine in this appeal the constitutional issues raised in light of the 1975 amendments. The record contains exhibits and evidence relating only to the operation and effect of the 1973 Act. However, we do feel the plaintiffs should not be prevented from pursuing the constitutional issues raised in this action.

**Fact:** 219 Kan. at 279 — Parties may reframe issues in light of later amendments

> On request the parties should be permitted to reframe the issues in this case in light of later amendments.

### C2. Caldwell v. State, No. 50616 (Johnson County District Court, Aug. 30, 1972), as described in later Kansas Supreme Court opinions (all via HCAP or the court site)

- Type: court opinion (district court ruling known only through later opinions)
- Issuer: Johnson County District Court (described by the Kansas Supreme Court)
- Date: August 30, 1972
- URL: https://static.case.law/kan/256/html/0232-01.html (U.S.D. No. 229); https://static.case.law/kan/303/html/0682-01.html (Gannon II); https://static.case.law/kan/298/html/1107-01.html (Gannon I); court-site PDF of Gannon V
- Accessed: 2026-12-19
- File: usd-229-v-state-256-kan-232-1994.txt, gannon-ii-303-kan-682-2016.txt, gannon-i-298-kan-1107-2014.txt, gannon-v-2017-10-02.txt
- Note: No copy of the Caldwell ruling itself was opened. Each quote below comes from a later opinion and the pinpoint names that opinion. The ruling is cited as "No. 50,616" in some opinions and "No. 50616" in others.

**Fact:** U.S.D. No. 229, 256 Kan. at 242 — Caldwell found the School Foundation Fund Act unconstitutional (U.S.D. No. 229)

> The School Foundation Fund Act and related school finance statutes were determined to be unconstitutional by the District Court of Johnson County in Caldwell v. State, case No. 50616 (Johnson County District Court, slip op. August 30, 1972). The court found that the law failed to provide equalization aid sufficient to offset the disparity in either tax effort or per pupil operating expenditures, “thereby making the educational system of the child essentially the function of, and dependent on, the wealth of the district in which the child resides.

**Fact:** U.S.D. No. 229, 256 Kan. at 242 — Legislative response: School District Equalization Act of 1973 (U.S.D. No. 229)

> Responding to this decision, the legislature enacted the School District Equalization Act (SDEA) in 1973. L. 1973, ch. 292.

**Fact:** Gannon II, 303 Kan. at 742 — Caldwell held the Act unconstitutional but stayed the injunction (Gannon II)

> Caldwell v. State, No. 50,616 (Johnson County District Court August 30, 1972) (finding School Foundation Fund Act unconstitutional but staying enforcement of injunction until beginning of next fiscal year to give legislature time to act).

**Fact:** PDF p. 83 — Caldwell cited for the wealth-dependence principle (Gannon V, Biles, J.)

> Kansas has long understood that failing to equalize sufficiently to offset disparities in tax effort or per-pupil operating expenditures makes "the educational system of the child essentially the function of, and dependent on[,] the wealth of the [school] district in which the child resides." Caldwell v. State, No. 50616 (Kan. 10th Jud. Dist. Ct. August 30, 1972) (determining State School Foundation Act and related finance statutes unconstitutional);

**Fact:** Gannon I, 298 Kan. at 1124 — Caldwell record not before the court; class description (Gannon I)

> The Caldwell decision is of no support. There, the district court described the plaintiffs as “Michele Caldwell and Michael Caldwell, minors by and through James Caldwell, their father and next friend as representatives of a class composed of all public school pupils in Kansas.” Caldwell, No. 50,616.

### C3. Knowles on remand and Mock v. State, No. 91CV1009 (Shawnee County District Court, Oct. 14, 1991), as described in later Kansas Supreme Court opinions

- Type: court opinion (district court rulings known only through later opinions)
- Issuer: Shawnee County District Court (described by the Kansas Supreme Court)
- Date: January 26, 1981 (Knowles on remand); October 14, 1991 (Mock)
- URL: https://static.case.law/kan/256/html/0232-01.html (U.S.D. No. 229); https://static.case.law/kan/275/html/0145-01.html (Montoy I); https://static.case.law/kan/303/html/0682-01.html (Gannon II)
- Accessed: 2026-12-19
- File: usd-229-v-state-256-kan-232-1994.txt, montoy-i-275-kan-145-2003.txt, gannon-ii-303-kan-682-2016.txt
- Note: No copy of the Mock or Knowles-remand rulings was opened. The Montoy I passage is the plaintiffs' statement of disputed facts as quoted by the court, not a finding.

**Fact:** U.S.D. No. 229, 256 Kan. at 243 — SDEA challenged in 1975, remanded in Knowles, upheld on remand in 1981 (U.S.D. No. 229)

> Some of these modifications were prompted by litigation. In 1975, the constitutionality of the SDEA was challenged by numerous parties, including 41 unified school districts. The District Court of Chautauqua County found the Act unconstitutional. The legislature amended the Act, but the court did not hear further evidence and dismissed the case. On appeal, the Supreme Court reversed and remanded for further proceedings. Knowles v. State Board of Education, 219 Kan. 271, 547 P.2d 699 (1976). On remand, the case was transferred to the District Court of Shawnee County and the judge presiding over this division, the Honorable E. Newton Vickers, ruled the SDEA was constitutional. Knowles v. State Board of Education, 77CV251 (Shawnee County District Court, slip op. January 26, 1981).

**Fact:** U.S.D. No. 229, 256 Kan. at 243 — Mock: opinion answering ten questions; task force of the governor; new formula recommended

> The SDEA became the subject of litigation again in 1990 as several school districts and individuals, including several of the plaintiffs in this action, challenged the constitutionality of the statutes. On October 14, 1991, the Honorable Terry L. Bullock issued an opinion answering 10 questions which formed governing rules of law applicable to the challenges. Mock v. State of Kansas, 91CV1009 (Shawnee County District Court, slip op. October 14, 1991). The decision prompted the Governor and legislative leadership to appoint a task force to investigate legislative alternatives which would satisfy the guidelines in the decision. This task force issued a report recommending a new formula granting each district the same base state aid per pupil (BSAPP) and then allowing for certain adjustments for student needs and district size. Report of the Governor’s Task Force on Public School Financing (November 2, 1991).

**Fact:** U.S.D. No. 229, 256 Kan. at 243 — 1992 repeal of SDEA and enactment of the Act (U.S.D. No. 229)

> In 1992, the legislature repealed the SDEA and enacted the School District Finance and Quality Performance Act. L. 1992, ch. 280.

**Fact:** U.S.D. No. 229, 256 Kan. at 258 — District court in U.S.D. No. 229 on Knowles remand and Mock (U.S.D. No. 229)

> Compare Knowles v. Board of Education, Case No. 77 CV 251 (Shawnee County District Court, January 26, 1981) (upon remand from the Supreme Court [219 Kan. 271, 547 P.2d 699 (1976)] for evaluation of legislative modifications, finding the School District Equalization Act [SDEA] constitutional) with Mock v. State of Kansas, Consolidated Case No. 91-CV-1009 (Shawnee County District Court, October 14, 1991) (impliedly holding SDEA was unconstitutional).

**Fact:** Montoy I, 275 Kan. at 153 — Plaintiffs' statement of what Mock held about capital outlay (Montoy I)

> In Mock, this Court specifically held that Article 6(b) of the Constitution, in its direction to the legislature to provide suitable financing, makes the state responsible for capital expenses. Mock, supra at 501.

**Fact:** Gannon II, 303 Kan. at 742 — Knowles trial court date and stay, per Gannon II (conflicts with Knowles, see Not found / conflicts)

> see also Knowles v. State Board of Education (Chautauqua County District Court January 6, 1975) (finding School District Equalization Act unconstitutional but staying enforcement of injunction until beginning of next fiscal year to give legislature time to act);

### C4. Unified School District No. 229 v. State, 256 Kan. 232, 885 P.2d 1170 (1994), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (opinion of the court by McFarland, J.)
- Date: December 2, 1994 (HCAP "Opinion filed December 2, 1994")
- URL: https://static.case.law/kan/256/html/0232-01.html
- Accessed: 2026-12-19
- File: usd-229-v-state-256-kan-232-1994.txt
- Note: HCAP metadata: https://static.case.law/kan/256/CasesMetadata.json. Docket No. 70,931; four consolidated cases (92-CV-1099, 92-CV-1202, 92-CV-1175, 92-CV-2406). Interlocutory appeals and cross-appeals from the Shawnee County District Court. The opinion prints no dissent or concurrence. Certiorari was denied, 515 U.S. 1144 (1995), per Montoy II. This is the case in which the 1992 Act was held constitutional; what was and was not decided is set out in the facts below.

**Fact:** 256 Kan. at 234 — Posture: four consolidated actions; 97 plaintiffs; the 1992 Act

> In these four consolidated actions, 97 plaintiffs, including unified school districts, taxpayers, and students, challenge the constitutionality of the School District Finance and Quality Performance Act. The 1992 legislature enacted Senate Substitute for H.B. 2892 (L. 1992, ch. 280).

**Fact:** 256 Kan. at 235 — What the district court held (six claims rejected; low enrollment weighting held invalid and not severable)

> The district court upheld the Act against challenges that it was constitutionally impermissible as being violative of: 1. Article 6, § 5 of the Kansas Constitution by infringing upon the authority granted to locally elected school boards to maintain, develop, and operate local public schools; 2. Article 6, § 6(b) of the Kansas Constitution in that it does not contain “suitable provision for finance of the educational interests of the state”; 3. Section 1 of the Bill of Rights of the Kansas Constitution concerning equal protection (except for the low enrollment weighting factor); 4. Article 2, § 16 of the Kansas Constitution as containing more than one subject; 5. The Fifth and Fourteenth Amendments to the United States Constitution and §§ 1 and 2 of the Bill of Rights of the Kansas Constitution on the claim that recapture funds provisions of K.S.A. 72-6431(d) constitute an excessive “taking” of property; and 6. Article 2, § 17 of the Kansas Constitution as a law of a general nature which does not operate uniformly throughout the state. As to the low enrollment weighting factor, the district court held: The record did not “contain a rational basis grounded upon education theory for distinguishing” between districts containing more than 1,899 students and those having fewer students; the low enrollment provision could not be severed from the Act; and the Act was, accordingly, unconstitutional.

**Fact:** 256 Kan. at 236 — Role of the court: legislation tested only for the power to enact

> The Act is, arguably, the most significant single piece of legislation ever enacted by the Kansas Legislature in terms of the amount of tax dollars involved and its impact on the citizens of Kansas. The Act represents a major policy shift in how public school education is viewed and how it is to be funded. That the magnitude of the change contained in the Act has generated such a firestorm of protest in a number of areas of the State is not surprising. The Act has been through the legislative process, was amended in many respects on its way to enactment, and became the law of this state. The consolidated actions herein are challenges to the constitutionality of the legislation. Accordingly, the judiciary’s role is very limited in its scope. The wisdom or desirability of the legislation is not before us. The constitutional challenge goes only to testing the legislature’s power to enact the legislation.

**Fact:** 256 Kan. at 237 — Presumption of constitutionality

> The constitutionality of a statute is presumed, and all doubts must be resolved in favor of its validity. Before a statute may be stricken down, it must clearly appear the statute violates the Constitution. Moreover, it is the court’s duty to uphold the statute under attack, if possible, rather than defeat it

**Fact:** 256 Kan. at 241 — Constitutional text applied (Art. 6 secs. 1, 2, 5, 6(b))

> Amended Article 6 as passed by the legislature and ratified by the people in 1966, provides, in relevant part: “§ 1. The legislature shall provide for intellectual, educational, vocational and scientific improvement by establishing and maintaining public schools . . . which may be organized and changed in such manner as may be provided by law. “§ 2. (a) The legislature shall provide for a state board of education which shall have general supervision of public schools . . . and all the educational interests of the state, except educational functions delegated by law to the state board of regents. “§ 5. Local public schools under the general supervision of the state board of education shall be maintained, developed and operated by locally elected boards. When authorized by law, such boards may make and carry out agreements for cooperative operation and administration of educational programs under the general supervision of the state board of education, but such agreements shall be subject to limitation, change or termination by the legislature. § 6---- “(b) The legislature shall make suitable provision for finance of the educational interests of the state. No tuition shall be charged for attendance at any public school to pupils required by law to attend such school, except such fees or supplemental charges as may be authorized by law.

**Fact:** 256 Kan. at 239-240 — History: 1937 first state aid; state aid always part of the formula

> For most of its history, Kansas public schools were principally funded by local tax revenue generated pursuant to the powers and limitations granted by the legislature. Most of the various school finance acts imposed minimum ad valorem tax levies or floors as well as maximum levies or caps. In 1937, the first state aid provision was enacted when the legislature established min imum levels of support based upon enrollment categories. L. 1937, ch. 306. Prior thereto, less than five percent of school finances came from state aid. The nature and amounts of state aid have varied over the subsequent years, but from that point forward, state aid was always a part of the formula.

**Fact:** 256 Kan. at 241-242 — History: 1965 School Foundation Fund Act and 1970 school tax lid

> At the time of the ratification of Article 6, school finance was controlled by the State School Foundation Fund Act. L. 1965, ch. 402. This Act was the most comprehensive school finance legislation to that point in Kansas history. Fundamental to the legislation was an indexing of a geographic area’s ability to fund public education. Money was then distributed commensurate with the “index” and other factors. Each county assessed a levy to finance the state aid. School districts were also empowered to levy ad valorem taxes to fund operating expenses, but were restricted from increasing the budget to no more than 104 percent of the operating expenses per pupil in the preceding school year. L. 1965, ch. 402, § 15. If a district found this inadequate, a school budget review board could authorize additional expenditures in certain specified situations, such as where there had been “unusual occurrences.” The review board consisted of the state superintendent, the state controller, and the state budget director. Hence, districts did not have the ability to raise budgets beyond the statutory limits without state authorization, even if the voters of the district wished to do so. L. 1965, ch. 402, §§ 15, 16. In 1967, the legislature authorized school boards to seek voter approval to exceed budgetary limitations. L. 1967, ch. 409, § 18. This authorization was later repealed. In 1970, the budget limitations were replaced with the so-called “school tax lid.” L. 1970, ch. 402.

**Fact:** 256 Kan. at 242-243 — History: Caldwell (1972) and the 1973 School District Equalization Act, 1978 and 1979 changes

> The School Foundation Fund Act and related school finance statutes were determined to be unconstitutional by the District Court of Johnson County in Caldwell v. State, case No. 50616 (Johnson County District Court, slip op. August 30, 1972). The court found that the law failed to provide equalization aid sufficient to offset the disparity in either tax effort or per pupil operating expenditures, “thereby making the educational system of the child essentially the function of, and dependent on, the wealth of the district in which the child resides.” Responding to this decision, the legislature enacted the School District Equalization Act (SDEA) in 1973. L. 1973, ch. 292. Seeking resource equalization, SDEA distributed state aid based upon district wealth. The higher the assessed valuation and taxable income of the district, which were the measures of the district’s wealth, the lower the state aid. The lower the wealth, the higher the aid. A district below the spending median was given authority to increase the district budget, upon voter approval, to the level of the median budget per pupil within the district’s enrollment category or a maximum of 15 percent. L. 1973, ch. 292, § 26. The alternative 15 percent cap was eliminated in 1978, allowing a district, upon voter approval, to raise the budget to the median budget per pupil in the same enrollment category. L. 1978, ch. 296, § 6. In 1979, the limitation was lifted entirely, and the district was allowed to increase its budget by any amount approved by the voters. L. 1979, ch. 221, § 3.

**Fact:** 256 Kan. at 243 — History: Knowles, the 1990 challenge, Mock, and the 1992 repeal and enactment

> In 1975, the constitutionality of the SDEA was challenged by numerous parties, including 41 unified school districts. The District Court of Chautauqua County found the Act unconstitutional. The legislature amended the Act, but the court did not hear further evidence and dismissed the case. On appeal, the Supreme Court reversed and remanded for further proceedings. Knowles v. State Board of Education, 219 Kan. 271, 547 P.2d 699 (1976). On remand, the case was transferred to the District Court of Shawnee County and the judge presiding over this division, the Honorable E. Newton Vickers, ruled the SDEA was constitutional. Knowles v. State Board of Education, 77CV251 (Shawnee County District Court, slip op. January 26, 1981). The SDEA became the subject of litigation again in 1990 as several school districts and individuals, including several of the plaintiffs in this action, challenged the constitutionality of the statutes. On October 14, 1991, the Honorable Terry L. Bullock issued an opinion answering 10 questions which formed governing rules of law applicable to the challenges. Mock v. State of Kansas, 91CV1009 (Shawnee County District Court, slip op. October 14, 1991). The decision prompted the Governor and legislative leadership to appoint a task force to investigate legislative alternatives which would satisfy the guidelines in the decision. This task force issued a report recommending a new formula granting each district the same base state aid per pupil (BSAPP) and then allowing for certain adjustments for student needs and district size. Report of the Governor’s Task Force on Public School Financing (November 2, 1991). In 1992, the legislature repealed the SDEA and enacted the School District Finance and Quality Performance Act. L. 1992, ch. 280.

**Fact:** 256 Kan. at 243-244 — The Act: statewide levy in mills; recapture

> Under the Act, the school board of each school district in the state of Kansas must levy an ad valorem tax upon the taxable tangible property of the district at the rate of 32 mills for the 1992-93 school year, 33 mills for the 1993-94 school year, and 35 mills for the 1994-95 school year and succeeding years. K.S.A. 72-6431(a), (b). (The provision for 1994-95 and later years was held invalid by the district court herein and then legislatively corrected. L. 1994, ch. 7.) Except for portions of the tax which pay for principal and interest on redevelopment project bonds issued pursuant to K.S.A. 12-1774, the proceeds from the tax are deposited in the general fund of the district. K.S.A. 72-6431(c). On June 1 of each year, the district remits to the Kansas State Treasurer those revenues from the district’s “local effort” which exceed the district’s “state financial aid.” K.S.A. 72-6431(d). The funds which are remitted are often referred to as “recapture” funds.

**Fact:** 256 Kan. at 244 — The Act: state financial aid formula and the BSAPP figure

> is determined by a formula of the legislatively-designated BSAPP multiplied by the district’s adjusted or weighted enrollment. K.S.A. 72-6410(b)(l). The BSAPP was set at $3,600. K.S.A. 72-6410(d). The adjusted or weighted enrollment is based upon the district’s full time enrollment adjusted by weighting factors which account for specified student populations to whom higher costs are associated: bilingual education students, vocational education students, at-risk students, students in low enrollment districts, students in new facilities, and students who are transported.

**Fact:** 256 Kan. at 245 — The Act: at-risk weighting factor

> The weighting factor for at-risk students is 0.05. K.S.A. 72-6414. This factor is multiplied by the number of students qualifying for free or reduced meals under the national school lunch program. To receive the funds, the district must maintain an at-risk assistance plan approved by the State Board of Education. K.S.A. 72-6407(c).

**Fact:** 256 Kan. at 245 — The Act: low enrollment weighting and its share of operating budgets

> Low enrollment weighting is available in districts with a regular enrollment (defined in K.S.A. 72-6407[d]) of under 1,900. K.S.A. 72-6412. During the 1992-93 school year, 261 school districts were under this level. Of the various weighting factors, the low enrollment weighting is the most significant, accounting for approximately 11 percent of the total general operating budgets adopted by all school districts in the state.

**Fact:** 256 Kan. at 246 — The Act: local option budget cap of 25 percent

> School districts may adopt a local option budget in an amount which in no situation can exceed 25 percent of a district’s state financial aid. A formula in the statute reduces the 25 percent figure by the same percentage as the percentage increase of any legislatively enacted increases in the BSAPP. K.S.A. 72-6433.

**Fact:** 256 Kan. at 247-248 — The Act: supplemental general state aid (75th percentile guaranteed tax base)

> In addition, a district may receive supplemental general state aid if the district’s “assessed valuation per pupil” is at or below the 75th percentile of the assessed valuation per pupil statewide for the prior year. The supplemental general state aid is based upon an equalization methodology known as a “guaranteed tax base”. A district under the 75th percentile of the assessed valuation per pupil statewide for the prior year receives supplemental general state aid in the pro portion of the district’s assessed valuation per pupil for the prior year to the 75th percentile of assessed valuation per pupil statewide for the prior year. K.S.A. 72-6434.

**Fact:** 256 Kan. at 250 — The Act: severability clause

> The Act also contains a provision regarding severability. K.S.A. 72-6440(a) states: “If any clause, paragraph, subsection or section of the school district finance and quality performance act shall be held invalid or unconstitutional, it shall be conclusively presumed that the legislature would have enacted the remainder of the act without such invalid or unconstitutional clause, paragraph, subsection or section.

**Fact:** 256 Kan. at 251 — Legislative goals found by the district court

> The district court traced the legislative history of the Act and concluded the legislature had four major goals in enacting the legislation: “(1) more equitable funds for students regardless of district wealth; (2) more equitable property taxes from district to district; (3) increased funding for education; and (4) increased accountability and measurements to assess the outcomes resulting from the funding, i.e., measures to improve schools and accreditation.

**Fact:** 256 Kan. at 253 — Art. 6 sec. 5 (local control) challenge rejected

> Utilizing the appropriate judicial review standards previously enunciated, we conclude, as did the district court, that the Act does not violate Article 6, § 5 of the Kansas Constitution in the asserted particulars. The legislature, in exercising its power to finance public schools, did not unduly impede the power of locally elected boards to establish, operate, and maintain schools.

**Fact:** 256 Kan. at 254 — Suitability issue as framed: suitable financing, not optimal financing

> The district court correctly held that the issue for judicial determination was whether the Act provides suitable financing, not whether the level of finance is optimal or the best policy.

**Fact:** 256 Kan. at 257 — Suitability standard adopted from the district court: legislature's and Department's standards as the base

> Suitability does not mandate excellence or high quality. In fact, suitability does not imply any objective, quantifiable education standard against which schools can be measured by a court. Rather, value judgments must be made regardless of whether the constitutional mandate requires that education be suitable, sufficient, appropriate, or adequate. Because these concepts are amorphous, courts have molded tests by which to assess the level of funding. “One of the most frequently cited definitions of an adequate education was one proffered by the Kentucky Supreme Court when it iterated six goals of education: (1) sufficient oral and written communication skills to enable students to function in a complex and rapidly changing civilization; (2) sufficient knowledge of economic, social, and political systems to enable the student to understand the issues that affect the community, state, and nation; (3) sufficient self-knowledge and knowledge of his or her mental and physical wellness; (4) sufficient grounding in the arts to enable each student to appreciate his or her cultural and historical heritage; (5) sufficient training or preparation for advanced training in either academic or vocational fields so as to enable each child to choose and pursue life work intelligently; and (6) sufficient levels of academic or vocational skills to enable public school students to compete favorably with their counterparts in surrounding states whether competing in academics or the job market. Rose v. Council for Better Education, 790 S.W.2d at 212. “Another court indicated that a sufficient education was one which ‘will equip all the students of this state to perform their roles as citizens and competitors in the same society’. Abbott v. Burke, 575 A.2d 359, 410 (N.J. 1990). “Most recently, these definitions were embraced by the Alabama Circuit Court, in Alabama Coalition for Equity, Inc. v. Hunt, No. CV-90-883-R (Ala. Cir. 1993) (1993 Westlaw 204083), after the court found that the state’s constitution’s education ‘guarantee is one that accords school children of the state the right to a quality education that is generous in its provision and meets minimum standards of adequacy’. Id. at 1993 WL °52. “The definitions in Hunt, Rose and Abbott bear striking resemblance to the ten statements or goals enunciated by the Kansas legislature in defining the outcomes for Kansas schools, which includes the goal of preparing the learners to five, learn, and work in a global society. K.S.A. 72-6439. Through the quality performance accreditation standards, the Act provides a legislative and regulatory mechanism for judging whether the education is ‘suitable’. These standards were developed after considerable study by educators from this state and others. It is well settled that courts should not substitute judicial judgment for educational decisions and standards. Finstad v. Washburn University of Topeka, 252 Kan. 465, 475, 845 P.2d 685 (1992). Hence, the court will not substitute its judgment of what is ‘suitable’, but will utilize as a base the standards enunciated by the legislature and the state department of education.

**Fact:** 256 Kan. at 257 — Rose v. Council for Better Education criteria quoted (six goals)

> One of the most frequently cited definitions of an adequate education was one proffered by the Kentucky Supreme Court when it iterated six goals of education: (1) sufficient oral and written communication skills to enable students to function in a complex and rapidly changing civilization; (2) sufficient knowledge of economic, social, and political systems to enable the student to understand the issues that affect the community, state, and nation; (3) sufficient self-knowledge and knowledge of his or her mental and physical wellness; (4) sufficient grounding in the arts to enable each student to appreciate his or her cultural and historical heritage; (5) sufficient training or preparation for advanced training in either academic or vocational fields so as to enable each child to choose and pursue life work intelligently; and (6) sufficient levels of academic or vocational skills to enable public school students to compete favorably with their counterparts in surrounding states whether competing in academics or the job market. Rose v. Council for Better Education, 790 S.W.2d at 212.

**Fact:** 256 Kan. at 257-258 — Evidence that all Kansas schools met the standard; no ruling on speculation about the future

> The evidence presented is that all schools in Kansas are able to meet such a standard. Some Plaintiffs, particularly Moscow [of the Southwestern group of plaintiffs], argue that eventually the Act will result in closure of schools and even the district and, therefore, the financing will not be suitable. However, the court cannot base its judgment upon the speculation of what may happen in the future. At this time, the standards are being met.

**Fact:** 256 Kan. at 258 — Suitability "is not stagnant"; arguments did not compel a finding of unsuitability "at the present time"

> However, the issue of suitability is not stagnant; past history teaches that this issue must be closely monitored. Previous school finance legislation, when initially attacked upon enactment or modification, was determined constitutional. Then, underfunding and inequitable distribution of finances lead to judicial determination that the legislation no longer complied with constitutional provisions. Compare Knowles v. Board of Education, Case No. 77 CV 251 (Shawnee County District Court, January 26, 1981) (upon remand from the Supreme Court [219 Kan. 271, 547 P.2d 699 (1976)] for evaluation of legislative modifications, finding the School District Equalization Act [SDEA] constitutional) with Mock v. State of Kansas, Consolidated Case No. 91-CV-1009 (Shawnee County District Court, October 14, 1991) (impliedly holding SDEA was unconstitutional). However, while the issues raised by Plaintiffs raise serious policy questions, the arguments do not compel a determination that the financing is not ‘suitable’ at the present time. The Act does not violate section 6 of article 6.

**Fact:** 256 Kan. at 259 — Supreme Court agrees: the Act does not contravene sec. 6(b)

> We agree with the district court’s analysis and conclusion that the Act does not contravene die provisions of § 6(b) of Article 6 that the legislature shall make suitable provision for the financing of public education.

**Fact:** 256 Kan. at 260 — Equal protection: rational basis test applied

> The district court applied the rational basis test. The Blue Valley plaintiffs contend that the strict scrutiny test should have been applied or, alternatively, the heightened scrutiny test. We do not agree.

**Fact:** 256 Kan. at 260 — Rodriguez: education not a fundamental right under the federal constitution

> In San Antonio School District v. Rodriguez, 411 U.S. 1, 37, 36 L. Ed. 2d 16, 93 S. Ct. 1278, reh. denied 411 U.S. 959 (1973), the United States Supreme Court rejected an equal protection challenge to the Texas system of financing public schools because, inter alia, education was not a “fundamental right.” A right is “fundamental” for purposes of equal protection analysis, the court said, if it is “explicitly or implicitly guaranteed by the Constitution.” 411 U.S. at 33-34.

**Fact:** 256 Kan. at 261 — District court's analysis rejecting strict scrutiny adopted as persuasive

> Here, the district court exhaustively analyzed decisions from other jurisdictions in concluding that education was not a fundamental right requiring application of the strict scrutiny test in analyzing legislation involving the funding of public education.

**Fact:** 256 Kan. at 263 — Rational basis test affirmed

> We conclude the district court was correct in applying the rational basis test herein.

**Fact:** 256 Kan. at 265 — Lines had to be drawn; where lines were drawn is a legislative question

> The funding of public education is a complex, constantiy evolving process. The legislature would be derelict in its constitutional duty if it just gave each school district a blank check each year. Reliance solely on local properly tax levies would be disastrous for the smaller and/or poorer districts which have depended on state aid for many years. Rules have to be made and lines drawn in providing “suitable financing.” The drawing of these lines lies at the very heart of the legislative process and the compromises inherent in the process.

**Fact:** 256 Kan. at 266 — Rational basis found for each challenged provision except low enrollment, which required discussion

> After carefully examining the claims made as to the complained-of provisions of the Act, we find there is a rational basis for each such provision without further discussion except for the low enrollment weighting factor.

**Fact:** 256 Kan. at 266 — Low enrollment weighting: share of funds, districts and students affected (figures as printed)

> Of these, the low enrollment weighting factor accounts for the allocation of the most funds of any of the weights: approximately $221 million. Although 85% of the districts received low enrollment weighting funds, this additional money affected slightly more than one-third (37%) of Kansas students.

**Fact:** 256 Kan. at 267 — Low enrollment weighting: districts in each size category, 1992-93

> Under the Act, regressive weighting factors are applied to school districts having less than 100 full-time students, 100-299 full-time students, and 300-1,899 full-time students. In the school year 1992-93 there were three school districts in the first category, 58 in the second, and 200 in the third. Thus, 261 school districts out of a total of 304 received at least some measure of low enrollment weighting.

**Fact:** 256 Kan. at 268 — Low enrollment weighting: rational relationship found; district court reversed

> The absence of scientific evidence at trial specifically approving the 1,899 cut-off is not determinative of whether or not the legislature had a rational basis for drawing the line where it did. We conclude there is a rational relationship between the legislature’s legitimate objective of more suitably funding public schools and the classifications created in the low enrollment weighting factor. The district court erred in holding otherwise.

**Fact:** 256 Kan. at 272 — Recapture: no unconstitutional taking

> It would be difficult to conclude that a uniform mill rate to fund public education is an excessive taking violative of the respective constitutional provisions.

**Fact:** 256 Kan. at 270 — One-subject rule (Art. 2 sec. 16): not violated

> Applying Harding, we conclude the Act does not embrace two or more dissimilar and discordant subjects that cannot reasonably be considered as having any legitimate connection with or relationship to each other.

**Fact:** 256 Kan. at 275 — Conclusion: the Act is constitutionally permissible; legislature may revise

> The School District Finance and Quality Performance Act represents major changes in the operation and financing of public schools in Kansas. No one contends the Act is perfect. The extraordinarily elaborate review procedures provided by the provisions creating the Kansas Committee on School District Finance and Quality Performance and its inclusion of legislative leadership positions reflect legislative concern over the legislation’s impact and possible need for amendment. The record herein reflects the Act has caused much concern and discomfort in a substantial number of districts. Revolutionary change to correct perceived inequity, unfortunately, almost always has such an effect. The legislature, as the people’s representatives, studied the whole gamut of public school education and its funding, heard from many interested persons expressing different concerns, altered the existing public policy, and enacted this legislation into law. In so doing, to paraphrase a popular television show’s preamble, the legislature decided to boldly go where Kansas has never gone before. If experience establishes that the Act needs further revision, the legislature will have ample opportunity to do so, as it has already done in a number of significant respects. Applying the appropriate standards of review to this legislation, we conclude the Act is within all asserted constitutional limitations and, accordingly, is constitutionally permissible legislation.

**Fact:** 256 Kan. at 275 — Disposition: affirmed in part, reversed in part, remanded

> The judgment of the district court is affirmed in part and reversed in part, and, as the matter is before us on interlocutory appeals, the consolidated case is remanded to the district court for entry of judgment in accordance with this opinion.

### C5. Montoy v. State, 275 Kan. 145, 62 P.3d 228 (2003) (Montoy I), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (opinion of the court by Davis, J.)
- Date: January 24, 2003 (HCAP "Opinion filed January 24, 2003")
- URL: https://static.case.law/kan/275/html/0145-01.html
- Accessed: 2026-12-19
- File: montoy-i-275-kan-145-2003.txt
- Note: HCAP metadata: https://static.case.law/kan/275/CasesMetadata.json. Docket No. 88,440. The Supreme Court reversed the district court's sua sponte judgment for the defendants and remanded for further proceedings; it did not hold any statute unconstitutional.

**Fact:** 275 Kan. at 146-147 — Claims and parties; district court granted judgment sua sponte

> In this constitutional challenge to the Kansas scheme of financing public education, numerous students representing African-American, Hispanic, and disabled groups, along with two large school districts, sued the State of Kansas, the Governor, the chairperson of the Kansas State Board of Education (State Board), and the Commissioner of the Kansas State Department of Education. In three separate counts, the plaintiffs alleged (1) a violation of the requirement that the legislature provide for the suitable finance of the educational interests of the State under Kan. Const, art. 6, § 6(b); (2) a violation of equal rights protection under the Kansas Constitution; and (3) a violation of substantive due process rights under the Kansas Constitution. The district court sua sponte granted judgment to the defendants, concluding that the plaintiffs failed to present legally sufficient claims.

**Fact:** 275 Kan. at 147 — Holding: judgment was premature; remand

> We conclude the district court prematurely granted judgment and remand the case for further proceedings.

**Fact:** 275 Kan. at 148 — Count I: suitability under Art. 6 sec. 6(b); SDFQPA in issue

> In Count I of their petition, the plaintiffs alleged a violation of Kan. Const. Art. 6, § 6(b), which requires the legislature to “make suitable provision for finance of the educational interests of the state.” Under this count, the petition made the constitutionality of the School District Finance and Quality Performance Act (SDFQPA), K.S.A. 72-6405 et seq., the issue before the trial court.

**Fact:** 275 Kan. at 152 — U.S.D. No. 229 suitability analysis is "more rigorous" than the district court presumed

> In Count I involving the suitability of school finance, the plaintiffs assert that state law no longer contains educational goals or standards and that the State Board has not issued any regulations containing academic standards or objective criteria against which to measure the education Kansas children receive. The 10 goals quoted by U.S.D. 229 are no longer part of tire statute. L. 1995, ch. 263, sec. 1. What remains is a statutory requirement that the State Board adopt an accreditation system that is “based upon improvement in performance that reflects higher academic standards and is measurable.” K.S.A. 2001 Supp. 72-6439(a). While the amendment to K.S.A. 72-6439(a) may not represent a serious shift in the goals of public education in the state of Kansas, we believe that the suitability analysis required by U.S.D. 229 is more rigorous than presumed by the district court.

**Fact:** 275 Kan. at 153 — Disputed facts listed by plaintiffs, including BSAPP and the fiscal 2003 request (figure as printed)

> the amount of Base State Aid Per Pupil (BSAPP) has not kept up with inflation. For FY 2003, the BOE requested approximately $635 million in additional educational funding;

**Fact:** 275 Kan. at 153 — U.S.D. No. 229 not dispositive: "not stagnant"; case "sufficiently removed in time"

> U.S.D. 229 relied on the legislature to promulgate standards but asserted that the ultimate question on suitability must be one for the court. Accreditation is a “base,” but U.S.D. 229 also quoted the following caveat from the district court in that case: “ ‘[T]he issue of suitability is not stagnant; past history teaches that this issue must be closely monitored. Previous school finance legislation, when initially attacked upon enactment or modification, was determined constitutional. Then, underfunding and inequitable distribution of finances lead to judicial determination that the legislation no longer complied with constitutional provisions.’ ” 256 Kan. at 258. U.S.D. 229, quoting the district court, noted that “ while the issues raised by Plaintiffs raise serious policy questions, the arguments do not compel a determination that the financing is not “suitable” at the present time.’ ” 256 Kan. at 258. We conclude that this case is sufficiently removed in time from our decision in U.S.D. 229 so as to preclude summary application of U.S.D. 229 to dispose of the plaintiffs

**Fact:** 275 Kan. at 155 — Funding "may be so low" that accreditation does not answer suitability

> There is a point where the legislature’s funding of education may be so low that regardless of what the State says about accreditation, it would be impossible to find that the legislature has made “suitable provision for finance of the educational interests of the state.” Kan. Const. art. 6, § 6.

**Fact:** 275 Kan. at 155 — District court must make a finding on suitability before judgment for defendants

> The district court must make a finding, after giving the plaintiffs the opportunity to substantiate their claims, that the legislature has provided suitable provisions for financing the educational interests of the State before judgment may be entered for the defendants regarding the plaintiffs

**Fact:** 275 Kan. at 156 — Disposition and participation

> We, therefore, reverse the judgment of the district court and remand for further proceedings. Reversed and remanded. Nuss, J., not participating. Brazil, S. J., assigned.

### C6. Montoy v. State, 278 Kan. 769 (2005) (Montoy II), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam brief opinion, with concurrences)
- Date: January 3, 2005 (HCAP "Opinion filed January 3, 2005")
- URL: https://static.case.law/kan/278/html/0769-01.html
- Accessed: 2026-12-19
- File: montoy-ii-278-kan-769-2005-01-03.txt
- Note: HCAP metadata: https://static.case.law/kan/278/CasesMetadata.json prints the parallel cite as 120 P.3d 306; the HCAP page header prints "(120 P.3d 306)". Later opinions cite this opinion as 102 P.3d 1160 (Montoy III, Gannon IV) and as 120 P.3d 306 (Montoy IV, Gannon I); see Not found / conflicts. Docket No. 92,032. HCAP prints the author line as "Ver Curiam" (OCR for Per Curiam). HCAP page labels 776A to 776N cover the concurrences. A separate 278 Kan. 765 (2005) opinion on a motion to intervene (No. 91,915) is not part of the funding holdings and is not quoted.

**Fact:** 278 Kan. at 770 — Posture: State appeals decision holding the SDFQPA unconstitutional; districts cross-appeal

> The defendants in this case, the State of Kansas (appellant/cross-appellee) along with Janet Waugh, Sue Gamble, John Bacon, Bill Wagnon, Connie Morris, Bruce Wyatt, Kenneth Willard, Carol Rupe, Iris Van Meter, Steve Abrams and Andy Tompkins (the State Board of Education related defendants) (appellants/cross-appellees) appeal from a decision of the district court holding that the Kansas School District Finance and Quality Performance Act (SDFQPA), K.S.A. 72-6405 et seq., is unconstitutional.

**Fact:** 278 Kan. at 770-771 — Why a brief opinion: statewide effect and 2005 legislative session; formal opinion to follow

> The constitutionality of the statutory scheme for funding the public schools in Kansas is at issue in this appeal. Because this court’s resolution of this issue will have statewide effect and require legislative action in the 2005 legislative session, we announce our decision in this brief opinion. A formal opinion will be filed at a later date.

**Fact:** 278 Kan. at 771 — Holding 1: equal protection challenge rejected (rational basis)

> 1. We reverse the district court’s holding that SDFQPA’s financing formula is a violation of equal protection. Although the district court correctly determined that the rational basis test was the proper level of scrutiny, it misapplied that test. We conclude that all of the funding differentials as provided by the SDFQPA are rationally related to a legitimate legislative purpose. Thus, the SDFQPA does not violate the Equal Protection Clause of the Kansas or United States Constitutions.

**Fact:** 278 Kan. at 771 — Holding 2: disparate impact requires discriminatory purpose

> 2. We also reverse the district court’s holding that the SDFQPA financing formula has an unconstitutional disparate impact on minorities and/or other classes. In order to establish an equal protection violation on this basis, one must show not only that there is a disparate impact, but also that the impact can be traced to a discriminatory purpose. Personnel Administrator of Mass. v. Feeney, 442 U.S. 256, 272, 60 L. Ed. 2d 870, 99 S. Ct. 2282 (1979). No discriminatory purpose was shown by the plaintiffs. Thus, the SDFQPA is not unconstitutional based solely on its

**Fact:** 278 Kan. at 771 — Holding 3: legislature failed to make suitable provision under Art. 6 sec. 6

> 3. We affirm the district court’s holding that the legislature has failed to meet its burden as imposed by Art. 6, § 6 of the Kansas Constitution to “make suitable provision for finance” of the public schools.

**Fact:** 278 Kan. at 771 — Trial record and relation to Montoy I and U.S.D. No. 229

> The district court reached this conclusion after an 8-day bench trial which resulted in a record of approximately 1,400 pages of transcript and 9,600 pages of exhibits. Most of the witnesses were experts in the fields of primary and secondary education. The trial followed this court’s decision in Montoy v. State, 275 Kan. 145, 152-53, 62 P.3d 228 (2003) (Montoy I), in which we held, in part, that the issue of suitability was not resolved by U.S.D. No. 229 v. State, 256 Kan. 232, 885 P.2d 1170 (1994), cert. denied 515 U.S. 1144 (1995).

**Fact:** 278 Kan. at 771-772 — U.S.D. No. 229 upheld the Act as first adopted; Montoy I: suitability requires constant monitoring

> We had held in U.S.D. No. 229 that the SDFQPA as originally adopted in 1992 made suitable provision for the finance of public education. See 256 Kan. at 254-59. Later, in Montoy I, we noted that the issue of suitability is not stagnant but requires constant monitoring. See 275 Kan. at 153.

**Fact:** 278 Kan. at 772 — Societal changes found by the district court

> Regarding societal changes, the district court found: (1) 36% of Kansas public school students now qualify for free or reduced-price lunches; (2) the number of students with limited proficiency in English has increased dramatically; (3) the number of immigrants has increased dramatically; and (4) state institutions of higher learning now use more rigorous admission standards.

**Fact:** 278 Kan. at 772 — Statutory changes found by the district court after U.S.D. No. 229

> Additionally, the district court found a number of statutory changes made after the decision in U.S.D. No. 229 which affected the way the financing formula delivers funds: (1) the goals set out in K.S.A. 72-6439(a) were removed; (2) the SDFQPA’s provision requiring an oversight committee to ensure fair and equitable funding was allowed to expire; (3) the low enrollment weighting was changed; (4) correlation weighting was added; (5) at-risk pupil weighting was changed; (6) the mill levy was decreased from 35 mills to 20 mills; (7) a $20,000 exemption for residential property was added to the mill levy, also decreasing revenue; (8) a new facilities weighting was added; (9) special education funds were added to the calculation to increase the base on which die local option budget funding was calculated; (10) ancillary weighting was added; (11) the cap on capital outlay authority was removed; and (12) most special education funds were limited to reimbursement for 85 percent of the costs incurred in hiring special education teachers and paraprofessionals.

**Fact:** 278 Kan. at 773 — Test of "suitable provision for finance": funding level tied to Art. 6 sec. 1 "improvement"

> First and perhaps foremost it must reflect a level of funding which meets the constitutional requirement that “[t]he legislature shall provide for intellectual, educational, vocational and scientific improvement by establishing and maintaining public schools . . . .” (Emphasis added.) Kan. Const, art. 6, § 1. The Kansas Constitution thus imposes a mandate that our educational system cannot be static or regressive but must be one which “advance[s] to a better quality or state.

**Fact:** 278 Kan. at 773 — Criteria the legislature itself imposed: accreditation and improvement in performance

> Through these provisions, the legislature has imposed criteria for determining whether it has made suitable provision for the finance of education: Do the schools meet the accreditation requirements and are students achieving an “improvement in performance that reflects high academic standards and is measurable”? K.S.A. 72-6439(a).

**Fact:** 278 Kan. at 774 — Augenblick & Myers study and the legislature's own definition of suitable education

> Although in Montoy I, 275 Kan. at 153-55, we concluded that accreditation standards may not always adequately define a suitable education, our examination of the extensive record in this case leads us to conclude that we need look no further than the legislature’s own definition of suitable education to determine that the standard is not being met under the current financing formula. Within that record there is substantial competent evidence, including the Augenblick & Myers study, establishing that a suitable education, as that term is defined by the legislature, is not being provided. In particular, the plaintiff school districts (Salina and Dodge City) established that the SDFQPA fails to provide adequate funding for a suitable education for students of their and other similarly situated districts, i.e., middle-and large-sized districts with a high proportion of minority and/or at-risk and special education students.

**Fact:** 278 Kan. at 774 — Local option budgets used to finance general education

> Additional evidence of the inadequacy of the funding is found in the fact that, while the original intent of the provision for local option budgets within the financing formula was to fund “extra” expenses, some school districts have been forced to use local option budgets to finance general education.

**Fact:** 278 Kan. at 774-775 — Formula not based on actual costs; weighting factors distorted

> Furthermore, in determining if the legislature has made suitable provision for the finance of public education, there are other factors to be considered in addition to whether students are provided a suitable education. Specifically, the district court found that the financing formula was not based upon actual costs to educate children but was instead based on former spending levels and political compromise. This failure to do any cost analysis distorted the low enrollment, special education, vocational, bilingual education, and the at-risk student weighting factors.

**Fact:** 278 Kan. at 775 — Conclusion on suitable provision

> Thus, there is substantial competent evidence to support the district court’s findings discussed above. These findings are sufficient to support the conclusion that the legislature has failed to “make suitable provision for finance” of the public school system as required by Art. 6, § 6 of the Kansas Constitution.

**Fact:** 278 Kan. at 775 — Cross-appeal: legislature has not usurped the State Board of Education

> 4. As to the cross-appeal, we affirm the district court’s holding that the legislature has not usurped the powers of the State Board of Education.

**Fact:** 278 Kan. at 775 — Remedy: "literally hundreds of ways"; court does not dictate the formula

> In addressing the appropriate remedy, as the district court noted, there are “literally hundreds of ways” the financing formula can be altered to comply with Art. 6, § 6. Similarly, there are many ways to re-create or reestablish a suitable financing formula. We do not dictate the precise way in which the legislature must fulfill its constitutional duty. That is for the legislators to decide, consistent with the Kansas Constitution.

**Fact:** 278 Kan. at 775 — Remedy: increased funding required; equity and actual costs are critical factors

> It is clear increased funding will be required; however, increased funding may not in and of itself make the financing formula constitutionally suitable. The equity with which the funds are distributed and the actual costs of education, including appropriate levels of administrative costs, are critical factors for the legislature to consider in achieving a suitable formula for financing education. By contrast, the present financing formula increases disparities in funding, not based on a cost analysis, but rather on political and other factors not relevant to education.

**Fact:** 278 Kan. at 775-776 — Remedy: jurisdiction retained, proceedings stayed, present formula stays in effect

> We are aware that our decision (1) raises questions about continuing the present financing formula pending corrective action by the legislature; (2) could have the potential to disrupt the public schools; and (3) requires the legislature to act expeditiously to provide constitutionally suitable financing for the public school system. Accordingly, at this time we do not remand this case to the district court or consider a final remedy, but instead we will retain jurisdiction and stay all further proceedings to allow the legislature a reasonable time to correct the constitutional infirmity in the present financing formula. In the meantime, the present financing formula and funding will remain in effect until further order of this court.

**Fact:** 278 Kan. at 776 — Consequence of legislative inaction

> Its failure to act in the face of this opinion would require this court to direct action to be taken to carry out that responsibility. We believe further court action at this time would not be in the best interests of the school children of this state.

**Fact:** 278 Kan. at 776 — Deadline: formal opinion withheld until corrective legislation or April 12, 2005; mandate stayed

> The legislature, by its action or lack thereof in the 2005 session, will dictate what form our final remedy, if necessary, will take. To ensure the legislature complies with our holding, we will withhold our formal opinion until corrective legislation has been enacted or April 12, 2005, whichever occurs first, and stay the issuance of our mandate in this case.

**Fact:** 278 Kan. at 776 — Disposition

> Affirmed in part and reversed in part.

**Fact:** 278 Kan. at 776 — Concurrence (Beier, J.): education is a fundamental right; would overrule that part of U.S.D. No. 229

> I write separately only because I disagree with the holding of U.S.D. No. 229 v. State, 256 Kan. 232, 260-63, 885 P.2d 1170 (1994), that education is not a fundamental right under the Kansas Constitution. I believe it is.

**Fact:** 278 Kan. at 776N — Concurrence joined (Davis, J.)

> Davts, J., joins in the foregoing concurring opinion.

**Fact:** 278 Kan. at 776N — Concurrence (Luckert, J.): education is a fundamental right

> I concur fully in the result of the majority of the court and most of its rationale. However, I would find that education is a fundamental right under the Kansas Constitution. In this regard, I agree with Justice Beier s analysis of this issue.

### C7. Montoy v. State, 279 Kan. 817, 112 P.3d 923 (2005) (Montoy III), supplemental opinion, via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam)
- Date: June 3, 2005 (HCAP "Supplemental opinion filed June 3, 2005")
- URL: https://static.case.law/kan/279/html/0817-01.html
- Accessed: 2026-12-19
- File: montoy-iii-279-kan-817-2005-06-03.txt
- Note: HCAP metadata: https://static.case.law/kan/279/CasesMetadata.json. Docket No. 92,032. No separate opinion is printed in the HCAP copy. The court's April 15, 2005 order and its July 2, 2005 and July 8, 2005 orders are described in this opinion and in Montoy IV (C8); they were not found as separate reported opinions in HCAP volumes 275 to 304 (see Not found / conflicts). The sentence giving H.B. 2247's total fiscal impact carries a footnote mark that prints as "$1421 million" in the extracted text; it is not quoted, and footnote 1 is quoted instead.

**Fact:** 279 Kan. at 818 — What the court decided: whether H.B. 2247 complies with the January opinion; it does not

> This case requires us to review recent school finance legislation to determine whether it.complies with our January 3, 2005, opinion and brings the state’s school financing formula into compliance with Article 6, § 6 of the Kansas Constitution. We hold that it does not.

**Fact:** 279 Kan. at 818-819 — Summary of the January 2005 holdings (cites Montoy II as 102 P.3d 1160)

> In our January opinion, this court reversed the district court in part and affirmed in part, agreeing that the legislature had failed to make suitable provision for finance of the public school system and, thus, had failed to meet the burden imposed by Article 6, § 6 of the Kansas Constitution. Montoy v. State, 278 Kan. 769, 102 P.3d 1160 (2005) (Montoy II). Among other things, we held that the Kansas School District Finance and Quality Performance Act (SDFQPA), K.S.A. 72-6405 et seq., as funded, failed to provide suitable finance for students in middle-sized and large districts with a high proportion of minority and/or at-risk and special education students; some school districts were being forced to use local option budgets (LOB) to finance a constitutionally adequate education, i.e, suitable education; the SDFQPA was not based upon actual costs, but rather on former spending levels and political compromise; and the failure to perform any cost analysis distorted the low-enrollment, special education, vocational education, bilingual, and at-risk student weighting factors.

**Fact:** 279 Kan. at 819 — January guidance on equity and actual costs

> We further held that among the critical factors for the legislature to consider in achieving a suitable formula for financing education were “equity with which the funds are distributed and the actual costs of education, including appropriate levels of administrative costs.” We provided this guidance because “the present financing formula increases disparities in funding, not based on a cost analysis, but rather on political and other factors not relevant to education.” We also held that “increased funding will be required.” Montoy II, 278 Kan. at 775.

**Fact:** 279 Kan. at 819 — Mandate stayed, April 12, 2005 deadline

> We stayed the issuance of the mandate to allow the legislature a reasonable time to correct the constitutional infirmity in the then existing financing formula. Rather than suspend the funding of education, we ordered that the present financing formula and funding would remain in effect until the court took further action, noting: “The legislature, by its action or lack thereof in the 2005 session, will dictate what form our final remedy, if necessary, will take.” We set a deadline of April 12, 2005. Montoy II, 278 Kan. at 776.

**Fact:** 279 Kan. at 819 — Legislative response: 2005 H.B. 2247 and S.B. 43, enacted March 30, 2005

> The legislature timely responded by enacting 2005 House Bill 2247 on March 30, 2005, which was modified by 2005 Senate Bill 43, passed during the veto session (collectively H.B. 2247). The Governor allowed the bill to become law without her signature, and the new legislation was delivered to this court.

**Fact:** 279 Kan. at 847 — Footnote: total increase in H.B. 2247 (figure as printed)

> This total increase of $142 million includes a $7.35 million increase provided by 2005 H.B. 2059, which created a second enrollment count date for students who are dependents of active military personnel. The parties do not take issue with the provisions of H.B. 2059. Our discussion of the funding and provisions in H.B. 2247 collectively refers to H.B. 2247, S.B. 43, and H.B. 2059.

**Fact:** 279 Kan. at 820 — April order and burden of proof shifted to the defendants

> We recognized that the burden of proof had been on the plaintiffs to show that the SDFQPA, as it existed at the time of the filing of the action herein, was constitutionally infirm. We held that because the plaintiffs had prevailed, the burden of proof had “shifted to the defendants to show that the legislature’s action has resulted in suitable provision for the financing of education as required by Article 6, § 6.

**Fact:** 279 Kan. at 821 — What H.B. 2247 changed in the formula and the local authority to tax

> H.B. 2247 modifies the school finance system in several ways. First, it alters the Base State Aid Per Pupil (BSAPP) and several of the weightings and other factors that affect the formula. It increases bilingual and at-risk weightings; it ekminates correlation weighting; it provides for phased-in increases in funding of special education excess costs at a statutorily prescribed level; and it provides for increases in general state aid based on the Consumer Price Index-Urban (CPI-U). It does not substantively change the low-enrollment weighting provision as it existed at the time of the January opinion.

**Fact:** 279 Kan. at 821 — H.B. 2247: LOB cap increases and local ad valorem authority

> Second, it provides certain districts the authority to raise additional revenue through local ad valorem taxes upon taxable tangible property within the district. Specifically, it provides a phased-in increase in the LOB cap. Before H.B. 2247 was enacted, a school district could enact a LOB that was as much as 25 percent of its state financial aid. K.S.A. 72-6433(a)(1)(A)-(D); K.S.A. 72-6444. H.B. 2247 makes incremental increases in this cap of 27 percent in the 2005-06 school year, 29 percent in 2006-07, and 30 percent in 2007-08. H.B. 2247 also authorizes districts with high housing costs to levy additional ad valorem taxes upon the taxable tangible property within the district. The rationale for this provision is to allow districts to pay enhanced teacher salaries. In addition, districts with extraordinary declining enrollment may apply to the Board of Tax Appeals (BOTA) for permission to levy an ad valorem tax on the taxable tangible property of the district in an amount authorized by BOTA.

**Fact:** 279 Kan. at 822 — Capital outlay mill levy limit of eight mills

> Fourth, H.B. 2247 limits all new local capital outlay mill levies to eight mills. SDFQPA originally capped the capital outlay level at four mills, but the cap was completely removed in 1999.

**Fact:** 279 Kan. at 825 — Knowles distinguished: remedial posture

> In Knowles, this court did not review the 1973 Act in the first instance; nor did it reach an independent conclusion as to the constitutionality of that Act. In contrast, in the instant case, not only was the issue of the constitutionality of the SDFQPA before this court pursuant to our appellate jurisdiction, but also we evaluated the district court’s findings of fact to determine if they were supported by substantial competent evidence and determined the school financing formula was unconstitutional. In addition, the statutory amendments at issue in Knowles were made in response to the district court’s declaratory judgment issued while it still had jurisdiction over the case. Here, H.B. 2247 arose as a remedy in response to a specific order of this court while we retained jurisdiction. Due to these differences, the following statement in Knowles actually supports our continuing review at this juncture:

**Fact:** 279 Kan. at 825 — Retained jurisdiction allows review of compliance

> In short, this court’s retained jurisdiction allows a review to determine if there has been compliance with our opinion.

**Fact:** 279 Kan. at 825-826 — State's presumption-of-constitutionality argument rejected in the remedial posture

> While this presumption normally applies to initial review of statutes, in this case we have already determined the financing formula does not comply with Article 6, § 6. H.B. 2247 was passed because this court ordered remedial action. The State now presents its remedy for our determination of whether it complies with our order.

**Fact:** 279 Kan. at 826 — Separation-of-powers argument rejected

> We also reject the State’s related argument that the doctrine of separation of powers limits our review to the issue of whether the legislature had the authority to pass such legislation. Any language in U.S.D. No. 229 v. State, 256 Kan. 232, 236-38, 885 P.2d 1170 (1994), to this effect is inapplicable here because of this case’s remedial posture. Even now, however, we do not quarrel with the legislature’s authority. We simply recognize that the final decision as to the constitutionality of legislation rests exclusively with the courts. Although the balance of power may be delicate, ever since Marbury v. Madison, 5 U.S. (1 Cranch) 137, 2 L. Ed. 60 (1803), it has been settled that the judiciary’s sworn duty includes judicial review of legislation for constitutional infirmity. We are not at liberty to abdicate our own constitutional duty.

**Fact:** 279 Kan. at 830 — Two guiding considerations: actual costs and funding equity

> With the A&M study as background, we next examine the provisions of H.B. 2247 in light of the two guiding considerations set forth in our January opinion: (1) actual costs of providing a constitutionally adequate education and (2) funding equity.

**Fact:** 279 Kan. at 830 — BSAPP history 1992 to 2005 and the A&M recommendation (dollar figures as printed)

> BSAPP is the foundation upon which school district funding is built, as state financial aid to schools is determined by multiplying BSAPP by each district’s “weighted enrollment.” See K.S.A. 72-6410(b). When the SDFQPA was first implemented in 1992, BSAPP was set at $3,600. It remained at that level until 1995, when it was increased by $26 to $3,626. Small increases were funded each year thereafter until the 2002-03 school year. During the years of increases, the amounts ranged from an additional $22 to $50 per student. From 2002 until 2005, the statute allowed for a BSAPP of $3,890; however, only $3,863 was funded. Over the span of time from when the SDFQPA was implemented in 1992 until 2005, the legislature increased the BSAPP only a total of $263. As the plaintiffs point out, if the BSAPP had been increased to keep up with inflation, in 2001 alone the increase would have been $557. The A&M study recommended increasing the base to $4,650 in 2001, resulting in $623.3 million in additional funding (in 2001 dollars).

**Fact:** 279 Kan. at 830 — H.B. 2247 BSAPP increase (dollar figures as printed)

> H.B. 2247 increases the BSAPP from $3,890 to $4,222. Only $115 of the $359 increase is “new” money; the balance was achieved by eliminating the correlation weighting and shifting those dollars to BSAPP. The $115 increase translates to $63.3 million in additional funding flowing into the financing formula for the 2005-06 school year.

**Fact:** 279 Kan. at 831 — At-risk weighting (figures as printed)

> H.B. 2247 increases funding for at-risk students from .10 of the BSAPP to .145. This increased weighting, when applied to the higher BSAPP, results in an increase of $26 million targeted to at-risk students. The A&M study recommended a weight of .20 for districts with 200 or fewer students, .52 for districts with 1,000 students, .59 for districts with 10,000 students, and .60 for districts with 30,000 students, resulting in a range of $1,491 to $2,790 per student (in 2001 dollars).

**Fact:** 279 Kan. at 832 — Bilingual weighting (figures as printed)

> H.B. 2247 increases the weighting for bilingual programs from .2 to .395 for the 2005-06 school year and thereafter. When applied to the higher BSAPP, the result is an $11 million increase in state aid. The Board computes the effects of these changes to be an additional $1,668 per bilingual student, a 115.7 percent increase. A&M recommended that the bilingual weighting increase be based on student enrollment and that it range from .15 to .97, providing $1,118 to $4,510 per bilingual student.

**Fact:** 279 Kan. at 832-833 — Special education excess-cost reimbursement phase-in

> H.B. 2247 provides for a multi-year phased-in increase in state reimbursement for special education excess costs from 85 percent in the 2005-06 school year to 88 percent in 2006-07 and 91 percent in 2007-08 and thereafter.

**Fact:** 279 Kan. at 833 — LOB cap phase-in

> H.B. 2247 provides a phased-in increase in the LOB cap from the current 25 percent to 27 percent in the 2005-06 school year, 29 percent in the 2006-07 school year, and 30 percent in the 2007-OS school year and thereafter.

**Fact:** 279 Kan. at 835 — Cost-of-living weighting (17 districts, figure as printed)

> H.B. 2247 authorizes a new local property tax levy for cost-of-living weighting. As originally enacted, the purpose of this weighting was to “finance teacher salary enhancements.” H.B. 2247, sec. 19. In S.B. 43, sec. 12, the legislature removed this limiting provision and no purpose for the additional funding is now stated in the law. This weighting is available in those districts where the average appraised value of a single-family residence exceeds 125 percent of the state average, as long as the district has already adopted the maximum LOB. This is estimated to amount to a total funding increase of $24.6 million for the 17 districts that would currently qualify.

**Fact:** 279 Kan. at 836 — Low-enrollment weighting: spending and per-pupil disparity (figures as printed)

> H.B. 2247 did not substantively change the low-enrollment weighting; it remains a significant component of the financing formula. Extrapolating from State Department of Education data, the plaintiffs argue that total state spending on the low-enrollment weighting in 2003-04 was $226,189,852. In comparison, total state spending in 2003-04 on at-risk students was $47,123,964 and on bilingual students was $8,352,964. The plaintiffs also note that application of the various weighting factors results in a large disparity in per pupil aid, ranging in 2002-03 from $16,968 to $5,655, and this disparity is largely caused by the low-enrollment factor.

**Fact:** 279 Kan. at 834 — LOB cap increase exacerbates wealth-based disparities

> We also agree with the plaintiffs and the Board that, in fact, the legislation’s increase in the LOB cap exacerbates the wealth-based disparities between districts. Districts with high assessed property values can reach the maximum LOB revenues of the “district prescribed percentage of the amount of state financial aid determined for the district in the school year” (K.S.A. 72-6433[a][1], amended by S.B. 43, sec. 17) with far less tax effort tiran those districts with lower assessed property values and lower median family incomes. Thus, the wealthier districts will be able to generate more funds for elements of a constitutionally adequate education that the State has failed to fund.

**Fact:** 279 Kan. at 839 — Formula as a whole falls short; actual costs not considered

> We agree with the Board that although H.B. 2247 does provide a significant funding increase, it falls short of providing constitutionally adequate funding for public education. It is clear that the legislature did not consider what it costs to provide a constitutionally adequate education, nor the inequities created and worsened by H.B. 2247. At oral arguments, counsel for the State could not identify any cost basis or study to support the amount of funding provided by H.B. 2247, its constellation of weightings and other provisions, or their relationships to one another.

**Fact:** 279 Kan. at 839-840 — Local property taxes permitted only for enhancements, not as a substitute for state funding

> We fully acknowledge that once the legislature has provided suitable funding for the state school system, there may be nothing in the constitution that prevents the legislature from allowing school districts to raise additional funds for enhancements to the constitutionally adequate education already provided. At least to the extent that funding remains constitutionally equalized, local assessments for this purpose may be permissible. Clearly, however, such assessments are not acceptable as a substitute for the state funding the legislature is obligated to provide under Article 6, § 6. That should pre-exist the local tax initiatives.

**Fact:** 279 Kan. at 840 — Conclusion on the formula as altered by H.B. 2247

> We conclude that, on the record before us, a continuing lack of constitutionally adequate funding together with the inequity-producing local property tax measures mean the school financing formula, as altered by H.B. 2247, still falls short of the standard set by Article 6, § 6 of the Kansas Constitution.

**Fact:** 279 Kan. at 843 — Cost study must include outputs and State Board standards

> The post audit study must incorporate the consideration of outputs and Board statutory and regulatory standards, in addition to statutorily mandated elements of kindergarten through grade 12 education. Further, post audit’s report to the legislature must demonstrate how this consideration was accomplished.

**Fact:** 279 Kan. at 844 — A&M study cost computed in 2002 (dollar figures as printed)

> Calculated in 2001 dollars the total cost of the increase would have been $725,669,901 for each school year. Additionally, the Department adjusted that number because of changes in LOB funding and applied a 2 percent inflation factor for each of the school years of 2001-02, 2002-03, and 2003-04. The resulting number was an increase in costs of approximately $853 million.

**Fact:** 279 Kan. at 844 — A&M study accepted as the only analysis resembling a cost study

> Accordingly, at this point in time, we accept it as a valid basis to determine the cost of a constitutionally adequate public education in kindergarten through the 12th grade.

**Fact:** 279 Kan. at 845 — Remedy: one-third of the $853 million for 2005-06

> We conclude, however, that additional funding must be made available for the 2005-06 school year to assist in meeting the school districts’ immediate needs. We are mindful of the Board’s argument that there are limits on the amount the system can absorb efficiently and effectively at this point in the budget process. We further conclude, after careful consideration, that at least one-third of the $853 million amount reported to the Board in July of 2002 (A&M study’s cost adjusted for inflation) shall be funded for the 2005-06 school year.

**Fact:** 279 Kan. at 845 — Remedy: $285 million minimum increase by July 1, 2005

> Specifically, no later than July 1, 2005, for the 2005-06 school year, the legislature shall implement a minimum increase of $285 million above the funding level for the 2004-05 school year, which includes the $142 million presently contemplated in H.B. 2247. In deference to the cost study analysis mandated by the legislature in H.B. 2247, the implementation beyond the 2005-06 school year will be contingent upon the results of the study directed by H.B. 2247 and this opinion.

**Fact:** 279 Kan. at 846 — Contingent further remedy: remaining two-thirds ($568 million) for 2006-07

> Further, if (1) the post audit study is not completed or timely submitted for the legislature to consider and act upon it during the 2006 session, (2) the post audit study is judicially or legislatively determined not to be a valid cost study, or (3) legislation is not enacted which is based upon actual and necessary costs of providing a suitable system of finance and which equitably distributes the funding, we will consider, among other remedies, ordering that, at a minimum, the remaining two-thirds ($568 million) in increased funding based upon the A&M study be implemented for the 2006-07 school year.

**Fact:** 279 Kan. at 846 — Stays on LOB cap above 25 percent, cost-of-living weighting, and declining-enrollment provisions

> In addition, on the rationale previously expressed, the new funding authorized by H.B. 2247’s provisions regarding the increased LOB authority over 25 percent, the cost-of-living weighting, and both extraordinary declining enrollment provisions are stayed. The remainder of H.B. 2247, as amended by the legislature in compliance with this opinion, shall remain in effect for the 2005-06 school year.

**Fact:** 279 Kan. at 847 — Jurisdiction retained

> Accordingly, we retain jurisdiction of this appeal. If necessary, further action will be taken by this court as is deemed advisable to ensure compliance with this opinion.

**Fact:** 279 Kan. at 818 — Per curiam opinion

> Per Curiam: This case requires us to review recent school finance legislation

### C8. Montoy v. State, 282 Kan. 9, 138 P.3d 755 (2006) (Montoy IV), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam, with a concurrence and a concurrence in part and dissent in part)
- Date: July 28, 2006 (HCAP "Opinion filed July 28, 2006")
- URL: https://static.case.law/kan/282/html/0009-01.html
- Accessed: 2026-12-19
- File: montoy-iv-282-kan-9-2006-07-28.txt
- Note: HCAP metadata: https://static.case.law/kan/282/CasesMetadata.json. Docket No. 92,032. This opinion is also the source in the record for the July 2, 2005, July 6, 2005 and July 8, 2005 events (the July 2005 orders are described here; no separate reported opinion was found). What was and was not decided: the court held that the 2005 legislation and S.B. 549 complied with its prior orders and dismissed; it said the constitutionality of S.B. 549 was not before it. See facts below.

**Fact:** 282 Kan. at 10 — Case history: the fifth time before the court

> This is the fifth time this case has been before this court since the district court sua sponte dismissed the case on November 21,2001. In that initial appeal by the plaintiffs, we reversed the district court and remanded the case for further proceedings in Montoy v. State, 275 Kan. 145, 62 P.3d 228 (2003) (Montoy I).

**Fact:** 282 Kan. at 10 — Montoy II and the April 12, 2005 deadline

> On remand, the district court held that the Kansas School District Finance and Quality Performance Act (SDFQPA), K.S.A. 72-6405 etseq., was unconstitutional. The defendants appealed, and on January 3, 2005, this court affirmed the district court in part, concluding that the legislature had failed to make suitable provision for the finance of the public schools as required by Article 6, § 6 of the Kansas Constitution. Montoy v. State, 278 Kan. 769, 120 P.3d 306 (2005) (Montoy II). We stayed the issuance of the mandate to allow the legislature a reasonable time to correct the constitutional infirmity in the school finance formula and set a deadline of April 12, 2005, for that to be accomplished.

**Fact:** 282 Kan. at 10-11 — 2005 H.B. 2247 and S.B. 43 (L. 2005, chs. 152 and 194), increase of about $142 million

> The legislature responded by enacting changes to the school finance formula on March 30, 2005. (2005 H.B. 2247 [L. 2005, ch. 152], modified by 2005 S.B. 43 [L. 2005, ch. 194] [collectively referred to as H.B. 2247].) See Montoy v. State, 279 Kan. 817, 819, 112 P.3d 923 (2005) (Montoy Ill). H.B. 2247 provided a funding increase of approximately $142 million for the 2005-06 school year.

**Fact:** 282 Kan. at 11-12 — June 3, 2005 holding in summary

> After an expedited briefing and argument schedule, on June 3, 2005, this court held that the changes made by H.B. 2247 failed to bring the state’s school financing formula into compliance with Article 6, § 6 of the Kansas Constitution. 279 Kan. at 840. This court considered each component of the formula, the new local ad valorem tax authorizations, and tire overall funding provided by the changes as a whole and held that although H.B. 2247 provided a significant funding increase, it still failed to provide constitutionally suitable funding for public education because the changes were not based on considerations of the actual costs of providing a constitutionally adequate education and exacerbated existing funding inequities. 279 Kan. at 839-40.

**Fact:** 282 Kan. at 14 — Special session; July 2, 2005 show-cause order

> The governor then called the legislature into special session. See Governor’s Proclamation of June 9, 2005. By July 2, 2005, the legislature had failed to comply with this court’s June 3, 2005, opinion, so we issued an order directing the parties to appear on July 8, 2005, and show cause “why this Court should not enter an ORDER enjoining the expenditure and distribution of any funds for the operation of Kansas schools pending the Legislature’s compliance with this Court’s June ruling regarding minimum funding increases for the 2005-06 school year.” Montoy, Order of July 2, 2005.

**Fact:** 282 Kan. at 14 — July 6, 2005: S.B. 3 (L. 2005 Special Session, ch. 2), $147 million

> Thereafter, on July 6, 2005, the legislature enacted S.B. 3 (L. 2005 Special Session, ch. 2), which provided a funding increase of $147 million over the $142 million provided by H.B. 2247.

**Fact:** 282 Kan. at 14-15 — S.B. 3 formula changes (BSAPP, at-risk, special education, low enrollment, LOB equalization)

> With respect to the various components of the formula, S.B. 3 increased the BSAPP by another $35 to $4,257; increased the at-risk weighting from .145 to .193; increased funding for special education by raising the excess cost reimbursement from 88 percent in 2006-07 to 92 percent; lowered the enrollment cut-off for the low enrollment weighting from 1,725 students to 1,662; restored the correlation weighting with a threshold of 1,622 students; eliminated the cap on LOB equalizing supplemental state aid and increased access to LOB equalization for districts with lower prop erty valuations by raising the AVPP entitlement from the 75th percentile to the 81.2 percentile; replaced the extraordinary declining enrollment (EDE)-BOTA provision with a similar declining enrollment provision that applies more broadly to any district with a decline in enrollment from the previous year; and provided for matching state aid for districts with lower property valuations.

**Fact:** 282 Kan. at 15 — S.B. 3 cost studies by Legislative Division of Post Audit

> S.B. 3 also amended the cost study provision to require the LPA to conduct two cost studies: One would study the cost of inputs, and the other would estimate the cost of meeting student performance outcome standards adopted by the State Board of Education (Board). See K.S.A. 2005 Supp. 46-1131.

**Fact:** 282 Kan. at 15 — July 8, 2005 order: compliance "for interim purposes"; stays partly lifted

> On July 8, 2005, this court held: “The legislature, by enacting S.B. 3, has complied with our June 3 opinion regarding the minimum funding increase” for the 2005-06 school year, and we approved the school finance formula, as amended by H.B. 2247 and S.B. 3, “for interim purposes.” Montoy, Order of July 8, 2005. Further, because S.B. 3 increased LOB equalization and provided increased access to such equalization, this court lifted the stay on the provision increasing the LOB authority. Order of July 8, 2005. The stay on the EDE-BOTA provision was lifted as well, because S.B. 3 replaced it with a new provision designed to benefit a larger number of districts. The stays on the cost-of-living weighting and the EDE-Joint Committee on State Building Construction (JCSBC) provisions, however, were continued.

**Fact:** 282 Kan. at 15 — Jurisdiction retained after July 8, 2005

> This court retained jurisdiction “to review further legislative action which may modify, repeal, or make permanent the temporary solution contained in S.B. 3.” Order of July 8, 2005.

**Fact:** 282 Kan. at 16 — 2006 S.B. 549 (L. 2006, ch. 197) signed May 19, 2006; court asked whether it satisfies prior orders

> Thereafter, the legislature enacted changes to the school finance formula in S. B. 549 (L. 2006, ch. 197), which was signed by the governor on May 19, 2006.

**Fact:** 282 Kan. at 16 — S.B. 549 changed how K-12 is funded

> Rather than modifying tire provisions of S.B. 3/H.B. 2247, the legislature materially and fundamentally changed the way K-12 is funded in this state.

**Fact:** 282 Kan. at 17-18 — S.B. 549 BSAPP schedule and three-year totals (figures as printed)

> In addition, S.B. 549 increases the BSAPP from $4,257 to $4,316 in 2006-07; to $4,374 in 2007-08; and to $4,433 in 2008-09. That amounts to an increase of $101.25 million over the 3 years, and $183.75 million since January 3, 2005. The low enrollment weighting adjustment was lowered to 1,637 pupils in 2006-07 and 1,622 pupils in 2007-08 and 2008-09. The high enrollment weighting (formerly the correlation weighting) threshold was lowered to correspond to the changes in the low enrollment weighting, resulting in $18.5 million over the 3-year period. At-risk weighting was increased to 0.278 for 2006-07, 0.378 for 2007-08, and 0.456 for 2008-09, resulting in an estimated 3-year cumulative increase of $152.55 million. The 3-year total for high-density at-risk is $29.6 million. Bilingual weighting remained unchanged at .395 (based upon the number of student contact hours in a bilingual program). Special education excess costs reimbursement is set at 92 percent, totaling an estimated $80.3 million over 3 years, and $111.5 million since January 3,2005. S.B. 549 provides an estimated total funding increase of $466.2 million. The total increase in funding since January 3, 2005, is an estimated $755.6 million.

**Fact:** 282 Kan. at 18-19 — Scope of the court's review: only compliance with prior orders; S.B. 549 "must wait for another day"

> we agree that this court is an appellate court and not a fact-finding court. The constitutionality of S.B. 549 is not before this court. It is new legislation and, if challenged, its constitutionality must be litigated in a new action filed in the district court. We have already made the determination that the school finance formula which was before this court in Montoy II was unconstitutional. The school finance system we review today is not the system we reviewed in Montoy II or Montoy III. The sole issue now before this court is whether the legislation passed in 2005 and S.B. 549 comply with the previous orders of this court. If they do then our inquiry ends and this case must be dismissed. A constitutional challenge of S.B. 549 must wait for another day.

**Fact:** 282 Kan. at 22 — Equity does not require equal funding

> Equity does not require the legislature to provide equal funding for each student or school district. In Montoy II, we rejected the plaintiffs’ claim that the school finance act violated the Equal Protection Clause of the United States and Kansas Constitutions. What is required is an equitable and fair distribution of the funding to provide an opportunity for eveiy student to obtain a suitable education.

**Fact:** 282 Kan. at 22 — Estimated increase through 2008-09 (figure as printed)

> S.B. 549 and the 2005 amendments together provide an estimated annual increased funding by the 2008-09 school year of $755.6 million over that provided in 2004-05.

**Fact:** 282 Kan. at 21 — LPA cost study is legislative history, not evidence

> Accordingly, we may consider the LPA cost study as part of the legislative history of S.B. 549 in determining legislative intent as it is relevant to the question whether the legislature has complied with our orders in this case. That does not mean, however, that we may consider the findings and conclusions in the report as substantial competent evidence of the actual and necessary costs of providing a suitable education.

**Fact:** 282 Kan. at 24 — Legislature not bound by the studies but cannot ignore the LPA study

> The legislature is not bound to adopt, as suitable funding, the “actual costs” as determined by the A&M and LPA studies. On the other hand, the legislature cannot ignore the LPA study as it did the A&M study.

**Fact:** 282 Kan. at 24-25 — Substantial compliance with prior orders (figure as printed)

> We are mindful of the fact that the funding of public education is extraordinarily complex, just as we are mindful of the realities of the legislative process. We conclude that the legislature’s efforts in 2005 and in 2006 S.B. 549 constitute substantial compliance with our prior orders, through which it will have provided by 2008-09 at least 755.6 million additional dollars to the education of the State’s most precious asset — our children.

**Fact:** 282 Kan. at 25 — The formula at issue "no longer exists"

> As previously noted, in response to our orders, the legislature has amended the school finance formula three times. The most recent changes made in S.B. 549 have now so fundamentally altered the school funding formula that the school finance formula that was at issue in this case no longer exists. It has been replaced with a fundamentally different funding scheme for which there are no facts and figures in the record from which we could determine how it will operate over the next 3 years.

**Fact:** 282 Kan. at 26 — Why no remand: second reason, three-year plan

> Second, S.B. 549 is a 3-year plan; thus, it may take some time before the full financial impact of this new legislation is known, a factor which would be important in any consideration of whether it provides constitutionally suitable funding. Indeed, as the Board’s attorney pointed out at oral argument, we do not even know at this time how districts used tire funding increase provided by the 2005 amendments.

**Fact:** 282 Kan. at 26-27 — Disposition: prior orders reaffirmed; stays lifted; appeal dismissed and remanded for dismissal

> The previous orders of this court affirming the judgment of the district court in part and reversing in part are reaffirmed in this opinion. We lift the stays imposed on the cost-of-living weighting and the extraordinary declining enrollment-joint Committee on State Building Construction Provision. We dismiss this appeal and remand to the district court with directions to dismiss the pending case.

**Fact:** 282 Kan. at 27 — Participation

> Nuss, J., not participating.

**Fact:** 282 Kan. at 27 — Concurrence (Rosen, J.): fundamental right to education

> Every child in Kansas has a fundamental right to an education guaranteed by the Kansas Constitution.

**Fact:** 282 Kan. at 33 — Concurrence in part and dissent in part (Beier, J.): would retain jurisdiction and remand

> I respectfully dissent from the majority’s decision to dismiss this action, leaving for another day in a future lawsuit the determination of whether S.B. 549 meets the standard of Article 6, § 6 of the Kansas Constitution.

**Fact:** 282 Kan. at 35 — Joined by Luckert, J.

> Luckert, J., joins in the foregoing concurring and dissenting opinion.

### C9. Gannon v. State, 298 Kan. 1107, 319 P.3d 1196 (2014) (Gannon I), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam; Beier, J., not participating; Stutzman, District Judge, assigned)
- Date: March 7, 2014 (HCAP "Opinion filed March 7, 2014")
- URL: https://static.case.law/kan/298/html/1107-01.html
- Accessed: 2026-12-19
- File: gannon-i-298-kan-1107-2014.txt
- Note: HCAP metadata: https://static.case.law/kan/298/CasesMetadata.json. Docket No. 109,335. The court states its own page for the equity test as 1175 in Gannon II and V and as 1174 in Gannon III; HCAP places it at 1175 (see Not found / conflicts).

**Fact:** 298 Kan. at 1110 — Nature of the case and statutes at issue

> that concerns Article 6 of the Kansas Constitution as well as various Kansas educational statutes. They include K.S.A. 72-6405 et seq. (School District Finance and Quality Performance Act or SDFQPA) and K.S.A. 72-8801 et seq. (capital outlay levy).

**Fact:** 298 Kan. at 1110 — Panel holdings on appeal

> The defendant, the State of Kansas (appellant/cross-appellee), appeals from various holdings by a three-judge district court panel. The panel’s holdings included a determination that the State violated Article 6 when the legislature underfunded K-12 public education between fiscal years 2009 and 2012, as well as a related determination that the legislature failed to consider the actual costs of providing a constitutionally required education before making its funding decisions. Its holdings also concluded that additional constitutional violations occurred because the legislature either withheld or reduced certain funding to which school districts were statutorily entitled. The panel enjoined the State from taking certain actions regarding school finance legislation.

**Fact:** 298 Kan. at 1111 — Summary of holdings: standing, justiciability, adequacy standard

> At the outset, we hold the panel correctly ruled the individual plaintiffs do not have standing to bring any claims, and the plaintiff school districts do not have standing to bring their equal protection and due process claims. As for the districts’ claims arising under Article 6 of the Kansas Constitution, we hold those claims are jus-ticiable because they are not political questions. But we also hold the panel did not apply the correct constitutional standard in determining the State violated the Article 6 requirement of adequacy in public education. So we remand that issue to the panel to apply the standard articulated in this opinion and to make additional findings.

**Fact:** 298 Kan. at 1111 — Summary of holdings: capital outlay and supplemental general state aid

> As for the capital outlay funding claims, we hold the panel correctly ruled that the State created unconstitutional, wealth-based disparities by withholding all capital outlay state aid payments to which certain school districts were otherwise entitled under K.S.A. 2012 Supp. 72-8814(c). We additionally hold the panel correctly refused to order payment of capital outlay state aid to which districts were otherwise entitled for fiscal year 2010. We further hold that the panel correctly ruled that the State created unconstitutional, wealth-based disparities by prorating the supplemental general state aid payments to which certain districts were entitled under K.S.A. 2012 Supp. 72-6434 for their local option budgets. Finally, we hold the panel correctly ruled that the plaintiffs are not entitled to attorney fees.

**Fact:** 298 Kan. at 1111 — Remand for equity enforcement and adequacy

> Accordingly, we remand for the panel to enforce the affirmed rulings on equity and to fashion appropriate remedies. We also remand for the panel to apply the correct constitutional standard to plaintiffs’ claims arising under Article 6

**Fact:** 298 Kan. at 1112 — SDFQPA mechanics: BSAPP, weightings, state financial aid

> The SDFQPA establishes the formula and mechanism through which most funds for K-12 public education are obtained by Kansas school districts. The formula provides a fixed amount of funding for each student through “base state aid per pupil,” also known as BSAPP. A district’s full-time equivalent enrollment is adjusted by adding various weightings based on the recognition that the needs of some students require more resources for their education than others. Once a school district’s enrollment is adjusted per the weightings, that figure is multiplied by the BSAPP. The resulting product is the amount of state financial aid to which tire school district is entitled.

**Fact:** 298 Kan. at 1112 — Local effort, remittance of excess, general state aid

> Funding for the BSAPP is derived from two sources: local effort and state financial aid. The majority of school districts’ local effort consists of property tax funds, as each district is statutorily required to impose a mill levy upon taxable tangible property in its territory. Because property values vary widely throughout the state, the amount of money each district can raise by the required mill levy also varies widely. So the State provides additional funds to less wealthy districts through “general state aid.

**Fact:** 298 Kan. at 1113 — LOB and capital outlay mill levies and equalization aid

> First, a local school board can impose an additional mill levy on property in its district to fund a local option budget (LOB) to augment the funds that are distributed through the BSAPP. After application of a statutory formula, in order to account for differences in property wealth among the districts, the less wealthy ones may also qualify for, and receive from the state, “supplemental general state aid.” Second, a local board can also impose an additional mill levy on property in its district to fund capital outlay expenses such as purchasing certain equipment. Although not part of the SDFQPA, the capital outlay mechanism, like the LOB’s, also accounts for differences in districts’ property wealth. After application of a statutory formula, the less wealthy districts may also qualify for, and receive from the state, “school district capital outlay state aid.

**Fact:** 298 Kan. at 1113 — Montoy decisions as the origin of the formula

> The basic funding formula under the SDFQPA now in effect was essentially enacted in response to our holdings in a series of cases arising from litigation in Montoy v. State. These are: Montoy v. State, 275 Kan. 145, 62 P.3d 228 (2003) (Montoy I); Montoy v. State, 278 Kan. 769, 120 P.3d 306 (2005) (Montoy II); Montoy v. State, 279 Kan. 817, 112 P.3d 923 (2005) (Montoy III); and Montoy v. State, 282 Kan. 9, 138 P.3d 755 (2006) (Montoy IV).

**Fact:** 298 Kan. at 1114 — Legislative response 2005 to 2006 and dismissal of Montoy

> The legislature timely revised the school finance formula during its 2005 session. But on June 3, 2005, we held its amendments fell short of compliance with our previous decision, so we retained jurisdiction to review further legislative action. Montoy III, 279 Kan. at 845-47. During a special session called later that month, the legislature timely amended the formula and provided a funding increase totaling $289 million for the 2005-06 school year. After our review of the legislation, we issued an order on July 8 that held the State had complied with Montoy III “ 'for interim purposes.’ ” Montoy IV, 282 Kan. at 15. We again retained jurisdiction to review additional action by the 2006 legislature. During the legislature’s 2006 regular session, it provided for an estimated total funding increase of $466.2 million over 3 years for K-12 education, making a total increase since January 3, 2005, of an estimated $755.6 million. See Montoy IV, 282 Kan. at 18. Included in its increases was a raise of the BSAPP from $4,257 to $4,316 for fiscal year 2007; to $4,374 for fiscal year 2008; and to $4,433 for fiscal year 2009. See Montoy IV, 282 Kan. at 17. The legislature again modified the funding formula. After our review of tire legislation, we concluded the State had responded by substantially complying with our previous decisions—and we dismissed the Montoy litigation. See Montoy IV, 282 Kan. at 22-23, 26-27.

**Fact:** 298 Kan. at 1114 — Cuts after 2009 (BSAPP and aid, figures as printed)

> In the wake of a national economic recession, the 2009 legislature began reducing education funding. The BSAPP appropriation was reduced from the 2006 legislature’s statutorily specified amount of $4,433 to $4,400 in fiscal year 2009.' And although the 2009 legislature had initially established BSAPP at $4,492 for fiscal year 2010 and beyond, the appropriation for fiscal year 2010 was reduced to $4,012. Additionally, the legislature began to withhold qualifying districts’ funding entitlements to capital outlay aid and began to prorate, i.e., reduce, the qualifying districts’ funding entitlements to supplemental general state aid.

**Fact:** 298 Kan. at 1115 — Cuts through fiscal 2012 (figure as printed)

> By fiscal year 2012, the legislature essentially had reduced BSAPP to $3,780, while cuts to BSAPP in fiscal years 2009 to 2012 totaled more than $511 million.

**Fact:** 298 Kan. at 1115 — Notice of claims and filing of Gannon

> On June 17, 2010, the plaintiffs submitted a notice of claims to the State as required by K.S.A. 2009 Supp. 72-64b02 and filed suit in Shawnee County District Court the following November. Two days later a three-judge panel was appointed pursuant to K.S.A. 2009 Supp. 72-64b03, and the panel eventually established venue in Shawnee County.

**Fact:** 298 Kan. at 1117 — Panel held State violated Art. 6 sec. 6(b); capital outlay and supplemental aid holdings

> The panel generally held that the State had violated Article 6, Section 6(b) by failing to provide suitable funding for education. More specifically, for plaintiffs’ capital outlay claims the panel held that via K.S.A. 2012 Supp. 72-8814(c) the legislature’s elimination of capital outlay state aid payments beginning in fiscal year 2010 created unconstitutional, wealth-based disparities among districts. And because the State failed to provide any such aid to districts with lower property wealth, the panel further held that K.S.A. 72-8801 et seq.—the act authorizing all districts to assess capital outlay mill levies—was unconstitutional and therefore inoperable.

**Fact:** 298 Kan. at 1197 — Individual plaintiffs lacked standing

> We affirm the panel’s dismissal of all of the individual plaintiffs’ claims and the plaintiff school districts’ equal protection and due process claims for lack of standing.

**Fact:** 298 Kan. at 1197 — Claims under Art. 6 are justiciable, not political questions

> We further affirm the panel’s implicit ruling that the plaintiff school districts’ claims under Article 6 of the Kansas Constitution are justiciable because they are not political questions.

**Fact:** 298 Kan. at 1163 — Article 6 has at least two components: adequacy and equity

> We have consistently held that Article 6 of the Kansas Constitution contains at least two components: adequacy and equity. Montoy II, 278 Kan. at 774-75; see U.S.D. No. 229, 256 Kan. at 258. We first address adequacy.

**Fact:** 298 Kan. at 1164 — Rose capacities quoted

> [A]n efficient system of education must have as its goal to provide each and every child with at least the seven following capacities: (i) sufficient oral and written communication skills to enable students to function in a complex and rapidly changing civilization; (ii) sufficient knowledge of economic, social, and political systems to enable the student to make informed choices; (iii) sufficient understanding of governmental processes to enable the student to understand the issues that affect his or her community, state, and nation; (iv) sufficient self-knowledge and knowledge of his or her mental and physical wellness; (v) sufficient grounding in the arts to enable each student to appreciate his or her cultural and historical heritage; (vi) sufficient training or preparation for advanced training in either academic or vocational fields so as to enable each child to choose and pursue life work intelligently; and (vii) sufficient levels of academic or vocational sldlls to enable public school students to compete favorably with their counterparts in surrounding states, in academics or in the job market.” 790 S.W.2d at 212.

**Fact:** 298 Kan. at 1170 — Court adopts the Rose standards as minimum standards

> Although we have approvingly discussed Rose in several prior decisions, beginning with U.S.D. No. 229 in 1994, we have never expressly adopted the Rose court’s articulated standards like other supreme courts. We do so now—for the education adequacy requirement we have held is contained in Article 6 of the Kansas Constitution. And like the Rose court, we consider them minimal standards.

**Fact:** 298 Kan. at 1170 — ADEQUACY TEST: structure and implementation, reasonably calculated

> With our adoption of Rose, we now clarify what Article 6 of our constitution requires. We hold its adequacy component is met when tire public education financing system provided by the legislature for grades K-12—through structure and implementation— is reasonably calculated to have all Kansas public education students meet or exceed the standards set out in Rose and presently codified in K.S.A. 2013 Supp. 72-1127.

**Fact:** 298 Kan. at 1170 — Actual costs are a factor, not the test

> This test necessarily rejects a legislature’s failure to consider actual costs as the litmus test for adjudging compliance with die mandates of Article 6. For example, even if a legislature had not considered actual costs, a constitutionally adequate education nevertheless could have been provided—albeit perhaps accidentally or for worthy non-cost-based reasons. And actual costs from studies are more akin to estimates than the certainties the panel suggested. Nevertheless, actual costs remain a valid factor to be considered during application of our test for determining constitutional adequacy under Article 6.

**Fact:** 298 Kan. at 1169 — Montoy focus on cost estimates arose from the remedial setting

> But the strength of these initial statements was later diluted by our primary focus on cost estimates—a focus that evolved in the Mon-toy litigation because of how the issues were presented to us by the district court and due to the remedial nature of some of our decisions.

**Fact:** 298 Kan. at 1171 — Remand for adequacy findings under the Rose test

> Because the panel understandably did not apply our Rose-based test when it extended Montoy to exclusively focus on cost estimates, the panel made no findings arising from that test that we may review. So we must remand for the panel to make an adequacy determination, complete with findings, after applying the test to the facts.

**Fact:** 298 Kan. at 1172 — Total spending is not the touchstone; test does not require the optimal system

> In short, the panel should apply the Rose-based test articulated in this opinion for adequacy in school finance to the evidence it deems relevant to its analysis, recognizing the test does not require the legislature to provide the optimal system. See U.S.D. No. 229, 256 Kan. at 254 (issue is whether SDFQPA satisfies the constitution by providing suitable financing, not whether level of finance is optimal or the best policy). While the wisdom of the legislature’s policy choices in allocating financial resources is not relevant to this analysis, the panel can consider how those choices impact the State’s ability to meet the Rose factors. Ultimately, the panel must assess whether the public education financing system provided by the legislature for grades K-12—through structure and implementation—is reasonably calculated to have all Kansas public education students meet or exceed the standards set out in Rose and as presently codified in K.S.A. 2013 Supp. 72-1127.

**Fact:** 298 Kan. at 1173 — Equity: court has not previously defined the term; equity is not equality

> While this court has often spoken of the requirement of equity in this area, it has not clearly defined tire term. Perhaps our clearest guidance came in Montoy IV

**Fact:** 298 Kan. at 1174 — Edgewood I quoted: tax effort and equal access

> There must be a direct and close correlation between a district’s tax effort and the educational resources available to it; in other words, districts must have substantially equal access to similar revenues per pupil at similar levels of tax effort.

**Fact:** 298 Kan. at 1174 — Court agrees with the Texas principle; Art. 6 sec. 6(b) and tuition

> Based upon our caselaw set forth above, we agree with the principles expressed by the Texas Supreme Court. Education in Kansas is not restricted to that upper stratum of society able to afford it.

**Fact:** 298 Kan. at 1175 — EQUITY TEST

> Our test for equity in K-12 public education finance is clarified and succinctly stated as follows: School districts must have reasonably equal access to substantially similar educational opportunity through similar tax effort. Simply put, equity need not meet precise equality standards.

**Fact:** 298 Kan. at 1180 — Disparities must be unreasonable, not zero-tolerance

> But wealth-based disparities should not be measured against such mathematically precise standards. Cf. Montoy IV, 282 Kan. at 22 (“Equity does not require the legislature to provide equal funding for each student or school district.”). To violate Article 6, the disparities instead must be unreasonable when measured by our test: School districts must have reasonably equal access to substantially similar educational opportunity through similar tax effort.

**Fact:** 298 Kan. at 1181 — Capital outlay: withholding all equalization aid fails the equity test

> Nevertheless, we readily conclude the inequity resulting from the withholding of all the capital outlay equalization funding fails our test, i.e., nonpayment creates—or perhaps returns the qualifying districts to—an unreasonable, wealth-based inequity.

**Fact:** 298 Kan. at 1178-1181 — Capital outlay: K.S.A. 72-8814(c) held unconstitutional as operated

> More specifically, the legislature originally enacted K.S.A. 2005 Supp. 72-8814 in an attempt to address the differences in property wealth among school districts and their resultant ability to raise revenue. While per K.S.A. 2013 Supp. 72-8801 each board of education may assess a capital outlay tax levy of 8 mills upon taxable tangible property in its district, disparity results because property values subject to those levies vaiy among districts. As an example of such disparity, the panel observed the extreme differences between the school districts in Galena, U.S.D. No. 499, and Burlington, U.S.D. No. 244. Both are similar in size— about 800 students—but at opposite ends of the spectrum for assessed property value. The panel found that one mill raises approximately $18,000 to $19,000 in Galena and approximately $350,000 to $400,000 in Burlington. Not surprisingly, the “school district capital outlay state aid” described and computed in K.S.A. 2013 Supp. 72-8814 is commonly known in Kansas education circles—and repeatedly referred to by the parties and the panel—as capital outlay equalization payments. If there was no equalization to be performed, i.e., no inequality or inequity to be solved, the legislature’s passage of K.S.A. 2005 Supp. 72-8814 would have been meaningless'—a result we assume the legislature did not intend. See Hawley v. Kansas Dept. of Agriculture, 281 Kan. 603, 631, 132 P.3d 870 (2006). According to a Kansas Department of Education spreadsheet in the record, qualifying districts had received equalization payments in fiscal year 2009 of approximately $22 million. Then beginning in fiscal year 2010 the legislature decided to eliminate its solution to this inequality by stopping all equalization payments. While the payments stopped, the panel found the needs they had been designed to address had not: “We have no evidence that the needs intended by these character of payments [capital outlay state aid] abated suddenly in [fiscal year] 2010 and thereafter. Common sense says they would be ongoing.” Addressing the State’s specific argument, we conclude the panel drew a reasonable inference of ongoing need from these facts in evidence: Millions of dollars of equalization payments historically made to address need abruptly stopped for all qualifying districts. See Unruh v. Purina Mills, 289 Kan. at 1195-96 (appellate court must accept as true the evidence and all the reasonable inferences drawn from the evidence which support the district court’s findings). Once payments have stopped, it logically follows that the inequity the equalization aid was originally designed to cure remains present—when, as here, there is no evidence of record demonstrating that the inequity or inequality disappeared on its own. And the State points us to nothing in the record to demonstrate the problem was cured by other means. Second, impliedly contained in the panel’s finding of past, and ongoing, capital outlay aid need, and its repeated identification of the past and future problem-solving payments as “equalization payments,” is a finding of past, and ongoing, unequal educational opportunity. See Cason v. Geis Irrigation Co., 211 Kan. 406, 412, 507 P.2d 295 (1973) (“A general finding of fact by the district court raises a presumption that it found all facts necessaiy to sustain and support the judgment rendered.”). This is borne out by the panel’s acknowledgment of the vast disparities in assessed property values between the similarly sized Galena and Burlington school districts—and of the loss of $4.3 million to plaintiff Wichita school district in fiscal year 2012 alone for possible purchase of computers and other equipment. In short, we find the panel findings are supported by substantial competent evidence. See Unruh, 289 Kan. at 1195 (in determining whether substantial competent evidence supports the district court findings, appellate court disregards any conflicting evidence or other inferences that might be drawn from the evidence). In addressing equity, the panel had strongly denounced wealth-based disparities in education funding, remarking that “[tjhroughout the litigation history concerning school finance in Kansas, wealth based disparities have been seen as an anathema, one to be condemned and disapproved . ...” Its language choice suggested a “zero tolerance” for any wealth-based disparity, i.e., perhaps requiring the same or higher standard under equal protection law that we rejected in prior school finance decisions. See Montoy IV, 282 Kan. at 22 (“In Montoy II, we rejected the plaintiffs’ claim that the school finance act violated the Equal Protection Clause of the United States and Kansas Constitutions.”). But wealth-based disparities should not be measured against such mathematically precise standards. Cf. Montoy IV, 282 Kan. at 22 (“Equity does not require the legislature to provide equal funding for each student or school district.”). To violate Article 6, the disparities instead must be unreasonable when measured by our test: School districts must have reasonably equal access to substantially similar educational opportunity through similar tax effort. Nevertheless, we readily conclude the inequity resulting from the withholding of all the capital outlay equalization funding fails our test, i.e., nonpayment creates—or perhaps returns the qualifying districts to—an unreasonable, wealth-based inequity. We would reach the same conclusion applying the principles of equity underlying our decision in Montoy II. See, e.g., Montoy III, 279 Kan. at 838 (Because the capital outlay provision “is based on local property tax authority, the amount of revenue a district can raise is tied to property value and median family income; thus the failure to provide any equalization to those districts unable to access this funding perpetuates the inequities produced by this component.”). Simply put, we agree with the panel’s conclusion. More specifically, the legislature’s withholding of all capital outlay equalization payments since fiscal year 2010 renders the operation of 72-8814(c) unconstitutional—whether done by appropriations bill or the provisions of the statute itself, i.e., “no transfers shall be made from the state general fund to the school district capital outlay state aid fund during the fiscal years ending June 30, 2013, June 30, 2014, June 30, 2015, or June 30, 2016.” K.S.A. 2013 Supp. 72-8814(c).

**Fact:** 298 Kan. at 1187 — Supplemental general state aid: proration (Galena example, figures as printed)

> Galena has one of the lowest assessed valuations per pupil in the state, so most of its LOB funding comes from supplemental general state aid. By contrast, Burlington has one of the highest assessed valuations per pupil in the State, and it receives no such supplemental aid. According to the record on appeal, in fiscal year 2012 Galena’s adopted LOB was $1,500,000. With full supplemental general state aid, it was entitled to receive equalization payments of $1,241,550, leaving $258,450 to be provided by its local tax levies. But when its entitlement was prorated to 86.1%, it lost $172,576 in supplemental payments which, when added to the $258,450, increased its local responsibility to $431,026. To cover this shortfall, Galena needed to raise its local property taxes by about 12 mills, bringing its total local responsibility under the LOB to about 30 mills. Or it needed to cut its budget.

**Fact:** 298 Kan. at 1187 — Supplemental general state aid: Burlington comparison

> By contrast, per the testimony of Dale Dennis and exhibits in the record, that same year Burlington’s adopted LOB was $2,117,246. While this was nearly twice as much as Galena’s, Burlington’s total local responsibility was only about 6 mills. And the legislature’s decision to prorate supplemental general state aid had no impact on Burlington.

**Fact:** 298 Kan. at 1188 — Supplemental general state aid: proration produced an unreasonable disparity

> Nevertheless, after applying our test we conclude that the level of wealth-based disparity inherent in the LOB equalizing mechanism became an unreasonably disparate level due to the pro-ration of supplemental general state aid beginning i fiscal year 2010.

**Fact:** 298 Kan. at 1197 — Holding: failure of equity; statutes held to fail (72-8814(c) and 72-6434 proration)

> We further affirm the panel’s implicit ruling that the plaintiff school districts’ claims under Article 6 of the Kansas Constitution are justiciable because they are not political questions. We further affirm the panel’s denial of plaintiffs’ claims for payment of capital outlay state aid to which districts were otherwise entitled for fiscal year 2010. We additionally affirm the panel’s denial of plaintiffs’ claims for attorney fees. We further affirm the panel’s rulings that the State failed to meet its duly to provide equity in public education as required under Article 6 of the Kansas Constitution. More specifically, we affirm the panel’s holding that the State established unreasonable, wealth-based disparities by (1) withholding all capital outlay state aid payments to which certain school districts were otherwise entitled under K.S.A. 2012 Supp. 72-8814(c) and (2) prorating all supplemental general state aid payments to which certain districts were entitled under K.S.A. 2012 Supp. 72-6434 for their local option budgets.

**Fact:** 298 Kan. at 1198 — Remand: remedy dates and guidance for capital outlay (July 1, 2014)

> 1. As to capital outlay: a. If by July 1, 2014, the legislature fully funds the capital outlay provision as contemplated in K.S.A. 2013 Supp. 72-8814, the panel need not take any additional action on this issue. b. If by July 1, 2014, the legislature acts to cure—whether by statutory amendment, less than full restoration of funding to prior levels, or otherwise—the panel must apply our test to determine whether that legislative action cures the inequities it found and which we have affirmed. More specifically, the panel must assess whether the capital outlay state aid—through structure and implementation—then gives school districts reasonably equal access to substantially similar educational opportunity through similar tax effort. If the legislative cure fails this test, the panel should enjoin its operation and enter such orders as the panel deems appropriate. c. If by July 1, 2014, the legislature takes no curative action, the panel shall declare null and void that portion of K.S.A. 2013 Supp. 72-8814(c) prohibiting transfers from tire state general fund to the school district capital outlay state aid fund. This will enable the funds envisioned by the statutory scheme to be available to school districts as intended. d. Ultimately, the panel must ensure the inequities in the present operation of the capital outlay statutes, K.S.A. 72-8801 et seq., are cured.

**Fact:** 298 Kan. at 1198-1199 — Remand: remedy dates and guidance for LOB and supplemental general state aid (July 1, 2014)

> 2. As to the local option budget and supplemental general state aid: a. If by July 1, 2014, tire legislature fully funds the supplemental general state aid provision as contemplated in the existing SDFQPA, K.S.A. 72-6405 et seq., without pro- ration, the panel need not take any additional action on this issue. b. If by July 1, 2014, the legislature acts to cure—whether by statutory amendment, less than full restoration of funding to prior levels, or otherwise—the panel must apply our test to determine whether such action cures the inequities it found and which findings we have affirmed. If the panel then determines those inequities are not cured, it should enjoin operation of the local option budget funding mechanism, K.S.A. 2013 Supp. 72-6433 and 72-6434, or enter such other orders as it deems appropriate. c. If by July 1, 2014, the legislature takes no curative action, the panel should enjoin operation of the local option budget funding mechanism, K.S.A. 2013 Supp. 72-6433 and 72-6434, or enter such other orders as it deems appropriate. d. Ultimately, the panel must ensure the inequities in the present operation of the local option budget and supplemental general state aid statutes are cured.

**Fact:** 298 Kan. at 1199 — Adequacy and equity distinct but not isolated; remand on adequacy

> Although adequacy and equity are distinct components of Article 6, they do not exist in isolation from each other. So curing of the equity infirmities may influence the panel’s assessment of the adequacy of the overall education funding system.

**Fact:** 298 Kan. at 1200 — Participation

> Beier, J., not participating. David L. Stutzman, District Judge, assigned.

### C10. Gannon v. State, 303 Kan. 682, 368 P.3d 1024 (2016) (Gannon II), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam; Johnson, J., concurring in part and dissenting in part)
- Date: February 11, 2016 (HCAP "Opinion filed February 11, 2016")
- URL: https://static.case.law/kan/303/html/0682-01.html
- Accessed: 2026-12-19
- File: gannon-ii-303-kan-682-2016.txt
- Note: HCAP metadata: https://static.case.law/kan/303/CasesMetadata.json. Docket No. 113,267.

**Fact:** 303 Kan. at 684 — Adequacy and equity requirements confirmed

> This is a school finance case concerning Article 6 of the Kansas Constitution, which imposes a duly on the legislature to “make suitable provision for finance of the educational interests of the state.” Kan. Const. art. 6, § 6(b). In Gannon v. State, 298 Kan. 1107, 1163, 319 P.3d 1196 (2014) (Gannon I), we confirmed that Article 6 contains both adequacy and equity requirements. It necessitates that the legislature provide enough funds to ensure public school students receive a constitutionally adequate education and that the funds’ distribution does not result in unreasonable wealth-based disparities among districts.

**Fact:** 303 Kan. at 684 — Panel held the State had not complied with Gannon I on equity

> Paramount among them is a holding the State failed to comply with our directive on equity articulated in that March 7, 2014, opinion. There we affirmed the panel’s 2013 holding that the State had failed to meet the constitutional equity requirement when it eliminated capital outlay state aid payments and prorated supplemental general state aid payments—to which school districts were statutorily entitled—beginning in fiscal year 2010. 298 Kan. at 1175, 1182. And we ordered the panel to ensure these inequities were cured on remand after it applied our more clearly defined equity standard. 298 Kan. at 1198-99.

**Fact:** 303 Kan. at 685 — Panel reversed itself after the 2015 legislation

> But the panel retracted its determination after the 2015 legislature amended those funding formulas for fiscal year 2015 (that had begun July 1, 2014) and repealed the existing school funding system, i.e., the School District Finance and Quality Performance Act (SDFQPA)—including the 2015 revised aid formulas—for fiscal years 2016 (beginning July 1, 2015) and 2017 (beginning July 1, 2016).

**Fact:** 303 Kan. at 685 — 2015 reductions to aid entitlements (figure as printed)

> For fiscal year 2015, the 2015 legislature s amended aid formulas resulted in approximately $54 million of reductions to these statutory entitlements.

**Fact:** 303 Kan. at 685 — Funding frozen under the repeal

> With the repeal of the amended formulas for fiscal years 2016 and 2017, funding for both types of aid simply was frozen at the reduced 2015 amounts.

**Fact:** 303 Kan. at 685-686 — Holdings listed

> We reorganize the parties’ arguments and hold: 1. The panel unnecessarily ordered the State officials to be joined as parties. Accordingly, Estes and Clark are dismissed in their official capacities and Estes is dismissed in his personal capacity. 2. The panel had the authority to review the law changing the entitlements for fiscal years 2016 and 2017. 3. The panel properly concluded the State failed to cure the inequities affirmed to exist in Gannon I. 4. The Plaintiffs are not entitled to attorney fees. 5. The panel’s remedy was premature, and we decline to enforce it.

**Fact:** 303 Kan. at 694 — CLASS replaced the SDFQPA with block grants

> For fiscal years 2016 and 2017, S.B. 7 repealed the more than 20-year-old SDFQPA and replaced it with a block grant system, which essentially froze for 2 more years all school funding provided by the State at fiscal year 2015 levels. This new funding system is known as the Classroom Learning Assuring Student Success Act, or CLASS.

**Fact:** 303 Kan. at 690 — Supplemental general state aid appropriation (figures as printed)

> For supplemental general state aid, the 2014 legislature appropriated an additional $109,265,000 for fiscal year 2015 to supplement the $339,212,000 that already had been appropriated for that purpose. L. 2014, ch. 93, sec. 7(a); L. 2013, ch. 136, sec. 144(a).

**Fact:** 303 Kan. at 689 — Summary of the Gannon I adequacy and equity holdings

> In affirming that Article 6 contains an equity component, we upheld the panel’s equity ruling. 298 Kan. at 1175-89. En route to that holding, we more clearly defined the test for evaluating equity under Article 6: “School districts must have reasonably equal access to substantially similar educational opportunity through similar tax effort.” 298 Kan. at 1175. We then remanded the case to the panel to “enforce these affirmed equity rulings” and ultimately ensure the inequities were cured. 298 Kan. at 1198-99.

**Fact:** 303 Kan. at 696 — Panel's ruling on S.B. 7

> Ultimately, the panel held that S.B. 7 failed to meet both the equity and adequacy requirements of Article 6 of the Kansas Constitution.

**Fact:** 303 Kan. at 717 — Capital outlay: State failed to show cure

> As our analysis shows, the State has been unable to provide evidence sufficient to show compliance with our Gannon I equity order for capital outlay.

**Fact:** 303 Kan. at 707 — Equity holding: inequities from Gannon I not cured

> We hold that the panel properly applied our test and affirm its holding that the inequities found to exist in Gannon I have not yet been cured.

**Fact:** 303 Kan. at 726 — Supplemental general state aid: State failed its burden

> Accordingly, we conclude the State failed to carry its burden to show its alterations to the supplemental general state aid formula cured the unconstitutional wealth-based disparity previously affirmed to exist in Gannon I. See Montoy v. State, 279 Kan. 817, 820, 112 P.3d 923 (2005) (Montoy III) (State carries burden in remedy phase).

**Fact:** 303 Kan. at 728 — Supplemental general state aid: widened the gap

> We hold the State has failed to carry its burden in the remedial phase to show that it has cured the inequities affirmed to exist in Gannon I involving supplemental general state aid. Stated another way, it did not show that the districts had reasonably equal access to substantially similar educational opportunity through similar tax effort in fiscal year 2015.

**Fact:** 303 Kan. at 741 — Remedy: panel orders not affirmed; stay of June 30, 2015 remains

> But, while we are affirming the panel’s holdings by declaring that S.B. 7 fails to cure the inequities affirmed to exist in Gannon I, a majority of the court agrees with the State that the legislature should be given another, albeit shortened, opportunity to develop a constitutional school funding system. Accordingly, in anticipation of legislative action which will likely moot our enforcement of the panel’s specific equity orders, we decline to affirm those orders or address the parties’ specific arguments as to their propriety. See Gannon v. State, 298 Kan. 1107, 1157, 319 P.3d 1196 (2014) (Gannon 1) (because court declined to adopt panel’s remedy, ño need to address State’s argument that remedy violated separation of powers doctrine). We also decline to issue any ruling on the panel’s declaratory judgment regarding adequacy since that issue is not before us at this time. Consequendy, our order of June 30, 2015, staying the panel’s order remains in effect until further determination by this court.

**Fact:** 303 Kan. at 741 — Mandate stayed to give the legislature a second opportunity

> We also stay the issuance of today’s mandate to give the legislature a second, and substantial, opportunity to craft a constitutionally suitable solution and minimize the threat of disruptions in funding for education.

**Fact:** 303 Kan. at 743 — What the legislature may do; "showing its work"

> With this backdrop established, we repeat that during this additional time accorded the 2016 legislature, constitutional infirmities “can be cured in a variety of ways.—at the choice of the legislature.” 298 Kan. at 1181, 1188-89. One obvious way the legislature could comply with Article 6 would be to revive the relevant portions of the previous school funding system and fully fund them within the current block grant system. See 298 Kan. at 1198 (if by July 1, 2014, the legislature had fully funded the capital outlay and the supplmental general state aid provisions—without proration—the panel need not have taken any enforcement action). The legislature’s voluntary revival of these statutory provisions and funding consistent with them is certainly not the only path to compliance. But if the legislature rejects this solution, any other funding system it enacts must be demonstrated to be capable of meeting the equity requirements of Article 6—while not running afoul of the adequacy requirement.

**Fact:** 303 Kan. at 743 — Deadline: end of fiscal year 2016 (June 30)

> In short, if by the close of fiscal year 2016, ending June 30, the State is unable to satisfactorily demonstrate to this court that the legislature has complied with the will of the people as expressed in Article 6 of their constitution through additional remedial legislation or otherwise, then a lifting of the stay of todays mandate will mean no constitutionally valid school finance system exists through which funds for fiscal year 2017 can lawfully be raised, distributed, or spent.

**Fact:** 303 Kan. at 744 — Schools unable to operate without an equitable system

> Without a constitutionally equitable school finance system, the schools in Kansas will be unable to operate beyond June 30.

**Fact:** 303 Kan. at 746 — Jurisdiction retained; adequacy stayed

> We retain jurisdiction over the State’s appeal and stay the issuance of todays mandate through June 30, 2016. We stay the adequacy portion of the appeal.

**Fact:** 303 Kan. at 746 — Participation

> Beier and Stegall, JJ., not participating. Michael J. Malone, Senior Judge, and David L. Stutzman, District Judge, assigned.

**Fact:** 303 Kan. at 746 — Partial dissent (Johnson, J.): would enforce the panel remedy

> I generally agree with tire majority’s holdings except for its refusal to affirm and enforce the district court panel’s remedy. The panel did exactly what we instructed it to do. The remedy it fashioned was timely, not “premature.” Consequently, this court should not have issued a stay on June 30, 2015, and we should not refuse to enforce the panel’s orders now.

### C11. Gannon v. State, 304 Kan. 490, 372 P.3d 1181 (2016) (Gannon III), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam; Johnson, J., concurring in part and dissenting in part)
- Date: May 27, 2016 (HCAP "Opinion filed May 27, 2016")
- URL: https://static.case.law/kan/304/html/0490-01.html
- Accessed: 2026-12-19
- File: gannon-iii-304-kan-490-2016.txt
- Note: HCAP metadata: https://static.case.law/kan/304/CasesMetadata.json. Docket No. 113,267. The June 28, 2016 order that followed is not in HCAP; it is described in Gannon IV, V and VII (C12, C13, C15).

**Fact:** 304 Kan. at 492 — Question and answer

> This case requires us to determine whether the State has met its burden to show that recent legislation brings tire State’s K-12 public school funding system into compliance with Article 6 of the Kansas Constitution. We hold it has not.

**Fact:** 304 Kan. at 492 — Gannon II summary

> On Februaiy 11, 2016, we affirmed the holding of the three-judge district court panel that found changes made to the States K-12 funding system through enactment of the Classroom Learning Assuring Student Success Act of 2015 (CLASS) violated the equity component of Article 6, § 6(b) of the Kansas Constitution. Gannon v. State, 303 Kan. 682, 746, 368 P.3d 1024 (2016) (Gannon II). Specifically, we determined the operation of capital outlay state aid and local option budget (LOB) supplemental general state aid, as formulated under CLASS, still allowed inequitable distribution of funding among school districts that we had held unconstitutional in Gannon v. State, 298 Kan. 1107, 319 P.3d 1196 (2014) (Gannon I). 303 Kan. at 729-33.

**Fact:** 304 Kan. at 492 — Stay and 2016 legislative response (S.B. for H.B. 2655, L. 2016, ch. 45)

> After affirming the panel’s decision, we stayed our mandate “to give the legislature a second, and substantial, opportunity to craft a constitutionally suitable solution and minimize the threat of disruptions in funding for education.” Gannon II, 303 Kan. at 741. In April 2016, lawmakers responded by passing Senate Substitute for House Bill No. 2655 (H.B. 2655). See L. 2016, ch. 45.

**Fact:** 304 Kan. at 492-493 — H.B. 2655: capital outlay formula restored, applied to LOB aid

> H.B. 2655 restores the prior formula for capital outlay state aid we identified as a permissible cure for the inequities found in that funding mechanism. Gannon II, 303 Kan. at 710-11. But the new law, for the first time, also applies the same capital outlay aid formula to LOB supplemental general state aid. L. 2016, ch. 45, sec. 3. As conceded by the State, application of the capital outlay aid formula to LOB funding results in significant reductions in overall supplemental general state aid to the vast majority of school districts. Because of this result, the new law includes a “hold harmless” provision creating a new “equalization aid” entitlement for the 2016-17 school year. L. 2016, ch. 45, sec. 1(a). Specifically, the law authorizes such equalization aid — to those districts receiving re duced funding under the new bill — in an amount equal to their loss. L. 2016, ch. 45, sec. 5.

**Fact:** 304 Kan. at 493 — H.B. 2655: extraordinary need fund (figure as printed)

> The new law also moves from the State Finance Council to tire Kansas State Board of Education (State Board) an “extraordinary need fund” of approximately $15 million and permits the State Boards disbursement of those funds to further decrease disparity among the districts. L. 2016, ch. 45, secs. 1(e), 9.

**Fact:** 304 Kan. at 493-517 — Five holdings

> After careful consideration of the legislative record and arguments from both sides, we hold the following: 1. H.B. 2655 cures the capital outlay inequities affirmed to exist in Gannon II. 2. H.B. 2655, which includes tire hold harmless and extraordinary need provisions, fails to cure the LOB inequities affirmed to exist in Gannon II. 3. The unconstitutional LOB funding mechanism is not severable from CLASS, tire general statutory scheme for K-12 public school finance, thus making CLASS unconstitutional. 4. The panels remedial orders remain stayed, and jurisdiction of this case is retained by tins court. 5. The plaintiffs are not entitled to attorney fees. Each of these holdings will be explained below. Facts The procedural and factual history of this case was extensively outlined in both Gannon I and Gannon II. See Gannon I, 298 Kan. at 1112-18; Gannon II, 303 Kan. at 686-98. Accordingly, we limit this section only to those facts necessary to our holding. The School District Finance and Quality Performance Act (SDFQPA), K.S.A. 72-6405 et seq., was tire comprehensive statutory plan for K-12 public school finance in Kansas at the outset of the underlying lawsuit filed in 2010. See Gannon II, 303 Kan. at 686. The basic source of funding within the SDFQPA was provided by tire State through “general state aid” entitlements funded by a required 20-mill levy for each district. K.S.A. 2014 Supp. 72-6431. Each districts general state aid was calculated by multiplying a dollar amount known as “base state aid per pupil” (BSAPP) by the districts population of enrolled students. K.S.A. 2014 Supp. 72-6410. Full-time enrollment was weighted by factors recognized to increase the cost of education per pupil, e.g., number of special needs students. K.S.A. 2014 Supp. 72-6407; K.S.A. 2014 Supp. 72-6410. In addition to this basic payment, the legislature allowed districts “local effort” revenue-raising authority to fund capital outlay expenditures and an LOB. K.S.A. 2014 Supp. 72-8801; K.S.A. 2014 Supp. 72-6433. In general, both were funded through optional additional mill levies on property in the district. See Gannon II, 303 Kan. at 687-88. The legislature capped the additional levies for capital outlay expenses at 8 mills per district, while the revenues produced by the additional LOB mill levy could not exceed an amount equal to a set percentage — currently 33%, historically as low as 25% — of a districts general state aid. K.S.A. 2014 Supp. 72-8801; K.S.A. 2014 Supp. 72-6433. Districts could use capital outlay funds only for limited purposes, e.g., improvements such as building construction and maintenance, equipment purchases, and other authorized investments. K.S.A. 2014 Supp. 72-8804. On the other hand, LOR funds had few restrictions and districts could use them to supplement their general state aid. K.S.A. 2014 Supp. 72-6433. Because of the dissimilarities among the overall property values of the 286 school districts, these local revenue-raising programs created inequities in the amount of funds districts could generate and the tax effort required to do so. A district with high property value, for example, implementing the maximum 8-mill levy, generated more capital outlay funds than a property-poor district doing the same. Similarly, a property-wealthy district fully funding a 15% LOB could do so with less tax effort, i.e., a lower mill levy, than a district with lower property values. See Gannon I, 298 Kan. at 1175-88. To remove these disparities, the legislature implemented programs through SDFQPA intended to equalize property-poor districts’ local revenue-raising authority. The State Board calculated an assessed valuation per pupil (AVPP) for each district in the State by dividing the total assessed property value of a district by its schools’ enrollment population. The State Board ranked all the districts by their AVPP — from low to high. K.S.A. 2014 Supp. 72-8814; K.S.A. 2014 Supp. 72-6434. This AVPP schedule was then utilized in two distinct formulas to calculate what was commonly called "equalization aid” for the capital outlay and LOB funding. See Gannon I, 298 Kan. at 1180, 1185. For capital outlay, a “state aid percentage factor” for each district was established at 25%. This factor increased 1% for every $1,000 a district fell below the median AVPP with a cap of 100%, and decreased 1% for eveiy $1,000 it rose above the median. The resulting percentage factor was then multiplied by the district’s total capital outlay mill levy revenue, and the product was provided to the district as capital outlay state aid. K.S.A. 2014 Supp. 72-8814; Gannon I, 298 Kan. at 1176. For the LOB, the State Board multiplied the amount of a district’s LOB-generated revenue by a ratio — obtained from dividing the district’s AVPP by the one located at the 81.2 percentile of die AVPP schedule and then subtracting the quotient from 1. The re- suiting product was provided to the district as supplemental general state aid. K.S.A. 2014 Supp. 72-6434; Gannon II, 303 Kan. at 720. In 2010, the State began withholding capital outlay state aid. See 298 Kan. at 1177. In addition, supplemental general state aid was reduced from the amount required by its formula, which resulted in prorated payments. See 298 Kan. at 1183. Districts not qualifying for aid, or eligible only for a nominal amount, were unaffected by these reductions and were able to keep generating their same level of local revenue without added tax effort, i.e., without increased mill levies. See 298 Kan. at 1181, 1187-88. In 2010 plaintiffs sued the State in Shawnee County District court, alleging K-12 public school funding in Kansas was unconstitutionally inadequate. The plaintiffs additionally claimed the system was unconstitutionally inequitable because reduction or elimination of state aid under the capital outlay and LOB funding mechanisms disproportionately affected the local revenue-raising ability of districts with a low AVPP, while districts with a higher AVPP saw little or no change in such ability. After a 16-day bench trial, the three-judge panel agreed with the plaintiffs and held tire changes to the school finance system violated Article 6, § 6(b) of the Kansas Constitution. See Kan. Const., art. 6, § 6(b) (“The legislature shall malee suitable provision for finance of the educational interests of the state.”). On appeal, we confirmed Article 6, § 6(b) contains adequacy and equity components and outlined standards for both. Gannon I, 298 Kan. 1107. For adequacy, we adopted the seven-prong standard initially formulated by the Supreme Court of Kentucky in Rose v. Council for Better Educ., Inc., 790 S.W.2d 186, 212 (Ky. 1989), 298 Kan. at 1170, and later essentially codified in K.S.A. 2013 Supp. 72-1127(c). See 298 Kan. at 1165-67. For equity, we determined “[sjehool districts must have reasonably equal access to substantially similar educational opportunity through similar tax effort.” 298 Kan. at 1174. We affirmed the panels ruling that found elimination of the capital outlay state aid and proration of supplemental general state aid created unfair, wealth-based — and unconstitutional — dispart ties among the districts. The case was remanded for the panel to reconsider the adequacy portion of its ruling under Rose, while the equity portion was returned for remedial action. 298 Kan. at 1111. As guidance to the panel, we specified the State could cure the equity issue by fully funding the existing formulas for capital outlay state aid and supplemental general state aid. If the State chose to cure the issue with less than full funding, or by adopting other equalization techniques, the panel was instructed, to evaluate the curative action under the test set out in our opinion. 298 Kan. at 1198-99. After the case returned to the panel, the 2015 legislature ultimately repealed the SDFQPA and replaced it with a new comprehensive public school funding system known as CLASS. K.S.A. 2015 Supp. 72-6463 et seq. The new law made substantial changes to the formulas used to calculate both capital outlay state aid and supplemental general state aid. Gannon II, 303 Kan. at 685. For capital outlay state aid, the initial percentage factor began at 75% and decreased 1% for every $1,000 a district rose above the State Board’s lowest calculated AVPP. After application of this new formula, all eligible districts’ capital outlay state aid was reduced, and 28 districts lost eligibility altogether. See 303 Kan. at 712-15. For supplemental general state aid, the legislature directed the State Board to organize aid-qualifying districts on its AVPP schedule into five equal quintiles from low AVPP to high. In other words, each quintile represented a 20% AVPP span. The SDFQPA formula for determining supplemental general state aid was then utilized. If the school district fell in the lowest quintile, it would receive 97% — not 100% — of the calculated aid. If it was in the second lowest quintile it would receive 95%, continuing to the third lowest receiving 92%, the fourth lowest receiving 82%, and the highest receiving 72%. In simplest terms, tíre legislature reduced the LOB aid (supplemental general state aid) of the poorest 20% of school districts by 3%, the next 20% by 5%, and so on until the wealthiest aid-receiving districts were reduced by 28%. See L. 2015, ch. 4, sec. 38; 303 Kan. at 721. CLASS also disbursed base funding for school years 2015-16 and 2016-17 through a new “block grant” formula. The funding matched the amount equal to a districts total general state aid plus the capital outlay state aid and supplemental general state aid it previously received in school year 2014-15. K.S.A. 2015 Supp. 72-6465. Essentially the equalizing funds of the capital outlay and LOB funding systems were frozen at 2014-15 levels as calculated under the new formulas and then rolled into a 2-year block grant payment to the districts for school years 2015-16 and 2016-17. See 303 Kan. at 694. The panel held that the changes made by CLASS continued to allow unconstitutional funding inequities to exist among the districts. Specifically the reduced LOB supplemental general state aid required the less-property-wealthy districts to increase their local mill levies to cover the loss of such aid. In comparison, tire wealthier non-aid-qualifying districts experienced no change in their local levy to stay at the same revenue level. Similarly the negative effects of the new capital outlay state aid formula were limited to aid-qualifying districts, while non-aid-qualifying districts remained unharmed. In addition to these holdings on equity the panel also held CLASS unconstitutionally inadequate. See Gannon II, 303 Kan. at 696. On appeal in Gannon II, we bifurcated the equity and adequacy portions of the panels rulings and first examined equity. 303 Kan. at 689. We held the State failed to cure the inequities affirmed to exist in Gannon I for both capital outlay and LOB funding. 303 Kan. at 720, 726. Specifically we found the reduction in aid for both programs negatively affected the property-poor districts, while leaving property-rich districts unscathed. See 303 Kan. at 719, 726. In addition, because CLASS froze aid payments at 2014-15 levels but continued to allow districts to increase their capital outlay levies and LOB budgets, districts without a need for aid continued to have greater ability to raise additional local revenue than their less property-wealthy counterparts. See 303 Kan. at 729-32. We agreed with the panel that these changes worsened rather than cured K-12 funding inequities affirmed to exist in Gannon I. See 303 Kan. at 718-33. Instead of remanding the case to the panel for it to begin implementing its broad remedial orders, we stayed the issuance of our mandate and retained jurisdiction over the appeal to give the legislature time to respond to our decision and enact a cure for the inequities found to exist in CLASS. 303 Kan. at 746. We advised the State that “[o]ne obvious way [it] could comply with Article 6 would be to revive the relevant portions of the previous school funding system and fully fund them within the current block grant system.” 303 Kan. at 743. We further counseled that if the State chose a different route, “any other funding system it enacts must be demonstrated to be capable of meeting the equity requirements of Article 6.” 303 Kan. at 743. We cautioned: “In short, if by the close of fiscal year 2016, ending June 30, the State is unable to satisfactorily demonstrate to this court that the legislature has complied with the will of the people as expressed in Article 6 of their constitution through additional remedial legislation or otherwise, then a lifting of tire stay of today’s mandate will mean no constitutionally valid school finance system exists through which funds for fiscal year 2017 can lawfully be raised, distributed, or spent. “Without a constitutionally equitable school finance system, the schools in Kansas will be unable to operate beyond June 30.” 303 Kan. at 743-44. The legislature passed H.B. 2655 in April 2016 in response to our decision and the bill was signed by the governor. Among other things, it makes major changes to the aid programs at issue in Gan-non II. Those changes and their effects are discussed in detail below. Analysis Issue 1: H.B. 2655 does not comply with the equity requirement of Article 6. In response to our decision in Gannon 11, the State filed a “Notice of Legislative Cure” on April 7, 2016. Submitted with this notice was the legislative record, including documents and information made available to lawmakers during their deliberative process. In a similar situation 10 years ago, we recognized the submitted documents had “not been subjected to the fact-finding processes of litigation through which the parties were permitted to examine [their] validity and accuracy.” Montoy v. State, 282 Kan. 9, 21, 138 P.3d 755 (2006) (Montoy IV). But we considered such information as “part of the legislative histoiy” and used it in determining legislative intent, relevant to whether the cure complied with Article 6. 282 Kan. at 21-22; see Montoy v. State, 279 Kan. 817, 825, 112 P.3d 923 (2005) (Montoy III) (“[T]his courts retained jurisdiction allows a review to determine if there has been compliance with our opinion.”); see also Gannon II, 303 Kan. at 743 (“[T]he State would help its case by showing its work in how it determined that any. . . proposed solution complies with Gannon I”). We will consider the submitted documents for these purposes. Burden of Proof “ ‘[A], party asserting compliance with a court decision ordering remedial action bears the burden of establishing that compliance ....’” Gannon II, 303 Kan. at 709 (quoting Montoy III, 279 Kan. at 826). Although untested legislation normally enjoys a presumption of constitutionality, tire presumption no longer applies when the legislative action is in response to a court order. 303 Kan. at 708-09. Accordingly, “[t]he State has the express burden to show compliance.” 303 Kan. at 709. Discussion Equity Standard In Gannon I we clarified the equity standard of Article 6, § 6(b) by stating: “School districts must have reasonably equal access to substantially similar educational opportunity through similar tax effort.” 298 Kan. at 1175. We have never required precise standards for equity compliance or applied a zero tolerance test. But we have “rejected legislation that increased or exacerbated inequities among districts . . . .” Gannon v. State, 303 Kan. 682, 709, 368 P.3d 1024 (2016) (Gannon II); see Gannon v. State, 298 Kan. 1107, 1110, 319 P.3d 1196 (2014) (Gannon I). In our analysis, we do not dictate to the legislature how it should constitutionally fund K-12 public school education; we only review its efforts to ensure they do not run afoul of the Kansas Constitution. See Gannon II, 303 Kan. at 734-35 (“We . . . reaffirm!] the legislature’s power and duty to create a school funding system. . . . [W]e have also consistently affirmed our own power and duty to review legislative enactments for constitutional compliance . . . .”). Our review of legislation includes an acknowledgment that a system of school finance allowing local revenue-raising authority, such as assessing LOB mill levies on properly within a school district, will almost certainly create wealth-based disparities among the districts. This reality, as confirmed in the numerous school finance cases litigated in our courts, has been the result of policy decisions made by the legislature. See Gannon I, 298 Kan. at 1173-74 (“ ‘legislat[ure’s] increase in the LOB cap exacerbates the wealth-based disparities between districts’ ”) (quoting Montoy III, 279 Kan. at 840). Indeed, in recent years the legislature has shifted its emphasis from funding BSAPP with the 20-mill levy on all districts — as mandated by K.S.A. 2014 Supp. 72-6431 — to a greater reliance on district-elective LOB s. The LOB cap held steady at 25% from 1992 until 2005-06, but from then until CLASS’ passage in 2015, the LOB cap increased to 33%. Since 2005-06, BSAPP has effectively been reduced from $4,257 to $3,838. See, e.g., K.S.A. 2005 Supp. 72-6410; K.S.A. 2014 Supp. 72-6410; see also Gannon II, 303 Kan. at 691-92, 720, 731-33 (BSAPP decreased as the LOB cap increased). As Mark Tallman, Associate Executive Director for the Kansas Association of School Boards, described to the 2016 legislature, “[0]ne of the challenges we see is that the more local funding you allow, the greater your challenge is to equalize it because there is such a range of local sources.” Accordingly, if local funding is to continue, this disparate effect has to be limited so it complies with Article 6. See Gannon I, 298 Kan. at 1174 (quoting Montoy III, 279 Kan. at 840). In sum, tire State may not allow children to receive disparate levels of educational opportunity on the basis of wealth, especially the property wealth of the district where they happen to live. See Gannon I, 298 Kan. at 1174 (“Education in Kansas is not restricted to that upper stratum of society able to afford it.”). With these principles in mind we address the State’s arguments. H.B. 2655 cures the capital outlay inequities affinned to exist in Gannon II. Section four of H.B. 2655 revives and fully implements the prior SDFQPA capital outlay state aid formula which we essentially had held constitutional for that purpose in Gannon I: “If. . . the legislature fully funds the capital outlay provision as contemplated in K.S.A. 2013 Supp. 72-8814, the panel need not take any additional action on this issue.” 298 Kan. at 1198; see Gannon II, 303 Kan. at 743. Specifically, the new law, L. 2016, ch. 45, sec. 4, again uses a 25% factor that increases 1% with every $1,000 below the median a school district falls on the State Board AVPP schedule and decreases 1% for every $1,000 rising above tire median with a cap of 100%. Capital outlay state aid is also removed from the general state aid block grant. L. 2016, ch. 45, sec. 7(b). This removal allows aid to be calculated by the total mill levy actually set by a school district, instead of being frozen at the levy level imposed before the enactment of CLASS. See L. 2016, ch. 45, secs. 4, 7. As was demonstrated by the record and confirmed by the State in oral arguments, this change allows aid-qualifying districts that raise their mill levies to receive corresponding additional capital outlay state aid. The aid is funded by tire legislature appropriating $50.7 million to the “capital outlay state aid fund.” L. 2016, ch. 45, sec. 1(b). The legislative record reflects this amount was estimated by the State Board- — subject to later adjustments — as sufficient for full funding of capital outlay aid for school year 2016-17. The State Board is tasked with calculating the total aid required for all districts and certifying that amount in the form of a demand transfer against the state general fund. L. 2016, ch. 45, sec. 4(c). A backup for this capital outlay aid is created in section 1(b) that allows an increase in tire amount appropriated equal to the $15.1 million set aside for the extraordinary need fund. L. 2016, ch. 45, sec. 1(b), (e). In other words, if the State Board discovers the amount of capital outlay state aid needed is more than the $50.7 million appropriated, it may create additional demand transfers shifting funds from extraordinary need to capital outlay state aid. L. 2016, ch. 45, sec. 1(e). According to data compiled by the Kansas Legislative Research Department (KLRD) and supplied to lawmakers, reverting from CLASS to the previous SDFQPA formula increases capital outlay state aid in tire 2016-17 school year by approximately $23.5 million statewide. The overwhelming majority of aid-qualifying districts will see substantial increases in such aid for the upcoming year, and the restored SDFQPA formula significantly decreases disparity between aid-qualifying and non-aid-qualifying districts. Based on our review of the language of the legislative materials submitted for consideration, the State has met its burden to establish that it successfully responded to our constitutional equity concerns in capital outlay aid. By reviving and fully funding the prior formula we had approved in Gannon I—and confirmed in Gannon II—H.B. 2655 complies with our Gannon II decision in this area. See Gannon II, 303 Kan. at 709 (State has express burden to show compliance during the remedy stage). H.B. 2655 fails to cure the LOB inequities affirmed to exist in Gannon II. In Gannon II, we considered the changes made to the LOB aid formula by CLASS and determined they increased and exacerbated inequity between the poorer and wealthier districts. Specifically, we affirmed the panel’s conclusion that implementation of the quintile formula for calculating supplemental general state aid reduced the abilities of aid-qualifying districts to fund their LOB while leaving wealthier districts’ mill levy capabilities unscathed. Accordingly, we determined the distribution of LOB aid under CLASS was inequitable and required the State to respond with a cure. 303 Kan. at 730-33, 741. We held out reversion to the pre-CLASS aid formula from tire SDFQPA as a way the legislature could fix the inequitable distribution. 303 Kan. at 743. But instead of reverting to the formula as it existed prior to CLASS, the legislature adopted the SDFQPA capital outlay state aid formula and applied it to LOB supplemental general state aid. L. 2016, ch. 45, sec. 3. The State readily admits using that formula to calculate supplemental general state aid significantly reduces not only the overall LOB aid — compared to the amounts calculated under both the LOB aid formulas in the SDFQPA and in CLASS — but also the number of school districts qualifying for it. But it points to the new “hold harmless” fund as well as to CLASS’ 1-year-old “extraordinary need” fund and argues these provisions sufficiently mitigate any increase in disparity among tire districts. Based on our review of the legislative record and consideration of tire parties’ arguments, we hold the State has failed to meet its burden on this issue. Gannon II, 303 Kan. at 709. Simply put, use of the former capital outlay aid formula for the LOB funding system increases and exacerbates the disparity among districts. As more fully explained below, the legislature’s use of the hold harmless provision and extraordinary need fund in H.B. 2655 admittedly mitigates this increase in inequity. But at most they bring aid-qualifying districts back up to LOB distribution levels found inequitable in Gannon II. In addition, the new law does not require hold harmless funds to replace lost supplemental general state aid in a district’s LOB fund. Rather, hold harmless money is deposited into a district’s general fund. L. 2016, ch. 45, sec. 5(c). This action obviously leaves aid-qualifying districts with a financial gap between tire total funds that would have been generated through their LOB and the depleted funds actually in their LOB account. Aid-qualifying districts will now have the option of filling this gap — up to their authorized LOB percentage levels — through new mill levies that are not equalized by the State. These activities will likely result in wealthier aid-qualifying districts raising additional local revenue with less tax effort than poorer aid-qualifying districts. The overall result of the new LOB funding mechanism under H.B. 2655 is therefore an exacerbation of inequity among the districts and a failure to satisfactorily respond to our Gannon II decision. After tire legislature applied the SDFQPA capital outlay state aid formula to LOB supplemental general state aid, it appropriated $367.5 million. L. 2016, ch. 45, sec. 1(a). The Kansas State Department of Education (KSDE) estimated this was the amount needed to fully fund the projected supplemental general state aid for school year 2016-17 under the capital outlay formula. But if the demands on the LOB aid fund exceed the appropriations, the State Board may transfer monies from the extraordinary need funds $15.1 million until its exhaustion — -just as its monies can be transferred to the capital outlay aid fund should it be exhausted. L. 2016, ch. 45, sec. 1(e). And like the capital outlay state aid system, supplemental general state aid is now independent of the block grant. L. 2016, ch. 45, sec. 7(b). Applying the capital outlay aid formula to supplemental general state aid decreases the overall aid going to qualifying districts — not only per the calculations under the SDFQPAs LOB formula but also under the CLASS “quintile” system held unconstitutional in Gannon II. Specifically, the KSDE data in the legislative record shows that the amount of supplemental general state aid for 2016-17 reduces the aid provided in the 2015-16 school year under CLASS by $82,908,792. Under both prior formulas — SDFQPA and CLASS — the point to which districts were equalized on the State Board schedule was set at the 81.2 percentile. Gannon II, 303 Kan. at 720-21. Under the capital outlay aid formula, however, the equalization point becomes significantly lower and set to the median AVPP on the State Boards AVPP schedule. This application has the effect of substantially decreasing the number of aid-qualifying school districts and reducing the amount of equalization aid to those that remain eligible. According to State Board data in the legislative record, for the 2016-17 school year 197 districts will experience reduced supplemental general state aid and 35 districts will lose aid altogether. As specific examples, plaintiff Wichita School District will experience more than $6 million in decreased supplemental general state aid, and plaintiff Kansas City, Kansas School District will incur a loss of more than $2.5 million. While the property-poor districts suffer this loss, the wealthier districts with no need for supplemental general state aid experience no change in their ability to fund their LOB. Nevertheless, the State argues that because we have previously found the prior capital outlay formula constitutionally permissible under Article 6 when applied to capital outlay state aid, we should also find it constitutionally permissible when applied to LOB supplemental general state aid. While this argument is superficially attractive, a deeper and comprehensive review discloses it fails to account for fundamental differences between the programs — differences the State’s counsel acknowledged during oral arguments and that we have previously found relevant in considering equity compliance. See Montoy IV, 282 Kan. at 17. By law, school districts may only use capital outlay funds for capital improvements such as building costs, equipment purchases, and other authorized investments. K.S.A. 2014 Supp. 72-8804. And the amount of money raised by a district for these limited purposes is further restricted to what the district can generate within the legislatively prescribed 8-mill cap. K.S.A. 2014 Supp. 72-8801. LOB funds, however, differ in both magnitude and flexibility. The revenues generated by a district’s maximum LOB, i.e., 33% of its state financial aid entitlement, are significantly greater than what an 8-mill capital outlay levy can generate. Moreover, LOB funds may supplement general state aid by being used for a district’s basic educational expenses. K.S.A. 2014 Supp. 72-6433. For example, during the 2014-15 school year, the Wichita School District had a 30% LOB (below the 33% cap) generating a total of $111 million through its additional local effort mill levy, of which $59 million was supplemental general state aid. The district also had an 8-mill capital outlay levy generating a total of $28 million, of which $7.6 million was capital outlay state aid. Wichita’s $111 million in LOB-generated funds were available for general use. But the $28 million in funds raised by its maximum 8-mill levy were restricted to the narrow class of expenses authorized under the capital outlay program. See K.S.A. 2014 Supp. 72-6433; K.S.A. 72-8804. In sum, LOB enhances a district’s ability to perform its basic function, while capital outlay, although necessaiy, is indirect and generates considerably smaller revenue. This phenomenon was confirmed by several witnesses testifying before the legislature during consideration of the legislative cure, including Deputy Commissioner Dale Dennis of the KSDE: "[S]ometimes we have a tendency to want to compare capital outlay with LOB, but capital outlay diere is a difference. You have a cap. You can’t go more dian eight mills. So, if there’s — it's equalization, why, it’s got to be within that eight mills, where the LOB about the average tax rate there is in the 19, 20 mill range. So, it’s much larger and the dollars involved are much greater . . . (Emphasis added.) Mark Tallman indicated the same: “The local option budget and capital outlay are, as you’ve heard,... local choices. Now, many districts would say no one is operating without I think at least 20 percent LOB or more. They would argue that a lot of local option budget really . . . isn’t an option any more. There are districts that have no capital outlay.... I would say LOB is different because we’ve really, we believe, folded LOB into general operations. We don’t — I don’t think any district would really say the local option budget is now just used for extras. And, so, in that sense, what we — what we really have is every district has to levy 20 mills [required under K.S.A. 2014 Supp. 72-6431], and, then, every district has to levy some other mill rate to fund that 25 to 30 percent of their budget.” (Emphasis added.) As we previously observed, beginning in the 2005-06 school year, the legislature has steadily increased the LOB cap. And beginning in the 2009-10 school year, it has overall decreased the BSAPP from its 2005-06 levels. See, e.g., K.S.A. 2005 Supp. 72-6410; Gannon II, 303 Kan. at 691-92, 720, 731-33. As a result of these legislative decisions to become increasingly dependent on local revenues for funding schools, districts now are required to rely more heavily on their LOB funds to perform their basic functions. Indeed, tire legislative record reveals that LOB funds now pay for nearly one-fourth of the districts’ basic operating expenses. We must conclude that applying the former capital outlay formula — to calculate supplemental general state aid — creates intolerable, and simply unfair, wealth-based disparities among the districts. While these disparities are acceptable when computing aid in the smaller and less flexible capital outlay arena, the degree of inequity among the districts is too great when considering that the LOB has developed into such a major source of basic, and versatile, educational funding. Hold Harmless Provision Because of the reduction of LOB aid (supplemental general state aid) under H.B. 2655 for the 2016-17 school year, the'majority of districts will experience lower total funding amounts than the total amounts promised in the 2-year block grant of CLASS. To make up this loss, H.B. 2655 contains a “hold harmless” provision ensuring the changes do not result in a funding decrease from 2016-17 CLASS distributions. L. 2016, ch. 45, sec. 6. This mere restoration of funds is accomplished by a new payment to districts curiously labeled “school district equalization state aid.” L. 2016, ch. 45, sec. 1(a). The general trend among the districts for 2016-17 under the new law, with some exceptions, is for them to receive an increase in capital outlay state aid (based on reimplementation of the former formula) but a bigger decrease in supplemental general state aid after application of the former capital outlay state formula to the LOB funding mechanism. School districts experiencing a net reduction in overall funding based on these two changes are entitled to receive the hold harmless payment in an amount equal to their loss. L. 2016, ch. 45, sec. 5. Jason Long, the revisor who drafted the bill, explained this provision while answering questions during a legislative committee hearing on March 22, 2016: “Rep. Kleeb: ... I wanted to, Jason, have you go into Section 4 just a little bit and talk about this hold harmless aspect. In particular, so, we are holding districts that have this change due to this formula, we’re holding them even with the financing, is that my understanding? “Mr. Long: Yes. To the extent that because of the change in how the supplemental general state aid is being calculated under this bill, to the extent that their total supplemental general state aid and capital outlay state aid amount is less next year [2016-17] than what they received through the block grant this year [2015-16], Section 4 makes up that difference and provides that difference to the school district so that they would, receive the same amount as they received this year [2015-16].” (Emphasis added.) As an example of how the new payment would work, the KSDE showed that under the new law the Neodesha School District would receive an increase of $46,331 in capital outlay state aid but a $250,286 decrease in supplemental general state aid. The net loss of $203,955 would be covered by a hold harmless payment in that amount. Consequently, the new hold harmless provision ensures aid-qualifying districts are brought back to their previously calculated 2016-17 school year CLASS distribution amounts. Lost funds under the newly substituted formula are simply repaid by hold harmless monies. Despite there being no real change in the distribution of aid from 2015-16, the State points to a projected decrease in mill rate disparity among districts for the upcoming year as proof of compliance with our Gannon II decision. To support this conclusion, it primarily relies on two 1-page charts compiled by the Kansas Legislative Research Department and provided to lawmakers during their consideration of H.B. 2655. The charts divide the districts into five groups based upon AVPP wealth and show the difference in mills required in each to generate a 25% LOB. In the 2014-15 school year, the mill disparity between the poorest and the wealthiest 20% after implementation of CLASS and its “quintile” LOB formula was 4.225. In tire 2015-16 school year, the second year of applying die same formula, the disparity increased to 5.456. But for 2016-17, under H.B. 2655 the disparity is projected to decrease to 3.148. : The State failed in its brief, however, to demonstrate that this reduction in mill levy disparity was anything more than a result of normal fluctuations in the AVPP of districts. Such fluctuations are well known to the State and, in Gannon II, it cited the fluctuations as a basis for its inability to properly fund LOB supplemental general state aid. See 303 Kan. at 723-26. And, during recent oral arguments, the State admitted it was unable to demonstrate that the operation of H.B. 2655 is what would cause the projected reduction in mill rate disparity. The legislative record also leads us to reject the States argument. As mentioned, after the enactment and implementation of CLASS, the disparity between the poorest and the wealthiest 20% of districts setting a 25% LOB was 4.225 mills in 2014-15. And in the second year- of CLASS, which froze funding distributions for all districts at prior levels, the disparity actually increased 1.231 mills to 5.456 in 2015-16. As the plaintiffs point out, this mill increase was accompanied by a $16,684 increase in the difference between the wealthiest and poorest districts’ groups’ AVPP. But this difference in AVPP was reduced in the upcoming school year — 2016-17—by $30,301, and the accompanying mill rate disparity decreased by 2.308 mills to 3.148. So they argue the decrease is more coincidence than anything else. Eddie Penner, the staff member of Kansas Legislative Research Department who provided the information the State is relying on for its argument, confirmed the plaintiffs’ observations that the mill levy differences can be caused by normal fluctuations in AVPP— and not changes in the amount of state aid: “[T]he cost between [years 20] 14-15 and [20] 15-16, the difference there or even that increase because, as you recall, tire amount of supplemental general state aid for those two years was the exact same based upon the block grant. And so that disparity is a result of — that increase in disparity from 14-15 to 15-16, is essentially a result of the weighted assess evaluation and enrollment in schools [AVPP] have changed and nothing else. Because it isn’t the result at all of the amount of state aid that was provided to those districts.” (Emphasis added.) Penner continued: “So it just so happened that between 14-15 and 15-16, the wealthiest 20 percent of school districts in the state got, relatively speaking, a little wealthier and the poorest 20 percent of school districts in the state got, relatively speaking, a little poorer than they were the prior year and that caused that disparity to extend.” Moreover, the charts merely reflect averages which hide greater disparities contained inside. We observe that even within the five different groups of districts, data in the record from Mr. Penner shows that large mill disparities exist. For example, within the wealthiest district group, generating a “Non-State Portion of 25% Adopted LOB” for the Rurlington School District (AVPP of $484,593) requires a 2014-15 mill levy of 4.359. And for the Brewster School District (AVPP $131,824), the same “Non-State Portion of 25% Adopted LOB” requires a mill levy for that identical time period of 21.802. The same problem exists within the poorest district group. Generating a “Non-State Portion of 25% Adopted LOB” for the Valley Heights School District (AVPP of $46,243) requires a 2014-15 mill levy of 22.204. And for the Eudora School District, (AVPP $36,281), the same “Non-State Portion of 25% Adopted LOB” requires a mill levy for that identical time period of 14.101. Based on the States oral arguments and the record before us, the State has not persuaded us that the two single-page charts’ decrease in mill levy disparity is attributable to anything enacted in H.B. 2655. Gannon v. State, 303 Kan. 682, 709, 368 P.3d 1024 (2016) (Gannon II) (State has express burden to show compliance during the remedy stage.). In Gannon II we held the distribution of LOB funds under CLASS was unconstitutionally inequitable. 303 Kan. at 729. And the State admits that application of the SDFQPA capital outlay formula to supplemental general state aid drives LOB funding to aid-qualifying districts even further below those unconstitutional distribution amounts. The hold harmless provision, at most, merely returns those districts to CLASS 2016-17 distribution amounts. Accordingly, the hold harmless provision is not sufficient to cure the increased disparity created by using the former capital outlay formula to calculate supplemental general state aid. Moreover, while the hold harmless provision for 2016-17 at most does give back what the new LOB formula takes away for that year, it replaces it in a way that actually increases disparity among aid-qualifying districts’ ability to access additional LOB revenue. For aid-qualifying districts, supplemental general state aid makes up a significant portion of the district’s LOB funds, so with the decrease in such aid under H.B. 2655, all aid-qualifying districts will experience some gap between the total funds that would have been realized through their LOB and tire monies actually received to fund it. While the hold harmless provision is meant to make up for this loss, the bill’s terms dictate that the money not go into a district’s LOB fund. Rather, it is deposited into a district’s general fund. L. 2016, ch. 45, sec. 5(3)(c). This action maintains the gap between the total funds that would have been generated by the LOB — up to the district’s authorized percentage level — and the money actually received in the LOB account. So a choice is created for aid-qualifying districts: They either can fill the gap with the hold harmless money or leave the hold harmless money in their general fund and fill the gap by raising even more — but not equalized — revenue through increased LOB mill levies until their cap is reached. This choice was explained to legislators by Deputy Commissioner Dale Dennis as he answered their questions during their consideration of the bill: "Rep. Hutton: [T]he last time we had this discussion it was apparent that the bulk of what was going back to some school districts was going to be really returning to taxpayers as property tax reduction. How does this approach jive up with — will this result in all this going still to property tax reductions or will this actually result in more money to the school districts? “Mr. Dennis: No, it will not — this, the effect of this will not reduce property tax overall. The expenditures will stay about the same. . . . Now, the reason why I say property tax could go up, if the LOB goes — they’re losing — they lose state aid in their LOB, they make that up in the hold harmless clause. The hold harmless money or equalization money goes to the general fund and that can go to . . . the general fund to be spent in classrooms. Now, the board's question then is the money they lost in the state aid, do they want to raise the mill levy or cut the budget. (Emphasis added.) “[Rep.] Ryclcman: And what money would they lose in state aid? “Mr. Dennis: The money they would lose in LOB state aid would be . . . made up in hold harmless, but the board would have some option. The hold harmless money goes to the general fund and the LOB state aid loss is felt in the LOB fund. Now, there’s a way you can do this. The school district could choose to take the hold harmless money and indirectly put it in the LOB and not raise the mill levy, but you’re more likely to see a little increase in mill levy because the LOB state aid is going down as such. They got the same amount of money, but local boards will decide that and, Representative Hutton, they’ll be all over the place. Some will choose to raise the mill levy .... Local decision there.” (Emphasis added.) In short, wealthier aid-qualifying districts that imposed additional mill levies to fill this gap will require less tax effort than poorer aid-qualifying districts, and those districts choosing to increase local levies will receive no additional corresponding supplemental general state aid for their effort — a combination that exacerbates existing inequities, if not creating additional ones. Cf. Gannon I, 298 Kan. at 1188 (raising LOR cap two percentage points without corresponding increase in supplemental general state aid exacerbated wealth-based disparities among districts because any additional funds would have to come entirely from each district’s property tax base) (citing Montoy III, 279 Kan. at 834). These inequities may affect many of the 232 aid-qualifying districts — out of 286 total districts in the state — that lost some LOB aid under H.B. 2655. So while the hold harmless provision creates the same distribution of funding seen under CLASS, we conclude its application actually allows increases in the inequity from the previous 2016-17 CLASS LOB funding distribution. The State next points to the political necessity of the hold harm less provision and its benefit in ensuring district budget certainty in the 2016-17 school year as reasons we should accept H.R. 2655. Neither of these purposes have a bearing on Article 6 equity compliance in this context. See generally Gannon I, 298 Kan. at 1135-37. Budget certainty for schools is an admirable goal. But CLASS itself was in part constructed with the objective of multi-year budget certainty for districts, and we still found the magnitude of the inequities in its provisions ran afoul of Article 6. See Gannon II, 303 Kan. at 732-33. An unconstitutional school funding system is not rendered constitutional merely because a district treated inequitably can budget with some certitude for its inequitable treatment. The political necessities of the legislature are similarly irrelevant to our review. The constitution of the people of Kansas does not change its requirements based on legislators’ support, or nonsupport, of proposed legislation. See 303 Kan. at 735 (citing Atkinson v. Woodmansee, 68 Kan. 71, 75, 74 P. 640 [1903]). Rather, the Kansas Constitution “is the supreme and paramount law, receiving its force from the express will of the people.” 303 Kan. at 735 (quoting Moore v. Shanahan, 207 Kan. 645, 651, 486 P.2d 506 [1971]). Just as the legislature has die power and duty to create a school funding system that complies with Article 6, it is this courts power and duty to determine whether an act of die legislature is invalid under that constitution, i.e., if the legislature has met its duty. See Gannon II, 303 Kan. at 734-35. A law’s political expediency or level of support will not shield it from such review. After considering all of the arguments, we conclude the State has failed to meet its burden on this issue in the remedial phase of this case. Gannon II, 303 Kan. at 709. Specifically, the hold harmless provision fails to sufficiently mitigate the increased inequities created by applying the capital outlay aid formula to the LOB funding system. At best, H.B. 2655 does no more than take away funds from the districts, then give the funds back, simply to restore the same level of inequity we ruled unconstitutional in Gannon II, 303 Kan. at 720. Additionally, it worsens disparity in accessing LOB funds among aid-qualifying districts. The Extraordinary Need Fund In 2015 the legislature passed CLASS, which created a fund for “extraordinary need state aid” and placed it under the control of the State Finance Council. K.S.A. 2015 Supp. 72-6476. The funds purpose was to allow those districts experiencing extraordinary increases in enrollment, extraordinary decreases in their assessed valuation, and “any other unforeseen acts or circumstances which substantially impact the . . . general fund budget for the current school year” to apply to the Council for increased aid. K.S.A. 2015 Supp. 72-6476(b). The aid was apparently created, in part, to attempt to cure inequities created when CLASS’ block grants essentially froze all districts’ funding at 2014-15 levels for 2015-16 and 2016-17, regardless of increased enrollments or drops in AVPP. See Gannon II, 303 Kan. at 694. The three-judge panel described the positioning of the fund with the Council as "oddly placed.” It continued: “The Kansas State Board of Education, at least in the first instance, has the constitutional duty of the oversight of USDs” and complained that “the needs evaluation procedure includes no part for that Board.” H.B. 2655 responds to this concern by moving the fund under the supervision of tire State Board. In addition to the prior grounds for fund disbursement, the new law also allows the State Board to consider “whether tire applicant school district has reasonably equal access to substantially similar educational opportunity through similar tax effort.” L. 2016, ch. 45, sec. 9(b)(4). The State argues this provision also mitigates any shortcomings in the application of the capital outlay aid formula to the LOB funding mechanism. Specifically, it points out the State Board can reduce any continuing disparity by distributing extraordinary need funds to aid-qualifying districts. We begin by observing that H.B. 2655 reduces the extraordinary need fund balance from $17.5 to $15.1 million. L. 2016, ch. 45, sec. 1(d). And while maintaining its original purpose, i.e., providing relief for districts experiencing extraordinary increases in enrollment, extraordinary reductions in AVPP, and any other unexpected circumstances increasing the cost of performing their basic functions (L. 2016, ch. 45, sec. 9), the new law also expands the grounds for tire funds use by making it a backup for both the capital outlay and LOB aid provisions. L. 2016, ch. 45, sec. 1(e). The State argues that although the reduced fund balance is now also subject to even more bases for demands, it can sufficiently reduce the disparities in LOB funding we recognized in Gannon II. As noted earlier, through operation of the hold harmless provision, H.B. 2655 provides districts with the same distribution of funding for 2016-17 as they received under CLASS for 2015-16; few exceptions are found in the data provided by tire State. Because in Gannon II we held this distribution to be unconstitutionally inequitable, almost all aid-qualifying districts would have a valid demand on the extraordinary need fund for more monies under the laws new language. L. 2016, ch. 45, sec. 9(b) (“[T]he state board shall consider . . . whether the applicant school district has reasonably equal access to substantially similar education opportunity through similar tax effort.”). See Gannon I, 298 Kan. at 1175. We are simply not convinced by the State that these inequities can be cured even when exhausting the extraordinary need fund, particularly when monetary demands can already be made against it based upon districts’ extraordinary increases in enrollment and decreases in AVPP. Gannon II, 303 Kan. at 709. We acknowledge that the State has provided this court with 700 pages of documents, in response to our suggestion in Gannon II, 303 Kan. at 743 (“[T]he State would help its case by showing its work in how it determined that any . . . proposed solution complies with Gannon I”). But this advice includes more than just providing documents. It requires the State to show justification for legislative decisions, i.e., demonstrating to this court why the result of H.B. 2655 is equitable. See, e.g., U.S.D. No. 229 v. State, Case No. 92 CV 1099 (Shawnee County District Court, December 16, 1993) (unpublished opinion) (based on historical data presented by parties as justification for legislative action, as well as information from other states and statistical analysis commonly applicable to school finance issues, court concluded the LOB [including supplemental state aid] did not violate equal protection). We hold the extraordinary need fund is an insufficient remedy for the residual inequities in the LOB funding mechanism. See Gannon II, 303 Kan. at 696 (extraordinary need fund found insufficient by panel to cure CLASS inequities). Summary In its present form, the SDFQPA capital outlay formula satisfies the equity provisions of Article 6 when applied to capital outlay and when fully funded. See Gannon II, 303 Kan. at 743. But the application of the SDFQPA capital outlay state aid formula to LOB supplemental general state aid not only fails to cure, but also worsens the inequities affirmed to exist in Gannon II. In short, disparities among the districts remain inequitable and unconstitutional. Applying this same formula to two distinct programs reveals substantial differences. The LOB funding is much larger and provides a substantial amount of resources covering basic educational expenses akin to the purposes of B SAPP. The magnitude of disparity that can be tolerated in that system is therefore lower than what can be accepted in the more indirect and more restrictive capital outlay system. For as Mr. Tallman described to the legislature on March 21, 2016, “[W]hat we really have is eveiy district has to levy 20 mills [required under K.S.A. 72-6431], and, then, eveiy district has to levy some other mill rate to fund that 25 to 30 percent of their budget.” (Emphasis added.) While the hold harmless provision does somewhat mitigate the decrease in supplemental general state aid, it does so in a way that at best only brings districts to the same distribution held inequitable under Gannon II — while actually increasing disparity between the aid-qualifying districts. As described, the eventual decrease in supplemental general state aid allows aid-qualifying districts the option of accepting the hold harmless money and then backfilling the gap in their LOB, an easier task for wealthier districts because less mill levy increase is required than for poorer districts. Moreover, those districts will not be entitled to additional state aid for their new taxing effort because such-equalization aid essentially was already included in the hold harmless monies. So the net effect of the hold harmless provision is to worsen the LOB disparity in CLASS that we held unconstitutional in Gannon II. The State has not shown that the hold harmless provision and the diluted extraordinary need provision will cure the increased disparities going forward. The State has the burden of proof in this remedial phase and, after review of H.B. 2655 and the legislative record, we hold it has not carried its burden. Gannon II, 303 Kan. at 709. We take no issue with the stated goals of budget certainty and recognize the political realities of the legislative branch. But we must review lawmakers’ efforts for conformity with the Kansas Constitution, which demands that school districts have reasonably equal access to substantially similar educational opportunity through similar tax effort. Gannon I, 298 Kan. at 1175. We conclude the LOB funding mechanism under H.B. 2655 is an “unsuccessful attempt[] to equitably, i.e., fairly, allocate resources-among the school districts.” Gannon II, 303 Kan. at 744. Issue 2: Plaintiffs are not entitled to attorney fees.

**Fact:** 304 Kan. at 504 — LOB aid under H.B. 2655 exacerbates the disparity

> we hold the State has failed to meet its burden on this issue. Gannon II, 303 Kan. at 709. Simply put, use of the former capital outlay aid formula for the LOB funding system increases and exacerbates the disparity among districts.

**Fact:** 304 Kan. at 505 — Reduction in aid; counts of districts (figures as printed)

> According to State Board data in the legislative record, for the 2016-17 school year 197 districts will experience reduced supplemental general state aid and 35 districts will lose aid altogether.

**Fact:** 304 Kan. at 504 — Appropriation for supplemental general state aid (figure as printed)

> it appropriated $367.5 million. L. 2016, ch. 45, sec. 1(a). The Kansas State Department of Education (KSDE) estimated this was the amount needed to fully fund the projected supplemental general state aid for school year 2016-17 under the capital outlay formula.

**Fact:** 304 Kan. at 515 — Extraordinary need fund insufficient

> We hold the extraordinary need fund is an insufficient remedy for the residual inequities in the LOB funding mechanism.

**Fact:** 304 Kan. at 516 — Summary: capital outlay formula acceptable for capital outlay; unconstitutional for LOB aid

> In its present form, the SDFQPA capital outlay formula satisfies the equity provisions of Article 6 when applied to capital outlay and when fully funded. See Gannon II, 303 Kan. at 743. But the application of the SDFQPA capital outlay state aid formula to LOB supplemental general state aid not only fails to cure, but also worsens the inequities affirmed to exist in Gannon II. In short, disparities among the districts remain inequitable and unconstitutional.

**Fact:** 304 Kan. at 521 — Severance rejected: loss of about $367 million (figures as printed)

> Simply put, severance actually worsens the inequitable situation. To put this exacerbation in financial perspective, a KSDE spreadsheet shows that severance of this aid provision would mean a loss of approximately $367 million for the 2016-17 school year to those 197 school districts which are scheduled to receive such aid. According to Deputy Education Commissioner Dennis, all of the States educational funds for districts in school year 2016-17 total “a little over $4 [billion].” So taken as a whole, the loss represents a 9% funding reduction to aid-qualifying districts.

**Fact:** 304 Kan. at 522 — Severance of the LOB provision would remove over $1 billion (figures as printed)

> The principal problem with this severance alternative requested by the State is that according to KSDE spreadsheets, the LOB “local effort” funding mechanism generates approximately $693 million per year for those school districts with LOB s. Combining this loss with the supplemental general state aid loss of $367 million per year means slightly more than $1 billion per year — roughly 25% of all the educational funds for districts from the State — would be gone.

**Fact:** 304 Kan. at 526 — Nonseverability: legislative intent

> These points lead us to conclude that severance of these two provisions would do “ ‘violence to legislative intent.

**Fact:** 304 Kan. at 527 — Mandate stay continued to June 30, 2016

> So, we continue to stay the issuance of our mandate — and the stay of the panels broad remedial orders. — until June 30, 2016.

**Fact:** 304 Kan. at 528 — Participation

> Beier and Stegall, JJ., not participating. Michael J. Malone, Senior Judge, and David L. Stutzman, District Judge, assigned.

### C12. Gannon v. State, No. 113,267 (Kan. Mar. 2, 2017) (Gannon IV), court's official copy

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam; Beier and Stegall, JJ., not participating)
- Date: March 2, 2017
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-iv-2017-03-02.txt
- Note: Owner downloaded the court's PDF (113267_3 (1).pdf, 83 pages); kscourts.gov blocks automated requests. Official reporter citation printed in later opinions: 305 Kan. 850, 390 P.3d 461 (2017) (Gannon V, PDF p. 4; Gannon VI, PDF p. 6). Bullet glyphs in the PDF are omitted from quoted passages.

**Fact:** PDF p. 2 — Syllabus 6: Art. 6 claims are justiciable, not political questions

> Under the facts of this case, the school districts' claims arising under Article 6 of the Kansas Constitution, e.g., whether the legislature has complied with its duty, present a justiciable case or controversy because they are not political questions.

**Fact:** PDF p. 2 — Syllabus 8: court is final authority; cannot overturn a law within constitutional limits

> Because the Supreme Court is the final authority to determine adherence to constitutional standards, it has the power and duty to review legislative enactments to ensure the legislature's compliance with its duty under Article 6 of the Kansas Constitution. As the final authority, however, the court has no power to overturn a law enacted within constitutional limits, even though the law may be unwise, impolitic, or unjust.

**Fact:** PDF pp. 2-3 — Syllabus 9: the adequacy test

> To determine legislative compliance with the adequacy requirement in Article 6, Kansas courts apply the test from Rose v. Council for Better Educ., Inc., 790 S.W.2d 186 (Ky. 1989), which establishes minimal standards for providing adequate education. More specifically, the adequacy requirement is met when the public education financing system provided by the legislature for grades K-12—through structure and implementation—is reasonably calculated to have all Kansas public education students meet or exceed the standards set out in Rose and presently codified in K.S.A. 2016 Supp. 72-1127.

**Fact:** PDF p. 4 — Syllabus 15: inputs and outputs

> In determining whether the adequacy requirement of Article 6 of the Kansas Constitution is being met, it is appropriate for courts to look at both the public education financing system's inputs, e.g., funding, and outputs, e.g., outcomes such as student achievement.

**Fact:** PDF p. 4 — Syllabus 16: total spending is not the touchstone

> Regardless of the source or amount of funding, total spending is not the touchstone for adequacy in education required by Article 6 of the Kansas Constitution.

**Fact:** PDF p. 5 — Case history in brief and Gannon I (cites 298 Kan. 1107)

> Per Curiam: This is the fourth school finance decision involving these parties and Article 6 of the Kansas Constitution, which imposes a duty on the legislature to "make suitable provision for finance of the educational interests of the state." Kan. Const. art. 6, § 6(b). The plaintiffs filed suit in 2010 asserting that the State violated this constitutional requirement by inequitable and inadequate funding of K-12 public education. A three- judge panel was appointed to hear the case pursuant to K.S.A. 2009 Supp. 72-64b03. After a 16-day bench trial that produced a 21,000-page record, the panel issued a 250- page memorandum opinion and entry of judgment. In it, the panel determined that through K.S.A. 72-6405 et seq. (School District Finance and Quality Performance Act or SDFQPA), the State had inequitably and inadequately funded education in violation of Article 6. On appeal, we affirmed the panel on equity and remanded for it to make determinations in the remedial phase. While we also affirmed that Article 6 contains a public education adequacy component, we determined the panel did not apply the correct standard in concluding the State violated that constitutional requirement. Gannon v. State, 298 Kan. 1107, 1111, 319 P.3d 1196 (2014) (Gannon I). There, we interpreted Article 6, § 6(b) to include, as minimal standards of an adequate public education system, the seven educational "capacities" outlined by the Kentucky Supreme Court in Rose v. Council for Better Educ., Inc., 790 S.W.2d 186, 212 (Ky. 1989), that had been essentially adopted by our legislature and codified in statute in 2005. 298 Kan. at 1170. See K.S.A. 2005 Supp. 72-1127.

**Fact:** PDF p. 6 — 2016 equity decisions and the June 28, 2016 order

> We resolved the equity issue through a series of decisions and orders followed by a special session of the legislature in June 2016 that produced additional school finance legislation and appropriations. Gannon v. State, 303 Kan. 682, 741-42, 368 P.3d 1024 (2016) (Gannon II); Gannon v. State, 304 Kan. 490, 372 P.3d 1181 (2016) (Gannon III). We ultimately held that for the 2016-2017 school year, the legislative response cured the constitutional inequities confirmed to exist in our previous decisions. Sup. Ct. Order, Case No. 113,267 (June 28, 2016).

**Fact:** PDF pp. 6-7 — Panel on remand; CLASS described

> After our March 2014 remand via Gannon I, the panel issued several rulings, primarily on the existing trial record. It ultimately declared the financing under the SDFQPA to be constitutionally inadequate under the Gannon I test. Soon thereafter the 2015 legislature enacted the Classroom Learning Assuring Student Success Act (CLASS) which repealed and replaced the SDFQPA. L. 2015, ch. 4, secs. 4-22; K.S.A. 2015 Supp. 72-6463 et seq. CLASS operates as a "block grant" to school districts, essentially freezing K-12 funding levels for fiscal years 2016 and 2017 at the fiscal year 2015 level until the Act expires on June 30, 2017, by which time a replacement financing formula was to have been studied, designed, and put in place by the legislature. The panel later declared CLASS unconstitutional for substantially the same reasons it earlier had declared the SDFQPA unconstitutional.

**Fact:** PDF p. 7 — Issues on appeal

> The State advances five basic issues arising out of the panel's actions on remand. Specifically, it complains (1) that the panel did not have jurisdiction to adjudicate the constitutionality of CLASS; (2) the state's compliance with Article 6 is a nonjusticiable political question; (3) the panel erred in not reopening the trial record and admitting additional evidence; (4) the panel's memorandum and order of December 2014 failed to adequately set out its findings of fact and conclusions of law pursuant to K.S.A. 2016 Supp. 60-252(a); and (5) the panel erred in holding that the state's K-12 public education financing system under CLASS is constitutionally inadequate.

**Fact:** PDF p. 7 — HOLDING: CLASS fails the structure requirement

> We hold that CLASS does not meet the structure requirement contained in the Gannon I test. In effect, it is merely a fund created by freezing school districts' funding for 2 school years at a prior year's level. It also is only minimally responsive to financially important changing conditions such as increased enrollment.

**Fact:** PDF p. 7 — HOLDING: CLASS fails the implementation requirement

> We further hold that CLASS does not meet the implementation requirement of the Gannon I test for constitutional adequacy. Plaintiffs have shown through the evidence from trial—and through updated results on standardized testing since then—that not only is the State failing to provide approximately one-fourth of all its public school K-12 students with the basic skills of both reading and math, but that it is also leaving behind significant groups of harder-to-educate students.

**Fact:** PDF p. 8 — Student proficiency figures as printed (African American students)

> Approximately 15,000 of our state's African American students, or nearly one-half of their total student population, are not proficient in reading and math—subjects at the heart of an adequate education.

**Fact:** PDF p. 8 — Student proficiency figures as printed (Hispanic students)

> Approximately 33,000 Hispanic students, or more than one-third of their student population, are not proficient in reading and math. When combined with the 15,000 underperforming African American students, the sum equates to approximately all the K-12 public school students in every school district in every county with an eastern boundary beginning west of Salina—more than one-half of the state

**Fact:** PDF p. 8 — Student proficiency figures as printed (free and reduced lunch)

> More than one-third of our state's students who receive free and reduced lunches are not proficient in reading and math.

**Fact:** PDF p. 8 — Funding related to performance; conclusion of inadequacy

> Plaintiffs have also proven by substantial competent evidence that the student performance reflected in this data is related to funding levels. Accordingly, we conclude the state's public education financing system, through its structure and implementation, is not reasonably calculated to have all Kansas public education students meet or exceed the minimum constitutional standards of adequacy.

**Fact:** PDF pp. 8-9 — Practice of retaining jurisdiction and staying the mandate (cites Montoy II as 102 P.3d 1160)

> Given these conclusions, we next consider remedy. Our general practice with previous school finance decisions has been to retain jurisdiction and continue to stay the orders of the panel and our own mandate to provide the legislature an opportunity to bring the state's education financing system into compliance with Article 6 of the Kansas Constitution. See Gannon III, 304 Kan. 490; Gannon II, 303 Kan. at 741-42; Montoy v. State, 278 Kan. 769, 775, 102 P.3d 1160 (2005) (Montoy II).

**Fact:** PDF p. 9 — State to show compliance by June 30, 2017; State bears the burden

> Once a new financing system is enacted, the State will have to satisfactorily demonstrate to this court by June 30, 2017, that its proposed remedy is reasonably calculated to address the constitutional violations identified, as well as comports with previously identified constitutional mandates such as equity. See Gannon II, 303 Kan. at 743 ("[A]ny other funding system it enacts must be demonstrated to be capable of meeting the equity requirements of Article 6—while not running afoul of the adequacy requirement."). For those purposes, the State will bear the burden of establishing such compliance and explaining its rationales for the choices made to achieve it. See Gannon II, 303 Kan. at 709 (party asserting compliance with court decision ordering remedial action bears burden of establishing that compliance).

**Fact:** PDF p. 9 — Adequacy test states minimal standards; once satisfied the court's role ends

> Finally, we emphasize that the Gannon I test for adequacy is one reflecting minimal standards. Gannon I, 298 Kan. at 1170. Once they are satisfied, the requirements of Article 6 are satisfied and the court's role ends. See 298 Kan. at 1167. Whether the legislature chooses to exceed these minimal standards is up to that deliberative body and ultimately the people of Kansas who elect those legislators.

**Fact:** PDF p. 41 — Request for "virtually conclusive deference" rejected

> But as our decision in Gannon I has made clear, the State's demands for "virtually conclusive deference" to the legislature in Article 6 cases is not the appropriate mode of analysis for this court. The history of Kansas school finance litigation shows that the people have empowered the judiciary with determining whether the State has met the requirements of the constitution's education article.

**Fact:** PDF p. 11 — Panel held the structure basically sound but implementation not

> The panel held its structure was basically sound but its implementation, e.g., actual funding of the formula, was not.

**Fact:** PDF p. 11 — Panel's June 26, 2015 ruling on CLASS

> In the panel's third ruling regarding adequacy—an 84-page decision dated June 26, 2015—it held that CLASS "does nothing to alleviate the unconstitutional inadequacy of funding as expressed in our Opinions but, rather, exacerbates it.

**Fact:** PDF p. 76 — Court independently concludes CLASS is inadequate through implementation

> We independently conclude as a matter of law that through its implementation, CLASS is not reasonably calculated to have all Kansas K-12 public school students meet or exceed the Rose standards.

**Fact:** PDF pp. 78-79 — Panel's funding estimates (BSAPP near $4,654; at least $4,980 with LOB funds), dollar figures as printed

> After reviewing the results of these studies and other trial evidence, the panel concluded that a BSAPP amount near $4,654 might satisfy the Article 6 requirements—if the weightings included in the state financial aid formula were increased to align with at least the weightings suggested by the LPA study's consultant. It also determined that at least a $4,980 BSAPP was required if LOB funds continued to be used, in part, to satisfy Article 6. But as the State points out, for these BSAPP amounts the panel noted that both the LPA and A & M studies arrived at their estimates of required funding by assuming the desired education was funded exclusively through state financial aid, i.e., through BSAPP and its attendant calculations—not counting federal funds and funds they could raise from LOB. So the panel's guidance is not complete.

**Fact:** PDF p. 79 — Remedy: no one specific way; court will not limit State to the SDFQPA

> There is no one specific way for this funding to be achieved. So we must part company with the panel insofar as it would limit the State to any specific system or structure, such as the former SDFQPA, or refuse to consider funding other than calculated through the BSAPP, such as local revenue sources like the LOB, KPERS, and federal funds—for purposes of evaluating adequacy.

**Fact:** PDF pp. 79-80 — Remedy: no litmus test of funding levels; cost studies not to be ignored

> Our adequacy test, as described in Gannon I, rejects any litmus test that relies on specific funding levels to reach constitutional compliance. 298 Kan. at 1170 ("[E]ven if a legislature had not considered actual costs, a constitutionally adequate education nevertheless could have been provided—albeit perhaps accidentally . . . ."). And we acknowledge that the estimates of the various cost studies are just that: estimates. But they do represent evaluations that we cannot simply disregard. 298 Kan. at 1170 ("[A]ctual costs remain a valid factor to be considered during application of our test for determining constitutional adequacy under Article 6."). Accordingly, the State should not ignore them in creating a remedy.

**Fact:** PDF p. 82 — Remedy: unconstitutional and void if not cured by June 30, 2017

> So if by June 30, 2017, the State has not satisfactorily demonstrated to this court that any K-12 public education financing system the legislature enacts is capable of meeting the adequacy requirements of Article 6, then a lifting of the stay of today's mandate will mean that the state's education financing system is constitutionally invalid and therefore void.

**Fact:** PDF p. 83 — Disposition; stay of mandate through June 30, 2017

> The panel's conclusion of CLASS's unconstitutionality is affirmed. Our order of June 30, 2015, staying the panel's order remains in effect until further determination by this court. We retain jurisdiction over the State's appeal and stay the issuance of today's mandate through June 30, 2017.

**Fact:** PDF p. 83 — Participation

> BEIER and STEGALL, JJ., not participating. MICHAEL J. MALONE and DAVID L. STUTZMAN, Senior Judges, assigned.

### C13. Gannon v. State, No. 113,267 (Kan. Oct. 2, 2017) (Gannon V), court's official copy

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam; Johnson, J., concurring in part and dissenting in part, joined by Rosen, J.; Biles, J., concurring in part and dissenting in part; Beier and Stegall, JJ., not participating)
- Date: October 2, 2017
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-v-2017-10-02.txt
- Note: Owner downloaded the court's PDF (113267_2.pdf, 88 pages). Official reporter citation printed in Gannon VI and VII: 306 Kan. 1170, 402 P.3d 513 (2017) (Gannon VI, PDF p. 3; Gannon VII, PDF p. 6).

**Fact:** PDF p. 3 — Question presented and case history

> PER CURIAM: This is the fifth school finance decision involving these parties and Article 6 of the Kansas Constitution, which imposes a duty on the legislature to "make suitable provision for finance of the educational interests of the state." Kan. Const. art. 6, § 6(b). The plaintiffs filed suit in 2010 asserting that the State violated this constitutional requirement by inequitable and inadequate funding of K-12 public education. A three- judge panel determined in 2013 after a trial that through K.S.A. 72-6405 et seq. (School District Finance and Quality Performance Act or SDFQPA) the State had inequitably and inadequately funded education for years in violation of Article 6.

**Fact:** PDF p. 4 — Gannon IV cited as 305 Kan. 850; S.B. 19 enacted in response

> A series of other panel decisions, legislative enactments, and four decisions by this court followed. In the latest of those decisions, filed in March of this year, we held that the 2015 legislative replacement for a by-then-repealed SDFQPA—the Classroom Learning Assuring Student Success Act (CLASS)—was constitutionally inadequate in both structure and implementation. Evidence showed that not only was the State failing to provide approximately one-fourth of all its public school K-12 students with the basic skills of both reading and math, but that it was also leaving behind significant groups of harder-to-educate students. And substantial competent evidence showed that the student performance reflected in this evidence was related to funding levels. We stayed the issuance of our mandate to provide the legislature an opportunity to bring the state's education financing system into compliance with Article 6 of the Kansas Constitution, cautioning that any remedy should also comport with equity. Gannon v. State, 305 Kan. 850, 855-56, 390 P.3d 461 (2017) (Gannon IV). The legislature responded by passing Senate Bill 19.

**Fact:** PDF p. 4 — HOLDING: State has not met its burden on adequacy and equity

> We now face the following question: Based upon the issues the parties brought before us, has the State met its burden of showing that this remedial legislation meets Article 6's adequacy and equity requirements? We hold the State has not. Even though S.B. 19 arguably makes positive strides, the state's public education financing system still has not been shown by the State to be "reasonably calculated to have all Kansas public education students meet or exceed the standards set out in Rose [v. Council for Better Educ., Inc., 790 S.W.2d 186 (Ky. 1989)] and presently codified in K.S.A. 201[6] Supp. 72-1127." Gannon v. State, 298 Kan. 1107, 1170, 319 P.3d 1196 (2014) (Gannon I) (articulating the test for adequacy). Additionally, that system, through its structure and implementation, is not providing school districts with "reasonably equal access to substantially similar educational opportunity through similar tax effort." 298 Kan. at 1175 (articulating the test for equity).

**Fact:** PDF p. 5 — Remedy: June 30, 2018 deadline; State bears the burden

> Once legislation is enacted, the State will have to satisfactorily demonstrate to this court by June 30, 2018, that its proposed remedy brings the state's education financing system into compliance with Article 6 of the Kansas Constitution regarding the violations identified, i.e., both adequacy and equity.

**Fact:** PDF p. 5 — Years judicially declared inadequate

> Without counting today's decision, the education financing system has been judicially declared to be inadequately funded for at least 12 of the last 15 years—through school year 2016-2017.

**Fact:** PDF pp. 8-9 — Montoy: BSAPP history (figures as printed)

> This litigation acknowledged that the BSAPP when the SDFQPA was first implemented in 1992 was $3,600. Montoy III, 279 Kan. at 830. The State gradually increased BSAPP through small yearly increments until it reached $3,890 in 2002. At that time, the legislature had the results of a cost study it had commissioned by Augenblick and Myers (A & M), which proposed the state implement a BSAPP of $4,650 for 2001. 279 Kan. at 830. After our decision in Montoy II, the 2005 legislature responded by increasing BSAPP from $3,890 to $4,222 through a $63.3 million increase in state funding.

**Fact:** PDF p. 10 — Montoy: BSAPP reductions (prints a different base figure than other opinions; see conflicts)

> In fiscal year 2009 the BSAPP appropriation was reduced from the 2006 legislature's statutorily specified amount of $4,443 to $4,400. And although the 2009 legislature had initially established BSAPP at $4,492 for fiscal year 2010 and beyond, the actual appropriation for fiscal year 2010 was reduced to $4,012—a difference of $480 per pupil.

**Fact:** PDF p. 10 — Montoy IV: substantial compliance and dismissal

> Given these statutory provisions, we held that the new funding system constituted substantial compliance with our prior orders, so we dismissed the Montoy litigation. In relinquishing jurisdiction, we recognized that because the State's new funding provisions constituted a three-year plan it "may take some time before the full financial impact of the new legislation [was] known, a factor which would be important in any consideration of whether it provide[d] constitutionally suitable funding." Montoy IV, 282 Kan. at 26.

**Fact:** PDF p. 11 — Summary of Gannon I, equity cure and June 28, 2016 order

> In Gannon I, we affirmed the panel on equity and remanded for it to make determinations in the remedial phase. 298 Kan. at 1111. After its decisions, we resolved the equity issue through a series of decisions and orders followed by a special session of the legislature in June 2016 that produced additional school finance legislation and appropriations. We ultimately held that for the 2016-2017 school year, the legislative response cured the constitutional inequities identified in our previous decisions. Gannon, No. 113,267 (order dated June 28, 2016) (unpublished).

**Fact:** PDF p. 12 — Gannon IV summarized; S.B. 19 signed June 2017 (L. 2017, ch. 95)

> In response, three and a half months later in June 2017 the legislature enacted and the governor signed S.B. 19. See L. 2017, ch. 95.

**Fact:** PDF p. 12 — KSEEA: centerpiece of S.B. 19

> The centerpiece of S.B. 19 is the new Kansas School Equity and Enhancement Act (KSEEA), which establishes the formula through which most K-12 public education funds are obtained by Kansas school districts. L. 2017, ch. 95, §§ 3-48.

**Fact:** PDF p. 12 — KSEEA same basic formula and revenue streams as the SDFQPA

> The KSEEA contains the same basic finance formula and revenue streams as the SDFQPA immediately prior to its repeal—although some terminology is different.

**Fact:** PDF p. 13 — KSEEA: 20-mill levy, all remitted to the State

> The KSEEA also imposes the same mandatory 20-mill levy on each district's taxable tangible property. Compare L. 2017, ch. 95, § 14 with K.S.A. 2014 Supp. 72-6431. But all 20 mills are remitted to the State. L. 2017, ch. 95, § 14(c).

**Fact:** PDF p. 13 — KSEEA: BASE aid amounts (figures as printed)

> The BASE for school year 2017-2018 is $4,006 and for school year 2018-2019 is $4,128. Each year thereafter, the BASE is adjusted for inflation. L. 2017, ch. 95, § 4(e). The Kansas State Department of Education (KSDE) estimates the inflation adjustment will add $62 to the BASE in 2019-2020, raising it to $4,190.

**Fact:** PDF p. 13 — KSEEA: LOB cap of 33 percent; supplemental state aid readopted

> As with the SDFQPA, school districts can still impose an additional mill levy on district property to fund an LOB. Compare L. 2017, ch. 95, § 15 with K.S.A. 2014 Supp. 72-6433. But the state prescribed percentage—the statutory cap on the revenues it produces—is set at 33% of the school district's total foundation aid. L. 2017, ch. 95, § 15(k)(2). As under the SDFQPA, less wealthy districts still qualify for supplemental state aid to account for varying property wealth among the districts, and S.B. 19 generally readopts the same aid formula approved by this court. See L. 2017, ch. 95, § 17; Gannon IV, 305 Kan. at 878.

**Fact:** PDF p. 14 — KSEEA: 8-mill capital outlay levy and aid formula

> Districts can also still impose an additional levy of up to 8 mills for capital outlay expenses. L. 2017, ch. 95, § 89. And S.B. 19 readopts the same aid formula to equalize capital outlay funding between wealthy and poor districts that this court approved in Gannon v. State, 304 Kan. 490, 503, 372 P.3d 1181 (2016) (Gannon III) (for computing "school district capital outlay state aid"). L. 2017, ch. 95, § 50.

**Fact:** PDF p. 14 — State's new money claim (figures as printed)

> The State contends that through S.B. 19 it has reached constitutional compliance on adequacy. Specifically, S.B. 19 provides a BASE—the counterpart to the BSAPP of the former SDFQPA—of $4,006 per pupil for fiscal year 2018 (that began July 1, 2017), which is an increase of $154 from the BSAPP amount of $3,852 for fiscal years 2015 through 2017. When multiplied by the number of students, this contributes the bulk of the $194 million in the total "new money," i.e., the funding increase from fiscal year 2017. It also provides a BASE of $4,128 per pupil for fiscal year 2019, which contributes most of the approximately $97 million in new money for that fiscal year. BASE is to be adjusted annually thereafter by the average percentage increase in the consumer price index for all urban consumers in the Midwest region during the three immediately preceding years. L. 2017, ch. 95, § 4(e).

**Fact:** PDF p. 15 — New money over two fiscal years (figure as printed)

> For those two fiscal years, the total amount of money exceeding the fiscal year 2017 funding is approximately $292.5 million. The plaintiffs respond that these amounts are not constitutionally adequate.

**Fact:** PDF pp. 49-50 — Added at-risk dollars (figures as printed)

> The only information available to us shows there will be a total of 27 million additional at-risk dollars. This is the sum of the increased at-risk weighting ($23 million), the 10% floor ($2 million), and the preschool- aged at-risk funding ($2 million).

**Fact:** PDF p. 50 — Adequacy conclusion

> The State has not met its burden to satisfactorily demonstrate to this court that the K-12 public education financing system the legislature enacted, i.e., S.B. 19, is "reasonably calculated to have all Kansas public education students meet or exceed the standards set out in Rose [v. Council for Better Educ., Inc., 790 S.W.2d 186 (Ky. 1989)] and presently codified in K.S.A. 201[6] Supp. 72-1127." Gannon I, 298 Kan. at 1170.

**Fact:** PDF p. 51 — Equity test restated

> As our test for measuring equity under Article 6, "School districts must have reasonably equal access to substantially similar educational opportunity through similar tax effort." Gannon I, 298 Kan. at 1175.

**Fact:** PDF pp. 51-52 — Equity: not zero-tolerance

> This test does not require that wealth-based disparities between districts be measured under a zero-tolerance test or other mathematically precise standard because "equity [is] not necessarily the equivalent of equality." Gannon II, 303 Kan. at 710; see Gannon I, 298 Kan. at 1180, 1188. Instead, "[t]o violate Article 6, the disparities . . . must be unreasonable when measured by our test." 298 Kan. at 1180.

**Fact:** PDF p. 51 — Equity: four S.B. 19 features found inequitable

> We find merit in each of the plaintiffs' contentions after applying the equity test relevant to an Article 6 analysis.

**Fact:** PDF p. 2 — Syllabus 5: capital outlay uses

> Under the facts of this case, the State has not met its burden of establishing that school districts have reasonably equal access to substantially similar educational opportunity through similar tax effort after Senate Bill 19 expanded the authorized uses of the capital outlay fund.

**Fact:** PDF p. 2 — Syllabus 6: LOB procedures

> Under the facts of this case, the State has not met its burden of establishing that school districts have reasonably equal access to substantially similar educational opportunity through similar tax effort by imposing different procedures for certain districts to raise their maximum Local Option Budget (LOB).

**Fact:** PDF p. 2 — Syllabus 7: LOB equalization calculation

> Under the facts of this case, the State has not met its burden of establishing that school districts have reasonably equal access to substantially similar educational opportunity through similar tax effort after Senate Bill 19 changed the LOB equalization calculation.

**Fact:** PDF p. 3 — Syllabus 8: at-risk funding

> Under the facts of this case, the State has not met its burden of establishing that school districts have reasonably equal access to substantially similar educational opportunity through the at-risk funding procedures in Senate Bill 19.

**Fact:** PDF p. 76 — Remedy: no specific minimal amount set

> Consistent with our practice in this case, we decline to provide a specific minimal amount to reach constitutional adequacy. To do so would exalt funding over other constitutional considerations such as equity and structure.

**Fact:** PDF p. 77 — Inadequacy judicially declared 2002-2003 through 2018-2019

> Including today's decision, by our count inadequacy has been judicially declared to exist from school years 2002-2003 through 2018-2019, with the possible exception of three years of "substantial compliance" for "interim purposes."

**Fact:** PDF p. 77 — Stay of mandate to June 30, 2018 and warning

> while we stay the issuance of today's mandate through June 30, 2018, after that date we will not allow ourselves to be placed in the position of being complicit actors in the continuing deprivation of a constitutionally adequate and equitable education owed to hundreds of thousands of Kansas school children.

**Fact:** PDF p. 79 — Three 2016 rulings and the June 28, 2016 order

> Indeed, we ruled on different legislative enactments regarding Article 6 on three separate occasions over a five-month span in 2016. As set forth in Gannon III, 304 Kan. at 492, after the 2015 legislature passed CLASS, we held parts of it unconstitutionally inequitable on February 11, 2016. June 30 of that year was established as the date for the State to satisfactorily demonstrate that the legislature had complied with the equity requirement through remedial legislation or otherwise. Gannon II, 303 Kan. at 741. After the legislature responded with remedial legislation, on May 27 we held the LOB and supplemental general state aid provision to still be unconstitutionally inequitable. Gannon III, 304 Kan. at 492. After the governor called a special session of the legislature, it responded with additional remedial legislation on June 24 that he signed on June 27. Later that day the parties filed with this court a "Joint Stipulation of Constitutionally Equitable Compliance." Upon review, the next day, June 28, we pronounced the provision at issue to be constitutional.

**Fact:** PDF p. 80 — Briefing schedule

> No later than April 30, 2018, the parties' concurrent briefs addressing any legislative remedies of constitutional infirmities will be due in this court. Response briefs will be due May 10, and oral arguments will be conducted on May 22 at 9 a.m. The court's decision will be communicated by June 30.

**Fact:** PDF p. 80 — Jurisdiction retained; mandate stayed until June 30, 2018

> We retain jurisdiction over the State's appeal and stay the issuance of today's mandate until June 30, 2018.

**Fact:** PDF p. 80 — Participation

> BEIER and STEGALL, JJ., not participating. MICHAEL J. MALONE and DAVID L. STUTZMAN, Senior Judges, assigned.

**Fact:** PDF p. 80 — Partial dissent (Johnson, J.), joined by Rosen, J.

> I wholeheartedly agree with the majority's opinion that the current school finance scheme is inadequate and inequitable.

**Fact:** PDF p. 82 — Joinder

> ROSEN, J., joins the foregoing concurring and dissenting opinion.

**Fact:** PDF p. 82 — Partial dissent (Biles, J.): court unanimous on the holdings, differs on remedy

> BILES, J., concurring in part and dissenting in part: I agree Senate Bill 19 fails the constitutional tests for adequacy and equity in funding Kansas public schools. See Gannon v. State, 298 Kan. 1107, 1170, 1175, 319 P.3d 1196 (2014) (Gannon I) (articulating both tests). Our court is unanimous as to those holdings but differs on the timing and scope of remedy.

### C14. Gannon v. State, No. 113,267 (Kan. June 25, 2018) (Gannon VI), court's official copy

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam; Beier and Stegall, JJ., not participating)
- Date: June 25, 2018
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-vi-2018-06-25.txt
- Note: Owner downloaded the court's PDF (113267_1.pdf, 39 pages). Official reporter citation printed in Gannon VII: 308 Kan. 372, 420 P.3d 477 (2018) (Gannon VII, PDF p. 2).

**Fact:** PDF p. 1 — Syllabus 2: adequacy test (now codified at K.S.A. 72-3218)

> To determine compliance with the adequacy requirement in Article 6 of the Kansas Constitution, Kansas courts apply the test from Rose v. Council for Better Educ., Inc., 790 S.W.2d 186 (Ky. 1989), which establishes minimum standards for providing adequate education. More specifically, the adequacy requirement is met when the public education financing system for grades K-12—through structure and implementation—is reasonably calculated to have all Kansas public education students meet or exceed the standards set out in Rose and presently codified in K.S.A. 2017 Supp. 72-3218.

**Fact:** PDF p. 2 — Syllabus 4: State can comply by timely adjustments

> By timely making financial adjustments in response to the problems identified with the State's chosen remediation plan and its accompanying calculations and then by completing that plan, the State can bring the K-12 public education financing system into compliance with the adequacy requirement in Article 6 of the Kansas Constitution.

**Fact:** PDF p. 2 — Syllabus 6: equity cure of LOB procedures

> The State has shown its proposed remedy, under the present circumstances, complies with Article 6's equity requirement by eliminating the different procedures for certain school districts to raise their maximum Local Option Budget (LOB) that this court held were inequitable in Gannon v. State, 306 Kan. 1170, 402 P.3d 513 (2017) (Gannon V). Because it eliminates the previous disparate treatment, maintaining the protest petition procedure for a school board's adoption of an LOB greater than "the statewide average for the preceding school year as determined by the state board" does not create an equity violation.

**Fact:** PDF p. 2 — Syllabus 7: 15 percent minimum LOB

> The State has shown its proposed remedy, under the present circumstances, does not create an Article 6 equity violation by requiring all districts adopt an LOB that is at least 15% of the district's total foundation aid.

**Fact:** PDF p. 3 — Syllabus 8: transfers from LOB to at-risk and bilingual funds

> does not create an Article 6 equity violation by requiring districts transfer amounts from their LOB funds to their at-risk and bilingual education funds.

**Fact:** PDF p. 3 — Gannon V citation printed; later legislation

> PER CURIAM: Article 6, § 6(b) of the Kansas Constitution imposes a duty on the legislature to "make suitable provision for finance of the educational interests of the state." On October 2, 2017, we ruled that the State had not met its burden of showing that its remedial legislation—2017 Senate Bill 19 (S.B. 19)—met Article 6's adequacy and equity requirements. Gannon v. State, 306 Kan. 1170, 1172, 402 P.3d 513 (2017) (Gannon V).

**Fact:** PDF p. 4 — Stay and 2018 legislation (S.B. 423 and S.B. 61)

> We stayed the issuance of our mandate until June 30, 2018. We reasoned this gave the State ample time to satisfactorily demonstrate that its additional remedial legislation brought the K-12 public education financing system into constitutional compliance. 306 Kan. at 1182 (State bears burden of establishing constitutional compliance). And the 2018 legislature responded to Gannon V in April by passing 2018 Substitute for Senate Bill 423 (S.B. 423) and 2018 House Substitute for Senate Bill 61 (S.B. 61).

**Fact:** PDF p. 4 — HOLDING: adequacy not met under the State's plan

> But the State still has not met the adequacy requirement in Article 6 of the Kansas Constitution. Although it has expressed an intent to comply with the adequacy threshold discussed in Montoy v. State, 282 Kan. 9, 138 P.3d 755 (2006) (Montoy IV), it has failed to consistently implement its self-styled "Montoy safe harbor" plan of compliance described in the April 23, 2018, memo from the Kansas Legislative Research Department (KLRD) to legislative counsel. By timely making financial adjustments regarding problems identified below, however, the State can satisfactorily address the remaining constitutional infirmities in adequacy appearing in its chosen plan and particularly in the implementation.

**Fact:** PDF pp. 4-5 — Two inflation problems identified

> We discern two obvious problems arising from the April 23 memo: 1. The failure to adjust two years of funding for inflation through the approaching 2018-19 school year. Satisfactory adjustments would result in a higher amount of principal, i.e., more than the $522 million the memo calculates as yet owed to the school districts; and 2. The failure to adjust for inflation until the memo's calculated principal sum ($522 million, plus the adjustment referenced above) is paid in full, e.g., approximately five years. Satisfactory adjustments would result in more than that principal figure being paid during that span. But we acknowledge the first year of payment—for school year 2018-19—need not be adjusted because that inflation has already been accounted for in paragraph 1 above.

**Fact:** PDF p. 5 — HOLDING: equity cured

> As to equity, upon review of this remedial legislation, we conclude that under the present circumstances the State has corrected the Gannon V constitutional infirmities and has created no others, contrary to plaintiffs' current contentions.

**Fact:** PDF p. 5 — Jurisdiction retained; stay to June 30, 2019; KSEEA remains in temporary effect

> Because of the problems with adequacy we retain jurisdiction and stay the issuance of today's mandate until June 30, 2019, or until further order of the court. The Kansas School Equity and Enhancement Act (KSEEA)—enacted by S.B. 19—will remain in temporary effect. And S.B. 423 and S.B. 61 can go into temporary effect on the dates that legislation has scheduled—until further order of this court. This action acknowledges the State's position: that the 2018 legislature's efforts and the amount of money added to the financing system for the approaching school year should permit such an extension through the 2019 regular legislative session.

**Fact:** PDF p. 5 — History of the cuts and Montoy IV

> This lawsuit was filed in November 2010 after the State started making cuts to education funding. Those cuts began with a reduction to the $4,433 base aid amount for each student for school year (SY) 2008-09 (fiscal year 2009) which had been set by the 2006 Kansas legislature.

**Fact:** PDF p. 6 — Gannon I through CLASS

> In Gannon v. State, 298 Kan. 1107, 319 P.3d 1196 (2014) (Gannon I), we remanded the lawsuit to a three-judge panel for application of a refined test for adequacy. Later, in December 2014, the panel held the legislature unconstitutionally underfunded K-12 public education between fiscal years (FY) 2009 and 2012. The 2015 legislature quickly repealed its primary vehicle for school finance funding: the School District Finance and Quality Performance Act (SDFQPA). The SDFQPA had been enacted in 1992 and established a base aid formula which provided a fixed amount of funding for each student and adjusted that funding by various weightings, e.g., for "at-risk" students. The 2015 legislature replaced the SDFQPA with the Classroom Learning Assuring Student Success Act (CLASS). CLASS established "block grants" that froze funding levels for FY 2016 and FY 2017 at the FY 2015 level until CLASS expired on June 30, 2017. The panel held CLASS was also unconstitutional, and the State appealed.

**Fact:** PDF p. 6 — Gannon IV (cites 305 Kan. 850) and S.B. 19

> On March 2, 2017, this court held CLASS was constitutionally inadequate in both structure and implementation. Gannon v. State, 305 Kan. 850, 390 P.3d 461 (2017) (Gannon IV). The State was given until June 30, 2017, to enact remedial legislation. 305 Kan. at 919. And the 2017 legislature ultimately passed S.B. 19.

**Fact:** PDF pp. 6-7 — KSEEA and its new money (figures as printed)

> S.B. 19 enacted the KSEEA, which returned to the same basic finance formula and revenue streams as the SDFQPA. Gannon V, 306 Kan. at 1179. At the time, S.B. 19 was predicted to add $292.5 million in "new money" over two years—FY 2018 and FY 2019. 306 Kan. at 1181. But as discussed below, it actually added approximately $24.5 million more for a total of $317 million.

**Fact:** PDF p. 7 — Gannon V summarized; KSEEA codified at K.S.A. 72-5131 et seq.

> On October 2, 2017, this court generally approved the KSEEA. Gannon V, 306 Kan. 1170. But we held the State failed to meet its burden to satisfactorily demonstrate S.B. 19 was reasonably calculated to address the inadequate funding. 306 Kan. at 1212. We also held S.B. 19 created four equity violations that we discuss in greater detail below. This court stayed the mandate, allowing S.B. 19 to take effect but only until June 30, 2018. 306 Kan. at 1239. So the KSEEA temporarily became law and is now codified at K.S.A. 2017 Supp. 72-5131 et seq.

**Fact:** PDF pp. 7-8 — WestEd cost study scenarios (figures as printed)

> The legislature's WestEd cost study contained three funding scenarios for K-12 public education. These are: (1) compensatory support for Scenario A, which has a $6.438 billion cost estimate; (2) compensatory support for Scenario B, with a $6.719 billion cost estimate; and (3) no compensatory support, which has a $5.103 billion cost estimate. Considering the $4.652 billion the State spent in SY 2016-17, Scenario A would require an increase of $1.786 billion, Scenario B an increase of $2.067 billion, and the no compensatory support category an increase of $451 million annually.

**Fact:** PDF p. 8 — Plaintiffs' cost study (figure as printed)

> In turn, plaintiffs commissioned a cost study by JL Myers Consulting and Picus Odden & Associates (Myers-Picus Report). It concluded that an additional $1.58 billion was needed to reach constitutional compliance for SY 2017-18.

**Fact:** PDF p. 9 — 2016-17 spending and shares of revenue (figures as printed)

> As mentioned, during SY 2016-17, the State spent $4.652 billion in federal, local, and state funding on K-12 education. The figures fluctuate, but around 66% came from state aid, 26% was local revenue, and 8% was federal money. These expenditures were spread over 286 school districts, serving more than 489,000 students.

**Fact:** PDF p. 9 — "New money" scheduled by S.B. 19, S.B. 423 and S.B. 61 (figures as printed)

> According to a May 1, 2018, KLRD memo to legislative counsel, through the combination of 2017 S.B. 19, 2018 S.B. 423, and 2018 S.B. 61, the legislature scheduled adding a total of approximately $854 million in new money to the "state aid" portion of school funding. The first part of this scheduled funding increase—now estimated to be $317 million—was enacted through S.B. 19 for the recently ended 2017-18 school year and for the upcoming 2018-19 school year. The remainder was partially added by S.B. 19 but was primarily to be attributed to S.B. 423 and S.B. 61, and it is "phased-in" during the next five years: SY 2018-19 to SY 2022-23.

**Fact:** PDF p. 11 — KSEEA base aid amounts (figures as printed)

> For the recently completed SY 2017-18, S.B. 19 set the base aid amount at $4,006. K.S.A. 2017 Supp. 72-5132(e). In the SDFQPA's last year (SY 2014-15) the statutory base was $3,852. In the two intervening years—SY 2015-16 and SY 2016-17—no base aid amount exists for comparison because the block grants essentially froze funding at the SY 2014-15 levels regardless of enrollment changes. See Gannon IV, 305 Kan. at 854. For the upcoming SY 2018-19, S.B. 19 increased the statutory base aid from $4,006 to $4,128.

**Fact:** PDF p. 13 — S.B. 61 base aid schedule (figures as printed)

> With S.B. 61, the 2018 legislature increased S.B. 19's base aid for upcoming SY 2018-19 from $4,128 to $4,165. As for later years, it also enacted the following annual base aid increases: $4,302 for SY 2019-20; $4,439 for SY 2020-21; $4,576 for SY 2021- 22; and $4,713 for SY 2022-23. S.B. 61, § 4(e). Beginning in SY 2023-24, the base aid is to increase by the three-year rolling average of the consumer price index for all urban consumers (CPI-U) in the Midwest region as published by the bureau of labor statistics of the United States Department of Labor during the three immediately preceding school years.

**Fact:** PDF p. 13 — S.B. 423 special education (figures as printed)

> S.B. 423, § 1(a) added another $32.4 million for special education aid for SY 2018-19, bringing the total increase for that year to $44.4 million ($32.4 million plus $12 million from S.B. 19). Then it scheduled $7.5 million to be added each year thereafter until 2022-23.

**Fact:** PDF p. 14 — 15 percent mandatory minimum LOB

> As referenced earlier, S.B. 61 mandated all districts have an LOB "that is at least 15% of such school district's total foundation aid." S.B. 61, § 1(a). And S.B. 61, § 1(b) provided that this court shall consider the mandatory 15% LOB funds when determining whether funding is adequate, and the court may consider the remaining LOB funds for that purpose. According to the record on appeal, all school districts have previously adopted an LOB greater than 15%—suggesting this requirement will not generate any "new" money.

**Fact:** PDF p. 18 — "Montoy safe harbor" as the State describes it

> The State argues its remediation plan constitutionally funds education by reaching what it describes as the "Montoy safe harbor." According to the State, this constitutional refuge of structure and its implementation was established by this court in 2006 with our decision in Montoy IV, 282 Kan. 9.

**Fact:** PDF p. 22 — Court agrees the system can reach adequacy with adjustments

> And with some financial adjustments to the State's remediation plan, we basically agree that through structure— and particularly implementation—it can bring the K-12 system into compliance with the adequacy requirement in Article 6 of the Kansas Constitution. See Gannon I, 298 Kan. at 1199-1200 (stating adequacy test).

**Fact:** PDF p. 23 — State's calculation: SY 2009-10 formula with $4,492 base aid

> The remediation plan aimed to increase funding to reach this safe harbor by using the SY 2009-10 (FY 2010) school finance formula from the SDFQPA. According to the memo, the State began by determining how much state aid the old formula would generate with a $4,492 base aid amount—also from SY 2009-10—using current student enrollment and demographics to calculate eligibility for the weightings. Consistent with the State's rationale, the weightings "in the formula as it existed in school year 2009- 2010" were used. As a result, the calculation admittedly does not include the changes adopted when the KSEEA was enacted in 2017, such as funding for all-day kindergarten. This particular calculation resulted in a total aid amount of $3,108,690,821 for 2010, i.e., SY 2009-10.

**Fact:** PDF pp. 23-24 — State's calculation: total aid and target additional aid (figures as printed)

> As the memo's chart shows, this generated a total aid amount of $3,434,941,542. Next, the State reduced that amount by the state aid that was "already scheduled." So the State subtracted $2,817,090,821 for SY 2017-18 state aid, which included $31.223 million of virtual school state aid and $2,785.9 million in state foundation (base) aid. The State also subtracted $95,606,000—the scheduled increase for SY 2018-2019 under S.B. 19. This in turn generated a "total target additional aid," i.e., extra funding needed, of $522,244,721.

**Fact:** PDF p. 37 — Virtual school state aid question

> As for the memo's treatment of virtual school state aid, the State needs to explain whether it included that aid in the first step of its analysis when it generated the initial total aid amount of $3,108,690,821. Because if not, we are unable to conceive of a rationale for the State later deducting it to calculate the total target additional aid of $522,244,721.

**Fact:** PDF p. 36 — Conclusion on equity

> We have observed numerous times over the course of this case that while adequacy and equity are distinct components of Article 6, they do not exist in isolation from each other. See, e.g., Gannon I, 298 Kan. at 1199. So crafting a remedy in one area requires care that the balance in the other is not disrupted in the process. Upon our review, we conclude the State has shown that its proposed remedy, under the present circumstances, establishes that the K-12 public education financing system provided by the legislature through S.B. 19, S.B. 423, and S.B. 61 meets Article 6's equity requirement.

**Fact:** PDF p. 37 — Caution about reliance on LOB funds

> In being "mindful of the connection between equity and adequacy" when considering its cures, Gannon IV, 305 Kan. at 917, the State should continue to appreciate the dangers arising from an increased reliance upon LOB-generated funding (and less upon base-aid-generated funding) as it seeks to make suitable provision for finance of the educational interests of the state. See Gannon III, 304 Kan. at 501; see also Gannon V, 306 Kan. at 1203-06 ("the greater the reliance on LOB-generated funds, and the less the reliance on BASE-generated funds, the more the specter of unconstitutional structure looms").

**Fact:** PDF p. 38 — Jurisdiction retained; stay until June 30, 2019 or further order

> Because of the problems with adequacy we retain jurisdiction and stay the issuance of today's mandate until June 30, 2019, or until further order of the court.

**Fact:** PDF pp. 38-39 — Briefing schedule for 2019

> Toward that end, and consistent with our continuing jurisdiction, no later than April 15, 2019, the parties' concurrent briefs addressing any legislative remedies of constitutional infirmities will be due in this court. Response briefs will be due April 25, and oral arguments will be conducted on May 9 at 9 a.m. The court's decision will be communicated by June 30.

**Fact:** PDF p. 39 — Participation

> BEIER and STEGALL, JJ., not participating. MICHAEL J. MALONE and DAVID L. STUTZMAN, Senior Judges, assigned.

### C15. Gannon v. State, No. 113,267 (Kan. June 14, 2019) (Gannon VII), court's official copy

- Type: court opinion
- Issuer: Kansas Supreme Court (per curiam; Beier and Stegall, JJ., not participating)
- Date: June 14, 2019
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-vii-2019-06-14.txt
- Note: Owner downloaded the court's PDF (113267.pdf, 25 pages). Official reporter citation printed in the February 6, 2024 order: 309 Kan. 1185, 443 P.3d 294 (2019).

**Fact:** PDF p. 2 — Syllabus 3: remedy substantially complies with Gannon VI mandate

> The State has shown its proposed remedy substantially complies with our mandate from Gannon v. State, 308 Kan. 372, 420 P.3d 477 (2018).

**Fact:** PDF p. 2 — Syllabus 4: inherent power to enforce holdings

> Appellate jurisdiction carries with it the power to review a law and determine its constitutionality. By implication, this also includes the inherent power to protect that jurisdiction and enforce the holdings of the court.

**Fact:** PDF p. 2 — Gannon VI citation printed; equity met through later legislation

> PER CURIAM: Last June we held the State had resolved nearly all of the issues in this long-running school finance appeal. Gannon v. State, 308 Kan. 372, 420 P.3d 477 (2018) (Gannon VI).

**Fact:** PDF pp. 2-3 — Gannon VI: equity met

> We specifically concluded that through legislation enacted in 2017 and 2018, the State had met its burden of complying with the equity requirements of Article 6, § 6(b) of the Kansas Constitution (obligating the Legislature to "make suitable provision for finance of the educational interests of the state"). 308 Kan. at 373-74.

**Fact:** PDF p. 3 — Gannon VI: adequacy not met; inflation problems

> We further held that the State had not met § 6(b)'s adequacy requirement, although we acknowledged the State had "expressed an intent to comply with the adequacy threshold discussed in Montoy v. State, 282 Kan. 9, 138 P.3d 755 (2006) (Montoy IV)" through its self-styled "Montoy safe harbor" plan. 308 Kan. at 374. Specifically, we held the State needed to make timely financial adjustments in response to two inflation problems we identified to "satisfactorily address the remaining constitutional infirmities in adequacy appearing in its chosen plan and particularly in the implementation." 308 Kan. at 374.

**Fact:** PDF p. 3 — Stay and S.B. 16 (2019 House Substitute for S.B. 16), signed April 6, 2019

> Because of the problems with adequacy we retained jurisdiction and stayed the issuance of our mandate more than one year—until June 30, 2019—or further order of the court. We reasoned this gave the State ample opportunity to make those financial adjustments and reach constitutional compliance. The State now claims to have done so through legislative passage of 2019 House Substitute for Senate Bill 16 (S.B. 16), which the Governor signed into law on April 6, 2019.

**Fact:** PDF p. 3 — HOLDING: substantial compliance; jurisdiction retained

> We now hold that through S.B. 16's additional funding of its Montoy safe harbor plan, the State has substantially complied with our mandate from Gannon VI. And we retain jurisdiction to ensure continued compliance with that mandate.

**Fact:** PDF p. 4 — History: Montoy IV dismissal and the post-2006 cuts

> The Montoy litigation ended on July 28, 2006, when we held the State had enacted legislation in substantial compliance with our orders. Montoy IV, 282 Kan. at 24-25. And we dismissed the case. Before the State fully implemented the financial solution we accepted in Montoy IV, however, it started making significant cuts to education funding in school year (SY) 2008-09 (fiscal year 2009). The plaintiffs filed this lawsuit in 2010 in response to those cuts. After a 16-day bench trial, a three-judge district court panel concluded the State had failed to provide suitable funding for K-12 public education in violation of Article 6 of the Kansas Constitution.

**Fact:** PDF p. 4 — History: Gannon I, March 7, 2014

> On March 7, 2014, we remanded for the three-judge panel to apply a refined test for education adequacy partially based on Rose v. Council for Better Educ., Inc., 790 S.W.2d 186 (Ky. 1989), whose standards the Legislature essentially had codified in 2005. Gannon v. State, 298 Kan. 1107, 319 P.3d 1196 (2014) (Gannon I).

**Fact:** PDF p. 5 — History: CLASS (2015)

> On remand, the panel applied our refined test for adequacy and held the Legislature underfunded education between fiscal years (FY) 2009 and 2012. This decision led the 2015 Legislature to repeal its longstanding—and chief— vehicle for public school financing: the School District Finance and Quality Performance Act (SDFQPA). The Legislature replaced the SDFQPA with the Classroom Learning Assuring Student Success Act (CLASS). CLASS established block grants in place of the SDFQPA formula and froze funding levels for FY 2016 and FY 2017 at the FY 2015 level until CLASS was to expire on June 30, 2017. Upon review, the panel held CLASS also was unconstitutional. And the State again appealed to this court.

**Fact:** PDF p. 5 — History: 2016 decisions

> The next five months brought a series of legislative actions and this court's decisions solely on the issue of § 6(b)'s equity requirement. On February 11, 2016, we agreed with the panel that CLASS created constitutional equity violations. Gannon v. State, 303 Kan. 682, 368 P.3d 1024 (2016) (Gannon II). After later legislative action, we held on May 27, 2016, the inequities had not been cured. Gannon v. State, 304 Kan. 490, 372 P.3d 1181 (2016) (Gannon III).

**Fact:** PDF p. 6 — History: June 28, 2016 order

> Less than one month later, the Legislature revived the structure of the SDFQPA. The parties filed a joint stipulation agreeing the State was now in compliance with the constitutional equity requirement. By order filed June 28, 2016, we held the Legislature had satisfied our orders in Gannon I, Gannon II, and Gannon III regarding equity for SY 2016-17. We retained jurisdiction of the case and all issues and provided the parties time to brief and argue the adequacy portion of the litigation yet to be decided.

**Fact:** PDF p. 6 — History: Gannon IV (cites 305 Kan. 850)

> On March 2, 2017, we addressed the adequacy issues in Gannon v. State, 305 Kan. 850, 390 P.3d 461 (2017) (Gannon IV). There, we held the school finance system was constitutionally inadequate in both structure and implementation. In particular, the State had failed to show that the finance system was reasonably calculated to have all Kansas public education students meet or exceed the standards set out in Rose, 790 S.W.2d 186. We gave the State until June 30, 2017, to provide adequate funding. Gannon IV, 305 Kan. at 919.

**Fact:** PDF p. 6 — History: S.B. 19 and KSEEA (figure as printed)

> The 2017 Legislature responded to the adequacy structural violation by passing 2017 Senate Bill 19 (S.B. 19), which enacted the Kansas School Equity and Enhancement Act (KSEEA). It essentially provides a base aid formula for distributing education funds in the same way the SDFQPA had done. S.B. 19 also added $317 million over two years—FY 2018 and FY 2019.

**Fact:** PDF pp. 6-7 — History: Gannon V (cites 306 Kan. 1170)

> On October 2, 2017, we examined S.B. 19 in Gannon v. State, 306 Kan. 1170, 402 P.3d 513 (2017) (Gannon V), and rejected plaintiffs' claims that failure to fund three statutory requirements rendered S.B. 19's structure unconstitutional. Of significance to the issues now before us, although millions of dollars had been added, we also held the State had failed to meet its burden to satisfactorily demonstrate S.B. 19 was reasonably calculated to address the inadequate implementation of funding. And S.B. 19 created four equity violations. 306 Kan. at 1212-13. We stayed issuance of the mandate—allowing S.B. 19 to take effect—until June 30, 2018, giving the State sufficient time to provide adequate funding and cure the inequities. 306 Kan. at 1239.

**Fact:** PDF p. 7 — History: 2018 legislation (figures as printed)

> In response to the funding shortfall identified in Gannon V, the 2018 Legislature passed 2018 Substitute for Senate Bill 423 (S.B. 423) and 2018 House Substitute for Senate Bill 61 (S.B. 61). These bills amended the provisions of S.B. 19 enacted in 2017. Among other things, they scheduled adding $522 million over a five-year period—SY 2018-19 to SY 2022-23. Together with S.B. 19's funds, the Legislature was projected to add approximately $854 million over a six-year period.

**Fact:** PDF p. 7 — History: Gannon VI

> Based on the recent passage of S.B. 423 and S.B. 61, the State filed a notice of cure, which we reviewed on June 25, 2018, in Gannon VI. There, we held that under the present circumstances the State had corrected the Gannon V constitutional infirmities regarding equity and created no others. 308 Kan. at 374.

**Fact:** PDF p. 15 — Montoy safe harbor as accepted in Gannon VI

> After careful analysis, we accepted the State's Montoy safe harbor approach in Gannon VI and found its accompanying funding could be constitutionally adequate if the State made sufficient adjustments for inflation.

**Fact:** PDF p. 15 — Virtual school state aid accepted

> We accept the State's explanation. We hold it has met its burden to show that virtual state aid was included in the formula in SY 2009-10 (and thus for the purposes of the April 23, 2018 memo) even though it is no longer contained in the formula.

**Fact:** PDF p. 17 — Inflation shortfall computed (figures as printed)

> As presented by both parties, if the State had continued the calculations from the April 23, 2018 memo, the missing inflation amount on the total aid for SY 2017-18 would be $49,463,158 and for SY 2018-19 would be $50,175,428 for a combined total of $99,638,586. By adding this total to the $522.2 million already outlined and accepted in Gannon VI, the total principal amount of the State's Montoy safe harbor compliance plan becomes approximately $621.9 million.

**Fact:** PDF p. 18 — S.B. 61 BASE aid schedule quoted (statutory text)

> In 2018—through S.B. 61—the Legislature again increased base aid amounts to try to help bring school funding up to adequate levels under its Montoy safe harbor plan. In a departure from S.B. 19's method, the Legislature increased the base aid by specific amounts every year for a five-year remedial period, i.e., ending in SY 2022-23. Later years would have annual base aid general increases based on a particular CPI. S.B. 61 provides: "'Base aid for student excellence' or 'BASE aid' means an amount appropriated by the legislature in a fiscal year for the designated year. The amount of BASE aid shall be as follows: (1) For school year 2018-2019, $4,165 [increase of $37 from 2017 S.B. 19's $4,128]; (2) for school year 2019-2020, $4,302; (3) for school year 2020-2021, $4,439; (4) for school year 2021-2022, $4,576; (5) for school year 2022-2023, $4,713; and (6) for school year 2023-2024, and each school year thereafter, the BASE aid shall be the BASE aid amount for the immediately preceding school year plus an amount equal to the average percentage increase in the consumer price index for all urban consumers in the midwest region as published by the bureau of labor statistics of the United States department of labor during the three immediately preceding school years rounded to the nearest whole dollar amount." (Emphasis added.) K.S.A. 72-5132(e).

**Fact:** PDF p. 20 — S.B. 16 added about $90 million a year for four years (figures as printed)

> When the increased annual base aid figure is multiplied by the estimated total adjusted enrollment for that year, millions of additional dollars are produced. See Gannon I, 298 Kan. at 1112 (describing application of SDFQPA's similar formula). For SY 2019- 20, the State calculates the planned increase of $134 in base aid would produce approximately an additional $90 million. ($134 x 691,025 adjusted enrollment). Given similar annual base aid increases in each of the remaining three years of the State's plan—$130 for SY 2020-21, $130 for SY 2021-22, and $133 for SY 2022-23—they would each produce approximately $90 million more than the increases S.B. 61 provided for the same years.

**Fact:** PDF p. 23 — HOLDING: S.B. 16 substantially complies

> With that imprecision in mind, we hold the version of KSEEA in place with the adoption of S.B. 16 substantially complies with our orders expressed in Gannon VI, 308 Kan. at 374. S.B. 16 schedules annual increases to base aid figures over those increases contained in 2018's S.B. 61. Its planned addition of approximately $90 million per year for four years would cover the $100 million increase in principal—due to past and present inflation—from approximately $522 million to about $622 million. And by employing estimates and projections now available, it also protects against the devaluing effects of future inflation on the $622 million. At the end of those four years, that protection for the base aid is provided through indexing to a CPI standard. The legislative record establishes the sole reason for these increases was to provide for inflation as required by our order in Gannon VI. While the plaintiffs submit an alternative calculation, the adequacy test "rejects any litmus test that relies on specific funding levels to reach constitutional compliance." Gannon IV, 305 Kan. at 917. And we did not order specific levels or even prescribe a particular method for how to calculate any levels.

**Fact:** PDF p. 24 — Plaintiffs asked the court to keep jurisdiction until funding is phased in

> In response, the plaintiffs ask that we retain jurisdiction until all planned funding has been phased in successfully.

**Fact:** PDF p. 25 — Jurisdiction retained to ensure continued implementation

> While we do conclude S.B. 16's financial adjustments to the safe harbor plan bring the State into substantial compliance with our Gannon VI mandate, we retain jurisdiction to ensure continued implementation of the scheduled funding.

**Fact:** PDF p. 25 — Participation

> BEIER and STEGALL, JJ., not participating. MICHAEL J. MALONE and DAVID L. STUTZMAN, Senior Judges, assigned.

### C16. Gannon v. State, No. 113,267, Order (Kan. Feb. 6, 2024), court's official copy

- Type: court order
- Issuer: Kansas Supreme Court (majority; Rosen, J., dissenting; Stegall, J., not participating)
- Date: February 6, 2024
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-order-2024-02-06.txt
- Note: Owner downloaded the court's PDF (113267_7.pdf, 2 pages). The order prints no reporter citation for itself ("directs that this order be published in the official Kansas Reports").

**Fact:** PDF p. 1 — Retained jurisdiction to ensure S.B. 16 implementation; reporter citations for Gannon VI and VII

> In Gannon v. State, 309 Kan. 1185, 443 P.3d 294 (2019) (Gannon VII), the court retained jurisdiction to ensure continued legislative compliance with the school funding requirements of article 6, § 6(b) of the Kansas Constitution as mandated in Gannon v. State, 308 Kan. 372, 420 P.3d 477 (2018) (Gannon VI). In 2019 House Substitute for Senate Bill 16 (S.B. 16), the Legislature scheduled a series of incremental increases to the base aid for student excellence (BASE) culminating in school year 2022-2023. The court retained jurisdiction to ensure the State's implementation of the phased-in financial solution in S.B. 16, which solution the court accepted in Gannon VI.

**Fact:** PDF pp. 1-2 — State asks for the mandate; plaintiffs' position; mandate ordered

> The State now asks the court to issue the mandate, noting that the BASE increases have been implemented. The plaintiffs acknowledge the BASE increases and the Legislature's appropriation of funding for both school years 2023-2024 and 2024-2025 using the approved formula, but they argue no one can know whether these amounts are sufficient. Given the court's stated purpose was to retain jurisdiction to ensure implementation of the phased-in amounts and that has occurred, a majority of the court grants the State's motion. The court directs the Clerk of the Appellate Courts to issue the mandate instanter.

**Fact:** PDF p. 2 — Dissent (Rosen, J.)

> Justice Rosen dissents. Given the legislative history of school funding, Justice Rosen would deny the State's motion and continue to withhold the mandate.

**Fact:** PDF p. 2 — Governor's amicus application denied

> The court denies Kansas Governor Laura Kelly's application to file a brief amicus curiae under Supreme Court Rule 6.06 (2023 Kan. S. Ct. R. at 38). The court does not currently permit the filing of a brief by an amicus curiae when, as here, the court has not invited the parties to submit briefs on a motion. See Supreme Court Rule 5.01 (2023 Kan. S. Ct. R. at 31) (generally governing appellate motions practice).

**Fact:** PDF p. 2 — Publication; participation; date

> The court directs that this order be published in the official Kansas Reports. STEGALL, J., not participating. Dated this 6th day of February 2024.

### C17. Gannon v. State, No. 113,267 (15-113267-S), Mandate (filed Feb. 7, 2024), court's official copy

- Type: court order
- Issuer: Clerk of the Appellate Courts, Kansas Supreme Court
- Date: filed February 7, 2024
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-mandate-2024-02-07.txt
- Note: Owner downloaded a scan (113267-Mandate.pdf). The text is OCR with errors. Only passages that read cleanly are quoted; the main session compared every quote below with the scanned pages on 2026-12-19 and all match.

**Fact:** PDF p. 1 — case numbers

> Appellate Court No. 15-113267-S District Court No. 10CV1569

**Fact:** PDF p. 1 — first judgment (affirmed in part, reversed in part)

> it was ordered and adjudged by the Supreme Court that the judgment of the District Court be affirmed in part and reversed in part.

**Fact:** PDF p. 1 — May 27, 2016 ruling on Senate Substitute for House Bill 2655

> it was ordered and adjudged by the Supreme Court that Senate Substitute for House Bill 2655 is not in compliance with the February 11, 2016, opinion of this court and fails to remedy the constitutional infirmities in the Classroom Learning Assuring Student Success Act (Class),

**Fact:** PDF p. 1 — March 2, 2017 judgment affirmed

> AND WHEREAS, on March 2, 2017, on consideration of the appeal, it was ordered and adjudged by the Supreme Court that the judgment of the District Court be affirmed.

**Fact:** PDF p. 1 — ruling on Senate Bill 19

> that the State has failed to show that the remedial legislation, Senate Bill 19, meets the adequacy and equity

**Fact:** PDF p. 2 — equity ruling

> The State can bring the K-12 public education financing system into compliance by timely making financial adjustments to the problems identified. The State has shown its proposed remedy meets the equity requirement of Article 6.

**Fact:** PDF p. 2 — substantial compliance; jurisdiction retained

> that the State has shown its proposed remedy substantially complies with our mandate from Gannon v. State, 308 Kan. 372, 420 P.3d 477 (2018). We retain jurisdiction.

**Fact:** PDF p. 2 — command to execute the judgments

> YOU ARE THEREFORE COMMANDED, that without delay you cause execution to be had of the judgments of the Supreme Court, according to law.

### C18. Briefing Book 2027: Gannon v. State Overview and Timeline

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department (KLRD)
- Date: December 18, 2026
- URL: https://klrd.gov/2026/12/18/briefing-book-2027-gannon-v-state-overview-and-timeline/
- Accessed: 2026-12-19
- File: klrd-gannon-v-state-overview-timeline-2026-12-18.txt
- Note: Fetched with a plain request; text identical to the copy already in source-text. Staff summary, not a court document; where it differs from the opinions, the opinions control (see Not found / conflicts).

**Fact:** web page text — Scope: series beginning November 2010; jurisdiction released February 2024

> Gannon v. State is a series of court cases beginning in November 2010 that concern whether the Legislature was in violation of Article 6 of the Kansas Constitution by not constitutionally funding public K-12 schools in Kansas. In February 2024, the Kansas Supreme Court released jurisdiction of the cases after concluding that the matter was resolved. This memorandum describes the timeline of the court cases and summarizes each of the Supreme Court decisions.

**Fact:** web page text — Timeline: 2015 CLASS Act enacted

> 2015 Session: House Sub. for SB 7 , which repeals SDFQPA formula and enacts the Classroom Learning Assuring Student Success (CLASS) Act (also known as Block Grants), is enacted.

**Fact:** web page text — Timeline: bifurcation of equity and adequacy, July 2015

> July 2015: The Kansas Supreme Court bifurcates the issues of equity and adequacy. (The Court ruled on equity in Gannon II, Gannon III, Gannon V, and Gannon VI, and ruled on adequacy in Gannon IV, Gannon V, Gannon VI, and Gannon VII.)

**Fact:** web page text — Timeline: 2016 special session and June 2016 equity finding

> 2016 Special Session: Sub. for HB 2001, which addresses Supplemental State Aid inequities, is enacted. June 2016: The Court finds that 2016 Sub. for HB 2001 brought the State into compliance with equity, but the Court retained jurisdiction over the issue.

**Fact:** web page text — Timeline: S.B. 19 and its added funding (differs from the court's figure; see conflicts)

> 2017 Session: SB 19 is enacted, creating the Kansas School Equity and Enhancement Act (KSEEA), with a structure similar to that of the SDFQPA. The Legislature also adds approximately $217.0 million in additional funding for school year (SY) 2017-2018 and SY 2018-2019.

**Fact:** web page text — Timeline: 2018 legislation

> 2018 Session: Sub. for SB 423 and House Sub. for SB 61, which address the issues raised in Gannon V, are enacted. The Legislature adds $522.0 million in additional funding over five years starting in SY 2018-2019 through annual increases in BASE (Base Aid for Student Excellence) aid. The Legislature also addresses equity issues within capital outlay, Supplemental State Aid, at-risk weightings, and local option budgets for school districts.

**Fact:** web page text — Timeline: 2019 S.B. 16

> 2019 Session: House Sub. for SB 16 is enacted, which further increases BASE aid amounts for the subsequent four years, adding approximately $90.0 million per year for those four years and subsequently providing for adjustments based on the three-year average of the Consumer Price Index for all urban consumers (CPI-U) Midwest Index.

**Fact:** web page text — Timeline: October 2023 request and February 2024 order

> October 2023: The Kansas Attorney General requests the Kansas Supreme Court issue a mandate and release jurisdiction of the Gannon case, as the Legislature had completed its phase-in increases with SY 2022-2023. February 2024: The Kansas Supreme Court issues an order to issue the mandate, releasing jurisdiction over the Gannon cases.

**Fact:** web page text — KLRD summary of Gannon V

> The Court reviewed the constitutionality of KSEEA and held the State failed to demonstrate that KSEEA satisfied both the adequacy and equity components of Article 6. The Court held KSEEA satisfied the structure component of the adequacy test but not the implementation component, and that certain provisions violated the equity component. The Court extended its stay until June 30, 2018.

**Fact:** web page text — KLRD summary of Gannon VII

> The Court ruled that the State had shown 2019 House Sub. for SB 16 substantially complied with the Gannon VI mandate to make timely financial adjustments in response to the inflation-related issues identified in that decision, and the Court retained jurisdiction of the case to ensure continued implementation of the scheduled funding.

### C19. Petrella v. Brownback, 697 F.3d 1285 (10th Cir. 2012), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: U.S. Court of Appeals for the Tenth Circuit (Ebel, J.; before Gorsuch, Ebel and Holmes, JJ.)
- Date: October 18, 2012
- URL: https://static.case.law/f3d/697/html/1285-01.html
- Accessed: 2026-12-19
- File: petrella-v-brownback-697-f3d-1285-2012.txt
- Note: Lesser lead: a federal suit by Shawnee Mission parents against the local option budget (LOB) cap. HCAP metadata: https://static.case.law/f3d/697/CasesMetadata.json. No. 11-3098. The opinion labels the Kansas Supreme Court's opinions "Montoy I, II, III", numbered differently from the Kansas Supreme Court's own numbering (see conflicts).

**Fact:** 697 F.3d at 1287 — Date and docket

> No. 11-3098. United States Court of Appeals, Tenth Circuit. Oct. 18, 2012.

**Fact:** 697 F.3d at 1289 — Holding: standing; reversed

> In this litigation, Appellants, plaintiffs below, brought an action under 42 U.S.C. § 1983, challenging the statutory scheme by which the state of Kansas funds its public schools. The district court dismissed their suit for lack of standing. Exercising jurisdiction under 28 U.S.C. § 1291, we conclude that the Appellants have standing because their alleged injury — unequal treatment by the state— would be redressed by a favorable decision. Accordingly, we REVERSE.

**Fact:** 697 F.3d at 1289 — Description of the Kansas cases (court's numbering of Montoy)

> In 2005, the Kansas Supreme Court determined that the then-current school finance system (the School District Finance and Quality Performance Act, or “Act”) violated the state constitution because it “failed to make suitable provisions” for funding the public schools. See Montoy v. State, 278 Kan. 769, 120 P.3d 306, 310 (2005) (“Montoy I”)

**Fact:** 697 F.3d at 1291 — The LOB cap in the Act; plaintiffs; claims

> Appellants are students, and parents of students, in the Shawnee Mission Unified School District (“SMSD”). They filed this action under 42 U.S.C. § 1983 in the District of Kansas in December 2010, claiming that the LOB cap violated their federal Equal Protection and Due Process rights, as guaranteed by the Fourteenth Amendment to the United States Constitution.

**Fact:** 697 F.3d at 1296 — Result: standing found; severability and taxing-authority conclusions vacated

> Therefore, the district court did not need to determine, at this early stage, whether the challenged LOB cap can be severed from the Act, or whether, if not, other Kansas statutes confer taxing authority on individual school districts. Accordingly, we do not reach those questions, and we VACATE those portions of the district court’s order. Only if, on remand, the district court concludes that the LOB cap is unconstitutional, should it then determine whether the cap is severable under Kansas law, applying Kansas’s test for severability as articulated, for example, in Thompson v. KFB Insurance Co., 252 Kan. 1010, 850 P.2d 773, 782 (1993). See Davidson, 236 F.3d at 1195 (“In order to determine whether partial invalidation of a state statute is appropriate, federal courts look to state law.”). IV. CONCLUSION For the foregoing reasons, we hold that Appellants have standing to challenge the constitutionality of the LOB cap, regardless of whether the cap is severable from the rest of the Act. The district court’s dismissal for lack of standing is REVERSED

### C20. Petrella v. Brownback, 787 F.3d 1242 (10th Cir. 2015), via Harvard Caselaw Access Project

- Type: court opinion
- Issuer: U.S. Court of Appeals for the Tenth Circuit (Lucero, J.; before Kelly, Lucero and Hartz, JJ.)
- Date: June 1, 2015
- URL: https://static.case.law/f3d/787/html/1242-01.html
- Accessed: 2026-12-19
- File: petrella-v-brownback-787-f3d-1242-2015.txt
- Note: Lesser lead. HCAP metadata: https://static.case.law/f3d/787/CasesMetadata.json. Nos. 13-3334, 14-3023.

**Fact:** 787 F.3d at 1243 — Date and docket

> Nos. 13-3334, 14-3023. United States Court of Appeals, Tenth Circuit. June 1, 2015.

**Fact:** 787 F.3d at 1249 — Claims described

> Displeased with the outcome of school finance litigation in state court, plaintiffs, parents of students in the relatively wealthy Shawnee Mission School District (“SMSD”), seek federal intervention to upend decades of effort toward establishing an equitable school finance system in Kansas. Adopting a kitchen-sink approach, they claim that aspects of the state’s school financing regime violate their rights to free speech, to petition the government, to associate, to vote, to education, to equal protection of the laws, to direct the upbringing of their children, and to dispose of their property. Stripped to its pith, plaintiffs’ position is that the U.S. Constitution requires the state of Kansas to grant its political subdivisions unlimited taxing and budget authority.

**Fact:** 787 F.3d at 1249 — Result at the preliminary stage

> We discern no support for their novel and expansive claims. Exercising jurisdiction under 28 U.S.C. § 1292(a)(1), we affirm the district court’s orders denying plaintiffs’ motion for a preliminary injunction, granting in part defendants’ motions to dismiss, and denying reconsideration.

**Fact:** 787 F.3d at 1254 — Procedural history including Petrella I

> Plaintiffs hope to use the pro-tax sentiment in SMSD to raise their LOB, but are prevented from doing so by the LOB cap. In 2010 plaintiffs sued various Kansas state officials, seeking to enjoin enforcement of the LOB cap. The district court dismissed their suit for lack of standing. We reversed, in an opinion limited solely to the issue of standing. Petrella v. Brownback, 697 F.3d 1285, 1292 (10th Cir.2012)’ (“Petrella I”). On October 29, 2013, the district court denied plaintiffs’ motion for a preliminary injunction and their motion for summary judgment, and granted defendants’ motions to dismiss in part. Petrella v. Brownback, 980 F.Supp.2d 1293, 1296-97 (D.Kan.2013) (“Petrella II”). The district court dismissed the claims that were based on a theory that the LOB cap is subject to heightened scrutiny, but allowed plaintiffs’ claims under rational basis review to proceed. Id. at 1310. Plaintiffs filed a motion for reconsideration, and a notice of appeal. After the district court denied their motion for reconsideration, plaintiffs filed a second notice of appeal. We consolidated the appeals.

**Fact:** 787 F.3d at 1256 — Not moot: the LOB cap remains in place

> Despite the changes to Kansas’ system of school financing, the core elements challenged by plaintiffs remain. Although the SDFQPA formula has been replaced by block grants for the next two years, those grants are calculated primarily using the now-repealed SDFQPA formula. Id. at 272, § 4(b)(3). Perhaps most importantly, the LOB cap remains in place, though it has been slightly increased. Id. at 274, §§ 12(a), 13(a). In their response to defendants’ motion to supplement the record, plaintiffs argue that the slight increase in the cap is insufficient and that the higher cap continues to burden their constitutional rights. As outlined in our prior opinion in this case, the forms of relief potentially available to the plaintiffs should they prevail, including enjoining the LOB cap, see Petrella I, 697 F.3d at 1294-95, remain available. Because a ruling in favor of plaintiffs could provide them effectual relief, the case is not moot.

**Fact:** 787 F.3d at 1268 — Disposition

> We DISMISS plaintiffs’ challenge to the district court’s denial of summary judgment. We otherwise AFFIRM and REMAND for further proceedings. Defendants’ motion to supplement the record is GRANTED.

### C21. 4 Johnson County school districts take step toward suing Kansas over special education funding (KCUR, from Johnson County Post, by Kate Mays)

- Type: secondary
- Issuer: KCUR 89.3 (republishing Johnson County Post)
- Date: August 12, 2026
- URL: https://www.kcur.org/education/2026-08-12/4-johnson-county-school-districts-take-step-toward-suing-kansas-over-special-education-funding
- Accessed: 2026-12-19
- File: kcur-2026-08-12-johnson-county-districts-special-ed-suit.txt
- Note: News report. No suit had been filed as of this article. The Johnson County Post original (https://johnsoncountypost.com/2026/05/21/sped-funding-lawsuit-286874/) returned 403 to a plain request and was not retried. A search on December 19, 2026 found no report of a filed complaint after this date.

**Fact:** web page text — Coalition hired counsel; no suit filed

> The Kansas Public School Funding Coalition, which was formed earlier this year by Blue Valley Schools, De Soto School District, Olathe Public Schools and the Shawnee Mission School District, announced in May that it was looking into the possibility of suing the state of Kansas over 15 years of underfunding special education. At the time, the districts said they had “reached a tipping point.” This week, the coalition announced it selected Lathrop GPM, a law firm with offices across the country, including in Kansas City, Missouri, according to a statement released Tuesday. The coalition said it’s still preparing for possible legal action, and has not filed a suit.

**Fact:** web page text — Role of counsel

> Instead, Lathrop GPM will advise the districts on Kansas school finance issues, evaluate the legal and strategic timing for a potential suit and develop a legal strategy aimed at securing additional funding for both special and general education.

**Fact:** web page text — Statutory 92 percent excess-cost threshold and districts' claim (figures as printed)

> Under Kansas statute, the state is supposed to reimburse districts for 92% of the “excess costs” associated with special education. “Excess costs” refer to the average amount it takes to serve a student with special needs above what it costs to educate a student in general education. The districts say Kansas has failed to hit the statutorily required 92% threshold since 2011.

**Fact:** web page text — Session increase and the amount needed to reach the threshold (figures as printed)

> Lawmakers ultimately approved a $6 million increase. To hit the 92% threshold, $225 million would have needed to be added to the budget.

### C22. Johnson County school districts plan to sue state over lack of special education funding (Lawrence Journal-World, from Kansas Reflector, by Baya Burgess)

- Type: secondary
- Issuer: Kansas Reflector (republished by the Lawrence Journal-World)
- Date: May 22, 2026
- URL: https://www2.ljworld.com/news/schools/2026/may/22/johnson-county-school-districts-plan-to-sue-state-over-lack-of-special-education-funding/
- Accessed: 2026-12-19
- File: ljworld-kansas-reflector-2026-05-22-jocodistricts-plan-suit.txt
- Note: News report of the coalition's May 20, 2026 announcement. Also seen as leads only (not opened or not saved): the Sentinel (sentinelksmo.org), KSN (429 to a plain request), and the Johnson County Post original (403).

**Fact:** web page text — Four districts want to sue; coalition formed

> TOPEKA — Four Johnson County public school districts want to sue the state of Kansas for more than 15 years of inadequate special education funding. The districts formed the Kansas Public School Funding Coalition and are seeking legal counsel, they announced in a Wednesday press release. The coalition aims to secure adequate general and special education funding for every Kansas public school.

### Part C: Not found / conflicts

**Not found**

- Caldwell v. State (1972), Mock v. State (1991) and the Knowles remand ruling (1981): district court rulings, not in HCAP; known only through the later opinions quoted in C2 and C3. Not opened as separate documents.
- July 2005 Montoy orders (July 2, July 6 and July 8) and the April 15, 2005 order: no separate reported opinion in HCAP volumes 275 to 304 (index checked for "Montoy"; only 275 Kan. 145, 278 Kan. 765 (intervention), 278 Kan. 769, 279 Kan. 817, 282 Kan. 9). They are described in Montoy III and Montoy IV (C7, C8).
- June 28, 2016 order in Gannon (equity cured for 2016-17): the order itself was not opened; it is described in C12, C13 and C15. Also not found: the joint stipulation of June 27, 2016, and any court order dismissing the equity part beyond what those opinions say.
- Reporter pages for Gannon IV to VII in the court-site PDFs are slip-opinion pages; official Kansas Reports pages come only from later opinions' citations (305 Kan. 850; 306 Kan. 1170; 308 Kan. 372; 309 Kan. 1185).
- Any Kansas school finance suit filed or decided in 2024 to 2026: none found. A coalition of four Johnson County districts announced in May 2026 that it was preparing to sue over special education funding and in August 2026 said it had hired counsel and "has not filed a suit" (C21, C22). Blocked or failed plain requests: johnsoncountypost.com (403, bot check), ksn.com (429). Owner may check the Shawnee County docket and the coalition's statements by hand.
- kscourts.gov is blocked to automated requests; the official copies were supplied by the owner.

**Conflicts and discrepancies**

1. Montoy II parallel citation. HCAP prints 120 P.3d 306 (C6). Montoy III (C7) cites the same opinion as 102 P.3d 1160; Gannon IV (C12) also prints 102 P.3d 1160; Montoy IV (C8) and Gannon I (C9) print 120 P.3d 306. Both are quoted in the facts above.
2. Montoy numbering in federal court. The Tenth Circuit (C19) calls 278 Kan. 769 "Montoy I", 279 Kan. 817 "Montoy II" and 282 Kan. 9 "Montoy III"; the Kansas Supreme Court calls them Montoy II, III and IV, and calls 275 Kan. 145 Montoy I.
3. Page of the equity test in Gannon I. Gannon III (C11) cites it as 298 Kan. at 1174 (see its history passage), while Gannon II, Gannon V and HCAP place it at 1175. Pinpoints in this packet follow HCAP.
4. Base aid figure for 2008-09. Gannon V (C13) prints "$4,443"; Montoy IV, Gannon I and Gannon VI print $4,433 (C8, C9, C14). Quoted above for Gannon V; the others are in the facts for those opinions.
5. New money from S.B. 19. KLRD (C18) prints approximately $217.0 million for 2017-18 and 2018-19; Gannon VI (C14) prints $317 million (and says S.B. 19 was predicted to add $292.5 million, a figure quoted in Gannon V, C13); Gannon VII (C15) prints $317 million. KLRD also prints $522.0 million for 2018 where the court prints $522.2 million ($522,244,721 in Gannon VI).
6. Date of the Knowles trial court judgment. Knowles (C1) says the district judge entered judgment in February 1975 and quotes a journal entry referring to February 25, 1975; Gannon II (C3) cites the Chautauqua County ruling as January 6, 1975. Both are quoted above.
7. KLRD says the court released jurisdiction "after concluding that the matter was resolved" (C18). The February 6, 2024 order (C16) says only that the BASE increases had been implemented and the mandate should issue, with Justice Rosen dissenting.
8. Gannon I states the "adequacy test" in K.S.A. 2013 Supp. 72-1127; Gannon VI and VII cite the same standards as K.S.A. 72-3218 (recodified).


---

## Part D: Additions and checks by the main session

### D1. Fall 2026 Education Consensus Estimates, chart (p. 5)

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department, Division of the Budget, Department of Education
- Date: November 10, 2026 (chart updated 11/06/2026)
- URL: https://www.kslegislature.gov/li/b2025_26/committees/testimony/pdf/?apn=b2025_26/year2/other_committees/ctte_tf_edu_fund_task_force_1/testimony/published/ctte_tf_edu_fund_task_force_1_20261117_02_testimony.html
- Accessed: 2026-12-19
- File: tf-2026-11-17-fall-2026-education-consensus-memo.txt
- Note: Dollars in thousands except BASE. Columns were confirmed against the rendered page: FY 2027 Approved, FY 2027 Fall estimate, change, % change; FY 2028 estimate, change, % change; FY 2029 estimate, change, % change; then a final pair headed FY 2026 - FY 2028. So the approved FY 2027 share of excess cost is 65.3%, the fall estimate 64.7%, FY 2028 61.3%, FY 2029 58.4%. Other lines of this chart are in A55.

**Fact:** p. 5 — Statewide 20-mill levy, approved and estimated, FY 2027 to FY 2029

> 20 Mills 929,200 941,700 12,500 1.3% 979,500 37,800 4.0% 1,016,900 37,400 3.8% 87,700 9.3%

**Fact:** p. 5 — BASE, FY 2027 to FY 2029

> BASE $ 5,782 $ 5,778 (4) -0.1% $ 5,952 174 3.0% $ 6,129 $ 177 3.0% $ 347 6.0%

**Fact:** p. 5 — Special education aid as a percent of excess costs

> Percent of Excess Costs 65.3% 64.7% 61.3% 58.4%

**Fact:** p. 5 — Weighted FTE

> Weighted FTE Enrollment 664,000 651,000 (13,000) -2.0% 646,000 (5,000) -0.8% 646,000 - 0.0% (18,000) -2.8%

### D2. KSDE school finance history (statewide levy)

- Type: agency document
- Issuer: Kansas State Department of Education
- Date: see A56
- URL: https://www.ksde.gov/docs/default-source/sf/school-finance-historyeab4d8a2-28dd-4020-b797-00ba7d1def5c.pdf?sfvrsn=5d987fa3_2
- Accessed: 2026-12-19
- File: ksde-school-finance-history.txt
- Note: Adds to B1 and B2.

**Fact:** Reauthorization of the 20-mill rate

> The Legislature has reauthorized the 20 mill rate every two years since.

### D3. 2026 Composite Listing of New, Amended and Repealed Statutes (K.S.A. Order)

- Type: legislative staff analysis
- Issuer: Kansas Office of Revisor of Statutes
- Date: August 13, 2026
- URL: https://www.ksrevisor.gov/rpts/2026NewAmendsAndRepealsKSAOrder.pdf
- Accessed: 2026-12-19
- File: revisor-2026-amended-sections-by-ksa.txt
- Note: Read for chapter 72, articles 34, 35 and 51 to 54. The sections of the act listed as amended in 2026 are 72-5170, 72-5178 and 72-5179 (reporting sections); outside the act, 72-3422, 72-3422a, 72-3574 and 72-5462 also appear. 72-5176 (expiration), the definitions in 72-5132, the weighting sections (72-5148 to 72-5159) and 79-201x are not in the list. This supports the statement that the 2026 session did not amend the expiration or the weightings.

**Fact:** Title and date

> 2026 COMPOSITE LISTING OF NEW, AMENDED & REPEALED STATUTES (K.S.A. Order) August 13, 2026

**Fact:** Table rows for the act (columns extracted separately)

> 72-5170 (Supp.) 72-5170 (Supp.) 72-5170 (Supp.) 72-5170 (Supp.) 72-5178 (Supp.) 72-5178 (Supp.)

### D4. Amount of State Aid and Percent of Total Weighted FTE by Weighting, Fiscal Years 1993 - 2024

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: last updated May 29, 2025; posted for the Education Funding Task Force, April 21, 2026
- URL: https://www.kslegislature.gov/li/b2025_26/committees/testimony/pdf/?apn=b2025_26/year2/other_committees/ctte_tf_edu_fund_task_force_1/testimony/published/ctte_tf_edu_fund_task_force_1_20260421_13_testimony.html
- Accessed: 2026-12-19
- File: klrd-weighting-aid-table-fy1993-2024-transcribed.txt
- Note: Image-only PDF. The FY 2024 rows were transcribed by eye from an enlarged page; the script can only check the quote against that transcription. The owner compared the transcription with the PDF on 2026-12-20 and it matches. The table covers FY 1993 to FY 2024 and excludes special education. It combines low and high enrollment. Its "Amount of State Aid" is weighted FTE at BASE, so it is total foundation aid by weighting, not a state payment net of local foundation aid (my reading; the table does not define the term).

**Fact:** FY 2024 — BASE $5,088

> Fiscal Year 2024 | BASE $5,088 | Total Weighted FTE (excl SPED) 676,043.6 | $3,439,709,837

**Fact:** FY 2024 — Total Adjusted Enrollment

> Fiscal Year 2024 | Total Adjusted Enrollment | FTE 457,629.0 | $2,328,416,352 | 67.69%

**Fact:** FY 2024 — Low & High Enrollment Weighting

> Fiscal Year 2024 | Low & High Enrollment Weighting | FTE 54,147.8 | $275,504,006 | 8.01%

**Fact:** FY 2024 — Bilingual Weighting

> Fiscal Year 2024 | Bilingual Weighting | FTE 9,085.1 | $46,224,989 | 1.34%

**Fact:** FY 2024 — Career/Tech Ed Weighting

> Fiscal Year 2024 | Career/Tech Ed Weighting | FTE 9,884.8 | $50,293,862 | 1.46%

**Fact:** FY 2024 — At-Risk Weighting

> Fiscal Year 2024 | At-Risk Weighting | FTE 95,944.2 | $488,164,090 | 14.19%

**Fact:** FY 2024 — High Density At-Risk Weighting

> Fiscal Year 2024 | High Density At-Risk Weighting | FTE 14,766.6 | $75,132,461 | 2.18%

**Fact:** FY 2024 — School Facilities Weighting

> Fiscal Year 2024 | School Facilities Weighting | FTE 0.0 | $0 | 0.00%

**Fact:** FY 2024 — Transportation Weighting

> Fiscal Year 2024 | Transportation Weighting | FTE 22,073.9 | $112,312,003 | 3.27%

**Fact:** FY 2024 — Ancillary Weighting

> Fiscal Year 2024 | Ancillary Weighting | FTE 3,672.7 | $18,686,698 | 0.54%

**Fact:** FY 2024 — Cost of Living Weighting

> Fiscal Year 2024 | Cost of Living Weighting | FTE 8,809.5 | $44,822,736 | 1.30%

### D5. LOB Percentage Used for Kansas USDs during KSEEA

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: last updated April 21, 2026
- URL: https://www.kslegislature.gov/li/b2025_26/committees/testimony/pdf/?apn=b2025_26/year2/other_committees/ctte_tf_edu_fund_task_force_1/testimony/published/ctte_tf_edu_fund_task_force_1_20260421_09_testimony.html
- Accessed: 2026-12-19
- File: klrd-lob-percentage-fy2018-2026-transcribed.txt
- Note: Image-only PDF, statewide row transcribed by eye. The owner compared it with the PDF on 2026-12-20 and it matches. The row is labelled "Statewide Headcount Totals" and the document does not say it is the statewide average that the state board determines under K.S.A. 72-5143(j). Do not equate the two.

**Fact:** Statewide LOB percentage by year

> Statewide Headcount Totals | FY 2018 29.29% | FY 2019 29.56% | FY 2020 29.79% | FY 2021 31.03% | FY 2022 31.68% | FY 2023 31.57% | FY 2024 32.05% | FY 2025 32.33% | FY 2026 Estimate 32.39%

### D6. 2022 HB 2567 and L. 2022, ch. 94

- Type: bill
- Issuer: Kansas Legislature
- Date: approved May 16, 2022 (B27)
- URL: https://kslegislature.gov/li_2022/b2021_22/measures/documents/hb2567_enrolled.pdf
- Accessed: 2026-12-19
- File: bill-2022-hb2567-enrolled.txt
- Note: Sections 22, 23, 24 and 26 of the enrolled bill amend K.S.A. 72-5132, 72-5135, 72-5178 and 72-5462. The history lines of those four sections cite L. 2022, ch. 94, §§ 22, 23, 24 and 26. The match identifies HB 2567 as chapter 94; no opened source says so in words.

**Fact:** Section 22

> Sec. 22. On and after July 1, 2022, K.S.A. 2021 Supp. 72-5132 is hereby amended

**Fact:** Section 26

> Sec. 26. On and after July 1, 2022, K.S.A. 2021 Supp. 72-5462 is hereby amended

### Part D: Checks made

- **Mandate (C17):** all eight quotes were compared with the scanned pages by eye on 2026-12-19 and match.
- **KSDE aid rates (B21):** the rendered page confirms the column order: LOB Aid Rate 0.3253; B&I Prior 7/1/2015 0.2909; B&I After 7/1/2015 0.0292; B&I After 7/1/2022 0.0425; Capital Outlay 0.2954.
- **Full-text search:** every "not found" item in Parts A to C was searched again across all of source-text/. Three were found and are above (D1 levy amounts, D4 aid by weighting, D5 LOB percentages).
- **Proration of BASE:** "prorat", "insufficient to pay" and "reduce the BASE" do not occur in any saved section from 72-5131 to 72-5180. Only KLRD and KSDE describe it.

---

## Part E: Passages added while drafting (2026-12-20)

### E1. K.S.A. 79-1439, appraised and assessed value

- Type: statute
- Issuer: Kansas Office of Revisor of Statutes (ksrevisor.gov)
- Date: Current text as displayed 2026-12-20
- URL: https://www.ksrevisor.gov/statutes/chapters/ch79/079_014_0039.html
- Accessed: 2026-12-20
- File: ksa-79-1439.txt

**Fact:** 79-1439(a) — Property is appraised at fair market value

> (a) All real and tangible personal property which is subject to general ad valorem taxation shall be appraised uniformly and equally as to class and, unless otherwise specified herein, shall be appraised at its fair market value

**Fact:** 79-1439(b) — Classes of property are assessed at set percentages of value

> (b) Property shall be classified into the following classes and assessed at the percentage of value prescribed therefor:

### E2. KSDE school finance history, statewide levy from 1992-93 to 2014

- Type: agency document
- Issuer: Kansas State Department of Education
- Date: see A56
- URL: https://www.ksde.gov/docs/default-source/sf/school-finance-historyeab4d8a2-28dd-4020-b797-00ba7d1def5c.pdf?sfvrsn=5d987fa3_2
- Accessed: 2026-12-19
- File: ksde-school-finance-history.txt

**Fact:** PDF p. 11 — Two-year limit on the levy

> The uniform levy cannot be levied for more than two years as the Kansas Constitution generally provides that state property taxes can only be levied for two years at a time.

**Fact:** PDF p. 11 — Rate lowered to 20 mills by the 1998 Legislature; reauthorized every two years since

> The 1998 Legislature then amended the uniform levy for SY 1998-1999 by lowering the rate to 20 mills. The Legislature has reauthorized the 20 mill rate every two years since.

**Fact:** PDF p. 11 — Proceeds kept by districts through 2013-14, then remitted to the State Treasurer

> From SY 1992-1993 through SY 2013-2014 the proceeds from the uniform levy were retained by school districts. These proceeds were considered part of local effort and deducted when calculating a school district’s General State Aid entitlement. The 2014 Legislature required the revenue from the uniform levy to be remitted to the State Treasurer and to be deposited in the School District Finance Fund (SDFF). The funds are then distributed to school districts as part of their State Foundation Aid.

### E3. KLRD school finance memo (August 21, 2025), local option budget average

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: 2025-08-21
- URL: https://klrd.gov/wp-content/uploads/2025/09/KLRD-Kansas-School-Finance-System-Memo-Aug2025.pdf
- Accessed: 2026-12-19
- File: klrd-school-finance-system-memo-aug2025.txt
- Note: The 32.05 percent here equals the FY 2024 figure in D5, so for that year the D5 row and the statewide average under K.S.A. 72-5143(j) are the same number. The memo does not say so for other years.

**Fact:** PDF p. 13 — Statewide average local option budget, 2023-24

> Any school board can adopt an LOB up to the statewide average from the preceding school year. For school year 2023-2024, that statewide average was 32.05 percent.

**Fact:** PDF p. 8 — Every district has one of the two enrollment weightings

> All school districts receive either a low or high enrollment weighting.

### E4. Gannon VI, the four features of S.B. 19 held inequitable in Gannon V

- Type: court opinion
- Issuer: Kansas Supreme Court
- Date: 2018-06-25
- URL: https://kscourts.gov/Cases-Decisions/High-Interest-Cases/Luke-Gannon-v-State-of-Kansas
- Accessed: 2026-12-19
- File: gannon-vi-2018-06-25.txt

**Fact:** PDF p. 12 — The four features

> S.B. 19 also contained four provisions that this court later held were inequitable. Gannon V, 306 Kan. at 1213. They were: (1) adding a 10% at-risk floor, resulting in $2.5 million for two Kansas school districts; (2) allowing districts to pay utilities and property and casualty insurance from the capital outlay fund; (3) allowing districts to increase the LOB percentage up to the maximum based on protest petition and election procedures, while allowing districts already at the 33% to retain that authority; and (4) changing how the LOB state aid entitlement is calculated by using the prior year LOB instead of the current year LOB.

### E5. Division of the Budget, FY 2027 Comparison Report (July 30, 2026), special education

- Type: agency document
- Issuer: Kansas Division of the Budget
- Date: 2026-07-30
- URL: https://budget.kansas.gov/wp-content/uploads/FY2027_Comparison_Report-07.30.2026.pdf
- Accessed: 2026-12-19
- File: budget-fy2027-comparison-report-2026-07-30.txt
- Note: The table row on p. 69 gives state general fund then all funds for FY 2025 actual, FY 2026 approved and FY 2027 approved, in thousands. All funds includes federal money.

**Fact:** PDF p. 13 — FY 2027 amount and share of excess costs

> This level of state funding will provide just 65.3 percent of school districts’ special education excess costs. The statutory funding requirement for Special Education State Aid is 92.0 percent of excess costs.

**Fact:** PDF p. 69 — Special Education Aid row

> Special Education Aid 600,877 727,156 611,184 737,690 617,019 733,000

### E6. NCES, Revenues and Expenditures for Public Elementary and Secondary Education: FY 2024 (NCES 2026-008)

- Type: federal agency report
- Issuer: National Center for Education Statistics
- Date: 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-20
- File: nces-2026008-fy24-npefs-first-look.txt
- Note: Thousands of dollars. Table 1 columns: total, local, state, federal revenues; then expenditures. The owner pointed to the USAFacts page (E8), which uses this data. The PDF was read from the agency's file store; the URL above is the link on the NCES report page.

**Fact:** PDF p. 11, table 1 — Kansas revenues: total, local, state, federal

> Kansas 8,944,629 2,404,628 5,504,112 1,035,889 7,938,144 7,179,324 510,478 248,342

**Fact:** PDF p. 11, table 1 — United States revenues: total, local, state, federal

> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060

**Fact:** PDF p. 13, table 2 — Kansas total revenue per pupil, FY 2024: $18,500 (the state names and rows extract out of order; this row follows Iowa's)

> 17,576 18,187 3.5 18,500 1.7

**Fact:** PDF p. 13, table 2 — United States total revenue per pupil, FY 2024

> United States3 $20,273 $20,548 4 1.4 $21,065

**Fact:** PDF p. 17, table 4 — Students, Kansas

> Kansas 483,505 14,848

**Fact:** PDF p. 17, table 4 — Students, United States

> United States6 49,286,224 $17,644

**Fact:** PDF p. 28, table 10 — Kansas COVID-19 relief revenues: ESSER I, ESSER II, ARP ESSER

> Kansas 60 21,952 316,754

### E7. NCES, Digest of Education Statistics 2025, table 235.20 (school year 2022-23)

- Type: federal agency table
- Issuer: National Center for Education Statistics
- Date: prepared March 2026
- URL: https://nces.ed.gov/programs/digest/d25/tables/dt25_235.20.asp
- Accessed: 2026-12-20
- File: nces-digest-2025-table-235-20.txt
- Note: Columns: total; federal amount, per pupil, percent; state amount, percent; local amount, percent; property taxes amount, percent; other public amount, percent; private amount, percent.

**Fact:** Kansas row

> Kansas 8,161,979 718,801 1,473 8.8 5,260,559 64.5 2,182,619 26.7 1,391,511 17.0 631,851 7.7 159,256 2.0

### E8. USAFacts, How are public schools in Kansas funded?

- Type: secondary
- Issuer: USAFacts
- Date: updated September 30, 2026
- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/kansas/
- Accessed: 2026-12-20
- File: usafacts-kansas-school-funding-2026-09-30.txt

**Fact:** Shares by source, 2023-24

> In the 2023–2024 school year, the most recent year of available data, about 61.5% of Kansas public school funding came from state sources. Another 26.9% came through local programs, and the federal government provided the remaining 11.6%.

**Fact:** Page data behind the per-student chart, read from the page source (not in the saved text): Kansas local 4973.33, state 11383.78, federal 2142.46; US local 8954.43, state 9650.81, federal 2460.00. Dividing NCES table 1 by table 4 gives the same amounts.

### E9. Division of the Budget, FY 2027 Comparison Report: approved amounts in dollars

- Type: agency document
- Issuer: Kansas Division of the Budget
- Date: 2026-07-30
- URL: https://budget.kansas.gov/wp-content/uploads/FY2027_Comparison_Report-07.30.2026.pdf
- Accessed: 2026-12-19
- File: budget-fy2027-comparison-report-2026-07-30.txt
- Note: Schedule 4.1 (all funds), pp. 142-145, and the state general fund schedule, pp. 150-151. The last figure in each row is the approved budget.

**Fact:** p. 150 — Special education, state general fund, FY 2026

> Special Education Aid 611,184,052 -- -- -- 611,184,052

**Fact:** p. 151 — Special education, state general fund, FY 2027

> Special Education Aid 661,629,375 -- (44,610,557) -- 617,018,818

**Fact:** p. 151 — State foundation aid, state general fund, FY 2027

> State Foundation Aid 2,850,483,814 -- -- -- 2,850,483,814

**Fact:** p. 144 — Retirement contributions, school districts, FY 2026

> KPERS-School--USDs 520,823,579 -- -- -- 520,823,579

**Fact:** p. 145 — Retirement contributions, school districts, FY 2027

> KPERS-School--USDs 521,217,895 -- -- -- 521,217,895

### E10. KLRD, 2026 overview: retirement contributions

- Type: legislative staff analysis
- Issuer: Kansas Legislative Research Department
- Date: 2026-12-18
- URL: https://klrd.gov/2026/12/18/briefing-book-2027-overview-of-kansas-school-finance-system/
- Accessed: 2026-12-19
- File: klrd-overview-school-finance-2027.html.txt

**Fact:** The state pays the employer share

> The State pays the employer contributions to the Kansas Public Employees Retirement System (KPERS) for all KPERS-eligible school employees in Kansas.
