# Indiana source packet

Built December 29, 2026. Four parts: A formula and state money; B property tax, buildings, history and state control; C constitution and courts; D district data (main session). Read in parts with `node scripts/sources/packet.mjs`.

## Retrieval notes

- Downloads went through `dl/get.py`, which reads robots.txt, waits between requests and stops after a refusal.
- iga.in.gov refuses scripts. The code sections, the constitution and three opinions at static.case.law were read in the owner's Chrome, with permission, and saved in `source-text/`.
- The 2025 budget act's text runs struck and new words together. Quote the code, not the act.

## Cautions

- **Tax cap reports:** total credits include the over-65, blind or disabled and supplemental homestead credits, not only the 1, 2 and 3 percent caps.
- **Protected debt:** the state's June 2025 guidance (B27) says the supplemental homestead credit also cuts debt service. A 2026 act changed that back to January 1, 2026 (B29). Use the later rule.
- **Voucher income limit:** the code's note says it ended May 1, 2026 (A19). The act said June 29, 2026 (A20), and the agency says July 1, 2026 (A21). All mean 2026-27 is the first school year without it.
- **Voucher dollars:** $543,375,086 is what the state paid in FY 2026 (A18). $548,012,632 is what was awarded (A21).
- **Bonner and Nagy:** part C's cautions were written before the opinions were opened. Use C18 to C20.
- **The 1851 constitution page (C2)** is not current. Use the 2026 text in `m-constitution-2026.txt`.
- **Referendum counts** in part B are the Atlas's tally of a state list, and the building list mixes in non-school questions.
- **Scanned determinations (B50 to B65):** check digits against the PDF before printing.
- **Estimated scholarship amounts for 2026-27 (A24)** match FY 2026 grants, not FY 2027 rates.

## Part A. Formula and state money

Built December 29, 2026. "FY" means state fiscal year, July 1 to June 30 (FY 2027 began July 1, 2026). Stage words: enacted, appropriated, estimated, actual. "Code" is the 2026 Indiana Code text the main session saved from iga.in.gov. Notes marked "Atlas" are the researcher's arithmetic or reading, not a source.

## A: Findings to read first

- **No local share in the formula (A5).** IC 20-43-6-3 multiplies students by the foundation amount and a dollar figure times the complexity index. No step subtracts a local amount or uses property wealth. IDOE dates the end of the local share to calendar year 2009 (A14).
- **No district-level FY 2027 estimate or worksheet with every district's inputs was found.** Closest: the FY 2026 report (actual grants and student counts by district, appendices A and D; complexity indexes only for innovation network schools, appendix E). See Not found and Needed from the owner.
- **2026 acts touching article 43:** P.L.23-2026, P.L.74-2026 and P.L.159-2026 (career and technical education, A8; teacher appreciation, A10) and P.L.151-2026 (complexity index, from July 1, 2027, A6). None changed the foundation amount, complexity multiplier, basic formula, special education rates or counting rules.
- **Article 43 expires June 30, 2027 (A2),** as does the teacher appreciation chapter.
- **Choice income limit:** three different effective dates appear (see Conflicts).

### A1. IC 20-43-1: definitions

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-1-6, -7, -10, -13, -23, -25, -34; IC 20-43-4-7
- File: m-ic20-2026.txt

**Fact:** ADM means average daily membership

> "ADM" refers to the average daily membership determined under IC 20-43-4.

**Fact:** Current ADM: spring count pays January to June, fall count pays July to December

> "Current ADM" means the: (1) spring count of ADM for distributions in the months of January through June of the calendar year in which the spring count is taken; and (2) fall count of ADM for distributions in the months of July through December of the calendar year in which the fall count is taken.

**Fact:** Foundation amount

> "Foundation amount" refers to the amount determined under IC 20-43-3-8.

**Fact:** "School corporation" includes charter schools

> "School corporation" means the following: (1) Any local public school corporation established under Indiana law. (2) Except as otherwise indicated in this article, a charter school.

**Fact:** State tuition support

> "State tuition support" means the amount of state funds to be distributed to: (1) a school corporation other than a virtual charter school in any state fiscal year under this article for all grants, distributions, and awards described in IC 20-43-2-3; and (2) a virtual charter school in any state fiscal year under IC 20-43-6-3.

**Fact:** Adjusted ADM is current ADM

> For purposes of this article, a school corporation's "adjusted ADM" for the current year is the school corporation's current ADM.

### A2. IC 20-43-1-1 and 20-43-16-14: expiry

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-1-1; IC 20-43-16-14
- File: m-ic20-2026.txt
- Note: No purpose or findings section appears in article 43 as saved (chapter 1 starts with expiry, applicability and definitions). The expiry has been moved forward by each budget act (history line lists P.L.213-2025, SEC.185).

**Fact:** The whole article expires June 30, 2027

> This article expires June 30, 2027.

**Fact:** Teacher appreciation grant chapter expires the same day

> This chapter expires June 30, 2027.

### A3. IC 20-43-2: maximum distribution and proportional reduction

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-2-1 to -4
- File: m-ic20-2026.txt

**Fact:** At least 12 payments; excess appropriation reverts

> If the appropriations for distribution as state tuition support are more than required under this article, any excess shall revert to the state general fund. The appropriations for state tuition support shall be made each state fiscal year under a schedule set by the budget agency and approved by the governor. However, the schedule must provide: (1) for at least twelve (12) payments; (2) that one (1) payment shall be made at least every forty (40) days; and (3) the total of the payments in each state fiscal year must equal the amount required under this article.

**Fact:** The cap is the appropriation

> The maximum state distribution for a state fiscal year for all school corporations for the purposes described in section 3 of this chapter is the amount appropriated by the general assembly for those purposes for that state fiscal year.

**Fact:** Transfer from the tuition reserve is limited to $25,000,000

> (2) twenty-five million dollars ($25,000,000) for a state fiscal year beginning July 1, 2019, or thereafter.

**Fact:** Proportional reduction

> (e) To the extent that the amount appropriated plus the amount transferred is less than the amount that would be distributed under this article, the total amount to be distributed for the purposes described in section 3 of this chapter to each recipient during the remaining months of the state fiscal year shall be proportionately reduced so that the total reductions equal the amount of the excess for the purposes described in section 3 of this chapter.

**Fact:** What the appropriation covers, including choice and early graduation scholarships

> In determining the total amount to be distributed for purposes of section 2 of this chapter, distributions: (1) as basic tuition support; (2) for academic performance grants; (3) for special education grants; (4) for career and technical education grants; (5) for choice scholarships; (6) for Mitch Daniels early graduation scholarships; and (7) for non-English speaking program grants under IC 20-43-10-4; are to be considered for a particular state fiscal year.

**Fact:** Each recipient is cut in proportion to its share

> The amount of the reduction for a particular school corporation under section 2 of this chapter is equal to the total amount of the excess determined under section 2 of this chapter multiplied by a fraction. The numerator of the fraction is the amount of the distribution for state tuition support that the school corporation would have received if a reduction were not made under this section.

### A4. IC 20-43-4: counting students

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-4-1, -2, -3, -5, -6, -6.5, -9
- File: m-ic20-2026.txt
- Note: Counts may be adjusted (sections 3.5 and 3.7).

**Fact:** ADM is eligible pupils on the fall count day; a February count is also taken

> Sec. 2. (a) Subject to section 3.7 of this chapter, a school corporation's ADM is the number of eligible pupils enrolled in: (1) the school corporation; or (2) a transferee corporation; on the fall count day of ADM established under section 3 of this chapter and, if applicable, as subsequently adjusted under section 3.5 of this chapter. (b) Subject to section 3.7 of this chapter, a school corporation shall determine the number of eligible pupils enrolled in: (1) the school corporation; or (2) a transferee corporation; on the day fixed in February by the state board for a spring count of students under section 3 of this chapter and, if applicable, as subsequently adjusted under section 3.5 of this chapter.

**Fact:** Two counts a year: October 1 and a February day

> the state board shall make an ADM count of the eligible pupils enrolled in each school corporation two (2) times each school year, with one (1) count date occurring in each of the following periods: (1) The fall count of ADM shall be made on October 1 or another date set by the board to align the count of ADM with the federal pupil enrollment count. (2) The spring count of ADM shall be made on a day during February fixed by the state board.

**Fact:** Fall count pays the first six months, spring count the second six

> The fall count of ADM, as adjusted by the state board under section 3.5 of this chapter, shall be used to compute state tuition support distributions made in the first six (6) months of the current state fiscal year, and the spring count of ADM, as adjusted by the state board under section 3.5 of this chapter, shall be used to compute state tuition support distributions made in the second six (6) months of the state fiscal year.

**Fact:** Kindergarten: full day counts 1, half day one half, age 5 by October 1

> In determining ADM, each kindergarten pupil who is at least five (5) years of age on the date set forth in subsection (b) shall be counted as: (1) one (1) pupil, if the pupil is enrolled in a full-day kindergarten program; or (2) one-half (1/2) pupil, if the pupil is enrolled in a half-day kindergarten program. If a school corporation commences kindergarten in a school year, the ADM of the current and prior calendar years shall be adjusted to reflect the enrollment of the kindergarten pupils. A kindergarten pupil who is not at least five (5) years of age on the date set forth in subsection (b) may not be counted.

**Fact:** Kindergarten age date from FY 2021

> (3) For a state fiscal year beginning on or after July 1, 2020, October 1 of the school year.

**Fact:** Part-time public/nonpublic students count as a fraction

> each pupil enrolled in a public school, including a charter school, and a nonpublic school is to be counted on a full-time equivalency basis if the pupil: (1) is enrolled in a public school and a nonpublic school; (2) has legal settlement in a school corporation; and (3) receives instructional services from a school corporation.

**Fact:** Virtual student: at least 50 percent of instruction is virtual

> the department shall review the daily attendance of each student to determine whether, of the instructional services that the student receives from a school corporation, at least fifty percent (50%) is virtual instruction.

### A5. IC 20-43-3-8 and 20-43-6-3: foundation amount and basic tuition support

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code (both amended by P.L.213-2025)
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-3-8; IC 20-43-6-1, -3
- File: m-ic20-2026.txt
- Note: No 2026 act appears in the history line of either section. Article 43 as saved has no minimum guarantee, transition or hold-harmless grant in force (chapter 5 is repealed). IC 20-43-3-4 still defines "previous year revenue", but IC 20-43-6-3 does not use it.

**Fact:** Foundation amounts, FY 2026 and FY 2027

> A school corporation's foundation amount is the following: (1) Six thousand nine hundred sixty-seven dollars ($6,967) for the state fiscal year beginning July 1, 2025. (2) Seven thousand seventy-one dollars ($7,071) for the state fiscal year beginning July 1, 2026.

**Fact:** Basic support is subject to the appropriation

> Subject to the amount appropriated by the general assembly for state tuition support and IC 20-43-2, the amount that a school corporation is entitled to receive in basic tuition support for a state fiscal year is the amount determined in section 3 of this chapter.

**Fact:** The whole formula for a district with no virtual students

> (b) This subsection applies to a school corporation that does not have any students in the school corporation's current ADM for the year for whom, of the instructional services that the students receive from the school corporation, at least fifty percent (50%) is virtual instruction. The school corporation's basic tuition support for a state fiscal year is equal to the amount determined under STEP FOUR of the following formula: STEP ONE: Multiply the foundation amount by the school corporation's current ADM. STEP TWO: Multiply the school corporation's complexity index by: (A) for the state fiscal year beginning July 1, 2025, four thousand one dollars ($4,001); and (B) for the state fiscal year beginning July 1, 2026, four thousand fifteen dollars ($4,015). STEP THREE: Multiply the STEP TWO amount by the school corporation's current ADM. STEP FOUR: Determine the sum of the STEP ONE amount and the STEP THREE amount.

**Fact:** Virtual students get 85 percent of the foundation amount

> STEP FOUR: Determine the result of: (A) the STEP ONE amount; multiplied by (B) eighty-five percent (85%) of the foundation amount.

### A6. IC 20-43-13-4: complexity index (two versions)

- Type: statute
- Issuing body: Indiana General Assembly
- Date: version effective until 7-1-2027; version effective 7-1-2027
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-13-1, -4(a) to (d)
- File: m-ic20-2026.txt
- Note: The later version (amended by P.L.151-2026, SEC.17) takes effect July 1, 2027, the day after article 43 expires. Its change concerns innovation network charter schools that contract with more than one school corporation (IC 20-25.7-5-2.5).

**Fact:** Applies to all school corporations including virtual charters

> This chapter applies to all school corporations, including virtual charter schools.

**Fact:** Note on the current version

> Note: This version of section effective until 7-1-2027.

**Fact:** Index: share of students receiving SNAP, TANF or foster care services as of October 2024

> the complexity index is the percentage of the school corporation's students who were receiving Supplemental Nutrition Assistance Program (SNAP) benefits, Temporary Assistance for Needy Families (TANF) benefits, or foster care services as of October 1 in the school year ending in the later of: (1) 2025; or (2) the first year of operation of the school corporation.

**Fact:** Conversion charter school uses the sponsor's percentage

> For a conversion charter school, the percentage determined under this section is the percentage of the sponsor school corporation.

**Fact:** Innovation network rule: each such school gets the greater of the two percentages

> STEP SEVEN: For each participating innovation network charter school, determine the greater of: (A) the result of STEP THREE; or (B) the result of STEP SIX.

**Fact:** Innovation network rule: final division

> STEP ELEVEN: Divide the STEP NINE result by the STEP TEN result.

**Fact:** Effective date of the later version

> Note: This version of section effective 7-1-2027.

### A7. IC 20-43-7: special education grant

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code (rates amended by P.L.213-2025)
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-7-1, -6, -9
- File: m-ic20-2026.txt
- Note: Count is December 1 of the preceding state fiscal year, with a February true-up.

**Fact:** Separate grant based on the December 1 count

> In addition to the amount a school corporation is entitled to receive in basic tuition support, each school corporation is entitled to receive a grant for special education programs for the state fiscal year. Subject to subsections (b) and (c), the amount of the special education grant is based on the count of eligible pupils enrolled in special education programs on December 1 of the preceding state fiscal year

**Fact:** All seven FY 2026 and FY 2027 rates

> A school corporation's special education grant for a state fiscal year is equal to the sum of the following: (1) The nonduplicated count of pupils in programs for severe disabilities level one (1), including multiple disabilities, orthopedic impairment, emotional disability requiring full-time placement, severe intellectual disability, autism spectrum disorders, and traumatic brain injury, multiplied by the following: (A) Eleven thousand five hundred ninety-two dollars ($11,592) for the state fiscal year beginning July 1, 2025. (B) Eleven thousand six hundred thirty-four dollars ($11,634) for the state fiscal year beginning July 1, 2026. (2) The nonduplicated count of pupils in programs for severe disabilities level two (2), including blind or low vision, deaf or hard of hearing, and deaf and blind, multiplied by the following: (A) Eleven thousand five hundred ninety-two dollars ($11,592) for the state fiscal year beginning July 1, 2025. (B) Eleven thousand six hundred thirty-four dollars ($11,634) for the state fiscal year beginning July 1, 2026. (3) The nonduplicated count of pupils in programs of mild and moderate disabilities level one (1), including specific learning disability, developmental delay, and other health impairment, multiplied by the following: (A) Two thousand nine hundred thirteen dollars ($2,913) for the state fiscal year beginning July 1, 2025. (B) Two thousand nine hundred twenty-four dollars ($2,924) for the state fiscal year beginning July 1, 2026. (4) The nonduplicated count of pupils in programs for mild and moderate disabilities level two (2), including emotional disability not requiring full-time placement, mild intellectual disability, and moderate intellectual disability, multiplied by the following: (A) Two thousand nine hundred thirteen dollars ($2,913) for the state fiscal year beginning July 1, 2025. (B) Two thousand nine hundred twenty-four dollars ($2,924) for the state fiscal year beginning July 1, 2026. (5) The duplicated count of pupils in programs for communication disorders multiplied by the following: (A) Five hundred forty-eight dollars ($548) for the state fiscal year beginning July 1, 2025. (B) Five hundred fifty dollars ($550) for the state fiscal year beginning July 1, 2026. (6) The cumulative count of pupils in homebound programs multiplied by the following: (A) Five hundred forty-eight dollars ($548) for the state fiscal year beginning July 1, 2025. (B) Five hundred fifty dollars ($550) for the state fiscal year beginning July 1, 2026. (7) The nonduplicated count of pupils in special preschool education programs multiplied by the following: (A) Three thousand seven hundred ninety-eight dollars ($3,798) for the state fiscal year beginning July 1, 2025. (B) Three thousand eight hundred twelve dollars ($3,812) for the state fiscal year beginning July 1, 2026.

**Fact:** Part must be spent on students parents placed in nonpublic schools

> Each calendar year, a school corporation shall expend part of the school corporation's state special education grant on the provision of special education and related services to parentally placed nonpublic school students with disabilities.

### A8. IC 20-43-8: career and technical education grants

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code (P.L.213-2025 and P.L.159-2026)
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-8-4, -15(b), -15.5
- File: m-ic20-2026.txt
- Note: 2026 acts in this chapter: P.L.23-2026 (7.5, 13), P.L.74-2026 and P.L.159-2026 (two versions of 7.5), P.L.159-2026 (10, 15, 16). P.L.159-2026 moves program designation from the department of workforce development to the commission for higher education.

**Fact:** Grant is the sum of the enrollment grant and the credential completion grant

> For state fiscal years beginning after June 30, 2023, the amount of the grant is the sum of: (1) the aggregate amount determined under section 15 of this chapter; plus (2) the amount determined for the school corporation under section 15.5 of this chapter.

**Fact:** FY 2027 enrollment grant rates, per credit hour and per pupil

> (b) This subsection applies to state fiscal years beginning after June 30, 2026. A school corporation's career and technical education enrollment grant for a state fiscal year is the sum of the amounts determined under the following STEPS: STEP ONE: Determine for each career and technical education program provided by the school corporation: (A) the number of credit hours of the program (one (1) credit, two (2) credits, or three (3) credits); multiplied by (B) the number of pupils enrolled in the program; multiplied by (C) the following applicable amount: (i) Seven hundred twelve dollars ($712) for a career and technical education program designated by the commission for higher education as a high value level 1 program under section 7.5 of this chapter. (ii) One thousand sixty-nine dollars ($1,069) for a career and technical education program designated by the commission for higher education as a high value level 2 program under section 7.5 of this chapter. (iii) Three hundred ninety-nine dollars ($399) for a career and technical education program designated by the commission for higher education as a moderate value level 1 program under section 7.5 of this chapter. (iv) Five hundred ninety-nine dollars ($599) for a career and technical education program designated by the commission for higher education as a moderate value level 2 program under section 7.5 of this chapter. (v) Two hundred dollars ($200) for a career and technical education program designated by the commission for higher education as a less than moderate value level 1 program under section 7.5 of this chapter. (vi) Two hundred ninety-nine dollars ($299) for a career and technical education program designated by the commission for higher education as a less than moderate value level 2 program under section 7.5 of this chapter. STEP TWO: Determine the number of pupils enrolled in an apprenticeship program or a work based learning program designated under section 7.5 of this chapter multiplied by four hundred ninety-nine dollars ($499). STEP THREE: Determine the number of pupils enrolled in an introductory program designated under section 7.5 of this chapter multiplied by Two hundred ninety-nine dollars ($299). STEP FOUR: Determine the number of pupils enrolled in a planning for college and career course under section 7.5 of this chapter at the school corporation that is approved by the commission for higher education multiplied by one hundred fifty dollars ($150). STEP FIVE: Determine the number of pupils who travel from the school in which they are currently enrolled to another school to participate in a career and technical education program in which pupils from multiple schools are served at a common location multiplied by one hundred fifty dollars ($150).

**Fact:** Credential completion grant FY 2027

> (2) for the state fiscal year beginning July 1, 2026, and ending June 30, 2027, four hundred ninety-nine dollars ($499);

**Fact:** Credential completion grants capped at $5,000,000

> The total amount of grants that may be awarded in a state fiscal year under this section may not exceed five million dollars ($5,000,000).

### A9. IC 20-43-10-4 and 20-43-10.5: non-English speaking program and academic performance grants

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code (P.L.213-2025)
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-10-4(b); IC 20-43-10.5-1 to -4
- File: m-ic20-2026.txt
- Note: No 2026 act in either.

**Fact:** Non-English speaking program, two rates by proficiency level

> (b) Subject to subsection (c), for state fiscal years beginning after June 30, 2023, the grant amount is determined under the last STEP of the following formula: STEP ONE: Determine the number of students: (A) who score at level one (1) or level two (2) on the WIDA Consortium ACCESS assessment; or (B) who are English language learners with severe special needs that require a different assessment than the assessment described in clause (A) to assess English proficiency. STEP TWO: Multiply the STEP ONE result by: (A) five hundred forty-seven dollars ($547) for the state fiscal year beginning July 1, 2025; and (B) five hundred forty-nine dollars ($549) for the state fiscal year beginning July 1, 2026. STEP THREE: Determine the number of students: (A) who score at level three (3) or level four (4) on the WIDA Consortium ACCESS assessment; or (B) who score at level five (5) or higher on the Tier A form of the WIDA Consortium ACCESS assessment. STEP FOUR: Multiply the STEP THREE result by: (A) three hundred eighty-two dollars ($382) for the state fiscal year beginning July 1, 2025; and (B) three hundred eighty-three dollars ($383) for the state fiscal year beginning July 1, 2026. STEP FIVE: Determine the sum of the STEP TWO amount and the STEP FOUR amount.

**Fact:** FY 2027 academic performance grant: larger of two totals per student

> (c) This subsection applies to the state fiscal year beginning July 1, 2026. The amount of a school corporation's grant for a state fiscal year is equal to the result under the following formula: STEP ONE: Determine the aggregate of each of the single largest amounts determined for each student under: (A) section 2 of this chapter; (B) section 3 of this chapter; (C) section 4(a)(2) of this chapter; or (D) section 4(a)(3) of this chapter. STEP TWO: Determine the aggregate of the amounts determined for each student under: (A) section 4(a)(4) of this chapter; (B) section 4(a)(5) of this chapter; or (C) section 4(a)(6) of this chapter. STEP THREE: Determine the aggregate of the larger of the amounts determined under STEP ONE or STEP TWO for each student.

**Fact:** Early graduation FY 2027

> (B) for the state fiscal year beginning July 1, 2026, and ending June 30, 2027, one thousand four hundred ninety-seven dollars ($1,497).

**Fact:** Academic and technical honors rates

> (b) The amount of a school corporation's grant under this section based on a particular eligible pupil is equal to: (1) in the case of an eligible pupil described in subsection (a)(1) or (a)(2): (A) for the state fiscal year beginning July 1, 2025, and ending June 30, 2026, one thousand four hundred ninety-one dollars ($1,491); and (B) for the state fiscal year beginning July 1, 2026, and ending June 30, 2027, one thousand four hundred ninety-seven dollars ($1,497); and (2) in the case of an eligible pupil described in subsection (a)(3) or (a)(4): (A) for the state fiscal year beginning July 1, 2025, and ending June 30, 2026, one thousand ninety-four dollars ($1,094); and (B) for the state fiscal year beginning July 1, 2026, and ending June 30, 2027, one thousand ninety-eight dollars ($1,098).

**Fact:** Associate degree and honors plus seals

> two thousand four hundred ninety-five dollars ($2,495). (4) Each student who: (A) was enrolled in the school corporation in the previous state fiscal year; and (B) successfully completed requirements for an honors employment plus seal. The amount of a school corporation's grant based on a student under this subdivision is equal to two thousand four hundred ninety-five dollars ($2,495) for the state fiscal year beginning July 1, 2026, and ending June 30, 2027. (5) Each student who: (A) was enrolled in the school corporation in the previous state fiscal year; and (B) successfully completed requirements for an honors enrollment plus seal. The amount of a school corporation's grant based on a student under this subdivision is equal to two thousand four hundred ninety-five dollars ($2,495) for the state fiscal year beginning July 1, 2026, and ending June 30, 2027. (6) Each student who: (A) was enrolled in the school corporation in the previous state fiscal year; and (B) successfully completed requirements for an honors enlistment plus seal. The amount of a school corporation's grant based on a student under this subdivision is equal to eight hundred seventy-three dollars ($873) for the state fiscal year beginning July 1, 2026, and ending June 30, 2027.

### A10. IC 20-43-16: teacher appreciation grant

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code (added by P.L.213-2025; section 5 amended by P.L.159-2026)
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-16-4, -8
- File: m-ic20-2026.txt
- Note: Paid from its own appropriation, not listed among the tuition support purposes in IC 20-43-2-3.

**Fact:** No more than 20 percent of certified teachers

> (2) Identify not more than twenty percent (20%) of certified teachers as eligible grant recipients annually

**Fact:** Stipend amounts

> (1) For a teacher who receives a stipend for a recognition designation, three thousand five hundred dollars ($3,500). (2) For a teacher who receives a stipend for an exemplary designation, five thousand dollars ($5,000). (3) For a teacher who receives a stipend for an exemplary plus designation, seven thousand five hundred dollars ($7,500).

### A11. House Enrolled Act 1001 of 2025 (budget act), P.L.213-2025: school appropriations

- Type: public act
- Issuing body: Indiana General Assembly (State Budget Agency copy)
- Date: 2025
- URL: https://www.in.gov/dA/bfa314bcf8/HB1001_CCR_v4.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: section 9 (appropriations), pages 62 to 65; SECTION 185
- File: m-hea1001-2025.txt
- Note: Columns are FY 2025-2026, then FY 2026-2027. Code sections later in this text run struck and new words together; only appropriations and the repeal headings are quoted from it.

**Fact:** Tuition support appropriation, FY 2026 and FY 2027

> Total Operating Expense 9,370,000,000 9,650,000,000

**Fact:** Teacher appreciation grants; proportional reduction

> TEACHER APPRECIATION GRANTS Total Operating Expense 35,625,000 35,625,000 It is the intent of the general assembly that the above appropriations shall be the total allowable state expenditure for the program. If disbursements are anticipated to exceed the total appropriation for a state fiscal year, the department of education shall reduce the distributions proportionately.

**Fact:** Summer school

> DISTRIBUTION FOR SUMMER SCHOOL Total Operating Expense 17,442,000 17,442,000 It is the intent of the general assembly that the above appropriations shall be the total allowable state expenditure for the program. Therefore, if the expected disbursements are anticipated to exceed the total appropriation for that state fiscal year, then the department of education shall reduce the distributions proportionately.

**Fact:** Adult learners

> DISTRIBUTION FOR ADULT LEARNERS Total Operating Expense 49,512,500 49,512,500

**Fact:** Charter and innovation network school grant program

> CHARTER AND INNOVATION NETWORK SCHOOL GRANT PROGRAM Total Operating Expense 52,600,000 52,600,000 Augmentation allowed.

**Fact:** High ability (gifted and talented)

> GIFTED AND TALENTED EDUCATION PROGRAM Total Operating Expense 15,000,000 15,000,000

**Fact:** Non-English speaking, outside tuition support, for listed institutions only

> NON-ENGLISH SPEAKING PROGRAM Total Operating Expense 190,000 190,000 The above appropriations shall be distributed to the department of correction, the Indiana school for the blind and visually impaired, the Indiana school for the deaf, the Excel Centers for Adult Learners, the Christel House DORS Centers, and the Gary Middle College charter schools to support non-English speaking programs. Funds may only be used to educate students who are less than twenty-three (23) years of age.

**Fact:** Special education (S-5) and auditory-verbal program

> SPECIAL EDUCATION (S-5) (IC 20-35-6-2) Total Operating Expense 29,070,000 29,070,000 AUDITORY-VERBAL ACCELERATED EDUCATION PROGRAM (IC 20-35-13) Total Operating Expense 1,900,000 1,900,000

**Fact:** Safety: office, secured school grants and fund

> OFFICE OF SCHOOL SAFETY Total Operating Expense 1,000,000 1,000,000 INDIANA SECURED SCHOOL SAFETY Total Operating Expense 27,100,000 27,100,000 Indiana Secured School Fund (IC 10-21-1-2) Total Operating Expense 400,000 400,000 Augmentation allowed from the Indiana secured school fund. Of the above appropriations, the department shall make $400,000 available each fiscal year to provide grants to school corporations, charter schools, and accredited nonpublic schools for bullying prevention programs. Of the above appropriations, the department shall make $1,000,000 available each fiscal year to provide grants to school corporations, charter schools, and accredited nonpublic schools to implement a student and parent support services plan.

**Fact:** ESA and CSA in FY 2027, under the Department of Education

> CAREER SCHOLARSHIP ACCOUNT PROGRAM (IC 20-51.4) Total Operating Expense 0 10,000,000 The department shall use the above appropriation to deposit $5,000 into each eligible career scholarship participant's career scholarship account each fiscal year. INDIANA EDUCATION SCHOLARSHIP ACCOUNT PROGRAM (IC 20-51.4) Total Operating Expense 0 10,000,000

**Fact:** ESA and CSA in FY 2026, under the Treasurer of State

> CAREER SCHOLARSHIP ACCOUNTS Total Operating Expense 10,000,000 0 The treasurer of state shall use the above appropriation to deposit $5,000 into each eligible career scholarship participant's career scholarship account each fiscal HEA 1001 — CC 1 FY 2025-2026 FY 2026-2027 Biennial Appropriation Appropriation Appropriation year. INDIANA EDUCATION SCHOLARSHIP ACCOUNT PROGRAM (IC 20-51.4) Total Operating Expense 10,000,000 0

**Fact:** Teachers retirement distribution (pre-1996 account)

> TEACHERS' RETIREMENT FUND DISTRIBUTION Total Operating Expense 1,066,300,000 1,066,300,000 Augmentation allowed. If the amount required under the pre-1996 account of the teachers' retirement fund for actual benefits for the Post Retirement Pension Increases that are funded on a "pay as you go" basis plus the base benefits under the pre-1996 account of the teachers' retirement fund is: (1) greater than the above appropriations for a year, after notice to the governor and the budget agency of the deficiency, the above appropriation for the year shall be augmented from the state general fund.

**Fact:** Curricular materials fund repealed July 1, 2025

> SECTION 184. IC 20-40-22 IS REPEALED [EFFECTIVE JULY 1, 2025].

### A12. List of Appropriations, 2025-2027 as-passed budget, Education

- Type: agency document
- Issuing body: Indiana State Budget Agency
- Date: 2025
- URL: https://www.in.gov/dA/66d63ee3ec/58-ED-2025.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: pages VII-12 and VII-13
- File: a-sba-ed.txt
- Note: A clean table of the Department of Education lines (FY 2025-2026, FY 2026-2027). Appropriated, not spent.

**Fact:** Main school lines

> 14930-700 Distribution for Tuition Support General Fund 9,370,000,000 9,650,000,000 14530-700 Teachers' Social Security and Retirement Distribution General Fund 1,894,521 1,894,521 11100-700 Non-English Speaking Program General Fund 190,000 190,000 13092-700 Teacher Appreciation Grants General Fund 35,625,000 35,625,000 13157-700 Charter and Innovation Network School Grant Program General Fund 52,600,000 52,600,000 13846-700 Senator David C. Ford Educational Technology Program General Fund 3,000,000 3,000,000 13980-700 Gifted and Talented Education Program General Fund 15,000,000 15,000,000 15040-700 Distribution for Summer School General Fund 17,442,000 17,442,000 15120-700 National School Lunch Program General Fund 5,108,582 5,108,582

**Fact:** ESA and CSA lines

> 12513-700 Career Scholarship Accounts General Fund 0 10,000,000 12514-700 Indiana Education Scholarship Account Program General Fund 0 10,000,000

### A13. FY26 Spending Plans and Strategic Spending Reduction Plans memo

- Type: agency document
- Issuing body: Indiana State Budget Agency
- Date: 2025
- URL: https://www.in.gov/dA/c913c909ff/FY26-Spending-Plans-and-Strategic-Spending-Reduction-Plans.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: section I.A
- File: a-sba-fy26-reductions.txt
- Note: Caution on "appropriated" figures: a reserve was to be withheld from agency operating appropriations. Its appendix A list was not checked, so no statement is made here about any school line.

**Fact:** 5 percent reserve on operating appropriations

> For FY26 and FY27, reserves requirements will be established and applied in accordance with IC 4-13-2-30, as added by P.L.213-2025, SEC. 53. Under the provisions of the new law, the Budget Director is required to withhold not less than 5% from each appropriation made to a state agency that is predominantly used, as determined by the budget director, for salaries and other wages or agencies’ general operating expenses.

### A14. Indiana K-12 State Tuition Support Annual Report, FY 2019

- Type: agency document
- Issuing body: Indiana Department of Education (IDOE)
- Date: FY 2019
- URL: https://www.in.gov/doe/files/tuition-support-report-fy2019-entire-final.pdf
- Accessed: 2026-12-29
- Pinpoint: "Recent History"; Tables 2 to 5
- File: a-doe-ts19.txt

**Fact:** The local share ended: before calendar year 2009 there was a state portion and a local property tax portion

> Prior to calendar year 2009, State Tuition Support for every school corporation was divided into a state portion and a local portion, with the local portion being funded by property taxes and the state portion being funded by the state general fund. School corporations that had a higher assessed value raised the majority of tuition support funds through property tax dollars with less financial support from the state while school corporations with a lower assessed value received greater financial support funding from the state and less funds raised through local property taxes. However, school corporations can still raise operating funds through a referendum process.

**Fact:** Federal stimulus in FY 2009 and 2010

> In fiscal years 2009 and 2010, federal ARRA Stimulus funding supplemented State Tuition Support.

**Fact:** Full-day kindergarten and special education preschool moved into the formula

> Special education preschool was included in the school formula beginning in calendar year 2009. Prior to 2009, special education preschool was funded by a mixture of a state appropriation and local property taxes. The full day kindergarten grant was included as part of the school funding formula rather than as a separate appropriation beginning in fiscal year 2014 and later rolled into the Basic Grant.

**Fact:** Appropriations FY 2014 to FY 2019

> Table 2: State Tuition Support Appropriations FY2014 FY2015 FY2016 FY2017 FY2018 FY2019 $6,622,800,000 $6,691,600,000 $6,820,300,000 $6,980,500,000 $7,041,000,000 $7,160,000,000

**Fact:** Foundation amounts FY 2014 to FY 2019

> Table 3: Foundation Amounts FY2014 FY2015 FY2016 FY2017 FY2018 FY2019 $4,569 $4,587 $4,967 $5,088 $5,273 $5,352

**Fact:** Transition to foundation, FY 2014 to FY 2017

> The Basic Grant for fiscal year 2014 to fiscal year 2017 was comprised of a base amount per student, which consisted of the foundation amount plus a transition to foundation amount.

**Fact:** Low-income measure: free or reduced lunch (FY 2014), free textbooks (FY 2015)

> In fiscal year 2014, additional funding was based on the school corporation percentages of students who qualified for a free or reduced lunch in fiscal year 2013, with an additional augmentation for those school corporations with a percentage of at least 33%. In fiscal year 2015, complexity funding was based on the percentage of students eligible for free textbooks in fiscal year 2014, with an additional augmentation for those school corporations with a percentage of at least 25 percent.

**Fact:** From FY 2016: SNAP, TANF, foster care; multipliers FY 2016 to FY 2019

> The calculation results were multiplied by $3,489 to determine the fiscal year 2016 complexity grant and by $3,539 to determine the fiscal year 2017 through 2019 complexity grant.

### A15. Tuition Support Annual Report, FY 2022

- Type: agency document
- Issuing body: IDOE
- Date: FY 2022
- URL: https://www.in.gov/doe/files/2022-Tuition-Support-Report-FY-2022-FINAL-with-Appendices.pdf
- Accessed: 2026-12-29
- Pinpoint: Table 10 (complexity multipliers)
- File: a-doe-ts22.txt

**Fact:** Complexity multipliers FY 2018 to FY 2022

> FY 18 Complexity Formula $3,539.00 FY 19 Complexity Formula $3,539.00 FY 20 Complexity Formula $3,650.00 FY 21 Complexity Formula $3,675.00 FY 22 Complexity Formula $3,775.00

### A16. Tuition Support Annual Report, FY 2023

- Type: agency document
- Issuing body: IDOE
- Date: FY 2023
- URL: https://www.in.gov/doe/files/2023-Tuition-Support-Report.pdf
- Accessed: 2026-12-29
- Pinpoint: Tables 1, 2 and 5; complexity component
- File: a-doe-ts23.txt
- Note: Table 5 heading is garbled in the text extraction; its amounts run FY 2019 to FY 2023.

**Fact:** Appropriations FY 2019 to FY 2023

> Table 1: State Tuition Support Appropriations FY2019 FY2020 FY2021 FY2022 FY2023 $7,160,000,000 $7,331,500,000 $7,514,400,000 $7,860,000,000 $8,200,000,000

**Fact:** Actual distributions FY 2019 to FY 2023

> Basic Grant $5,495,779,930 $6,358,491,289 $6,395,545,727 $6,707,868,014 $6,934,365,977 Honors Diploma Grant $29,412,400 $30,320,900 $30,644,800 $29,154,700 $29,143,700 Special Education Grant $582,207,430 $595,303,817 $589,529,564 $622,804,726 $703,736,686 Career and Technical Grant $120,936,610 $137,601,790 $133,134,060 $168,118,070 $179,211,060 Complexity Grant $763,399,098 Component within Basic Grant Subtotal: State Tuition Support $6,991,735,468 $7,121,717,796 $7,148,854,151 $7,527,945,510 $7,846,457,423 Choice Scholarships $161,445,100 $172,776,490 $170,685,144 $241,371,212 $311,814,032 Mitch Daniels Early Graduation Scholarship $1,048,000 $1,360,000 $1,044,000 $772,000 $656,000 Grand Total $7,154,228,568 $7,295,854,286 $7,320,583,295 $7,770,088,721 $8,158,927,455

**Fact:** Foundation amounts FY 2019 to FY 2023

> $5,352 $5,548 $5,703 $5,995 $6,235

**Fact:** Low-income measures have varied

> Historically, complexity funding has been determined by a range of demographic characteristics including but not limited to the percentage of students enrolled in and attending a school corporation who receive free or reduced priced lunch benefits, curricular material assistance, or who live below the federal poverty level.

**Fact:** Virtual 85 percent from FY 2020

> Beginning in fiscal year 2020, all school corporations received the full foundation amount for each nonvirtual student while receiving 85 percent of the foundation amount for each virtual student.

**Fact:** Complexity became part of the basic grant in FY 2020

> Also beginning in fiscal year 2020, the Complexity Grant was removed as a part of State Tuition Support.

### A17. Tuition Support Annual Report, FY 2025

- Type: agency document
- Issuing body: IDOE
- Date: FY 2025
- URL: https://www.in.gov/doe/school-operations/finance/files/tuition-support-report-fy2025.pdf
- Accessed: 2026-12-29
- Pinpoint: Tables 1, 2, 7 and foundation table
- File: a-doe-ts25.txt

**Fact:** Appropriations FY 2023 to FY 2025

> $8,200,000,000 $8,840,000,000 $9,030,000,000

**Fact:** Foundation amounts FY 2023 to FY 2025

> $6,235 $6,590 $6,681

**Fact:** Multipliers FY 2023 to FY 2025

> FY 23 Complexity Formula $3,775.00 FY 24 Complexity Formula $3,983.00 FY 25 Complexity Formula $4,024.00

### A18. Tuition Support Annual Report, FY 2026

- Type: agency document
- Issuing body: IDOE
- Date: FY 2026
- URL: https://www.in.gov/doe/school-operations/finance/files/tuition-support-report-fy2026.pdf
- Accessed: 2026-12-29
- Pinpoint: pages 3 to 18; appendices A, D, E
- File: m-doe-ts26.txt

**Fact:** Three programs share the appropriation

> The State Tuition Support appropriation supports three different programs: 1) State Tuition Support 2) Choice Scholarship program 3) The Mitch Daniels Early Graduation Scholarship program

**Fact:** Appropriations FY 2024 to FY 2026

> $8,840,000,000 $9,030,000,000 $9,370,000,000

**Fact:** Actual distributions FY 2024 to FY 2026, with choice and early graduation

> Basic Grant $7,292,244,947 $7,384,689,785 $7,543,734,063 Academic Performance Grant $57,247,840 $43,906,440 $46,761,839 Special Education Grant $766,507,555 $840,390,835 $866,986,446 Career and Technical Grant $195,978,505 $218,339,785 $226,339,056 Non-English Speaking Program Grant $39,869,996 $44,929,594 $44,552,599 Subtotal: State Tuition Support $8,351,848,843 $8,532,256,439 $8,728,374,003 Choice Scholarships $439,051,454 $497,195,861 $543,375,086 Mitch Daniels Early Graduation Scholarship $-387,9601 $624,000 $756,080 Grand Total $8,790,512,337 $9,030,076,3002 $9,272,505,169

**Fact:** Footnotes: negative early graduation figure; FY 2025 not exceeded

> 1 This amount was negative due to a reconciliation of prior years. 2 Due to current year choice refunds and other current year adjustments, the fiscal year 2025 appropriation was not actually exceeded.

**Fact:** Funds go to the Education Fund

> State Tuition Support currently distributes funds from five grants: the Basic Grant, the Academic Performance Grant, the Special Education Grant, the Career and Technical Education Grant, and the Non-English Speaking Grant. School Corporations deposit the State Tuition Support grants into their Education Fund.

**Fact:** Foundation FY 2024 to FY 2026

> Table 6: Foundation Amounts FY2024 FY2025 FY2026 $6,590 $6,681 $6,967

**Fact:** Complexity multipliers FY 2024 to FY 2026

> FY 24 Complexity Formula $3,983.00 FY 25 Complexity Formula $4,024.00 FY 26 Complexity Formula $4,001.00

**Fact:** October 1 count from FY 2024, February 1 count

> Beginning in fiscal year 2024, the first count date moved from the second Friday after Labor Day in September to October 1 or the next business day, as established by the State Board of Education and reflected in the Board’s rule which can be found in 511 IAC 1-3-1. This count day is referred to as the “fall” count. The second ADM count is taken on February 1 or the next business day and is referred to as the “spring” count.

**Fact:** Statewide ADM FY 2024 to FY 2026

> School Corporation Fall ADM 1,005,844 1,006,476 995,354 School Corporation Spring ADM 1,001,913 1,001,232 987,909 School Corporation Average ADM 1,003,878 1,003,854 991,632

**Fact:** Students by school type

> Virtual 7,418 8,334 8,952 Charter 30,437 30,857 30,588 Traditional 966,024 964,663 952,092

**Fact:** Basic grant by school type FY 2026: 376 recipients, 82 charter, 4 virtual

> Traditional Public 290 $7,228,495,955 Charter 82 $254,411,888 Virtual Charter 4 $60,826,220 Total 376 $7,543,734,063

**Fact:** Innovation network money passes through the district

> State Tuition Support funding for the innovation network schools and the innovation network charter schools is distributed to the associated traditional public school corporations who then distributes the funding. Likewise, the students for these schools are incorporated into the funding formula for the traditional public school corporation that is distributing their funds for all but two of the innovation network charter schools.

**Fact:** Reconciliation dates FY 2026

> For fiscal year 2026, IDOE recalculated and reconciled Basic and Complexity related funding in November and April, special education funding in February, Career and Technical Education and Non-English Speaking Program grants in December, and Academic Performance grant funding in January.

**Fact:** Data source of the report

> Data used in this report was pulled from the State Aid Application Center.

**Atlas table of yearly figures** (stage: foundation and multiplier enacted in statute for each year; appropriation appropriated). Sources: A14 (ts19), A15 (ts22), A16 (ts23), A17 (ts25), A18 (ts26), A5 and A11 (code and act).

| FY | Foundation | Complexity multiplier | Tuition support appropriation | Source |
|---|---|---|---|---|
| 2014 | $4,569 | free/reduced lunch measure | $6,622,800,000 | A14 |
| 2015 | $4,587 | free textbook measure | $6,691,600,000 | A14 |
| 2016 | $4,967 | $3,489 | $6,820,300,000 | A14 |
| 2017 | $5,088 | $3,539 | $6,980,500,000 | A14 |
| 2018 | $5,273 | $3,539 | $7,041,000,000 | A14, A15 |
| 2019 | $5,352 | $3,539 | $7,160,000,000 | A14, A15, A16 |
| 2020 | $5,548 | $3,650 | $7,331,500,000 | A15, A16 |
| 2021 | $5,703 | $3,675 | $7,514,400,000 | A15, A16 |
| 2022 | $5,995 | $3,775 | $7,860,000,000 | A15, A16 |
| 2023 | $6,235 | $3,775 | $8,200,000,000 | A16, A17 |
| 2024 | $6,590 | $3,983 | $8,840,000,000 | A17, A18 |
| 2025 | $6,681 | $4,024 | $9,030,000,000 | A17, A18 |
| 2026 | $6,967 | $4,001 | $9,370,000,000 | A18, A5, A11 |
| 2027 | $7,071 | $4,015 | $9,650,000,000 | A5, A11 |

The appropriations for FY 2020 to FY 2022 are read from the FY 2023 report's Table 1 (FY2019 to FY2023 columns in order). FY 2010 to FY 2013 were not found.

### A19. IC 20-51 and 20-51-4: Choice Scholarships

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-51-1-4.3, -4.7; IC 20-51-4-2, -4, -5, -6, -7
- File: m-ic20-2026.txt
- Note: 2026 acts here: P.L.159-2026 (4.3 effective date; 4-5.5), P.L.23-2026 (1-4.7; 4-12).

**Fact:** Revisor note: effective date moved to May 1, 2026

> Revisor's Note: P.L.159-2026, SEC.31 changed the effective date of IC 20-51-1-4.3, as amended by P.L.213-2025, SEC.199, to May 1, 2026.

**Fact:** Who is eligible now: residency and age only

> "Eligible choice scholarship student" refers to an individual who: (1) has legal settlement in Indiana; and (2) is at least five (5) years of age and less than twenty-two (22) years of age on October 1 of the applicable school year.

**Fact:** Amount: lesser of tuition and fees or 90 percent

> The amount an eligible choice scholarship student is entitled to receive under this chapter for a school year is equal to the following: (1) The lesser of the following: (A) The sum of the tuition and fees required for enrollment or attendance of the eligible choice scholarship student at the eligible school selected by the eligible choice scholarship student for a school year that the eligible choice scholarship student (or the parent of the eligible choice scholarship student) would otherwise be obligated to pay to the eligible school. (B) For the state fiscal year beginning July 1, 2021, and each state fiscal year thereafter, an amount equal to ninety percent (90%) of the state tuition support amount determined under section 5 of this chapter.

**Fact:** Plus the special education amount when the school provides the services

> (2) In addition to the amount described in subdivision (1), if the eligible choice scholarship student has been identified as eligible for special education services under IC 20-35 and the eligible school provides the necessary special education or related services to the eligible choice scholarship student, any amount that a school corporation would receive under IC 20-43-7 for the eligible choice scholarship student if the eligible choice scholarship student attended the school corporation.

**Fact:** The 90 percent base: per-student basic support and honors grant of the home district

> STEP TWO: Determine the amount of state tuition support that the school corporation identified under STEP ONE is eligible to receive under IC 20-43 for the state fiscal year in which the current school year begins, including the basic tuition support amount made under IC 20-43-6 and the amount determined under IC 20-43-10.5-3. However, the amount does not include amounts provided for special education grants under IC 20-43-7, career and technical education grants under IC 20-43-8, non-English speaking program grants under IC 20-43-10, or amounts determined under IC 20-43-10.5-2 or IC 20-43-10.5-4. STEP THREE: Determine the result of: (A) the STEP TWO amount; divided by (B) the current ADM (as defined in IC 20-43-1-10) for the school corporation identified under STEP ONE

**Fact:** No choice scholarship with an ESA grant the same year

> (b) An eligible choice scholarship student is not entitled to a choice scholarship under this chapter for a particular year if the eligible choice scholarship student receives an annual grant amount under IC 20-51.4-4-2 under the Indiana education scholarship account program for the same school year.

**Fact:** Charter schools are not eligible schools

> (6) is not a charter school or the school corporation in which an eligible choice scholarship student has legal settlement under IC 20-26-11; and

### A20. HEA 1001-2025, SECTION 199 (as enacted)

- Type: public act
- Issuing body: Indiana General Assembly
- Date: 2025
- URL: https://www.in.gov/dA/bfa314bcf8/HB1001_CCR_v4.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: SECTION 199
- File: m-hea1001-2025.txt
- Note: The struck income limit (400 percent) runs into the retained text. The June 29, 2026 date was later changed to May 1, 2026 (A19).

**Fact:** Original effective date, with the removed income limit

> SECTION 199. IC 20-51-1-4.3, AS AMENDED BY P.L.201-2023, SECTION 215, IS AMENDED TO READ AS FOLLOWS [EFFECTIVE JUNE 29, 2026]: Sec. 4.3. "Eligible choice scholarship student" refers to an individual who: (1) has legal settlement in Indiana; and (2) is at least five (5) years of age and less than twenty-two (22) years of age on October 1 of the applicable school year. and (3) is a member of a household with an annual income of not more than four hundred percent (400%) of the amount required for the individual to qualify for the federal free or reduced price lunch program.

### A21. Choice Scholarship Program Report, 2025-2026

- Type: agency document
- Issuing body: IDOE
- Date: 2026
- URL: https://www.in.gov/doe/students/indiana-choice-scholarship-program/2025-2026-annual-choice-scholarship-program-report_final.pdf
- Accessed: 2026-12-29
- Pinpoint: pages 2 to 4, 6, 17 to 19
- File: a-choice-report-2526.txt

**Fact:** Income cap removed

> In May 2025, the income cap was removed from the student eligibility requirements to qualify for a Choice Scholarship award. Beginning July 1, 2026, all students between the ages of five and 22 with legal settlement in Indiana may use a Choice Scholarship to attend their preferred participating Choice Scholarship school.

**Fact:** Students 80,548 in 2025-2026, up from 76,067

> The total number of participating students from 2024-2025 to 2025-2026 increased from 76,067 to 80,548.

**Fact:** 395 schools

> there were 395 participating Choice schools.

**Fact:** Three-year summary: schools, students, share, total qualified awards (not actual payments)

> 2023-2024 357 70,095 6.11% $439,051,453.84 2024-2025 373 76,067 6.56% $497,195,861.37 2025-2026 395 80,548 7.02% $548,012,632.46

**Fact:** Total awarded is not the amount paid

> This is not the actual amount paid, but the total amount awarded for approved student applications.

**Fact:** Share with no record of attending a public school

> 69.5% of total participants had not previously attended an Indiana public school.

**Fact:** How many get 90 percent and how many get their tuition

> There were 19,265 students who received their tuition and fees amount as their Choice Scholarship award because the sum of reported tuition and fees was less than 90% of the per pupil funding at their corporation of legal settlement.

### A22. Indiana Choice Scholarship Program page

- Type: agency document
- Issuing body: IDOE
- Date: current page
- URL: https://www.in.gov/doe/students/indiana-choice-scholarship-program/
- Accessed: 2026-12-29
- Pinpoint: "Student Eligibility"
- File: a-choice-page.txt
- Note: The page's eligibility text is headed with a 2023 date.

**Fact:** Eligibility as the page states it

> Effective June 29, 2023, the following requirements must be satisfied to qualify for a Choice Scholarship award: Student must have legal settlement in Indiana; Student must be at least five (5) years old and less than 22 years old by October 1 of the school year that the student is applying

### A23. IC 20-51.4: education and career scholarship accounts

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-51.4-2-4; 4-1, -2, -4; 4.5-3
- File: m-ic20-2026.txt
- Note: The code names the "department" (of education) as administrator of both funds. The 2025 budget shows the appropriations moving from the Treasurer of State (FY 2026) to the Department of Education (FY 2027), so the transfer ran from the Treasurer to the department, not to the Treasurer.

**Fact:** Who is an eligible ESA student

> "Eligible student" refers to an individual who: (1) has legal settlement in Indiana; (2) is at least five (5) years of age and less than twenty-two (22) years of age on October 1 of the applicable school year; and (3) is a student: (A) with a disability at the time the account is established who requires special education and for whom: (i) an individualized education program; (ii) a service plan developed under 511 IAC 7-34; or (iii) a choice special education plan developed under 511 IAC 7-49; has been developed; or (B) who is a sibling of a student described in clause (A) who has had an ESA account established in the student's name under IC 20-51.4-4-1. (4) meets the annual income qualification requirement for a choice scholarship student under IC 20-51-1.

**Fact:** ESA amount is 90 percent of per-student basic support

> the annual grant amount under section 2 of this chapter for an eligible student equals, subject to subsection (b), ninety percent (90%) of the amount determined

**Fact:** Grant continues until graduation; department deposits quarterly

> The department shall deposit the ESA annual grant amount under this section, in quarterly deposits, into an eligible student's ESA account.

**Fact:** CSA grant: quarterly deposits by the department

> The CSA annual grant amount shall be paid from the CSA program fund. The department shall deposit the CSA annual grant amount under this section, in quarterly deposits

### A24. Education Scholarship Program Estimated Award Amounts, 2026-2027

- Type: agency document
- Issuing body: IDOE
- Date: 2026
- URL: https://www.in.gov/doe/files/2026-2027-ESA-Estimated-Award-Amounts.pdf
- Accessed: 2026-12-29
- Pinpoint: page 1
- File: a-esa-amt.txt
- Note: Estimated, by home district; the table lists every district.

**Fact:** 90 percent of per-student funding; 100 percent of special education funding

> ESA students receive 90% of the per-student state funding based on the student’s school corporation of legal settlement. Students who require special education services receive 100% of special education funding that would have gone to the public or charter school, in accordance with their qualifying service plan.

### A25. School Scholarship Credit page

- Type: agency document
- Issuing body: Indiana Department of Revenue
- Date: as of December 28, 2026
- URL: https://www.in.gov/dor/i-am-a/individual/school-scholarship-credit/
- Accessed: 2026-12-29
- Pinpoint: program cap and awarded credits
- File: a-dor.txt
- Note: IC 6-3.1-30.5 itself is not saved (title 6 extract does not include it).

**Fact:** Credits capped at $18.5 million in FY 2027

> While there are no limits to how much a donor can contribute to a qualified SGO, the entire tax credit program cannot award more than $18.5 million in credits this fiscal year (July 1, 2026 – June 30, 2027).

**Fact:** Awarded so far

> Total amount of credits currently awarded as of December 28, 2026 | $9,899,799.00

### A26. Scholarship Granting Organizations page (state and federal credits)

- Type: agency document
- Issuing body: IDOE
- Date: 2026
- URL: https://www.in.gov/doe/eoq/sgo
- Accessed: 2026-12-29
- Pinpoint: program overview; important dates
- File: a-fsgo.txt

**Fact:** State credit is 50 percent of a donation

> The Indiana School Scholarship Tax Credit program allows individuals and corporations to receive a 50% Indiana state tax credit on qualifying donations to approved SGOs, which fund scholarships for eligible Indiana students in Pre‑K through grade 12.

**Fact:** Indiana elected the federal credit

> on June 8, 2026, the IRS announced that 27 states, including Indiana, have elected to participate in the Federal Scholarship Tax Credit (FSTC) program created under the One Big Beautiful Bill. The Federal Scholarship Tax Credit (FSTC) program allows up to $1,700 for contributions to participating federal SGOs.

**Fact:** Department runs certification and the yearly list

> IDOE will serve as Indiana's operational lead for SGO certification, monitoring, and development of the annual SGO list.

**Fact:** Federal deadline for 2027

> To participate as a federal SGO for the 2027 tax year, qualifying Scholarship Granting Organizations must have applied and been approved by December 15, 2026.

### A27. IC 20-53: state participation in the federal tax credit scholarship program (table of contents only)

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: article 53 heading
- File: m-ic20-2026.txt
- Note: Section text and the enacting act number are not in the saved file.

**Fact:** The article exists

> IC 20-53 ARTICLE 53. STATE PARTICIPATION IN FEDERAL TAX CREDIT SCHOLARSHIP PROGRAM

### A28. Charter and Innovation Network School Grant Program page

- Type: agency document
- Issuing body: Indiana State Board of Education
- Date: current page
- URL: https://www.in.gov/sboe/charter-schools/charter-and-innovation-network-school-grant-program
- Accessed: 2026-12-29
- Pinpoint: program description
- File: a-cing.txt
- Note: The page gives no per-student amount; IC 20-24-13-6, which sets it, is not in the saved code.

**Fact:** Grants to qualifying charter schools under IC 20-24-13

> The Charter and Innovation Network School Grant Program, Indiana Code 20-24-13, provides grants to qualifying charter schools. The program is administered by the State Board of Education.

**Fact:** Based on October ADM estimate, two payments

> For schools that are automatically eligible, the State Board will use the October ADM estimate to determine the grant amount each charter or innovation network school is eligible to receive, and the entire amount will be disbursed in two payments.

### A29. Post Session Report, 2026 regular session

- Type: agency document
- Issuing body: Indiana State Budget Agency
- Date: April 9, 2026
- URL: https://www.in.gov/dA/88a1a3f804/2026-Post-Session-Report.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: surplus statement, note 4; state tuition reserve
- File: m-sba-post26.txt
- Note: Estimated, in millions of dollars.

**Fact:** Charter grant augmented in FY 2026

> Charter and Innovation Network Distributions 2.4 $ - $

**Fact:** State tuition reserve balance estimate

> State Tuition Reserve Starting Balance 706.7 $ 721.7 $ Interest 15.0 15.0 Ending Balance 721.7 $ 736.7 $

### A30. IC 20-25.7-5-2: innovation network charter schools

- Type: statute
- Issuing body: Indiana General Assembly
- Date: two versions (effective until 7-1-2027; effective 7-1-2027)
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.7-5-2(a), (b), (d)
- File: m-ic20-2026.txt
- Note: P.L.151-2026, SEC.6 amends the later version.

**Fact:** District may contract with an organizer

> Sec. 2. (a) The board may enter into an agreement with an organizer to reconstitute an eligible school as a participating innovation network charter school or to establish a participating innovation network charter school at a location selected by the board within the boundary of the school corporation. Notwithstanding IC 20-26-7.1, a participating innovation network charter school may be established within a vacant school building.

**Fact:** District passes on at least 100 percent of the tuition support for those students

> a statement that the school corporation will distribute at least one hundred percent (100%) of state tuition support dollars that the school corporation receives from student enrollment in the participating innovation network charter school in accordance with the school funding formula

**Fact:** Counted as the district's own school for state funding

> the department shall treat the participating innovation network charter school in the same manner as a school operated by the school corporation when calculating the total amount of state funding to be distributed to the school corporation unless subsection (e) applies; and

**Fact:** Administrative fee capped at 1 percent

> the fee may not exceed one percent (1%)

### A31. IC 20-25.3 (Indianapolis public education corporation), added 2026

- Type: statute
- Issuing body: Indiana General Assembly
- Date: P.L.101-2026
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-1-1, -2-6
- File: m-ic20-2026.txt
- Note: Relevant to the Indianapolis example district. Not a consolidation of school corporations.

**Fact:** Purpose

> The Indianapolis public education corporation exists and shall operate for the public purpose of establishing a unified student transportation, school property, and school performance system within the geographic boundaries of the school city that maximizes the efficient use of taxpayer provided resources, respects the decision making of individual public schools and the school city, and creates the best conditions for student learning and success.

### A32. 2026-2027 Indiana School Directory

- Type: agency document
- Issuing body: IDOE
- Date: October 22, 2026
- URL: https://www.in.gov/doe/it/data-center-and-reports/Data-Files/2026-2027-school-directory-2026-10-22.xlsx
- Accessed: 2026-12-29
- Pinpoint: sheet CORP, column CORPORATION_TYPE
- File: a-doe-directory-2627.txt
- Note: Atlas count of the 464 rows: School Corporation 290, Charter 140, Special Education Co-op 11, Education Service Center 9, Vocational Education Co-op 8, State Run 4, University School 2. The 290 matches the report's 290 traditional public corporations (A18). Charter rows are directory entities, not formula recipients (82 charter and 4 virtual in FY 2026, A18). The saved text is an Atlas extract of three columns (personal contact columns left out).

**Fact:** Example district row

> 4710 | School City of Hammond | School Corporation

**Fact:** Example district row

> 4690 | Gary Community School Corp | School Corporation

**Fact:** Example district row

> 3060 | Carmel Clay Schools | School Corporation

**Fact:** Example district row

> 6805 | Randolph Southern School Corp | School Corporation

**Fact:** Example district row

> 5385 | Indianapolis Public Schools | School Corporation

### A33. IC 20-40-2-3 and -4: education fund

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code (section 3 amended by P.L.213-2025)
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- Pinpoint: IC 20-40-2-3, -4
- File: m-ic20-2026.txt
- Note: Atlas: with the curricular materials fund repealed (A11) and no curricular materials appropriation in A12, tuition support in the education fund is what is left to pay for materials. The sections requiring schools to provide materials without charge (IC 20-26-12) are not saved.

**Fact:** Tuition support goes to the education fund

> Distributions of tuition support shall be received in the education fund.

**Fact:** Education fund covers instruction and curricular materials

> shall be used only to pay for expenses: (1) allocated to student instruction and learning under IC 20-42.5; and (2) related to the cost of providing curricular materials.

### A34. Actuarial valuation, Teachers' Retirement Fund Pre-1996 Account, June 30, 2025

- Type: agency document
- Issuing body: Indiana Public Retirement System (INPRS)
- Date: June 30, 2025
- URL: https://www.in.gov/inprs/files/actuarial-valuation-reports/2025-ActuarialValuationTRF-Pre-96.pdf
- Accessed: 2026-12-29
- Pinpoint: Board summary pages 1, 2 and appendix B
- File: a-trf-pre96-2025.txt

**Fact:** Funded ratio and unfunded liability

> The plan’s UAAL decreased from $4.3 billion last year to $3.1 billion this year and the funded ratio increased from 68.0% to 75.8%.

**Fact:** Scheduled state appropriation

> Scheduled Appropriation $ 1,066,300,000 $ 1,066,300,000

**Fact:** Meant as pay-as-you-go, now prefunded in part

> While the Pre-1996 Account was initially intended to be funded on a “pay-as-you-go” basis, the plan has received additional contributions in the past few years that have helped to accelerate the funding towards being fully funded.

**Fact:** Who is in it: hired on or before June 30, 1995

> Any full-time Indiana teachers in a public school corporation, certain INPRS employees, and some employees in charter schools, innovation schools, turnaround schools and public universities who were hired on or before June 30, 1995.

### A35. Actuarial valuation, Teachers' Retirement Fund 1996 Account, June 30, 2025

- Type: agency document
- Issuing body: INPRS
- Date: June 30, 2025
- URL: https://www.in.gov/inprs/files/actuarial-valuation-reports/2025ActuarialValuationTRF-Post-96.pdf
- Accessed: 2026-12-29
- Pinpoint: Board summary pages 1, 2, 4
- File: a-trf-1996-2025.txt
- Note: Contribution rates are set by calendar year. Atlas: FY 2027 spans 7.1 percent (July to December 2026) and 8.1 percent (January to June 2027), read with A36.

**Fact:** Funded ratio and unfunded liability

> The plan’s UAAL increased from $1.364 million last year to $1.520 billion this year, and the funded ratio decreased from 86.4% last year to 86.0% this year.

**Fact:** Approved employer rate, 2026 and 2027

> Approved Employer Funding Rate 7.10% 8.10%

**Fact:** Who is in it: hired after June 30, 1995

> Any full-time Indiana teachers in a public school corporation, certain INPRS employees, and some employees in charter schools, innovation schools, turnaround schools and public universities who were hired after June 30, 1995.

### A36. 2026-2027 Employer Contribution Rate Information

- Type: agency document
- Issuing body: INPRS
- Date: current page
- URL: https://www.in.gov/inprs/employers/er-contribution-rate-info/
- Accessed: 2026-12-29
- Pinpoint: TRF Hybrid Plan
- File: a-inprs-rates.txt

**Fact:** Employer rate 7.1 percent in 2026, 8.1 percent in 2027

> On October 31, 2025, the INPRS Board of Trustees approved an employer contribution rate of 7.1 percent for the TRF Hybrid and TRF My Choice plans, effective Jan. 1, 2026, through Dec. 31, 2026. This rate applies to all payroll dates on or after Jan. 1, 2026. The rate for the TRF Hybrid plan in 2027 will be 8.1 percent from Jan. 1 through Dec. 31, 2027.

### A37. Revenues and Expenditures for Public Elementary and Secondary Education: School Year 2023-24 (FY 2024), NCES 2026-008

- Type: agency document
- Issuing body: National Center for Education Statistics (NCES)
- Date: April 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf
- Accessed: 2026-12-29
- Pinpoint: tables 1, 2, 4
- File: a-nces-fy24.txt
- Note: Latest release found. Table 1 is in thousands: total, local, state, federal. Indiana: total $17,672,530,000; local $5,512,983,000; state $10,029,078,000; federal $2,130,469,000. Atlas shares: local 31.2, state 56.7, federal 12.1 percent (matches A38). Atlas per student (amount / 1,032,723): total $17,113; local $5,338; state $9,711; federal $2,063. In table 2 the state names and number rows are offset in the extracted text; Indiana's row is 16,630 16,690 0.4 17,113 2.5, confirmed by the division.

**Fact:** Table 1 column headings

> Revenues [in thousands of dollars] Expenditures [in thousands of dollars] State or jurisdiction Total Local1 State Federal2 Total Total current3 Capital outlay4 Other5

**Fact:** Table 1, Indiana

> Indiana 17,672,530 5,512,983 10,029,078 2,130,469 16,494,050 14,017,813 1,897,758 578,479

**Fact:** Table 2 rows (Indiana is the fifth state named; its figures are the last line)

> Georgia Hawaii Idaho Illinois Indiana 17,894 17,552 -1.9 18,497 5.4 22,594 26,326 16.5 8 26,135 -0.7 12,664 12,459 -1.6 13,319 6.9 25,384 25,602 0.9 26,107 2.0 16,630 16,690 0.4 17,113 2.5

**Fact:** Table 4: membership and current expenditure per pupil, Indiana

> Indiana 1,032,723 13,574

### A38. USAFacts, How are public schools in Indiana funded?

- Type: secondary
- Issuing body: USAFacts (uses NCES data)
- Date: 2023-24 data
- URL: https://usafacts.org/answers/how-are-public-schools-in-the-us-funded/state/indiana/
- Accessed: 2026-12-29
- Pinpoint: opening paragraph
- File: a-usafacts.txt

**Fact:** Shares and per-student amount

> In the 2023–2024 school year, the most recent year of available data, about 56.7% of Indiana public school funding came from state sources. Another 31.2% came through local programs, and the federal government provided the remaining 12.1%. Altogether, public schools in Indiana received $17.7 billion in funding, or $17,100 per student.

### A39. Indiana school finance profile, 2022-23

- Type: secondary
- Issuing body: Albert Shanker Institute and Rutgers Graduate School of Education (schoolfinancedata.org)
- Date: 2022-23 school year
- URL: https://www.schoolfinancedata.org/sites/default/files/data/profiles26_in.pdf
- Accessed: 2026-12-29
- Pinpoint: page 1
- File: a-shanker-in.txt
- Note: Profile address for the page front matter. State revenue share there is for 2022-23, a different year from A37.

**Fact:** Profile covers effort, adequacy and equal opportunity

> This 2022-23 profile of Indiana's public K-12 school finance system focuses on three core indicators: fiscal effort, statewide adequacy, and equal opportunity.

### A40. IC 20-24-13, 20-26-12-1 and 20-53-1

- Type: statute
- Issuing body: Indiana General Assembly
- Date: 2026 code
- URL: https://iga.in.gov/laws/2026/ic/titles/20
- Accessed: 2026-12-29
- File: m-ic20b-2026.txt
- Note: Read by the main session. Fills three gaps listed under Needed from the owner.

**Fact:** Charter grant is $1,400 a student

> (1) one thousand four hundred dollars ($1,400); multiplied by (2) the number of eligible pupils who are counted in the current ADM of the school.

**Fact:** Applies to charters without a share of local property tax

> (1) A charter school that does not receive a pro rata share of local property tax revenue.

**Fact:** Not virtual charters or adult high schools

> (b) This chapter does not apply to a virtual charter school or an adult high school.

**Fact:** Books and other materials are free to students

> shall provide at no cost the curricular materials to each student enrolled in the school corporation or charter school.

**Fact:** State joins the federal scholarship tax credit

> The department is authorized to and shall as early as practicable elect to participate as a covered state in the federal tax credit scholarship program

## A: Not found

- **FY 2027 district-level formula estimate, "school formula run" or worksheet with each district's inputs and complexity index.** Tried: IDOE Finance page, Finance Application Center and School Financial Reports pages (they link only to sign-in or login-type applications, including eddata.doe.in.gov, not requested); the State Budget Agency budget and 2025-2027 as-passed pages; two web searches. IDOE's report says its data come from the State Aid Application Center (A18). IDOE has published only 2026-2027 estimated award amounts for Choice and ESA by district (per-student, not formula inputs).
- **Foundation amounts for FY 2010 to FY 2013:** the earliest report opened that gives a series (FY 2017, FY 2019) starts at FY 2014.
- **Charter and innovation network grant per student for FY 2027:** not on the State Board page, not in the act text saved, IC 20-24-13-6 not saved. Press reports found by search give a figure; not used.
- **School consolidation:** no official count of mergers found; the FY 2026 report and directory both show 290 school corporations.
- **Career scholarship account page:** https://www.in.gov/doe/students/career-scholarship-account/ returned 404. The CSA annual grant amount appears only as the appropriation text "$5,000 into each eligible career scholarship participant's career scholarship account" (A11).
- **IC 6-3.1-30.5** (state scholarship tax credit): not saved; A25 and A26 used instead.
- **ESA and CSA students served:** no official count found or searched in depth.

## A: Needed from the owner

- IC 20-24-13-4 to -6 (charter grant amount): https://iga.in.gov/laws/2026/ic/titles/20#20-24-13-6
- IC 20-53-1 text and its 2026 enacting act: https://iga.in.gov/laws/2026/ic/titles/20#20-53-1-1
- IC 20-26-12-1 and -2 (curricular materials without charge to families): https://iga.in.gov/laws/2026/ic/titles/20#20-26-12-1
- Legislative Services Agency school formula run for HEA 1001-2025 (FY 2027, by district), if on https://iga.in.gov (session 2025, HB 1001 documents); exact address not confirmed.
- Optional: IDOE State Aid Application Center FY 2027 estimates (sign-in).

## A: Conflicts

- **Choice income limit, effective date.** HEA 1001-2025 as enacted: June 29, 2026 (A20). Code revisor note: moved to May 1, 2026 by P.L.159-2026, SEC.31 (A19). IDOE report: "Beginning July 1, 2026" (A21). Use the code; in practice it applies to FY 2027.
- **Choice dollars.** $543,375,086 is FY 2026 actual distributions (A18); $548,012,632.46 is 2025-2026 total qualified awards (A21). Different measures.
- **Count days.** Code: a February day fixed by the state board (A4). IDOE: February 1 or the next business day (A18). Consistent, the second is the board's choice.
- **Shares of revenue.** NCES FY 2024 state share 56.7 percent (A37); Shanker 2022-23, 56.0 percent (A39). Different years.

## A: Research access note

The download script reported one DISALLOWED path (www.schoolfinancedata.org/profiles/, an address tried for an index). It was not retried. The profile PDF (A39) is a different file, which robots.txt permits, in the address form already used for other states.

## Part B. Property tax, buildings, history and state control

Built December 29, 2026. Current year: fiscal year (FY) 2027. Downloads went through `dl/get.py`; the 2026 Indiana Code quotes come from the main session's saved text. Source labels: statute, public act (as reported), agency document, secondary. "DLGF" is the Department of Local Government Finance; "SEA 1" is Senate Enrolled Act 1-2025 (P.L.68-2025); "HEA 1210" is House Enrolled Act 1210-2026 (P.L.157-2026). Files starting `b-ref-` that begin "[OCR with Apple Vision" are machine-read scans; check digits against the PDF in `dl/b/` before publishing.


## B: The 2008 change

### B1. Digest of Public School Finance in Indiana, 2023-2025 Biennium

- Type: agency document
- Issuing body: Indiana Department of Education (IDOE)
- Date: 2023-2025 biennium
- URL: https://www.in.gov/doe/files/Public-School-Digest-2023-2025.pdf
- Accessed: 2026-12-29
- Pinpoint: Property Tax (pp. 5-6); levy limits, debt service and circuit breaker (pp. 7-10); Common School Fund (pp. 19-22)
- File: b-digest2325.txt

**Fact:** State pays all school general fund (now education fund) costs since calendar year 2009; property tax still pays operations, debt service and voter-approved referendum levies

> Beginning in calendar year 2009, the State began funding 100% of costs for the school general fund, which is now the Education Fund. Property tax dollars are no longer used to support education-related operating purposes of Indiana’s school corporations, except for a referendum tax levy approved by voters, but continue to support other expenses such as for transportation, capital projects, and bus replacement, covered under the Operations Fund, and for debt service.

**Fact:** No education fund levy

> School corporations do not impose a levy for the Education Fund; instead, funding for the education fund is derived from state and federal revenues. The main revenue source for the Education Fund is the revenue received from the State in the form of State Tuition Support.

**Fact:** Operations Fund combines former funds; from January 1, 2019 (HEA 1009-2017)

> House Enrolled Act 1009-2017 created a significant series of changes to the fund structure for school corporations. Beginning January 1, 2019, all school corporations have two primary funds:

**Fact:** What the Operations Fund replaced

> Operations Fund: The Operations Fund is broadly used to pay for a school corporation’s non- classroom expenditures. It is a combination of the former Transportation, Bus Replacement, Capital Projects, Art Association, Historical Society, and Public Playground funds.

**Fact:** Debt service fund levy and what it pays

> A public school corporation is authorized a Debt Service Fund levy to meet annual debt service obligations. These obligations may include both principal and interest payments for lease rentals, general obligation bonds, Veterans Memorial and Common School Fund repayments to the school corporation’s General Fund and interest payments for tax anticipation warrant issues.

**Fact:** Circuit breaker losses may not be recovered by raising the levy

> A circuit breaker credit reduces the amount of property taxes a person has to pay. Circuit breaker credits may not be recovered through increasing the unit’s property tax levy or seeking an excess levy appeal.

**Fact:** Debt service funds are protected

> Debt service funds are “protected funds” for circuit breaker purposes, meaning non-debt funds receive the impact of circuit breaker credits prior to debt service funds.

**Fact:** Since July 1, 2008, large construction goes through petition and remonstrance or referendum

> House Enrolled Act 1001-2008 changed the way school large-scale construction projects are approved. Beginning July 1, 2008, voters in the local community determine whether or not to approve school construction projects through the petition and remonstrance or referendum process.

**Fact:** Counties eligible for the old-debt exception: none left as of 2020

> The counties that meet the twenty percent (20%) threshold are St. Joseph and Lake. As of taxes first due and payable in 2020, there are no counties that are eligible for this exception.

**Fact:** Common School Fund advances are for construction and technology

> Advancements from the Common School Fund may be used for school building construction purposes and educational technology programs.

**Fact:** No construction loans in spring 2023

> In the spring of 2023, there were no construction loans awarded to school corporations due to the lack of requests.

**Fact:** Technology loans, spring 2023

> Loans totaling $15,003,603 were granted to 35 school corporations in the spring of 2023.

### B2. FY 2016 to FY 2020 Indiana K-12 State Tuition Support Annual Report

- Type: agency document
- Issuing body: IDOE
- Date: FY 2020 report
- URL: https://www.in.gov/doe/files/indiana-k-12-state-tuition-support-annual-report-fy2020.pdf
- Accessed: 2026-12-29
- Pinpoint: "Recent History"
- File: b-ts2020.txt

**Fact:** Before calendar year 2009 tuition support had a state part and a local property tax part

> Prior to calendar year 2009, State Tuition Support for every school corporation was divided into a state portion and a local portion, with the local portion being funded by property taxes and the state portion being funded by the state general fund.

**Fact:** Referendum is the remaining way to raise operating money

> However, school corporations can still raise operating funds through a referendum process.

**Fact:** Calendar year to fiscal year change: 2012-2013, fully from 2013-2014

> The school funding formula was originally designed on a calendar year basis and transitioned to a fiscal year basis during the 2012-2013 school year and then operated solely a fiscal year basis beginning with the 2013-2014 school year.

**Fact:** 2019: general fund replaced by Education and Operations Funds; FY 2020 Basic Grant

> Beginning January 2019, the general fund was replaced in the chart of accounts with the Education Fund for instructional expenditures and the Operations Fund for operational expenditures. State Tuition Support grants were deposited in the Education Fund. In fiscal year 2020, the calculations for foundation, complexity, and English Language Learners became part of the Basic Grant.

### B3. Summary of 2008 legislation affecting the Department of State Revenue

- Type: agency document
- Issuing body: Indiana Department of State Revenue
- Date: 2008
- URL: https://secure.in.gov/dor/files/summary2008.pdf
- Accessed: 2026-12-29
- Pinpoint: HB 1001, section 310
- File: b-dor2008.txt

**Fact:** Sales tax rose from 6 percent to 7 percent, effective April 1, 2008

> SECTION 310, IC 6-2.5-2-2 [EFFECTIVE APRIL 1, 2008] increases the sales tax rate from 6% to 7%

### B4. State of Indiana List of Appropriations, 2009 regular and special sessions

- Type: agency document
- Issuing body: State Budget Agency
- Date: 2009
- URL: https://www.in.gov/sba/files/ap_2009_all.pdf
- Accessed: 2026-12-29
- Pinpoint: Introduction, "Appropriations" and "K-12 Education"
- File: b-sba-ap2009.txt

**Fact:** The state assumed levies under HEA 1001 (2008), passed March 2008, including the rest of K-12 tuition support

> The foregoing appropriations include all levies assumed under HEA 1001 (2008), the property tax reform bill passed in March 2008.

**Fact:** The state assumed 100 percent of tuition support starting January 1, 2009; FY 2010 appropriation up 22.7 percent

> The General Assembly appropriated $6.42 billion for FY 2010 (an increase of 22.7% over the FY 2009 appropriation, mostly attributable to the state assuming 100% of tuition support costs beginning on January 1, 2009)

## B: Funds and the operations levy

### B5. IC 20-40-2-2 (education fund)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-40-2-2
- Accessed: 2026-12-29
- Pinpoint: IC 20-40-2-2
- File: m-ic20-2026.txt

**Fact:** Education fund pays instruction

> The governing body of each school corporation shall establish an education fund for the payment of expenses that are allocated to student instruction and learning under IC 20-42.5.

### B6. IC 20-40-2-3 (education fund source)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-40-2-3
- Accessed: 2026-12-29
- Pinpoint: IC 20-40-2-3
- File: m-ic20-2026.txt

**Fact:** Tuition support goes to the education fund

> Distributions of tuition support shall be received in the education fund.

### B7. IC 20-40-2-4 (permitted uses)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-40-2-4
- Accessed: 2026-12-29
- Pinpoint: IC 20-40-2-4
- File: m-ic20-2026.txt

**Fact:** Instruction and curricular materials only

> shall be used only to pay for expenses: (1) allocated to student instruction and learning under IC 20-42.5; and (2) related to the cost of providing curricular materials.

### B8. IC 20-40-2-6 (15 percent transfer target; reporting)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-40-2-6
- Accessed: 2026-12-29
- Pinpoint: IC 20-40-2-6
- File: m-ic20-2026.txt

**Fact:** 15 percent transfer target ("every reasonable effort")

> (a) Each school corporation and, if applicable, charter school, shall make every reasonable effort to transfer not more than fifteen percent (15%) of the total revenue deposited in the school corporation's or, if applicable, charter school's, education fund from the school corporation's or, if applicable, charter school's, education fund to the school corporation's or, if applicable, charter school's, operations fund during a calendar year.

**Fact:** Public meeting authorization and report to IDOE

> (b) Only after the transfer is authorized by the governing body in a public meeting with public notice, money in the education fund may be transferred to the operations fund to cover expenditures that are not allocated to student instruction and learning under IC 20-42.5 or related to the cost of providing curricular materials. The amount transferred from the education fund to the operations fund shall be reported by the school corporation or, if applicable, charter school, to the department.

**Fact:** Annual excessive transfer list

> Beginning in 2021, before March 1 of each year, the department shall compile an excessive education fund transfer list comprised of all school corporations or, if applicable, charter schools, that transferred more than fifteen percent (15%) of the total revenue deposited in the school corporation's or, if applicable, charter school's, education fund from the school corporation's or, if applicable, charter school's, education fund to the school corporation's or, if applicable, charter school's, operations fund during the immediately preceding calendar year.

### B9. IC 20-40-18-2 (operations fund revenue)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-40-18-2
- Accessed: 2026-12-29
- Pinpoint: IC 20-40-18-2
- File: m-ic20-2026.txt
- Note: The clause (a)(4) allocation of local income taxes ends the quoted passage.

**Fact:** Levy, excise taxes, transfers and local income tax

> (a) The operations fund shall be used to deposit the following after December 31, 2018, in the case of a school corporation: (1) Revenue from the school corporation's operations fund property tax levy under IC 20-46-8. (2) The sum of the following excise tax revenue received for deposit in the fund in the calendar year in which the school year begins: (A) Financial institutions excise tax (IC 6-5.5). (B) Motor vehicle excise taxes (IC 6-6-5). (C) Commercial vehicle excise taxes (IC 6-6-5.5). (D) Boat excise tax (IC 6-6-11). (E) Aircraft license excise tax (IC 6-6-6.5). (3) Transfers from the education fund (IC 20-40-2) or the operating referendum tax levy fund (IC 20-40-3), if any.

### B10. IC 20-40-18-5 (operations fund uses)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-40-18-5
- Accessed: 2026-12-29
- Pinpoint: IC 20-40-18-5
- File: m-ic20-2026.txt

**Fact:** Capital projects, transportation, buses, overhead and operations

> The operations fund may be used only to do the following: (1) Carry out a capital projects plan approved under: (A) IC 20-46-6 (before January 1, 2019); or (B) section 6 of this chapter (after December 31, 2018) for facility expenditures described in section 7 of this chapter. (2) Pay transportation costs described in section 8 of this chapter. (3) Carry out a school bus replacement plan approved under: (A) IC 20-46-5 (before January 1, 2019); or (B) section 9 of this chapter (after December 31, 2018). (4) Pay expenses that are allocated to overhead and operational expenditures or to nonoperational expenditures under IC 20-42.5. (5) Provide funds to an art association or a historical society as provided in IC 36-10-13. (6) Establish, maintain, and equip a public playground under IC 36-10-14.

### B11. IC 20-40-9-4 and 20-40-9-5 (debt service fund)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-40-9-4
- Accessed: 2026-12-29
- Pinpoint: IC 20-40-9-4
- File: m-ic20-2026.txt

**Fact:** Every school corporation has a debt service fund

> The governing body of each school corporation shall establish a debt service fund.

**Fact:** All debt service is paid from it

> Except as otherwise provided by law, all expenditures for debt service must be paid from the fund.

### B12. IC 20-46-7-8 (debt needs DLGF approval)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-7-8
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-7-8
- File: m-ic20-2026.txt
- Note: Subsection (a) exempts bonds and leases begun after June 30, 2008 under IC 6-1.1-20; see the section before stating this rule.

**Fact:** DLGF approval before new debt (scope and exceptions in subsection (a))

> (c) A school corporation must obtain approval from the department of local government finance before the school corporation may: (1) incur the indebtedness; (2) enter into the lease agreement; or (3) repay the school bus purchase loan.

### B13. IC 20-46-8-1 (operations levy limit)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-8-1
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-8-1
- File: m-ic20-2026.txt

**Fact:** Operations levy is allowed

> A school corporation may impose an annual property tax levy for its operations fund.

**Fact:** After 2019: last year's maximum times the growth quotient

> (c) After 2019, the maximum permissible property tax levy a school corporation may impose for its operations fund for a particular year is the following: STEP ONE: Determine the product of: (A) the maximum permissible property tax levy for the school corporation's operations fund for the previous year, after eliminating the effects of temporary excessive levy appeals and any other temporary adjustments made to the levy for the previous year (regardless of whether the school corporation imposed the entire amount of the maximum permissible levy for the previous year); multiplied by (B) the maximum levy growth quotient determined under IC 6-1.1-18.5-2.

### B14. IC 6-1.1-18.5-2 (maximum levy growth quotient)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-18.5-2
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-18.5-2
- File: m-ic6-2026.txt
- Note: Read with subsections (c) and (e): the State Budget Agency memos below give one statewide quotient; a school corporation's own quotient can be higher under subsection (c). History shows an amendment by P.L.101-2026, SEC.6.

**Fact:** Base quotient: six-year average of Indiana nonfarm personal income growth, capped at 1.06

> STEP THREE: Divide the STEP TWO result by six (6), rounding to the nearest one-thousandth (0.001). STEP FOUR: Determine the lesser of the following: (A) The STEP THREE quotient. (B) One and six-hundredths (1.06).

**Fact:** School corporations: extra of up to 0.04 for assessed value growth

> STEP ONE: Determine for each school corporation, the average annual growth in net assessed value using the three (3) calendar years immediately preceding the year in which a budget is adopted under IC 6-1.1-17-5 for the ensuing calendar year. STEP TWO: Determine the greater of: (A) zero (0); or (B) the STEP ONE amount minus the sum of: (i) the maximum levy growth quotient determined under subsection (b) minus one (1); plus (ii) two-hundredths (0.02). STEP THREE: Determine the lesser of: (A) the STEP TWO amount; or (B) four-hundredths (0.04). STEP FOUR: Determine the sum of: (A) the STEP THREE amount; plus (B) the maximum levy growth quotient determined under subsection (b).

**Fact:** 2024 to 2026, school operations: growth above 1 multiplied by 0.8, capped at 1.04

> (f) This subsection applies only for purposes of determining the maximum levy growth quotient to be used in determining a school corporation's, or, in the case of a school city (as defined in IC 20-25-2-12), the public education corporation's, operations fund maximum levy in calendar years 2024, 2025, and 2026. For purposes of determining the maximum levy growth quotient in calendar years 2024, 2025, and 2026, instead of the result determined in the last STEP in subsection (c), the maximum levy growth quotient is determined in the last STEP of the following STEPS: STEP ONE: Determine the result of STEP FIVE of subsection (c), calculated as if this subsection was not in effect. STEP TWO: Subtract one (1) from the STEP ONE result. STEP THREE: Multiply the STEP TWO result by eight-tenths (0.8). STEP FOUR: Add one (1) to the STEP THREE result. STEP FIVE: Determine the lesser of: (A) the STEP FOUR result; or (B) one and four-hundredths (1.04).

### B15. Maximum Levy Growth Quotient memo, taxes payable 2026

- Type: agency document
- Issuing body: State Budget Agency
- Date: June 30, 2025
- URL: https://www.in.gov/dA/db2c97148d/250702-State-Budget-Agency-Memo-Maximum-Levy-Growth-Quotient.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: whole memo
- File: b-mlgq2026.txt

**Fact:** 2026 quotient 4.000 percent; SEA 1 extended the reduced calculation through 2026

> HEA 1499-2023 provided additional steps to be used in determining the maximum levy growth quotient in 2024 and 2025. SEA 1-2025 subsequently extended these provisions through 2026. The growth quotient for CY 2026 is 4.000%.

### B16. Maximum Levy Growth Quotient memo, taxes payable 2027

- Type: agency document
- Issuing body: State Budget Agency
- Date: June 30, 2026
- URL: https://www.in.gov/dA/9f25a0049d/260701-State-Budget-Agency-Memo-Maximum-Levy-Growth-Quotient.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: whole memo
- File: b-mlgq2027.txt

**Fact:** 2027 quotient 6.000 percent

> The growth quotient for CY 2027 is 6.000%.

## B: Property tax caps (circuit breaker credits)

### B17. IC 6-1.1-20.6-7.5 (the 1, 2 and 3 percent caps)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.6-7.5
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.6-7.5
- File: m-ic6-2026.txt
- Note: The statute does not name Lake and St. Joseph; the IDOE digest (B1) does.

**Fact:** Caps as percent of gross assessed value

> (a) A person is entitled to a credit against the person's property tax liability for property taxes first due and payable after 2009. The amount of the credit is the amount by which the person's property tax liability attributable to the person's: (1) homestead exceeds one percent (1%); (2) residential property exceeds two percent (2%); (3) long term care property exceeds two percent (2%); (4) agricultural land exceeds two percent (2%); (5) nonresidential real property exceeds three percent (3%); or (6) personal property exceeds three percent (3%); of the gross assessed value of the property that is the basis for determination of property taxes for that calendar year.

**Fact:** Referendum levies are outside the caps

> (b) This subsection applies to property taxes first due and payable after 2009. Property taxes imposed after being approved by the voters in a referendum or local public question shall not be considered for purposes of calculating a person's credit under this section.

**Fact:** Lake and St. Joseph exception: "eligible county" definition and old debt

> As used in this subsection, "eligible county" means only a county for which the general assembly determines in 2008 that limits to property tax liability under this chapter are expected to reduce in 2010 the aggregate property tax revenue that would otherwise be collected by all units of local government and school corporations in the county by at least twenty percent (20%). Property taxes imposed in an eligible county: (1) to pay debt service: (A) on bonds issued before July 1, 2008;

### B18. IC 6-1.1-20.6-9.5 (no levy increase to make up losses)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.6-9.5
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.6-9.5
- File: m-ic6-2026.txt
- Note: Amended by P.L.157-2026, SEC.77.

**Fact:** No make-up levy except under the operating and school safety referendum chapters; no borrowing to compensate

> (b) The application of the credit under this chapter, IC 6-1.1-49, or IC 6-1.1-51.3 results in a reduction of the property tax collections of each political subdivision in which the credit is applied. Except as provided in IC 20-46-1 and IC 20-46-9, a political subdivision may not increase its property tax levy to make up for that reduction. (c) A political subdivision may not borrow money to compensate the political subdivision or any other political subdivision for the reduction of property tax collections referred to in subsection (b).

### B19. IC 6-1.1-20.6-9.8 (protected and unprotected taxes)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.6-9.8
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.6-9.8
- File: m-ic6-2026.txt
- Note: Amended by P.L.157-2026, SEC.78, which added the supplemental homestead credit (7.7) and IC 6-1.1-49 credits to subsection (c).

**Fact:** Definition of protected taxes

> (2) "Protected taxes" refers to the following: (A) Property taxes that are exempted from the application of a credit granted under section 7 or 7.5 of this chapter by section 7(b), 7(c), 7.5(b), or 7.5(c) of this chapter or another law. (B) Property taxes imposed by a political subdivision to pay for debt service obligations of a political subdivision that are not exempted from the application of a credit granted under section 7 or 7.5 of this chapter by section 7(b), 7(c), 7.5(b), or 7.5(c) of this chapter or any other law. Property taxes described in this clause are subject to the credit granted under section 7 or 7.5 of this chapter by section 7(b), 7(c), 7.5(b), or 7.5(c) of this chapter regardless of their designation as protected taxes.

**Fact:** Protected funds are made whole; the loss falls on unprotected funds

> (c) Except as provided in section 9.9 of this chapter, the total amount of revenue to be distributed to the fund for which the protected taxes were imposed shall be determined as if no credit were granted under section 7, 7.5, or 7.7 of this chapter or under IC 6-1.1-49. The total amount of the loss in revenue resulting from the granting of credits under section 7, 7.5, or 7.7 of this chapter or under IC 6-1.1-49 must reduce only the amount of unprotected taxes distributed to a fund using the following criteria:

### B20. IC 6-1.1-20.6-9.9 (proportional allocation waiver; expires January 1, 2027)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.6-9.9
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.6-9.9
- File: m-ic6-2026.txt

**Fact:** Eligibility: at least 10 percent, years 2019 through 2026

> (c) Subject to subsection (a) (before January 1, 2024) and subsection (b) (after December 31, 2023), a school corporation is eligible to allocate credits proportionately under this section for 2019, 2020, 2021, 2022, 2023, 2024, 2025, or 2026 if the school corporation's percentage computed under this subsection is at least ten percent (10%) for its operations fund levy as certified by the department of local government finance.

**Fact:** New debt disqualifies (after 2023)

> (b) This subsection applies to credits allocated after December 31, 2023. A school corporation is not eligible to allocate credits proportionately under this section, if a school corporation after July 1, 2023, issues new bonds or enters into a new lease rental agreement for which the school corporation is imposing or will impose a debt service levy other than: (1) to refinance or renew prior bond or lease rental obligations existing before January 1, 2024, but only if the refinancing or renewal is for a lower interest rate; or (2) indebtedness that is approved in a local public question or referendum under IC 6-1.1-20 or any other law.

**Fact:** Expiry

> (f) This section expires January 1, 2027.

### B21. IC 6-1.1-20.6-14 (2026 allocation of supplemental homestead credit)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.6-14
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.6-14
- File: m-ic6-2026.txt
- Note: Added by P.L.157-2026, SEC.80.

**Fact:** For 2026 only, any school corporation may spread the supplemental homestead credit proportionately by notifying DLGF by May 15, 2026

> (b) Notwithstanding any provision to the contrary in this chapter, a school corporation is eligible to allocate the effects of supplemental homestead credits granted under IC 6-1.1-20.6-7.7 for property taxes first due and payable in 2026 proportionately among all the school corporation's property tax funds that are not exempt under section 7.5(b) or 7.5(c) of this chapter, based on the levy for each fund and without taking into account the requirements of section 9.8 of this chapter regarding protected taxes under this section, if the superintendent of the school corporation submits written notification to the department of local government finance not later than May 15, 2026.

**Fact:** Expiry

> (c) This section expires January 1, 2027.

### B22. IC 6-1.1-20.6-10 (debt must be paid; state intercept)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.6-10
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.6-10
- File: m-ic6-2026.txt

**Fact:** Debt must be fully funded despite credits

> (b) Political subdivisions are required by law to fully fund the payment of their debt obligations in an amount sufficient to pay any debt service or lease rentals on outstanding obligations, regardless of any reduction in property tax collections due to the application of tax credits granted under this chapter.

**Fact:** State treasurer pays missed debt service from money owed to the unit

> (c) Upon the failure of a political subdivision to pay any of the political subdivision's debt service obligations during a calendar year when due, the treasurer of state, upon being notified of the failure by a claimant, shall pay the unpaid debt service obligations that are due from money in the possession of the state that would otherwise be available for distribution to the political subdivision under any other law, deducting the payment from the amount distributed.

### B23. IC 6-1.1-20.6-11 (annual DLGF report)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.6-11
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.6-11
- File: m-ic6-2026.txt

**Fact:** DLGF publishes each unit's reduction

> The department of local government finance shall annually publish a report on its website that lists the amount that each taxing unit's distribution of property taxes will be reduced under section 9.5 of this chapter as a result of the granting of the credits.

### B24. HEA 1242 (2026): Initial Report on Per-Student Operational Funding Disparities

- Type: agency document
- Issuing body: DLGF
- Date: December 1, 2026
- URL: https://www.in.gov/dlgf/files/2026-memos/261201%20-%20Rushenberg%20Memo%20-%20HEA_1242_DLGF_Initial%20Report_December_1_2026.pdf
- Accessed: 2026-12-29
- Pinpoint: section 2(a) and 2(c), p. 1; section 3(d), p. 2
- File: b-dlgf26-hea1242.txt
- Note: Operations fund only (fund 3300); not debt service and not all property tax losses of schools. An initial report; DLGF says it will supplement it.

**Fact:** Pay 2025 statewide school operations fund: levy and credits

> The operations levy was approximately $2.181 billion before reported property tax credits and $1.817 billion after $363.894 million in credits.

**Fact:** Pay 2026 statewide school operations fund: levy, credits, supplemental share, net

> The pre-credit levy increased to $2,277,805,937 (up 4.44%); total reported credits increased to $474,814,359 (up 30.48%), including $150,369,161 in supplemental homestead credits. The post-credit levy decreased to $1,802,991,578 (down $14,140,555, or 0.78%). Reported credits represented 20.85% of the pre-credit levy in 2026, compared with 16.68% in 2025.

**Fact:** Credits include more than the caps

> The reported total credit and post-credit levy fields were used; the credit total includes supplemental homestead and other credits, not solely the constitutional circuit breaker caps.

## B: The 2025 act (SEA 1) and later amendments

| Change | Section | Starts | Later amendment | Sources |
|---|---|---|---|---|
| Referendum questions only at general elections | IC 3-10-9-3; 20-46-1-14; 20-46-9-14 | July 1, 2025 (one exception: operating resolutions adopted by June 30, 2025 could go to fall 2025) | none seen in 20-46-1-14 history | B-referenda memo, IC 20-46-1-14 |
| New ballot wording: rate, maximum annual levy, median-home increase | IC 20-46-1-10, 10.1; 20-46-9-9, 9-10; 6-1.1-20-3.6 | July 1, 2025 | IPS wording added: 20-46-1-9.5 (P.L.101-2026) | referenda memo |
| Controlled project triggers 40 and 70 cents (schools) | IC 6-1.1-20-1.1, 3.1, 3.5, 3.6 | preliminary determinations after June 30, 2025 | none seen in 1.1, 3.5, 3.6 | referenda memo, code |
| Supplemental homestead credit: lesser of 10% or $300 | IC 6-1.1-20.6-7.7 | taxes first payable after December 31, 2025 | order of application and protected status changed by P.L.157-2026 (20.6-3, 9.8) | code, FAQ, 2026 memo |
| Homestead standard deduction phased to $0 | IC 6-1.1-12-37(c) | $48,000 (2025 assessment), $40,000, $30,000, $20,000, $10,000, $0 from 2030 | none found | 2026 deductions memo |
| Supplemental homestead deduction raised to 66.7% | IC 6-1.1-12-37.5 | 40% (payable 2026) to 66.7% (2031 on) | none found | 2026 deductions memo |
| New deduction for 2% cap property, 6% to 33.4% | IC 6-1.1-12-47 | 2025 pay 2026 to 2030 pay 2031 | none found | 2026 deductions memo |
| Growth quotient cap of 1.04 extended through payable 2026 | IC 6-1.1-18.5-2 | on passage | 18.5-2 amended by P.L.101-2026 | budget memo, SBA memo |
| School transportation levy appeal ended | IC 20-46-8-3 | budget cycle 2025 pay 2026 | none seen | budget memo |
| Operations levy sharing with charters, four counties | IC 20-46-8-11.2 | retroactive to January 1, 2025; ends after 2027 | P.L.101-2026 (IPS share) | charter memo, code |
| Statewide operations levy sharing | IC 20-46-8-12 | distributions from 2028; phased for 2028-2030 | P.L.101-2026 | code |
| Operating and safety referendum sharing statewide for new levies | IC 20-46-1-22; 20-46-9-22 | levies first payable after December 31, 2027 | P.L.23-2026 (20-46-1-22); P.L.159-2026 (20-46-1-21, 9-22) | code |

The table is the researcher's summary; each row's wording must be taken from the quotes below. "None seen" means the section's history line in the saved code shows no 2026 act; sections not saved (3-10-9-3, 12-37, 12-37.5, 12-47, 20-46-8-3) were not checked in the code.

### B25. Legislative Changes to Property Tax Referenda and Controlled Projects

- Type: agency document
- Issuing body: DLGF
- Date: June 10, 2025
- URL: https://www.in.gov/dA/b50681981f/250610-Cockerill-Memo-Legislative-Changes-to-Property-Tax-Referenda-and-Controlled-Projects.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: sections I to III
- File: b-dlgf25-referenda.txt

**Fact:** Referenda only at general elections from July 1, 2025

> Section 1 of SEA 1, effective July 1, 2025, amends Ind. Code § 3-10-9-3 and provides that a referendum to impose property taxes may only be held at a general election.

**Fact:** Certification deadline noon August 1

> The deadline for certification of the ballot question for a general election remains noon on August 1 immediately preceding the general election, as per current law.

**Fact:** 2025 exception

> referendum or operating extension referendum may be held in the fall of calendar year 2025 if the school board adopts a resolution under Ind. Code § 20-46-1-8 on or before June 30, 2025.

**Fact:** Controlled project provisions effective July 1, 2025

> Sections 65, 66, and 67 of SEA 1 amend Ind. Code §§ 6-1.1-20-1.1, 6-1.1-20-3.1, and 6-1.1-20- 3.6, respectively, to add conditions that make a project for which bonds and leases are payable by property tax subject to either a petition and remonstrance or a referendum. These provisions are effective July 1, 2025.

**Fact:** Debt service rate table: schools controlled above $0.40; petition $0.40 to $0.70; referendum above $0.70

> School Corporation x > $0.40 $0.40 < x < $0.70 x > $0.70

**Fact:** New ballot wording

> Instead of stating an estimated average property tax increase for residences and businesses, the new ballot questions emphasize the maximum allowable property tax rate, the maximum annual levy, and the tax increase that would result for a residence with the median assessed value.

### B26. Legislation Affecting Local Budgeting Matters

- Type: agency document
- Issuing body: DLGF
- Date: June 10, 2025
- URL: https://www.in.gov/dA/bcbcce665c/250610-Cockerill-Memo-Legislation-Affecting-Local-Budgeting-Matters.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: I.A and school transportation appeals
- File: b-dlgf25-budget.txt

**Fact:** 1.04 cap extended through 2025 pay 2026

> Section 59 of SEA 1 amends Ind. Code § 6-1.1-18.5-2 to extend the cap on the maximum levy growth quotient (“MLGQ”) of 1.04, originally set by House Enrolled Act 1499-2023, through the 2025 Pay 2026 budget cycle. This section is effective upon passage. Therefore, the MLGQ for taxes payable in 2026 will not exceed 1.04.

**Fact:** Transportation appeal ended

> Section 224 of SEA 1 amends Ind. Code § 20-46-8-3, effective July 1, 2025, removing the ability of school corporations to file a school transportation appeal starting with the 2025 Pay 2026 budget cycle. Specifically, this section provides that the levy appeal for school transportation and bus replacement expenses applies only to property tax levies imposed before January 1, 2026.

### B27. 2025 Legislative Update FAQ webinar

- Type: agency document
- Issuing body: DLGF
- Date: June 18, 2025
- URL: https://www.in.gov/dlgf/files/2025-presentations/250618-FAQ-Webinar-Legislative-Update.pdf
- Accessed: 2026-12-29
- Pinpoint: questions 27 and 30
- File: b-dlgf25-faq.txt
- Note: The statement that debt service is not protected from the supplemental credit was superseded retroactively by HEA 1210-2026.

**Fact:** Supplemental homestead credit amount

> the credit amount is determined as the lesser of two values: (1) ten percent (0.1) of the property tax liability for the homestead for the calendar year, or $300.

**Fact:** Referendum taxes excluded from the credit

> The new Ind. Code § 6-1.1-20.6-7.7(d) states that property taxes imposed after being approved by the voters in a referendum or local public question shall not be considered for purposes of calculating a person’s Supplemental Homestead Credit.

**Fact:** As of 2025 the credit also reduced debt service (changed in 2026: see B29)

> As such, the new Supplemental Homestead Credit will be apportioned to both protected taxes (debt service levies not imposed via a referendum/ballot question) and unprotected taxes.

### B28. IC 6-1.1-20.6-7.7 (supplemental homestead credit)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.6-7.7
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.6-7.7
- File: m-ic6-2026.txt
- Note: Added by P.L.68-2025, SEC.74.

**Fact:** Applies from 2026

> This section applies for property taxes first due and payable in calendar years beginning after December 31, 2025.

**Fact:** Amount

> (c) The amount of the credit is equal to the lesser of: (1) the result of: (A) the property tax liability first due and payable on the homestead property for the calendar year; multiplied by (B) one-tenth (0.1); or (2) three hundred dollars ($300).

**Fact:** Referendum taxes excluded

> (d) Property taxes imposed after being approved by the voters in a referendum or local public question shall not be considered for purposes of calculating a person's credit under this section.

### B29. Legislation Affecting Deductions, Credits and Exemptions

- Type: agency document
- Issuing body: DLGF
- Date: May 27, 2026
- URL: https://www.in.gov/dlgf/files/2026-memos/260527-Cockerill-Memo-Legislation-Affecting-Deductions-Credits-and-Exemptions.pdf
- Accessed: 2026-12-29
- Pinpoint: sections II, IV, V, VII, XII
- File: b-dlgf26-deductions.txt

**Fact:** Standard deduction phase-out schedule

> (1) for assessment dates before January 1, 2025 – the lesser of 60% of the assessed value of the real property, mobile home not assessed as real property, or manufactured home not assessed as real property or $48,000; (2) for the 2025 assessment date, $48,000; (3) for the 2026 assessment date, $40,000; (4) for the 2027 assessment date, $30,000; (5) for the 2028 assessment date, $20,000; (6) for the 2029 assessment date, $10,000; (7) for the 2030 assessment date and each assessment date thereafter, $0.

**Fact:** Supplemental deduction percentages

> (1) 40%, for taxes due and payable in 2026; (2) 46%, for taxes due and payable in 2027; (3) 52%, for taxes due and payable in 2028; (4) 57%, for taxes due and payable in 2029; (5) 62%, for taxes due and payable in 2030; (6) 66.7%, for taxes due and payable in 2031 and each year thereafter.

**Fact:** 2 percent property deduction schedule

> (1) 6% of AV for 2025 Pay 2026 (2) 12% of AV for 2026 Pay 2027 (3) 19% of AV for 2027 Pay 2028 (4) 25% of AV for 2028 Pay 2029 (5) 30% of AV for 2029 Pay 2030 (6) 33.4% of AV for 2030 Pay 2031 and for assessments made in each taxable year thereafter.

**Fact:** Order of application clarified by HEA 1210

> Section 76 of HEA 1210, retroactively effective January 1, 2026, addresses this by amending Ind. Code § 6-1.1-20.6-3(3) to specify that the Supplemental Homestead Credit should be applied to the property tax liability before the County Option Homestead Relief Credit.

**Fact:** Debt service protected from supplemental and county option credits (HEA 1210 section 78)

> Section 78 of HEA 1210, retroactively effective January 1, 2026, amends Ind. Code § 6-1.1- 20.6-9.8 to protect debt service funds from the application of the Supplemental Homestead Credit (Ind. Code § 6-1.1-20.6-7.7) and the County Option Circuit Breaker Credit (Ind. Code § 6-1.1-49). These credits may only apply to debt service levies if the unprotected taxes of a taxing unit are completely exhausted in a given taxing district.

**Fact:** Waiver now covers those credits; still expires January 1, 2027

> Section 79 of HEA 1210, retroactively effective January 1, 2026, amends Ind. Code § 6-1.1- 20.6-9.9 to allow eligible school corporations to waive the impacts of Supplemental Homestead Credits and County Option Circuit Breaker Credits in addition to waiving the impact of the 1%/2%/3% circuit breaker credits. The Department notes that the provisions of Ind. Code § 6- 1.1-20.6-9.9 that allow eligible school corporations to implement a waiver of protected taxes are currently set to expire on January 1, 2027.

**Fact:** No make-up levy, amended (section 77)

> Section 77 of HEA 1210, retroactively effective January 1, 2025, amends Ind. Code § 6-1.1- 20.6-9.5 to specify that the application of credits under Ind. Code § 6-1.1-49 (County Option Circuit Breaker Credits) or under Ind. Code § 6-1.1-51.3 (Local Property Tax Credits) results in a reduction of the property tax collections of each political subdivision in which the credit is applied and that a political subdivision may not increase its property tax levy to make up for that reduction (except for school referendum).

**Fact:** County option circuit breaker credit now runs to January 1, 2029 (SEA 163)

> Sections 3 & 4 of SEA 163 extend the expiration date for the County Option Circuit Breaker Credit by one year to January 1, 2029. This credit is provided under Ind. Code § 6-1.1-49 and had been set to expire January 1, 2028.

### B30. Legislation Affecting School Operations Fund Distribution to Charter Schools under IC 20-46-8-11.2

- Type: agency document
- Issuing body: DLGF
- Date: June 13, 2025
- URL: https://www.in.gov/dA/3e49a59c78/540f2ceeb61f87e34e88a8ff0a2f4c26c729484d.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: Introduction and item (1)
- File: b-dlgf25-charter.txt

**Fact:** Retroactive to January 1, 2025

> The amendments to this statute by SEA 1 are effective retroactive to January 1, 2025, and are intended to first apply for taxes payable in 2025.

**Fact:** Ends after 2027; 8-12 is statewide from 2028

> (1) The provisions of Ind. Code § 20-46-8-11.2 does not apply after the calendar year 2027. Note that Section 226 of SEA 1 adds Ind. Code § 20-46-8-12 as a new section, effective July 1, 2025, Page 1 of 7 and provides for statewide application of many of the provisions imposed by Ind. Code § 20-46- 8-11.2 starting with distributions made in calendar year 2028.

### B31. Legislation Affecting School Funding Matters (HEA 1210-2026)

- Type: agency document
- Issuing body: DLGF
- Date: July 19, 2026
- URL: https://www.in.gov/dA/a28aa83fdc/Legislation-Affecting-School-Funding-Matters.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: Introduction and II
- File: m-dlgf-school-leg-2026.txt

**Fact:** HEA 1210 signed March 12, 2026

> The relevant legislation includes House Enrolled Act 1210-2026 (“HEA 1210”) signed by Governor Mike Braun on March 12, 2026.

**Fact:** Alternative refunding-bond route when credits are at least 60 percent of the operations levy

> (1) Per the formula below, the impact from credits granted under Ind. Code § 6-1.1-20.6 to the operations fund is at least sixty percent (60%) of the school corporation’s operations fund levy.

### B32. IC 20-46-8-11.2 (operations levy sharing, four counties, 2025-2027)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-8-11.2
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-8-11.2
- File: m-ic20-2026.txt

**Fact:** Window and counties

> (a) This section applies only to revenue collected after June 30, 2024, and before January 1, 2028, from a tax levy imposed under this chapter by a school corporation located in: (1) Lake County; (2) Marion County; (3) St. Joseph County; or (4) Vanderburgh County.

**Fact:** Excluded schools

> (c) The following schools are not eligible to receive a distribution under this section: (1) A virtual charter school. (2) An adult high school.

**Fact:** Indianapolis: public education corporation paid first in 2026 and 2027

> Before making any distribution under subsection (f), the county auditor shall first distribute to the public education corporation for deposit in the public education corporation operations fund created under IC 20-25.3-6-1 an amount equal to the percentage determined by the Indianapolis public education corporation board under IC 20-25.3-4-2(b).

### B33. IC 20-46-8-12 (statewide sharing from 2028)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-8-12
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-8-12
- File: m-ic20-2026.txt

**Fact:** Threshold: greater of 100 students or 2 percent

> (a) This section applies to revenue collected after December 31, 2027, from a tax levy imposed under this chapter only if the number of students who have legal settlement in a school corporation but attend a charter school, excluding virtual charter schools and adult high schools, and receive not more than fifty percent (50%) virtual instruction, is at least the greater of: (1) one hundred (100) students; or (2) two percent (2%) of the school corporation's spring ADM count, excluding students who receive more than fifty percent (50%) virtual instruction.

**Fact:** Begins 2028

> (d) Beginning in calendar year 2028, and in each calendar year thereafter, and subject to subsection (j), the county auditor shall distribute to each eligible charter school in the manner provided under this section an amount of revenue received from a tax levy imposed by a school corporation under this chapter.

### B34. IC 20-46-1-21 (operating referendum sharing, four counties)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-1-21
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-1-21
- File: m-ic20-2026.txt
- Note: History: P.L.189-2023; P.L.68-2025; P.L.159-2026, SEC.22. What the 2026 amendment changed was not read.

**Fact:** Applies to resolutions after May 10, 2023 in four counties, not to levies first imposed after 2027

> (1) except as provided in subdivision (2), applies to revenue received from a resolution that is approved by the governing body to impose a referendum levy under section 8 or 8.5 of this chapter after May 10, 2023, for a school corporation located in: (A) Lake County; (B) Marion County; (C) St. Joseph County; or (D) Vanderburgh County; through the full term of the referendum levy; and (2) does not apply to revenue received from a referendum levy if: (A) the governing body of the school corporation approves the referendum levy in a resolution adopted under section 8 or 8.5 of this chapter; and (B) the referendum levy is imposed for the first time with property taxes first due and payable in a calendar year beginning after December 31, 2027.

### B35. IC 20-46-1-22 (operating referendum sharing, statewide new levies)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-1-22
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-1-22
- File: m-ic20-2026.txt
- Note: History shows P.L.23-2026.

**Fact:** First payable after December 31, 2027

> (a) This section applies to revenue received from a referendum levy if both of the following apply: (1) The: (A) governing body of the school corporation approves the referendum levy in a resolution adopted under section 8 or 8.5 of this chapter; and (B) resulting referendum levy is imposed for the first time with property taxes first due and payable in a calendar year beginning after December 31, 2027.

## B: Referendums

### B36. IC 20-46-1-8 (purposes of an operating referendum)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-1-8
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-1-8
- File: m-ic20-2026.txt

**Fact:** Two purposes: educational duty, or replacing circuit breaker losses

> (1) The governing body of the school corporation determines that it cannot, in a calendar year, carry out its public educational duty unless it imposes a referendum tax levy under this chapter. (2) The governing body of the school corporation determines that a referendum tax levy under this chapter should be imposed to replace property tax revenue that the school corporation will not receive because of the application of the credit under IC 6-1.1-20.6.

### B37. IC 20-46-1-10 (ballot question)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-1-10
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-1-10
- File: m-ic20-2026.txt

**Fact:** Question states years, rate, maximum annual levy, median-home increase

> "Shall ________ (insert the name of the school corporation) increase property taxes paid to the school corporation for no more than ______ (insert the number of years immediately following the holding of the referendum) years for the purpose of funding _______ (insert a brief description of the purposes) by imposing a property tax rate that does not exceed ______ (insert property tax rate) and results in a maximum annual amount that does not exceed ______ (insert maximum amount of annual levy).

### B38. IC 20-46-1-11 (maximum length)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-1-11
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-1-11
- File: m-ic20-2026.txt

**Fact:** Seven years before July 1, 2017; eight after

> Except as provided in section 10.1(c) of this chapter, the voters in a referendum may not approve a levy that is imposed for more than the following: (1) For a referendum before July 1, 2017, seven (7) years. (2) For a referendum after June 30, 2017, eight (8) years. However, a levy may be reimposed or extended under this chapter.

### B39. IC 20-46-1-14 (date)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-1-14
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-1-14
- File: m-ic20-2026.txt

**Fact:** Next general election; certify by noon August 1

> The referendum shall be held in the next general election, as provided under IC 3-10-9-3(b), in which all the registered voters who are residents of the appellant school corporation are entitled to vote after certification of the question. The certification of the question must occur not later than noon August 1.

### B40. IC 20-46-1-19 (wait after a failed question)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-1-19
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-1-19
- File: m-ic20-2026.txt

**Fact:** 700 days, or 350 with a petition

> another referendum under this section may not be held earlier than: (A) except as provided in clause (B), seven hundred (700) days after the date of the referendum; or (B) three hundred fifty (350) days after the date of the referendum, if a petition that meets the requirements of subsection (b) is submitted to the county auditor.

### B41. IC 20-46-9-5 (school safety referendum cap)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-9-5
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-9-5
- File: m-ic20-2026.txt

**Fact:** At most $0.10 per $100

> A school corporation may impose a school safety referendum tax levy for the school corporation's fund in the amount allowed under sections 6 through 19 of this chapter, but the amount may not exceed ten cents ($0.10) on each one hundred dollars ($100) of assessed valuation.

### B42. IC 20-46-9-12 (school safety maximum length)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-46-9-12
- Accessed: 2026-12-29
- Pinpoint: IC 20-46-9-12
- File: m-ic20-2026.txt

**Fact:** Eight years

> The voters in a referendum may not approve a levy that is imposed for more than eight (8) years. However, a levy may be reimposed or extended under this chapter.

### B43. IC 6-1.1-20-1.1 (controlled project)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20-1.1
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20-1.1
- File: m-ic6-2026.txt

**Fact:** Debt rate above $0.40 makes any school bond or lease project controlled (after June 30, 2025)

> (c) This subsection applies to a project for which an ordinance or resolution making a preliminary determination to issue bonds or enter into a lease is adopted after June 30, 2025. If subsection (a)(1) and subsection (a)(3) through (a)(9) are not applicable, the term includes any project to be financed by bonds or a lease, including a project that does not otherwise meet the threshold amount provided in subsection (a)(2), if: (1) in the case of a school corporation, the school corporation's total debt service tax rate is more than forty cents ($0.40) per one hundred dollars ($100) of assessed value;

### B44. IC 6-1.1-20-3.1 (petition and remonstrance)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20-3.1
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20-3.1
- File: m-ic6-2026.txt

**Fact:** School rate over $0.40 and not over $0.70

> (i) school corporation, the school corporation's total debt service tax rate is more than forty cents ($0.40) per one hundred dollars ($100) of assessed value, but not more than seventy cents ($0.70) per one hundred dollars ($100) of assessed value;

### B45. IC 6-1.1-20-3.5 (referendum triggers and dollar thresholds)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20-3.5
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20-3.5
- File: m-ic6-2026.txt
- Note: The dollar thresholds for 2026 and 2027 are published only in the Indiana Register (iar.iga.in.gov), not opened.

**Fact:** School academic building: threshold is the lesser of an amount that grows with the quotient

> In the case of an ordinance or resolution adopted after December 31, 2017, and before January 1, 2019, making a preliminary determination to issue bonds or enter into a lease for the project, the threshold amount is fifteen million dollars ($15,000,000). In the case of an ordinance or resolution adopted in a calendar year after December 31, 2018, making a preliminary determination to issue bonds or enter into a lease for the project, the threshold amount is an amount (as determined by the department of local government finance) equal to the result of the maximum levy growth quotient determined under IC 6-1.1-18.5-2 for the year multiplied by the threshold amount determined under this item for the preceding calendar year.

**Fact:** or 1 percent of gross assessed value

> (ii) An amount equal to one percent (1%) of the total gross assessed value of property within the political subdivision on the last assessment date, if that total gross assessed value is more than one billion dollars ($1,000,000,000), or ten million dollars ($10,000,000), if the total gross assessed value of property within the political subdivision on the last assessment date is not more than one billion dollars ($1,000,000,000).

**Fact:** School rate over $0.70: referendum

> (i) in the case of a school corporation, the school corporation's total debt service tax rate is more than seventy cents ($0.70) per one hundred dollars ($100) of assessed value;

### B46. Controlled Project Referendum (web page)

- Type: agency document
- Issuing body: DLGF
- Date: undated
- URL: https://www.in.gov/dlgf/referendum-information/controlled-project-referendum
- Accessed: 2026-12-29
- Pinpoint: threshold notes
- File: b-cpr-page.txt

**Fact:** The page still shows the 2023 amount; do not use it as current

> Note that the amount of $18,318,651 stated above applies to the expected cost of a project for which there is a preliminary determination made in 2023.

### Referendum counts from DLGF's three lists (researcher's tally of "Results:" lines, not a DLGF figure)

Operating: 129 passed, 4 "approved", 57 failed (plus one blank result, November 2025, and one "was not included on ballot"). School safety: 2 passed, 2 failed. Controlled projects (the list also carries a few non-school entries): 50 passed, 1 approved, 38 failed, 2 blank, 1 not on ballot. The lists start in November 2009.

| Election | Operating passed / held | Safety passed / held | Controlled passed / held |
|---|---|---|---|
| November 2009 | 3 / 5 | 0 | 2 / 5 |
| May 2010 | 5 / 7 | 0 | 3 / 7 |
| November 2010 | 4 / 13 | 0 | 2 / 5 |
| May 2011 | 2 / 5 | 0 | 1 / 2 |
| November 2011 | 1 / 1 | 0 | 1 / 3 |
| May 2012 | 3 / 3 | 0 | 3 / 5 |
| November 2012 | 1 / 3 | 0 | 0 |
| May 2013 | 3 / 4 | 0 | 3 / 4 |
| November 2013 | 0 / 2 | 0 | 1 / 2 |
| May 2014 | 8 / 8 | 0 | 1 / 2 |
| November 2014 | 0 / 1 | 0 | 0 / 1 |
| May 2015 | 7 / 10 | 0 | 5 / 7 |
| November 2015 | 2 / 4 | 0 | 2 / 3 |
| May 2016 | 6 / 8 | 0 | 2 / 2 |
| November 2016 | 6 / 7 | 0 | 5 / 5 |
| May 2017 | 6 / 8 | 0 | 2 / 2 |
| November 2017 | 3 / 3 | 0 | 2 / 3 |
| May 2018 | 8 / 8 | 0 | 4 / 5 |
| November 2018 | 7 / 9 | 0 | 1 / 4 |
| May 2019 | 6 / 8 | 0 | 0 / 2 |
| November 2019 | 3 / 6 | 1 / 1 | 3 / 6 |
| June 2020 | 11 / 12 | 0 / 1 | 5 / 5 |
| November 2020 | 3 / 4 | 0 | 0 |
| May 2021 | 0 / 1 | 0 | 0 |
| November 2021 | 1 / 2 | 0 | 0 |
| May 2022 | 6 / 6 | 0 | 1 / 3 |
| November 2022 | 4 / 7 | 0 | 0 / 1 |
| May 2023 | 6 / 9 | 0 | 1 / 1 |
| November 2023 | 6 / 9 | 1 / 2 | 0 / 1 |
| May 2024 | 3 / 4 | 0 | 0 |
| November 2024 | 1 / 3 | 0 | 1 / 1 |
| May 2025 | 4 / 5 | 0 | 0 / 2 |
| November 2025 | 4 / 5 | 0 | 0 |
| May 2026 | 0 | 0 | 0 |

Entries with a blank or "not on ballot" result are not counted. The controlled project list's top block (its November 2024, November 2020 and November 2016 headings) holds township reorganization and transit questions, so controlled project counts for those three elections include non-school items. Recheck any year before printing it.

### Example districts

| District | Election | Type | Rate or amount | Result |
|---|---|---|---|---|
| Hammond | Nov 2017 | operating | $0.44 | passed |
| Hammond | Nov 2017 | construction | up to $110,625,000; +$0.3598 debt rate | passed |
| Hammond | Nov 2023 | operating extension | $0.44 | failed |
| Hammond | Nov 2023 | construction | $84,220,000 | failed |
| Gary | May 2015 | operating | $0.41 | failed |
| Gary | Nov 2016 | operating | $0.4750 | failed |
| Gary | Nov 2020 | operating | $0.5620 (revised from $0.4660) | passed |
| Carmel Clay | May 2010 | operating | $0.16 | passed |
| Carmel Clay | May 2017 | operating | $0.19 | passed |
| Carmel Clay | Nov 2019 | school safety | $0.05 | passed |
| Carmel Clay | Nov 2023 | operating extension | $0.19 | passed |
| Hamilton Southeastern | Nov 2009 | operating list | $5,500,000 (type of amount not stated) | passed |
| Hamilton Southeastern | Nov 2010 | construction | not stated on list | passed |
| Hamilton Southeastern | May 2013 | construction | not stated on list (determination not opened) | passed |
| Hamilton Southeastern | May 2016 | operating | $0.2275 | passed |
| Hamilton Southeastern | Nov 2023 | operating extension | $0.1995 (from $0.2275) | passed |
| Indianapolis | Nov 2018 | operating | $0.1960 | passed |
| Indianapolis | Nov 2018 | construction | up to $52,000,000; max +$0.0332 | passed |
| Indianapolis | May 2023 | construction | $410,000,000; $0.2066 | passed |
| Randolph Southern | none listed |  |  |  |

Rates come from the DLGF determinations (proposed question); the result comes from the list. No November 2026 results are posted on any of the three lists (the latest heading is May 2026, "No referendums").

### B47. Historic school tax levy (operating) referenda: example districts

- Type: agency document
- Issuing body: DLGF
- Date: page as fetched
- URL: https://www.in.gov/dlgf/referendum-information/historic-school-tax-levy-referenda
- Accessed: 2026-12-29
- Pinpoint: entries under each election heading
- File: b-ref-operating.txt
- Note: Election heading precedes each block in the file.

**Fact:** Carmel Clay, November 2023: passed

> Carmel-Clay Schools, Hamilton County Findings and Final Determination on Proposed Ballot Question Auditor's Certificate Resolution Revenue Spending Plan Results: PASSED (certified)

**Fact:** Hamilton Southeastern, November 2023: passed

> Hamilton Southeastern Schools, Hamilton County Findings and Final Determination on Proposed Ballot Question Auditor's Certificate Resolution Revenue Spending Plan Results: PASSED (certified)

**Fact:** Hammond, November 2023: failed

> School City of Hammond, Lake County Findings and Final Determination on Proposed Ballot Question Auditor's Certificate Resolution Revenue Spending Plan Results: FAILED (certified)

**Fact:** Gary, November 2020: passed

> Gary Community School Corporation, Lake County Findings and Final Determination on Proposed Ballot Question Findings and Final Determination on Proposed Ballot Question Amended Results: Passed (certified)

**Fact:** Indianapolis Public Schools, November 2018: passed

> Indianapolis Public Schools, Marion County ​Findings and Final Determination on Proposed Ballot Question Results: PASSED (certified)

**Fact:** Hammond, November 2017: passed

> School City of Hammond, Lake County Findings and Final Determination on Proposed Ballot Question Results: PASSED

**Fact:** Carmel Clay, May 2017: passed

> Carmel Clay Schools, Hamilton County Findings and Final Determination on Proposed Ballot Question Results: PASSED

**Fact:** Gary, November 2016: failed

> Gary Community Schools, Lake County Findings and Final Determination on Proposed Ballot Question Results: FAILED

**Fact:** Hamilton Southeastern, May 2016: passed

> Hamilton Southeastern Schools, Hamilton County Findings and Final Determination on Proposed Ballot Question Results: PASSED

**Fact:** Gary, May 2015: failed

> Gary Community Schools Corporation, Lake County Findings and Final Determination on Proposed Ballot Question Findings and Final Determination on Proposed Ballot Question - Amended Results: FAILED

**Fact:** Carmel Clay, May 2010: $0.16, passed

> Carmel Clay Schools, Hamilton County - May 4, 2010 $0.16 on each $100 of assessed value Results: PASSED

**Fact:** Hamilton Southeastern, November 2009: $5,500,000, passed

> Hamilton Southeastern Schools, Hamilton County - November 10, 2009 $5,500,000 Results: PASSED

### B48. Historic school safety referenda: example districts

- Type: agency document
- Issuing body: DLGF
- Date: page as fetched
- URL: https://www.in.gov/dlgf/referendum-information/historic-school-safety-referenda
- Accessed: 2026-12-29
- Pinpoint: entries under each election heading
- File: b-ref-safety.txt
- Note: Election heading precedes each block in the file.

**Fact:** Carmel Clay, November 2019: passed

> Carmel Clay School Corporation, Hamilton County Findings and Final Determination on Proposal Ballot Question Results: PASSED

### B49. Historic controlled project referenda: example districts

- Type: agency document
- Issuing body: DLGF
- Date: page as fetched
- URL: https://www.in.gov/dlgf/referendum-information/historic-controlled-project-referenda
- Accessed: 2026-12-29
- Pinpoint: entries under each election heading
- File: b-ref-controlled.txt
- Note: Election heading precedes each block in the file.

**Fact:** Hammond, November 2023: failed

> School City of Hammond, Lake County Findings and Final Determination on Proposed Ballot Question Auditor's Certificate Resolution Information Filing Results: FAILED (certified)

**Fact:** Indianapolis, May 2023: passed

> Indianapolis Public Schools, Marion County Findings and Final Determination on Proposed Ballot Question Auditor's Certificate Auditor's Calculations Information Filing Results: PASSED (certified)

**Fact:** Indianapolis, November 2018: passed

> Indianapolis Public School Corporation, Marion County Information Filing Findings and Final Determination on Proposed Ballot Question Results: PASSED (certified)

**Fact:** Hammond, November 2017: passed

> School City of Hammond, Lake County Information Filing Findings and Final Determination on Proposed Ballot Question Results: PASSED

**Fact:** Hamilton Southeastern, May 2013: passed

> Hamilton Southeastern Schools, Hamilton County Information Filing Findings and Final Determination on Proposed Ballot Question Results: PASSED

**Fact:** Hamilton Southeastern, November 2010: passed

> Hamilton Southeastern Schools, Hamilton County - November 2, 2010 Results: PASSED

### B50. Determination: Carmel Clay operating, 2023

- Type: agency document
- Issuing body: DLGF
- Date: July 14, 2023
- URL: https://www.in.gov/dlgf/files/referendum-documentation2/Referendum-Determination-Operating-Carmel-Clay-School-Corporation.pdf
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-carmel2023.txt

**Fact:** Extension at $0.19, eight years

> Shall Carmel Clay Schools continue to impose increased property taxes paid to the school corporation by homeowners and businesses for eight (8) years immediately following the holding of the referendum for the purpose of retaining and attracting teachers, educational staff, and other support staff and fund educationally related programs at the current maximum referendum tax rate of $0.19 per one hundred dollars ($100) of assessed valuation?

### B51. Determination: Hamilton Southeastern operating, 2023

- Type: agency document
- Issuing body: DLGF
- Date: July 25, 2023
- URL: https://www.in.gov/dlgf/files/referendum-documentation2/Referendum-Determination-Operating-Hamilton-Southeastern-Schools.pdf
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-hse2023.txt

**Fact:** Extension, rate from $0.2275 to $0.1995

> Shall Hamilton Southeastern Schools continue to impose increased property taxes paid to the school corporation by homeowners and businesses for eight (8) years immediately following the holding of the referendum for the purpose of funding academic and educationally related programs, maintaining class sizes, retaining and attracting of teachers, essential safety initiatives, and changing the previously approved maximum referendum tax rate from $0.2275 to $0.1995?

### B52. Determination: Hammond operating, 2023

- Type: agency document
- Issuing body: DLGF
- Date: July 6, 2023
- URL: https://www.in.gov/dlgf/files/referendum-documentation2/Referendum-Determination-Operating-School-City-of-Hammond.pdf
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-hammond2023.txt

**Fact:** Extension at $0.44

> Shall the School City of Hammond continue to impose increased property taxes paid to the school corporation by homeowners and businesses for eight (8) years immediately foil owing the holding of the referendum for the purpose of funding the Renew Our Hammond Schools - Invest in Our Community Program consisting of teaching positions, staff positions, educational programs, school programs, school bus transportation programs, school health, equity, safety, and security programs at a continued property tax rate of $0.44?

### B53. Determination: Hammond construction, 2023

- Type: agency document
- Issuing body: DLGF
- Date: July 2023
- URL: https://www.in.gov/dlgf/files/referendum-documentation2/Referendum-Determination-Construction-School-City-of-Hammond.pdf
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-hammond-con-a.txt

**Fact:** $84,220,000 question

> Corporation may issue bonds or enter into a lease for the renovation, improvement, construction of additions, equipping and general improvements at academic buildings of the school corporation, including but not limited to renovations and additions at Hammond Central High School and Morton High School, which is estimated to cost $84,220,000 over twenty-five (25) years.

### B54. Determination: Indianapolis construction, 2023

- Type: agency document
- Issuing body: DLGF
- Date: February 13, 2023
- URL: https://www.in.gov/dlgf/files/referendum-documentation2/Referendum-Determination-Construction-Indianapolis-Public-Schools.pdf
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-ips-con-a.txt

**Fact:** $410,000,000 over 30 years

> which is estimated to cost $410,000,000 over thirty (30) years.

**Fact:** Rate if it passed

> The Marion County Auditor’s certification represents that the tax rate to be imposed should the referendum succeed is $0.2066.

### B55. Determination: Gary operating (revised), 2020

- Type: agency document
- Issuing body: DLGF
- Date: July 31, 2020
- URL: https://www.in.gov/dA/aec17f688a/Referendum-Determination-Operating-Gary-AMENDED.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-gary-amended.txt

**Fact:** Revised rate $0.5620, eight years

> "For the eight (8) calendar years immediately following the holding of the referendum, shall the Gary Community School Corporation impose a property tax rate that does not exceed fifty six and twenty hundredths cents ($0.5620)

### B56. Determination: Indianapolis operating, 2018

- Type: agency document
- Issuing body: DLGF
- Date: July 2018 (OCR)
- URL: https://www.in.gov/dA/66fd1e5c0e/Referendum-Determination-Operating-Indianapolis-Public-Schools.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-ips-op2018.txt

**Fact:** Proposed rate $0.1960

> nineteen and six tenths cents ($0.1960)

### B57. Estimated Referendum Levy certification: Indianapolis Public Schools

- Type: agency document
- Issuing body: DLGF
- Date: November 26, 2018
- URL: https://www.in.gov/dA/603103ecc3/Results-Calculation-Marion-County-Indianapolis-Public-Schools-operating.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: whole page
- File: b-ref-ips-opcalc.txt

**Fact:** Passed November 2018 at $0.1960, about $29,208,078 in 2019, through 2026

> The Department certifies that Indianapolis Public School Corporation (“School Corporation”) is permitted by law to levy a property tax of approximately $29,208,078 at a rate of $0.1960 per $100 of assessed valuation in 2019. The School Corporation is permitted by law to continue to levy the general fund operating referendum tax at a maximum rate of $0.1960 per $100 of assessed valuation through 2026.

### B58. Determination: Indianapolis construction, 2018

- Type: agency document
- Issuing body: DLGF
- Date: July 2018 (OCR)
- URL: https://www.in.gov/dA/7534f794b9/Referendum-Determination-Construction-Indianapolis-Public-School-Corporation.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-ips-con-b.txt

**Fact:** Cost and rate

> which is estimated to cost not more than $52,000,000 and is estimated to increase the property tax rate for debt service by a maximum of $0.0332 per $100 of assessed valuation. 2. Under Indiana law, the voters in the area served by the Corporation will vote in a referendum to approve or deny borrowing for the project and raise property taxes to support it. 3. Indiana law governs the format and wording of the ballot question for the referendum. Indiana Code 6-1.1-20-3.6(c). 4. Under Indiana law, "the following question shall be submitted to the eligible voters at the election": (insert the name of the political subdivision) issue bonds or enter into a lease to finance (insert a brief description of the controlled project), which is estimated to cost not more than (insert the total cost of the project) and is estimated to increase the property tax rate for debt service by (insert increase in tax rate as determined by the department of local government finance)?" Indiana Code 6-1.1-20-3.6(c) (emphasis added). 5. The ballot question then must contain three parts: • a brief description of the project; • the estimated total project cost; and Page 1 of 3 • the estimated tax rate increase for the project. 6. The law requires the Department of Local Government Finance ("Department") to determine the estimate of the tax rate increase. 7. The law also requires the Department to either approve the ballot language or recommend that it be modified to ensure that the description of the controlled project is accurate and not biased. 8. On July 20, 2018, the Department received an e-mail from the Marion County Election Board containing the Corporation's proposed question. 9. The Board requested that the Department review this proposed question: "Shall Indianapolis Public Schools issue bonds or enter into a lease to finance the IPS Safety and Modernization Project, which includes renovating and improving school facilities, making security and safety enhancements, and upgrading campus technology and equipment, which is estimated to cost not more than $52,000,000 and is estimated to increase the property tax rate for debt service by a maximum of $0.0332 per $100 of assessed valuation?

### B59. Determination: Hammond construction, 2017

- Type: agency document
- Issuing body: DLGF
- Date: August 1, 2017 (OCR)
- URL: https://www.in.gov/dA/5c90e89fad/Referendum-Determination-Construction-School-City-of-Hammond.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-hammond-con-b.txt

**Fact:** Cost and rate

> which is estimated to cost not more than $110,625,000 and is estimated to increase the property tax rate for debt service by $0.3598 per $100 of assessed valuation?

### B60. Determination: Hammond operating, 2017

- Type: agency document
- Issuing body: DLGF
- Date: June 2017 (OCR)
- URL: https://www.in.gov/dA/508d3dac6d/Referendum-Determination-Operating-School-City-of-Hammond.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-hammond-b.txt

**Fact:** Proposed rate $0.44

> forty-four cents ($0.44)

### B61. Determination: Carmel Clay operating, 2017

- Type: agency document
- Issuing body: DLGF
- Date: February 2017 (OCR)
- URL: https://www.in.gov/dA/2899efe24e/Referendum-Determination-Operating-Carmel-Clay-Schools.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-carmel-b.txt

**Fact:** Proposed rate $0.19

> nineteen cents ($0.19)

### B62. Determination: Carmel Clay school safety, 2019

- Type: agency document
- Issuing body: DLGF
- Date: July 2019 (OCR)
- URL: https://www.in.gov/dA/781093b43a/Referendum-Determination-School-Safety-Carmel-Clay-School-Corporation.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-carmel-safety.txt

**Fact:** Rate not above $0.05

> establishing a school safety referendum tax levy with a tax rate not to exceed five cents ($0.05) per one hundred dollars ($100) of assessed value.

### B63. Determination: Gary operating, 2016

- Type: agency document
- Issuing body: DLGF
- Date: July 2016 (OCR)
- URL: https://www.in.gov/dA/a52d69da8a/Referendum-Determination-Operating-Gary-Community-Schools.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-gary-b.txt

**Fact:** Proposed rate $0.4750

> Forty-Seven and One-Half cents ($0.4750)

### B64. Determination: Gary operating (revised), 2015

- Type: agency document
- Issuing body: DLGF
- Date: February 2015 (OCR)
- URL: https://www.in.gov/dA/d4abe3e555/Referendum_-_Determination_-_Operating_Revised_-_Gary_Community_School_Corporation.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-gary-d.txt

**Fact:** Proposed rate $0.41

> forty-one cents ($0.41)

### B65. Determination: Hamilton Southeastern operating, 2016

- Type: agency document
- Issuing body: DLGF
- Date: January 2016 (OCR)
- URL: https://www.in.gov/dA/e519fe8789/Referendum_-_Determination_-_Operating_-_HSE_Schools.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: findings and proposed question
- File: b-ref-hse2016.txt

**Fact:** Proposed rate $0.2275 (submitted January 26, 2016; the scan misprints the year as 2015)

> twenty-two and three quarters cents ($0.2275)

## B: Buildings and school safety

### B66. IC 20-49-4-7 (Common School Fund construction advances: who qualifies)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-49-4-7
- Accessed: 2026-12-29
- Pinpoint: IC 20-49-4-7
- File: m-ic20-2026.txt

**Fact:** Districts after a disaster, in the lowest 40 percent of value per student, or with old high-rate advances; charters

> (1) The purchase, lease, or financing of land, the construction and equipping of school buildings, and the remodeling, repairing, or improving of school buildings by a school corporation: (A) that sustained a loss from a disaster; (B) whose assessed valuation per current ADM is within the lowest forty percent (40%) of assessed valuation per current ADM when compared with all school corporation assessed valuation per current ADM; or (C) with an advance under this chapter outstanding on July 1, 1993, that bears interest of at least seven and one-half percent (7.5%). (2) The purchase, lease, or financing of land, the construction and equipping of school buildings, and the remodeling, repairing, or improving of school buildings by a charter school.

### B67. IC 20-49-4-9 (priority)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-49-4-9
- Accessed: 2026-12-29
- Pinpoint: IC 20-49-4-9
- File: m-ic20-2026.txt

**Fact:** Least assessed value per student first

> Priority of advances for school building construction programs shall be made to school corporations that have the least amount of assessed valuation per current ADM.

### B68. IC 20-49-4-13 (maximum advance)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-49-4-13
- Accessed: 2026-12-29
- Pinpoint: IC 20-49-4-13
- File: m-ic20-2026.txt

**Fact:** Greater of $15,000,000 or $15,000 per student

> An advance to a school corporation or charter school for any school building construction program may not exceed the greater of the following: (1) Fifteen million dollars ($15,000,000). (2) The product of fifteen thousand dollars ($15,000) multiplied by the number of students accommodated as a result of the school building construction program.

### B69. IC 20-49-4-15 (term and interest)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-49-4-15
- Accessed: 2026-12-29
- Pinpoint: IC 20-49-4-15
- File: m-ic20-2026.txt

**Fact:** 25 years

> Money advanced to a school corporation or charter school for a school building construction program may be advanced for a period not exceeding twenty-five (25) years.

**Fact:** Interest at most 7.5 percent

> (1) the established interest rate or rates do not exceed seven and one-half percent (7.5%);

### B70. FY2027 Secured School Safety Grant Notice of Funding Opportunity

- Type: agency document
- Issuing body: Indiana Department of Homeland Security
- Date: FY2027
- URL: https://www.in.gov/dhs/files/FY2027-SSSG-NOFO-v2.pdf
- Accessed: 2026-12-29
- Pinpoint: program synopsis and match requirement
- File: b-sssg-nofo.txt

**Fact:** Period September 1, 2026 to August 31, 2027

> The period of performance for the FY27 SSSG is Sept. 1, 2026 – Aug. 31, 2027.

**Fact:** Matching grant to school corporations, charters, private schools

> The SSSG program is an allocated state fund that provides matching grants to school corporations, accredited non-public (i.e., private) schools, charter schools and coalitions of school corporations.

**Fact:** Up to $100,000, with a local match by size and request

> may apply for up to $100,000 in grant funds. If the school chooses to apply for grant funding, it will be required to match the grant funds at a percentage related to the school’s ADM or pupil enrollment and the amount of grant funding requested.

### B71. 2025 budget act (HEA 1001), school safety lines

- Type: public act
- Issuing body: General Assembly; State Budget Agency copy
- Date: 2025
- URL: https://www.in.gov/dA/bfa314bcf8/HB1001_CCR_v4.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: Indiana Secured School Safety appropriation
- File: m-hea1001-2025.txt

**Fact:** Appropriated $27,100,000 in each of FY 2026 and FY 2027

> INDIANA SECURED SCHOOL SAFETY Total Operating Expense 27,100,000 27,100,000

## B: State control

### B72. IC 6-1.1-20.3-6.5 (when a school corporation may be designated distressed)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.3-6.5
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.3-6.5
- File: m-ic6-2026.txt

**Fact:** Severe effect of circuit breaker credits is a ground

> (8) The political subdivision has been severely affected, as determined by the board, as a result of granting the property tax credits under IC 6-1.1-20.6.

### B73. IC 6-1.1-20.3-6.8 (Gary)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.3-6.8
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.3-6.8
- File: m-ic6-2026.txt

**Fact:** Gary designated by statute

> (d) The Gary Community School Corporation is designated as a distressed political subdivision for purposes of this chapter until the school corporation's designation as a distressed political subdivision is terminated as provided in section 13(b) of this chapter.

### B74. IC 6-1.1-20.3-13 (ending the designation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/6#6-1.1-20.3-13
- Accessed: 2026-12-29
- Pinpoint: IC 6-1.1-20.3-13
- File: m-ic6-2026.txt

**Fact:** Conditions

> (1) The political subdivision has achieved and maintained financial solvency for a period of at least two (2) years, including the following: (A) Maintaining a structurally balanced budget for at least two (2) years.

### B75. Gov. Holcomb commends Gary Community School Corporation for regaining local control

- Type: agency document
- Issuing body: Office of the Governor
- Date: June 28, 2024
- URL: https://events.in.gov/event/gov-holcomb-commends-gary-community-school-corporation-for-regaining-local-control-due-to-financial-stability
- Accessed: 2026-12-29
- Pinpoint: press release
- File: b-gary-release.txt

**Fact:** Oversight ended effective July 1 (2024)

> The Distressed Unit Appeal Board (DUAB) unanimously approved a resolution to dissolve state oversight of the Gary Community School Corporation, effective July 1.

**Fact:** Seven-year designation

> This will mark the end of a seven-year designation as a distressed political subdivision that required state oversight by DUAB.

**Fact:** Reason: operating deficit of more than $20 million; SEA 567 of 2017

> In 2017, under Senate Enrolled Act 567, the Gary Community School Corporation was designated as a distressed unit which required state oversight by the DUAB board due to an operating budget deficit that exceeded more than $20 million.

### B76. Gary Community School Corporation: Emergency Manager status report

- Type: agency document
- Issuing body: MGT Consulting, emergency manager, for the Distressed Unit Appeal Board
- Date: September 12, 2017
- URL: https://www.in.gov/duab/files/170912-Gary-Community-School-Corporation-Report.pdf
- Accessed: 2026-12-29
- Pinpoint: section I
- File: b-gary-mgt2017.txt
- Note: A contractor's report published by DUAB.

**Fact:** Emergency manager took control August 1, 2017

> On August 1, Dr. Hinckley and her team took control of the Corporation.

### B77. State Board of Finance agenda, June 30, 2026, with DUAB Resolution 2026-02

- Type: agency document
- Issuing body: State Board of Finance; Distressed Unit Appeal Board
- Date: resolution adopted May 12, 2026
- URL: https://www.in.gov/comptroller/files/State-Board-of-Finance-Agenda-6.30.26-AGENDA.pdf
- Accessed: 2026-12-29
- Pinpoint: p. 8
- File: b-sbf2026.txt
- Note: "I" for "1" in "January 1" is a scan reading in the file ("January I, 2018"). Whether the Board of Finance approved the extension was not found.

**Fact:** Muncie designated December 13, 2017, effective January 1, 2018

> DUAB on December 13, 2017, designated Muncie Community Schools ("the School Corporation") as a distressed political subdivision, with such designation effective January I, 2018, through DUAB Resolution 2017-3;

**Fact:** $12,000,000 Common School Fund loan, November 2018, due June 30, 2028

> to borrow $12,000,000.00 from the Indiana Common School Fund on November 20, 2018 (the "Loan"), with repayment to occur by June 30, 2028;

**Fact:** DUAB recommended extending to June 30, 2030

> rising operational costs and reductions in local revenue sources have led the School Corporation to petition DUAB to modify the repayment structure to extend the final repayment date to June 30, 2030;

### B78. DUAB Resolution 2018-4 (Muncie financial support)

- Type: agency document
- Issuing body: Distressed Unit Appeal Board
- Date: November 15, 2018
- URL: https://www.in.gov/duab/files/181115-Muncie-Schools-Resolution-on-MCS-Financial-Support.pdf
- Accessed: 2026-12-29
- Pinpoint: recitals
- File: b-muncie-res.txt

**Fact:** Ball State adopted its resolution May 16, 2018; designation ended effective July 1, 2018

> the BSU Board adopted such resolution on May 16, 2018; and WHEREAS, through DUAB Resolution 2018-1, DUAB terminated the School Corporation’s designation as a distressed political subdivision on June 4, 2018, with such termination being effective on July 1, 2018;

### B79. Muncie Community Schools presentation to DUAB

- Type: agency document
- Issuing body: Distressed Unit Appeal Board
- Date: May 1, 2017
- URL: https://www.in.gov/duab/files/DUAB-Presentation-05-01-17.pdf
- Accessed: 2026-12-29
- Pinpoint: Senate Enrolled Act 567 slides
- File: b-muncie-2017.txt

**Fact:** SEA 567 signed April 28, 2017 made Muncie "fiscally impaired"

> Signed by Governor Holcomb on April 28, 2017.

### B80. IC 20-23-18-4 (Muncie: end of designation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-23-18-4
- Accessed: 2026-12-29
- Pinpoint: IC 20-23-18-4
- File: m-ic20-2026.txt

**Fact:** Ball State relationship ends the distressed designation by July 1, 2018

> If the Ball State University board of trustees adopts a resolution to take advantage of the relationship between Ball State University and the Muncie Community school corporation and be governed by this chapter, the distressed unit appeal board shall terminate Muncie Community school corporation's designation as a distressed political subdivision by July 1, 2018.

### B81. IC 20-23-18-6 (Muncie governing board)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-23-18-6
- Accessed: 2026-12-29
- Pinpoint: IC 20-23-18-6
- File: m-ic20-2026.txt

**Fact:** Seven members appointed through Ball State from July 1, 2018

> (1) Beginning July 1, 2018, the governing body of the Muncie Community school corporation consists of seven (7) members.

## B: Indianapolis

### B82. June 2025 School Bulletin: new laws affecting schools

- Type: agency document
- Issuing body: State Board of Accounts
- Date: June 2025
- URL: https://www.in.gov/sboa/files/2025_June_School_Bulletin_1THJW.pdf
- Accessed: 2026-12-29
- Pinpoint: Public Law 232-2025 digest
- File: b-sboa-jun2025.txt

**Fact:** HEA 1515 is P.L.232-2025

> Public Law 232-2025, House Enrolled Act 1515 – Effective July 1, 2025

**Fact:** Alliance: facilities assessment and facilities and transportation plan

> Establishes the Indianapolis local education alliance and requires the alliance to conduct a school facilities assessment and establish a school facilities and transportation implementation plan.

### B83. Transportation/Facilities Pilot Program Guidance (HEA 1515)

- Type: agency document
- Issuing body: IDOE
- Date: 2025
- URL: https://www.in.gov/doe/files/HEA-1515_-Transportation_Facilities-Pilot-Program-guidance.pdf
- Accessed: 2026-12-29
- Pinpoint: purpose
- File: b-hea1515-pilot.txt

**Fact:** Three-year pilots, 2026-2029 (statewide, up to three applications each; not the Alliance)

> These three-year pilot programs (2026–2029) were created to support participating schools and school corporations in:

### B84. IC 20-25.3-1-1 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-1-1
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-1-1
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Purpose

> The Indianapolis public education corporation exists and shall operate for the public purpose of establishing a unified student transportation, school property, and school performance system within the geographic boundaries of the school city that maximizes the efficient use of taxpayer provided resources, respects the decision making of individual public schools and the school city, and creates the best conditions for student learning and success.

### B85. IC 20-25.3-2-6 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-2-6
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-2-6
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Participating schools

> (1) A school maintained by the school city. (2) The following that are located within the geographic boundaries of the school city: (A) A participating innovation network school. (B) A participating innovation network charter school. (C) A charter school.

### B86. IC 20-25.3-3-2 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-3-2
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-3-2
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Nine members, all appointed by the mayor: three charter leaders, three IPS board members, three with expertise

> (b) The corporation board is comprised of the following nine (9) members: (1) Three (3) members appointed by the mayor who: (A) are leaders of participating innovation network charter schools or charter schools located within the geographic boundaries of the school city; and (B) are not members of a charter school board of a charter school described in clause (A) who were appointed by the mayor. (2) Three (3) members appointed by the mayor who are members of the board of school commissioners. (3) Three (3) members appointed by the mayor who have: (A) expertise in management, capital planning, facilities, transportation, or logistics; or (B) experience in working with vulnerable student populations and communities.

**Fact:** Residency

> (c) All members of the corporation board must reside within the geographic boundaries of the school city.

### B87. IC 20-25.3-3-11 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-3-11
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-3-11
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** First appointments by March 31, 2026

> (1) The mayor shall appoint members to the corporation board not later than March 31, 2026.

### B88. IC 20-25.3-4-2 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-4-2
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-4-2
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** School property from 2028-2029 (subject to opt out)

> (1) Beginning with the 2028-2029 school year and subject to section 6(b) of this chapter, control the management and operation of school property.

**Fact:** Transportation from 2028-2029

> lead and oversee the provision of transportation of all students to and from participating schools within the geographic boundaries of the school city.

**Fact:** Property tax sharing formula

> (6) Develop and implement a formula that provides for the fair and equitable distribution of property taxes and other funds to the school city and participating schools.

**Fact:** Corporation share at most 3 percent

> The amount determined under this subsection may not exceed three percent (3%) of the total amount of revenue to be distributed

**Fact:** New corporation debt before July 1, 2027 needs the school board's resolution

> (c) The public education corporation may issue bonds, enter into leases, or otherwise incur indebtedness after March 31, 2026, and before July 1, 2027, only if the local board of school commissioners established by IC 20-25-3-1 first adopts a resolution approving the issuance of the bonds, entering into the lease, or incurring of indebtedness.

### B89. IC 20-25.3-4-3 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-4-3
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-4-3
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Closure processes in the performance framework

> (A) A process to close chronically low performing participating schools. (B) A process to close inefficient school buildings.

### B90. IC 20-25.3-4-6 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-4-6
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-4-6
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Charter schools and the school city may opt out of property management, losing debt and controlled project money

> (b) A participating school that is a charter school, including a participating innovation network charter school, or the school city, may elect to opt out of participation in the management and control of school property by the corporation board. If a participating school or school city elects to opt out under this subsection, the: (1) corporation board may not manage or control school property owned or leased by the participating school or school city; and (2) participating school or school city may not receive any money that is attributable to the following: (A) A debt service levy under IC 20-46-7. (B) A levy imposed under IC 6-1.1-20 for controlled projects.

### B91. IC 20-25.3-5-1 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-5-1
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-5-1
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Old debt stays with the school city

> (a) Any indebtedness, liabilities, and obligations incurred before April 1, 2026, by the school city or any participating school, remain the debt, liability, or obligation of the school city or participating school and do not become the debt, liability, or obligation of and may not be assumed by the corporation. The rights of the bondholders remain unchanged.

### B92. IC 20-25.3-5-3 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-5-3
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-5-3
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Budgets, rates and levies

> After March 31, 2026, the corporation has all the powers and shall perform all the duties assigned to the school city under IC 6-1.1-17 related to the fixing and reviewing of budgets, tax rates, and tax levies.

### B93. IC 20-25.3-5-4 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-5-4
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-5-4
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Controlled projects move to the corporation

> after March 31, 2026, the school city may not take any action under the procedures set forth in IC 6-1.1-20 and instead the corporation shall assume the powers and duties of the school city under IC 6-1.1-20 in the territory of the school city.

### B94. IC 20-25.3-5-5 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-5-5
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-5-5
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Operating referendum powers move; earlier levies run out their term

> (c) An operating referendum tax levy that is approved by the voters before April 1, 2026, shall continue to be imposed after March 31, 2026, through the end of the term and the school city shall continue to use the revenue from the operating referendum tax levy for the same purposes for which it was originally approved by the voters through the end of the term of the referendum.

### B95. IC 20-25.3-5-6 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-5-6
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-5-6
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Debt service levy: corporation from July 1, 2026, first for the January 1, 2027 assessment date

> beginning July 1, 2026, the corporation shall assume the powers and duties of the school city under IC 20-46-7 with respect to imposition of a debt service levy. Beginning with the January 1, 2027, assessment date, and for each assessment date thereafter, the corporation shall impose both: (1) an annual property tax levy in the territory of the school city sufficient to pay all obligations of the school city;

### B96. IC 20-25.3-5-7 (Indianapolis Public Education Corporation)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-25.3-5-7
- Accessed: 2026-12-29
- Pinpoint: IC 20-25.3-5-7
- File: m-ic20-2026.txt
- Note: Article 25.3 added by P.L.101-2026, SEC.12; read in full.

**Fact:** Operations levy: imposed by corporation, distributed to school city and charters

> beginning July 1, 2026, the corporation shall assume the powers and duties of the school city to impose a levy under IC 20-46-8. Beginning with the January 1, 2027, assessment date, and for each assessment date thereafter, the corporation shall impose an annual property tax levy in the territory of the school city.

## B: Reform history (timeline leads)

| Year | Event | Source |
|---|---|---|
| 1949 | not found (see Not found) |  |
| 1973 | State began setting maximum general fund levies; property tax system changed | NCES profile (secondary) |
| 1993 | New formula after the Lake Central lawsuit | NCES profile (secondary) |
| 2002 | Special session: sales tax 5 to 6 percent from December 1, 2002; referendum tax levy fund established | DOR 2002 summary; IDOE digest |
| 2008 | HEA 1001 (P.L.146-2008): sales tax 7 percent April 1; state takes general fund levy from 2009; referendum and petition process for buildings | DOR, SBA 2009, IDOE |
| 2010 | Caps put in the constitution by referendum, November 2 | county election report of the question; DLGF fact sheet |
| 2011 | Choice Scholarships (P.L.92-2011); budget formula changes toward money following the child | IDOE FY 2020 report; SBA 2011 |
| 2013 | Complexity becomes a separate grant; fiscal year basis | CEEP report (secondary) |
| 2015 | Complexity based on SNAP, TANF, foster care | CEEP report (secondary) |
| 2017 | HEA 1009 fund changes (P.L.244-2017), effective January 1, 2019 | IDOE digest |
| 2021 | Choice income limit 300 percent of lunch eligibility; 45 percent teacher pay rule | SBA 2021 |
| 2023 | Choice expanded; Academic Performance grant | SBA 2023 |
| 2025 | Choice universal from 2026-27; SEA 1 property tax changes | SBA 2025; DLGF |
| 2026 | Indianapolis Public Education Corporation (P.L.101-2026); HEA 1210 | code; DLGF |

### B97. State profile: Indiana (school finance programs, 1998-99)

- Type: secondary
- Issuing body: Neil D. Theobald and co-author (Indiana University), published by the National Center for Education Statistics
- Date: about 2001
- URL: https://nces.ed.gov/edfin/pdf/StFinance/Indiana.pdf
- Accessed: 2026-12-29
- Pinpoint: pp. 1-2
- File: b-nces-in.txt
- Note: Describes the law as of 1999.

**Fact:** 1993 formula answered a lawsuit

> The 1993 Indiana General Assembly developed this formula in response to a lawsuit that challenged the constitutionality of the state's previous school funding system (Lake Central v. State of Indiana, No. 56 C01-8704-CP81 (Newton Cir. Ct. 1987)).

**Fact:** Maximum general fund levies set each year since 1973

> Each year since 1973, the Indiana General Assembly has specified maximum general fund property tax levies for each school corporation.

**Fact:** State and local ratio changed from about 1:2 (1973) to 2:1 (1999)

> Indiana General Assembly changed the property tax system in 1973, the ratio of state to local funding in the General Fund was approximately 1:2; in 1999, the ratio of state to local funding in the General Fund was 2:1.

### B98. HB 1001ss (2002) provisions affecting the Department of Revenue

- Type: agency document
- Issuing body: Indiana Department of State Revenue
- Date: 2002
- URL: https://www.in.gov/dor/files/summary2002special.pdf
- Accessed: 2026-12-29
- Pinpoint: section 49
- File: b-dor2002.txt

**Fact:** Sales tax 5 to 6 percent, December 1, 2002

> SECTION 49. IC 6-2.5-2-2 DECEMBER 1, 2002. Establishes the sales tax break points for sales of less than $1.09 and increases the sales tax from 5% to 6%.

### B99. Property Tax Caps / Circuit Breaker Credits fact sheet

- Type: agency document
- Issuing body: DLGF
- Date: April 2024
- URL: https://www.in.gov/dlgf/files/240429-Fact-Sheet-Circuit-Breaker-Caps.pdf
- Accessed: 2026-12-29
- Pinpoint: p. 1
- File: b-dlgf-capsfact.txt

**Fact:** Caps apply from 2010 tax bills

> Beginning with 2010 tax bills, property owners have been entitled to a property tax cap or circuit breaker credit on the amount of property taxes over:

**Fact:** Caps do not change tax rates

> The property tax caps ensure that a property owner does not pay more than a fixed percent of the property’s gross assessed value, but the property tax caps do not change the local tax rate.

### B100. 2010 general election, Public Question: constitutional amendment (Hamilton County results)

- Type: agency document
- Issuing body: Hamilton County, Indiana
- Date: November 2, 2010
- URL: https://secure2.hamiltoncounty.in.gov/Elections/2010G/results/Public%20Question%20Const%20Amendment.htm
- Accessed: 2026-12-29
- Pinpoint: question text
- File: b-hamco2010.txt
- Note: County results only; statewide totals not opened.

**Fact:** Question text: caps in the constitution, referendum taxes excluded

> Shall property taxes be limited for all classes of property by amending the Constitution of the State of Indiana to do the following: (1) Limit a taxpayer�s annual property tax bill to the following percentages of gross assessed value: (A) 1% for an owner-occupied primary residence (homestead); (B) 2% for residential property, other than an owner-occupied primary residence, including apartments; (C) 2% for agricultural land; (D) 3% for other real property; and (E) 3% for personal property. The above percentages exclude any property taxes imposed after being approved by the voters in a referendum.

### B101. Equity Analyses of the 2015-2017 Indiana School Funding Formula

- Type: secondary
- Issuing body: Center for Evaluation and Education Policy (Sugimoto, 2016), posted by the State Board of Education
- Date: 2016
- URL: https://www.in.gov/sboe/files/CEEP-School-Finance-Report-2015-17-Biennium.pdf
- Accessed: 2026-12-29
- Pinpoint: definitions and data notes
- File: b-ceep.txt

**Fact:** Complexity became a separate grant in 2014 (2013 budget)

> As of 2014, funding associated with the Complexity Index is calculated as a separate Complexity Grant, rather than included in Basic Tuition Support.

**Fact:** 2013 budget (P.L.205-2013) moved reporting to fiscal years

> The state biennial budget in 2013 (PL 205-2013) made two changes to the school funding formula

**Fact:** 2015: complexity based on SNAP, TANF or foster care

> In 2015, the Complexity Grant reflected the percentage of students who receive assistance under I.C. 20-33-5 (textbook assistance). In 2016 and 2017, the Complexity Grant reflected the percentage of students who receive SNAP, TANF, or foster care

### B102. State of Indiana List of Appropriations, 2011

- Type: agency document
- Issuing body: State Budget Agency
- Date: 2011
- URL: https://www.in.gov/sba/files/ap_2011_all_t.pdf
- Accessed: 2026-12-29
- Pinpoint: "K-12 Education"
- File: b-ap2011.txt

**Fact:** FY 2012 and FY 2013 appropriations and formula simplification so money follows the child

> The General Assembly appropriated $6.26 billion for FY 2012 and $6.31 billion for FY 2013 for K-12 tuition support from the General Fund. On a calendar year basis, K-12 tuition support was increased 0.5% for 2012 and 1.0% for 2013. The school funding formula was simplified dramatically to better ensure that dollars more closely follow the child.

**Fact:** Scholarships for households within 150 percent of lunch eligibility

> Students who are within 150% of the qualification for free/reduced price lunch may receive 50% or 90% of their state tuition support as a scholarship to be used toward tuition at a non-public school of their choice.

### B103. State of Indiana List of Appropriations, 2021

- Type: agency document
- Issuing body: State Budget Agency
- Date: June 8, 2021
- URL: https://www.in.gov/sba/files/2021-WholeBudgetReport-1.pdf
- Accessed: 2026-12-29
- Pinpoint: K-12 summary
- File: b-br2021.txt

**Fact:** Choice eligibility to 300 percent; award 90 percent

> General Assembly expanded income eligibility for Choice Scholarships to 300% of the amount required for the individual to qualify for a free or reduced- price lunch. The Choice Scholarship award amount was also increased to 90% of state tuition support,

**Fact:** 45 percent teacher pay rule

> The budget requires school districts to direct at least 45% of their tuition support dollars to full- time teacher pay

### B104. State of Indiana List of Appropriations, 2023

- Type: agency document
- Issuing body: State Budget Agency
- Date: June 12, 2023
- URL: https://www.in.gov/sba/files/2023-TheWholeBudgetReport-8.pdf
- Accessed: 2026-12-29
- Pinpoint: K-12 summary
- File: b-br2023.txt

**Fact:** FY 2024 and 2025 tuition support; Choice expanded; new Academic Performance grant

> Assembly appropriated $8.84 billion for FY 2024 and $9.03 billion for FY 2025 for tuition support from the General Fund.

**Fact:** Choice and Academic Performance

> the General Assembly further expanded the Choice Scholarship program, provided new Academic Performance grant funding,

### B105. State of Indiana List of Appropriations, 2025

- Type: agency document
- Issuing body: State Budget Agency
- Date: June 9, 2025
- URL: https://www.in.gov/sba/files/TheWholeBudgetReport.pdf
- Accessed: 2026-12-29
- Pinpoint: K-12 summary, pp. 2-3
- File: b-budgetreport2025.txt

**Fact:** Choice universal from 2026/27

> General Assembly further expanded the Choice Scholarship program making it universal starting academic year 2026/27.

## B: What to watch

### B106. FY 2028-2029 Biennial Budget Instructions

- Type: agency document
- Issuing body: State Budget Agency
- Date: May 12, 2026
- URL: https://www.in.gov/sba/files/Operating-Budget-Instructions-FY28-29-1.pdf
- Accessed: 2026-12-29
- Pinpoint: memo and timeline
- File: b-instr-op.txt

**Fact:** Governor presents recommended budget in January 2027

> In January 2027, Secretary Hershman and I will present the Governor’s Recommended Budget to the General Assembly.

**Fact:** Calendar: hearings, forecasts, recommended budget January 11, 2027, April 2027 forecast

> November – December 2026 Budget Committee Hearings (Select Agencies) December 2026 Revenue & Medicaid Forecast Presentation January 11, 2027 Recommended Budget Presentation January – May 2027 General Assembly Budget Consideration April 2027 Updated Revenue & Medicaid Forecast Presentation

### B107. General Fund Revenue Forecast, Fiscal Years 2027, 2028 and 2029

- Type: agency document
- Issuing body: Revenue Forecast Technical Committee
- Date: December 18, 2026
- URL: https://www.in.gov/sba/files/2.%20Presentation%20to%20the%20State%20Budget%20Committee%20-%20December%2018,%202026.pdf
- Accessed: 2026-12-29
- Pinpoint: cover; total General Fund table; year-to-date slide
- File: b-forecast-dec2026.txt
- Note: Column order in the PDF: three years of actuals (21,484.6; 22,228.0; 23,739.6), growth, FY 2027 December 2025 forecast (23,782.1), FY 2027 December 2026 forecast (24,578.9), growth, difference, then FY 2028 and FY 2029. Confirm the column headings in the PDF before printing.

**Fact:** Presented December 18, 2026

> Presented to the State Budget Committee December 18, 2026

**Fact:** Total General Fund forecast (millions), December 2026: FY 2027 $24,578.9, FY 2028 $25,346.9, FY 2029 $26,268.8

> Total General Fund 21,484.6 22,228.0 23,739.6 6.8% 23,782.1 24,578.9 3.5% 796.8 3.4% 25,346.9 3.1% 26,268.8 3.6%

- The 2027-2029 budget page (https://www.in.gov/sba/budget-information/2027-2029-budget/) lists only the three instruction memos. The State Budget Committee hearing pages for October 29, November 9 and November 10, 2026 carry video parts only, no documents. No IDOE 2027-2029 request was found.
- Dated changes in the code: IC 6-1.1-20.6-9.9 and 20.6-14 expire January 1, 2027; IC 20-43 (the tuition support formula) expires June 30, 2027; IC 20-46-8-12 distributions and the new referendum sharing sections start 2028; article 25.3 control of property and transportation starts 2028-2029; homestead deduction changes run to 2031.

### B108. IC 20-43-1-1 (the formula article expires)

- Type: statute
- Issuing body: Indiana General Assembly, Indiana Code 2026
- Date: 2026 code, read December 29, 2026 (main session, owner's browser)
- URL: https://iga.in.gov/laws/2026/ic/titles/20#20-43-1-1
- Accessed: 2026-12-29
- Pinpoint: IC 20-43-1-1
- File: m-ic20-2026.txt
- Note: Amended most recently by P.L.213-2025, SEC.185.

**Fact:** Expiration

> This article expires June 30, 2027.

## B: Not found

- 1949 minimum foundation program: two searches (www.in.gov, nces.ed.gov, schoolfinancedata.org) returned only the 1949 desegregation law. No official or secondary text opened.
- Dollar thresholds for controlled projects for 2026 and 2027: searched DLGF memos, the DLGF referendum page (shows 2023) and the web twice; published only in the Indiana Register on an iga.in.gov host. A $6,868,664 figure for 2026 appeared in a search result (a city bond document) and was not opened; do not use it.
- DLGF statewide total of school losses across all funds: DLGF publishes county circuit breaker reports; only the operations-fund statewide totals (HEA 1242 report) were opened.
- DLGF 2025 memo "Legislation Affecting Deductions, Exemptions, and Credits" (June 12, 2025): the listed link returned 404. Its content is covered by the 2026 memo and the FAQ.
- November 2026 referendum results: not on DLGF's lists; the Indiana Election Division result site was not among the allowed sites.
- Indianapolis Local Education Alliance final report and recommendations: listed only on iga.in.gov.
- IDOE 2027-2029 budget request; 2027 session start date from an official source; prefiled 2027 school funding bills (open source for them is iga.in.gov).
- Randolph Southern: no entry on any of the three referendum lists (Randolph Central is a different corporation).
- A general state building aid program: none seen in the sources opened (advances are loans; safety grants are matching). That is not proof none exists.
- 2013 and 2015 State Budget Agency narrative reports: the 2013 introduction file extracted no K-12 text; the CEEP report is used instead.

## B: Needed from the owner

- https://iga.in.gov/publications/agency/reports/ilea (Alliance final report)
- https://iar.iga.in.gov/register/20250903-IR-050250431NRA (controlled project thresholds 2026; then the 2027 equivalent in the Indiana Register)
- P.L.146-2008, P.L.68-2025, P.L.157-2026 and P.L.159-2026 enrolled texts on iga.in.gov, only if the page needs the acts themselves
- Code sections not in the saved file: IC 6-1.1-12-37, 12-37.5, 12-47 (homestead deductions), IC 3-10-9-3 (referendum dates)
- 2027 session calendar and prefiled bills on iga.in.gov

## B: Conflicts

- Protected taxes and the supplemental homestead credit: the DLGF FAQ of June 2025 says debt service is not protected (B27); HEA 1210 changed this retroactively to January 1, 2026 (DLGF memo of May 27, 2026). Use the later text.
- Gary 2020: DLGF first approved $0.4660 (July 23), then a revised question at $0.5620 (July 31). The list marks the question passed without stating the rate.
- DLGF's controlled project page shows $18,318,651 (2023) and older rules; the code and the June 2025 memo control.
- Lake and St. Joseph exception: the statute still carries it for debt from before July 1, 2008; the IDOE digest says that as of taxes payable in 2020 no county is eligible. State both or leave out.
- Hamilton Southeastern 2016 determination is dated "January 26, 2015" at the signature but its heading and body say January 26, 2016.

## Part C. Constitution and courts

Built December 29, 2026. Downloads went through `dl/get.py`. Raw files are in `dl/c/`.

## C: Cautions

- **Bonner:** the opinion was not opened. Only the court's own one-sentence summary (C10) is verified. Do not state a date, vote, author, concurrence or dissent from this packet.
- **Nagy:** the opinion was not opened. The holding comes from the court's annual report (C6) and the State Board of Accounts' transcription (C7).
- **Meredith and Hoagland:** court-published excerpts (C9, C12), not the full opinions.
- **Article 10:** the Historical Bureau page (C2) is the 1851 text. Current section 1(f) is quoted from a reversed Tax Court opinion (C3). Subsections (g) and (h) are not verified here.
- **Lake Central:** secondary source only (C14).

## C: Sources

### C1. Indiana Constitution of 1851, article 8 (Education), Indiana Historical Bureau page

- Type: agency document (copy of the constitution)
- Issuing body: Indiana Historical Bureau
- Date: page undated; shows no amendment notes
- URL: https://www.in.gov/history/about-indiana-history-and-trivia/explore-indiana-history-by-topic/indiana-documents-leading-to-statehood/constitution-of-1851/article-8-education/
- Accessed: 2026-12-29
- Pinpoint: art. 8, sections 1, 2, 3, 7
- File: c-const-article-8-education.txt
- Note: The page is headed "Constitution of 1851" and gives no amendment dates. Compare with the General Assembly copy read by the main session.

**Fact:** Section 1, the education clause

> Section 1. Knowledge and learning, generally diffused throughout a community, being essential to the preservation of a free government; it shall be the duty of the General Assembly to encourage, by all suitable means, moral, intellectual, scientific, and agricultural improvement; and to provide, by law, for a general and uniform system of Common Schools, wherein tuition shall be without charge, and equally open to all.

**Fact:** Section 2, the Common School fund

> Section 2. The Common School fund shall consist of: the Congressional Township fund, and the lands belonging thereto; The Surplus Revenue fund; The Saline fund and the lands belonging thereto; The Bank Tax fund, and the fund arising from the one hundred and fourteenth section of the charter of the State Bank of Indiana; The fund to be derived from the sale of county seminaries, and the moneys and property heretofore held for such Seminaries; from the fines assessed for breaches of the penal laws of the State; and for all forfeitures which may accrue; All lands and other estate which shall escheat to the State, for want of heirs or kindred entitled to the inheritance; All lands that have been, or may hereafter be, granted to the State, where no special purpose is expressed in the grant, and the proceeds of the sales thereof; including the proceeds of the sales of the swamp lands, granted to the State of Indiana by the act of Congress of the twenty-eighth of September, eighteen hundred and fifty, after deducting the expense of selection and draining the same; Taxes on the property of corporations, that may be assessed by the General Assembly for common school purposes.

**Fact:** Section 3, principal is perpetual and income goes only to common schools

> Section 3. The principal of the Common School fund shall remain a perpetual fund, which may be increased, but shall never be diminished; and the income thereof shall be inviolably appropriated to the support of Common Schools, and to no other purpose whatever.

**Fact:** Section 7, trust funds

> Section 7. All trust funds, held by the State, shall remain inviolate, and be faithfully and exclusively applied to the purposes for which the trust was created.

### C2. Indiana Constitution of 1851, article 10 (Finance), Indiana Historical Bureau page

- Type: agency document (ORIGINAL 1851 text, not current)
- Issuing body: Indiana Historical Bureau
- Date: page undated
- URL: https://www.in.gov/history/about-indiana-history-and-trivia/explore-indiana-history-by-topic/indiana-documents-leading-to-statehood/constitution-of-1851/article-10-finance/
- Accessed: 2026-12-29
- Pinpoint: art. 10, section 1
- File: c-const-article-10-finance.txt
- Note: DO NOT quote this as current law. It shows section 1 as written in 1851, without the tax caps. See Conflicts.

**Fact:** Section 1 as first written

> Section 1. The General Assembly shall provide, by law, for a uniform and equal rate of assessment and taxation, and shall prescribe such regulations as shall secure a just valuation for taxation of all property, both real and personal, excepting such only for municipal, educational, literary, scientific, religious or charitable purposes, as may be specially exempted by law.

### C3. Sawlani v. Lake County Assessor, Indiana Tax Court, No. 21T-TA-44 (240 N.E.3d 734)

- Type: court opinion (REVERSED in 2025, see C4; quoted only for the constitutional text and ratification)
- Issuing body: Indiana Tax Court (McAdam, J.)
- Date: 2024
- URL: https://public.courts.in.gov/Decisions/api/Document/Opinion?Id=lRtBiI-dO3MdQ1WOZ8E-l_5KXrKgwWnr7OZoJHizf7xmBSjdGz_7H17LnKkcU_eQ0
- Accessed: 2026-12-29
- Pinpoint: slip op. pp. 13-15
- File: c-sawlani-taxct-2024.txt
- Note: The opinion quotes art. 10, section 1(f) as "the language found in the Constitution today". It does not quote subsections (g) or (h). The "(h)" printed later in this opinion is from the House resolution that did NOT pass.

**Fact:** Art. 10, section 1(f), lead-in and 1 percent cap (first part)

> (f) This subsection applies to property taxes first due and payable in 2012 and thereafter. The General Assembly shall, by law, limit a taxpayer’s property tax liability as follows: (1) A taxpayer’s property tax liability on tangible property described in subsection (c)(4) may not exceed one percent (1%)

**Fact:** Art. 10, section 1(f)(2) to (4): residential 2 percent, farmland 2 percent, other real property 3 percent

> (2) A taxpayer’s property tax liability on other residential property may not exceed two percent (2%) of the gross assessed value of the property that is the basis for the determination of property taxes. (3)

**Fact:** Art. 10, section 1(f)(3)

> (3) A taxpayer’s property tax liability on agricultural land may not exceed two percent (2%) of the gross assessed value of the land that is the basis for the determination of property taxes.

**Fact:** Art. 10, section 1(f)(4)

> (4) A taxpayer’s property tax liability on other real property may not exceed three percent (3%) of the gross assessed value of the property that is the basis for the determination of property taxes.

**Fact:** Art. 10, section 1(f)(5), personal property

> (5) A taxpayer’s property tax liability on personal property (other than personal property that is tangible property described in (c)(4) or personal property that is other residential property) within a particular taxing district may not exceed three percent (3%) of the gross assessed value of the taxpayer’s personal property that is the basis for the determination of property taxes within the taxing district.

**Fact:** Proposed in 2010 a second time (Public Law 116-2010) and ratified 72 to 28 percent; not amended since (as of this 2024 opinion)

> Two years later, during the 2010 legislative session, the proposed amendment, reflecting the 2008 Senate joint resolution, was offered and approved again. See Pub. L. No. 116-2010, 2010 Ind. Acts 1630, 1630-32. In conjunction with the passage of the amendment language itself,

**Fact:** Ratification vote

> The amendment was ratified by a majority of the voting electorate during the 2010 general election by a vote of 72% to 28%.

**Fact:** Not amended since adoption

> Since their adoption, the constitutional tax caps have not been amended,

### C4. Sawlani v. Lake County Assessor, Indiana Supreme Court, No. 25S-TA-269

- Type: court opinion
- Issuing body: Indiana Supreme Court (Goff, J.)
- Date: October 7, 2025
- URL: https://public.courts.in.gov/Decisions/api/Document/Opinion?Id=xKAsWrPIxr6Ociagpyy1sZurakO5kil4w9FZFw2V-DFawHOX7L3dIc29l6GvaJrX0
- Accessed: 2026-12-29
- Pinpoint: slip op. pp. 2, 4, 8-9
- File: c-sawlani-sc-2025.txt
- Note: Not a school funding case. It is the latest Supreme Court reading of the tax cap clause.

**Fact:** Vote

> Opinion by Justice Goff Chief Justice Rush and Justices Massa, Slaughter, and Molter concur.

**Fact:** Art. 10, section 1 caps by property class

> Under Article 10, Section 1 of the Indiana Constitution, “[t]he General Assembly shall, by law, limit a taxpayer’s property tax liability” in one of several ways, depending on the class of property involved. Ind. Const. art. 10, §§ 1(c)(4), (f)(1).

**Fact:** Holding

> We hold that, even if a person’s curtilage could extend beyond one acre for tax purposes, the taxpayers here failed to show their excess property is curtilage and, thus, they failed to carry the burden of proving their constitutional claim.

**Fact:** Ratified in the 2010 general election

> After the resolution was passed through two consecutive General Assemblies, the amendment was ratified by voters in the 2010 general election.

### C5. Department of Local Government Finance, "Property Tax Caps / Circuit Breaker Credits" fact sheet

- Type: agency document
- Issuing body: Department of Local Government Finance (DLGF)
- Date: November 2025
- URL: https://www.in.gov/dlgf/files/user-guides/251113-Fact-Sheet-Circuit-Breaker-Caps.pdf
- Accessed: 2026-12-29
- Pinpoint: pp. 1-2
- File: c-capsfact.txt

**Fact:** 2008 first passage

> Yes, the property tax caps (circuit breaker credits) are part of the Indiana Constitution.

**Fact:** 2010 second passage and ratification

> To change the state constitution, a separately elected General Assembly had to pass the resolution again. During the 2010 Legislative Session, the Senate Joint Resolution (SJR) 1 was passed for the second time. In November 2010, Hoosiers voted to make the caps part of the Indiana Constitution. Q.

**Fact:** Referendum charges are outside the caps

> In most counties, the only exemptions from the property tax caps are for expenses related to capital projects or additional school operating or public safety funds that are approved by voters in a public referendum.

### C6. Nagy v. Evansville-Vanderburgh School Corporation, 844 N.E.2d 481 (Ind. 2006): the court's annual report and the State Board of Accounts quoting it

- Type: agency document (the court's annual report)
- Issuing body: Indiana Supreme Court
- Date: Annual Report 2005-2006
- URL: https://secure.in.gov/courts/supreme/files/0506report.pdf
- Accessed: 2026-12-29
- Pinpoint: report narrative, p. 5 of the PDF text
- File: c-ar0506.txt
- Note: The opinion itself was not opened.

**Fact:** Holding in one sentence

> in Nagy v. Evansville-Vanderburgh School Corp., the Court held a mandatory $20 student services fee violated the Indiana Constitution.

### C7. State Board of Accounts, "The School Bulletin", Volume 230 (quotes Nagy)

- Type: agency document
- Issuing body: State Board of Accounts
- Date: June 2020
- URL: https://www.in.gov/sboa/files/2020-June-School-Bulletincl.pdf
- Accessed: 2026-12-29
- Pinpoint: pp. 7-8
- File: c-sboa-bulletin.txt
- Note: The Nagy passage is the bulletin's transcription; check against the opinion. The bus-fee conclusion is the Attorney General's and the Board's reading, not a court holding (see C9).

**Fact:** Passage quoted from Nagy, first part

> Where the legislature-or through delegation of its authority the State Board has identified programs, activities, projects, services or curricula that it either mandates or permits school corporations to undertake, the legislature has made a policy decision regarding exactly what qualifies as a part of a uniform system of public education commanded by Article 8, Section 1 and thus what qualifies for funding at public expense. And of course the legislature has the authority to place appropriate conditions or limitations on any such funding.

**Fact:** Passage quoted from Nagy, fees

> absent specific statutory authority, fees or charges for what are otherwise public education cost items cannot be levied directly or indirectly against students or their parents.

**Fact:** Passage quoted from Nagy, extracurricular fees allowed

> Only programs, activities, projects, services or curricula that are outside of or expand upon those identified by the legislature-what we understand to be "extracurricular"- may be considered as not a part of a publicly-funded education. And thus a reasonable fee may be assessed, but only against those students who participate in or take advantage of them.

**Fact:** Board audit position on fees schools should not charge

> The State Board of Accounts is of the audit position the following are some of the types of fees that should not be assessed, collected or receipted by a school or school corporation: Air Conditioning Fees; Instructional Fees; Bus Rider Fees for Students to Attend Classes; Fees for Payroll Positions (Nurses, Principals, Counselors, etc.)

### C8. Nardi v. King, No. 25S-PL-64 (parenthetical on the Nagy attorney fee case)

- Type: court opinion (citing)
- Issuing body: Indiana Supreme Court
- Date: March 18, 2025
- URL: https://public.courts.in.gov/Decisions/api/Document/Opinion?Id=tUDN3NROsaJYg8FbJfrp6gCcfPeT5V-JhKb6IbREZNCpQa-W99ukGaMyE79yNtYa0
- Accessed: 2026-12-29
- Pinpoint: slip op. pp. 12-13
- File: c-nardi-2025.txt

**Fact:** After 2006 the Court of Appeals awarded attorney fees (870 N.E.2d 12, 2007)

> Nagy v. Evansville-Vanderburgh Sch. Corp., 870 N.E.2d 12, 25 (Ind. Ct. App. 2007) (awarding attorney’s fees for an unresolved federal due process claim because it was related to a successful state constitutional claim

### C9. Hoagland v. Franklin Township Community School Corporation, 27 N.E.3d 737 (Ind. 2015), Case Clips text

- Type: court opinion (excerpt published by the Indiana Office of Court Services)
- Issuing body: Indiana Supreme Court (David, J.)
- Date: March 24, 2015
- URL: https://caseclips.courts.in.gov/2015/03/26/hoagland-v-franklin-2/
- Accessed: 2026-12-29
- Pinpoint: No. 49S02-1410-PL-643, excerpt with ellipses
- File: c-caseclip-hoagland.txt
- Note: Excerpt, not the full opinion. Rush, C.J., Dickson and Massa, JJ., concurred; Rucker, J., concurred in result only.

**Fact:** Facts and claim

> After a budget deficit, Franklin Township Community School Corporation decided to discontinue transportation services to and from school for the majority of its public school students. A class action suit was brought by the parents of students who attend public schools in Franklin School Corporation. The plaintiffs sought a declaratory judgment that discontinuing transportation is prohibited under the Indiana Constitution.

**Fact:** The court's role under the education clause

> However, the express terms of the Education Clause grant the duty of developing a system of common schools to the General Assembly. Therefore, the body of law that establishes our system of common schools is based upon the policy decisions of our legislature. This Court has neither the ability nor the duty to establish requirements for this system of common schools, aside from determining when an action clearly violates a constitutional mandate.

**Fact:** Holding on transportation

> We now hold that Article 8, Section 1 of Indiana’s Constitution does not mandate school corporations to provide transportation to and from school.

**Fact:** No money damages under the clause

> We also summarily affirm the Court of Appeals in holding that the Education Clause does not provide a private right of action to pursue monetary damages.

**Fact:** Vote

> Rush, C.J., Dickson and Massa, J.J., concur. Rucker, J., concurs in result only.

### C10. Bonner v. Daniels, 907 N.E.2d 516 (Ind. 2009), as described in the court's Annual Report 2008-2009

- Type: agency document (the court's annual report; NOT the opinion)
- Issuing body: Indiana Supreme Court
- Date: Annual Report 2008-2009
- URL: https://www.in.gov/dA/219615a8ac/0809report.pdf?language_id=1
- Accessed: 2026-12-29
- Pinpoint: report narrative, pp. 1-2 of the report
- File: c-ar0809.txt
- Note: Date of decision, vote, author and disposition are NOT in this source.

**Fact:** The claim

> In one such case, the plaintifs claimed that the Governor and General Assembly had failed to provide the degree of quality education to public school students that, the plaintifs contended, the Indiana Constitution requires.

**Fact:** Holding (part 1)

> In Bonner v. Daniels, 907 N.E.2d 516 (2009), the Court held that while the Constitution requires

**Fact:** Holding (part 2; the words between are a page footer)

> the General Assembly to maintain a system of free public schools, it delegates to the Legislature the authority to set the standards for educational quality.

### C11. Chief Justice Rush, 2016 State of the Judiciary

- Type: agency document
- Issuing body: Indiana Supreme Court
- Date: January 13, 2016
- URL: https://secure.in.gov/courts/supreme/files/soj-2016.pdf
- Accessed: 2026-12-29
- Pinpoint: p. 18 of the booklet
- File: c-soj2016.txt

**Fact:** Bonner and Meredith named as the court's public education and voucher decisions

> and more recently, public education (Bonner v. Daniels, 2009); school vouchers (Meredith v. Pence, 2013)

### C12. Meredith v. Pence, No. 49S00-1203-PL-172, 984 N.E.2d 1213 (Ind. 2013), Case Clips text

- Type: court opinion (excerpt published by the Indiana Office of Court Services)
- Issuing body: Indiana Supreme Court (Dickson, C.J.)
- Date: March 26, 2013
- URL: https://caseclips.courts.in.gov/2013/03/28/meredith-v-pence/
- Accessed: 2026-12-29
- Pinpoint: excerpt: introduction and conclusion
- File: c-caseclip-meredith.txt
- Note: Excerpt with ellipses. The reporter citation 984 N.E.2d 1213 is from C13.

**Fact:** Claim and result

> Asserting violation of three provisions of the Indiana Constitution, the plaintiffs challenge Indiana’s statutory program for providing vouchers to eligible parents for their use in sending their children to private schools. Finding that the challengers have not satisfied the high burden required to invalidate a statute on constitutional grounds, we affirm the trial court’s judgment upholding the constitutionality of the statutory voucher program.

**Fact:** Policy merits not decided

> As a preliminary matter, we emphasize that the issues before this Court do not include the public policy merits of the school voucher program. Whether the Indiana program is wise educational or public policy is not a consideration germane to the narrow issues of Indiana constitutional law that are before us.

**Fact:** Lower court: summary judgment; defendants; plaintiffs were taxpayers

> This is an appeal from a summary judgment denying relief in an action brought by several Indiana taxpayers (collectively “plaintiffs”) against the Governor, the Superintendent of Public Instruction, and the Director of the Department of Education of the State of Indiana who were joined by defendant-intervenors, two parents intending to use the program at issue to send their children to private elementary and high schools (collectively “defendants”).

**Fact:** Plaintiffs' two theories

> The plaintiffs contend that the school voucher program violates Article 8, Section 1, and Article 1, Sections 4 and 6, of the Indiana Constitution “both because it uses taxpayer funds to pay for the teaching of religion to Indiana school-children and because it purports to provide those children’s publicly funded education by paying tuition for them to attend private schools rather than the ‘general and uniform system of Common Schools’ the Constitution mandates.”

**Fact:** How the case reached the Supreme Court (transfer under Appellate Rule 56(A), skipping the Court of Appeals)

> At the trial court, the plaintiffs and defendant-intervenors each moved for summary judgment, and the trial court denied the plaintiffs’ motion and granted the defendant-intervenors’ motion. The plaintiffs appealed and the defendants filed a verified joint motion to transfer jurisdiction to this Court under Appellate Rule 56(A). [Footnote omitted.] After consideration, we granted the motion and assumed jurisdiction over the case.

**Fact:** Holding and disposition

> We hold that the Indiana school voucher program, the Choice Scholarship Program, is within the legislature’s power under Article 8, Section 1, and that the enacted program does not violate either Section 4 or Section 6 of Article 1 of the Indiana Constitution. We affirm the grant of summary judgment to the defendants.

**Fact:** Vote: Chief Justice Dickson with Rucker, David, Massa and Rush

> Rucker, David, Massa, Rush, JJ., concur.

### C13. Holcomb v. Bray, 187 N.E.3d 1268 (Ind. 2022), citing Meredith, Hoagland and Nagy

- Type: court opinion (citing)
- Issuing body: Indiana Supreme Court (Rush, C.J.)
- Date: June 3, 2022
- URL: https://public.courts.in.gov/Decisions/api/Document/Opinion?Id=RRvDhps1kFgz0co94EC6Pod3mOXwtu9lxW0s2dBTG0ufJmLLaYvsh4WhpGXxa8iE0
- Accessed: 2026-12-29
- Pinpoint: slip op., standard of review
- File: c-holcomb-bray-2022.txt

**Fact:** Citations for the three school cases

> When a question arises under our Constitution, we must examine “the language of the text in the context of the history surrounding its drafting and ratification, the purpose and structure of our Constitution, and case law interpreting the specific provisions.” Hoagland v. Franklin Twp. Cmty. Sch. Corp., 27 N.E.3d 737, 741 (Ind. 2015) (quoting Nagy ex. rel. Nagy v. Evansville-Vanderburgh Sch. Corp., 844 N.E.2d 481, 484 (Ind. 2006)).

**Fact:** Meredith citation and presumption of constitutionality

> “before us clothed with the presumption of constitutionality unless clearly overcome by a contrary showing.” Meredith v. Pence, 984 N.E.2d 1213, 1218 (Ind. 2013) (quoting

### C14. Lake Central v. State of Indiana (Newton Circuit Court, 1987), in Theobald and Taylor, "Indiana" state finance profile

- Type: secondary (academic profile published by the National Center for Education Statistics)
- Issuing body: Neil D. Theobald and Laura Taylor, Indiana University
- Date: about 2001 (describes 1999)
- URL: https://nces.ed.gov/edfin/pdf/StFinance/Indiana.pdf
- Accessed: 2026-12-29
- Pinpoint: p. 1
- File: c-nces-theobald.txt
- Note: No court opinion or settlement document was found. The profile does not say how the suit ended.

**Fact:** The 1993 formula answered the suit; docket

> The 1993 Indiana General Assembly developed this formula in response to a lawsuit that challenged the constitutionality of the state's previous school funding system (Lake Central v. State of Indiana, No. 56 C01-8704-CP81 (Newton Cir. Ct. 1987)).

**Fact:** The claim

> The plaintiffs in the Lake Central lawsuit charged that since the previous foundation formula allowed property-rich school corporations to generate more revenue than property-poor school corporations, it violated the Equal Protection clause of the state constitution (Article I, Section 23) and that the state was out of compliance with Article VIII, Section 1, which provides "for a general and uniform system of Common Schools."

**Fact:** The 1993 formula was a guaranteed tax base formula

> Indiana operates a reward-for-effort or guaranteed tax base school funding formula that limits increases in general fund revenues from state and local taxes in an effort to produce equity, i.e., equal dollars per pupil to spend for equal local property tax effort.

### C15. Lake Ridge School Corporation v. Holcomb, No. 22A-PL-423 (198 N.E.3d 715, Ind. Ct. App. 2022)

- Type: court opinion
- Issuing body: Court of Appeals of Indiana (Vaidik, J.; Crone and Tavitas, JJ.)
- Date: November 9, 2022
- URL: https://public.courts.in.gov/Decisions/api/Document/Opinion?Id=Zoak5gjYHX3vPa4DC8VgKZy6oqFt3ePimZSxm6Xh7FtflZjNKbl2JYW_F5DIok2g0
- Accessed: 2026-12-29
- Pinpoint: Case Summary; [14]
- File: c-caseclip-lakeridge.txt
- Note: Text quoted from the Case Clips copy (https://caseclips.courts.in.gov/2022/11/14/lake-ridge-sch-corp-v-holcomb-no-22a-pl-423-__-n-e-3d-__-ind-ct-app-nov-9-2022/); full opinion also saved as c-lakeridge-op-2022.txt. A $1 building law case (Lake Ridge, School City of Hammond, West Lafayette), not a tax cap case. No later Supreme Court action found.

**Fact:** Parties, claim, result

> Between 2018 and 2020, Lake Ridge School Corporation (“Lake Ridge”), School City of Hammond (“Hammond”), and West Lafayette Community School Corporation (“West Lafayette”) (collectively, “the School Corporations”), each closed public-school buildings. Under Indiana Code sections 20-26-7-1 and 20-26-7.1-4, the School Corporations were required to sell or lease those properties no longer in use to any interested charter schools or state educational institutions (i.e., public colleges or universities) for $1. The School Corporations sued the governor in his official capacity, the attorney general in his official capacity, the Indiana State Board of Education, and the Indiana Department of Education (collectively “the State”), arguing these statutes violate the takings clauses of the state and federal constitutions. The State moved for summary judgment, which the trial court granted, and the School Corporations now appeal. Because we agree with the State that the School Corporations, as political subdivisions, cannot assert takings claims against the State, we affirm.

### C16. Rokita v. Board of School Commissioners for the City of Indianapolis, No. 23A-PL-2729

- Type: court opinion
- Issuing body: Court of Appeals of Indiana (Bailey, J.; Altice, C.J. and Crone, Sr. J.)
- Date: May 16, 2025
- URL: https://public.courts.in.gov/Decisions/api/Document/Opinion?Id=tcSEGEqOzMLJrwuhdTm_FnQnPLcHnOZ12jIl9i7vWsfDQp2qSVNFjbFChpWdCSuh0
- Accessed: 2026-12-29
- Pinpoint: paragraphs 1, 7, 43-44
- File: c-rokita-ips-2025.txt
- Note: $1 building law. Whether transfer to the Supreme Court was sought or granted is NOT verified.

**Fact:** Background: Indianapolis operating referendum money shared with charter schools since 2021

> In 2018, voters approved an eight-year operating referendum tax levy for IPS. In 2020, the Indiana General Assembly (“the General Assembly”) authorized school corporations to distribute funds collected from such levies to charter schools. In 2021, the Board authorized the distribution of funds from the 2018 referendum to a network of over twenty charter schools. To date, IPS has distributed over $4,000,000 to those schools each year.

**Fact:** Holding

> We hold that the trial court correctly determined that IPS is exempt from the Dollar Law under the 2023 amendments. We further hold that applying the 2024 amendments retroactively would violate Article 1, Section 24 of the Indiana Constitution by substantially impairing the Board’s contractual relationship with VOICES as to Bellamy 102. As for Brandes 65, however, we hold that the Board has failed to establish that applying the 2024 amendments retroactively would violate any vested right or constitutional guarantee with respect to that building. Finally, we hold that the trial court did not abuse its discretion in staying its judgment. Accordingly, we affirm in part, reverse in part, and remand with instructions for the Board to dispose of Brandes 65 in conformance with the Dollar Law.

### C17. Indiana Classical Schools Corp. v. Carmel Clay School Board of Trustees, No. 23A-PL-840 (memorandum decision, not precedent)

- Type: court opinion (nonprecedential)
- Issuing body: Court of Appeals of Indiana (Pyle, J.)
- Date: April 17, 2024
- URL: https://public.courts.in.gov/Decisions/api/Document/Opinion?Id=cbYqHJGBevugDTYDy4a-txTgzCzfqilmaszUVmQrvyrdJpTx-VzvbIQJ8QJIP3_90
- Accessed: 2026-12-29
- Pinpoint: paragraphs 1-2, 41
- File: c-carmel-classical-2024.txt

**Fact:** Result for Carmel Clay

> Indiana Classical Schools Corporation (“Indiana Classical”),1 appeals the trial court’s order granting summary judgment to Carmel Clay School Board of Trustees (“Carmel Clay”) and denying summary judgment to Indiana Classical. Indiana Classical argues that the trial court erred by granting summary judgment to Carmel Clay. Concluding that the trial court did not err, we affirm the trial court’s judgment. [2] We affirm

### C18. Bonner v. Daniels, 907 N.E.2d 516 (Ind. 2009), opinion

- Type: court opinion (primary), via Harvard Caselaw Access Project
- Issuing body: Indiana Supreme Court (Dickson, J.)
- Date: June 2, 2009
- URL: https://static.case.law/ne2d/907/html/0516-01.html
- Accessed: 2026-12-29
- File: m-bonner-2009.txt
- Note: Majority of three: Dickson, Shepard, Sullivan. Boehm concurred in the result only. Rucker dissented. Decided on a motion to dismiss, so no court weighed evidence about the funding system.

**Fact:** Holding

> Although recognizing the Indiana Constitution directs the General Assembly to establish a general and uniform system of public schools, we hold that it does not mandate any judicially enforceable standard of quality, and to the extent that an individual student has a right, entitlement, or privilege to pursue public education, this derives from the enactments of the General Assembly, not from the Indiana Constitution.

**Fact:** What the students asked for

> a judicial declaration that Indiana's system of school financing violates three provisions of the Indiana Constitution

**Fact:** Not a claim about uniformity

> do not allege violation of the "general and uniform system" or the "equally open to all" requirements, nor of any other specific provision in the Education Clause.

**Fact:** Result

> we therefore affirm the trial court's judgment granting the defendants' motion to dismiss.

**Fact:** Votes

> SHEPARD, C.J., and SULLIVAN, J., concur. BOEHM, J., concurs in result with separate opinion. RUCKER, J., dissents with separate opinion.

**Fact:** Court of Appeals had reversed the dismissal

> The Court of Appeals reversed.

**Fact:** Boehm, separately: "general and uniform" can be enforced by courts

> I agree with Justice Rucker that this provision creates judicially enforceable standards. Courts are fully capable of determining whether a law is applied generally throughout the state.

### C19. Nagy v. Evansville-Vanderburgh School Corporation, 844 N.E.2d 481 (Ind. 2006), opinion

- Type: court opinion (primary), via Harvard Caselaw Access Project
- Issuing body: Indiana Supreme Court (Rucker, J.)
- Date: March 30, 2006
- URL: https://static.case.law/ne2d/844/html/0481-01.html
- Accessed: 2026-12-29
- File: m-nagy-2006.txt
- Note: Four to one: Rucker, Shepard, Dickson and Boehm; Sullivan dissented. Excerpts saved, not the whole opinion.

**Fact:** Question and answer

> The question presented is whether the mandatory $20 student services fee imposed on students enrolled in a school corporation violates Article 8, Section 1 of the Indiana Constitution. We conclude it does.

**Fact:** Why the fee was charged

> the fee was imposed as part of an attempt to balance its budget, which had a $2.3 million deficit in 2002 and a predicted $5.5 million deficit for 2003.

**Fact:** Rule on fees

> absent specific statutory authority, fees or charges for what are otherwise public education cost items cannot be levied directly or indirectly against students or their parents.

**Fact:** Holding

> becomes a charge for attending a public school and obtaining a public education. Such a charge contravenes the "Common Schools" mandate as the term is used in Article 8, Section 1 and is therefore unconstitutional.

**Fact:** Disposition

> We reverse the judgment of the trial court and remand this cause for further proceedings.

**Fact:** Votes

> SHEPARD C.J., and DICKSON and BOEHM, JJ., concur. SULLIVAN, J., dissents with separate opinion.

**Fact:** Legislature decides what public education includes

> determining the components of a public education is left within the authority of the legislative branch of government.

### C20. Meredith v. Pence, 984 N.E.2d 1213 (Ind. 2013), opinion

- Type: court opinion (primary), via Harvard Caselaw Access Project
- Issuing body: Indiana Supreme Court (Dickson, C.J.)
- Date: March 26, 2013
- URL: https://static.case.law/ne2d/984/html/1213-01.html
- Accessed: 2026-12-29
- File: m-meredith-2013.txt
- Note: Unanimous. Excerpts saved, not the whole opinion.

**Fact:** Holding

> We hold that the Indiana school voucher program, the Choice Scholarship Program, is within the legislature’s power under Article 8, Section 1

**Fact:** The two duties are separate

> This distinction suggests that the General Assembly’s duty “to encourage, by all suitable means, moral, intellectual, scientific, and agricultural improvement” is to be carried out

**Fact:** Program enacted in 2011

> was enacted by the General Assembly in 2011, Pub. L. No. 92-2011

**Fact:** Votes

> RUCKER, DAVID, MASSA, RUSH, JJ., concur.

### C21. Union School Corporation ruling, WFYI, October 23, 2026

- Type: secondary (news)
- Issuing body: WFYI Public Media
- Date: October 23, 2026
- URL: https://www.wfyi.org/education/2026-10-23/judge-declares-part-of-indiana-law-closing-union-schools-unconstitutional
- Accessed: 2026-12-29
- File: m-news-union1.txt
- Note: Trial court order not opened.

**Fact:** Ruling

> A judge ruled in favor of Union School Corp. in its fight to stay open, striking down part of an Indiana law that ordered the small, rural district to be shuttered in mid-2027.

**Fact:** Judge and stage

> The judge granted the district’s motion for summary judgement, which means he decided the case without a trial.

### C22. Union School Corporation appeal, WFYI, November 24, 2026

- Type: secondary (news)
- Issuing body: WFYI Public Media, on WBAA
- Date: November 24, 2026
- URL: https://www.wbaa.org/education/2026-11-24/union-schools-won-a-legal-fight-to-stay-open-indiana-is-appealing-the-decision
- Accessed: 2026-12-29
- File: m-news-union2.txt
- Note: Appeal filings not opened.

**Fact:** Appeal

> The appeal to the Indiana Supreme Court on behalf of Gov. Mike Braun continues a contentious case

**Fact:** Ground of the ruling

> A special Randolph Superior Court judge ruled Oct. 23 that the law violated the state constitution by creating legislation targeting Union.

### C23. Constitution of the State of Indiana, as amended 2026, article 8 section 1 and article 10 section 1

- Type: constitution (primary)
- Issuing body: Indiana General Assembly copy
- Date: 2026
- URL: https://iga.in.gov/publications/indiana_constitution/Indiana-Constitution-(As-Amended-2026).pdf
- Accessed: 2026-12-29
- File: m-constitution-2026.txt
- Note: Current text, typed from the screen in the owner's Chrome. Use this, not C2.

**Fact:** Schools

> to provide, by law, for a general and uniform system of Common Schools, wherein tuition shall be without charge, and equally open to all.

**Fact:** Tax caps are a duty of the legislature

> The General Assembly shall, by law, limit a taxpayer's property tax liability as follows:

**Fact:** Voter-approved taxes are outside the caps

> Property taxes imposed after being approved by the voters in a referendum shall not be considered for purposes of calculating the limits to property tax liability under subsection (f).

**Fact:** Amendment dates

> (History: As Amended November 8, 1966; November 2, 2004; November 2, 2010).

## C: What each ruling ordered and did not order about school funding

Rows rest on the sources above. "Not verified" means the opinion was not opened.

| Ruling | Ordered | Did not order or decide | Funding afterwards |
|---|---|---|---|
| Nagy (2006), C6, C7, C19 | Held a mandatory $20 student services fee unconstitutional, 4 to 1; reversed and sent the case back | Did not bar fees for activities outside public education, or fees a statute allows | Board of Accounts audits fees against the case (C7); attorney fees awarded later (C8) |
| Bonner (2009), C10, C18 | Affirmed dismissal of a suit against the funding system | No judicially enforceable standard of quality. The students did not claim that the system was not uniform. No court weighed evidence about funding | None ordered |
| Meredith (2013), C12 | Affirmed summary judgment for the state | Did not judge the policy of vouchers; did not strike any part of the program | Program continued |
| Hoagland (2015), C9 | Affirmed summary judgment for the school corporation | No constitutional duty to provide transportation; no money damages under the clause | No change ordered |
| Sawlani (2025), C4 | Remanded to affirm the Board of Tax Review | Did not decide whether the constitution allows the one-acre homestead limit | None |
| Lake Ridge (Ct. App. 2022), C15 | Affirmed judgment for the state | Did not reach whether the $1 law is a taking on the merits | $1 law unaffected |
| IPS (Ct. App. 2025), C16 | Exempted one building (Bellamy 102); the other (Brandes 65) goes through the $1 law | Did not decide anything about tuition support | Affects building disposal only |

## C: Federal rulings

None found that changed how Indiana schools are paid. Searched for Gary takeover, special education and school funding suits.

## C: Not found

- **Greencastle Township v. Black (1854) and City of Lafayette v. Jenners (1858):** two searches limited to in.gov and public.courts.in.gov; checked the Historical Bureau's African-American education paper. Neither case appears. How Bonner or Nagy describe them needs the opinions.
- **Embry v. O'Bannon, 798 N.E.2d 157 (Ind. 2003):** the case exists and is cited for constitutional interpretation and public standing (cited in C3 and in later opinions). Its dual enrollment holding was not opened; drop it unless the owner opens it. The court's 2003-2004 annual report does not mention it.
- **Hamilton Southeastern, Franklin Township and Middlebury formula suit:** no court or agency source. Search results (news and law firm pages, not opened) say it was filed in Hamilton Superior Court in February 2010, survived a motion to dismiss in November 2010, and was dropped in May 2011. Unverified leads only.
- **Lake Central:** only C14. No settlement document.
- **Suit over the delayed or canceled 2009 levy replacement:** none found (two searches).
- **Lake County suits on the tax caps or pre-2008 levy by school corporations:** none found. Sawlani (C4) is a Lake County homeowners' case on the one-acre limit.
- **Special education funding, Muncie, Indianapolis Public Education Corporation (2026):** no court case found. Case Clips and web searches.
- **Vouchers or education scholarship accounts, 2025 to 2026:** no suit found.
- **West Lafayette's 2019 suit:** it appears as intervenor in C15. No separate ruling found.

## C: Needed from the owner (not opened)

Opinions. No open court copy was found: www.in.gov/courts/opinions/pdf/03261301bd.pdf (Meredith) and .../03300601rdr.pdf (Nagy) returned 404, and static.case.law was not requested. The addresses below follow that site's usual pattern and are untested:

- Bonner: https://static.case.law/ne2d/907/html/0516-01.html
- Nagy: https://static.case.law/ne2d/844/html/0481-01.html
- Meredith: https://static.case.law/ne2d/984/html/1213-01.html
- Embry (only if wanted): https://static.case.law/ne2d/798/html/0157-01.html
- Or search each name at https://public.courts.in.gov/decisions in a browser.

From Bonner, take: date, vote, author, separate opinions, disposition, trial court and Court of Appeals history (a law review snippet, not opened, gives 885 N.E.2d 673 (Ind. Ct. App. 2008)), and any account of the 1850s cases. From Nagy, take the same.

Constitution: article 10, section 1 (g) and (h), and the amendment dates for article 8, from the General Assembly copy (https://iga.in.gov/ic/2026/CONST2024.pdf or the constitution link at https://iga.in.gov/laws/ic/downloads; addresses from search results, not opened).

Recent suits, known only from news search results (not opened, unverified):

- **Union School Corporation v. State, on the 2025 property tax act (Senate Enrolled Act 1) provision closing the district.** Reported: trial court struck it down on October 23, 2026, and the State is appealing. This matters for any statement that the 2025 act is in force as written. https://www.wfyi.org/education/2026-10-23/judge-declares-part-of-indiana-law-closing-union-schools-unconstitutional and https://www.wbaa.org/education/2026-11-24/union-schools-won-a-legal-fight-to-stay-open-indiana-is-appealing-the-decision
- **Michigan City and Mississinewa referendum election challenges (November 2026).** https://www.wfyi.org/education/2026-11-25/two-indiana-school-districts-challenge-referendum-results-requesting-a-do-over

## C: Conflicts

- **Article 10, section 1:** the Historical Bureau page (C2) shows the 1851 wording with no notice that it was amended. The courts (C3, C4) and the DLGF (C5) show the caps added in 2010. Use the General Assembly's current copy.
- **Article 8:** C1 is also headed "Constitution of 1851". Check sections 1 to 7 against the current copy before calling it current.
- **Tax Court v. Supreme Court (Sawlani):** the Tax Court (C3) held the constitution does not permit a fixed one-acre limit; the Supreme Court (C4) reversed without deciding that question.
- **Lead corrected:** Lake Ridge's appellate case is about the $1 building law and the takings clause, not the tax caps or the pre-2008 levy.

## Part D. District data

Built by the main session with `dl/partd.py`. The sentences are generated from the agencies' tables; read them as records, not as quotations from a text. Amounts in dollars.

### D1. FY 2026 student counts and state grants

- Type: agency document (primary), Indiana Department of Education (IDOE)
- URL: https://www.in.gov/doe/school-operations/finance/files/tuition-support-report-fy2026.pdf (appendices A, D and E)
- Accessed: 2026-12-29
- File: d-grants26.txt

IDOE does not publish the complexity index by district. The Atlas solved it from the grant; it lands on a whole number of students. The Indianapolis grant also covers 22 innovation network charter schools whose students are not in its own count.

**Fact:** Hammond student counts, FY 2024 to FY 2026

> Hammond (corporation 4710) average daily membership: FY 2024 fall 10,743 not virtual and 14 virtual; FY 2024 spring 10,604 not virtual and 10 virtual; FY 2025 fall 9,979 not virtual and 0 virtual; FY 2025 spring 9,844 not virtual and 0 virtual; FY 2026 fall 9,250 not virtual and 0 virtual; FY 2026 spring 9,087 not virtual and 0 virtual.

**Fact:** Hammond FY 2026 state grants

> Hammond (corporation 4710) FY 2026: basic 75,461,523; special education 7,108,603; career and technical education 1,675,489; academic performance 238,836; non-English speaking program 740,924; total 85,225,375.

**Fact:** Hammond complexity index, solved by the Atlas

> Hammond (corporation 4710): October 2024 enrollment, kindergarten to grade 12, 9,990; complexity index solved from the FY 2026 basic grant 0.3158; equal to 3155 students.

**Fact:** Gary student counts, FY 2024 to FY 2026

> Gary (corporation 4690) average daily membership: FY 2024 fall 3,874 not virtual and 57 virtual; FY 2024 spring 3,995 not virtual and 109 virtual; FY 2025 fall 4,100 not virtual and 44 virtual; FY 2025 spring 4,222 not virtual and 49 virtual; FY 2026 fall 3,784 not virtual and 54 virtual; FY 2026 spring 3,818 not virtual and 51 virtual.

**Fact:** Gary FY 2026 state grants

> Gary (corporation 4690) FY 2026: basic 35,651,550; special education 3,836,238; career and technical education 626,835; academic performance 26,571; non-English speaking program 35,598; total 40,176,792.

**Fact:** Gary complexity index, solved by the Atlas

> Gary (corporation 4690): October 2024 enrollment, kindergarten to grade 12, 4,147; complexity index solved from the FY 2026 basic grant 0.5746; equal to 2383 students.

**Fact:** Carmel Clay student counts, FY 2024 to FY 2026

> Carmel Clay (corporation 3060) average daily membership: FY 2024 fall 15,980.91 not virtual and 1 virtual; FY 2024 spring 16,052.81 not virtual and 1 virtual; FY 2025 fall 16,010.84 not virtual and 0 virtual; FY 2025 spring 16,004.48 not virtual and 2 virtual; FY 2026 fall 15,814.12 not virtual and 0 virtual; FY 2026 spring 15,813.12 not virtual and 0 virtual.

**Fact:** Carmel Clay FY 2026 state grants

> Carmel Clay (corporation 3060) FY 2026: basic 111,438,897; special education 13,566,935; career and technical education 4,026,715; academic performance 1,034,205; non-English speaking program 495,393; total 130,562,145.

**Fact:** Carmel Clay complexity index, solved by the Atlas

> Carmel Clay (corporation 3060): October 2024 enrollment, kindergarten to grade 12, 16,010; complexity index solved from the FY 2026 basic grant 0.0200; equal to 320 students.

**Fact:** Randolph Southern student counts, FY 2024 to FY 2026

> Randolph Southern (corporation 6805) average daily membership: FY 2024 fall 471 not virtual and 1 virtual; FY 2024 spring 459 not virtual and 1 virtual; FY 2025 fall 443 not virtual and 2 virtual; FY 2025 spring 436 not virtual and 2 virtual; FY 2026 fall 431 not virtual and 5 virtual; FY 2026 spring 436 not virtual and 1 virtual.

**Fact:** Randolph Southern FY 2026 state grants

> Randolph Southern (corporation 6805) FY 2026: basic 3,398,951; special education 409,863; career and technical education 67,381; academic performance 19,041; non-English speaking program 3,551; total 3,898,787.

**Fact:** Randolph Southern complexity index, solved by the Atlas

> Randolph Southern (corporation 6805): October 2024 enrollment, kindergarten to grade 12, 445; complexity index solved from the FY 2026 basic grant 0.2067; equal to 92 students.

**Fact:** Indianapolis student counts, FY 2024 to FY 2026

> Indianapolis (corporation 5385) average daily membership: FY 2024 fall 21,118 not virtual and 10 virtual; FY 2024 spring 21,275 not virtual and 20 virtual; FY 2025 fall 20,144 not virtual and 53 virtual; FY 2025 spring 19,824 not virtual and 65 virtual; FY 2026 fall 19,041 not virtual and 50 virtual; FY 2026 spring 18,636 not virtual and 69 virtual.

**Fact:** Indianapolis FY 2026 state grants

> Indianapolis (corporation 5385) FY 2026: basic 238,527,974; special education 25,930,159; career and technical education 4,063,974; academic performance 758,596; non-English speaking program 4,672,764; total 273,953,467.

### D2. 2026 levies and property tax credits

- Type: agency document (primary), Department of Local Government Finance (DLGF)
- URL: https://www.in.gov/dlgf/reports-and-data/reports/ (2026 certified levies workbook and county circuit breaker reports)
- Accessed: 2026-12-29
- File: d-taxes26.txt

Total credits are the tax caps plus the over-65, blind or disabled and supplemental homestead credits. A district in several counties is added up.

**Fact:** Hammond 2026 certified levies

> Hammond (corporation 4710) 2026 certified levies: DEBT SERVICE (0180) 13,619,152; REFERENDUM DEBT FUND - EXEMPT CAPITAL - POST 2009 (0287) 8,479,587; OPERATIONS (3300) 17,559,524.

**Fact:** Hammond 2026 operations levy after credits

> Hammond (corporation 4710) 2026 operations fund: levy 17,844,612.57; total credits 6,431,932.90; of which supplemental homestead credit 752,765.50; left 11,412,679.67; share lost 36.0%.

**Fact:** Gary 2026 certified levies

> Gary (corporation 4690) 2026 certified levies: REFERENDUM FUND - EXEMPT OPERATING - POST 2009 (0022) 16,442,051; DEBT SERVICE (0180) 15,002,645; OPERATIONS (3300) 33,155,073.

**Fact:** Gary 2026 operations levy after credits

> Gary (corporation 4690) 2026 operations fund: levy 33,688,814.90; total credits 27,339,366.14; of which supplemental homestead credit 323,255.21; left 6,349,448.76; share lost 81.2%.

**Fact:** Carmel Clay 2026 certified levies

> Carmel Clay (corporation 3060) 2026 certified levies: REFERENDUM FUND - EXEMPT OPERATING - POST 2009 (0022) 29,371,514; REFERENDUM FUND – EXEMPT SCHOOL SAFETY OPERATING (0025) 7,729,346; DEBT SERVICE (0180) 39,541,905; OPERATIONS (3300) 34,954,648.

**Fact:** Carmel Clay 2026 operations levy after credits

> Carmel Clay (corporation 3060) 2026 operations fund: levy 34,993,023.62; total credits 3,215,947.47; of which supplemental homestead credit 2,863,784.25; left 31,777,076.15; share lost 9.2%.

**Fact:** Randolph Southern 2026 certified levies

> Randolph Southern (corporation 6805) 2026 certified levies: DEBT SERVICE (0180) 498,159; OPERATIONS (3300) 1,409,533.

**Fact:** Randolph Southern 2026 operations levy after credits

> Randolph Southern (corporation 6805) 2026 operations fund: levy 1,434,315.89; total credits 37,804.52; of which supplemental homestead credit 22,219.11; left 1,396,511.37; share lost 2.6%.

**Fact:** Indianapolis 2026 certified levies

> Indianapolis (corporation 5385) 2026 certified levies: REFERENDUM FUND - EXEMPT OPERATING - POST 2009 (0022) 48,450,620; DEBT SERVICE (0180) 63,750,054; REFERENDUM DEBT FUND - EXEMPT CAPITAL (0187) 16,783,178; REFERENDUM DEBT FUND - EXEMPT CAPITAL - POST 2009 (0287) 21,431,984; OPERATIONS (3300) 113,634,937.

**Fact:** Indianapolis 2026 operations levy after credits

> Indianapolis (corporation 5385) 2026 operations fund: levy 116,391,323.39; total credits 18,020,104.54; of which supplemental homestead credit 4,100,395.53; left 98,371,218.85; share lost 15.5%.

### D3. Statewide tax cap and rebuild counts (calculated by the Atlas from D1, D2 and the 92 county reports)

- 290 districts: operations levies $2,277,805,937, credits $474,814,359 (20.85%). This equals the state's own total (B24).
- Median district lost 11.7% of its operations levy. 172 lost at least 10 percent, 50 at least 30 percent and 15 at least half. The least was 1.7%; Cannelton lost all of it.
- Rebuild of FY 2026 basic grants: 372 of 375 within $2; Griffith off by $2.05, Tipton by $2.27, South Bend by $935.21; Indianapolis exact with its 22 innovation network charter schools.

## Part Z. Added 2026-12-30 (open questions)

### Z1. State v. Union School Corp., No. 26S-PL-430, order

- Type: court order
- Date: December 16, 2026
- URL: https://www.in.gov/courts/files/order-other-2026-26S-PL-430.pdf (accessed 2026-12-30)
- File: z-union-order.txt

**Fact:** Argument is set for March 10, 2027.

> Wednesday, March 10, 2027, at 9:00 a.m.
