# New Hampshire source packet

Built January 1, 2027. Four parts: A formula and other programs; B history and recent law; C courts; D town data, courts and NCES (main session). Read in parts with `node scripts/sources/packet.mjs`.

## Retrieval notes

- Downloads went through `dl/get.py`, which reads robots.txt, waits between requests and stops after a refusal.
- Every nh.gov site except gc.nh.gov refuses scripts. Education, Revenue, the court docket, article 83 and Londonderry (Harvard) were read in the owner's Chrome. D1 to D7 and D15 rest on text copied or transcribed from the screen.
- On January 1, 2027 gc.nh.gov returned 403 on one guessed folder address (`/statstudcomm/committees/1506/`). `get.py` then stopped all requests to it. Nothing needed for the page was missing.
- ConVal (2025), Rand (2025) and the Rand trial orders were read in copies on party or advocacy sites. Cite the court's address.

## Cautions

- **SWEPT and state aid:** state totals count SWEPT as state aid (B21), so the state aid book's $1,079,599,564 (A52 to A54) is not state cash. For 2026-27 grants are $690,800,747.38 and SWEPT $364,075,715 (D2).
- **Rates:** RSA 198:40-a prints 2023 rates. Use D1 for 2026-27.
- **Extraordinary need thresholds:** the statute's printed figures are the 2025-26 figures (A52) plus 2 percent, and match D1. They are the 2026-27 figures.
- **Floor at zero:** in D1 and A52, not in RSA 198:41.
- **Towns whose SWEPT exceeds cost:** the Atlas count is 46 places, 8 with no students (D2); NHFPI says 40 for 2026-27 (B21) and 56 for 2025-26 (B22). Attribute any count.
- **ConVal:** two different 3-2 majorities (D9).
- **Rand:** the June 2025 ruling (D8) and the August 2025 trial order (D10) decided different claims.
- **Londonderry:** use D15, not the reprint (C3) or the 2017 synopsis (C4) on House Bill 616.
- **Opinions not read in full:** the 1998 to 2002 rulings and Londonderry II. C4 is a state lawyer's summary. Sirrell (D17) is from excerpts.
- **Tax cap results:** counts conflict (91, 93, at least 113). By owner ruling, give no count.
- **School tax cap law:** the ballot says "two-year period"; the section gives start years and expires January 1, 2032. Do not say how long an adoption lasts.
- **Freedom accounts:** 75:7, the contingency, was read only as amended (A38).
- **Other states:** no source compares New Hampshire with Wyoming or New Jersey directly.

## Part A. Formula and other programs

Built January 1, 2027. School year 2026-27 is state fiscal year (FY) 2027. Notes marked "Atlas" are the researcher's reading or arithmetic, not source text. Statute text is the General Court's chapter or section page as saved in `source-text/`; downloads went through `dl/get.py`.

## A: Findings to read first

- The formula in RSA 198:41, I is figured by municipality, not by school district: cost of adequacy on resident pupils (prior year), minus the SWEPT warrant, plus extraordinary need and fiscal capacity disparity grants.
- A simple "cost minus SWEPT plus targeted aid" account misses:
  - Where SWEPT exceeds cost, the municipality keeps it (76:8, II). The LBA description says the preliminary grant is zero; RSA 198:41 does not say so, and targeted aid is added after.
  - A hold harmless grant (80 percent of the FY2025 amount in FY2026-27) phases out by FY2034 (198:41, III).
  - Estimates cannot fall below 95 percent of the November estimate (198:41, V-VI).
  - Tuition-only municipalities get the lesser of the formula or actual current expense minus SWEPT (198:41, I-a).
  - From July 1, 2027, targeted aid is capped at $3,750 per pupil where municipal ADMR is 5,000 or more (198:41, I(e)).
  - Charter pupils are outside the municipal count and are paid separately, with an additional grant (198:38, 194-B:11).
  - Freedom account students are paid from the same fund at adequacy rates (194-F:2, I).
  - In cooperative districts the grant is netted against each town's share, and a negative share reduces the grant (195:14, I(d)).
  - The printed rates in 198:40-a are old; 198:40-d raises them 2 percent a year.

## A: Conflicts and oddities

1. RSA 198:40-f prints $11,730, $1,697,933 and $7,003,972/3. The LBA FY2026 description prints $11,500, $1,664,640 and $6,866,640, exactly 2 percent lower. The statute's source note dates a change to July 1, 2025 (2023, 79:154), which is the start of FY2026, yet paragraph III says the increases begin July 1, 2027. Which figures apply to 2026-27 needs the Department of Education.
2. The LBA description floors the preliminary grant at zero; RSA 198:41, I has no floor.
3. RSA 194-B:11, I(b)(1)(A) cites a 198:40-a, II(e) that does not exist as printed.
4. RSA 189:1-d, IV includes charter pupils in ADMR; RSA 198:38, I-a excludes them for funding.
5. The LBA description says the 2 percent increase was effective July 1, 2023; current RSA 198:40-d says "Beginning July 1, 2026". The older wording was not retrieved.

## A: Not found

- Single-section links: gc.nh.gov is now marked refused in the shared downloader (403 at https://gc.nh.gov/statstudcomm/committees/1506/, not one of these pages), so section links marked "not confirmed" were never tested. Confirmed: 193-E:1, 2, 2-a, 2-b, 198:40-a, 21-J:3, 21-J:35, 40:13, 49-C:33.
- education.nh.gov and my.doe.nh.gov (refused; not tried): FY2027 per-pupil rates, FY2027 grant estimates by municipality with the SWEPT column, extraordinary need parameters applied for FY2027, any certification under 2025, 75:7, the 2026-27 freedom account cap and enrollment.
- revenue.nh.gov (refused; not tried): the SWEPT rate for tax year 2026, equalized values, tax cap certifications and guidance.
- 2025 chapter 75 (SB 295) official text: the legislature's bill text pages returned "No bill text is on file" (ids 965 and 955) and the PDF address returned a form page, not a PDF. Section 7 is quoted as amended by 2025, 141:16.
- 2026 chapter 297 (amending 195:7, 195:18 and 194-F:2): not retrieved.
- RSA 49-D:3 and a statutory definition of "dependent school district": not retrieved or not found.
- Charter school payment totals: the State Aid Book has no charter program line, and does not say whether adequacy totals include charter payments.

## A: Adequate education and the student count

### A1. RSA 193-E:1: policy of shared responsibility

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1998, 389:1. 2005, 257:15. 2007, 270:3. 2016, 84:6, eff. July 18, 2016. 2026, 19:1, eff. May 26, 2026.
- URL: https://gc.nh.gov/rsa/html/XV/193-E/193-E-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/193-E/193-E-1.htm (confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 193-E:1, I-II
- File: rsa193e.txt
- Note: Amended by 2026, ch. 19 (effective May 26, 2026).

**Fact:** Policy: what public education is to provide

> I. It is the policy of the state of New Hampshire that public elementary and secondary education shall provide all students with the opportunity to acquire the knowledge and skills necessary to prepare them for successful participation in the social, economic, scientific, technological, and political systems of a free government, now and in the years to come; an education that is consistent with the state-established academic standards, and school district or school curriculum.

**Fact:** Shared state and local responsibility; local units are "indivisible from the state"

> II. Respecting New Hampshire's long tradition of community involvement, it is the purpose of this chapter to ensure that appropriate means are established to provide an adequate education through an integrated public education system of shared responsibility between state and local government, in recognition of the fact that local governmental entities, including school districts, are created by the state, receive their authority to act and operate from the state, and are therefore indivisible from the state for the purposes of providing an adequate education. In this system, the state and local governmental entities function collectively to ensure that an adequate version of the academic program defined in RSA 193-E:2-a is provided to New Hampshire pupils.

**Fact:** How money is raised and spent is declared a political policy matter

> How the state and its local governmental entities choose to raise, allocate, and spend financial resources to implement this integrated public education system is a political policy matter reserved to legislative and executive judgment and control.

### A2. RSA 193-E:2: criteria for an adequate education

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1998, 389:1. 2005, 257:15. 2007, 270:3, eff. June 29, 2007. 2020, 29:12, eff. Sept. 21, 2020. 2021, 210:2, Pt. V, Secs. 1 and 2, eff. Oct. 9, 2021.
- URL: https://gc.nh.gov/rsa/html/XV/193-E/193-E-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/193-E/193-E-2.htm (confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 193-E:2, I-VII
- File: rsa193e.txt

**Fact:** The seven criteria

> An adequate education shall provide all students with the opportunity to acquire: I. Skill in reading, writing, and speaking English to enable them to communicate effectively and think creatively and critically. II. Skill in mathematics and familiarity with methods of science to enable them to analyze information, solve problems, and make rational decisions. III. Knowledge of the biological, physical, and earth sciences, including environmental sciences that investigate the complex interaction of physical, chemical, and biological processes that take place on the earth, to enable them to understand and appreciate the world and the engineering, socio-economic, and geopolitical challenges around them. IV. Knowledge of civics and government, economics, geography, history, and Holocaust and genocide education to enable them to participate in the democratic process and to make informed choices as responsible citizens. V. Grounding in the arts, languages, and literature to enable them to appreciate our cultural heritage and develop lifelong interests and involvement in these areas. VI. Sound wellness and environmental practices, including outdoor recreation, to enable them to enhance their own well-being, as well as that of others. VII. Skills for lifelong learning, including interpersonal, environmental education, and technological skills, to enable them to learn, work, communicate, and participate effectively in a changing society and environment.

### A3. RSA 193-E:2-a: substantive content of an adequate education

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2007, 270:2. 2016, 84:7. 2017, 252:1, eff. Sept. 16, 2017. 2018, 224:1, eff. Aug. 7, 2018; 269:2, eff. Aug. 17, 2018; 274:1, eff. Aug. 17, 2018; 280:1, eff. Aug. 20, 2018. 2019, 346:109, eff. Jan. 1, 2020. 2020, 37:4, XVI, eff. July 29, 2020. 2022, 109:3, eff. July 26, 2022; 273:1, 2, eff. Aug. 23, 2022. 2024, 186:1, eff. Sept. 10, 2024. 2026, 19:2, eff. May 26, 2026; 203:1, eff. Aug. 19, 2026; 256:4, eff. July 1, 2027.
- URL: https://gc.nh.gov/rsa/html/XV/193-E/193-E-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/193-E/193-E-2-a.htm (confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 193-E:2-a, I, IV(a)
- File: rsa193e.txt
- Note: Paragraphs V(a) and VI have a second version effective July 1, 2027 (curriculum frameworks give way to academic standards).

**Fact:** Adequacy is defined as the school approval standards in eleven learning areas

> I. (a) An adequate education shall be defined and identified as the school approval standards in the following learning areas: (1) English/language arts and reading. (2) Mathematics. (3) Science. (4) Social studies, including civics, government, economics, geography, history, and Holocaust and genocide education. (5) Arts education, including music and visual arts. (6) World languages. (7) Health and wellness education, including a policy for violations of RSA 126-K:8, I(a). (8) Physical education. (9) Engineering and technologies including technology applications. (10) Personal finance literacy. (11) Computer science.

**Fact:** Skills integrated into the learning areas

> (b) Teachers shall use academic and applied instruction to teach the learning areas under subparagraph (a). The following skills shall be integrated into the learning areas: (1) Computer use and digital literacy. (2) Logic and rhetoric.

**Fact:** The school approval standards are the "opportunity"; the legislature reviews them at least every 10 years; rule changes need legislative adoption

> IV. (a) The minimum standards for public school approval for the areas identified in paragraph I shall constitute the opportunity for the delivery of an adequate education. The general court shall periodically, but not less frequently than every 10 years, review, revise, and update, as necessary, the minimum standards identified in paragraph I and shall ensure that the high quality of the minimum standards for public school approval in each area of education identified in paragraph I is maintained. Changes made by the board of education to the school approval standards through rulemaking after the effective date of this section shall not be included within the standards that constitute the opportunity for the delivery of an adequate education without prior adoption by the general court.

### A4. RSA 193-E:2-b: cost of an adequate education

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2007, 270:2. 2012, 264:1, VII, eff. Aug. 17, 2012.
- URL: https://gc.nh.gov/rsa/html/XV/193-E/193-E-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/193-E/193-E-2-b.htm (confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 193-E:2-b, I-II
- File: rsa193e.txt

**Fact:** The legislature determines the resources and revisits them at least every 10 years

> I. The general court shall use the definition of the opportunity for an adequate education in RSA 193-E:2-a to determine the resources necessary to provide essential programs, considering educational needs. The general court shall make an initial determination of the necessary specific resource elements to be included in the opportunity for an adequate education. II. The general court shall create a process for the periodic determination of the specific resource elements essential to providing the substantive educational content of an adequate education. This review should occur no less frequently than every 10 years.

### A5. RSA 189:1-d: attendance and membership definitions

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1993, 322:5. 2003, 241:9. 2008, 354:1. 2009, 297:1, eff. Sept. 29, 2009.
- URL: https://gc.nh.gov/rsa/html/XV/189/189-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/189/189-1-d.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 189:1-d, III-IV
- File: rsa189.txt

**Fact:** ADMA is a half-day membership average

> III. "Average daily membership in attendance" means the aggregate half-day membership of pupils attending schools operated by a school district divided by the number of half-days of instruction offered. The average daily membership in attendance for preschool and kindergarten pupils shall be divided by the number of instructional days offered to higher-level elementary grades.

**Fact:** ADMR counts resident pupils, wherever the district or state assigns them, including charter pupils (but see 198:38, which drops charter pupils for funding)

> IV. "Average daily membership in residence" means the average daily membership in attendance of pupils who are legal residents of the school district pursuant to RSA 193:12 or RSA 193:27, IV and attend a state-approved public or nonpublic school as assigned by the school district in which the pupil resides, or by the state, or attend an approved chartered public school.

### A6. RSA 198:38: definitions for adequate education aid

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1999, 17:41; 65:1; 281:12. 2002, 260:1. 2003, 241:3, 6. 2004, 200:3. 2005, 257:5. 2006, 191:3, eff. July 29, 2006. 2008, 173:4, eff. July 1, 2009. 2011, 258:10, eff. July 1, 2011. 2012, 198:1, 2, eff. July 1, 2012. 2015, 251:1, eff. Sept. 11, 2015. 2016, 8:1, eff. Mar. 16, 2016. 2019, 346:232, eff. July 1, 2019 at 12:01 a.m. 2022, 175:3, eff. July 1, 2022. 2024, 99:1, eff. Sept. 1, 2024.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-38.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:38
- File: rsa198.txt

**Fact:** ADMA for funding: excludes charter pupils

> I. (a) "Average daily membership in attendance" or "ADMA" means the average daily membership in attendance, as defined in RSA 189:1-d, III, of pupils in kindergarten through grade 12, in the determination year. ADMA shall only include pupils who are legal residents of New Hampshire pursuant to RSA 193:12 and educated at school district expense which may include public academies or out-of-district placements. For the purpose of calculating funding for municipalities, the ADMA shall not include pupils attending chartered public schools, but shall include pupils attending a charter conversion school approved by the school district in which the pupil resides.

**Fact:** ADMR for funding: residents educated at district expense, charter pupils excluded

> I-a. (a) "Average daily membership in residence" or "ADMR" means the average daily membership in residence, as defined in RSA 189:1-d, IV, of pupils in kindergarten through grade 12, in the determination year. ADMR shall only include pupils who are legal residents of New Hampshire pursuant to RSA 193:12 and educated at school district expense which may include public academies or out-of-district placements. For the purpose of calculating funding for municipalities, the ADMR shall not include pupils attending chartered public schools, but shall include pupils attending a charter conversion school approved by the school district in which the pupil resides.

**Fact:** Home-educated pupils add 0.15 per course (grades 7-12)

> (b) For the purpose of calculating ADMR, each pupil who is home educated in compliance with RSA 193-A and who is enrolled in a school board approved public school academic course in grades 7 through 12 shall count as an additional 0.15 pupil for each such academic course taken in a public school.

**Fact:** Determination year is the prior school year

> IV. "Determination year" means the school year immediately preceding the school year for which aid is determined. Unless otherwise indicated, determination year data shall be used to calculate aid.

**Fact:** English language learner

> VI. "English language learner" means a pupil who has a predominant language other than English or who is educationally disadvantaged by a limited English proficiency, and who participated in the annual assessment of English language proficiency required of such pupils by the Elementary and Secondary Education Act, 20 U.S.C. section 6311 (b)(7).

**Fact:** Municipality, free or reduced-price meal pupil, school district

> VI-a. "Municipality" means a city, town, or unincorporated place. VII. "Pupils eligible for a free or reduced-price meal" means pupils in kindergarten through grade 12 who are eligible for the federal free or reduced-price meal program. No pupil or school shall be required to participate in the federal free or reduced price meal program. VIII. "School district" means school district as defined in RSA 194:1 and shall include cooperative school districts as defined in RSA 195:1, I.

## A: Cost, grants and payment

### A7. RSA 198:40-a: cost of an opportunity for an adequate education

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2005, 257:6, eff. July 1, 2005 at 12:02 a.m. 2008, 173:5, eff. July 1, 2009. 2011, 258:2, eff. July 1, 2011. 2012, 198:4-6, eff. July 1, 2012. 2016, 8:2, eff. Mar. 16, 2016. 2017, 100:2, eff. Aug. 7, 2017. 2022, 175:4, eff. July 1, 2022. 2023, 79:150, eff. July 1, 2023. 2026, 19:3, eff. May 26, 2026.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-40-a.htm
- Accessed: 2027-01-01
- Pinpoint: RSA 198:40-a, I-III
- File: rsa198-40-a.txt
- Note: The printed rates are not the current rates. See A11 (2 percent yearly increase) and the state aid book (FY2026 rates).

**Fact:** Statute rates; department adjusts them under 198:40-d

> I. For the biennium beginning July 1, 2023, the annual cost of providing the opportunity for an adequate education as defined in RSA 193-E:2-a shall be as specified in paragraph II. The department shall adjust the rates specified in this paragraph in accordance with RSA 198:40-d.

**Fact:** Base cost $4,100; added $2,300 (free or reduced-price meals), $800 (English learners), $2,100 (special education)

> II. (a) A cost of $4,100 per pupil in the ADMR, plus differentiated aid as follows: (b) An additional $2,300 for each pupil in the ADMR who is eligible for a free or reduced price meal anytime during the determination year; plus (c) An additional $800 for each pupil in the ADMR who is an English language learner anytime during the determination year; plus (d) An additional $2,100 for each pupil in the ADMR who is receiving special education services anytime during the determination year.

**Fact:** All differentiated aid counts toward the cost; cost is figured for each municipality on resident pupils

> III. The sum total calculated under paragraph II shall be computed toward the cost of an adequate education, defined in RSA 193-E:2-a, including all differentiated aid. The department shall determine the cost of an adequate education, as defined in RSA 193-E:2-a, for each municipality based on the ADMR of pupils who reside in that municipality.

### A8. RSA 198:40-d: annual adjustment

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2008, 173:8, eff. July 1, 2011. 2011, 258:8, eff. July 1, 2011 at 12:01 a.m. 2016, 8:3, eff. Mar. 16, 2016. 2022, 175:5, eff. July 1, 2022. 2023, 79:151, eff. July 1, 2023. 2025, 141:223, eff. July 1, 2026.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-40-d.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:40-d
- File: rsa198.txt
- Note: Atlas arithmetic, not source text: FY2026 rates in the state aid book ($4,265.64; $2,392.92; $832.32; $2,184.84) times 1.02, rounded up, give FY2027 rates of $4,351; $2,441; $849; $2,229. Confirm against the Department of Education.

**Fact:** 2 percent a year from July 1, 2026, rounded up to the next whole dollar

> Beginning July 1, 2026, and every year thereafter, the department of education shall adjust the following with an increase of 2 percent annually, rounded up to the nearest whole dollar: I. Per pupil costs in RSA 198:40-a, II; and II. Chartered public school additional grants under RSA 194-B:11, I(b)(1)(A) and (B).

### A9. RSA 198:40-f: extraordinary need grants

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2022, 318:1, eff. July 1, 2022. 2023, 79:153, eff. July 1, 2023; 79:154, eff. July 1, 2025. 2025, 141:224, eff. July 1, 2026.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-40-f.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:40-f, I-III
- File: rsa198.txt

**Fact:** Grant by equalized valuation per meal-eligible pupil: $11,730 at or below $1,697,933; sliding; none at $7,003,973 or more

> I. In addition to aid for the cost of the opportunity for an adequate education provided under RSA 198:40-a, each year the commissioner shall calculate an extraordinary need grant for schools and provide that amount of aid to a municipality's school districts as follows: (a) A municipality with an equalized valuation per pupil eligible to receive a free or reduced-priced meal of $1,697,933 or less shall receive $11,730 per pupil eligible to receive a free or reduced-price meal in the municipality's ADMR. (b) A municipality with an equalized valuation per pupil eligible to receive a free or reduced-price meal between $1,697,934 and $7,003,972 shall receive a grant equal to $0.00221069 for each dollar of difference between its equalized valuation per pupil eligible to receive a free or reduced-price meal and $7,003,972 for each pupil eligible to receive a free or reduced-price meal in the municipality's ADMR. (c) A municipality with an equalized valuation per pupil eligible to receive a free or reduced-price meal of $7,003,973 or more shall not receive an extraordinary need grant.

**Fact:** Floor, ceiling, factor, maximum

> II. In this section: (a) "Grant floor" means $1,697,933 in equalized valuation per free or reduced-price meal pupil. (b) "Grant ceiling" means $7,003,973 in equalized valuation per free or reduced-price meal pupil. (c) "Factor" means $0.00221069 for each dollar difference between equalized valuation per free or reduced-price meal pupil. (d) "Maximum grant" means $11,730 per free or reduced-price meal pupil.

**Fact:** 2 percent increases from July 1, 2027

> III. The extraordinary needs grants shall be calculated using the formula described in paragraph I, however, beginning July 1, 2027, and every year thereafter, the grant floor, grant ceiling, and maximum grant shall be increased by 2 percent. The factor shall be readjusted by taking the newly adjusted maximum grant and dividing by the difference between the grant floor and grant ceiling.

### A10. RSA 198:40-g: fiscal capacity disparity aid

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2025, 141:225, eff. July 1, 2026.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-40-g.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:40-g
- File: rsa198.txt
- Note: New section, effective July 1, 2026 (2025, ch. 141).

**Fact:** $1,250 per pupil at or below $1,000,000 equalized valuation per pupil; sliding to $1,599,999; none at $1,600,000 or more

> I. In addition to aid for the cost of the opportunity for an adequate education provided under RSA 198:40-a, each year the commissioner shall calculate a fiscal capacity disparity aid grant for schools and provide that amount of aid to a municipality's school districts as follows: (a) A municipality with an equalized valuation per pupil of $1,000,000 or less shall receive $1,250 per pupil eligible in the municipality's ADMR. (b) A municipality with an equalized valuation per pupil between $1,000,001 and $1,599,999 shall receive a grant equal to $0.00208333 for each dollar of difference between its equalized valuation per pupil and $1,599,999, for each pupil the municipality's ADMR. (c) A municipality with an equalized valuation per pupil of $1,600,000 or more shall not receive a fiscal capacity disparity aid grant.

**Fact:** Maximum grant and 2 percent increases from July 1, 2027

> (d) "Maximum grant" means $1,250 per pupil. III. The fiscal capacity disparity aid grants shall be calculated using the formula described in paragraph I, however, beginning July 1, 2027, and every year thereafter, the grant floor, grant ceiling, and maximum grant shall be increased by 2 percent. The factor shall be readjusted by taking the newly adjusted maximum grant and dividing by the difference between the grant floor and grant ceiling.

### A11. RSA 198:41: determination of education grants

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1999, 17:41; 338:10. 2003, 241:7. 2004, 200:8; 244:4. 2005, 257:7, 8. 2006, 6:1, 2. 2007, 270:3, eff. June 29, 2007. 2008, 173:9, eff. July 1, 2009; 173:17, I, eff. June 30, 2009; 173:17, III, eff. July 1, 2011. 2011, 258:3, eff. July 1, 2011. 2013, 4:1, eff. Mar. 18, 2013; 144:120, eff. July 1, 2013. 2015, 276:139, eff. July 1, 2015; 276:140, eff. July 1, 2017. 2016, 8:4, 5, eff. Mar. 16, 2016; 85:9, eff. July 18, 2016. 2019, 346:235, eff. July 1, 2020; 346:236, III, eff. July 1, 2021; 346:238, eff. July 1, 2019. 2021, 91:57, eff. July 1, 2021. 2022, 175:7, eff. July 1, 2022; 318:2, eff. July 1, 2022. 2023, 79:156, eff. July 1, 2023. 2024, 332:2, eff. Oct. 1, 2024. 2025, 141:83, eff. July 1, 2025; 142:2, eff. July 1, 2026; 142:3, eff. July 1, 2027.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-41.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:41, I-VI
- File: rsa198.txt
- Note: The text of paragraph I does not say what happens when SWEPT is larger than the cost. See A35. The sum in paragraph I does not list the hold harmless grant, which is in II and III.

**Fact:** The calculation: cost, minus the SWEPT warrant, plus the two targeted grants; tuition-only municipalities excepted

> I. Except for municipalities where all school districts therein provide education to all of their pupils by paying tuition to other institutions, the department of education shall determine the total education grant for the municipality as follows: (a) Add the per pupil cost of providing the opportunity for an adequate education for which each pupil is eligible pursuant to RSA 198:40-a, I-III, and from such amount; (b) Subtract the amount of the education tax warrant to be issued by the commissioner of revenue administration for such municipality reported pursuant to RSA 76:8 for the next tax year; [Paragraph I(c) effective until July 1, 2027; see also paragraph I(c) set out above and below.] (c) Add the municipality's extraordinary need grant pursuant to RSA 198:40-f; and [Paragraph I(c) effective July 1, 2027; see also paragraph I(c) set out above.] (c) Add the municipality's extraordinary need grant pursuant to RSA 198:40-f. [Paragraph I(d) effective until July 1, 2027; see also paragraph I(d) set out below. (d) Add the municipality's fiscal capacity disparity aid grant pursuant to RSA 198:40-g. [Paragraph I(d) effective July 1, 2027;

**Fact:** From July 1, 2027: targeted aid capped at $3,750 per pupil where municipal ADMR is 5,000 or more

> [Paragraph I(e) effective July 1, 2027.] (e) For municipalities with a total ADMR of 5,000 or more, subtract the amount necessary to limit the total additional targeted aid to $3,750 per pupil in the municipality's ADMR. For the purpose of this paragraph, additional targeted aid shall be the sum of a municipality's extraordinary needs grant and fiscal capacity disparity aid grant.

**Fact:** Tuition-only municipalities get the lesser of the formula or actual current expense minus SWEPT

> I-a. For municipalities where all school districts therein provide education to all of their pupils by paying tuition to other institutions, the department of education shall determine the total education grant for each municipality as the lesser of the 2 following calculations: (a) The amount calculated in accordance with paragraph I of this section; or (b) The total amount paid for items of current education expense as determined by the department of education minus the amount of the education tax warrant to be issued by the commissioner of revenue administration for such municipality reported pursuant to RSA 76:8 for the next tax year.

**Fact:** Hold harmless: FY2024-2025 floor of 104 percent; none where SWEPT exceeds the cost

> II. For fiscal year 2024 and fiscal year 2025, the department of education shall distribute a hold harmless grant equal to any amount in which a municipality's adequacy grant is less than 104 percent of the fiscal year 2024 preliminary estimate for the adequacy grant as of November 15, 2022. No municipality with a current adequacy grant amount that exceeds the fiscal year 2024 preliminary estimate shall receive a hold harmless grant. No hold harmless grant shall be distributed to any municipality in which the municipality's education property tax warrant pursuant to RSA 76:8 exceeds the total cost of an adequate education.

**Fact:** Hold harmless phase-out: 80, 60, 40, 20 percent, none from FY2034

> III. Beginning in fiscal year 2026, the hold harmless grant calculated under paragraph II shall decrease as a percent of the amount awarded under the following schedule: (1) 80 percent of the calculated fiscal year 2025 hold harmless grant shall be awarded for fiscal year 2026 and fiscal year 2027. (2) 60 percent of the calculated fiscal year 2025 hold harmless grant shall be awarded for fiscal year 2028 and fiscal year 2029. (3) 40 percent of the calculated fiscal year 2025 hold harmless grant shall be awarded for fiscal year 2030 and fiscal year 2031. (4) 20 percent of the calculated fiscal year 2025 hold harmless grant shall be awarded for fiscal year 2032 and fiscal year 2033. (5) No hold harmless grant shall be awarded for fiscal year 2034 and each year thereafter.

**Fact:** November 15 estimate; 95 percent floor; estimate to Revenue by October 1

> IV. The department shall use the best available data and methods to estimate ADMR and education grants by November 15 of the year preceding the school year for which aid is determined. V. The department shall produce a revised estimate of grants using actual determination year data for the purpose of settling municipal tax rates. A municipality's grant estimate shall not be less than 95 percent of the estimate reported pursuant to paragraph IV. The commissioner of the department of education shall provide the estimate for the current fiscal year to the commissioner of the department of revenue administration no later than October 1 of each year.

**Fact:** Final determination by October 1, 95 percent floor, April payment trued up

> VI. The department shall make a final determination of grant amounts by October 1. A municipality's grant estimate shall not be less than 95 percent of the estimate reported pursuant to paragraph IV. The department shall adjust the April grant disbursement required pursuant to RSA 198:42 so that the total amount disbursed for the fiscal year shall match the final grant determination.

### A12. RSA 198:42: distribution and appropriation

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1999, 17:41; 65:3; 303:11. 2003, 319:159. 2004, 200:9. 2005, 257:9. 2006, 301:5. 2007, 270:3, eff. June 29, 2007. 2008, 274:31, eff. July 1, 2008; 354:1, eff. Sept. 5, 2008. 2011, 224:153, eff. July 1, 2011. 2012, 198:3, eff. July 1, 2012. 2013, 144:61, eff. July 1, 2013. 2016, 8:6, eff. Mar. 16, 2016. 2017, 156:153, eff. July 1, 2017.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-42.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:42, I-III
- File: rsa198.txt
- Note: "Dependent school district" is not defined in the saved chapters.

**Fact:** Four payments (20, 20, 30, 30 percent); dependent school district grants go to the municipality

> I. The adequate education grant determined in RSA 198:41 shall be distributed to each municipality's school district or districts from the education trust fund in 4 payments of 20 percent on September 1, 20 percent on November 1, 30 percent on January 1, and 30 percent on April 1 of each school year; provided that for a dependent school district, the grant determined in RSA 198:41 shall be distributed to the municipality, which shall appropriate and transfer the grant funds to its dependent school department.

**Fact:** Appropriated from the education trust fund; general fund covers a deficit

> II. For the fiscal year beginning July 1, 2005, and every fiscal year thereafter, the amount necessary to fund the grants under RSA 198:41 is hereby appropriated to the department from the education trust fund created under RSA 198:39. The governor is authorized to draw a warrant from the education trust fund to satisfy the state's obligation under this section. Such warrant for payment shall be issued regardless of the balance of funds available in the education trust fund. If the balance in the education trust fund, after the issuance of any such warrant, is less than zero, the comptroller shall transfer sufficient funds from the general fund to eliminate such deficit. The commissioner of the department of administrative services shall inform the fiscal committee and the governor and council of such balance. This reporting shall not in any way prohibit or delay the distribution of adequate education grants.

### A13. RSA 198:39: education trust fund

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1999, 17:41; 338:8. 2004, 97:3; 200:4. 2005, 257:4, 15. 2006, 301:2. 2007, 272:2, eff. July 3, 2007. 2011, 258:9, IV, eff. July 1, 2011. 2017, 229:3, eff. July 1, 2017. 2019, 178:9, eff. Jan. 1, 2020; 215:3, eff. July 12, 2019. 2021, 91:60, 114, eff. July 1, 2021. 2023, 79:138, eff. July 1, 2023. 2025, 141:79, 80, eff. July 1, 2025.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-39.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:39, I-IV
- File: rsa198.txt

**Fact:** What the fund may pay for, part 1: adequacy grants, charter schools, kindergarten, homeowner relief, freedom account organizations, phase-out grants

> I. The state treasurer shall establish an education trust fund in the treasury. Moneys in such fund shall not be used for any purpose other than: (a) To distribute adequate education grants to municipalities' school districts pursuant to RSA 198:42. (b) To distribute grants to municipalities school districts and to approved chartered public schools pursuant to RSA 194-B:11. (c) To distribute kindergarten grants to municipalities' and school districts pursuant to RSA 198:48-c. (d) To provide low and moderate income homeowners property tax relief under RSA 198:56-198:61. (e) To distribute funds to scholarship organizations approved under RSA 77-G, that administer and implement RSA 194-F. (f) To distribute phase-out grants to school districts under RSA 194-F:10.

**Fact:** Part 2: also assessments, administration, building aid, career education, special education aid and others

> (g) To fund costs necessary to provide the statewide assessment program required under RSA 193-C. (h) To fund department of education operating costs for a state student data collection and reporting system, within budgeted appropriations. (i) To fund department of education costs for administering programs funded by the education trust fund, within budgeted appropriations, plus any additional funding authorized pursuant to paragraph III. (j) To distribute school building aid to school districts pursuant to RSA 198:15-b. (k) To distribute tuition and transportation funds to school districts for students attending career and technical education programs pursuant to RSA 188-E:9. (l) To distribute special education aid to school districts pursuant to RSA 186-C:18. (m) To distribute payments to education service providers on behalf of school districts for children with disabilities in certain court ordered placements pursuant to RSA 186-C:19-b. (n) To distribute payments to providers for costs of special education and education services related to an episode of treatment pursuant to RSA 193:27, VII. (o) To distribute grants for leased space to approved chartered public schools pursuant to RSA 198:15-hh. (p) To fund grants from the public school infrastructure fund under RSA 198:15-y. (q) To fund department of education operating costs, as authorized under RSA 198:39, III.

**Fact:** Fund sources: business, rental car, tobacco, real estate transfer and utility property taxes, lottery, tobacco settlement, general fund appropriations. SWEPT is not listed

> II. The state treasurer shall deposit into the education trust fund immediately upon receipt: (a) Funds certified to the state treasurer by the commissioner of revenue administration pursuant to RSA 77-A:20-a, relative to business profits taxes. (b) Funds certified to the state treasurer by the commissioner of revenue administration pursuant to RSA 77-E:14, relative to business enterprise tax. (c) Funds collected and paid over to the state treasurer by the commissioner of revenue administration pursuant to RSA 78-A:26, II, relative to the tax on motor vehicle rentals. (d) Funds collected and paid over to the state treasurer by the department of revenue administration pursuant to RSA 78:24, relative to tobacco taxes. (e) Funds certified to the state treasurer by the commissioner of revenue administration pursuant to RSA 78-B:13, relative to real estate transfer taxes. (f) Funds collected and paid over to the state treasurer by the department of revenue administration pursuant to RSA 83-F:7, I, relative to the utility property tax. (g) All moneys due the fund in accordance with RSA 284:21-j, relative to sweepstakes and the lottery. (h) Tobacco settlement funds in the amount of $40,000,000 or, for any year in which the total tobacco settlement funds received by the state is less than $40,000,000, the total amount of tobacco settlement funds received by the state. (i) The school portion of any revenue sharing funds distributed pursuant to RSA 31-A:4 which were apportioned to school districts in the property tax rate calculations in 1998. (j) Funds collected and paid over to the state treasurer by the lottery commission pursuant to RSA 284:44, RSA 284:47, and RSA 287-I. (k) Any other moneys appropriated from the general fund.

**Fact:** Nonlapsing; surplus over $20,000,000 goes to the general fund each biennium

> IV. The education trust fund shall be nonlapsing, except for at the close of each biennium, any surplus in excess of $20,000,000, as determined by the official audit performed pursuant to RSA 21-I:8, II(a), shall be transferred by the comptroller to the general fund. The state treasurer shall invest that part of the fund which is not needed for immediate distribution in short-term interest-bearing investments. The income from these investments shall be returned to the fund.

### A14. RSA 198:48-b: kindergarten adequate education grants

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2008, 384:2, eff. July 11, 2008. 2020, 38:2, eff. July 29, 2020. 2021, 91:315, eff. June 30, 2021.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-48-b.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:48-b, I-II
- File: rsa198.txt

**Fact:** Extra half-rate grant when full-day kindergarten pupils are not yet in the count

> I. A school district which operates a full-day kindergarten program in any school year in which the adequate education grant provided pursuant to RSA 198:42 does not include a count of the full-day kindergarten students, shall receive an additional adequate education grant based on the number of pupils attending kindergarten in the district as of the beginning of the school year. II. The per pupil amount of the additional education grant provided in this section shall be 50 percent of the amount distributed under RSA 198:40-a, II(a), based on the number of pupils enrolled and present on the first day of school in the current year in a full-day kindergarten program in the district. Once pupils enrolled in an approved kindergarten program have been counted in the average daily membership, school districts shall receive, for each such pupil, an adequate education grant calculated in accordance with RSA 198:40-a, II.

## A: Statewide Education Property Tax and homeowner relief

### A15. RSA 76:3: education tax

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1878, 23:5. GL 13:2. PS 14:2. PL 13:2. RL 20:2. 1999, 17:14; 338:2. 2001, 158:18. 2003, 241:2. 2004, 195:2, 3. 2005, 257:2. 2008, 173:15, eff. July 1, 2009.
- URL: https://gc.nh.gov/rsa/html/V/76/76-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/V/76/76-3.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 76:3
- File: rsa76.txt

**Fact:** Rate set to raise $363,000,000, to the nearest half cent; utility and railroad property excluded

> Beginning July 1, 2005, and every fiscal year thereafter, the commissioner of the department of revenue administration shall set the education tax rate at a level sufficient to generate revenue of $363,000,000 when imposed on all persons and property taxable pursuant to RSA 76:8, except property subject to tax under RSA 82 and RSA 83-F. The education property tax rate shall be effective for the following fiscal year. The rate shall be set to the nearest 1/2 cent necessary to generate the revenue required in this section.

### A16. RSA 76:8: commissioner's warrant

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: RS 10:2. CS 10:3. GS 12:2. GL 13:3. PS 14:3. PL 13:3. RL 20:3. 1999, 17:16; 338:4. 2000, 239:6. 2004, 195:1. 2005, 96:1. 2006, 6:4. 2008, 173:2, 15. 2011, 258:7, eff. July 1, 2011. 2016, 85:1, eff. July 18, 2016.
- URL: https://gc.nh.gov/rsa/html/V/76/76-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/V/76/76-8.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 76:8, I-III
- File: rsa76.txt
- Note: Nothing in the section sends an amount above the cost of adequacy to the state.

**Fact:** Tax base is equalized value less railroad and utility property; one uniform rate times each municipality base

> I. (a) The commissioner shall annually determine a municipality's tax base for the education tax by subtracting from the total equalized valuation of all property, as determined under RSA 21-J:3, XIII for the preceding year, property that was then taxable under RSA 82 and RSA 83-F. In determining the tax base, the value of any utility property that is included in the total equalized valuation upon which the statewide education property tax is computed, and is also taxable under RSA 83-F for that year, shall also be subtracted from the tax base, provided the sum value of the utility property represents at least 5 percent of the total equalized value of all property, except property taxable under RSA 82 or RSA 83-F in the preceding year. (b) The commissioner shall calculate the portion of the education tax to be raised by each municipality by multiplying the uniform education property tax rate by the municipality's tax base.

**Fact:** Warrant by December 15; the municipality assesses and pays it for the use of its school district(s)

> II. The commissioner shall issue a warrant under the commissioner's hand and official seal for the amount computed in paragraph I to the selectmen or assessors of each municipality by December 15 directing them to assess such sum and pay it to the municipality for the use of the school district or districts. Such sums shall be assessed at such times as may be prescribed for other taxes assessed by such selectmen or assessors of the municipality.

**Fact:** Municipalities assess local taxes for what SWEPT, state aid and other revenue do not cover

> III. Municipalities are authorized to assess local property taxes necessary to fund school district appropriations not funded by the education tax, by distributions from the education trust fund under RSA 198:39, or by other revenue sources.

### A17. RSA 198:56: education property tax hardship relief, definitions

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2001, 158:80, eff. July 1, 2002.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-56.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:56
- File: rsa198.txt

**Fact:** Household income and relief defined

> III. "Household income" means the sum of the adjusted gross income for federal income tax purposes of the claimant and any adult member of the claimant's household who resides in the homestead for which a claim is made. "Household income" shall also include all income of any trust through which the claimant holds equitable title, or the beneficial interest for life, in the homestead. IV. "Tax relief" means the low and moderate income homeowners property tax relief provided in this subdivision.

### A18. RSA 198:57: low and moderate income homeowners relief

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2001, 158:80. 2004, 238:6. 2005, 257:12, 13, eff. July 1, 2005 at 12:02 a.m. 2008, 173:15, eff. July 1, 2009. 2021, 95:1, eff. Aug. 30, 2021.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-57.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:57, II-IV
- File: rsa198.txt
- Note: RSA 198:58 to 198:60 (rules, penalties, appeals) are in the same saved chapter.

**Fact:** Residents apply to Revenue; income limits $37,000 single, $47,000 married or head of household

> II. Residents shall apply to the department of revenue administration for such tax relief. III. An eligible tax relief claimant is a person who: (a) Owns a homestead or interest in a homestead subject to the education tax; (b) Resided in such homestead on April 1 of the year for which the claim is made, except such persons as are on active duty in the United States armed forces or are temporarily away from such homestead but maintain the homestead as a primary domicile; and (c) Realizes total household income of: (1) $37,000 or less if a single person; (2) $47,000 or less if a married person or head of a New Hampshire household.

**Fact:** Rebate of all or part of SWEPT on up to $220,000 (times equalization ratio) of homestead value; 100 to 20 percent by income

> IV. All or a portion of an eligible tax relief claimant's state education property taxes, RSA 76:3, shall be rebated as follows: (a) Multiply the total local assessed value of the claimant's property by the percentage of such property that qualifies as the claimant's homestead; (b) Multiply $220,000 by the most current local equalization ratio as determined by the department of revenue administration; (c) Multiply the lesser of the amount determined in subparagraph (a) or (b) by the education tax rate as shown on the tax bill under RSA 76:11-a; (d) Multiply the product of the calculation in subparagraph (c) by the following percentage as applicable to determine the amount of tax relief available to the claimant: (1) If a single person and total household income is: (A) less than $23,100, 100 percent; (B) $23,100 but less than $27,800, 60 percent; (C) $27,800 but less than $32,400, 40 percent; or (D) $32,400 but less than or equal to $37,000, 20 percent. (2) If a head of a New Hampshire household or a married person and total household income is: (A) less than $29,400, 100 percent; (B) $29,400 but less than $35,300, 60 percent; (C) $35,300 but less than $41,100, 40 percent; or (D) $41,100 but less than or equal to $47,000, 20 percent. (e) The amount determined by subparagraph (d) is the allowable tax relief in any year.

### A19. RSA 198:61: payment of relief claims

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2001, 158:80. 2004, 238:11, eff. June 15, 2004. Commission to Study Fiscal Disparities Between Public School Districts
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-61.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:61
- File: rsa198.txt

**Fact:** Claims paid from the education trust fund

> The department of revenue administration shall review a claim for tax relief filed with it and, if such claim is determined to be valid, shall certify such amount to the state treasurer within 120 days who shall pay such claims from funds in the education trust fund.

## A: Local school taxes, budgets, towns and districts

### A20. RSA 76:5: what taxes assessed

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: RS 43:3. CS 45:3. GS 53:3. GL 57:3. PS 59:2. PL 64:2. RL 77:2. RSA 76:5. 1993, 350:4. 1999, 17:15; 338:3. 2001, 158:62; 297:18. 2003, 307:12, eff. July 1, 2003.
- URL: https://gc.nh.gov/rsa/html/V/76/76-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/V/76/76-5.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 76:5
- File: rsa76.txt

**Fact:** Town selectmen assess school district taxes certified to them

> The selectmen shall seasonably assess all state and county taxes for which they have the warrants of the commissioner of revenue administration and county treasurers respectively; all taxes duly voted in their towns; and all school and village district taxes authorized by law or by vote of any school or village district duly certified to them; and all sums required to be assessed by RSA 33 and RSA 21-J:9-c.

### A21. RSA 21-J:3: equalization

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1985, 204:1. 1987, 408:4. 1988, 232:1, 2. 1989, 50:1. 1991, 163:2; 362:6. 1993, 61:1. 1995, 45:1; 308:121. 1997, 351:12. 1998, 383:1. 1999, 17:3-5, 58, III. 2000, 239:1. 2001, 158:55; 297:3, 14, 15. 2003, 307:6. 2004, 203:1, 7. 2005, 166:1; 251:1. 2006, 294:8. 2008, 361:14; 390:7. 2010, 152:1, eff. Aug. 13, 2010. 2012, 14:3, eff. July 1, 2012. 2014, 78:1, eff. May 27, 2014; 277:1, eff. July 28, 2014. 2015, 254:1, eff. Sept. 11, 2015; 276:183, eff. Sept. 16, 2015; 276:245, eff. July 1, 2015. 2016, 85:11, eff. July 18, 2016; 295:5, eff. June 21, 2016. 2017, 203:1, eff. Sept. 3, 2017. 2019, 266:3, eff. Apr. 1, 2019; 327:7, eff. Oct. 15, 2019. 2021, 200:2, Pt. I, Sec. 1, eff. Oct. 9, 2021; 200:2, Pt. II, Sec. 4, eff. Oct. 9, 2021. 2026, 242:2, eff. July 1, 2026.
- URL: https://gc.nh.gov/rsa/html/I/21-J/21-J-3.htm
- Accessed: 2027-01-01
- Pinpoint: RSA 21-J:3, XIII
- File: rsa21j3.txt

**Fact:** Commissioner of Revenue Administration equalizes values to market value each year by May 1

> XIII. Equalize annually by May 1 the valuation of the property as assessed in the several towns, cities, and unincorporated places in the state including the value of property exempt pursuant to RSA 72:37, RSA 72:37-b, RSA 72:39-a, RSA 72:62, RSA 72:66, RSA 72:70, RSA 72:85, and RSA 72:87, property which is subject to tax relief under RSA 79-E:4, and property which is subject to tax relief under RSA 79-E:4-a or RSA 79-E:4-b, by adding to or deducting from the aggregate valuation of the property in towns, cities, and unincorporated places such sums as will bring such valuations to the true and market value of the property, and by making such adjustments in the value of other property from which the towns, cities, and unincorporated places receive taxes or payments in lieu of taxes, including renewable generation facility property subject to a payment in lieu of taxes agreement under RSA 72:74 and combined heat and power agricultural facility property subject to a payment in lieu of taxes agreement under RSA 72:74-a, as may be equitable and just, so that any public taxes that may be apportioned among them shall be equal and just. In carrying out the duty to equalize the valuation of property, the commissioner shall follow the procedures set forth in RSA 21-J:9-a.

### A22. RSA 21-J:35: setting of tax rates

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1987, 285:4. 2001, 158:57. 2003, 307:9, eff. July 1, 2003. 2014, 76:1, eff. July 26, 2014. 2017, 156:101, eff. July 1, 2017.
- URL: https://gc.nh.gov/rsa/html/I/21-J/21-J-35.htm
- Accessed: 2027-01-01
- Pinpoint: RSA 21-J:35, I, III-IV
- File: rsa21j35.txt

**Fact:** The state Revenue commissioner sets each municipality's tax rate

> I. The commissioner of revenue administration shall compute and establish the tax rate of each town, city, or unincorporated place.

**Fact:** The commissioner can delete unlawful appropriations and adjust revenue estimates

> III. If the commissioner finds that appropriations were made in a manner which is inconsistent with statute he shall delete the appropriation or that portion in question. IV. If the commissioner finds that the estimated revenues included are inaccurate or inappropriate he shall adjust the estimates in question.

### A23. RSA 197:1: annual school district meeting

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: RS 70:3. CS 74:1. GS 79:3. GL 87:3. PS 90:1. 1921, 85, V:1. PL 120:1. RL 139:1. RSA 197:1. 1961, 134:1. 1981, 250:3. 1997, 318:10, eff. Aug. 22, 1997.
- URL: https://gc.nh.gov/rsa/html/XV/197/197-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/197/197-1.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 197:1
- File: rsa197.txt

**Fact:** District voters raise and appropriate school money at an annual meeting, March 1 to 25 or under official ballot (RSA 40:13)

> A meeting of every school district shall be held annually between March 1 and March 25, inclusive, or in accordance with RSA 40:13 if that provision is adopted in the district, for raising and appropriating money for the support of schools for the fiscal year beginning the next July 1, for the transaction of other district business and, in those districts not electing their district officers at town meeting, for the choice of district officers.

### A24. RSA 40:13: official ballot referendum form of meeting

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1995, 164:1, eff. July 31, 1995. 1996, 276:1, 2, eff. June 10, 1996. 1997, 318:4, 5, 12, eff. Aug. 22, 1997. 1999, 86:1-3, eff. Aug. 2, 1999. 2000, 16:2, 3, 4, 5, eff. April 30, 2000. 2001, 71:5-7, eff. July 1, 2001. 2004, 219:1, eff. Aug. 10, 2004. 2007, 305:2, eff. Sept. 11, 2007. 2009, 2:2, eff. Feb. 20, 2009. 2010, 69:1, eff. July 18, 2010; 90:2-4, eff. July 24, 2010. 2011, 1:1, eff. Feb. 4, 2011; 57:1, eff. May 9, 2011. 2012, 217:2, eff. July 1, 2013. 2013, 116:1-3 eff. Aug. 24, 2013; 191:2, eff. Aug. 31, 2013. 2014, 7:1-4, eff. July 5, 2014; 190:1-3, 8-10, eff. Sept. 9, 2014. 2018, 241:1, 2, eff. Aug. 11, 2018; 313:1, 2, eff. Aug. 24, 2018. 2019, 192:2, eff. July 10, 2019. 2026, 149:3-5, eff. Aug. 12, 2026.
- URL: https://gc.nh.gov/rsa/html/III/40/40-13.htm
- Accessed: 2027-01-01
- Pinpoint: RSA 40:13, I, X
- File: rsa40-13.txt

**Fact:** In adopting towns and districts, all articles are decided by official ballot in a second session

> I. Notwithstanding RSA 39:3-d, RSA 40:4-e, or any other provision of law, any local political subdivision as defined in RSA 40:12 which has adopted this subdivision shall utilize the official ballot for voting on all issues before the voters.

**Fact:** If the operating budget fails, the default budget applies or a special meeting is held

> X. If no operating budget article is adopted, the local political subdivision either shall be deemed to have approved the default budget or the governing body may hold a special meeting pursuant to paragraph XVI to take up the issue of a revised operating budget only;

### A25. RSA 198:5: school tax assessment

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: RS 72:2. CS 76:2. GS 77:2. GL 85:2. PS 88:2. 1909, 52:1. 1915, 68:1. 1919, 106:21. 1921, 85, VI:4. PL 121:5. 1927, 20:1. RL 140:5.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-5.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:5
- File: rsa198.txt

**Fact:** Selectmen assess on district property and pay the district treasurer

> The selectmen of the town, in their next annual assessment, shall assess upon the taxable property of the district a sum sufficient to meet the obligations above enumerated, with such alterations thereof as may be voted by the district, and shall pay the same over to the district treasurer as the school board shall require for the maintenance of schools.

### A26. RSA 194:1: what constitutes a district

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: RS 69:1. CS 73:1. GS 78:1. GL 86:1. 1885, 43:1. PS 89:1. 1909, 23:1. 1921, 85, IV:1. PL 119:1. RL 138:1. RSA 194:1. 1992, 124:1. 1998, 270:5. 2007, 99:1, eff. Aug. 10, 2007.
- URL: https://gc.nh.gov/rsa/html/XV/194/194-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/194/194-1.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 194:1
- File: rsa194.txt

**Fact:** Each town is one school district, with exceptions; in unincorporated places the county is the district

> Each town shall constitute a single district for school purposes; provided that districts organized under special acts of the legislature may retain their present organization, and the word "town," wherever used in the statutes in connection with the government, administration, support, or improvement of the public schools, shall mean district. The special state prison school district, as established by RSA 194:60, shall constitute a single district for school purposes, and shall be subject to the provisions of RSA 194:60. Notwithstanding any other provision of law to the contrary, in the case of unincorporated towns or unorganized places in a county, the county shall constitute the district.

### A27. RSA 194:27: tuition

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1901, 96:1. 1903, 118:1. 1917, 16:1. 1921, 85, IV:24. 1923, 89:1. 1925, 129:1. PL 119:26. 1927, 18:1. 1933, 126:1. RL 138:26. 1949, 139:2. RSA 194:27. 1955, 166:1. 1957, 51:1. 1973, 299:1. 1998, 271:2. 2017, 182:5, eff. Aug. 28, 2017. 2021, 106:5, eff. Aug. 5, 2021.
- URL: https://gc.nh.gov/rsa/html/XV/194/194-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/194/194-27.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 194:27
- File: rsa194.txt

**Fact:** A district without a high school pays tuition elsewhere

> Any district not maintaining a high school or school of corresponding grade shall pay for the tuition of any pupil who with parents or guardian resides in said district or who, as a resident of said district, is determined to be entitled to have his or her tuition paid by the district where the pupil resides, and who attends an approved public high school or public school of corresponding grade in another district, an approved public academy, or a private school approved as a school tuition program by the school board pursuant to RSA 193:3, VII. Except under contract as provided in RSA 194:22, the liability of any school district hereunder for the tuition of any pupil shall be the current expenses of operation of the receiving district for its high school, as estimated by the state board of education for the preceding school year.

### A28. RSA 194:22: contracts with schools

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1874, 69:1. GL 90:15. 1885, 89:2. 1887, 111:1. PS 89:11. 1901, 96:6. 1903, 118:1. 1905, 90:1. 1909, 100:1. 1911, 137:1. 1915, 126:1. 1917, 219:1. 1921, 85, IV:21. PL 119:21. RL 138:21.
- URL: https://gc.nh.gov/rsa/html/XV/194/194-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/194/194-22.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 194:22
- File: rsa194.txt

**Fact:** A district may contract with an academy or high school

> Any school district may make a contract with an academy, high school or other literary institution located in this or, when distance or transportation facilities make it necessary, in another state, and raise and appropriate money to carry the contract into effect. If the contract is approved by the state board the school with which it is made shall be deemed a high school maintained by the district.

### A29. RSA 195:1: cooperative school district definitions

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1947, 199:1. 1951, 213:1, par. 1. 1953, 225:1. RSA 195:1. 1955, 334:6. 1963, 258:3. 1973, 544:8. 1986, 41:29, VII, eff. April 3, 1988.
- URL: https://gc.nh.gov/rsa/html/XV/195/195-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/195/195-1.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 195:1, I
- File: rsa195.txt

**Fact:** A cooperative district joins two or more districts, for elementary, secondary or both

> I. "Cooperative school district" means a district composed of 2 or more school districts of the state associated together under the provisions of this chapter and may include either the elementary schools, the secondary schools, or both.

### A30. RSA 195:18: cooperative articles of agreement

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1963, 258:1. 1971, 252:6, 7. 1973, 544:8. 1991, 148:1. 1996, 158:10-12; 222:11-13, 18. 1999, 17:39, 40; 281:10, 11. 2000, 59:2, eff. June 16, 2000. 2018, 255:1, eff. Aug. 11, 2018. 2021, 80:2, eff. Aug. 17, 2021. 2026, 297:6, eff. July 1, 2026. Apportionment of Cooperative School Boards
- URL: https://gc.nh.gov/rsa/html/XV/195/195-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/195/195-18.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 195:18, III(e), (g)
- File: rsa195.txt
- Note: Source note includes 2026, 297:6. The session law was not retrieved.

**Fact:** Articles set how operating costs are apportioned among preexisting districts

> (e) The method of apportioning the operating expenses of the cooperative school district among the several preexisting districts and the time and manner of payment of such shares. Home education pupils who do not receive services from the cooperative school district shall not be included in the average daily membership relative to apportionment formulas.

**Fact:** Capital costs may use a different method

> (g) The method of apportioning the capital expenses of the cooperative school district among the several preexisting districts, which need not be the same as the method for apportioning operating expenses, and the time and manner of payment of such shares.

### A31. RSA 195:7: cost sharing for older cooperative districts

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1951, 213:1, par. 7. RSA 195:7. 1955, 334:9. 1959, 195:1. 1961, 206:4. 1996, 158:5; 222:15. 1999, 17:37, eff. April 29, 1999; 281:5, eff. July 16, 1999. 2026, 297:5, eff. July 1, 2026.
- URL: https://gc.nh.gov/rsa/html/XV/195/195-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/195/195-7.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 195:7
- File: rsa195.txt
- Note: Amended by 2026, ch. 297, sec. 5 (effective July 1, 2026). The session law was not retrieved, so which words are new is not verified. This section applies only to pre-1963 cooperatives; others follow their articles (RSA 195:18).

**Fact:** Districts organized before July 1, 1963: equalized valuation, half valuation and half membership, or another approved formula

> I. If a cooperative school district was organized prior to July 1, 1963, during the first 5 years after the formation of a cooperative school district each preexisting district shall pay its share of all capital outlay costs and operational costs in accordance with either one of the following formulas as determined by a majority vote of the cooperative district meeting: (a) All such costs shall be apportioned on the basis of the ratio that the equalized valuation of each preexisting district bears to that of the cooperative district; or (b) One-half of all such costs shall be apportioned on the basis of the ratio that the equalized valuation of each preexisting district bears to that of the cooperative district and 1/2 shall be apportioned on the average daily membership for the preceding year. (c) Some other formula offered by the cooperative school board with the board's recommendation, adopted by the cooperative school district and approved by the state board of education.

**Fact:** Home-educated pupils not served are left out of the membership used to apportion

> II. Home education pupils who do not receive services from the cooperative school district shall not be included in the average daily membership relative to apportionment formulas.

### A32. RSA 195:14: certification of cooperative district taxes

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1947, 199:11. 1951, 213:1, par. 14. RSA 195:14. 1955, 334:3. 1963, 258:11. 1973, 544:8. 1995, 137:5. 1996, 158:7. 1999, 17:38; 281:6-8. 2004, 200:10. 2005, 257:16. 2006, 6:5. 2007, 270:3, eff. June 29, 2007. 2012, 198:8, eff. July 1, 2012.
- URL: https://gc.nh.gov/rsa/html/XV/195/195-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/195/195-14.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 195:14, I
- File: rsa195.txt
- Note: The section deducts the "adequate education grant" and does not mention SWEPT. The state aid book says SWEPT in cooperatives is credited to the individual towns (A35).

**Fact:** The amount apportioned is the balance before adequacy grants

> (c) The commissioner of revenue administration shall certify to the state department of education the amount to be apportioned among the pre-existing school districts. This amount shall be the balance before the adequate education grant revenues are applied.

**Fact:** Apportion by the cooperative formula, then deduct each preexisting district grant; a negative result reduces that grant

> (d) Unless the provisions of RSA 195:14-a are adopted, the state department of education shall determine each municipality's proportional share of the net appropriation after application of the grants as follows: (1) First, the department shall determine each pre-existing district's proportional share of the amount to be apportioned based on the cooperative school district formula. (2) Second, the department shall then deduct each pre-existing school district's adequate education grant. (3) If the resulting amount is less than zero, the department shall reduce the adequate education grant under RSA 198:41 by the difference.

**Fact:** Towns pay their portions to the cooperative treasurer

> (f) The selectmen shall pay over to the treasurer of the cooperative district such portions of the sums so raised as may reasonably be required according to a schedule of payments needed for the year as prepared by the treasurer and approved by the cooperative school board, but no such payment shall be greater in percentage to the total sum to be raised by one local district than that of any other local district comprising such cooperative school district.

### A33. RSA 195:14-a: alternative apportionment of operating costs

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2004, 244:1. 2006, 6:6. 2007, 270:3, eff. June 29, 2007.
- URL: https://gc.nh.gov/rsa/html/XV/195/195-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/195/195-14-a.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 195:14-a, I
- File: rsa195.txt

**Fact:** A cooperative may apply a set percentage of its state grant to operating costs before apportioning the rest; majority in each town required

> I. As an alternative to the apportionment of operating costs set forth in RSA 195:14, the cooperative school board may fix a specific percentage of the state adequate education grant amount received in a given year to be applied to the operating costs of the cooperative school district, before the apportionment of remaining cooperative school district operating costs. Such percentage shall not be less than zero percent and not more than 100 percent and shall be the same in each city or town in the cooperative school district.

### A34. RSA 198:4-d: revenue estimates

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1989, 357:4. 1998, 389:3, 4, eff. Oct. 1, 1998. 2010, 262:3, eff. Sept. 4, 2010. 2012, 198:7, eff. July 1, 2012. 2016, 8:12, eff. Mar. 16, 2016. 2021, 44:5, eff. May 17, 2021. 2025, 141:401, eff. July 1, 2025. 2026, 272:1, eff. July 1, 2026.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-4-d.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:4-d, II
- File: rsa198.txt

**Fact:** September 1 revised revenue estimates, including grants

> II. A report filed by the governing body of each city, school district, and chartered public school shall revise all the estimated revenues for the year. This report shall be filed by September 1 of each year. The revised estimates by school districts for the adequate education grants calculated under RSA 198:41 shall be considered the most accurate within 5 percent of the amount estimated pursuant to RSA 198:40-a.

## A: Education freedom accounts

### A35. RSA 194-F:1: definitions

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2021, 91:431, eff. Aug. 24, 2021. 2023, 110:1, eff. Aug. 26, 2023. 2025, 75:1, 2, eff. June 10, 2025; 75:6, I, eff. contingent.
- URL: https://gc.nh.gov/rsa/html/XV/194-F/194-F-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/194-F/194-F-1.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 194-F:1, VI, XIII, XIV
- File: rsa194f.txt

**Fact:** Eligible student: any resident eligible to enroll in a public school (no income limit in the definition)

> VI. "Eligible student" means a resident of this state who is eligible to enroll in a public elementary or secondary school. Students in the special school district within the department of corrections established in RSA 194:60 shall not be eligible students.

**Fact:** Priority groups: current students, siblings, children with disabilities, income at or below 350 percent of poverty (subject to contingent repeal)

> [Paragraph XIII repealed by 2025, 75:6, I, effective contingent pursuant to 75:7.] XIII. "Priority guidelines" means the ordered list: (a) A student currently enrolled in the EFA program; (b) A sibling of a student currently enrolled in the EFA program; (c) A child with disabilities as defined by RSA 186-C:2; (d) A student whose family income is less than or equal to 350 percent of the federal poverty guidelines as updated annually by the United States Department of Health and Human Services under 42 U.S.C. section 9902(2).

**Fact:** Enrollment cap does not close the program to priority students (subject to contingent repeal)

> [Paragraph XIV repealed by 2025, 75:6, I, effective contingent pursuant to 75:7.] XIV. "Enrollment cap" means the total number of students that may be enrolled in the EFA program in a given school year before further enrollment is closed to all but students meeting priority guidelines, for whom enrollment is always open.

### A36. RSA 194-F:2: the program

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2021, 91:431, eff. Aug. 24, 2021. 2025, 141:302, eff. July 1, 2025. 2026, 297:4, eff. July 1, 2026.
- URL: https://gc.nh.gov/rsa/html/XV/194-F/194-F-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/194-F/194-F-2.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 194-F:2, I, II, VII, IX
- File: rsa194f.txt

**Fact:** Amount: the per pupil adequacy amount plus differentiated aid, transferred to the scholarship organization on the adequacy payment schedule

> I. The commissioner of the department of education shall transfer to the scholarship organization the per pupil adequate education grant amount under RSA 198:40-a, plus any differentiated aid that would have been provided to a public school for that eligible student. The transfers shall be made in accordance with the distribution of adequate education grants under RSA 198:42.

**Fact:** Qualifying expenses include private tuition, online programs, tutoring and more

> II. Parents of an EFA student shall agree to use the funds deposited in their student's EFA only for the following qualifying expenses to educate the EFA student: (a) Tuition and fees at a private school. (b) Tuition and fees for non-public online learning programs.

**Fact:** Unused funds roll over and revert to the education trust fund

> VII. An EFA shall remain in force, and any unused funds shall roll over from quarter-to-quarter and from year-to-year until the parent withdraws the EFA student from the EFA program or until the EFA student graduates from high school, unless the EFA is closed because of a substantial misuse of funds. Any unused funds shall revert to the education trust fund established in RSA 198:39.

**Fact:** Joining ends a home education program

> IX. A home education program pursuant to RSA 193-A is terminated upon the commencement of a student's participation in the EFA program. If the student is accessing programs pursuant to 193:1-c, a parent shall notify the resident district that the student is now participating in the EFA program.

### A37. RSA 194-F:3: application, cap and approval

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2021, 91:431, eff. Aug. 24, 2021. 2025, 75:3-5, eff. June 10, 2025; 75:6, II, eff. contingent; 141:17, eff. June 27, 2025.
- URL: https://gc.nh.gov/rsa/html/XV/194-F/194-F-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/194-F/194-F-3.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 194-F:3, I, I-a, I-b, III
- File: rsa194f.txt
- Note: The statute states the rule for raising the cap, not the 2026-27 figure. 10,000 raised once by 25 percent is 12,500 (Atlas arithmetic). Whether "increased once" allows a later second increase should be read from the text, not assumed.

**Fact:** Priority students are not subject to the cap (current version), and the post-contingency version

> [Paragraph I effective until the contingency provided in 2025, 75:7 is met; see also paragraph I set out below.] I. A parent may apply to the scholarship organization to establish an EFA for an eligible student. The scholarship organization shall accept and approve applications for enrollment on a rolling basis each year and shall establish procedures for approving applications for enrollment in an expeditious manner. Priority guideline students shall not be subject to the enrollment cap and shall be enrolled on a rolling basis. [Paragraph I effective when the contingency provided in 2025, 75:7 is met; see also paragraph I set out above.] I. A parent may apply to the scholarship organization to establish an EFA for an eligible student. The scholarship organization shall accept and approve applications for enrollment on a rolling basis each year and shall establish procedures for approving applications for enrollment in an expeditious manner. [Paragraph I-a repealed

**Fact:** Cap: 10,000 for 2025-26; raised once by 25 percent in a year after enrollment tops 90 percent of the cap (subject to contingent repeal)

> I-a. For the 2025-2026 school year, the enrollment cap shall be 10,000. For each subsequent year, if the total enrollment of the prior year is greater than 90 percent of the prior year's enrollment cap, then the enrollment cap shall be increased once by 25 percent when enrollment begins for the year. The department of education shall publish on its website information identifying the enrollment cap when it is increased pursuant to this paragraph.

**Fact:** Current students get reserved places

> I-b. The scholarship organization shall prioritize current EFA students for renewal in the subsequent year by reserving space for them under that subsequent year's enrollment cap before enrolling new EFA students in that subsequent year.

**Fact:** Approval requires that funds be available

> III. The scholarship organization shall approve an application for an EFA if: (a) The parent submits an application for an EFA in accordance with application procedures established by the scholarship organization. (b) The student on whose behalf the parent is applying is an eligible student. (c) Funds are available for the EFA.

### A38. 2025 House Bill 2 (ch. 141), sec. 16: the freedom account contingency

- Type: public act (chaptered final version)
- Issuing body: New Hampshire General Court
- Date: 2025 (chapter 141)
- URL: https://gc.nh.gov/lba/budget/operating_budgets/2026-2027/House_Finance/HB%202%20-%20Chaptered%20Final%20Version%20-%207-1-25.pdf
- Accessed: 2027-01-01
- Pinpoint: Ch. 141:16, amending 2025, 75:7
- File: hb2-2025.txt
- Note: Bracketed words are deleted text; the extraction ran the inserted words together. It reads: "the education freedom account program enrollment cap has not increased, pursuant to RSA 194-F:3, I-a". No certification was found or searched for on the department site (blocked).

**Fact:** The cap and priority rules are repealed once the department certifies that the cap has not increased for 2 consecutive school years

> 141:16 Education Freedom Accounts; Contingency. Amend 2025, 75:7 to read as follows: 75:7 Contingency. Sections 4 and 6 of this act shall take effect on the date the department of education certifies to the secretary of state and the director of the office of legislative services that [student applications] theeducationfreedomaccountprogramenrollmentcap hasnotincreased, pursuant to RSA194 - F:3, I - a, [for the education freedom account program have not exceeded the enrollment cap] for 2 consecutive school years.

### A39. RSA 194-F:10: phase-out grants

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2021, 91:431, eff. Aug. 24, 2021.
- URL: https://gc.nh.gov/rsa/html/XV/194-F/194-F-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/194-F/194-F-10.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 194-F:10, I-II
- File: rsa194f.txt

**Fact:** Districts get 50 percent of the lost grant in year one, 25 percent in year two; ended for new account students from July 1, 2026

> I. For each school district, the commissioner shall calculate the amount of the reduction in adequate education grants pursuant to RSA 194-F:2, I for each student receiving an EFA under this chapter. In the first year of the grant reduction, the commissioner shall calculate 50 percent of the reduction for each student and shall disburse that amount to the district as a district funding phaseout grant. In the second year of the grant reduction, the commissioner shall calculate 25 percent of the reduction for each student and shall disburse that amount to the district as a district funding phase-out grant. All district funding phase-out grants shall be included in the September 1 disbursement required pursuant to RSA 198:42. II. The phase-out grants will terminate for new EFA students receiving an EFA effective July 1, 2026.

## A: Charter schools, special education aid, building aid

### A40. RSA 194-B:11: chartered public school funding

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1995, 260:6. 1997, 334:15. 1998, 268:4. 1999, 17:58, VI. 2003, 273:2, 3. 2005, 257:15, 17, 18. 2006, 301:1, 4, 7. 2008, 173:12; 274:27; 274:36; 354:1, 4. 2009, 241:7. 2011, 224:154; 228:2; 258:1. 2012, 185:1. 2013, 144:63. 2015, 276:193, 259; 276:194. 2016, 22:1, 2; 262:2; 262:4. 2017, 156:95, 154, eff. July 1, 2017. 2022, 24:1, eff. June 17, 2022; 175:2, eff. July 1, 2022. 2023, 27:1, eff. July 16, 2023; 79:157, eff. July 1, 2023. 2024, 47:7, eff. July 1, 2024. 2025, 141:81, 82, eff. July 1, 2025.
- URL: https://gc.nh.gov/rsa/html/XV/194-B/194-B-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/194-B/194-B-11.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 194-B:11, I-III
- File: rsa194b.txt
- Note: Subparagraph (b)(1)(A) cites "RSA 198:40-a, II(a)-(c) and (e)", but 198:40-a, II as now printed has only (a) to (d). It then sends II(d) to the resident district.

**Fact:** District-authorized charters: the resident district pays at least 80 percent of its average cost per pupil; other-district pupils are state-paid

> For a chartered public school authorized by the school district, the pupil's resident district shall pay to such school an amount equal to not less than 80 percent of that district's average cost per pupil as determined by the department of education using the most recent available data as reported by the district to the department. For pupils resident in this state who attend full-time a chartered public school authorized by a school district other than the pupil's resident school district, the state shall pay tuition amounts pursuant to RSA 198:40-a directly to the chartered public school for such pupil in the chartered public school's ADMA. Nothing in this subparagraph shall alter or modify the funding of the Virtual Learning Academy Charter School.

**Fact:** State-authorized charters: state pays adequacy rates plus an additional grant ($4,900, adjusted 2 percent yearly); special education aid goes to the resident district

> (b)(1)(A) Except as provided in subparagraph (2), for a chartered public school authorized by the state board of education pursuant to RSA 194-B:3-a, the state shall pay tuition amounts pursuant to RSA 198:40-a, II(a)-(c) and (e) plus an additional grant of $4,900 to all chartered public schools for the fiscal year ending June 30, 2024 and each fiscal year thereafter, except for the Virtual Learning Academy Charter School, directly to the chartered public school for each pupil who is a resident of this state in the chartered public school's ADMA. Beginning July 1, 2024 and every fiscal year thereafter, the department of education shall adjust the per pupil amount of the additional grant pursuant to RSA 198:40-d. The state shall pay amounts required pursuant to RSA 198:40-a, II(d) directly to the resident district.

**Fact:** Online charters authorized after July 1, 2013 get adequacy rates only

> (2) For an online chartered public school which receives its initial authorization to operate from the state board of education pursuant to RSA 194-B:3-a on or after July 1, 2013, the state shall pay tuition amounts pursuant to RSA 198:40-a directly to the online chartered public school for each pupil who is a resident of this state in the chartered public school's ADMA. In this subparagraph, "online chartered public school" means a chartered public school which provides the majority of its classes and instruction on the Internet.

**Fact:** Paid from the education trust fund

> (d) The source of funds for payments under this section shall be moneys from the education trust fund established in RSA 198:39.

**Fact:** Resident district remains responsible for charter pupils' special education

> III. (a) In accordance with current department of education standards, the funding and educational decision-making process for children with disabilities attending a chartered public school shall be the responsibility of the resident district and shall retain all current options available to the parent and to the school district.

### A41. RSA 186-C:18: special education aid

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1981, 352:2. 1982, 39:11. 42:63. 1985, 244:6-8, 15, X; 320:1. 1987, 294:5, 6. 1988, 222:1. 1989, 357:1, 2. 1990, 140:2, X. 1992, 238:1, 3. 1996, 195:2. 1998, 243:1. 1999, 341:1, 2. 2001, 56:1. 2003, 215:2. 2008, 274:31; 302:21. 2011, 224:227. 2017, 156:96-100, eff. July 1, 2017. 2021, 209:2, Pt. IV, Sec. 1, eff. Oct. 9, 2021. 2023, 79:141, 142, eff. July 1, 2023. 2025, 138:1, 2, eff. Aug. 24, 2025; 141:276, eff. Sept. 1, 2025; 141:278, eff. July 1, 2025. 2026, 232:2, 3, eff. July 1, 2028.
- URL: https://gc.nh.gov/rsa/html/XV/186-C/186-C-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/186-C/186-C-18.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 186-C:18, III-IV
- File: rsa186c.txt

**Fact:** Current (until July 1, 2028): aid above 3.5 times state average per pupil spending; may be prorated, not below 80 percent of entitlement

> [Paragraph III effective until July 1, 2028; see also paragraph III set out below.] III. (a) The department of education shall distribute aid available under this paragraph as entitlement to such school districts as have a special education pupil for whose costs they are responsible, for whom the costs of special education in the fiscal year exceed 3 and 1/2 times the most current state average expenditure per pupil for the school year preceding the year of distribution. If in any year, the amount appropriated for distribution as special education aid in accordance with this section is insufficient therefor, the appropriation shall be prorated proportionally based on entitlement among the districts entitled to a grant, provided that the department of education shall distribute to the school district not less than 80 percent of the district's entitlement in the fiscal year.

**Fact:** Current split: district pays 20 percent and state 80 percent from 3.5 to 10 times; state pays all above 10 times

> (b) The school district shall be liable for 3 and 1/2 times the estimated state average expenditure per pupil for the school year preceding the year of distribution, plus 20 percent of the additional cost, up to 10 times the estimated state average expenditure per pupil for the school year preceding the year of distribution. (c) The department of education shall be liable for 80 percent of the cost above the 3 1/2 times the estimated state average expenditure per pupil for the school year preceding the year of distribution, up to 10 times the estimated state average expenditure per pupil for the school year preceding the year of distribution. The department of education shall be liable for all costs in excess of 10 times the estimated state average expenditure per pupil for the school year preceding the year of distribution. [Paragraph III effective July 1, 2028;

**Fact:** From July 1, 2028 (FY2029): threshold falls to 2.5 times

> III. (a) For the fiscal year ending June 30, 2029, based upon school year 2027-2028 costs, and for each fiscal year thereafter, the department of education shall distribute aid available under this paragraph as entitlement to such school districts as have a special education pupil for whose costs they are responsible, for whom the costs of special education in the fiscal year exceed 2 and 1/2 times the most current state average expenditure per pupil for the school year preceding the year of distribution.

**Fact:** From July 1, 2028: tiered shares, state 15, 80 and 90 percent

> (c) The department of education shall be liable for the following amounts, calculated using the most current state average expenditure per pupil for the school year preceding the year of distribution: (1) 15 percent of the portion of costs exceeding 2.5 times, but not exceeding 3.5 times, the state average expenditure per pupil. (2) 80 percent of the portion of costs exceeding 3.5 times, but not exceeding 10 times, the state average expenditure per pupil. (3) 90 percent of the portion of costs exceeding 10 times the state average expenditure per pupil.

**Fact:** Appropriated from the education trust fund

> IV. The amount necessary to fund special education aid under this section is hereby appropriated to the department from the education trust fund created under RSA 198:39.

### A42. RSA 198:15-a: school building aid grants

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1955, 335:9, par. 14-a. 1967, 449:2. 2003, 296:1; 306:1. 2005, 180:1, eff. Aug. 29, 2005. 2009, 144:12, eff. July 1, 2009. 2012, 275:1, eff. Aug. 18, 2012. 2021, 91:314, eff. July 1, 2021. 2023, 5:1, eff. June 25, 2023; 35:2, eff. July 1, 2023. 2024, 47:1, eff. July 1, 2024.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-15-a.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:15-a, I, IV
- File: rsa198.txt

**Fact:** Building aid comes from appropriations

> I. To aid local school districts and chartered public schools under RSA 194-B in meeting the costs of school buildings, the department of education shall, from funds appropriated by the general court to carry out the provisions of this subdivision, pay to the school districts and chartered public schools of the state, sums in accordance with the provisions of this subdivision, RSA 198:15-b, I(b) or the alternative school building aid provisions under RSA 198:15-u through RSA 198:15-w.

**Fact:** Annual cap of $50,000,000 less debt service unless an act provides otherwise; no state bonds

> IV. Beginning July 1, 2013, and every fiscal year thereafter, school building aid grants for construction or renovation projects approved by the department of education shall not exceed $50,000,000 per fiscal year less any debt service payments owed in the fiscal year, unless otherwise provided by an act of the general court. School building aid grants shall be funded from appropriations in the state operating budget and no state bonds shall be authorized or issued for the purpose of funding such school building aid grants.

### A43. RSA 198:15-b: amount of building aid

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1955, 335:9, par. 14-b. 1957, 301:1. 1963, 277:3. 1965, 150:2. 1967, 362:4; 399:1; 449:3. 1969, 347:4. 1971, 452:1. 1975, 447:1. 1979, 208:1; 459:4. 1981, 568:84. 1983, 469:63, 148, 149. 1998, 214:1. 2000, 215:2, 3. 2003, 296:3, 4; 306:1. 2004, 124:1. 2005, 180:2; 208:1, 2; 228:1. 2006, 131:1, eff. May 19, 2006. 2010, 327:2, eff. Sept. 18, 2010. 2012, 275:2, eff. Aug. 18, 2012. 2013, 226:2, eff. Sept. 13, 2013 at 12:01 a.m.; 239:1, eff. Sept. 13, 2013. 2023, 35:1, eff. July 1, 2023. 2024, 47:2, eff. July 1, 2024; 226:2, 3, eff. Sept. 17, 2024.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-15-b.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:15-b, I(b)
- File: rsa198.txt

**Fact:** Post-2013 projects are figured under 198:15-u to 15-w; 80 percent paid on approval, balance on completion

> (b)(1) For construction authorized by a school district after July 1, 2013, the amount of grant to the school district shall be calculated based on the criteria set forth in RSA 198:15-u through RSA 198:15-w. (2) The state board of education shall approve the disbursement of 80 percent of the eligible grant amount upon approval of the application for school building aid grants by the state board of education, and shall disburse the balance of the grant amount upon completion of the construction and verification of the final cost of construction by the department of education.

### A44. RSA 198:15-u: building aid definitions

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2003, 296:2, eff. July 1, 2005.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-15-u.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:15-u
- File: rsa198.txt

**Fact:** Median family income and equalized valuation per pupil

> I. "Median family income" means that income for each municipality using the most recent data available from the United States Bureau of the Census. II. "Equalized valuation per pupil" means the average equalized valuation within the school district over the most recent 5 years divided by the current number of pupils within the school district expressed as an average from the most recent 5 years of available data collected by the department of education.

### A45. RSA 198:15-v: alternative school building aid grants

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2003, 296:2, eff. July 1, 2005. 2012, 275:6, eff. Aug. 18, 2012.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-15-v.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:15-v, I, II(b)
- File: rsa198.txt

**Fact:** Rank municipalities by valuation per pupil and median family income; average the two ranks

> (a) Determine each municipality's equalized valuation per pupil by dividing the municipality's equalized valuation by the average daily membership in residence within each municipality. Assign each municipality a rank beginning with the municipality having the lowest equalized valuation per pupil ranked as number one, and continuing therefrom. (b) Determine each municipality's median family income, and assign each municipality a rank beginning with the municipality having the lowest median family income ranked as number one and continuing therefrom. (c) Add the rankings assigned in subparagraphs I(a) and I(b) and divide the sum by 2 to yield the building aid factor.

**Fact:** Post-July 2013 projects: 60 to 30 percent of approved costs by factor

> (b) For projects approved after July 1, 2013, the amount of the grant to any school district, city, cooperative school district, joint maintenance agreement, or receiving district shall be a sum equal to the percentage of all approved costs for construction or purchase of school buildings according to the following table: | | Building Aid Factor | Building Aid Grant | | | | | 0-59 | 60 percent | | | | | 60-69 | 55 percent | | | | | 70-89 | 45 percent | | | | | 90-114 | 40 percent | | | | | 115 or greater | 30 percent

### A46. RSA 198:15-w: procedures

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2003, 296:2, eff. July 1, 2005.
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/XV/198/198-15-w.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 198:15-w
- File: rsa198.txt

**Fact:** 198:15-c to 15-h apply

> The provisions of RSA 198:15-c through 198:15-h shall apply to any grant made under this subdivision.

## A: Tax and budget caps

### A47. RSA 32:5-i: school district local tax cap and central office cap (2026)

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2026, 324:1, eff. Sept. 1, 2026. Appropriations
- URL: https://gc.nh.gov/rsa/html/III/32/32-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/III/32/32-5-i.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 32:5-i
- File: rsa32.txt
- Note: 2026, ch. 324, effective September 1, 2026. The ballot text says "adopted for a two-year period"; paragraph XII sets FY2028 or FY2030 start years and paragraph XVII ends the caps on January 1, 2032. How long one adoption lasts should not be stated without checking these against each other.

**Fact:** Repeal date note

> [RSA 32:5-i repealed by 2026, 324:3, effective January 1, 2032.]

**Fact:** Question on the November 2026 and November 2028 general election ballot in every town and ward

> I. During the November 2026 and November 2028 state general elections, every town and ward in a city shall conduct a vote on a local tax cap question for their school district and a fixed cap on the school administrative unit central office administrative budget. The question shall appear on the ballot by operation of law and shall not require a warrant article, citizen petition, or separate local legislative approval.

**Fact:** Ballot wording: 2-year limit on levy growth (inflation plus new construction), 6 percent central office limit, three-fifths vote

> V. The school district local tax cap and school administrative unit fixed cap question on the ballot for towns and wards with an annual school district meeting shall read: "Shall the [name of municipality] limit property tax growth for [name(s) of school district(s)] under RSA 32:5-i? If adopted for a two-year period: (1) the local property tax levy may not grow beyond the prior year's amount, adjusted for inflation and new construction; (2) SAU central office spending may not exceed 6 percent of total school district appropriations; and (3) bonded capital costs are excluded from both limits. These caps apply only to administrative operations of the SAU central office and do not affect classroom instruction, school-based services, or other municipal expenditures. These limits may be overridden as provided in RSA 32:5-i. Adoption requires a three-fifths (3/5) majority vote."

**Fact:** Each district and each school administrative unit needs three-fifths of voters across its municipalities

> VI. (a) The moderator of each municipality or ward in the school district shall report the results on the question to the secretary of the school administrative unit board for the school district. If a 3/5 majority of the voters voting in the municipalities and wards served by the school district approve the question, then the maximum allowable levy per the local tax cap for the district under paragraph VIII shall be binding. (b) The moderator of each municipality or ward in the school administrative unit shall report the results on the question to the secretary of the school administrative unit board served by the municipality or ward. If a 3/5 majority of the voters voting in the municipalities and wards served by the school administrative unit approve the question, then the SAU fixed cap for the SAU central office administrative budget under paragraph IX shall be binding. (c)

**Fact:** Maximum levy = prior levy times (1 + inflation + net new property growth), bonded capital excluded; inflation is March Northeast CPI-U

> VIII. (a) The maximum allowable levy shall equal: Prior fiscal year property tax levy (excluding bonded capital costs as defined in paragraph XVI) x (1 + inflation + net new taxable property growth). Bonded capital costs, as defined in paragraph XVI, shall be excluded from both the prior fiscal year property tax levy and the maximum allowable levy calculated under this paragraph. No amount attributable to bonded capital costs shall be included in the prior fiscal year levy for purposes of calculating the maximum allowable levy in any subsequent year. (b) "Inflation" means the one year (12 month) percentage change in the Consumer Price Index for All Urban Consumers, Northeast Region, as published by the Bureau of Labor Statistics, United States Department of Labor, using the amount published for the month of March in the prior fiscal year.

**Fact:** Market appreciation and revaluation do not count as growth

> (2) "Net new taxable property growth" shall not include: (A) Market appreciation; (B) Revaluation or reassessment; or (C) Changes in assessment methodology.

**Fact:** Central office cap is 6 percent of district appropriations

> IX. In the municipalities and wards served by a school administrative unit where the school administrative unit fixed cap question under this section is approved by the voters, the fixed cap for school administrative unit central office administrative budgets shall be 6 percent of the sum of the total school district appropriation amounts, except costs of bonded capital projects pursuant to paragraph XVI, in the school districts comprising the SAU.

**Fact:** Override by three-fifths at annual meeting

> X. The legislative body may vote to exceed the school district local tax cap or the school administrative unit fixed cap using the override procedures provided in these subparagraphs. (a) The provisions of this subparagraph shall apply only to districts with an annual meeting.

**Fact:** Override vote threshold

> If a 3/5 majority or the super majority as determined under a charter pursuant to RSA 49-D of those voting on the question vote "yes," the appropriation is approved.

**Fact:** Revenue department will not approve a rate above the cap

> XI. No municipal tax rate shall be set that causes a taxing authority to exceed its certified limits under this section.

**Fact:** Caps start FY2028 (2026 vote) or FY2030 (2028 vote)

> XII. If approved at the November 2026 state general election, the school district local tax cap or the school administrative unit fixed cap, or both, shall apply beginning with the fiscal year 2028 school district total budget or school administrative unit budget, as applicable.

**Fact:** Stricter existing caps still apply

> XIV. Nothing in this section may be construed to repeal, supersede, or diminish any property tax limitation that is more restrictive under existing law, a municipal charter, or a local ordinance. When more than one property tax limitation, tax cap, local tax cap, or budget cap applies, each applicable limitation must be fully satisfied.

**Fact:** Expires January 1, 2032

> XVII. The provisions of this section shall expire on January 1, 2032. Any school district local tax cap or school administrative unit fixed cap adopted pursuant to this section shall cease to have legal effect as of that date. The expiration of this section shall not affect the validity of any appropriation, budget, or tax rate lawfully established prior to January 1, 2032.

### A48. RSA 32:5-b: local tax cap (optional, older law)

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2011, 234:6, eff. July 5, 2011. 2013, 58:1, eff. Aug. 5, 2013. 2024, 106:1, eff. Sept. 1, 2024; 353:1, eff. Oct. 1, 2024. 2025, 170:1, eff. Sept. 13, 2025; 183:1, eff. Sept. 13, 2025.
- URL: https://gc.nh.gov/rsa/html/III/32/32-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/III/32/32-5-b.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 32:5-b, I, III
- File: rsa32.txt

**Fact:** An adopting town or district limits growth in local taxes raised

> I. In a town or district that has adopted this section, the estimated amount of local taxes to be raised for the fiscal year shall include the operating budget and all other warrant articles with a tax impact, certified by the governing body or the budget committee and posted on the warrant for the annual meeting pursuant to RSA 32:5. The estimated amount of local taxes to be raised for the fiscal year shall not exceed the local taxes raised for the prior year, as shown on the same budget and adjusted as provided in paragraph I-a and II, by more than the tax cap authorized when this section was adopted.

**Fact:** Override by three-fifths

> III. The legislative body may override the cap by the usual procedures applicable to annual meetings of the legislative body, provided that: when a proposed appropriation will cause the amount of local taxes raised by the town or district to exceed the tax cap under this section or the total amount already raised and appropriated has caused the amount of local taxes raised by the town or district to exceed the tax cap under this section, voting on the appropriation question shall be by ballot, except in the case of a legislative body that uses an official ballot form of meeting under RSA 40:13 or under a charter adopted pursuant to RSA 49-D. If a 3/5 majority or the supermajority as determined under a charter pursuant to RSA 49-D of those voting on the question vote "yes," the appropriation is approved.

### A49. RSA 32:5-c: adoption of local tax cap

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 2011, 234:6, eff. July 5, 2011. 2025, 183:2-4, eff. Sept. 13, 2025.
- URL: https://gc.nh.gov/rsa/html/III/32/32-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/III/32/32-5-c.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 32:5-c, I
- File: rsa32.txt

**Fact:** Adoption needs three-fifths

> I. The provisions of RSA 32:5-b may be adopted by any local political subdivision of the state whose legislative body raises and appropriates funds through an annual meeting. A 3/5 majority of those voting on the question shall be required to adopt the provisions of RSA 32:5-b.

### A50. RSA 32:18: 10 percent limit over budget committee recommendation

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1993, 332:1, eff. Aug. 28, 1993. 2004, 68:2, eff. July 6, 2004.
- URL: https://gc.nh.gov/rsa/html/III/32/32-mrg.htm (chapter, the saved text); section link https://gc.nh.gov/rsa/html/III/32/32-18.htm (by pattern, not confirmed)
- Accessed: 2027-01-01
- Pinpoint: RSA 32:18
- File: rsa32.txt
- Note: RSA 32:18-a allows a bond override.

**Fact:** Where adopted, appropriations may not exceed the budget committee total by more than 10 percent

> In any municipality electing this subdivision, or any district wholly within a town electing this subdivision, the total amount appropriated at any annual meeting shall not exceed by more than 10 percent the total amount recommended by the budget committee for such meeting. In official ballot referendum municipalities, the recommendation of the budget committee made for the first session of the meeting shall be used for determining the 10 percent limitation. These totals shall include appropriations contained in special warrant articles.

### A51. RSA 49-C:33: city charter spending caps

- Type: statute
- Issuing body: New Hampshire General Court
- Date: Source note: 1991, 304:11. 2011, 234:3, eff. July 5, 2011. 2021, 88:2, eff. Aug. 20, 2021.
- URL: https://gc.nh.gov/rsa/html/III/49-C/49-C-33.htm
- Accessed: 2027-01-01
- Pinpoint: RSA 49-C:33, I(d)
- File: rsa49c33.txt
- Note: Relevant to city school budgets. RSA 49-D:3 (charter towns) was not retrieved.

**Fact:** City charters may cap annual increases in the amount raised by taxes, with a supermajority override

> (d) A limit on the annual spending increases that increase the amount raised by taxes under the city budget adopted pursuant to RSA 49-C:23. Such a tax cap shall provide for an override threshold on a vote to exceed the limit on annual increases which shall be by a supermajority as determined in the charter.

## A: Legislative Budget Assistant, State Aid Book

### A52. LBA State Aid Book 2026: Adequate Education Aid description (FY2026)

- Type: agency document
- Issuing body: Office of Legislative Budget Assistant
- Date: State Aid to Cities, Towns, and School Districts, Fiscal Year Ending June 30, 2026 (dated October 1, 2026)
- URL: https://gc.nh.gov/LBA/Budget/State-Aid-Book-2026.pdf
- Accessed: 2027-01-01
- Pinpoint: PDF pages 5-7
- File: state-aid-2026.txt
- Note: The description says it comes from the Department of Education website. It describes FY2026 and does not cover fiscal capacity disparity aid.

**Fact:** ADM of resident students; prior year

> Adequacy Aid is calculated using the Average Daily Membership (ADM) of the students who reside within a municipality. Any full-time student K-12 enrolled in school for the entire year has an ADM of 1.00. If a student moves mid-year, they are counted as a fractional ADM in each municipality. Pursuant to statute, the previous school year ADM (2024-2025) is used in calculating the next fiscal year (FY 2026) adequacy aid.

**Fact:** Who is in the count

> The total ADM for a municipality consists of: • Students who attended a school operated by their resident district. • Students tuitioned by the resident district to a district-operated school in NH or another State. • Students tuitioned by the resident district to a non-public school, such as a special education program. • Preschool students are not included. • Charter schools students are not included, except as provided for in RSA 194-B:11. • Home school students enrolled in high school academic courses at the rate of 0.15 ADM per course.

**Fact:** FY2026 rates: base $4,265.64; meals $2,392.92; special education $2,184.84; English learner $832.32

> For 2026, the base per pupil rate is $4,265.64 per ADM. Adequacy includes an additional rate for certain students as follows: o $2,392.92 for a free or reduced-price meal (F&R) eligible student. This eligibility determination is based on household income not participation in a lunch program. Students from households receiving TANF or SNAP are automatically eligible. Others are certified if parents/guardians provide income information. o $2,184.84 for a special education (SPED) student who has an individualized educational plan (IEP). o $832.32 for an English Language Learner (ELL) receiving English Language instruction. Students who have advanced to the monitoring stage are not included. For each municipality, the cost of an opportunity for an adequate education is calculated by applying the base rate and applicable additional rates to the ADM of each student.

**Fact:** SWEPT: collected by municipalities, sent to school districts, credited to towns in cooperatives; called a state tax

> Pursuant to Statute, the Department of Revenue Administration determines the minimum tax rate needed to raise at least $363 million from the Statewide Education Property Tax (SWEPT) for the following school year. The tax rate, rounded to the nearest one-half cent, is applied to equalized valuations without utilities to achieve the minimum amount needed to be raised by the State. (RSA 76:3 and RSA 76:8). Municipalities collect the SWEPT and send the total assessment amount directly to its school district(s). Within cooperative districts the assessment amount is credited to the individual towns. While municipalities are responsible for collecting and distributing this tax revenue, SWEPT is a State tax, not a local tax. For FY2026, a tax rate of $1.120 per thousand will be applied to April 1, 2023 equalized values.

**Fact:** Order of calculation; preliminary grant is zero where SWEPT exceeds cost

> When the SWEPT assessment is subtracted from the cost of adequacy, the balance is the preliminary grant. Next, the Extraordinary Needs grant is added. If SWEPT is more than the cost of adequacy, then the preliminary grant is zero.

**Fact:** FY2026 extraordinary need parameters

> If the EVFRP is over $6,866,640, then no Extraordinary Needs Grant will be awarded. If the EVFRP is under $1,664,640, then the grant will be calculated by multiplying each F&R eligible pupil by $11,500. A municipality with an EVFRP between $1,664,640 and $6,866,640 will have a grant equal to $0.00221 for each dollar below $6,866,640 per F&R ADM.

**Fact:** Equalized value used for the grant includes utilities, railroads and payments in lieu of taxes

> The municipality’s equalized valuation includes utilities, railroad properties, and payments in lieu of taxes. This equalized valuation measurement is divided by the number of F&R eligible students to get the EVFRP for each municipality.

**Fact:** Hold harmless 80 percent in FY2026; none where SWEPT exceeds cost

> In Fiscal Year 2025, the hold harmless grant was calculated and awarded to ensure the adequacy grant for a community was at least 104 percent of the Fiscal Year 2024 estimate of the adequacy grant as estimated by NHED on 11/15/2022. For Fiscal Year 2026, the hold harmless grant will be 80 percent of the amount provided in Fiscal Year 2025. No hold harmless grant is awarded to any community with a SWEPT higher than the calculated cost of an adequate education.

**Fact:** Payment schedule

> September 1st is 20 percent of your annualized adequacy grant. • November 1st is 20 percent of your annualized adequacy grant. • January 1st is 30 percent of your annualized adequacy grant. • April 1st is 30 percent of your annualized adequacy grant or whatever percentage is need to ensure you are given your full adequacy amount, if ADM data has changed.

### A53. LBA State Aid Book 2026: does "Adequate Education Grants" include SWEPT?

- Type: agency document
- Issuing body: Office of Legislative Budget Assistant
- Date: State Aid to Cities, Towns, and School Districts, Fiscal Year Ending June 30, 2026 (dated October 1, 2026)
- URL: https://gc.nh.gov/LBA/Budget/State-Aid-Book-2026.pdf
- Accessed: 2027-01-01
- Pinpoint: PDF pages 8, 17, 23
- File: state-aid-2026.txt
- Note: NOT STATED: no sentence in the book says whether these figures include SWEPT. Atlas inference only: the book says the preliminary grant is zero where SWEPT exceeds cost (A35), yet property-rich New Castle and Moultonborough show large amounts here, and neither has a year at zero. That points to SWEPT being included. Confirm with the Department of Education town file before calling any of these totals state cash.

**Fact:** Table heading: state accounting unit for "Adequate Education Grants"

> Adequate Education Grants Accounting Unit 06-56-56-5670-3043, class 079 City/Town FY 2017 FY 2018 FY 2019 FY 2020 FY 2021 FY 2022 FY 2023 FY 2024 FY 2025 FY 2026

**Fact:** New Castle row, FY2017-FY2026 (FY2026: $1,666,173)

> NEW CASTLE $1,705,919 $1,667,093 $1,603,889 $1,489,633 $1,414,312 $1,461,482 $1,575,445 $1,604,891 $1,476,609 $1,666,173

**Fact:** Moultonborough row (FY2026: $7,151,245)

> MOULTONBOROUGH $6,417,997 $6,682,342 $6,415,983 $6,535,677 $6,308,270 $6,520,888 $6,493,852 $6,684,886 $7,230,520 $7,151,245

**Fact:** Statewide total row (FY2026: $1,079,599,564)

> Total $936,504,198 $926,382,935 $915,723,893 $962,496,843 $1,012,578,424 $988,106,670 $970,618,080 $1,065,267,800 $1,064,366,821 $1,079,599,564

### A54. LBA State Aid Book 2026: statewide schedule, education, FY2017-FY2027

- Type: agency document
- Issuing body: Office of Legislative Budget Assistant
- Date: State Aid to Cities, Towns, and School Districts, Fiscal Year Ending June 30, 2026 (dated October 1, 2026)
- URL: https://gc.nh.gov/LBA/Budget/State-Aid-Book-2026.pdf
- Accessed: 2027-01-01
- Pinpoint: PDF page 4; detail totals on later pages
- File: state-aid-2026.txt
- Note: The saved text separates labels from figures; the row-to-label match is by order, and the FY2026 values for adequacy, building and special education agree with the totals on the detail pages.

**Fact:** Row labels, in order

> 1 Adequate Education Aid 2 Building Aid 3 Dropout Prevention 4 Kindergarten Aid 5 School Breakfast 6 School Lunch 7 Special Education 8 Tuition & Transportation 9 Public School Infrastructure Fund 10 Retirement Normal Contribution - Teachers 11 EFA Phase-Out Grants Education Total

**Fact:** Column heads: FY2017-FY2026 actual, FY2027 budget

> FY 2017 FY 2018 FY 2019 FY 2020 FY 2021 FY 2022 FY 2023 FY 2024 FY 2025 FY 2026 FY 2027 Actual Actual Actual Actual Actual Actual Actual Actual Actual Actual Budget

**Fact:** Education rows 1-11 and education total (the last row). FY2026 / FY2027: adequacy $1,079,599,564 / $1,082,912,417; building $22,719,883 / $12,039,788; breakfast $192,037 / $290,515; lunch $834,366 / $832,003; special education $49,917,000 / $49,917,000; tuition and transportation $9,000,000 / $9,000,000; infrastructure fund $4,820,804 / $5,222,377; EFA phase-out $1,046,651 / $1,000,000; total $1,168,614,454 / $1,161,214,100

> 936,504,198 926,382,935 915,723,893 962,496,843 1,012,578,424 988,106,670 970,618,080 1,065,267,800 1,064,366,821 1,079,599,564 1,082,912,417 37,098,071 36,530,219 33,695,932 37,294,872 29,394,930 37,363,272 44,588,611 35,233,753 41,192,647 22,719,883 12,039,788 674,317 714,631 675,132 325,322 203,968 - - - - - - - - 10,534,441 178,501 - 155,253 537,706 118,900 - 484,150 - 102,339 105,682 109,848 176,927 140,409 191,226 226,746 210,796 226,577 192,037 290,515 820,847 832,003 832,003 832,003 831,271 832,023 832,003 832,003 832,003 834,366 832,003 22,300,002 22,323,179 22,317,665 30,800,000 29,626,759 31,797,250 33,917,000 33,917,000 33,917,000 49,917,000 49,917,000 7,411,702 7,562,846 7,712,000 9,000,000 9,000,000 9,000,000 9,000,000 9,000,000 9,000,000 9,000,000 9,000,000 - 453,711 11,849,464 3,952,325 10,773,964 - 1,095,848 2,400,826 8,346,131 4,820,804 5,222,377 - - - - - - 17,943,741 - - - - - - - - - - 643,939 887,840 1,059,681 1,046,651 1,000,000 1,004,911,477 994,905,206 1,003,450,377 1,045,056,792 1,092,549,725 1,067,445,694 1,079,403,673 1,147,868,919 1,158,940,861 1,168,614,454 1,161,214,100

### A55. LBA State Aid Book 2026: program descriptions

- Type: agency document
- Issuing body: Office of Legislative Budget Assistant
- Date: State Aid to Cities, Towns, and School Districts, Fiscal Year Ending June 30, 2026 (dated October 1, 2026)
- URL: https://gc.nh.gov/LBA/Budget/State-Aid-Book-2026.pdf
- Accessed: 2027-01-01
- Pinpoint: PDF pages 24, 27, 40, 73-74, 86, 93-94, 118
- File: state-aid-2026.txt
- Note: The special education summary omits the 80 percent floor on proration, which the book gives on page 74.

**Fact:** Building aid

> Building aid is paid to school districts by the State Board of Education to help defray the cost of school buildings.

**Fact:** Building aid appropriations, 2025 budget: $14,762,183 (FY2026), $12,039,788 (FY2027)

> Chapter 140, Laws of 2025, (the operating budget) appropriated education trust funds in the amount of $14,762,183 for the fiscal year ending June 30, 2026, and $12,039,788 for the fiscal year ending June 30, 2027.

**Fact:** Kindergarten: full-day pupils now funded within adequacy

> Full day kindergarten is now funded as part of the cost of an opportunity for an adequate education.

**Fact:** Special education aid

> Per RSA 186-C:18, III, Special Education Aid is paid to school districts that have a special education student for whom costs of special education exceed three- and one-half times the estimated state average expenditure per pupil of the school year preceding the year of distribution. The aid is an amount equal to 80% of the amount of the special education cost that is between three- and one-half times and ten times the state average expenditure per pupil plus 100% of the amount over ten times the state average expenditure per pupil. If the amount appropriated is not sufficient to fund the amount entitled, the appropriation will be prorated proportionally among the school districts.

**Fact:** Career and technical education tuition and transportation

> The Department of Education is authorized to pay from its budget the cost of tuition and transportation expenses for full or part time students from sending schools who attend regional career and technical education centers.

**Fact:** Public school infrastructure fund; $5,000,000 in each of FY2026 and FY2027

> Appropriations for grants of $5,000,000 in each FY 2026 and FY 2027 were included in the operating budget.

**Fact:** EFA phase-out grants end for new account students July 1, 2026

> II. The phase-out grants will terminate for new EFA students receiving an EFA effective July 1, 2026.

## Part B. Reform history and recent law

Built January 1, 2027. Read in parts with `node scripts/sources/packet.mjs`.

## B: Retrieval notes

- Downloads went through `dl/get.py`. During the day gc.nh.gov returned 403 on one page (`/statstudcomm/committees/1506/`); the script then stopped all requests to the host, and none was made by another route. Items still needed from gc.nh.gov are under "B: Not found".
- Session-law pages and enrolled PDFs show removed words in brackets or run them together with new words. Quote the codified statute for current law.
- Statute pages were saved by chapter (the merged "-mrg.htm" page).

## B: Findings to read first

- The 2017 kindergarten keno law is 2017, chapter 229 (Senate Bill 191), not chapter 100. RSA 198:40-a cites 2017, 100:2; the chapter 100 text was not opened, so what it did is not verified.
- The one-year reduction happened: 2021, 91:322 set the fiscal year 2023 statewide education property tax to raise $263,000,000, $100,000,000 below $363,000,000, and 91:323 made up lost grants.
- 2011, chapter 258 ended the remittance of excess tax. Its analysis says so in one sentence (B7).
- 2025: chapter 141 added fiscal capacity disparity aid and the $3,750 cap; chapter 142 delayed the cap to July 1, 2027.
- 2026: chapter 19 amended RSA 193-E:1 and 198:40-a, III. From the source notes in the codified text, no other 2026 act amended RSA 198:38 to 198:42, and none amended RSA 76:3 or 76:8. 2026 acts did amend 186-C:18 (ch. 232, from July 1, 2028), 194-F:2 (ch. 297), 194-F:4 (ch. 256, from July 1, 2027), 195:7 (ch. 297) and 32 (ch. 324).
- No opened source compares New Hampshire with New Jersey or Wyoming on court-driven school finance.

## B: Conflicts

- Tax cap results: NHPR, November 4, reports at least 113 communities (from WMUR); NHPR, December 22, reports 91 school districts (B25). `claims.md` records 93 of 179 districts from an advocacy group's tally. The Secretary of State count is needed.
- Municipalities where the statewide tax covers the whole cost: New Hampshire Fiscal Policy Institute says 56 in its fiscal year 2026 article (B22) and implies 40 ("all but 40") in its fiscal year 2027 brief (B21). Different years.
- Freedom account waitlist: 943 (Children's Scholarship Fund, August 13, 2026) against 1,070 (InDepthNH, August 25, 2026, citing the dashboard). Different dates (B26, B27).

## B: Session laws

### B1. 1999, chapter 17 (House Bill 117), the first statewide property tax and adequacy grants

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved April 29, 1999
- URL: https://gc.nh.gov/legislation/1999/HB0117.html (accessed 2027-01-01)
- Pinpoint: 17:1, 17:14, 17:41 (RSA 198:40, 198:41, 198:46)
- File: leg_1999_HB0117.txt

**Fact:** The act answers Claremont II.

> I. In December 1997, the New Hampshire supreme court in the Claremont II decision ruled that it is the state's duty to define and provide all New Hampshire's public school students with an adequate education, and further that the manner of raising revenue to pay for an adequate education be through a system of taxation that is proportional in substance and just and reasonable in application.

**Fact:** The original rate: $6.60 per $1,000.

> 76:3 Education Property Tax. An annual education property tax at the uniform rate of $6.60 on each $1000 of the value of taxable property is hereby imposed on all persons and property taxable pursuant to RSA 72 and RSA 73, except property subject to tax under RSA 82 and RSA 83-F.

**Fact:** Per-pupil cost was set from the spending of low-cost districts with passing test results, multiplied by .9025.

> (1) The department of education shall identify those school districts where 40 to 60 percent of the elementary pupils enrolled in the grades tested on the day testing began, achieved a scaled score, in the statewide educational improvement and assessment program administered pursuant to RSA 193-C, in all areas tested, equivalent to performance at the basic level or above. (2) From the school districts identified in subparagraph I (b)(1) of this section, the department of education shall then identify those school districts that have the lowest base expenditure per pupil as calculated pursuant to subparagraph I(a) and which represent, as nearly as possible, 50 percent of the average daily membership in attendance at the elementary level of the school districts identified in subparagraph I(b)(1) of this section. (3) The department of education shall calculate the average base cost per pupil of an adequate education at the elementary school level by multiplying the base expenditure per pupil of each school district identified in subparagraph I(b)(2) of this section by the average daily membership in attendance at each of the selected school districts, and add the results across all districts selected. This sum shall then be divided by the total average daily membership in attendance at the elementary school level in all of the selected school districts and the result shall be multiplied by .9025.

**Fact:** The grant was cost minus the property tax warrant.

> (c) Subtract from the sum of subparagraph (b) the amount of the education property tax warrant to be issued by the commissioner of revenue administration for such municipality reported pursuant to RSA 76:9 for the next tax year.

**Fact:** Excess tax was sent to the state (the "donor town" rule; the act does not use that term).

> I. Except as provided in paragraph IV and RSA 198:48, VI, municipalities for which the education property tax exceeds the amount necessary to fund an adequate education determined by RSA 198:40 shall collect and remit such excess amount to the department of revenue administration on or before March 15 of the tax year in which the excess occurs.

**Fact:** Approval date.

> Approved: April 29, 1999

### B2. 1999, chapter 338 (House Bill 999), the tax reenacted after the October 1999 ruling

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved November 3, 1999
- URL: https://gc.nh.gov/legislation/1999/HB0999.html (accessed 2027-01-01)
- Pinpoint: 338:1, 338:2, 338:11
- File: leg_1999_HB0999.txt

**Fact:** The act reenacted the tax after the court held parts of chapter 17 unconstitutional.

> I. In view of the Supreme Court decision of October 15, 1999, which determined that portions of the statewide property tax enacted in 1999, 17, are unconstitutional, the New Hampshire general court desires to reenact a state wide property tax to provide funding for an adequate public education.

**Fact:** The rate stayed $6.60.

> 76:3 Education Property Tax. An annual education property tax at the uniform rate of $6.60 on each $1000 of the value of taxable property

**Fact:** Excess tax was remitted to the state.

> I. Municipalities for which the education property tax exceeds the amount necessary to fund an adequate education determined by RSA 198:40 shall collect and remit such excess amount to the department of revenue administration on or before March 15 of the tax year in which the excess occurs.

**Fact:** Approval date.

> (Approved: November 3, 1999)

### B3. 2005, chapter 257 (House Bill 616), targeted aid formula and the fixed $363,000,000

- Type: public act
- Issuing body: New Hampshire General Court
- Date: enacted without signature July 16, 2005
- URL: https://gc.nh.gov/legislation/2005/HB0616.html (accessed 2027-01-01)
- Pinpoint: Amended analysis; 257:1, 257:2, 257:10
- File: leg_2005_HB0616.txt

**Fact:** Bill analysis: new formula with targeted aid.

> I. Beginning July 1, 2005, establishes a new education funding formula for municipalities and sets forth criteria whereby municipalities may receive local tax capacity aid, targeted per pupil aid, and statewide enhanced education tax capacity aid for pupils in the public schools.

**Fact:** The tax became a fixed yield, $363,000,000, with the rate set to raise it.

> 76:3 Statewide Enhanced Education Tax. Beginning July 1, 2005, and every fiscal year thereafter, the commissioner of the department of revenue administration shall set the statewide enhanced education tax rate at a level sufficient to generate revenue of $363,000,000

**Fact:** The stated approach: aim aid at communities with low property values.

> Accordingly, the general court has determined that the most equitable method to provide educational opportunity to our children is to target aid to those communities with low property values.

**Fact:** Excess tax was still remitted to the state.

> Any excess shall be remitted to the department of revenue administration on or before March 15 of the tax year in which the excess occurs.

**Fact:** Enactment.

> (Approved: Enacted in accordance with Article 44, Part II of N.H. Constitution, without signature of the governor, July 16, 2005)

### B4. 2007, chapter 270 (House Bill 927), the definition of an adequate education

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved June 29, 2007
- URL: https://gc.nh.gov/legislation/2007/HB0927.html (accessed 2027-01-01)
- Pinpoint: 270:1, I and III; 270:2 (RSA 193-E:2-a)
- File: leg_2007_HB0927.txt

**Fact:** The act responds to Londonderry (2006).

> III. In September 2006, the New Hampshire supreme court ruled in Londonderry School District SAU #12 & a. v. State of New Hampshire that the state had not met its duty to define a constitutionally adequate education for New Hampshire’s public school students by not identifying the specific criteria and the substantive education program that delivers the opportunity for an adequate education.

**Fact:** The school approval standards became the definition, from the 2008-2009 school year.

> I. Beginning in the school year 2008-2009, the specific criteria and substantive educational program that deliver the opportunity for an adequate education shall be defined and identified as the school approval standards in the following areas:

**Fact:** Subjects listed.

> the subject areas of English/language arts and reading, mathematics, science, social studies, the arts, world languages, technology, information and communication technologies, health, and physical education.

**Fact:** A joint committee was to cost it.

> There is hereby established the joint legislative oversight committee on costing an adequate education.

**Fact:** Approval date.

> Approved: June 29, 2007

### B5. 2008, chapter 173 (Senate Bill 539), the cost of an adequate education

- Type: public act
- Issuing body: New Hampshire General Court
- Date: enacted without signature June 10, 2008
- URL: https://gc.nh.gov/legislation/2008/SB0539.html (accessed 2027-01-01)
- Pinpoint: Amended analysis; 173:5 (RSA 198:40-a)
- File: leg_2008_SB0539.txt

**Fact:** Analysis: per-pupil cost with differentiated aid.

> I. Determines the per pupil cost of the opportunity for an adequate education which includes differentiated aid distributed to schools based on the number of pupils receiving special education services, or eligible for a free or reduced-price lunch, or who are English language learners.

**Fact:** Analysis: fiscal capacity disparity aid based on property value and income.

> IV. Provides fiscal capacity disparity aid, in addition to aid for the cost of the opportunity for an adequate education, based on a municipality’s equalized valuation, including utilities, per pupil and median family income.

**Fact:** Base cost of $3,450 from July 1, 2009.

> I. Beginning July 1, 2009, and for every biennium thereafter, the annual cost of providing the opportunity for an adequate education as defined in RSA 193-E:2-a shall be $3,450 per pupil attending a public school, plus any applicable differentiated aid for which a pupil is eligible.

**Fact:** Enactment.

> Approved: Enacted in accordance with Article 44, Part II of New Hampshire Constitution, without signature of the governor, June 10, 2008.

### B6. 2011, chapter 258 (House Bill 337): formula change, stabilization grants

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved July 13, 2011
- URL: https://gc.nh.gov/legislation/2011/HB0337.html (accessed 2027-01-01)
- Pinpoint: Title; amended analysis I, II, V, VI; 258:2, 258:3
- File: leg_2011_HB0337.txt

**Fact:** Title.

> AN ACT amending the calculation and distribution of adequate education grants, repealing fiscal capacity disparity aid, and providing stabilization grants to certain municipalities.

**Fact:** Flat aid of $1,725 per pupil eligible for free or reduced-price meals, and fiscal capacity disparity aid repealed.

> I. Sets the amount of differentiated aid at $1,725 for each pupil eligible for the free or reduced-price meal program. II. Repeals the calculation and distribution of fiscal capacity disparity aid.

**Fact:** A cap on growth and a stabilization grant.

> V. Beginning July 1, 2013, provides that a municipality’s total education grant shall not exceed 105.5 percent of the total education grant received in the previous fiscal year. VI. Provides a stabilization grant to certain municipalities in fiscal year 2012 equal to the decrease from the municipality’s fiscal year 2011 total education grant, and provides that a municipality shall continue to receive this stabilization grant in fiscal year 2013 and each fiscal year thereafter.

**Fact:** Approval date.

> Approved: July 13, 2011

### B7. 2011, chapter 258: towns keep excess statewide property tax

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved July 13, 2011; effective July 1, 2011
- URL: https://gc.nh.gov/legislation/2011/HB0337.html (accessed 2027-01-01)
- Pinpoint: Amended analysis VII; 258:7, 258:9
- File: leg_2011_HB0337.txt

**Fact:** The bill analysis states the change.

> VII. Repeals the statutory provisions requiring that excess education tax payments be remitted to the department of revenue administration thereby permitting municipalities to retain any excess education tax revenues.

**Fact:** The remittance section and related provisions were repealed.

> 258:9 Repeal. The following are hereby repealed: I. RSA 198:40-c, relative to fiscal capacity disparity aid. II. RSA 198:46, relative to excess education tax payments. III. RSA 198:47, relative to forms used for the reporting and remitting of excess education tax payments. IV. RSA 198:39, I(g), relative to excess education tax payments deposited into the education trust fund.

### B8. 2017, chapter 229 (Senate Bill 191): full-day kindergarten and keno

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved July 12, 2017; effective July 1, 2017
- URL: https://gc.nh.gov/legislation/2017/SB0191.html (accessed 2027-01-01)
- Pinpoint: 229 (title; kindergarten grant section)
- File: leg_2017_SB0191.txt

**Fact:** Title.

> AN ACT establishing keno and relative to funding for kindergarten.

**Fact:** From fiscal year 2020, aid for the other half of each full-day kindergartner, paid from keno and prorated if keno fell short.

> III.(a) For fiscal year 2020 and each fiscal year thereafter, in addition to any funds received pursuant to RSA 198:40-a, the department of education shall distribute a total kindergarten grant, pursuant to RSA 198:40-a, for the remaining 1/2 of each average daily membership not counted under RSA 198:40-a to each school district or chartered public school that operates an approved full-day kindergarten program. If the amount of revenue raised through keno is insufficient to fully fund the distribution of grants under this section, the revenue shall be prorated proportionally

**Fact:** Approval date.

> Approved: July 12, 2017

### B9. 2021, chapter 91 (House Bill 2): freedom accounts

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved June 25, 2021
- URL: https://gc.nh.gov/legislation/2021/HB0002.html (accessed 2027-01-01)
- Pinpoint: 91:431 (RSA 194-F:2, I; 194-F:10; 194-F:11)
- File: leg_2021_HB0002.txt

**Fact:** The account amount is the per-pupil adequacy amount plus differentiated aid.

> I. The commissioner of the department of education shall transfer to the scholarship organization the per pupil adequate education grant amount under RSA 198:40-a, plus any differentiated aid that would have been provided to a public school for that eligible student.

**Fact:** Paid from the education trust fund, with a general fund backstop.

> The amount necessary to fund any grants or transfers of funds authorized under this chapter is hereby appropriated to the department from the education trust fund created under RSA 198:39.

**Fact:** District phase-out grants end for new students from July 1, 2026.

> The phase-out grants will terminate for new EFA students receiving an EFA effective July 1, 2026.

**Fact:** Approval date.

> Approved: June 25, 2021

### B10. 2021, chapter 91: the fiscal year 2023 tax reduction and relief funding

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved June 25, 2021
- URL: https://gc.nh.gov/legislation/2021/HB0002.html (accessed 2027-01-01)
- Pinpoint: 91:53 (RSA 198:40-e), 91:55, 91:322, 91:323
- File: leg_2021_HB0002.txt

**Fact:** For fiscal year 2023 only, the tax raised $263,000,000.

> 91:322 Education Tax Revenue; Fiscal Year 2023. For the fiscal year ending June 30, 2023, and notwithstanding RSA 76:3, the commissioner of the department of revenue administration shall set the education tax rate at a level sufficient to generate revenue of $263,000,000 when imposed on all persons and property taxable pursuant to RSA 76:8, except property subject to tax under RSA 82 and RSA 83-F.

**Fact:** Municipalities that lost grant money from the cut were paid from the trust fund.

> 91:323 Supplemental Education Payment; Fiscal Year 2023. The commissioner of education, in consultation with the commissioner of the department of revenue administration, shall determine if any municipality’s total education grant pursuant to RSA 198:41, including all statewide education property tax raised and retained locally, is decreased due to the statewide education property tax reduction in section 322 of this act. Any amounts identified shall be paid to impacted municipalities pursuant to the distribution schedule under RSA 198:42.

**Fact:** Relief funding for fiscal years 2022 and 2023 was pro-rated to $17,500,000.

> IV. The department of education shall adjust aid to each district calculated under this section to the statewide total of $17,500,000.

**Fact:** $35,000,000 was set aside for the relief funding.

> 91:55 Transfer; Education Trust Fund. At the close of the fiscal year ending June 30, 2021, the state treasurer shall transfer the sum of $35,000,000 from the education trust fund surplus to a restricted account under the department of education for purposes of providing relief funding pursuant to RSA 198:40-e for fiscal years 2022 and 2023.

### B11. 2025, chapter 141 (House Bill 2): extraordinary need and fiscal capacity disparity aid

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved June 27, 2025
- URL: https://gc.nh.gov/lba/budget/operating_budgets/2026-2027/House_Finance/HB%202%20-%20Chaptered%20Final%20Version%20-%207-1-25.pdf (accessed 2027-01-01)
- Pinpoint: 141:223-227
- File: hb2-2025.txt

**Fact:** Extraordinary need grants were rewritten.

> 141:224 Education; Adequate Education; Education Trust Fund; Extraordinary Need Grants. RSA 198:40-f is repealed and reenacted

**Fact:** A new section creates fiscal capacity disparity aid.

> 141:225 New Section; Education; Adequate Education; Education Trust Fund; Fiscal Capacity Disparity Aid. Amend RSA 198 by inserting after section 40-f the following new section: 198:40-g Fiscal Capacity Disparity Aid.

**Fact:** Maximum of $1,250 per pupil.

> (d) “Maximum grant” means $1,250 per pupil.

**Fact:** These sections took effect July 1, 2026.

> 141:227 Effective Date. Sections 223-226 of this act shall take effect July 1, 2026.

**Fact:** Approval date.

> Approved: June 27, 2025

### B12. 2025, chapter 142 (House Bill 282): the $3,750 cap from July 1, 2027

- Type: public act
- Issuing body: New Hampshire General Court
- Date: approved June 27, 2025
- URL: https://gc.nh.gov/lba/budget/operating_budgets/2026-2027/House_Finance/HB%20282%20-%20Chaptered%20Final%20Version%20-%207-1-25.pdf (accessed 2027-01-01)
- Pinpoint: 142:2, 142:3
- File: hb282-2025.txt

**Fact:** Analysis: grant calculation changes beginning fiscal year 2028.

> I. Revises the calculation of adequacy grants based on average daily membership in residence (ADMR) beginning in fiscal year 2028.

**Fact:** The July 2027 version adds the cap for municipalities with 5,000 or more resident pupils.

> 142:3 Education; Adequate Education; Education Trust Fund; Determination of Education Grants; July 2027 Change.

**Fact:** Cap wording (the PDF text runs some words together).

> limit the total additional targeted aid to $3,750per pupil

**Fact:** Approval date.

> Approved: June 27, 2025

## B: Current codified text showing later changes

### B13. Amendment history of RSA 198:40-a, 198:40-f and 76:3

- Type: statute
- Issuing body: New Hampshire General Court
- Date: as saved January 1, 2027
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (accessed 2027-01-01)
- Pinpoint: RSA 198:40-f and 198:40-a source notes; RSA 76:3
- File: rsa198.txt, rsa76.txt

**Fact:** The current yield is still $363,000,000.

> 76:3 Education Tax. – Beginning July 1, 2005, and every fiscal year thereafter, the commissioner of the department of revenue administration shall set the education tax rate at a level sufficient to generate revenue of $363,000,000

**Fact:** Extraordinary need grants date from 2022, chapter 318, and were amended in 2023 and 2025.

> Source. 2022, 318:1, eff. July 1, 2022. 2023, 79:153, eff. July 1, 2023; 79:154, eff. July 1, 2025. 2025, 141:224, eff. July 1, 2026.

**Fact:** RSA 198:40-a amendment history (includes 2017, ch. 100; 2022, ch. 175; 2023, ch. 79; 2026, ch. 19).

> Source. 2005, 257:6, eff. July 1, 2005 at 12:02 a.m. 2008, 173:5, eff. July 1, 2009. 2011, 258:2, eff. July 1, 2011. 2012, 198:4-6, eff. July 1, 2012. 2016, 8:2, eff. Mar. 16, 2016. 2017, 100:2, eff. Aug. 7, 2017. 2022, 175:4, eff. July 1, 2022. 2023, 79:150, eff. July 1, 2023. 2026, 19:3, eff. May 26, 2026.

**Fact:** The 2023 base of $4,100, with differentiated amounts.

> I. For the biennium beginning July 1, 2023, the annual cost of providing the opportunity for an adequate education as defined in RSA 193-E:2-a shall be as specified in paragraph II. The department shall adjust the rates specified in this paragraph in accordance with RSA 198:40-d. II. (a) A cost of $4,100 per pupil in the ADMR, plus differentiated aid as follows: (b) An additional $2,300 for each pupil in the ADMR who is eligible for a free or reduced price meal anytime during the determination year; plus (c) An additional $800 for each pupil in the ADMR who is an English language learner anytime during the determination year; plus (d) An additional $2,100 for each pupil in the ADMR who is receiving special education services anytime during the determination year.

**Fact:** Annual 2 percent increase from July 1, 2026.

> Beginning July 1, 2026, and every year thereafter, the department of education shall adjust the following with an increase of 2 percent annually

### B14. RSA 198:41: the formula, cap and hold harmless schedule

- Type: statute
- Issuing body: New Hampshire General Court
- Date: as saved January 1, 2027
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (accessed 2027-01-01)
- Pinpoint: RSA 198:41, I(e), II, III
- File: rsa198.txt

**Fact:** The cap, effective July 1, 2027.

> (e) For municipalities with a total ADMR of 5,000 or more, subtract the amount necessary to limit the total additional targeted aid to $3,750 per pupil in the municipality's ADMR. For the purpose of this paragraph, additional targeted aid shall be the sum of a municipality's extraordinary needs grant and fiscal capacity disparity aid grant.

**Fact:** Hold harmless in fiscal years 2024 and 2025.

> II. For fiscal year 2024 and fiscal year 2025, the department of education shall distribute a hold harmless grant equal to any amount in which a municipality's adequacy grant is less than 104 percent of the fiscal year 2024 preliminary estimate for the adequacy grant as of November 15, 2022.

**Fact:** Phase-out from 2026 to 2034.

> III. Beginning in fiscal year 2026, the hold harmless grant calculated under paragraph II shall decrease as a percent of the amount awarded under the following schedule: (1) 80 percent of the calculated fiscal year 2025 hold harmless grant shall be awarded for fiscal year 2026 and fiscal year 2027. (2) 60 percent of the calculated fiscal year 2025 hold harmless grant shall be awarded for fiscal year 2028 and fiscal year 2029. (3) 40 percent of the calculated fiscal year 2025 hold harmless grant shall be awarded for fiscal year 2030 and fiscal year 2031. (4) 20 percent of the calculated fiscal year 2025 hold harmless grant shall be awarded for fiscal year 2032 and fiscal year 2033. (5) No hold harmless grant shall be awarded for fiscal year 2034 and each year thereafter.

### B15. 2026, chapter 19 (House Bill 1815), as codified in RSA 193-E:1 and 198:40-a, III (response to ConVal)

- Type: statute
- Issuing body: New Hampshire General Court
- Date: as saved January 1, 2027
- URL: https://gc.nh.gov/rsa/html/XV/193-E/193-E-1.htm (accessed 2027-01-01)
- Pinpoint: RSA 193-E:1, I-II (2026, 19:1); RSA 198:40-a, III (2026, 19:3), saved in rsa198.txt
- File: rsa193e.txt

**Fact:** The definition of policy now refers to state standards and school or district curriculum.

> I. It is the policy of the state of New Hampshire that public elementary and secondary education shall provide all students with the opportunity to acquire the knowledge and skills necessary to prepare them for successful participation in the social, economic, scientific, technological, and political systems of a free government, now and in the years to come; an education that is consistent with the state-established academic standards, and school district or school curriculum.

**Fact:** Shared responsibility between state and local government.

> II. Respecting New Hampshire's long tradition of community involvement, it is the purpose of this chapter to ensure that appropriate means are established to provide an adequate education through an integrated public education system of shared responsibility between state and local government, in recognition of the fact that local governmental entities, including school districts, are created by the state, receive their authority to act and operate from the state, and are therefore indivisible from the state for the purposes of providing an adequate education.

**Fact:** Funding choices are declared a matter for the legislative and executive branches.

> How the state and its local governmental entities choose to raise, allocate, and spend financial resources to implement this integrated public education system is a political policy matter reserved to legislative and executive judgment and control.

**Fact:** Effective date.

> 2026, 19:1, eff. May 26, 2026.

### B16. RSA 198:40-a, III as amended by 2026, chapter 19

- Type: statute
- Issuing body: New Hampshire General Court
- Date: as saved January 1, 2027
- URL: https://gc.nh.gov/rsa/html/XV/198/198-mrg.htm (accessed 2027-01-01)
- Pinpoint: RSA 198:40-a, III
- File: rsa198.txt

**Fact:** All differentiated aid counts toward the cost of an adequate education.

> III. The sum total calculated under paragraph II shall be computed toward the cost of an adequate education, defined in RSA 193-E:2-a, including all differentiated aid.

### B17. 2026, chapter 324 (House Bill 1300), school tax cap, as codified in RSA 32:5-i

- Type: statute
- Issuing body: New Hampshire General Court
- Date: as saved January 1, 2027
- URL: https://gc.nh.gov/rsa/html/III/32/32-5-i.htm (accessed 2027-01-01)
- Pinpoint: RSA 32:5-i, I, V, VI(a); saved within chapter 32
- File: rsa32.txt

**Fact:** The question goes on the 2026 and 2028 state general election ballots without a petition.

> I. During the November 2026 and November 2028 state general elections, every town and ward in a city shall conduct a vote on a local tax cap question for their school district and a fixed cap on the school administrative unit central office administrative budget. The question shall appear on the ballot by operation of law and shall not require a warrant article, citizen petition, or separate local legislative approval.

**Fact:** Ballot wording: levy growth limited to inflation and new construction, central office spending to 6 percent, three-fifths to adopt.

> "Shall the [name of municipality] limit property tax growth for [name(s) of school district(s)] under RSA 32:5-i? If adopted for a two-year period: (1) the local property tax levy may not grow beyond the prior year's amount, adjusted for inflation and new construction; (2) SAU central office spending may not exceed 6 percent of total school district appropriations; and (3) bonded capital costs are excluded from both limits. These caps apply only to administrative operations of the SAU central office and do not affect classroom instruction, school-based services, or other municipal expenditures. These limits may be overridden as provided in RSA 32:5-i. Adoption requires a three-fifths (3/5) majority vote."

**Fact:** Approval by three-fifths across the district binds the district.

> If a 3/5 majority of the voters voting in the municipalities and wards served by the school district approve the question, then the maximum allowable levy per the local tax cap for the district under paragraph VIII shall be binding.

**Fact:** Enacted as 2026, 324:1, and repealed effective January 1, 2032.

> [RSA 32:5-i repealed by 2026, 324:3, effective January 1, 2032.]

**Fact:** Effective date.

> Source. 2026, 324:1, eff. Sept. 1, 2026.

### B18. RSA 195:7 as amended by 2026, chapter 297 (cooperative district cost sharing)

- Type: statute
- Issuing body: New Hampshire General Court
- Date: as saved January 1, 2027
- URL: https://gc.nh.gov/rsa/html/XV/195/195-mrg.htm (accessed 2027-01-01)
- Pinpoint: RSA 195:7, I(c) and source note
- File: rsa195.txt

**Fact:** A cooperative may use another formula approved by the district and the state board.

> (c) Some other formula offered by the cooperative school board with the board's recommendation, adopted by the cooperative school district and approved by the state board of education.

**Fact:** 2026 amendment.

> 2026, 297:5, eff. July 1, 2026.

### B19. RSA 194-F: 2025, chapter 75 (Senate Bill 295), enrollment cap and contingency

- Type: statute
- Issuing body: New Hampshire General Court
- Date: as saved January 1, 2027
- URL: https://gc.nh.gov/rsa/html/XV/194-F/194-F-mrg.htm (accessed 2027-01-01)
- Pinpoint: RSA 194-F:1, XIII-XIV; 194-F:3, I and I-a; source notes
- File: rsa194f.txt

**Fact:** Any resident eligible for public school is an eligible student.

> VI. "Eligible student" means a resident of this state who is eligible to enroll in a public elementary or secondary school.

**Fact:** The cap does not stop priority students.

> XIV. "Enrollment cap" means the total number of students that may be enrolled in the EFA program in a given school year before further enrollment is closed to all but students meeting priority guidelines, for whom enrollment is always open.

**Fact:** 10,000 in 2025-2026, raised 25 percent when enrollment passes 90 percent of the cap.

> I-a. For the 2025-2026 school year, the enrollment cap shall be 10,000. For each subsequent year, if the total enrollment of the prior year is greater than 90 percent of the prior year's enrollment cap, then the enrollment cap shall be increased once by 25 percent when enrollment begins for the year.

**Fact:** The cap provisions are repealed if the contingency in 2025, 75:7 is met (the text of 75:7 was not opened).

> [Paragraph I-a repealed by 2025, 75:6, II, effective contingent pursuant to 2025, 75:7.]

## B: Study commission

### B20. Our Schools, Our Kids (Commission to Study School Funding, final report)

- Type: agency document
- Issuing body: Commission to Study School Funding (RSA 193-E:2-e, since repealed); hosted by the University of New Hampshire Carsey School
- Date: December 1, 2020
- URL: https://carsey.unh.edu/sites/default/files/media/2020/12/final_report_forcommission_v5_12012020.pdf (accessed 2027-01-01)
- Pinpoint: PDF pages 10-12, 23
- File: b-commission.txt

The commission was created by statute and reported to the General Court. No source opened says which recommendations were enacted.

**Fact:** The report went to the General Court.

> Submitted to the New Hampshire General Court December 1, 2020

**Fact:** It defined cost as what each district needs to reach average statewide outcomes.

> 1. The Commission defines the cost of an adequate education as the predicted cost for each school district to provide every student with the opportunity to achieve the average statewide outcomes.

**Fact:** It found aid poorly targeted.

> 3. With respect to fiscal policy, the Commission found that New Hampshire’s current system of funding fails to direct aid to more needy communities in a meaningful manner, and inequities manifest themselves in more needy districts through lower student outcomes and higher property tax burdens.

**Fact:** It recommended ending the retention of excess statewide property tax.

> 5. To the extent that the state budget relies on a State Property Tax to fund some or all of its state budget obligations under a reformed distribution formula, the state should eliminate the “excess-SWEPT”4 grant and such excess funds should be applied through the

**Fact:** Its research partner, the American Institutes for Research, found the system inequitable.

> The state’s current system is inequitable from both student and taxpayer perspectives.

## B: Secondary context

### B21. Why State Adequate Education Aid Varies by Community

- Type: secondary
- Issuing body: New Hampshire Fiscal Policy Institute
- Date: August 5, 2026
- URL: https://nhfpi.org/resource/why-adequate-education-aid-varies-by-community/ (accessed 2027-01-01)
- Pinpoint: Body and notes
- File: b-nhfpi-varies.txt

**Fact:** The statewide tax counts as state aid although raised and kept locally.

> SWEPT changes how State aid is counted across municipalities because the revenue it generates is counted as State education aid even though it is raised and retained locally.

**Fact:** Fiscal year 2027 rates.

> For State Fiscal Year (SFY) 2027, which encompasses July 1, 2026 through June 30, 2027, the base aid is set at $4,351 per pupil.[4] On top of this base amount, the State provides additional “differentiated” per pupil amounts for students whose education may entail higher costs. A municipality is allocated $2,441 per pupil for the number of students eligible for free and reduced-price meals (FRPM). For students with an individualized education program for special education services (SPED), a municipality is allocated $2,229 per pupil, and for English language learners (ELL), it is allocated an additional $849 per pupil.

**Fact:** $364 million from the tax, about 34 percent of adequacy aid.

> For SFY 2027, SWEPT is estimated to generate $364 million, slightly above the $363 million target set in law.[12] This SWEPT revenue equals about 34% of total Adequate Education Aid.

**Fact:** All but 40 municipalities need more than the tax raises.

> If SWEPT does not cover the full Calculated Student Adequacy Aid, as is the case for all but 40 municipalities, the community may receive additional non-SWEPT aid from other State revenue sources.

**Fact:** Why high-wealth places show high aid per pupil.

> In these municipalities, high State aid per pupil is driven by SWEPT, rather than by additional non-SWEPT Adequacy Grants.

**Fact:** Total aid of about $1.062 billion, including $28.2 million of retained excess.

> but total Adequate Education Aid will be about $1.062 billion. About $216.2 million of that $244.4 million difference is due to additional aid provided on the basis of community characteristics, including taxable local property wealth relative to student populations.[14] The $28.2 million of the $244.4 million difference comes from excess SWEPT which the local governments retain.

**Fact:** No increase to comply with the 2025 decision, as of the brief.

> Most recently, a State Supreme Court decision in July 2025 required additional funding beyond the current structure described in this analysis; however, the Legislature has not increased State funding to comply with the 2025 decision.

### B22. New Hampshire's Education Funding Transition Means Reduced Aid for 109 Communities

- Type: secondary
- Issuing body: New Hampshire Fiscal Policy Institute
- Date: April 10, 2026
- URL: https://nhfpi.org/resource/new-hampshires-education-funding-transition-means-reduced-aid-for-109-communities/ (accessed 2027-01-01)
- Pinpoint: Body
- File: b-nhfpi-109.txt

**Fact:** For 56 communities the tax covers the whole cost.

> For 56 communities with high taxable property wealth relative to the number of resident students, the SWEPT amount covers the entire State’s obligation for the Total Cost of an Adequate Education.

**Fact:** 145 municipalities got less in fiscal year 2026.

> 145 municipalities will receive fewer funds from the State’s education funding formula in SFY 2026 than in 2025.

**Fact:** The $363 million target dates from 2005 and is not adjusted for inflation.

> SWEPT is a state-level tax that is raised and retained entirely locally, yet is counted toward State support. The State requires local governments to raise a certain amount in SWEPT based on the State’s $363 million total target, set in 2005 and unadjusted for inflation, and apply a statewide property tax rate on taxable property in each community required to reach that target.

### B23. Gov. Ayotte signs bill limiting state's public education obligations

- Type: secondary
- Issuing body: New Hampshire Public Radio
- Date: March 26, 2026
- URL: https://www.nhpr.org/nh-news/2026-03-26/school-funding-public-education-supreme-court-lawsuit-students-taxes (accessed 2027-01-01)
- Pinpoint: Body
- File: b-nhpr-1815.txt

The page is dated Thursday, March 26 and says "Friday"; the date of signature was not confirmed from an official record.

**Fact:** The Governor signed the bill.

> Gov. Kelly Ayotte signed a bill into law Friday that limits the state’s obligation to pay for public education.

**Fact:** Supporters and the litigation it answers.

> Republicans hope the law will resolve a 30-year legal fight over school funding. The state is constitutionally required to provide students an “adequate” education. In July, the New Hampshire Supreme Court ruled that the state is underfunding public education but left the solution to the Legislature.

### B24. Court upholds school tax cap question that will be on NH ballots

- Type: secondary
- Issuing body: New Hampshire Public Radio
- Date: September 28, 2026
- URL: https://www.nhpr.org/education/2026-09-28/school-tax-cap-lawsuit-supreme-court-education-ballot (accessed 2027-01-01)
- Pinpoint: Body
- File: b-nhpr-court.txt

**Fact:** The Supreme Court declined to invalidate the ballot question.

> The New Hampshire Supreme Court on Monday denied a request to invalidate a school tax cap question that will go before New Hampshire voters in November. The court did not give a reason.

### B25. Tax cap results, November and December 2026

- Type: secondary
- Issuing body: New Hampshire Public Radio
- Date: November 4 and December 22, 2026
- URL: https://www.nhpr.org/education/2026-11-04/school-tax-cap-budget-inflation-students-override and https://www.nhpr.org/education/2026-12-22/tax-cap-school-budget-cuts-students-sports-teachers (accessed 2027-01-01)
- Pinpoint: Both stories
- File: b-nhpr-cap.txt, b-nhpr-cap2.txt

**Fact:** At least 113 communities, applying where 60 percent voted yes.

> Voters in at least 113 New Hampshire communities passed a tax cap Tuesday that will limit annual increases to their local school taxes. The ballot measure appeared on the ballot in every city and town but applies to only the communities that passed it by 60%.

**Fact:** 91 school districts adopted a cap.

> Hillsboro-Deering is among 91 New Hampshire school districts that adopted a new cap in November

**Fact:** Voters can override with 60 percent.

> Voters can override the tax cap if at least 60% agree to pass a higher budget.

### B26. Education Freedom Account program reaches 12,500-student enrollment cap

- Type: secondary
- Issuing body: Children's Scholarship Fund New Hampshire (program administrator)
- Date: August 13, 2026
- URL: https://nh.scholarshipfund.org/new-hampshire-education-freedom-account-program-reaches-12500-student-enrollment-cap/ (accessed 2027-01-01)
- Pinpoint: Body
- File: b-csf-cap.txt

**Fact:** Cap of 12,500 reached for 2026-2027; 13,443 eligible, 943 waiting.

> New Hampshire’s Education Freedom Account (EFA) program has reached its current enrollment cap of 12,500 students for the 2026-2027 school year, marking another significant milestone for a program that has grown steadily since its launch in 2021. Data as of this release show 13,443 eligible students, with 943 students now on the waitlist

**Fact:** Priority students are exempt.

> Under state law, students in statutory priority groups are exempt from the enrollment cap and may still enroll, while other eligible applicants may be placed on the waitlist. Priority groups include current EFA recipients, their siblings, students with disabilities, and students from families with incomes at or below 350 percent of the federal poverty level.

### B27. New Dashboard Provides Education Freedom Account Data

- Type: secondary
- Issuing body: InDepthNH.org (Garry Rayno)
- Date: August 25, 2026
- URL: https://indepthnh.org/2026/08/25/new-dashboard-provides-education-freedom-account-data/ (accessed 2027-01-01)
- Pinpoint: Body
- File: b-indepth-efa.txt

**Fact:** 13,570 eligible as of August 24.

> As of Aug. 24 at 3 p.m., 13,570 students are eligible for a state tax supported grant, an increase of 2,862 over the recently completed school year.

**Fact:** Waitlist of 1,070.

> According to the dashboard, there are 1,070 students on the waitlist.

**Fact:** Average grant last year.

> Last school year the program distributed an average grant per student of $4,963

### B28. Democrats Look To Aid Public Schools Amid Property Tax Rebellion

- Type: secondary
- Issuing body: InDepthNH.org
- Date: November 7, 2026
- URL: https://indepthnh.org/2026/11/07/dems-look-to-aid-public-schools-amid-property-tax-rebellion/ (accessed 2027-01-01)
- Pinpoint: Body
- File: b-indepth-cap.txt

**Fact:** The Secretary of State had not posted Question 2 results.

> The Secretary of State’s Office had not posted official election results on Question 2 by Saturday morning.

## B: 2027 session requests

### B29. Legislative Service Requests for the 2027 session

- Type: bill
- Issuing body: New Hampshire General Court
- Date: list as shown January 1, 2027
- URL: https://gc.nh.gov/lsr_search/LSR_Results.aspx (accessed 2027-01-01)
- Pinpoint: 1,308 requests listed; selected school finance titles
- File: b-lsr2027.txt

Titles only. A request is not an introduced bill, and no bill text was opened. The selection is by keyword.

**Fact:** Size of the list on the day saved.

> LSR's Found: 1308

**Fact:** LSR 2027-0102 (HB137).

> | 2027-0102 HB137 text | HB | Title: | repealing the education trust fund targeted aid cap.

**Fact:** LSR 2027-0215.

> | 2027-0215 | HB | Title: | relative to statewide education property taxes and relative to the cost of an adequate education.

**Fact:** LSR 2027-0346.

> | 2027-0346 | HB | Title: | relative to statewide education property taxes and other tax revenues.

**Fact:** LSR 2027-0392.

> | 2027-0392 | HB | Title: | relative to increasing the cost of an adequate education and the allocation of charitable gaming revenues.

**Fact:** LSR 2027-0396.

> | 2027-0396 | HB | Title: | relative to the cost of an opportunity for an adequate education for students receiving special education services.

**Fact:** LSR 2027-0467.

> | 2027-0467 | HB | Title: | requiring the state to fund an adequate education for every student in the public schools of New Hampshire.

**Fact:** LSR 2027-0557 (SB147).

> | 2027-0557 SB147 text | SB | Title: | increasing grant funding for students of chartered public schools.

**Fact:** LSR 2027-0649.

> | 2027-0649 | HB | Title: | relative to education freedom accounts.

**Fact:** LSR 2027-0669.

> | 2027-0669 | HB | Title: | relative to the legalization and regulated sale of cannabis, education funding, and reductions to the statewide education property tax.

**Fact:** LSR 2027-0694.

> | 2027-0694 | HB | Title: | relative to the special education aid formula and the administration and monitoring of state special education aid and relative to Medicaid to schools.

**Fact:** LSR 2027-0712.

> | 2027-0712 | HB | Title: | relative to the meaning of "municipality" as applied to the statewide education property tax.

**Fact:** LSR 2027-0758.

> | 2027-0758 | HB | Title: | requiring catastrophic special education state aid funding to be drawn from the education trust fund.

**Fact:** LSR 2027-0872.

> | 2027-0872 | HB | Title: | relative to school building aid for eligible projects.

**Fact:** LSR 2027-0873.

> | 2027-0873 | HB | Title: | relative to the establishment of county education grants; replacing statewide education property taxes with county-level education property tax rates; enabling counties to increase taxes on meals and rooms; enabling counties to charge parking fees at county-owned facilities and impose a surcharge on commercial parking facilities; enabling counties to increase the communications services tax; requiring the department of revenue administration and the department of education to annually report on county-level education property tax rates, changes in local school tax rates, and distributions of various revenues; establishing various annual audit duties for county treasurers; and relative to education funding.

**Fact:** LSR 2027-0928.

> | 2027-0928 | HB | Title: | relative to school building aid.

**Fact:** LSR 2027-0989.

> | 2027-0989 | HB | Title: | defining the cost of an adequate education.

**Fact:** LSR 2027-1052.

> | 2027-1052 | HB | Title: | relative to base adequacy grants; relative to statewide education property taxes; and relative to education freedom accounts.

**Fact:** LSR 2027-1059 (SB232).

> | 2027-1059 SB232 text | SB | Title: | repealing modifications to the procedures for withdrawal from a cooperative school district and discontinuance of elementary and high schools and repealing the requirement of the review of school district operating documents by school boards.

**Fact:** LSR 2027-1150.

> | 2027-1150 | HB | Title: | relative to the division of equity, indebtedness, and property upon either a school district's withdrawal from or the dissolution of a cooperative school district.

**Fact:** LSR 2027-1161.

> | 2027-1161 | HB | Title: | establishing a homestead exemption against the statewide education property tax.

**Fact:** LSR 2027-1209.

> | 2027-1209 | HB | Title: | relative to the state education property tax and the low- and moderate-income homeowners property tax relief program.

**Fact:** LSR 2027-1216.

> | 2027-1216 | HB | Title: | relative to the calculation of fiscal capacity disparity aid grants for schools.

**Fact:** LSR 2027-1270.

> | 2027-1270 | HB | Title: | relative to the funding of public schools and the definition of an "adequate education."

**Fact:** LSR 2027-1301.

> | 2027-1301 | HB | Title: | repealing to the statewide education property tax and establishing a committee to study alternative funding methods for public education and how to reduce reliance on local real estate property taxes.

**Fact:** LSR 2027-1305.

> | 2027-1305 | HB | Title: | establishing a moratorium on the approval or expansion of chartered public schools.

**Fact:** LSR 2027-1374 (SB209).

> | 2027-1374 SB209 text | SB | Title: | creating a statewide education funding database and annual appropriations therefor.

**Fact:** LSR 2027-1413 (SB287).

> | 2027-1413 SB287 text | SB | Title: | repealing the school district local tax cap and administrative fixed cap on central office administrative budgets question for the state general election of 2028.

**Fact:** LSR 2027-1545.

> | 2027-1545 | HB | Title: | relative to property taxes and education funding.

**Fact:** LSR 2027-0005 (HB205).

> | 2027-0005 HB205 text | HB | Title: | requiring all revenue raised under the statewide education property tax to be deposited in the education trust fund and setting an equalized statewide tax rate.

**Fact:** LSR 2027-0344 (HB146).

> | 2027-0344 HB146 text | HB | Title: | repealing the school district local tax cap and administrative fixed cap questions for the state general election in 2028.

**Fact:** LSR 2027-0411.

> | 2027-0411 | HB | Title: | relative to the school district local tax cap question for the state general election of 2028 and administrative expenses in school districts.

**Fact:** LSR 2027-0554.

> | 2027-0554 | HB | Title: | changing eligibility requirements for education freedom accounts.

## B: Not found

- gc.nh.gov refused further requests (403 on `/statstudcomm/committees/1506/`). To open by hand:
  - 2025, chapter 75 (Senate Bill 295) enrolled text, above all 75:7, the contingency that ends the cap. The bill text page returned "No bill text is on file".
  - 2026, chapters 19 (House Bill 1815), 324 (House Bill 1300) and 297. The bill text address for House Bill 1815 returned "No bill text is on file" (`source-text/hb1815.txt` and `hb1300.txt` hold only that message; do not quote them). Bill pages: https://gc.nh.gov/bill_status/billinfo.aspx?id=1534 and ?id=2080.
  - 2023, chapter 79 (House Bill 2) enrolled text. `/legislation/2023/HB0002.html` returned 404. Codified text is used instead (B13).
  - 2022, chapters 175 and 318. A search result suggests chapter 318 is Senate Bill 420; not verified.
  - 2017, chapter 100 (amended RSA 198:40-a).
  - 2003, chapter 241 (amended RSA 76:3). The rate changes between 1999 and 2005 are not verified.
  - Legislative Budget Assistant education funding briefs (https://gc.nh.gov/lba/), and any legislative study committee report.
- Official results of the November 2026 tax cap votes: Secretary of State refuses automated requests.
- Department of Education, Department of Revenue Administration, Judicial Branch, nh.gov, Justia, CourtListener, static.case.law, New Hampshire Bulletin: not requested.
- The term "donor towns" appears in no primary act opened here.
- A comparison of New Hampshire with New Jersey or Wyoming: none found. The 2020 commission report mentions both only in charts, tables and an appendix item listing.

## Part C. Courts

Gathered 2027-01-01. Saved texts are in `source-text/` (names begin `c-`).

## C: Findings to read first

- Claremont I and II are on gc.nh.gov. Londonderry I was opened only as a reprint inside a private compilation (C3).
- ConVal II (C6) and Rand (C7, C8, C9) were opened as copies on an advocacy site.
- Not opened in full: Opinion of the Justices 1998 and 2000, Claremont 1998, 1999 and 2002, Sirrell, Londonderry II. What is quoted about them comes from C4 (State counsel summary) or from later opinions (C3, C6, C7).
- Pending: the State's appeal in Rand, No. 2026-0150, asks the court to overrule Claremont I and II (C10, C11). The plaintiffs filed a response (C12, secondary). No decision or argument date was found.
- Several justices in ConVal II were retired justices sitting by assignment; the base-aid holding and the reversal of the payment order had different 3-2 majorities.

## C: Sources

### C1. Claremont School District v. Governor, 138 N.H. 183 (1993) (Claremont I)

- Type: court opinion
- Issuing body: Supreme Court of New Hampshire
- Date: December 30, 1993
- URL: https://gc.nh.gov/statstudcomm/committees/1506/documents/Claremont%20I.pdf
- Accessed: 2027-01-01
- Pinpoint: 138 N.H. at 184-193
- File: c-claremont1.txt
- Note: Reporter-paginated copy posted on a General Court study committee page; not the official New Hampshire Reports.

**Fact:** Parties, court, docket, date

> CLAREMONT SCHOOL DISTRICT and another, v. GOVERNOR and another. No. 92-711. Supreme Court of New Hampshire. December 30, 1993

**Fact:** Author

> BROCK, Chief Justice.

**Fact:** Procedural posture, question and holding

> The plaintiffs appeal the court's conclusion that the New Hampshire Constitution imposes no duty on the State to support the public schools. We hold that part II, article 83 imposes a duty on the State to provide a constitutionally adequate education to every educable child in the public schools in New Hampshire and to guarantee adequate funding. Accordingly, we reverse and remand for further proceedings consistent with this opinion.

**Fact:** Plaintiffs and claims

> The plaintiffs are five "property poor" school districts and five school children and five taxpayers, one from each of the school districts.

**Fact:** Massachusetts comparison

> Numerous state courts have in recent years decided cases challenging, on constitutional grounds, systems of financing public education. Most of those cases are of limited value to this court because the constitutional provisions at issue contain language dissimilar to ours and were adopted under circumstances different from those existing in New Hampshire in the 1780s. Massachusetts, however, presents an exception. Given that New Hampshire shares its early history with Massachusetts, that we modeled much of our constitution on one adopted by Massachusetts four years earlier, and that the Massachusetts Constitution contains a nearly identical provision regarding education, we give weight to the interpretation given that provision by the Supreme Judicial Court in McDuffy v. Secretary of the Executive Office of Education, 415 Mass. 545, 615 N.E.2d 516 (1993).

**Fact:** "Cherish" is a command

> We do not construe the terms "shall be the duty ... to cherish" in our constitution as merely a statement of aspiration. The language commands, in no uncertain terms, that the State provide an education to all its citizens and that it support all public schools.

**Fact:** Who defines the education

> We do not define the parameters of the education mandated by the constitution as that task is, in the first instance, for the legislature and the Governor.

**Fact:** Scope of the duty

> Given the complexities of our society today, the State's constitutional duty extends beyond mere reading, writing and arithmetic. It also includes broad educational opportunities needed in today's society to prepare citizens for their role as participants and as potential competitors in today's marketplace of ideas.

**Fact:** Political branches to define specifics

> We are confident that the legislature and the Governor will fulfill their responsibility with respect to defining the specifics of, and the appropriate means to provide through public education, the knowledge and learning essential to the preservation of a free government.

**Fact:** Not decided: tax claim (count six) sent back

> With respect to count six, because petitioners have not had an opportunity to develop a record in support of their claim, we remand that count to the trial court for its further consideration.

**Fact:** Order and vote

> Reversed and remanded. THAYER, J. did not sit; GRIMES, C.J., retired, sat by special assignment under RSA 490:3; all concurred.

### C2. Claremont School District v. Governor, 142 N.H. 462 (1997) (Claremont II)

- Type: court opinion
- Issuing body: Supreme Court of New Hampshire
- Date: December 17, 1997
- URL: https://gc.nh.gov/statstudcomm/committees/1506/documents/Claremont%20II.pdf
- Accessed: 2027-01-01
- Pinpoint: slip opinion pages 1-8 of 11; 142 N.H. at 466-476 as cited by later courts
- File: c-claremont2.txt
- Note: Printout of the court's slip opinion (subject to formal revision) posted on a General Court study committee page. It carries no N.H. Reports page numbers.

**Fact:** Court, parties, date

> THE SUPREME COURT OF NEW HAMPSHIRE ___________________________ Merrimack No. 97-001 CLAREMONT SCHOOL DISTRICT & a. v. GOVERNOR & a. December 17, 1997

**Fact:** Author and holding

> BROCK, C.J. In this appeal we hold that the present system of financing elementary and secondary public education in New Hampshire is unconstitutional. To hold otherwise would be to effectively conclude that it is reasonable, in discharging a State obligation, to tax property owners in one town or city as much as four times the amount taxed to others similarly situated in other towns or cities.

**Fact:** How schools were then funded: local property tax

> Locally raised real property taxes are the principal source of revenue for public schools, providing on average from seventy-four to eighty-nine percent of total school revenue.

**Fact:** State appropriations were about eight percent

> Direct legislative appropriations account for an average of eight percent of the total dollars spent on public elementary and secondary education, ranking New Hampshire last in the United States in percentage of direct support to public education.

**Fact:** Question of first impression

> The question of whether property taxes for schools are local or State taxes is an issue of first impression.

**Fact:** Part II, article 5 standard

> This article requires that "all taxes be proportionate and reasonable - that is, equal in valuation and uniform in rate."

**Fact:** The school tax is a State tax

> That the State, through a complex statutory framework, has shifted most of the responsibility for supporting public schools to local school districts does not diminish the State purpose of the school tax. Although the taxes levied by local school districts are local in the sense that they are levied upon property within the district, the taxes are in fact State taxes that have been authorized by the legislature to fulfill the requirements of the New Hampshire Constitution.

**Fact:** Taxing district is the State

> For purposes of analysis under part II, article 5, therefore, the taxing district is the State.

**Fact:** Rate differences

> Evidence introduced at trial established that the equalized tax rate for the 1994-1995 school year in Pittsfield was $25.26 per thousand while the rate in Moultonborough was $5.56 per thousand. The tax rate in Pittsfield, therefore, was more than four times, or over 400 percent, higher than in Moultonborough.

**Fact:** Unreasonable and unfair burden

> There is nothing fair or just about taxing a home or other real estate in one town at four times the rate that similar property is taxed in another town to fulfill the same purpose of meeting the State's educational duty.

**Fact:** Holding on uniform rate

> We hold, therefore, that the varying property tax rates across the State violate part II, article 5 of the State Constitution in that such taxes, which support the public purpose of education, are unreasonable and disproportionate. To the extent that the property tax is used in the future to fund the provision of an adequate education, the tax must be administered in a manner that is equal in valuation and uniform in rate throughout the State.

**Fact:** Fundamental right

> We hold that in this State a constitutionally adequate public education is a fundamental right.

**Fact:** Nature of the right; not identical resources

> We emphasize that the fundamental right at issue is the right to a State funded constitutionally adequate public education. It is not the right to horizontal resource replication from school to school and district to district.

**Fact:** Strict scrutiny below adequacy

> But when an individual school or school district offers something less than educational adequacy, the governmental action or lack of action that is the root cause of the disparity will be examined by a standard of strict judicial scrutiny.

**Fact:** Kentucky criteria as benchmarks

> We look to the seven criteria articulated by the Supreme Court of Kentucky as establishing general, aspirational guidelines for defining educational adequacy.

**Fact:** Legislature to develop specific criteria

> We view these guidelines as benchmarks of a constitutionally adequate public education.

**Fact:** Local districts may add; State cannot excuse less than adequacy

> Our decision does not prevent the legislature from authorizing local school districts to dedicate additional resources to their schools or to develop educational programs beyond those required for a constitutionally adequate public education. We recognize that local control plays a valuable role in public education; however, the State cannot use local control as a justification for allowing the existence of educational services below the level of constitutional adequacy.

**Fact:** Responsibility lies with the State

> The responsibility for ensuring the provision of an adequate public education and an adequate level of resources for all students in New Hampshire lies with the State.

**Fact:** Delegation allowed, but not with unequal tax burdens

> While the State may delegate its obligation to provide a constitutionally adequate public education to local school districts, it may not do so in a form underscored by unreasonable and inequitable tax burdens.

**Fact:** Choice of financing model left to the legislature

> It is for the legislature to select one that passes constitutional muster.

**Fact:** Experience of other states

> The legislature has numerous sources of expertise upon which it can draw in addressing educational financing and adequacy, including the experience of other States that have faced and resolved similar issues.

**Fact:** Remedy: stay; old system through the 1998 tax year

> Accordingly, we do not remand for consideration of remedies at this time, but instead stay all further proceedings until the end of the upcoming legislative session and further order of this court to permit the legislature to address the issues involved in this case. We are mindful of the fact that our decision holding the present system of financing public education unconstitutional raises issues concerning the interim viability of the existing tax system. Because the legislature must be given a reasonable time to effect an orderly transition to a new system, the present funding mechanism may remain in effect through the 1998 tax year.

**Fact:** Vote

> Reversed; proceedings stayed pending further order of the court. THAYER, J., did not sit; BATCHELDER, J., retired, sat by special assignment under RSA 490:3; HORTON, J., dissented; the others concurred.

**Fact:** Dissent (Horton, J.)

> Under my determination of duty and delegation, I am driven to a holding that the constitutional education nut is properly delegated and the purpose, for taxation purposes, is demonstrably local.

### C3. Londonderry School District SAU #12 v. State, 154 N.H. 153 (2006) (Londonderry I)

- Type: court opinion (copy in a private compilation)
- Issuing body: Supreme Court of New Hampshire; copy reprinted in Gregory M. Sorg, ed., "A Claremont Reader" (2007)
- Date: September 2006 (month from C13; the reprint prints no date)
- URL: https://nhhra.org/hra/wp-content/uploads/2019/03/Claremont_Reader.pdf
- Accessed: 2027-01-01
- Pinpoint: compilation PDF pages 175-190; 154 N.H. at 155-163 as cited by later courts
- File: c-reader.txt
- Note: The reprint is headed "153 N.H. ___; 907 A.2d 988"; later opinions and the Attorney General synopsis cite 154 N.H. 153. The compiler is a legislator who argues against the Claremont decisions; quote only the opinion text, never his essays, and check against the reporter before publication if possible.

**Fact:** Parties and court

> SUPREME COURT OF NEW HAMPSHIRE LONDONDERRY SCHOOL DISTRICT SAU # 12 & a. v. STATE OF NEW HAMPSHIRE 153 N.H. ___; 907 A.2d 988 (2006)

**Fact:** Author and question

> HICKS, J. Once again, we are called upon to address the basic educational needs of the children of New Hampshire and the State's obligation to ensure and to fund each educable child's opportunity to obtain a constitutionally adequate education as required by Part II, Article 83 of the New Hampshire Constitution.

**Fact:** What was appealed

> The State appeals a decision of the Superior Court (Groff, J.) finding that the State has failed to fulfill its duty to define a constitutionally adequate education, failed to determine the cost of an adequate education, and failed to satisfy the requirement of accountability,

**Fact:** What was decided

> We affirm the trial court's finding that the State has failed to define a constitutionally adequate education and stay consideration of its remaining findings.

**Fact:** Four mandates; only the first addressed

> acknowledged the State's assertion that Claremont School District v. Governor, 142 N.H. 462, 703 A.2d 1353 (1997) (Claremont II) issued "four mandates: define an adequate education, determine the cost, fund it with constitutional taxes, and ensure its delivery through accountability," and that these four mandates comprise the State's duty to provide an adequate education. We focus here upon the first mandate: defining a constitutionally adequate education.

**Fact:** State's system could not be separated into adequacy and more

> If the statutory scheme that is in place provides for more than constitutional adequacy, then the State has yet to isolate what parts of the scheme comprise constitutional adequacy. More specifically, under the statutory scheme there is no way a citizen or a school district in this State can determine the distinct substantive content of a constitutionally adequate education. Consequently, its cost cannot be isolated. Such a system is also impervious to meaningful judicial review.

**Fact:** What the definition had to do; State pays; no shifting

> Any definition of constitutional adequacy crafted by the political branches must be sufficiently clear to permit common understanding and allow for an objective determination of costs. Whatever the State identifies as comprising constitutional adequacy it must pay for. None of that financial obligation can be shifted to local school districts, regardless of their relative wealth or need.

**Fact:** HB 616 alone need not contain the definition

> Although the State must define constitutional adequacy in accord with this opinion, House Bill 616 standing alone need not necessarily contain such a definition for the bill itself to pass constitutional muster. Viewed together, however, the current education funding and "definitional" statutory framework falls well short of the constitutional requirements established in this court's Claremont decisions.

**Fact:** Not decided: cost, accountability, tax rate stayed

> Because the definition of a constitutionally adequate education is essential to all other issues, including the cost of a constitutionally adequate education and the method by which to raise the necessary funds, we stay that portion of the case containing the trial court's findings that the legislature has failed to determine the cost, failed to satisfy the requirement of accountability and established a non-uniform tax rate.

**Fact:** Deadline: end of fiscal year 2007

> As to the core definitional issues, we will retain jurisdiction with the expectation that the political branches will define with specificity the components of a constitutionally adequate education before the end of fiscal year 2007. Should they fail to do so, we will then be required to take further action to enforce the mandates of Part II, Article 83 of the New Hampshire Constitution.

**Fact:** Legislature urged to act

> We urge the legislature to act.

**Fact:** Vote

> BRODERICK, C.J., and DALIANIS, J., concurred; DUGGAN, J., concurred specially in part and dissented in part; GALWAY, J., concurred specially in part and dissented in part.

**Fact:** Duggan: would remand for a trial on funding

> Accordingly, I would remand this case to the superior court now for a trial on that and the other related issues in this case.

**Fact:** Galway: would declare HB 616 unconstitutional now

> Rather than retain jurisdiction and later remand to the superior court, I believe that the court should today declare House Bill 616 unconstitutional on its face.

**Fact:** Comparison: states the State relied on

> The State argues that this definition of adequacy "accords with the definitions upheld by the judiciaries of other states around the nation," citing West Virginia, Kentucky, Montana and Washington. An examination of the cases and statutes in those states, however, reveals otherwise.

**Fact:** Comparison: how other states identify content

> Therefore, although each state noted above provides, as part of a comprehensive statutory scheme, a general definition of an adequate education, each state also establishes a mechanism through which educational content is identified in fulfillment of constitutional duties.

**Fact:** Legislative history: HB 616 replaced the cost calculation (Duggan)

> House Bill 616 repeals the statutory provision calculating the cost of an adequate education, replacing it with provisions that distribute State educational aid based upon property value

### C4. Synopsis of New Hampshire School Funding Cases

- Type: agency document
- Issuing body: Associate Attorney General Anne Edwards, presented to a General Court study committee
- Date: September 18, 2017
- URL: https://gc.nh.gov/statstudcomm/committees/1365/documents/Synopsis%20of%20NH%20School%20Funding%20Cases.pdf
- Accessed: 2027-01-01
- Pinpoint: pages 1-5
- File: c-synopsis.txt
- Note: Scanned PDF; the saved text is Apple Vision OCR, and quoted passages avoid garbled spots. A summary by State counsel, not the opinions. Only source opened here for a description of Londonderry II (2008).

**Fact:** Opinion of the Justices 142 N.H. 892 (1998): "ABC Plan" unconstitutional

> In Opinion of the Justices (School Financing), 142 NH 892 (1998), the Court found the legislation that was generally known as the "ABC Plan" unconstitutional because of its special abatement provision.

**Fact:** ABC Plan design

> The ABC Plan established the cost per pupil of an adequate education based on the historical costs of education paid by school districts in New Hampshire. It partially funded this cost through a statewide property tax that allowed for special abatements back to communities that would be required to pay money into the State because they could raise more money under the tax than they needed to fund an adequate education for their students.

**Fact:** 1999 phase-in decision (144 N.H. 210)

> In Claremont School District v. Governor, 144 NH 210 (1999) ("Claremont - Phase-In"), the Supreme Court determined that the phase-in of the statewide property tax, in the communities which became known as the "donor" communities, which was included in education funding legislation during the 1999 Session was unconstitutional.

**Fact:** Phase-in effect: fifty towns, $6.60 rate

> "The practical effect of this phase-in is that in fifty 'property rich' towns across the State, the full rate of $ 6.60 per thousand is imposed gradually over five years, while taxpayers in the remaining towns pay the full rate immediately.

**Fact:** Opinion of the Justices 145 N.H. 474 (2000)

> In Opinion of the Justices (Reformed Public School Financing System), 145 NH 474, 476 (2000), the Court found some school funding legislation that partially funded an adequate education through local property taxes unconstitutional.

**Fact:** 145 N.H. at 477-78 as quoted: State's obligation; adequacy not equality

> The constitution mandates statewide adequacy- not statewide equality. It is, however, the State's obligation to underwrite the cost of an adequate education for each educable child."

**Fact:** 147 N.H. 499 (2002): accountability

> In Claremont School District v. Governor, 147 NH 499, 500 (2002) ("Claremont - Accountability System"), the Court held that "accountability is an essential component of the State's duty and that the existing statutory scheme has deficiencies that are inconsistent with the State's duty to provide a constitutionally adequate education."

**Fact:** 147 N.H. at 519 as quoted: State needs to do more work

> "We conclude that the State 'needs to do more work' to fulfill its duty to provide a constitutionally adequate education and incorporate meaningful accountability in the education system.

**Fact:** Londonderry: legislative response

> The State informed the Court that NH Laws 2007 Chapter 270 had been enacted with the specific content for an adequate education. In 2008, the State informed the Court that NH Laws 2008 Chapter 173 had been enacted with a new education funding formula and a legislative committee established to determine an accountability system.

**Fact:** Londonderry II, 157 N.H. 734 (2008): dismissed

> The final decision in Londonderry was issued in October, 2008, when the Court dismissed the case at the State's request.

**Fact:** Londonderry II: moot

> The Court further held that since HB 616 had been replaced with a new education funding, the ongoing jurisdiction of the Court under the Londonderry case was moot.

**Fact:** Londonderry II: no review of the new law's sufficiency implied; dissenters

> Again, there are significant dissents by Chief Justice Broderick and Justice Duggan who both believe that the court system should not end its jurisdiction over this case. While one believes the matter should stay in the Supreme Court, the other would order a trial to determine if the definition and funding formula actually provide for the opportunity for an adequate education.

**Fact:** Synopsis wording on HB 616 (see Conflicts)

> Under both cases, HB 616 was found to be unconstitutional by the Superior Court and then the Supreme Court. Nashua's case was based on narrower issues and was ultimately settled.

### C5. Contoocook Valley School District v. State, 174 N.H. 154 (2021) (ConVal I)

- Type: court opinion
- Issuing body: Supreme Court of New Hampshire
- Date: March 23, 2021
- URL: https://www.aclu-nh.org/app/uploads/drupal/sites/default/files/field_documents/2021012conval.pdf
- Accessed: 2027-01-01
- Pinpoint: slip opinion pages 1-14; No. 2019-0500
- File: c-conval2021.txt
- Note: Court's slip opinion copied on a party/amicus site (ACLU of New Hampshire).

**Fact:** Parties and dates

> CONTOOCOOK VALLEY SCHOOL DISTRICT & a. v. THE STATE OF NEW HAMPSHIRE & a. Argued: September 24, 2020 Opinion Issued: March 23, 2021

**Fact:** Author

> DONOVAN, J. The defendants, the State of New Hampshire, the New Hampshire Department of Education (DOE)

**Fact:** Holding and remand

> We affirm the trial court’s dismissal of the Governor and the Commissioner in their individual capacities, and its denials of the State’s motion to dismiss for failure to state a claim, the State’s cross-motion for summary judgment, and the plaintiffs’ request for injunctive relief. However, we reverse that portion of the trial court’s order granting the plaintiffs’ motion for summary judgment and awarding attorney’s fees, and remand for further proceedings consistent with this decision.

**Fact:** Question was narrow

> At the outset, we note that the issue before us is a narrow one — whether the trial court erred in resolving the merits of the plaintiffs’ claims on summary judgment without significant discovery.

**Fact:** 2008 cost committee report is not the law

> Thus, the Final Report constitutes legislative history, not substantive law.

**Fact:** Not decided: whether base aid is sufficient (facts disputed)

> Although determining the components of an adequate education and their costs presents a mixed question of law and fact, as the parties’ briefs make clear, the underlying facts are vigorously disputed, thereby precluding entry of summary judgment for either party.

**Fact:** Not decided: Part II, article 5 claim

> In addition, we need not address the plaintiffs’ arguments regarding the trial court’s failure to find that the State’s system of funding education violates Part II, Article 5, or that the court erred in denying their request for injunctive relief.

**Fact:** 2008 statutory rates then in law

> (a) A cost of $3,561.27 per pupil in the ADMA, plus differentiated aid as follows:

**Fact:** Vote

> HICKS, BASSETT, and HANTZ MARCONI, JJ., concurred; BROWN, J., retired superior court justice, specially assigned under RSA 490:3, concurred.

### C6. Contoocook Valley School District v. State, 2025 N.H. 29 (ConVal II)

- Type: court opinion
- Issuing body: Supreme Court of New Hampshire
- Date: July 1, 2025
- URL: https://fairfundingnh.org/wp-content/uploads/2025/07/NHSC-ConVal-opinion.pdf
- Accessed: 2027-01-01
- Pinpoint: paragraphs 1-136; No. 2024-0121
- File: c-conval2025.txt
- Note: Court's slip opinion copied on an advocacy site (NH School Funding Fairness Project). The main session is also reading this opinion.

**Fact:** Parties and dates

> CONTOOCOOK VALLEY SCHOOL DISTRICT & a. v. THE STATE OF NEW HAMPSHIRE & a. Argued: December 10, 2024 Opinion Issued: July 1, 2025

**Fact:** Author of lead opinion; question; outcome (para. 1)

> This appeal presents the issue as to whether the State has fulfilled its constitutional obligation, imposed by the Encouragement of Literature Clause, to determine the cost of, and sufficiently fund, the opportunity for a constitutionally adequate education for each educable child in New Hampshire. We agree with the trial court that it has not. However, we reverse the trial court’s directive that the State immediately increase public school funding.

**Fact:** What was affirmed and reversed (para. 2)

> rulings, its declaration that RSA 198:40-a, II(a) is facially unconstitutional, its determination of a conservative minimum threshold amount for base adequacy aid, and its award of reasonable attorney’s fees to the plaintiffs, but we reverse its order that the State immediately make base adequacy aid payments of $7,356.01 per pupil.

**Fact:** State did not ask to overturn Claremont (para. 4)

> In this appeal, the State does not contest these longstanding legal principles, and it has waived any argument that we should overturn Claremont I and its progeny.

**Fact:** Definition not challenged (para. 4)

> For their part, the plaintiffs do not challenge the definition of an adequate education set forth in RSA 193-E:2-a (Supp. 2024). Instead, this case concerns the State’s obligation to “determine the cost” of a constitutionally adequate education and to “fund it.”

**Fact:** Londonderry I led to RSA 193-E:2-a (para. 5)

> Following our decision in Londonderry I, which held that a prior version of RSA 193-E:2, standing alone, did not fulfill the State’s duty to define a constitutionally adequate education, see id. at 161, the legislature enacted RSA 193-E:2-a

**Fact:** Holding: base aid shortfall (para. 51)

> We hold that the evidence demonstrates a significant shortfall in the State’s funding of base adequacy aid, creating a clear and substantial conflict between RSA 198:40-a, II(a) and Part II, Article 83 of the State Constitution as to all, or virtually all, of New Hampshire’s school districts.

**Fact:** Two different majorities (para. 60)

> As set forth in Part II(A), three members of this court agree with the trial court’s determination of a conservative minimum threshold amount; a distinct three members of the court agree with the reasoning and the conclusion in Part II(B) that the trial court erred when it issued the immediate payment directive. Accordingly, although we affirm the trial court’s injunctive ruling in part, we reverse it to the extent that it ordered the State to immediately increase base adequacy aid.

**Fact:** Components of the $7,356.01 threshold (para. 64)

> teachers ($3,981.01), principals ($262), administrative assistants ($115), guidance counselors ($182), library and media specialists ($123), technology coordinators ($121), custodians ($98), nurses ($294), instructional materials ($300), technology ($100), teacher professional development ($30), facilities operation and maintenance ($1,000), and transportation ($750).

**Fact:** Summary and remedy (para. 77)

> A majority of this court, however, reverses the trial court’s injunction to the extent that it directed the State to immediately pay base adequacy aid of $7,356.01 per pupil pending further legislative action.

**Fact:** Left to the political branches (para. 78)

> It is now incumbent upon the legislative and executive branches to remedy the constitutional deficiency that we have identified.

**Fact:** Urged to act (para. 78)

> We urge the legislative and executive branches to act expeditiously to ensure that all the children in public schools in New Hampshire receive a State funded constitutionally adequate education.

**Fact:** Vote

> COUNTWAY and DONOVAN, JJ., concurred in Part II(B) but otherwise dissented; NADEAU, J., retired superior court chief justice, and ABRAMSON, J., retired superior court justice, both specially assigned under RSA 490:3, II, concurred in Parts I, II(A), III, and IV but dissented from Part II(B).

**Fact:** Partial dissent (Countway, Donovan)

> We believe that the trial court erred when it: (1) allowed the plaintiffs to prevail upon their facial constitutional challenge to only one subparagraph of RSA 198:40-a (Supp. 2024); and (2) established a conservative minimum threshold amount that base adequacy aid must exceed, thereby invading the legislature’s policy-making function.

**Fact:** Partial dissent (Nadeau, Abramson): would affirm the payment order

> We disagree, however, with the lead opinion’s reversal of the trial court’s immediate payment directive.

**Fact:** 143 N.H. 154 as quoted by this court: delay is inexcusable

> Absent extraordinary circumstances, delay in achieving a constitutional system is inexcusable.

**Fact:** New Jersey: Abbott cited in partial dissent (para. 103)

> See, e.g., Abbott by Abbott v. Burke, 693 A.2d 417, 456 (N.J. 1997) (ordering state to “provide increased funding to the twenty-eight districts” as a “remedial relief” for violation of constitutional right to education without any discussion of injunction criteria)

**Fact:** Wyoming: Campbell cited in partial dissent (para. 136)

> We end by noting that “staying the judicial hand in the face of continued violation of constitutional rights makes the courts vulnerable to becoming complicit actors in the deprivation of those rights.” State v. Campbell County School Dist., 32 P.3d 325, 333 (Wyo. 2001)

### C7. Rand v. State, 2025 N.H. 27

- Type: court opinion
- Issuing body: Supreme Court of New Hampshire
- Date: June 10, 2025
- URL: https://fairfundingnh.org/wp-content/uploads/2025/06/Rand-SWEPT-Supreme-Court-opinion-June-10-2025.pdf
- Accessed: 2027-01-01
- Pinpoint: paragraphs 1-40; No. 2024-0138
- File: c-rand2025.txt
- Note: Court's slip opinion copied on an advocacy site. The main session is also reading this opinion.

**Fact:** Parties and dates

> STEVEN RAND & a. v. THE STATE OF NEW HAMPSHIRE Argued: November 13, 2024 Opinion Issued: June 10, 2025

**Fact:** Author

> MACDONALD, C.J.

**Fact:** Holding (para. 1)

> We conclude that the legislature’s decision to permit communities to retain funds raised by the SWEPT which exceed the cost to fund an adequate education does not implicate Part II, Article 5. Rather, it is an exercise of the legislature’s spending power. Because there is no constitutional violation, we reverse the trial court on that issue. However, we agree with the trial court that the State’s practice of setting negative local education tax rates in certain unincorporated places does violate Part II, Article 5, and we affirm on that issue.

**Fact:** State admission: excess retained since 2011 (para. 2)

> that since 2011, communities for which the amount raised by the SWEPT exceeds the total amount of adequacy aid paid by the State have been permitted to retain the excess amounts raised by the SWEPT.

**Fact:** SWEPT rate set to raise $363,000,000; 2023 rate (para. 11)

> Pursuant to RSA 76:3, the DRA sets the SWEPT tax rate “at a level sufficient to generate revenue of $363,000,000 when imposed on all persons and property taxable pursuant to RSA 76:8.” RSA 76:3. For example, in tax year 2023, the SWEPT rate was $1.44 per thousand.

**Fact:** Sirrell quoted: proportional tax (para. 10)

> In order for a tax to be proportional, all property in the taxing district must be valued alike and taxed at the same rate.” Sirrell v. State, 146 N.H. 364, 370 (2001).

**Fact:** Holding on excess SWEPT (para. 17)

> Accordingly, regarding the “excess SWEPT” issue, we hold that the SWEPT scheme is constitutional under Part II, Article 5 because it is “administered in a manner that is equal in valuation and uniform in rate throughout the State.” Claremont II, 142 N.H. at 471. Therefore, we reverse the trial court’s determination that retaining excess SWEPT violates Part II, Article 5 and vacate the trial court’s grant of injunctive relief on this issue.

**Fact:** Holding on negative local rates (para. 23)

> Accordingly, we hold that the DRA’s practice of setting negative local property tax rates that offset the SWEPT rate violates Part II, Article 5 and affirm the trial court’s ruling on this issue.

**Fact:** Earlier abatement and phase-in rulings as described (para. 14)

> This scheme is materially different from other education property tax schemes that we have found to violate Part II, Article 5. See Claremont School Dist. v. Governor, 142 N.H. 462, 470 (1997) (Claremont II) (holding that an education property tax involving disproportionate tax rates between towns violated Part II, Article 5); Opinion of the Justices (School Financing), 142 N.H. 892, 899-902 (1998) (holding unconstitutional a proposed education tax scheme which subtracted, from the tax bills of taxpayers in “excess” communities, a special abatement in the amount of excess education tax revenue, thereby reducing the effective rate of the state tax for those taxpayers); Claremont School Dist. v. Governor (Statewide Property Tax Phase-In), 144 N.H. 210, 213-17 (1999) (holding that an education property tax scheme which phased in the full uniform tax rate over five years for certain towns, while imposing the full rate immediately on the remaining towns, violated Part II, Article 5).

**Fact:** Injunction vacated; remand (para. 24)

> Accordingly, we vacate the trial court’s injunction remedy and remand for further proceedings consistent with this decision.

**Fact:** Vote

> DONOVAN and COUNTWAY, JJ., concurred; BASSETT, J., concurred in part and dissented in part.

**Fact:** Dissent on excess SWEPT (para. 25)

> I disagree with the majority’s conclusion that permitting communities to retain excess SWEPT funds does not violate Part II, Article 5 of the State Constitution. To the contrary, when excess SWEPT funds are not sent to the State, but instead are retained by communities, the taxpayers’ effective SWEPT rate in those communities is reduced and Part II, Article 5 is violated. I would affirm the trial court’s order and, therefore, as to that issue, I respectfully dissent.

### C8. Rand v. State, No. 215-2022-CV-00167, Order on the Merits

- Type: court opinion (trial court order)
- Issuing body: Rockingham County Superior Court (Ruoff, J.)
- Date: August 18, 2025
- URL: https://fairfundingnh.org/wp-content/uploads/2025/08/Ruoff-order-081825-215-2022-CV-00167-Order-on-Merits-157.pdf
- Accessed: 2027-01-01
- Pinpoint: pages 1-57
- File: c-rand-order0825.txt
- Note: Trial court order, under appeal (No. 2026-0150). Copied on an advocacy site. The main session is also reading it.

**Fact:** Claim (p. 1)

> the plaintiffs—a group of New Hampshire property owners and taxpayers—claim that by underfunding the delivery of a constitutionally adequate education, the State forces school districts to make up the difference via local property taxes assessed at varying rates, in violation of Part II, Article 5.

**Fact:** Holding (p. 48-49)

> In this case, the plaintiffs have established that the total Adequacy Funding level and the funding level for special education differentiated aid are each insufficient for New Hampshire school districts to meet the demands of Constitutional Adequacy, and that school districts are forced to bridge the gap by relying in part on revenue from local property taxes assessed at varying rates. As a result, the relevant provisions of RSA 198:40-a, II, run afoul of not one but two provisions of our State Constitution. See N.H. CONST. pt. II, art. 5; N.H. CONST. pt. II, art. 83.

**Fact:** Injunction denied (p. 52)

> Consistent with the foregoing, the plaintiffs’ requests for injunctive relief are DENIED WITHOUT PREJUDICE.

**Fact:** Conclusion (p. 56)

> For the reasons outlined above, the Court concludes that the plaintiffs have successfully proven that the total amount of current Adequacy Funding and the current amount of special education differentiated aid, as provided for in RSA 198:40-a, are constitutionally insufficient.

**Fact:** Not proven: poverty aid (p. 57)

> The plaintiffs did not, however, prove that existing levels of differentiated for children living in poverty are constitutionally insufficient

### C9. Rand v. State, Order on the State's Motion for Reconsideration

- Type: court opinion (trial court order)
- Issuing body: Rockingham County Superior Court (Ruoff, J.)
- Date: dated January 26, 2026 (service stamp January 27, 2026)
- URL: https://fairfundingnh.org/wp-content/uploads/2026/01/Superior-Court-Order-on-States-Motion-for-Reconsideration-January-27-2026.pdf
- Accessed: 2027-01-01
- Pinpoint: pages 1-11
- File: c-rand-recon.txt
- Note: Copied on an advocacy site. The main session is also reading it.

**Fact:** Motion denied (p. 1)

> The State now moves for reconsideration of the Merits Order. See Doc. 158; see also Doc. 159 (Pls.’ Obj.). The Court held a hearing on that motion on October 14, 2025. For the reasons that follow, the State’s motion is DENIED.

**Fact:** Merits order distinct from the Supreme Court's Rand ruling (p. 4)

> The issue resolved via the Merits Order is related to, but meaningfully distinct from, the issues resolved via the Rand Opinion: while the Rand Opinion is focused on the collection and use of SWEPT revenues, the Merits Order focused on the ramifications of insufficient Adequacy Funding levels.

**Fact:** Conclusion on local taxes (p. 10)

> In summary, the Court concludes that in light of the unique characteristics and constitutional implications of New Hampshire’s public education system, the State’s underfunding of Constitutional Adequacy forces local communities to bridge some portion of the gap with local taxes assessed at varying rates.

### C10. State's Rule 7 Notice of Mandatory Appeal, Rand v. State

- Type: agency document (party filing)
- Issuing body: New Hampshire Department of Justice
- Date: February 24, 2026
- URL: https://fairfundingnh.org/wp-content/uploads/2026/02/States-Notice-of-Appeal-in-Rand-case-Feb-24-2026.pdf
- Accessed: 2027-01-01
- Pinpoint: page 3, questions 1-3
- File: c-rand-noa.txt
- Note: A party's filing; states what the State asks, not what any court held. Copied on an advocacy site.

**Fact:** State asks to overrule Claremont I

> 1. Whether this Court should overrule Claremont Sch. Dist. v. Governor, 138 N.H. 183 (1993) (Claremont I), and its progeny, restore the original meaning of Part II, Article 83

**Fact:** State asks to overrule Claremont II

> 2. Whether this Court should overrule Claremont Sch. Dist. v. Governor, 142 N.H. 462 (1997) (Claremont II), and its progeny, and adopt instead Justice Horton's dissent in that case.

**Fact:** Justiciability

> 3. Whether how the State costs and funds an adequate education is a non-justiciable political question.

### C11. Brief for the State of New Hampshire, Rand v. State, No. 2026-0150

- Type: agency document (party filing)
- Issuing body: New Hampshire Department of Justice
- Date: August 14, 2026
- URL: https://fairfundingnh.org/wp-content/uploads/2026/08/Rand-v-State-State-Brief-August-14-2026.pdf
- Accessed: 2027-01-01
- Pinpoint: pages 1-2, 11, 48-51, 106
- File: c-rand-statebrief.txt
- Note: Advocacy by a party. Use only to show the appeal is pending and what the State argues. Its descriptions of opinions are the State's.

**Fact:** Docket

> Docket No. 2026-0150 Steven Rand & a. v. State of New Hampshire APPEAL

**Fact:** State's framing

> What this case is actually about is what proportion of public education funding comes from State versus local taxes.

**Fact:** Question on overruling

> Whether Claremont School District v. Governor, 138 N.H. 183 (1993) (Claremont I), and its progeny, should be overruled.

**Fact:** State's list of decisions after Claremont I (p. 48)

> Opinion of the Justices (Sch. Fin.), 142 N.H. 892 (1998); Claremont Sch. District v. Governor, 143 N.H. 154 (1998); Opinion of the Justices (Tax Plan Referendum), 143 N.H. 429 (1999); Claremont Sch. District v. Governor, 144 N.H. 210 (1999); Claremont Sch. District v. Governor, 144 N.H. 590 (1999);

**Fact:** 145 N.H. at 476 as quoted (p. 49)

> It is not possible to determine the level of funding required to provide the children of this State with a constitutionally adequate education until its essential elements have been identified and defined.

**Fact:** Sirrell v. State as quoted (p. 106)

> “In order for a tax to be proportional, all property in the taxing district must be valued alike and taxed at the same rate.” Sirrell v. State, 146 N.H. 364, 370 (2001).

### C12. Briefs at-a-glance: New Filings in the Rand School Funding Appeal

- Type: secondary
- Issuing body: NH School Funding Fairness Project (advocacy group)
- Date: November 2026
- URL: https://fairfundingnh.org/wp-content/uploads/2026/11/Briefs-at-a-glance-Rand-School-Funding-Appeal.pdf
- Accessed: 2027-01-01
- Pinpoint: page 1
- File: c-ff-glance.txt
- Note: Secondary, from an advocate aligned with the plaintiffs. Shows briefing status only.

**Fact:** Plaintiffs have filed a response

> Rand plaintiffs’ response: Argues that the trial court correctly decided the case that was tried, and that the State should not be allowed to introduce its broad challenge to Claremont for the first time on appeal.

### C13. Joint Legislative Oversight Committee on Costing an Adequate Education, Final Report and Findings

- Type: agency document (legislative committee report)
- Issuing body: New Hampshire General Court
- Date: 2008 (report due February 1, 2008)
- URL: https://gc.nh.gov/statstudcomm/reports/892.pdf
- Accessed: 2027-01-01
- Pinpoint: pages 3-4, 12
- File: c-r892.txt
- Note: Legislative response to Londonderry I. The 2021 court held this report is legislative history, not law (C5).

**Fact:** Court ruling as the committee states it

> reaffirmed its prior determination that the state had a constitutional obligation to (i) define the opportunity for an adequate education; (ii) determine its cost; (iii) fund the opportunity for an adequate education with constitutional taxes; and (iv) ensure the delivery of the opportunity for an adequate education through accountability.

**Fact:** 2007 response: HB 927, ch. 270

> In response to the Londonderry decision, the legislature passed House Bill 927, 2007 Laws Chapter 270, defining the opportunity for an adequate education.

**Fact:** 2008 universal cost finding

> The Committee determined the universal cost to be $3,456 per pupil.

**Fact:** Month of Londonderry I

> In September 2006, the New Hampshire supreme court ruled in Londonderry School

## C: Not found

No full copy opened. Tried gc.nh.gov committee document paths (committees 1506 and 1365), web search limited to legislature and party sites, and the fairfundingnh.org lawsuit pages. Blocked hosts were not tried.

- Opinion of the Justices (School Financing), 142 N.H. 892 (1998)
- Claremont School District v. Governor (extension of deadlines), 143 N.H. 154 (1998)
- Claremont School District v. Governor (phase-in), 144 N.H. 210 (1999)
- Opinion of the Justices (Reformed Public School Financing System), 145 N.H. 474 (2000)
- Sirrell v. State, 146 N.H. 364 (2001): only one sentence on proportionality seen, as quoted in C7 and C11. Its holding was not verified.
- Claremont School District v. Governor (Accountability), 147 N.H. 499 (2002)
- Londonderry School District v. State, 157 N.H. 734 (2008)
- Also cited in C11 and not searched for: 142 N.H. 737, 143 N.H. 429, 144 N.H. 590
- An official or reporter copy of Londonderry I, 154 N.H. 153

## C: Conflicts

- Londonderry I and HB 616. C4 says HB 616 "was found to be unconstitutional by the Superior Court and then the Supreme Court" in Londonderry and Nashua. The Londonderry I text (C3) affirms only the finding that the State had not defined adequacy, stays the other findings, and says HB 616 standing alone need not contain a definition. C4 itself also says the court stayed consideration of HB 616's constitutionality. Use C3. City of Nashua v. State was not opened.
- Londonderry I citation: the reprint is headed 153 N.H. ___; other sources say 154 N.H. 153.
- Rand: the Supreme Court (C7) upheld towns keeping excess SWEPT, while the Superior Court (C8, C9) later held, on a different claim, that low state aid turns part of local school taxes into a non-uniform state tax. The trial court says the two do not conflict (C9); the State says they do and has appealed (C9, C10).

## Part D. Town data, courts and NCES

Accessed January 1, 2027. Chrome was used with the owner's permission for pages that refuse scripts.

### D1. FY 2027 Adequate Education Aid (explanation)

- Type: agency document
- Issuing body: New Hampshire Department of Education
- Date: September 2026
- URL: https://www.education.nh.gov/sites/g/files/ehbemt326/files/inline-documents/2026/adequacy-explained-fy-2027.pdf
- Accessed: 2027-01-01
- Pinpoint: pages 1 to 3
- File: d-doe-explained-fy27.txt
- Note: Read in the owner's Chrome; the site refuses scripts. Transcribed from the screen: reread against the PDF before publishing.

**Fact:** Student count

> Pursuant to statute, the previous school year ADM (2025-2026) is used in calculating the next fiscal year (FY 2027) adequacy aid.

**Fact:** Charter students

> Charter schools students are not included.

**Fact:** Base rate, FY 2027

> For 2027, the base per pupil rate is $4,351.00 per ADM.

**Fact:** Meals rate

> $2,441.00 for a free or reduced-price meal (F&R) eligible student.

**Fact:** Special education rate

> $2,229.00 for a special education (SPED) student who has an individualized educational plan (IEP).

**Fact:** English learner rate

> $849.00 for an English Language Learner (ELL) receiving English Language instruction.

**Fact:** SWEPT is a state tax collected locally

> While municipalities are responsible for collecting and distributing this tax revenue, SWEPT is a State tax, not a local tax. For FY2027, a tax rate of $1.03 per thousand will be applied to April 1, 2024 equalized values.

**Fact:** SWEPT goes to the district

> Municipalities collect the SWEPT and send the total assessment amount directly to its school district(s). Within cooperative districts the assessment amount is credited to the individual towns.

**Fact:** Extraordinary need thresholds

> If the EVFRP is under $1,697,933, then the grant will be calculated by multiplying each F&R eligible pupil by $11,730.

**Fact:** Fiscal capacity thresholds

> If the EVPP is under $1,000,000, then the grant will be calculated by multiplying each pupil by $1,250.

**Fact:** Grant cannot go below zero

> If SWEPT is more than the cost of adequacy, then the preliminary grant is zero.

**Fact:** Hold harmless

> For Fiscal Year 2027, the hold harmless grant will be 80 percent of the amount provided in Fiscal Year 2025. No hold harmless grant is awarded to any community with a SWEPT higher than the calculated cost of an adequate education.

**Fact:** 95 percent floor

> For the final calculation in April 2027, the total grant will be no less than 95% of the November 15, 2025 estimate.

**Fact:** The fall calculation is likely final

> The second and likely final calculation is made on September 1st of the fiscal year using certified ADM data for the previous school year.

**Fact:** Corrections

> After October 1st, NHED or any District may petition the State Board of Education by January 15th to have their adequacy adjusted due to revised certified data. The State Board of Education will have until February 15th to approve or deny the petition.

### D2. FY 2027 adequacy aid, municipal summary (October 1, 2026)

- Type: agency document
- Issuing body: New Hampshire Department of Education
- Date: October 1, 2026
- URL: https://www.education.nh.gov/sites/g/files/ehbemt326/files/inline-documents/sonh/fy-2027-adequacy-muni-summary-pdf_0.pdf
- Accessed: 2027-01-01
- Pinpoint: state total and six towns
- File: d-doe-muni-fy27.txt
- Note: Read in the owner's Chrome; the site refuses scripts. Column order is in the saved text. Atlas: the department's totals imply excess SWEPT of $28,240,545 statewide (364,075,715 + preliminary 638,081,261.61 - 815,557,326.18 - 148,081,489.35 - 10,277,616); the town rows sum to $28,200,140 in 46 places, 8 of them with no students. The file is an October estimate; the final is due in April 2027. Atlas checks: Claremont 8,420,143.89 - 1,501,395 + 7,038,728.70 + 1,351,854.52 + 1,317,542.54 = 16,626,874.65.

**Fact:** State Total

> State Total | 149,043.18 | 648,486,883.49 | 37,851.56 | 92,395,654.28 | 31,270.71 | 69,702,411.29 | 5,724.65 | 4,860,226.61 | 25.78 | 112,150.51 | 815,557,326.18 | 364,075,715 | 367,504,218,153 | | | 148,081,489.35 | | 10,277,616 | 638,081,261.61 | 59,449,971.16 | 47,243,622.46 | 698,127,640.67 | 5,475,863.30 | 690,800,747.38 | 1,054,876,462.38

**Fact:** Claremont

> Claremont | 1,363.44 | 5,932,307.43 | 673.41 | 1,643,798.20 | 365.64 | 815,004.65 | 32.28 | 27,401.98 | 0.38 | 1,631.63 | 8,420,143.89 | 1,501,395 | 1,532,606,364.21 | 2,275,882.85 | 10,452.34 | 7,038,728.70 | 1,124,076.99 | 1,351,854.52 | 15,309,332.11 | 1,646,928.17 | 1,317,542.54 | 16,887,807.54 | - | 16,626,874.64 | 18,128,269.64

**Fact:** Londonderry

> Londonderry | 3,540.01 | 15,402,591.78 | 375.84 | 917,429.35 | 743.28 | 1,656,765.10 | 29.96 | 25,438.67 | - | - | 18,002,224.90 | 7,012,530 | 7,522,892,793.67 | 20,016,125.93 | - | - | 2,125,103.81 | - | 10,989,694.90 | 1,291,794.52 | 1,033,435.61 | 12,182,848.86 | - | 12,023,130.51 | 19,035,660.51

**Fact:** Manchester

> Manchester | 11,266.88 | 49,022,190.96 | 6,104.09 | 14,900,088.08 | 2,799.55 | 6,240,207.65 | 2,092.05 | 1,776,147.31 | - | - | 71,938,634.00 | 19,580,026 | 19,582,348,513.82 | 3,208,069.14 | 8,391.56 | 51,222,880.05 | 1,738,045.50 | - | 103,581,488.05 | - | 0.00 | 105,754,028.83 | - | 103,581,488.05 | 123,161,514.05

**Fact:** Moultonborough

> Moultonborough | 431.40 | 1,877,034.45 | 71.55 | 174,653.79 | 90.08 | 200,778.07 | 10.23 | 8,687.73 | - | - | 2,261,154.04 | 7,402,583 | 7,224,593,510.18 | 100,972,514.51 | - | - | 16,746,739.15 | - | - | - | 0 | - | - | - | 7,402,583.00

**Fact:** New Castle

> New Castle | 37.26 | 162,125.22 | 1.00 | 2,441.00 | 3.43 | 7,653.05 | - | - | - | - | 172,219.27 | 1,649,697 | 1,603,489,528.62 | 1,603,489,528.62 | - | - | 43,033,297.78 | - | - | - | 0 | - | - | - | 1,649,697.00

**Fact:** Peterborough

> Peterborough | 574.77 | 2,500,834.71 | 150.58 | 367,563.09 | 131.36 | 292,795.87 | 3.00 | 2,547.00 | - | - | 3,163,740.67 | 1,372,377 | 1,353,883,827.25 | 8,991,192.17 | - | - | 2,355,512.94 | - | 1,791,363.67 | 402,822.45 | 322,257.96 | 2,132,140.51 | - | 2,113,621.63 | 3,485,998.63

### D3. State Adequate Education Aid (page)

- Type: agency document
- Issuing body: New Hampshire Department of Education
- Date: read January 1, 2027
- URL: https://www.education.nh.gov/who-we-are/division-of-educator-and-analytic-resources/bureau-of-education-statistics/state-adequate-education-aid
- Accessed: 2027-01-01
- Pinpoint: introduction
- File: d-doe-aid-page.txt
- Note: Read in the owner's Chrome; the site refuses scripts.

**Fact:** Town and district

> Not all towns operate schools, but each town pays for the education of the students that are residents of the town.

### D4. 2025 municipal tax rates and 2025 equalization ratios

- Type: agency document
- Issuing body: New Hampshire Department of Revenue Administration (DRA)
- Date: tax year 2025; ratios June 2026
- URL: https://www.revenue.nh.gov/about-dra/municipal-and-property-division/municipal-and-property-reports/municipal-and-village
- Accessed: 2027-01-01
- Pinpoint: six towns; ratio report page 1
- File: d-dra-2025.txt
- Note: Read in the owner's Chrome; the site refuses scripts. Ratios: https://www.revenue.nh.gov/sites/g/files/ehbemt736/files/documents/2025-equalization-ratio-reports.pdf. Atlas full-value local education rate = rate x ratio: Claremont 12.51, Londonderry 8.83, Manchester 4.74, Moultonborough 1.66, New Castle 0.10, Peterborough 10.52 per $1,000. Ratios are not final until the appeal period ends.

**Fact:** Rate: Claremont

> Claremont | 1181976671 | 1231310183 | 10.64 | 2.45 | 1.23 | 16.22 | 30.54 | 37240062

**Fact:** Rate: Londonderry

> Londonderry | 6632862149 | 7345963764 | 3.53 | 0.58 | 1.08 | 9.28 | 14.47 | 104455196

**Fact:** Rate: Manchester

> Manchester | 12982280203 | 13358909303 | 10.04 | 1.36 | 1.51 | 7.33 | 20.24 | 268469989

**Fact:** Rate: Moultonborough

> Moultonborough | 6836937088 | 6873953988 | 1.68 | 0.75 | 1.05 | 1.85 | 5.33 | 36349594

**Fact:** Rate: New Castle

> New Castle | 1091187024 | 1092497224 | 3.22 | 0.82 | 1.53 | 0.16 | 5.73 | 6235505

**Fact:** Rate: Peterborough

> Peterborough | 1273521739 | 1294205687 | 9.5 | 0.97 | 1.11 | 10.77 | 22.35 | 28669913

**Fact:** Ratio: Claremont

> Claremont 77.1

**Fact:** Ratio: Londonderry

> Londonderry 95.2

**Fact:** Ratio: Manchester

> Manchester 64.7

**Fact:** Ratio: Moultonborough

> Moultonborough 89.8

**Fact:** Ratio: New Castle S

> New Castle S 63.9

**Fact:** Ratio: Peterborough

> Peterborough 97.7

### D5. Tax Caps (page)

- Type: agency document
- Issuing body: DRA
- Date: December 2026
- URL: https://www.revenue.nh.gov/about-dra/municipal-and-property-division/tax-caps
- Accessed: 2027-01-01
- Pinpoint: introduction
- File: d-dra-taxcaps.txt
- Note: Read in the owner's Chrome; the site refuses scripts.

**Fact:** School tax cap question

> The question of adoption appeared on the state general election ballot as Question 2 in November 2026. It will appear on the ballot again in November 2028.

### D6. Rand v. State, No. 2026-0150, public docket card

- Type: court record
- Issuing body: New Hampshire Supreme Court
- Date: printed August 18, 2026
- URL: https://www.courts.nh.gov/media/requested-cases/supreme-court/civil/2026-0150-steven-rand-v-state-new-hampshire
- Accessed: 2027-01-01
- Pinpoint: pages 1, 6, 7
- File: d-docket-2026-0150.txt
- Note: Read in the owner's Chrome; the site refuses scripts. The card is a copy from August 18, 2026, so it does not show later events.

**Fact:** Filed and status

> Case Number: 2026-0150 Filed: 02/24/2026 Status: Briefing

**Fact:** State's brief

> State's brief filed (Anthony J. Galdieri & Samuel R.V. Garland); 20-minute oral argument by Attorney Galdieri requested

### D7. New Hampshire Constitution, Part 2, Article 83

- Type: constitution
- Issuing body: State of New Hampshire
- Date: 1784, amended 1877 and 1903
- URL: https://www.nh.gov/glance/state-constitution/encouragement-literature-trade-etc
- Accessed: 2027-01-01
- Pinpoint: art. 83
- File: d-constitution-83.txt
- Note: Read in the owner's Chrome; the site refuses scripts. Article 5 is quoted in D8, paragraph 10.

**Fact:** Duty to cherish public schools

> it shall be the duty of the legislators and magistrates, in all future periods of this government, to cherish the interest of literature and the sciences, and all seminaries and public schools

### D8. Rand v. State, 2025 N.H. 27

- Type: court opinion
- Issuing body: New Hampshire Supreme Court
- Date: June 10, 2025
- URL: https://www.courts.nh.gov/sites/g/files/ehbemt471/files/documents/2025-06/2025027rand.pdf
- Accessed: 2027-01-01
- Pinpoint: paras. 1 to 27
- File: d-rand2025.txt
- Note: Text read from the copy at fairfundingnh.org; the link is the court's own copy, seen in search results and not opened. Vote: 3-1 on excess SWEPT, 4-0 on negative rates.

**Fact:** Article 5

> “full power
> and authority . . . to impose and levy proportional and reasonable
> assessments, rates, and taxes, upon all the inhabitants of, and residents
> within, the said state; and upon all estates within the same.”

**Fact:** Excess retained since 2011

> “that since 2011, communities for which the amount raised by the
> SWEPT exceeds the total amount of adequacy aid paid by the State have been
> permitted to retain the excess amounts raised by the SWEPT.”

**Fact:** Holding on excess SWEPT

> we hold that the
> SWEPT scheme is constitutional under Part II, Article 5 because it is
> “administered in a manner that is equal in valuation and uniform in rate
> throughout the State.”

**Fact:** Spending decision

> This is a
> paradigmatic legislative spending directive that, standing alone, does not
> implicate Part II, Article 5.

**Fact:** Holding on negative rates

> we hold that
> the DRA’s practice of setting negative local property tax rates that offset the
> SWEPT rate violates Part II, Article 5

**Fact:** Remedy vacated

> we vacate the trial court’s injunction
> remedy and remand for further proceedings consistent with this decision.

**Fact:** Votes

> DONOVAN and COUNTWAY, JJ., concurred; BASSETT, J., concurred in
> part and dissented in part.

**Fact:** Dissent

> when excess SWEPT funds are not
> sent to the State, but instead are retained by communities, the taxpayers’
> effective SWEPT rate in those communities is reduced and Part II, Article 5 is
> violated.

**Fact:** No money reaches the state (dissent)

> no SWEPT revenue is sent to the department of revenue
> administration (DRA) for deposit in the education trust fund.

### D9. Contoocook Valley School District v. State, 2025 N.H. 29

- Type: court opinion
- Issuing body: New Hampshire Supreme Court
- Date: July 1, 2025
- URL: https://www.courts.nh.gov/sites/g/files/ehbemt471/files/documents/2025-07/2025029conval.pdf
- Accessed: 2027-01-01
- Pinpoint: paras. 1 to 77
- File: d-conval2025.txt
- Note: Text read from the copy at fairfundingnh.org; link as for D8. Bassett wrote the lead opinion; Nadeau and Abramson (retired superior court judges) joined on the base amount and threshold; Countway and Donovan joined on the payment order.

**Fact:** Claremont I restated

> “imposes a duty on the State to provide a constitutionally
> adequate education to every educable child in the public schools in New
> Hampshire and to guarantee adequate funding.”

**Fact:** Four duties

> the State must “define an adequate education,
> determine the cost, fund it with constitutional taxes, and ensure its delivery
> through accountability.”

**Fact:** State waived the challenge to Claremont

> it has waived any argument that we should overturn Claremont
> I and its progeny.

**Fact:** Overall

> We agree with
> the trial court that it has not. However, we reverse the trial court’s directive
> that the State immediately increase public school funding.

**Fact:** Base aid stands alone

> the plaintiffs may challenge RSA 198:40-a,
> II(a) in isolation.

**Fact:** Trial cost figure

> $4,752.34 per pupil (declaratory judgment calculation)

**Fact:** Shortfall

> We hold that the evidence demonstrates a significant shortfall in the
> State’s funding of base adequacy aid, creating a clear and substantial conflict
> between RSA 198:40-a, II(a) and Part II, Article 83 of the State Constitution as
> to all, or virtually all, of New Hampshire’s school districts.

**Fact:** Spending evidence

> the statewide average public school per pupil expenditure for the 2021-2022
> school year was $19,399.97

**Fact:** Two majorities

> three members of this court agree
> with the trial court’s determination of a conservative minimum threshold
> amount; a distinct three members of the court agree with the reasoning and
> the conclusion in Part II(B) that the trial court erred when it issued the
> immediate payment directive.

**Fact:** Threshold

> we affirm the trial court’s
> injunction to the extent it established “a conservative minimum threshold of
> $7,356.01 which base adequacy aid funding must exceed” as guidance for
> future legislative action.

**Fact:** Legislature may change the scheme

> its ruling “does not prohibit the legislature from meaningfully altering the
> education funding scheme, so long as such alterations provide New Hampshire
> children with the opportunity for a constitutionally adequate public education.”

**Fact:** What the threshold counts

> teachers ($3,981.01), principals ($262),
> administrative assistants ($115), guidance counselors ($182), library and
> media specialists ($123), technology coordinators ($121), custodians ($98),
> nurses ($294), instructional materials ($300), technology ($100), teacher
> professional development ($30), facilities operation and maintenance ($1,000),
> and transportation ($750).

**Fact:** Cost of the immediate order

> the expenditure of over $500 million
> annually

**Fact:** 2007 and 2008 acts

> Within a year of our decision
> in Londonderry I, the legislature enacted RSA 193-E:2-a, defining the
> opportunity for an adequate education.

### D10. Rand v. State, No. 215-2022-CV-00167, order on the merits

- Type: court order
- Issuing body: Rockingham County Superior Court (Ruoff, J.)
- Date: August 18, 2025
- URL: https://www.courts.nh.gov/sites/g/files/ehbemt471/files/documents/2025-08/081825%20215-2022-CV-00167%20Order%20on%20Merits%20157.pdf
- Accessed: 2027-01-01
- Pinpoint: pages 56 and 57
- File: d-rand-merits.txt
- Note: Text read from the copy at fairfundingnh.org.

**Fact:** Holding

> the total amount of current Adequacy Funding and the current
> amount of special education differentiated aid, as provided for in RSA 198:40-a, are
> constitutionally insufficient. The plaintiffs have further proven that school districts must
> rely in part on local property tax revenues, assessed at varying rates, to bridge these
> funding gaps.

**Fact:** Not proven

> The plaintiffs did not, however, prove that existing levels of differentiated for
> children living in poverty are constitutionally insufficient

**Fact:** No injunction

> their requests for
> such relief are DENIED WITHOUT PREJUDICE.

### D11. Rand v. State, order on reconsideration

- Type: court order
- Issuing body: Rockingham County Superior Court (Ruoff, J.)
- Date: January 26, 2026
- URL: https://www.courts.nh.gov/sites/g/files/ehbemt471/files/documents/2026-01/012626-215-2022-cv-00167-court-order-denied-163.pdf
- Accessed: 2027-01-01
- Pinpoint: pages 1 to 5
- File: d-rand-recon.txt
- Note: Text read from the copy at edlawcenter.org.

**Fact:** Denied

> For the reasons that follow, the State’s motion is DENIED.

**Fact:** Distinct from the June 2025 ruling

> the Rand Opinion did not address the
> issues resolved via the Merits Order.

### D12. Revenues and Expenditures for Public Elementary and Secondary Education: School Year 2023-24 (FY 2024), NCES 2026-008

- Type: agency document
- Issuing body: National Center for Education Statistics (NCES)
- Date: April 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2027-01-01
- Pinpoint: tables 1, 2, 4
- File: d-nces-fy24.txt
- Note: Thousands of dollars. Atlas shares: local 63.3, state 28.4, federal 8.3 percent. Atlas per student: local $15,999; state $7,169; federal $2,102; total $25,270, which matches table 2. NCES does not say here where it puts SWEPT. Its state amount is close to the Legislative Budget Assistant's FY 2024 total of state education aid, $1,147,868,919, which counts SWEPT (New Castle, whose grant is zero, is listed at $1,666,173 in FY 2026).

**Fact:** Table 1 (total, local, state, federal)

> New Hampshire 4,036,108 2,555,320 1,144,996 335,792 4,019,053 3,686,841 281,765 50,447

**Fact:** Table 2 (last amount is FY 2024 revenue per student)

> New Hampshire 24,246 24,292 0.2 25,270 4.0

**Fact:** Table 4 (membership)

> New Hampshire 159,721 23,083 14,186 8,359 1,920 776 831 1,264 1,979 1,193 397 538 0

**Fact:** Charter schools left out

> Illinois and New Hampshire indicated that the state fiscal data reported in NPEFS did not include independent charter school districts

### D13. New Hampshire school finance profile

- Type: secondary
- Issuing body: Shanker Institute and Rutgers
- Date: 2026
- URL: https://www.schoolfinancedata.org/sites/default/files/data/profiles26_nh.pdf
- Accessed: 2027-01-01
- Pinpoint: whole
- File: d-shanker.txt
- Note: Link only.

### D15. Londonderry School District SAU #12 v. State, 154 N.H. 153 (2006), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: New Hampshire Supreme Court
- Date: 2006 (September, per C13)
- URL: https://static.case.law/nh/154/html/0153-01.html
- Accessed: 2027-01-01
- Pinpoint: 154 N.H. at 154-163
- File: d-londonderry-hcap.txt
- Note: Read in full in the owner's Chrome. Use this in place of the reprint at C3; citation 154 N.H. 153 is settled.

**Fact:** What was decided

> The State appeals a decision of the Superior Court (Groff, J.) finding that the State has failed to fulfill its duty to define a constitutionally adequate education, failed to determine the cost of an adequate education, and failed to satisfy the requirement of accountability, and that House Bill 616 (the current education funding law) creates a non-uniform tax rate in violation of Part II, Article 5 of the New Hampshire Constitution. We affirm the trial court’s finding that the State has failed to define a constitutionally adequate education and stay consideration of its remaining findings.

**Fact:** Plaintiffs

> The plaintiffs, Londonderry School District School Administrative Unit (SAU) #12, Merrimack School District SAU #26 and New Hampshire Communities for Adequate Funding of Education, a non-profit organization consisting of nineteen school administrative units and towns, filed a petition for declaratory relief in this court in 2005 seeking a determination that House Bill 616 is unconstitutional.

**Fact:** The existing statute was not a definition

> Standing alone, RSA 193-E:2 does not fulfill the State’s duty to define the substantive content of a constitutionally adequate education in such a manner that the citizens of this state can know what the parameters of that educational program are.

**Fact:** State must pay; no shifting to districts

> Any definition of constitutional adequacy crafted by the political branches must be sufficiently clear to permit common understanding and allow for an objective determination of costs. Whatever the State identifies as comprising constitutional adequacy it must pay for. None of that financial obligation can be shifted to local school districts, regardless of their relative wealth or need.

**Fact:** House Bill 616

> House Bill 616 simply modifies the adequacy aid formula. Although the State must define constitutional adequacy in accord with this opinion, House Bill 616 standing alone need not necessarily contain such a definition for the bill itself to pass constitutional muster.

**Fact:** Deadline

> we will retain jurisdiction with the expectation that the political branches will define with specificity the components of a constitutionally adequate education before the end of fiscal year 2007.

**Fact:** Disposition

> Affirmed in part; and stayed in part.

**Fact:** Votes

> BRODERICK, C.J., and DALIANIS, J., concurred; Duggan, J., concurred specially in part and dissented in part; Galway, J., concurred specially in part and dissented in part.

### D16. 2025 cooperative district apportionment, Contoocook Valley

- Type: agency document
- Issuing body: Department of Education, Office of School Finance (posted by DRA)
- Date: October 24, 2025
- URL: https://www.revenue.nh.gov/sites/g/files/ehbemt736/files/documents/2025-cooperative-school-district-apportionments.pdf
- Accessed: 2027-01-01
- Pinpoint: first sheet
- File: d-conval-apportion.txt
- Note: text from a search result. The owner supplied an image of the sheet on January 1, 2027: all nine towns' rows add up, and Peterborough's row matches. It also checks out three ways: 17,545,758 - 3,610,519 = 13,935,239; SWEPT 1,419,713 + grant 2,190,806 = 3,610,519; 13,935,239 / the 2025 valuation with utilities in D4 (1,294,205,687) = $10.77 per $1,000, the DRA local education rate.

**Fact:** Peterborough share and state aid

> Peterborough 17,545,758 3,610,519

**Fact:** Half by pupils, half by value

> Current Expenses 50% on most recent ADM - most recent 50% on Eq. Val

### D17. Sirrell v. State, 146 N.H. 364 (2001)

- Type: court opinion
- Issuing body: New Hampshire Supreme Court
- Date: May 3, 2001
- URL: https://law.justia.com/cases/new-hampshire/supreme-court/2001/146-nh-364.html
- Accessed: 2027-01-01
- Pinpoint: opening; remedy
- File: d-sirrell.txt
- Note: Excerpts only. Justia refuses scripts.

**Fact:** Reversed

> finding the statewide property tax unconstitutional as applied, and requiring the State to repay the $880 million collected under the tax to date. We reverse.

**Fact:** Assessment every five years

> the State must implement appropriate enforcement measures to ensure that each municipality assesses property within its borders every five years

### D18. ConVal School Board, home page

- Type: agency document
- Issuing body: Contoocook Valley School District
- Date: read January 1, 2027
- URL: https://schoolboard.conval.edu/
- Accessed: 2027-01-01
- Pinpoint: home page
- File: d-conval-board.txt

**Fact:** Nine towns

> The nine towns that make up the District — Antrim, Bennington, Dublin, Francestown, Greenfield, Hancock, Peterborough, Sharon, and Temple

### D19. School Administrative Unit 50, home page

- Type: agency document
- Issuing body: SAU 50
- Date: read January 1, 2027
- URL: https://sau50.org/
- Accessed: 2027-01-01
- Pinpoint: home page
- File: d-sau50.txt

**Fact:** New Castle

> Maude H. Trefethen School in New Castle houses about 30 students in grades K-5. Students in grades 6-8 attend either Portsmouth Middle School or Rye Junior High School.

### D20. FY 2028 adequacy aid estimate, municipal summary (November 15, 2026)

- Type: agency document
- Issuing body: New Hampshire Department of Education
- Date: November 15, 2026
- URL: https://www.education.nh.gov/who-we-are/division-of-educator-and-analytic-resources/bureau-of-education-statistics/state-adequate-education-aid
- Accessed: 2027-01-01
- Pinpoint: Manchester and Nashua rows
- File: d-doe-muni-fy28.txt
- Note: CSV supplied by the owner; the department lists the same file name on the page above. In Manchester's row the cap is the figure in parentheses. Nashua's row has a dash there; its targeted aid is $16,282,841.60 for 9,043.12 students, about $1,801 each.

**Fact:** The cap

> Targeted Aid Cap Municipalities Over 5,000 Students Cannot Have More Than $3,750 Per Pupil in Targeted Aid

**Fact:** Manchester

> Manchester | 11,018.68 | 48,911,920.52 | 6,003.24 | 14,948,069.78 | 2,799.55 | 6,366,187.62 | 2,092.05 | 1,811,712.10 | 0.15 | 665.85 | 72,038,555.87 | 19,718,383 | 20,910,872,243.00 | 3,483,263.90 | 48,583,426.36 | 1,897,765.63 | - | 100,903,599.23 | - | - | (7,263,376.36) | 93,640,222.87 | 113,358,605.87

**Fact:** Nashua

> Nashua | 9,043.12 | 40,142,409.68 | 3,698.23 | 9,208,587.35 | 2,006.49 | 4,562,756.90 | 1,617.59 | 1,400,831.12 | 0.67 | 2,983.01 | 55,317,568.06 | 17,975,030 | 19,054,828,005.00 | 5,152,421.32 | 16,282,841.60 | 2,107,107.72 | - | 53,625,379.66 | - | - | - | 53,625,379.66 | 71,600,409.66

