# Vermont source packet

State: Vermont (VT)
Packet compiled: 2027-01-01 (all sources accessed that day)
Compiled by: three source-researcher runs (Part A, formula and rates; Part B, revenue and reform legislation; Part C, court cases) and the main session (Part D, pages read in the owner's Chrome, and added acts). No page text is drafted here.

## How these sources were retrieved

- Plain requests only, at the pace each site's robots.txt asks. legislature.vermont.gov allows one request every 30 seconds.
- **education.vermont.gov and tax.vermont.gov refuse scripts (403).** The main session read the pages the owner approved in the owner's Chrome. The saved texts for D1 to D4 and D6 to D11 hold only the passages copied.
- **Not retrieved:** Act 60 of 1997 and Act 68 of 2003 (404 at the addresses tried). Both rest on the Office of Legislative Counsel's history (B9) and Joint Fiscal Office reports.
- static.case.law disallows automated requests in robots.txt, so no opinion comes from there. The Chittenden opinion (1999) was not read; C7 and C8 quote later courts that describe it.
- `File:` names the text in `research/vermont/source-text/` that each quote was checked against.

## Cautions for drafting

- **Struck language.** Public acts print deleted and inserted words together, and the extracted text does not show which is which. Take current law from the codified chapters. Act 11 of 2018 (D12) and the Act 170 conditions (A30) were checked against page images.
- **Contingent law.** The codified chapters print two versions of many sections. "Effective until contingency met" is current law. "Effective July 1, 2029 if contingency met" is not in effect.
- **Average rates.** The outlooks give rates before the town adjustment ($1.538 and $1.643 for fiscal year 2027); the December letter gives average rates on bills ($1.46 and $1.52).
- **Inflation index.** The statute uses a federal price index. The Agency of Education's threshold page still names the New England Economic Project, which Act 164 of 2026 replaced.
- **Supplemental spending cap.** The codified cap is 5 percent. Act 170 Sec. 81 sets 10 percent for fiscal years 2030 to 2034, falling to 6 percent in 2038. None of it is in effect.

## Verification

- **Quotes:** `node scripts/sources/check-quotes.mjs research/vermont/sources.md`. Result on 2027-01-01: 516 matched, 0 missing, 0 without a file.
- **Rates:** `python3 -I research/vermont/rebuild.py` rebuilds the fiscal year 2027 rates for Burlington, Winooski, Georgia and Stratton from their spending, and the town rates for Woodstock, Killington, Plymouth and Bridgewater. All match the published rates.

---

# Vermont source packet, part A: funding formula, tax rates, programs

Accessed 2027-01-01. FY2027 = July 2026 to June 2027.

**Reading rule.** Codified chapters print two versions of many sections. "Effective until contingency met" is current law. "Effective July 1, 2029 if contingency met" is not in effect. Versions "effective July 1, 2027" are enacted and start in FY2028. Conditions: Act 73 § 70(f) as amended by Act 170 § 18 (A30).

## Needed from legislature

- 17 V.S.A. § 2680(c) (rejected budget and revote) and § 2661 (reconsideration).
- 16 V.S.A. § 166 (approved independent schools).
- 16 V.S.A. § 11 and § 165 (class size minimums referenced by § 828).
- Codified contingent version of 32 V.S.A. ch. 154 (effective July 1, 2029).
- Act 144 of 2026 (appropriations act): the General Fund transfer and FY2027 appropriations.

## Not found

- A JFO explainer of the formula written for FY2027 specifically. Used instead: January 2025 presentation (A13), December 2025 briefing (not quoted), FY2027 figures (A17-A20).
- The FY2027 base education amount in dollars (§ 4001(13)), used for categorical grants and career technical aid.
- Final FY2027 excess spending threshold from the Agency of Education (refuses automated requests; not accessed). The JFO figure is at A18.
- Appropriation for the new school construction aid program.
- education.vermont.gov and tax.vermont.gov were not accessed.

### A1. 16 V.S.A. §§ 4000-4001: policy and definitions

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/133 (accessed 2027-01-01)
- Pinpoint: § 4000(a); § 4001(1), (6), (7), (12), (13), (14), (15)
- File: t16c133.txt

Contingency note: the chapter file prints two versions of many provisions. "Effective until contingency met" is current law. "Effective July 1, 2029 if contingency met" is not in effect. The contingency itself is quoted at A31.

**Fact:** Policy of the chapter.

> (a) The intent of this chapter is to make educational opportunity available to each student in each town on substantially equal terms, in accordance with the Vermont Constitution and the Vermont Supreme Court decision of February 5, 1997, Brigham v. State of Vermont.

**Fact:** Average daily membership (ADM). § 4001(1)(A), CURRENT version ("effective until contingency met").

> (1) “Average daily membership” of a school district or, if needed in order to calculate the appropriate homestead tax rate, of the municipality as defined in 32 V.S.A. § 5401(9), in any year means: (A) The full-time equivalent enrollment of students, as defined by the State Board by rule, who are legal residents of the district or municipality attending a school owned and operated by the district, attending a public school outside the district under section 822a of this title, or for whom the district pays tuition to one or more approved independent schools or public schools outside the district during the annual census period. The census period consists of the 11th day through the 30th day of the school year in which school is actually in session.

**Fact:** State-placed students in ADM. § 4001(1)(B), current.

> (B) The full-time equivalent enrollment in the year before the last census period, of any State-placed students as defined in subdivision 11(a)(28) of this title. A school district that provides for the education of its students by paying tuition to an approved independent school or public school outside the district shall not count a State-placed student for whom it is paying tuition for purposes of determining average daily membership. A school district that is receiving the full amount, as defined by the State Board by rule, of the student’s education costs under subsection 2950(a) of this title shall not count the student for purposes of determining average daily membership. A State-placed student who is counted in average daily membership shall be counted as a student for the purposes of determining weighted student count.

**Fact:** Prekindergarten children in ADM. § 4001(1)(C), current.

> (C) The full-time equivalent enrollment for each prekindergarten child as follows: If a child is enrolled in 10 or more hours of prekindergarten education per week or receives 10 or more hours of essential early education services per week, the child shall be counted as one full-time equivalent pupil. If a child is enrolled in six or more but fewer than 10 hours of prekindergarten education per week or if a child receives fewer than 10 hours of essential early education services per week, the child shall be counted as a percentage of one full-time equivalent pupil, calculated as one multiplied by the number of hours per week divided by ten. A child enrolled in prekindergarten education for fewer than six hours per week shall not be included in the district’s average daily membership.

**Fact:** Education spending. § 4001(6), version in effect now (before July 1, 2027), i.e. FY2027.

> (6) “Education spending” means the amount of the school district budget, any assessment for a joint contract school, career technical center payments made on behalf of the district under subsection 1561(b) of this title, and any amount added to pay a deficit pursuant to 24 V.S.A. § 1523(b) that is paid for by the school district, but excluding any portion of the school budget paid for from any other sources such as endowments, parental fundraising, federal funds, nongovernmental grants, or other State funds such as special education funds paid under chapter 101 of this title. (A) [Repealed.] (B) For all bonds approved by voters prior to July 1, 2024, voter-approved bond payments toward principal and interest shall not be included in “education spending” for purposes of calculating excess spending pursuant to 32 V.S.A. § 5401(12).

**Fact:** § 4001(6)(B) version effective July 1, 2027 (FY2028): the bond date changes.

> (B) For all bonds approved by voters prior to July 1, 2026, voter-approved bond payments toward principal and interest shall not be included in “education spending” for purposes of calculating excess spending pursuant to 32 V.S.A. § 5401(12).

**Fact:** Long-term membership: averaging over two school years. § 4001(7).

> (7) “Long-term membership” of a school district in any school year means the: (A) average of the district’s average daily membership, excluding full-time equivalent enrollment of State-placed students, over two school years, the latter of which is the current school year, plus (B) full-time equivalent enrollment of State-placed students for the most recent of the two years.

**Fact:** Weighted long-term membership; base education amount (used for categorical grants); per pupil education spending. § 4001(12)-(14), current versions.

> (12) “Weighted long-term membership” of a school district in any school year means the long-term membership adjusted pursuant to section 4010 of this title.

> (13) “Base education amount” means a number used to calculate categorical grants awarded under this title that is equal to $6,800.00 per equalized pupil, adjusted as required under section 4011 of this title.

> (14) “Per pupil education spending” of a school district in any school year means the per pupil education spending of that school district as determined under subsection 4010(f) of this title.

### A2. 16 V.S.A. § 4010 (current version): pupil weights

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/133 (accessed 2027-01-01)
- Pinpoint: § 4010(a)-(h), version "Effective until contingency met"
- File: t16c133.txt

**Fact:** Annual determination of membership by category. § 4010(b)(1): grade bands, low income, English learners (EL).

> (b) Determination of average daily membership and weighting categories. On or before the first day of December during each school year, the Secretary shall determine the average daily membership, as defined in subdivision 4001(1) of this title, of each school district for the current school year and shall perform the following tasks. (1) Using average daily membership, list for each school district the number of: (A) pupils in prekindergarten; (B) pupils in kindergarten through grade five; (C) pupils in grades six through eight; (D) pupils in grades nine through 12; (E) pupils whose families are at or below 185 percent of FPL, using the highest number of pupils in the district: (i) that meet this definition under the universal income declaration form; or (ii) who are directly certified for free and reduced-priced meals; and (F) EL pupils.

**Fact:** Low population density and small school categories. § 4010(b)(2)-(3).

> (2)(A) Identify all school districts that have low population density, measured by the number of persons per square mile residing within the land area of the geographic boundaries of the district as of July 1 of the year of determination, equaling: (i) fewer than 36 persons per square mile; (ii) 36 or more persons per square mile but fewer than 55 persons per square mile; or (iii) 55 or more persons per square mile but fewer than 100 persons per square mile.

> (3)(A) Identify all school districts that have one or more small schools, which are schools that have an average two-year enrollment of: (i) fewer than 100 pupils; or (ii) 100 or more pupils but fewer than 250 pupils. (B) As used in subdivision (A) of this subdivision (3), “average two- year enrollment” means the average enrollment of the two most recently completed school years, and “enrollment” means the number of pupils who are enrolled in a school operated by the district on October 1. A pupil shall be counted as one whether the pupil is enrolled as a full-time or part-time student.

**Fact:** Tuitioned students are counted by the sending district. § 4010(c).

> (c) Reporting on weighting categories to the Agency of Education. Each school district shall annually report to the Agency of Education by a date established by the Agency the information needed in order for the Agency to compute the weighting categories under subsection (b) of this section for that district, for all resident students in prekindergarten through grade 12. In order to fulfill this obligation, a school district that pays public tuition on behalf of a resident student (sending district) to a public school in another school district, an approved independent school, an out-of-state school, or a prequalified private prekindergarten education provider (each a receiving school) shall require each resident student in prekindergarten through grade 12 on whose behalf the district pays tuition to complete a form or forms developed by the Agency of Education in order to obtain the information needed in order for the Agency to compute the weighting categories under subsection (b) of this section for all students residing in that district, including students that are educated by a receiving school.

**Fact:** How weights are applied, and grade weights. § 4010(d) and (d)(1).

> (d) Determination of weighted long-term membership. For each weighting category except the small schools weighting category under subdivision (b)(3) of this section, the Secretary shall compute the weighting count by using the long-term membership, as defined in subdivision 4001(7) of this title, in that category. (1) The Secretary shall first apply grade level weights. Each pupil included in long-term membership shall count as one, multiplied by the following amounts: (A) prekindergarten—negative 0.54; (B) grades six through eight—0.36; and (C) grades nine through 12—0.39.

**Fact:** Poverty, EL and population density weights. § 4010(d)(2)-(4).

> (2) The Secretary shall next apply a weight for pupils whose family is at or below 185 percent of FPL. Each pupil included in long-term membership whose family is at or below 185 percent of FPL shall receive an additional weighting amount of 1.03. (3) The Secretary shall next apply a weight for EL pupils. Each EL pupil included in long-term membership shall receive an additional weighting amount of 2.49. (4) The Secretary shall then apply a weight for pupils living in low population density school districts. Each pupil included in long-term membership residing in a low population density school district, measured by the number of persons per square mile residing within the land area of the geographic boundaries of the district as of July 1 of the year of determination, shall receive an additional weighting amount of: (A) 0.15, where the number of persons per square mile is fewer than 36 persons; (B) 0.12, where the number of persons per square mile is 36 or more but fewer than 55 persons; or (C) 0.07, where the number of persons per square mile is 55 or more but fewer than 100.

**Fact:** Small school weight, only where district density is 55 persons per square mile or fewer. § 4010(d)(5)-(6).

> (5) The Secretary shall lastly apply a weight for pupils who attend a small school. If the number of persons per square mile residing within the land area of the geographic boundaries of a school district as of July 1 of the year of determination is 55 or fewer, then, for each pupil listed under subdivision (b)(3)(C) of this section (pupils who attend small schools): (A) where the school has fewer than 100 pupils in average two-year enrollment, the school district shall receive an additional weighting amount of 0.21 for each pupil included in the small school’s average two-year enrollment; or (B) where the small school has 100 or more but fewer than 250 pupils, the school district shall receive an additional weighting amount of 0.07 for each pupil included in the small school’s average two-year enrollment. (6) A school district’s weighted long-term membership shall equal long-term membership plus the cumulation of the weights assigned by the Secretary under this subsection.

**Fact:** Hold harmless, printed as not in effect July 1, 2024 to June 30, 2029. § 4010(e).

> [Subsection (e) not in effect July 1, 2024-June 30, 2029.] (e) Hold harmless. A district’s weighted long-term membership shall in no case be less than 96 and one-half percent of its actual weighted long-term membership the previous year prior to making any adjustment under this subsection.

**Fact:** Per pupil education spending = education spending divided by weighted long-term membership. § 4010(f).

> (f) Determination of per pupil education spending. As soon as reasonably possible after a school district budget is approved by voters, the Secretary shall determine the per pupil education spending for the next fiscal year for the school district. Per pupil education spending shall equal a school district’s education spending divided by its weighted long-term membership.

**Fact:** Weight updates. § 4010(h).

> (h) Updates to weights. On or before January 1, 2027, and on or before January 1 of every fifth year thereafter, the Agency of Education and the Joint Fiscal Office shall calculate, based on their consensus view, updates to the weights to account for cost changes underlying those weights and shall issue a written report on their work to the House and Senate Committees on Education, the House Committee on Ways and Means, and the Senate Committee on Finance. The General Assembly shall update the weights under this section and transportation reimbursement under section 4016 of this title not less than every five years and the implementation date for the updated weights and transportation reimbursement shall be delayed by a year in order to provide school districts with time to prepare their budgets.

### A3. 16 V.S.A. §§ 4011 and 4028: education payment and payment dates

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/133 (accessed 2027-01-01)
- Pinpoint: § 4011(a), (b), (c), (g), (i); § 4028(a)-(c)
- File: t16c133.txt

**Fact:** Appropriation of the education payment. § 4011(a), current.

> (a) Annually, the General Assembly shall appropriate funds for an education payment to pay for statewide education spending, a portion of a base education amount for each adult education and secondary credential program student, and any other amounts the State is obligated to provide under this chapter or chapter 123 of this title.

**Fact:** Base education amount formula. § 4011(b), current.

> (b) For each fiscal year, the base education amount shall be $6,800.00, increased by the most recent National Income and Product Accounts (NIPA) implicit price deflator, as of November 15, for state and local government consumption expenditures and gross investment published by the U.S. Department of Commerce, Bureau of Economic Analysis, from fiscal year 2005 through the fiscal year for which the amount is being determined, plus an additional one-tenth of one percent.

**Fact:** Each district receives an education spending payment. § 4011(c), current.

> (c) Annually, each school district shall receive an education spending payment for support of education costs. An unorganized town or gore shall receive an amount equal to its per pupil education spending for that year for each student. No district shall receive more than its education spending amount.

**Fact:** Career technical tuition for students not in the district ADM. § 4011(g).

> (g) The Secretary shall pay to a school district a percentage of the base education amount for each resident student for whom the district is paying a technical tuition to a regional career technical center but who is not enrolled in the district and therefore not counted in the average daily membership of the district. The percentage of the base education amount to be paid shall be the percentage of the student’s full-time equivalent attendance at the career technical center multiplied by 87 percent.

**Fact:** Statewide average published each October. § 4011(i), current.

> (i) Annually, on or before October 1, the Secretary shall send to school boards for inclusion in town reports and publish on the Agency website the following information: (1) the statewide average district per pupil education spending for the current fiscal year;

**Fact:** Payment dates. § 4028(a), current.

> (a) On or before September 10, December 10, and April 30 of each school year, one-third of the education spending payment under section 4011 of this title shall become due to school districts, except that districts that have not adopted a budget by 30 days before the date of payment under this subsection shall receive one-quarter of the base education amount and upon adoption of a budget shall receive additional amounts due under this subsection.

**Fact:** Categorical aid also comes from the Education Fund. § 4028(b).

> (b) Payments made for special education under chapter 101 of this title, for career technical education under chapter 37 of this title, and for other aid and categorical grants paid for support of education shall also be from the Education Fund.

### A4. 16 V.S.A. §§ 4013-4021: categorical aid

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/133 (accessed 2027-01-01)
- Pinpoint: §§ 4013(d), 4015, 4016, 4017, 4021
- File: t16c133.txt

**Fact:** English learner categorical aid, on top of the weight. § 4013(d), (f).

> (d) Categorical aid. In addition to the EL weight under section 4010 of this title, a school district that has, as determined annually on October 1 of the year: (1) one to five EL students enrolled shall receive State aid of $25,000.00 for that school year; or (2) six to 25 EL students enrolled shall receive State aid of $50,000.00 for that school year.

> (f) Payment. On or before November 1 of each year, the State Treasurer shall withdraw from the Education Fund, based on warrant of the Commissioner of Finance and Management, and shall forward to each school district the aid amount it is owed under this section.

**Fact:** Merger support grants (current law; repealed July 1, 2029 only if the contingency is met). § 4015(a)-(c).

> (a) A school district that was voluntarily formed under 2010 Acts and Resolves No. 153, 2012 Acts and Resolves No. 156, or 2015 Acts and Resolves No. 46, each as amended, and received a merger support grant shall continue to receive that merger support grant, subject to the provisions in subsection (c) of this section.

> (b) A school district that was involuntarily formed under the Final Report of Decisions and Order on Statewide School District Merger Decisions Pursuant to Act 46, Secs. 8(b) and 10 dated November 28, 2018, and that received a small schools grant in fiscal year 2020 shall receive an annual merger support grant in that amount, subject to the provisions in subsection (c) of this section.

> (c)(1) Payment of a merger support grant under this section shall not be made in any year that the school district receives a small school weight under section 4010 of this title.

**Fact:** Transportation reimbursement, 50 percent with a cap. § 4016(a), (c).

> (a) A school district or supervisory union that incurs allowable transportation expenditures shall receive a transportation reimbursement grant each year. The grant shall be equal to 50 percent of allowable transportation expenditures; provided, however, that in any year the total amount of grants under this subsection shall not exceed the total amount of adjusted base year transportation grant expenditures. The total amount of base year transportation grant expenditures shall be $10,000,000.00 for fiscal year 1997, increased each year thereafter by the annual price index for state and local government purchases of goods and services. If in any year the total amount of the grants under this subsection exceed the adjusted base year transportation grant expenditures, the amount of each grant awarded shall be reduced proportionately. Transportation grants paid under this section shall be paid from the Education Fund and shall be added to education spending payment receipts paid under section 4011 of this title.

> (c) A district or supervisory union may apply and the Secretary may pay for extraordinary transportation expenditures incurred due to geographic or other conditions such as the need to transport students out of the school district to attend another school because the district does not maintain a public school.

**Fact:** Universal meals supplement. § 4017(b), (d).

> (b) Public schools. From State funds appropriated to the Agency from the Education Fund for the universal meals supplement, the Agency shall provide a universal meals supplement for the cost of each meal actually provided to each student in the district during the previous quarter when meals are offered to all students at no charge pursuant to subdivision 1264(a)(1)(B) of this title.

> (d) Universal meals supplement. The universal meals supplement amount for breakfast shall be a sum equal to the federal reimbursement rate for a free school breakfast less the federal reimbursement rate for a paid school breakfast, using rates identified annually by the Agency of Education from payment levels established annually by the U.S. Department of Agriculture.

**Fact:** Adult education appropriation. § 4021(b), current.

> (b) Annual appropriation. Annually, the General Assembly shall appropriate funds to pay for adult education and literacy activities in an amount equal to 26 percent of the base education amount multiplied by the statewide AEL student count. The General Assembly shall appropriate 40 percent of the funds from the Education Fund and 60 percent of the funds from the General Fund.

### A5. 16 V.S.A. §§ 4025-4027: Education Fund sources, uses and reserve

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/133 (accessed 2027-01-01)
- Pinpoint: § 4025(a), (b), (d); § 4026(b), (c); § 4027(b)
- File: t16c133.txt

**Fact:** Sources: statewide education tax, lottery. § 4025(a)(1), (3).

> (a) The Education Fund is established to comprise the following: (1) all revenue paid to the State from the statewide education tax on nonhomestead and homestead property under 32 V.S.A. chapter 135;

> (3) revenues from State lotteries under 31 V.S.A. chapter 14 and from any multijurisdictional lottery game authorized under that chapter;

**Fact:** Meals and rooms share: 29 percent until July 1, 2027 (FY2027); 32.5 percent from July 1, 2027.

> (4) 29 percent of the revenues from the meals and rooms taxes imposed under 32 V.S.A. chapter 225;

> (4) 32.5 percent of the revenues from the meals and rooms taxes imposed under 32 V.S.A. chapter 225;

**Fact:** Purchase and use tax share: 27 percent until July 1, 2027; 21 percent from July 1, 2027.

> (5) 27 percent of the revenues raised from the purchase and use tax imposed by 32 V.S.A. chapter 219, notwithstanding 19 V.S.A. § 11(1);

> (5) 21 percent of the revenues raised from the purchase and use tax imposed by 32 V.S.A. chapter 219, notwithstanding 19 V.S.A. § 11(1);

**Fact:** Remaining sources. § 4025(a)(6)-(11).

> (6) revenues raised from the sales and use tax imposed by 32 V.S.A. chapter 233; (7) Medicaid reimbursement funds pursuant to subsection 2959a(f) of this title. (8) land use change tax revenue deposited pursuant to 32 V.S.A. § 3757(d); (9) uniform capacity tax revenue deposited pursuant to 32 V.S.A. § 8701(b)(3); (10) wind-powered electric generating facilities tax deposited pursuant to 32 V.S.A. § 5402c; and (11) revenues from the short-term rental surcharge under 32 V.S.A. § 9301.

**Fact:** Uses. § 4025(b)(1), (3) (current), (4).

> (b) Monies in the Education Fund shall be used for the following: (1) To make payments to school districts and supervisory unions for the support of education in accordance with the provisions of section 4028 of this title, other provisions of this chapter, the provisions of 32 V.S.A. chapter 135, and the Flexible Pathways Initiative established by section 941 of this title, but excluding adult education and literacy programs under section 945 of this title.

> (3) To make payments required under 32 V.S.A. § 6066(a)(1) and only that portion attributable to education taxes, as determined by the Commissioner of Taxes, of payments required under 32 V.S.A. § 6066(a)(3). The State Treasurer shall withdraw funds from the Education Fund upon warrants issued by the Commissioner of Finance and Management based on information supplied by the Commissioner of Taxes.

> (4) To make payments to the Vermont Teachers’ Retirement Fund and the Retired Teachers’ Health and Medical Benefits Fund for the normal contributions in accordance with subsections 1944(c) and 1994b(h) of this title.

**Fact:** Repeal trigger if the fund is used for other purposes. § 4025(d).

> (d) Upon withdrawal of funds from the Education Fund for any purpose other than those authorized by this section, 32 V.S.A. chapter 135 (education property tax) is repealed.

**Fact:** Stabilization reserve, five percent. § 4026(b), current.

> (b) There is hereby created an Education Fund budget stabilization reserve determined on a budgetary basis and administered by the Commissioner of Finance and Management. Any budgetary basis undesignated Education Fund surplus occurring at the close of a fiscal year shall be reserved within the Education Fund budget stabilization reserve, provided that the balance reserved shall not exceed five percent of the prior fiscal year education fund appropriations, reduced by the amount distributed to school districts by municipalities for netting purposes under 32 V.S.A. § 5402(c), and any additional amounts as may be authorized by the General Assembly.

**Fact:** Superintendents report adopted budgets. § 4027(b).

> (b) Annually, on or before June 1, each superintendent shall report to the Agency, on a form prescribed by the Secretary, each education budget that was adopted by May 1 for the following fiscal year by the member districts of the supervisory union and for which no petition for reconsideration has been filed.

### A6. Act 127 of 2022 (S.287): pupil weights, suspensions

- Type: public act
- Issuing body: Vermont General Assembly
- Date: May 23, 2022
- URL: https://legislature.vermont.gov/Documents/2022/Docs/ACTS/ACT127/ACT127%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Sec. 7 (later repealed by Act 84), Sec. 8(a)-(c), Sec. 30
- File: act127-2022.txt

Caution: act text extraction can run struck and inserted words together. Sec. 7 quote is the capping clause only.

**Fact:** Sec. 7 five percent cap on rate increases, AS ENACTED. Repealed retroactively by Act 84 (A7). Do not describe as current.

> homestead property tax rate shall be increased by not more than five percent over the prior fiscal year in each fiscal year for five fiscal years, from fiscal year 2025 through fiscal year 2029.

**Fact:** Sec. 8(a) suspension of the excess spending penalty, AS ENACTED. Repealed by Act 183 § 19 (A8).

> (a) Suspension of excess spending penalty. Notwithstanding any provision of law to the contrary, the excess spending penalty under 16 V.S.A. § 4001(6)(B) and 32 V.S.A. § 5401(12) is suspended during fiscal years 2024– 2029.

**Fact:** Sec. 8(b) suspension of hold harmless (still reflected in the codified § 4010(e) note).

> (b) Suspension of hold harmless provision. Notwithstanding any provision of law to the contrary, the hold harmless provision under 16 V.S.A. § 4010(e) is suspended during fiscal years 2025–2029.

**Fact:** Sec. 30(b): the new weights (Sec. 4) took effect July 1, 2024 (FY2025).

> (b) The following sections shall take effect on July 1, 2024: (1) Sec. 4 (amendment to 16 V.S.A. § 4010; determination of weighted long-term membership and per pupil education spending);

### A7. Act 84 of 2024 (H.850): tax rate discount, FY2025-2029

- Type: public act
- Issuing body: Vermont General Assembly
- Date: February 22, 2024
- URL: https://legislature.vermont.gov/Documents/2024/Docs/ACTS/ACT084/ACT084%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 2, 3
- File: act084-2024.txt

This is session law, not codified in the Vermont Statutes.

**Fact:** Act 127 Sec. 7 (the five percent cap) repealed. Sec. 2.

> Notwithstanding 1 V.S.A. § 214, 2022 Acts and Resolves No. 127, Sec. 7 (calculation of tax rates and tax rate review) is repealed retroactively on June 1, 2022.

**Fact:** Discount of $0.01 per relative percent decrease in weighted membership share, as enacted (amended by Act 183 § 16, A8). Sec. 3(c).

> (c) Notwithstanding 16 V.S.A. chapter 133, 32 V.S.A. chapter 135, or any other provision of law to the contrary, a school district shall receive a decrease to its homestead property tax rate in fiscal year 2025 equal to $0.01 for every relative percent decrease calculated under subsection (b) of this section, rounded to the nearest whole cent. The tax rate decrease shall phase out in the following

**Fact:** Phase-out: FY2027 is 60 percent of the FY2025 decrease. DISCOUNT STILL APPLIES IN FY2027 (and FY2028 at 40 percent, FY2029 at 20 percent). Sec. 3(c)(2)-(4).

> (2) A district shall receive a decrease to its homestead property tax rate in fiscal year 2027 equal to 60 percent of the rate decrease it received under subsection (b) of this section.

> (3) A district shall receive a decrease to its homestead property tax rate in fiscal year 2028 equal to 40 percent of the rate decrease it received under subsection (b) of this section.

> (4) A district shall receive a decrease to its homestead property tax rate in fiscal year 2029 equal to 20 percent of the rate decrease it received under subsection (b) of this section.

**Fact:** Floor of $1.00 and income percentage. Sec. 3(d)-(e).

> (d) Notwithstanding subsection (c) of this section, 16 V.S.A. chapter 133, 32 V.S.A. chapter 135, or any other provision of law to the contrary, if a tax rate decrease under this section would cause a district to have a homestead property tax rate of less than $1.00, the rate shall instead be $1.00.

> (e) Notwithstanding 32 V.S.A. chapters 135 and 154, or any other provision of law to the contrary, a school district’s income percentage shall be calculated according to the decrease under this section.

### A8. Act 183 of 2024 (H.887): statewide adjustment, excess spending restored, ballot language

- Type: public act
- Issuing body: Vermont General Assembly
- Date: Became law June 17, 2024 (veto override)
- URL: https://legislature.vermont.gov/Documents/2024/Docs/ACTS/ACT183/ACT183%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 10, 13, 16, 19, 25
- File: act183-2024.txt

**Fact:** Sec. 10 repeals the Act 127 suspension of ballot language.

> 2022 Acts and Resolves No. 127, Sec. 8(c) (suspension of ballot language requirement) is repealed.

**Fact:** The statewide adjustment is introduced under this act. Sec. 13.

> On or before September 1, 2024, the Secretary of Education, in consultation with the Commissioner of Taxes, shall conduct outreach to inform school districts, public education stakeholders, and the general public of the use of statewide adjustments under this act.

**Fact:** Act 84 discount is divided by the statewide adjustment. Sec. 16 (amending Act 84 § 3(c)).

> relative percent decrease calculated under subsection (b) of this section divided by the statewide adjustment, rounded to the nearest whole cent.

**Fact:** Sec. 19 repeals the excess spending suspension.

> 2022 Acts and Resolves No. 127, Sec. 8(a) (suspension of laws) is repealed.

**Fact:** Effective date: statewide adjustment and restored excess spending from July 1, 2025 (FY2026). Sec. 25(b).

> (b) Secs. 13a–16 (CLA effect on tax rates and statewide adjustment) and 19 (repeal of excess spending suspension) shall take effect July 1, 2025.

### A9. 16 V.S.A. ch. 9: who votes on a school budget

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/009 (accessed 2027-01-01)
- Pinpoint: §§ 422(a), 428, 511, 563(11)
- File: t16c009.txt

**Fact:** Annual meeting. § 422(a).

> (a) The annual town meeting shall be the annual town school district meeting. However, at any annual or special school district meeting, the electorate may authorize the annual school district meeting to be held on another date so long as the meeting is held after February 1 and before June 15.

**Fact:** The electorate votes school money; if not approved, special meeting. § 428(a)-(b).

> (a) At each annual town school district meeting, the electorate shall vote such sums of money as it deems necessary for the support of schools. If such sums are not approved or acted upon at the annual meeting, the electorate shall vote such questions at a duly warned special school district meeting. A district may vote money necessary for the support of its schools to the end of the full school year next ensuing.

> (b) If the electorate of a school district votes for its budget by Australian ballot, it shall do so using ballot language jointly developed by the Secretary of Education and the Secretary of State and adopted by the State Board, by rule.

**Fact:** Board prepares the budget. § 563(11)(A), and contents (C)(iii)-(iv), current.

> (11)(A) Shall prepare and distribute annually a proposed budget for the next school year according to such major categories as may from time to time be prescribed by the Secretary.

> (iii) the anticipated homestead tax rate and the percentage of household income used to determine income sensitivity in the district as a result of passage of the budget, including those portions of the tax rate attributable to supervisory union assessments; and (iv) the definition of “education spending,” the number of pupils and number of equalized pupils in the school district, and the district’s education spending per equalized pupil in the proposed budget and in each of the prior three years.

**Fact:** Required ballot wording. § 563(11)(D), CURRENT version ("effective until contingency met"; a different form takes effect January 15, 2029 only if the contingency is met).

> (D) The board shall present the budget to the voters by means of a ballot in the following form: “Article #1 (School Budget): Shall the voters of the school district approve the school board to expend $ ______ , which is the amount the school board has determined to be necessary for the ensuing fiscal year? The ______ District estimates that this proposed budget, if approved, will result in per pupil education spending of $______ , which is ______ % higher/lower than per pupil education spending for the current year.”

### A10. 16 V.S.A. ch. 11: union district budgets and rejected budgets

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/011 (accessed 2027-01-01)
- Pinpoint: §§ 723, 732, 750
- File: t16c011.txt

Note: 17 V.S.A. § 2680(c)(2), which governs the revote, was not saved (see "Needed from legislature"). The consequence for payments is at A3 (§ 4028(a)) and for tax bills at A12 (§ 5402(b)(3)).

**Fact:** Unified union district budget and rejection. § 732(a)-(c).

> The board of a unified union school district shall prepare and distribute a proposed budget annually for the next school year pursuant to the provisions of subdivision 563(11) (powers of school boards; budget) of this title. (b) If the voters do not approve the board’s proposed budget, then the board shall prepare and present a revised proposed budget pursuant to 17 V.S.A. § 2680(c)(2) (local elections; Australian ballot system; rejected budget).

> (c) If the voters do not approve a budget on or before June 30 of any year, then the board of the unified union school district may borrow funds pursuant to the authority granted under section 566 (school district; authority to borrow) of this title.

**Fact:** Union elementary or union high school district budget and rejection. § 750(a)-(b).

> The board of a union elementary or union high school district shall prepare and distribute a proposed budget annually for the next school year pursuant to the provisions of subdivision 563(11) (powers of school boards; budget) of this title. (b) If the voters do not approve the board’s proposed budget, then the board shall prepare a revised proposed budget pursuant to 17 V.S.A. § 2680(c)(2) (local elections using the Australian ballot system; rejected budget).

### A11. 32 V.S.A. § 5401: tax definitions, excess spending, yields

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/32/135 (accessed 2027-01-01)
- Pinpoint: § 5401(3), (6), (9), (12), (13), (15)-(19)
- File: t32c135.txt

The codified (13)(A) does not contain "multiplied by the statewide adjustment", which Act 183 § 13a had added. This is not a codification error: Act 73 § 69 struck those words (shown struck through in the act PDF, p. 143; "statewide adjustment correction"). The statewide adjustment operates through § 5402(b)(1) (A12).

**Fact:** Common level of appraisal (CLA). § 5401(3).

> (3) “Common level of appraisal” means the ratio of the aggregate value of local education property tax grand list to the aggregate value of the equalized education property tax grand list.

**Fact:** Equalized education property tax grand list. § 5401(6).

> (6) “Equalized education property tax grand list” means one percent of the aggregate fair market value of all nonhomestead and homestead property that is required to be listed at fair market value as certified during that year by the Director of Property Valuation and Review under section 5406 of this title, plus one percent of the aggregate value of property required to be listed at a value established under a stabilization agreement described under section 5404a of this title, plus one percent of the aggregate use value established under chapter 124 of this title of all nonhomestead property that is enrolled in the use value appraisal program.

**Fact:** Municipality includes an incorporated school district. § 5401(9).

> (9) “Municipality” means a city, town, unorganized town, village, grant, or gore; or, in the case of property located within the territorial limits of an incorporated school district, “municipality” means an incorporated school district.

**Fact:** EXCESS SPENDING, version in effect for FY2027 ("effective until July 1, 2027"): above 118 percent of the FY2025 statewide average, inflated. § 5401(12).

> (12) “Excess spending” means: (A) The per pupil spending amount of the district’s education spending, as defined in 16 V.S.A. § 4001(6), plus any amount required to be added from a capital construction reserve fund under 24 V.S.A. § 2804(b). (B) In excess of 118 percent of the statewide average district per pupil education spending increased by inflation, as determined by the Secretary of Education on or before November 15 of each year based on the passed budgets to date. As used in this subdivision (B), “increased by inflation” means increasing the statewide average district per pupil education spending for fiscal year 2025 by the most recent National Income and Product Accounts (NIPA) implicit price deflator, as of November 15, for state and local government consumption expenditures and gross investment published by the U.S. Department of Commerce, Bureau of Economic Analysis, from fiscal year 2025 through the fiscal year for which the amount is being determined.

**Fact:** Excess spending, version effective July 1, 2027 (FY2028 on) from Act 169; repealed July 1, 2029 only if contingency met.

> (12) “Excess spending” means the per pupil spending amount of the district’s education spending, as defined in 16 V.S.A. § 4001(6), plus any amount required to be added from a capital construction reserve fund under 24 V.S.A. § 2804(b), that exceeds the excess spending threshold, as determined by the Secretary of Education on or before November 15 of each year based on the passed budgets to date.

**Fact:** Spending adjustments (how spending sets the rate). § 5401(13)(A)-(B), current.

> (13)(A) “Education property tax spending adjustment” means the greater of one or a fraction in which: (i) the numerator is the district’s per pupil education spending plus excess spending for the school year, and (ii) the denominator is the property dollar equivalent yield for the school year, as defined in subdivision (15) of this section. (B) “Education income tax spending adjustment” means the greater of one or a fraction in which the numerator is the district’s per pupil education spending plus excess spending for the school year, and the denominator is the income dollar equivalent yield for the school year, as defined in subdivision (16) of this section.

**Fact:** Yields. § 5401(15)-(16), current.

> (15) “Property dollar equivalent yield” means the amount of per pupil education spending that would result in a district having a homestead tax rate of $1.00 per $100.00 of equalized education property value.

> (16) “Income dollar equivalent yield” means the amount of per pupil education spending that would result in a district having an income percentage in subdivision 6066(a)(2) of this title of 2.0 percent.

**Fact:** Statewide adjustment. § 5401(17).

> (17) “Statewide adjustment” means the ratio of the aggregate education property tax grand list of all municipalities to the aggregate value of the equalized education property tax grand list of all municipalities.

**Fact:** Excess spending base and threshold, effective July 1, 2027 (repealed June 30, 2029). § 5401(18)-(19).

> (18) “Excess spending base” means the statewide average district per pupil education spending for fiscal year 2025, as adjusted for inflation. The excess spending base shall be adjusted for inflation by adjusting the excess spending base by the change in the National Income and Product Accounts (NIPA) implicit price deflator for state and local government consumption expenditures published by the U.S. Department of Commerce, Bureau of Economic Analysis, as of November 15, from fiscal year 2025 through the fiscal year for which the amount is being determined, and rounding upward to the nearest whole dollar amount. (19) “Excess spending threshold” means 112.5 percent of the excess spending base.

### A12. 32 V.S.A. §§ 5402, 5402b, 5405: rates, billing, yield recommendation, equalization

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/32/135 (accessed 2027-01-01)
- Pinpoint: § 5402(a), (b), (c), (e); § 5402b(a)-(d); § 5405(a), (g)
- File: t32c135.txt

**Fact:** Statewide tax and base rates. § 5402(a), current. The $1.59 nonhomestead rate is overridden each year by session law (FY2027: $1.643, A17).

> (a) A statewide education tax is imposed on all nonhomestead and homestead property at the following rates: (1) The tax rate for nonhomestead property shall be $1.59 per $100.00 divided by the statewide adjustment. (2) The tax rate for homestead property shall be $1.00 multiplied by the education property tax spending adjustment for the municipality per $100.00 of equalized education property value as most recently determined under section 5405 of this title. The homestead property tax rate for each municipality that is a member of a union or unified union school district shall be calculated as required under subsection (e) of this section.

**Fact:** Rates divided by CLA over statewide adjustment. § 5402(b)(1), current.

> (1) The Commissioner of Taxes shall determine for each municipality the education tax rates under subsection (a) of this section divided by the number resulting from dividing the municipality’s most recent common level of appraisal by the statewide adjustment. The legislative body in each municipality shall then bill each property taxpayer at the homestead or nonhomestead rate determined by the Commissioner under this subdivision, multiplied by the education property tax grand list value of the property, properly classified as homestead or nonhomestead property and without regard to any other tax classification of the property.

**Fact:** If no budget is voted by June 30. § 5402(b)(3), current.

> (3) If a district has not voted a budget by June 30, an interim homestead education tax shall be imposed at the base rate determined under subdivision (a)(2) of this section, divided by the number resulting from dividing the municipality’s most recent common level of appraisal by the statewide adjustment, but without regard to any spending adjustment under subdivision 5401(13) of this title. Within 30 days after a budget is adopted and the deadline for reconsideration has passed, the Commissioner shall determine the municipality’s homestead tax rate as required under subdivision (1) of this subsection.

**Fact:** Towns pay the state twice a year. § 5402(c)(1), current.

> (c)(1) The treasurer of each municipality shall by December 1 of the year in which the tax is levied and on June 1 of the following year pay to the State Treasurer for deposit in the Education Fund one-half of the municipality’s statewide nonhomestead tax and one-half of the municipality’s homestead education tax, as determined under subdivision (b)(1) of this section.

**Fact:** Municipalities in union or unified union districts. § 5402(e), current.

> (e) The Commissioner of Taxes shall determine a homestead education tax rate for each municipality that is a member of a union or unified union school district as follows: (1) For a municipality that is a member of a unified union school district, use the base rate determined under subdivision (a)(2) of this section and a spending adjustment under subdivision 5401(13) of this title based upon the per pupil education spending of the unified union.

> (2) For a municipality that is a member of a union school district: (A) Determine the municipal district homestead tax rate using the base rate determined under subdivision (a)(2) of this section and a spending adjustment under subdivision 5401(13) of this title based on the per pupil education spending in the municipality who attends a school other than the union school. (B) Determine the union district homestead tax rate using the base rate determined under subdivision (a)(2) of this section and a spending adjustment under subdivision 5401(13) of this title based on the per pupil education spending of the union school district. (C) Determine a combined homestead tax rate by calculating the weighted average of the rates determined under subdivisions (A) and (B) of this subdivision (2), with weighting based upon the ratio of union school long-term membership, as defined in 16 V.S.A. § 4001(7), from the member municipality to total long-term membership of the member municipality; and the ratio of long-term membership attending a school other than the union school to total long-term membership of the member municipality.

**Fact:** Commissioner recommends by December 1. § 5402b(a), version effective until July 1, 2028.

> (a) Annually, not later than December 1, the Commissioner of Taxes, after consultation with the Secretary of Education, the Secretary of Administration, and the Joint Fiscal Office, shall calculate and recommend a property dollar equivalent yield, an income dollar equivalent yield, and a nonhomestead property tax rate for the following fiscal year.

**Fact:** Yields carry over unless the General Assembly sets them. § 5402b(b).

> (b) For each fiscal year, the property dollar equivalent yield and the income dollar equivalent yield shall be the same as in the prior fiscal year, unless set otherwise by the General Assembly.

**Fact:** Equalized grand list determined annually. § 5405(a), current.

> (a) Annually, on or before April 1, the Commissioner shall determine the equalized education property tax grand list and coefficient of dispersion for each municipality in the State;

**Fact:** Common level of appraisal on the tax bill. § 5405(g), current.

> (g) The Commissioner shall provide to municipalities for the front of property tax bills the district homestead property tax rate before equalization, the nonhomestead tax rate before equalization, and the calculation process that creates the equalized homestead and nonhomestead tax rates. The Commissioner shall further provide to municipalities for the back of property tax bills an explanation of the common level of appraisal, including its origin and purpose.

### A13. Education Finance in Vermont (presentation)

- Type: agency document
- Issuing body: Vermont Legislative Joint Fiscal Office (JFO), Julia Richter
- Date: January 10, 2025
- URL: https://ljfo.vermont.gov/files/10760/wjulia-richtereducation-finance-in-vermont1-10-2025 (accessed 2027-01-01)
- Pinpoint: pages 3, 5, 17, 20, 23
- File: jfo-explainer-2025.txt

**Fact:** Overview of the system.

> • Statewide funding formula coupled with local property tax administration • School district spending is determined at the local level • School boards set budgets that must be approved by voters • The General Assembly sets yields and property tax rates annually at the level necessary to fund education expenditures

**Fact:** Town in more than one district. p. 17.

> • If a town belongs to more than one school district, the homestead tax rate is weighted by enrollment in each district

**Fact:** Payment dates and town meeting vote. p. 5.

> March (usually at town meeting) • Vermonters vote on school district budgets

**Fact:** Property tax credit, income above $115,000 (a calculated figure, not in statute; figure is as of January 2025). p. 20.

> Greater than $115,000* Household will not qualify for a property tax credit *Note: The figure of $115,000 is not included in statute and is calculated annually

### A14. Understanding the Common Level of Appraisal

- Type: agency document
- Issuing body: Vermont Legislative Joint Fiscal Office (JFO)
- Date: undated (VT LEG #343122 v.7)
- URL: https://ljfo.vermont.gov/files/5606/understanding_the_common_level_of_appraisal (accessed 2027-01-01)
- Pinpoint: questions 1-4
- File: a-cla.txt

Predates the statewide adjustment (FY2026), which its worked example does not include.

**Fact:** What the CLA is.

> The common level of appraisal (CLA) adjusts the locally assessed property values to the estimated fair market value. The CLA ensures that each town is treated equally and uniformly – regardless of when they last appraised. The CLA is unique in each town and is calculated annually by the Department of Taxes.

**Fact:** How it changes rates.

> In practice, the CLA is used to adjust both the homestead and nonhomestead education tax rates instead of changing the assessed value of the tax payer’s property. Mathematically, this provides the same result, ensuring that all properties are evaluated at their current/fair market value.

### A15. 32 V.S.A. ch. 154: income-based property tax credit, current law (FY2027)

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/32/154 (accessed 2027-01-01)
- Pinpoint: §§ 6061(4), (11), (14), (17); 6066(a)-(c); 6067; 6068(a)
- File: t32c154.txt

The credit applies to the following year's bill (see A13, A19). The whole chapter is replaced July 1, 2029 only if the contingency is met.

**Fact:** Household income. § 6061(4)(A).

> (4)(A) “Household income” means modified adjusted gross income, but not less than zero, received in a calendar year by:

**Fact:** Housesite: up to two acres. § 6061(11).

> (11) “Housesite” means that portion of a homestead, as defined under subdivision 5401(7) of this title but not under subdivision 5401(7)(G) of this title, that includes as much of the land owned by the claimant surrounding the dwelling as is reasonably necessary for use of the dwelling as a home, but in no event more than two acres per dwelling unit, and, in the case of multiple dwelling units, not more than two acres per dwelling unit up to a maximum of 10 acres per parcel.

**Fact:** Statewide education tax rate and equalized housesite value. § 6061(14), (17).

> (14) “Statewide education tax rate” means the homestead education property tax rate multiplied by the municipality’s education spending adjustment under subdivision 5402(a)(2) of this title and the statewide adjustment of the taxable year as defined in subdivision 5401(17) of this title and used to calculate taxes assessed in the municipal fiscal year that began in the taxable year.

> (17) “Equalized value of the housesite in the taxable year” means the value of the housesite on the grand list for April 1 of the taxable year, divided by the municipality’s common level of appraisal of the taxable year.

**Fact:** Credit, income $90,000 or more: housesite cap $225,000. § 6066(a)(1)(A). The statute states no upper income limit.

> (1)(A) For a claimant with household income of $90,000.00 or more: (i) the statewide education tax rate, multiplied by the equalized value of the housesite in the taxable year; (ii) minus (if less) the sum of: (I) the income percentage of household income for the taxable year; plus (II) the statewide education tax rate, multiplied by the equalized value of the housesite in the taxable year in excess of $225,000.00.

**Fact:** Income over $47,000 and under $90,000, current version: $400,000 cap. § 6066(a)(1)(B).

> (B) For a claimant with household income of less than $90,000.00 but more than $47,000.00, the statewide education tax rate, multiplied by the equalized value of the housesite in the taxable year, minus (if less) the sum of: (i) the income percentage of household income for the taxable year; plus (ii) the statewide education tax rate, multiplied by the equalized value of the housesite in the taxable year in excess of $400,000.00.

**Fact:** Income up to $47,000, current: includes the $15,000 housesite reduction alternative. § 6066(a)(1)(C).

> (C) For a claimant whose household income does not exceed $47,000.00, the statewide education tax rate, multiplied by the equalized value of the housesite in the taxable year, minus the lesser of: (i) the sum of the income percentage of household income for the taxable year plus the statewide education tax rate, multiplied by the equalized value of the housesite in the taxable year in excess of $400,000.00; or (ii) the statewide education tax rate, multiplied by the equalized value of the housesite in the taxable year reduced by $15,000.00.

**Fact:** Income percentage. § 6066(a)(2).

> (2) “Income percentage” in this section means two percent, multiplied by the education income tax spending adjustment under subdivision 5401(13)(B) of this title for the property tax year that begins in the claim year for the municipality in which the homestead residence is located.

**Fact:** Municipal tax credit, current. § 6066(a)(3).

> (3) A claimant whose household income does not exceed $47,000.00 shall also be entitled to an additional credit amount from the claimant’s municipal taxes for the upcoming fiscal year that is equal to the amount by which the municipal property taxes for the municipal fiscal year that began in the taxable year upon the claimant’s housesite exceeds a percentage of the claimant’s household income for the taxable year as follows: | If household income (rounded | | then the taxpayer is entitled to | to the nearest dollar) is: | | credit for the reduced property tax in excess of this percent of that income: | $0.00 — 9,999.00 | | 1.50 | $10,000.00 — 47,000.00 | | 3.00

**Fact:** Additional education tax credit, current. § 6066(a)(4)-(5).

> (4) A claimant whose household income does not exceed $47,000.00 shall also be entitled to an additional credit amount from the claimant’s statewide education tax for the upcoming fiscal year that is equal to the amount by which the education property tax for the municipal fiscal year that began in the taxable year upon the claimant’s housesite, reduced by the credit amount determined under subdivisions (1) and (2) of this subsection, exceeds a percentage of the claimant’s household income for the taxable year as follows: | If household income (rounded | | then the taxpayer is entitled to | to the nearest dollar) is: | | credit for the reduced property tax in excess of this percent of that income: | $0.00 — 9,999.00 | | 0.5 | $10,000.00 — 24,999.00 | | 1.5 | $25,000.00 — 47,000.00 | | 2.0

> (5) In no event shall the credit provided for in subdivision (3) or (4) of this subsection exceed the amount of the reduced property tax. The credits under subdivision (4) of this subsection shall be calculated considering only the tax due on the first $400,000.00 in equalized housesite value.

**Fact:** Renter credit, current (FY2027 one-year expansion, claim year 2027): max $3,250, 12.5 percent. § 6066(b)(1).

> (b)(1) An eligible claimant who rented the homestead shall be entitled to a credit for the taxable year in an amount not to exceed $3,250.00, to be calculated as follows: (A) If the claimant’s income is less than or equal to the extremely low-income limit, the claimant shall be entitled to a credit in the amount of 12.5 percent of fair market rent.

> (C) If the claimant’s income is greater than the very low-income limit, the claimant shall not be entitled to a renter credit. (D) A claimant who is eligible for a renter credit, including pursuant to this subsection (b), and who receives a rental subsidy shall be entitled to a credit in the amount of 12.5 percent of gross rent paid.

**Fact:** Eligibility. § 6066(c).

> (c) To be eligible for an adjustment or credit under this chapter, the claimant: (1) must have been domiciled in this State during the entire taxable year; (2) may not be a person claimed as a dependent by any taxpayer under the federal Internal Revenue Code during the taxable year; and (3) in the case of a renter, shall have rented property for at least six calendar months, which need not be consecutive, during the taxable year.

**Fact:** Maximum credits, current. § 6067.

> [Effective until July 1, 2027; see also 32 V.S.A. § 6067 effective July 1, 2027, set out below.] Only one individual per household per taxable year shall be entitled to a property tax credit under this chapter. An individual who received a homestead exemption or credit with respect to property taxes assessed by another state for the taxable year shall not be entitled to receive a credit under this chapter. No taxpayer shall receive a renter credit under subsection 6066(b) of this title in excess of $3,250.00. No taxpayer shall receive a property tax credit under subdivision 6066(a)(3) of this title greater than $2,400.00 or cumulative credit under subdivisions 6066(a)(1), (2), and (4) of this title greater than $5,600.00.

**Fact:** Filing deadline. § 6068(a).

> (a) A property tax credit claim or request for allocation of an income tax refund to homestead property tax payment shall be filed with the Commissioner on or before the due date for filing the Vermont income tax return, without extension, and shall describe the school district in which the homestead property is located and shall particularly describe the homestead property for which the credit or allocation is sought, including the school parcel account number prescribed in subsection 5404(b) of this title.

### A16. 32 V.S.A. ch. 154: versions effective July 1, 2027 (FY2028), from Act 169

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/32/154 (accessed 2027-01-01)
- Pinpoint: §§ 6066(a)(1)(B)-(C), (a)(3)-(4), (b)(1); 6067
- File: t32c154.txt

**Fact:** Thresholds rise to $50,000.

> (C) For a claimant whose household income does not exceed $50,000.00

> (3) A claimant whose household income does not exceed $50,000.00 shall also be entitled to an additional credit amount from the claimant’s municipal taxes for the upcoming fiscal year that is equal to the amount by which the municipal property taxes for the municipal fiscal year that began in the taxable year upon the claimant’s housesite exceeds a percentage of the claimant’s household income for the taxable year as follows: | If household income (rounded | | then the taxpayer is entitled to | to the nearest dollar) is: | | credit for the reduced property tax in excess of this percent of that income: | $0.00 — 9,999.00 | | 1.50 | $10,000.00 — 50,000.00 | | 3.00

> (4) A claimant whose household income does not exceed $50,000.00 shall also be entitled to an additional credit amount from the claimant’s statewide education tax for the upcoming fiscal year that is equal to the amount by which the education property tax for the municipal fiscal year that began in the taxable year upon the claimant’s housesite, reduced by the credit amount determined under subdivisions (1) and (2) of this subsection, exceeds a percentage of the claimant’s household income for the taxable year as follows: | If household income (rounded | | then the taxpayer is entitled to | to the nearest dollar) is: | | credit for the reduced property tax in excess of this percent of that income: | $0.00 — 9,999.00 | | 0.5 | $10,000.00 — 24,999.00 | | 1.5 | $25,000.00 — 50,000.00 | | 2.0

**Fact:** Renter credit reverts: max $2,500, 10 percent.

> (b)(1) An eligible claimant who rented the homestead shall be entitled to a credit for the taxable year in an amount not to exceed $2,500.00, to be calculated as follows: (A) If the claimant’s income is less than or equal to the extremely low-income limit, the claimant shall be entitled to a credit in the amount of 10 percent of fair market rent.

**Fact:** Maximum credits from FY2028: $2,600 municipal, $6,000 education.

> [Effective July 1, 2027; see also 32 V.S.A. § 6067 effective until July 1, 2027, set out above.] Only one individual per household per taxable year shall be entitled to a property tax credit under this chapter. An individual who received a homestead exemption or credit with respect to property taxes assessed by another state for the taxable year shall not be entitled to receive a credit under this chapter. No taxpayer shall receive a renter credit under subsection 6066(b) of this title in excess of $2,500.00. No taxpayer shall receive a property tax credit under subdivision 6066(a)(3) of this title greater than $2,600.00 or cumulative credit under subdivisions 6066(a)(1), (2), and (4) of this title greater than $6,000.00.

### A17. Act 169 of 2026 (H.949): FY2027 yields and rates; FY2028+ changes

- Type: public act
- Issuing body: Vermont General Assembly
- Date: June 18, 2026
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT169/ACT169%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 1, 7, 15, 16
- File: act169-2026.txt

**Fact:** FY2027 property and income yields and nonhomestead rate. Sec. 1.

> For fiscal year 2027 only: (1) Pursuant to 32 V.S.A. § 5402b(b), the property dollar equivalent yield shall be $9,401.00. (2) Pursuant to 32 V.S.A. § 5402b(b), the income dollar equivalent yield shall be $12,960.00. (3) Notwithstanding 32 V.S.A. § 5402(a)(1) and any other provision of law to the contrary, the nonhomestead property tax rate shall be $1.643 per $100.00 of equalized education property value.

**Fact:** Excess spending threshold transition FY2028-2032. Sec. 7 (first part).

> Notwithstanding 32 V.S.A. § 5401(19), beginning in fiscal year 2028, the excess spending threshold shall annually decrease according to the following schedule until reaching the statutory excess spending threshold in fiscal year 2032: (1) in fiscal year 2028, 115.5 percent of the excess spending base; (2) in fiscal year 2029, 114.5 percent of the excess spending base; (3) in fiscal year 2030, 113.5 percent of the excess spending base;

**Fact:** Sec. 7 (rest).

> (4) in fiscal year 2031, 113 percent of the excess spending base; and (5) in fiscal year 2032, 112.5 percent of the excess spending base.

**Fact:** Tuition increase limit, FY2028-2032. Sec. 15.

> Notwithstanding any provision of law to the contrary, for fiscal years 2028– 2032 only, the tuition paid to a public or approved independent receiving school shall not increase from the prior year by more than the relative percentage change in statewide education spending between the previous fiscal year and the fiscal year preceding that. The tuition overcharge or undercharge provisions contained in 16 V.S.A. § 836 shall continue to apply in fiscal years 2028–2032.

**Fact:** Effective dates. Sec. 16(b), (e), (f).

> (b) Secs. 8 and 9 (one-year renter credit expansion) shall take effect on July 1, 2026, and apply to claim year 2027.

> (e) Secs. 10 and 11 (circuit breaker expansion) shall take effect on July 1, 2027, and apply to fiscal year 2028 and after, except that amendments to the renter credit shall apply to claim year 2028 and after.

> (f) Sec. 15 (tuition for fiscal years 2028–2032) shall take effect on July 1, 2027, and apply to fiscal years 2028–2032.

### A18. Fiscal note, H.949 (Act 169), as enacted

- Type: agency document
- Issuing body: Vermont Legislative Joint Fiscal Office (JFO), Julia Richter and Patrick Titterton
- Date: June 18, 2026
- URL: https://ljfo.vermont.gov/files/12043/h-v4.949-fiscal-note-as-enacted-id-404857 (accessed 2027-01-01)
- Pinpoint: pages 1-4
- File: a-h949-note.txt

**Fact:** FY2027 yields/rates: about 3.5 percent average bill increase.

> Section 1 sets the property dollar equivalent yield at $9,401, income dollar equivalent yield at $12,960, and the nonhomestead property tax rate at $1.643 for fiscal year 2027. JFO estimates that these yields and rates will correspond with an average increase of approximately 3.5% for homestead property tax bills, income education tax bills, and nonhomestead property tax bills. These yields and rates are set at a level estimated to be sufficient to fully fund the Education Fund.

**Fact:** FY2027 excess spending threshold: $16,470 per weighted pupil (118 percent).

> Under current law, the excess spending threshold is calculated annually by increasing the fiscal year 2025 average per weighted pupil spending by inflation and then multiplying that figure by 118%. For fiscal year 2027, the excess spending threshold is $16,470 per weighted pupil.

**Fact:** How excess spending is taxed.

> The excess spending adjustment impacts education tax rates, so that districts spending above it are taxed doubly on the excess spending amount.

**Fact:** FY2027 special education census grant uniform base amount: $2,350.

> Section 5 sets the census grant’s uniform base amount at $2,350 for fiscal year 2027 and adjusts it for inflation in future fiscal years.

### A19. December 1, 2026 letter: FY2028 yields and rates forecast

- Type: agency document
- Issuing body: Vermont Department of Taxes (copy posted by JFO; URL as recorded by the Part B researcher)
- Date: December 1, 2026
- URL: https://ljfo.vermont.gov/files/1001103/2026-education-tax-rate-letter-2026-education-tax-rate-letter_1797012146 (accessed 2027-01-01)
- Pinpoint: pages 2-3
- File: jfo-dec2026-letter.txt

Apparent conflict with A20: this letter gives an average FY27 homestead rate of $1.46 and nonhomestead $1.52 "that taxpayers see on their bills"; the July 2026 outlook gives $1.538 and $1.643. They are different measures (after versus before the common level of appraisal). Label which one is used. The tax.vermont.gov site was not accessed by Part A.

**Fact:** Forecast for FY2028: 7.8 percent average increase. A forecast, not enacted.

> The values in the FY28 column in the following table meet the parameters of the required calculation. Vermont property owners would see an average increase of 7.8% in their education tax liabilities if these yields and non-homestead rate were adopted.

**Fact:** FY2027 (enacted) and FY2028 (forecast) yields and nonhomestead rate.

> Homestead Property Yield $9,401 $10,613 Income Yield $12,960 $13,275 Statewide Non-homestead Property Rate $1.643 $1.553

**Fact:** Penny discount continues in FY28.

> Also, those districts that received a penny discount because of the FY25 pupil re-weighting will continue to receive a penny discount in FY28. The approximate amount will be the FY25 discount reduced by 60%, then divide that number by 75% to reflect the statewide adjustment.

**Fact:** Average actual rates on bills, FY27 and FY28.

> Average Homestead Property Rate $1.46 $1.57 Average Non-homestead Property Rate $1.52 $1.65 Average Income Rate 2.25% 2.33%

**Fact:** FY2027 and FY2028 total education spending, weighted membership and average per pupil spending.

> Total Education Spending ($Millions) $2,067.5 $2,160.6 4.5% FY27 (for comparison) FY28 Rate of Growth Long Term Weighted Average Daily Membership (LTWADM) 141,362 140,170-0.84% Average Per Pupil Spending $14,626 $15,414 5.4%

**Fact:** Range of FY2027 per weighted pupil spending.

> For the current 2026-2027 school year (FY27), the range of per (weighted) pupil spending among districts that operate at least one school is $11,430.26 to $20,647.43.

### A20. Education Fund Outlook for FY 2027, Emergency Board, July 28, 2026

- Type: agency document
- Issuing body: Vermont Legislative Joint Fiscal Office (JFO)
- Date: July 28, 2026
- URL: https://ljfo.vermont.gov/files/12104/fy27efoutlook_eboard_072826-id-407381_final (accessed 2027-01-01)
- Pinpoint: lines a-j, footnote 1
- File: jfo-outlook-jul2026.txt

**Fact:** Columns are FY2025 actual, FY2026 preliminary, FY2027 projected. Average rates, yields, weighted membership.

> FY 2025 Actual FY 2026 Preliminary FY 2027 Projected a Average Homestead Property Tax Rate1 $1.303 $1.593 $1.538 b Average Tax Rate on Household Income 2.33% 2.27% 2.25% c Uniform Nonhomestead Property Tax Rate1 $1.391 $1.703 $1.643 d Property Yield Per Pupil1 $9,893 $8,596 $9,401 e Income Yield Per Pupil1 $10,110 $12,172 $12,960 f Total Long Term Weighted Average Daily Membership (LTWADM) 142,810 142,564 141,362

**Fact:** Statewide spending growth and statewide adjustment (FY2027: 70.3 percent).

> h Statewide Education Spending Growth 10.7% 5.5% 3.8% i Statewide Education Grand List Growth 14.3% 14.1% 10.4% j Statewide Adjustment 100.0% 72.4% 70.3%

**Fact:** Statewide adjustment began FY2026.

> FY 2026 is the first year with the Statewide Adjustment CLA, so FY 2025 property rates and yields are not directly comparable to prior years.

### A21. 16 V.S.A. ch. 21: when a district runs a school or pays tuition

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/021 (accessed 2027-01-01)
- Pinpoint: §§ 821, 822, 822a(b), (g), 827
- File: t16c021.txt

**Fact:** Elementary: maintain a school unless voters authorize tuition. § 821(a).

> (a) Each school district shall maintain one or more approved schools within the district in which elementary education for its resident students in kindergarten through grade six is provided unless: (1) the electorate authorizes the school board to provide for the elementary education of the students by paying tuition in accordance with law to one or more public elementary schools in one or more school districts; (2) the school district is organized to provide only high school education for its students; or (3) the General Assembly provides otherwise.

**Fact:** Non-operating district voters may authorize independent elementary tuition. § 821(d).

> (d) Notwithstanding subdivision (a)(1) of this section, the electorate of a school district that does not maintain an elementary school may grant general authority to the school board to pay tuition for an elementary student at an approved independent elementary school or an independent school meeting education quality standards pursuant to sections 823 and 828 of this chapter upon notice given by the student’s parent or legal guardian before April 15 for the next academic year.

**Fact:** High school: maintain or pay tuition. § 822(a), (c).

> (a) Each school district shall maintain one or more approved high schools in which high school education is provided for its resident students unless: (1) the electorate authorizes the school board to close an existing high school and to provide for the high school education of its students by paying tuition to a public high school, an approved independent high school, or an independent school meeting education quality standards, to be selected by the parents or guardians of the student, within or outside the State; or (2) the school district is organized to provide only elementary education for its students.

> (c)(1) A school district may both maintain a high school and furnish high school education by paying tuition: (A) to a public school as in the judgment of the school board may best serve the interests of the students; or (B) to an approved independent school or an independent school meeting education quality standards if the school board judges that a student has unique educational needs that cannot be served within the district or at a nearby public school. (2) The judgment of the board shall be final in regard to the institution the students may attend at public cost.

**Fact:** Public high school choice: no tuition by default. § 822a(g)(1).

> (g) Tuition and other costs. (1) Unless the sending and receiving schools agree to a different arrangement, no tuition or other cost shall be charged by the receiving district or paid by the sending district for a student transferring to a different high school under this section; provided, however, a sending high school district shall pay special education and career technical education costs for resident students pursuant to the provisions of this title.

**Fact:** Designated high schools: up to three. § 827(a)-(b).

> (a) A school district not maintaining an approved public high school may vote on such terms or conditions as it deems appropriate, to designate three or fewer approved independent or public high schools as the public high school or schools of the district. (b) Except as otherwise provided in this section, if the board of trustees or the school board of a designated school votes to accept this designation, the school shall be regarded as a public school for tuition purposes under subsection 824(b) of this title, and the sending school district shall pay tuition only to that school, and to any other school designated under this section, until such time as the sending school district or the designated school votes to rescind the designation.

**Fact:** Other school at parent request; tuition cap. § 827(d).

> (d) The school board may pay tuition to another approved high school as requested by the parent or legal guardian if in its judgment that will best serve the interests of the student. Its decision shall be final in regard to the institution the student may attend. If the board approves the parent’s request, the board shall pay tuition for the student in an amount not to exceed the least of: (1) The statewide average announced tuition of Vermont union high schools. (2) The per-pupil tuition the district pays to the designated school in the year in which the student is enrolled in the nondesignated school. If the district has designated more than one school pursuant to this section, then it shall be the lowest per-pupil tuition paid to a designated school. (3) The tuition charged by the approved nondesignated school in the year in which the student is enrolled.

### A22. 16 V.S.A. ch. 21: tuition rates

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/021 (accessed 2027-01-01)
- Pinpoint: §§ 823, 824, 825, 826, 835, 836
- File: t16c021.txt

**Fact:** Elementary tuition, CURRENT version. § 823(a)-(b).

> (a) Tuition for elementary students shall be paid by the district in which the student is a resident. The district shall pay the full tuition charged its students attending a public elementary school. If a payment made to a public elementary school is three percent more or less than the calculated net cost per elementary pupil in the receiving school district for the year of attendance, the district shall be reimbursed, credited, or refunded pursuant to section 836 of this title. Notwithstanding the provisions of this subsection or of subsection 825(b) of this title, the boards of both the receiving and sending districts may enter into tuition agreements with terms differing from the provisions of those subsections, provided that the receiving district must offer identical terms to all sending districts, and further provided that the statutory provisions apply to any sending district that declines the offered terms.

> (b) Unless the electorate of a school district authorizes payment of a higher amount at an annual or special meeting warned for the purpose, the tuition paid to an approved independent elementary school or an independent school meeting education quality standards shall not exceed the least of: (1) the average announced tuition of Vermont union elementary schools for the year of attendance; (2) the tuition charged by the approved independent school for the year of attendance; or (3) the average per-pupil tuition the district pays for its other resident elementary students in the year in which the student is enrolled in the approved independent school.

**Fact:** High school tuition. § 824(b)-(c) (repealed July 1, 2029 only if contingency met).

> (b) Except as otherwise provided for technical students, the district shall pay the full tuition charged its students attending a public high school in Vermont or an adjoining state or a public or approved independent school in Vermont functioning as an approved area career technical center, or an independent school meeting education quality standards; provided:

> (c) The district shall pay an amount not to exceed the average announced tuition of Vermont union high schools for the year of attendance for its students enrolled in an approved independent school not functioning as a Vermont area career technical center, or any higher amount approved by the electorate at an annual or special meeting warned for that purpose.

**Fact:** Net cost per pupil limit on tuition. § 825(b).

> (b) In no case shall the tuition charged be such that the ratio of the total tuition received to the total cost of operation of the receiving school, or school district, exceeds the ratio of the number of tuition-paying students to the total number of students enrolled in the receiving school, or school district.

**Fact:** Notice of tuition increases by January 15. § 826(a).

> (a) A school board, or the board of trustees of an independent school meeting education quality standards, that proposes to increase tuition charges shall notify the school board of the school district from which its nonresident students come, and the Secretary, of the proposed increase on or before January 15 in any year; such increases shall not become effective without the notice and not until the following school year.

**Fact:** Six towns may tuition to New Hampshire. § 835.

> The Lemington, Bloomfield, Brunswick, Granby, Guildhall, and Maidstone school districts may provide for the elementary education of the students residing in their districts by paying tuition to public elementary schools in the State of New Hampshire. Notwithstanding the provisions of section 823 of this title, school districts affected by this section shall pay the full tuition charged by a public elementary school in New Hampshire.

**Fact:** Overcharge and undercharge. § 836(b)-(c).

> (b) If the sending district has paid tuition charges in excess of three percent of the calculated net cost per elementary or secondary pupil and is not sending enough students to the receiving district to use the overcharge funds as credit against tuition, the receiving district shall refund the overcharge money by July 31; provided, however, that the refund shall be in the amount that exceeded a three-percent overcharge.

> (c) If the receiving district has undercharged tuition in an amount three percent or more than the calculated net cost per elementary or secondary pupil, the sending district shall pay the receiving district an amount equal to the amount of the undercharge that is between three percent and ten percent of the net cost per pupil.

### A23. 16 V.S.A. § 828: which schools may receive tuition (after Act 73 and Act 170)

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/021 (accessed 2027-01-01)
- Pinpoint: § 828(a)-(e)
- File: t16c021.txt

(a)(2) through (a)(7) are alternatives; the five conditions (A)-(E) in (a)(2) are cumulative ("and").

**Fact:** Full current text, subsections (a)-(d), including every condition on approved independent schools and out-of-state schools.

> (a) A school district shall not pay the tuition of a student except to: (1) a public school located in Vermont; (2) an approved independent school that: (A) is located in Vermont; (B) is approved under section 166 of this title on or before July 1, 2025; (C) is located within either: (i) a supervisory district that does not operate a public school for some or all grades as of July 1, 2024; or (ii) a supervisory union with one or more member school districts that does not operate a public school for some or all grades as of July 1, 2024; (D) had at least 25 percent of its student enrollment composed of students attending on a district-funded tuition basis pursuant to chapter 21 of this title during the 2023–2024 school year; and (E) complies with the minimum class size requirements contained in subdivision 165(a)(9)(A) of this title and State Board rule; provided, however, that if a school is unable to comply with the class size minimum standards due to geographic isolation or a school has developed an implementation plan to meet the class size minimum requirements, the school may ask the State Board to grant it a waiver from this subdivision (E), which decision shall be final; (3) an independent school meeting education quality standards; (4) a tutorial program approved by the State Board; (5) an approved education program; (6) a public school located in another state; or

> (7) a therapeutic approved independent school located in Vermont or another state or country that is approved under the laws of that state or country. (b) Payment of tuition on behalf of a person shall not be denied on account of age. (c) Unless otherwise provided, a person who is aggrieved by a decision of a school board relating to eligibility for tuition payments, the amount of tuition payable, or the school the person may attend, may appeal to the State Board and its decision shall be final. (d) As used in this section, “therapeutic approved independent school” means an approved independent school that limits enrollment for publicly funded students residing in Vermont to students who are on an individualized education program or plan under Section 504 of the Rehabilitation Act of 1973, 29 U.S.C. § 794, or who are enrolled pursuant to a written agreement between a local education agency and the school or pursuant to a court order.

**Fact:** § 828(e), NOT in effect: effective July 1, 2029 only if contingencies met.

> [Subsection (e) effective July 1, 2029 if contingencies met; repealed on July 1, 2029 if contingencies met.] (e) A school eligible to receive tuition pursuant to this section shall be prohibited from requiring tuition from a student attending the school, according to the provisions of this chapter, above the amount of tuition paid by a sending school district pursuant to section 823 of this chapter.

### A24. Act 73 of 2025, Sec. 22: protection for students already enrolled

- Type: public act
- Issuing body: Vermont General Assembly
- Date: July 1, 2025
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT073/ACT073%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Sec. 22; Sec. 70(b)
- File: act073-2025.txt

**Fact:** Students enrolled for 2024-2025 or accepted for 2025-2026 keep tuition until graduation from that school.

> Sec. 22. TUITION TRANSITION A school district that pays tuition pursuant to the provisions of 16 V.S.A. chapter 21 in effect on June 30, 2025 shall continue to pay tuition on behalf of a resident student enrolled for the 2024–2025 school year in or who has been accepted for enrollment for the 2025–2026 school year by an approved independent school subject to the provisions of 16 V.S.A. § 828 in effect on June 30, 2025, until such time as the student graduates from that school.

**Fact:** § 828 changes and the transition took effect July 1, 2025.

> (b) The following sections shall take effect on July 1, 2025: (1) Sec. 5 (scale; intent); (2) Sec. 8 (SBE rules; report); (3) Sec. 9 (AOE report; school calendar; graduation requirements); (4) Sec. 10 (SBE rule review; appropriation); (5) Sec. 14 (16 V.S.A. § 3443); (6) Sec. 15 (School Construction Advisory Board sunset); (7) Sec. 21 (16 V.S.A. § 828); (8) Sec. 22 (tuition transition);

### A25. 16 V.S.A. § 829: prekindergarten

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/021 (accessed 2027-01-01)
- Pinpoint: § 829(b)(1)-(3), (d)(1), (d)(3), (f)
- File: t16c021.txt

**Fact:** Ten hours a week, 35 weeks. § 829(b)(1).

> (b) Access to publicly funded prekindergarten education. (1) No fewer than ten hours per week of publicly funded prekindergarten education shall be available for 35 weeks annually to each prekindergarten child whom a parent or guardian wishes to enroll in an available, prequalified program operated by a public school or a private provider.

**Fact:** District pays statewide tuition rate. § 829(d)(1).

> (1) On behalf of a resident prekindergarten child, a district shall pay tuition for prekindergarten education for ten hours per week for 35 weeks annually to a prequalified private provider or to a public school outside the district that is prequalified pursuant to subsection (c) of this section; provided, however, that the district shall pay tuition for weeks that are within the district’s academic year. Tuition paid under this section shall be at a statewide rate, which may be adjusted regionally, that is established annually through a process jointly developed and implemented by the Agencies of Education and of Human Services.

**Fact:** Counted in ADM. § 829(d)(3).

> (3) Pursuant to subdivision 4001(1)(C) of this title, the district of residence may include within its average daily membership any prekindergarten child for whom it has provided prekindergarten education or on whose behalf it has paid tuition pursuant to this section.

### A26. 16 V.S.A. ch. 101: special education census grant and extraordinary reimbursement

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/101 (accessed 2027-01-01)
- Pinpoint: §§ 2961, 2962
- File: t16c101.txt

Chapter heading: § 2961 is repealed July 1, 2029 only if the contingency is met.

**Fact:** Uniform base amount $2,350 (FY2027), inflated from FY2028. § 2961(a)(4).

> (4) “Uniform base amount” means $2,350.00, as adjusted for inflation. The uniform base amount shall be adjusted for inflation each fiscal year beginning in fiscal year 2028 by adjusting the uniform base amount for the preceding fiscal year by the most recent three-year average annual percentage change in the National Income and Product Accounts (NIPA) implicit price deflator for state and local government consumption expenditures and gross investment published by the U.S. Department of Commerce, Bureau of Economic Analysis, and rounding upward to the nearest whole dollar amount.

**Fact:** Grant goes to supervisory unions: base times long-term membership. § 2961(c)-(d).

> (c) Each supervisory union shall receive a census grant each fiscal year to support the provision of special education services to students on an individualized education program.

> (d) The amount of the census grant for a supervisory union shall be the uniform base amount multiplied by the supervisory union’s long-term membership.

**Fact:** Extraordinary threshold: $60,000 adjusted for inflation. § 2962(a)(2).

> (2) As used in this subchapter, “extraordinary expenditures” means a supervisory union’s allowable special education expenditures that for any one child in a fiscal year exceed $60,000.00, increased annually by the annual change in the National Income and Product Accounts (NIPA) Implicit Price Deflator for State and Local Government Consumption Expenditures and Gross Investment as reported by the U.S. Department of Commerce, Bureau of Economic Analysis.

**Fact:** Reimbursement formula. § 2962(c).

> (c) A supervisory union that has extraordinary expenditures in a fiscal year for any one child shall be eligible for extraordinary reimbursement equal to: (1) an amount equal to its special education expenditures in that fiscal year for that child that exceed the extraordinary expenditures threshold amount under subdivision (a)(2) of this section (excess expenditures) multiplied by 95 percent; plus (2) an amount equal to the lesser of: (A) the amount of its excess expenditures; or (B)(i) the extraordinary expenditures threshold amount under subdivision (a)(2) of this section; minus (ii) the base amount of the census grant received by the supervisory union under subsection 2961(d) of this title for that fiscal year; multiplied by (iii) 60 percent.

### A27. 16 V.S.A. ch. 37: career technical education funding

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/037 (accessed 2027-01-01)
- Pinpoint: §§ 1552(a), (d); 1561(b)-(c); 1563(b); 1565(a)
- File: t16c037.txt

**Fact:** Center tuition reflects actual cost. § 1552(a), (d).

> Each career technical center shall establish a tuition charge for secondary career technical education. The amount shall reflect the actual cost, as defined by rule of the State Board, of attendance in the career technical courses offered by the center. The tuition charge shall be reduced proportionally for students enrolled in a part-time program.

> (d) The tuition charged to a school district within Vermont shall be based on the average of the district’s three prior years’ full-time equivalent student enrollment in the career technical center.

**Fact:** 87 percent of base education amount per FTE goes to the center; 35 percent supplemental grant. § 1561(b)-(c).

> (b) On behalf of a sending school district within Vermont, a career technical center shall receive from the Education Fund for each full-time equivalent student from the district 87 percent of the base education amount, and an equivalent amount shall be subtracted from the amount due to the sending district under section 4011 of this title. The amount sent to the career technical center and subtracted from the sending district shall be considered a revenue and an expenditure of the district and shall be reported as such in appropriate accounts and in the district’s annual budget.

> (c) Annually, the General Assembly shall appropriate funds to pay for a supplemental assistance grant per full-time equivalent student. The amount of the grant shall be equal to 35 percent of the base education amount for that year.

**Fact:** Transportation assistance. § 1563(b).

> (b) Transportation assistance shall be paid from the Education Fund to school districts that provide transportation to and from career technical education programs, regardless of whether the program is offered in a career technical center in the district’s designated service region or regions or is offered within the career technical center region at a location other than at a career technical center. Assistance shall be $1.50 per mile for actual number of miles traveled, in 1998 dollars adjusted annually by the annual price index for state and local government purchases of goods and services.

**Fact:** Salary assistance. § 1565(a).

> The State Board shall reimburse a school district operating a career technical center for a portion of its cost in paying the salary of the following persons:

### A28. 16 V.S.A. ch. 123: school construction aid

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/123 (accessed 2027-01-01)
- Pinpoint: §§ 3440(b), 3445(a)(6)(A)-(B), 3445(b)
- File: t16c123.txt

The current chapter file lists §§ 3448 and 3448a (old aid provisions) as repealed by 2025, No. 73, § 20, effective July 1, 2026. Part A saw no suspension or moratorium in the saved chapter. Whether any money has been appropriated for the new program was not found.

**Fact:** New State Aid for School Construction Program tied to reorganization. § 3440(b).

> (b) It is further the intent of this chapter to prioritize school construction projects that align with the creation of new school governance structures under legislation enacted by the General Assembly in 2026 that requires each school board to participate in a merger committee to study the advisability of forming a unified union school district. It is the intent of this chapter to leverage additional State bonding capacity to support the construction of these projects while the State identifies the total school construction need to be supported by State aid offered under this chapter.

**Fact:** Base award 30 percent, bonuses up to 45 more; subject to annual appropriation. § 3445(a)(6)(A)-(B).

> (A) The base amount of an award shall fund 30 percent of the total approved cost of a project. Projects for which the applicant is a consolidated school district are eligible for additional bonus incentives as specified in rule to fund up to an additional 45 percent of the total approved cost.

> (B) Construction aid shall be awarded as a debt service subsidy, as support through State bonding, or as a combination of both. Amounts shall be awarded annually and are subject to an annual appropriation for the purposes of the program.

**Fact:** Emergency aid. § 3445(b).

> (b) Emergency aid. Notwithstanding any other provision of this section, the Secretary may grant aid for a project the Secretary deems to be an emergency in the amount of 30 percent of eligible project costs, up to a maximum eligible total project cost of $300,000.00.

### A29. Act 73 of 2025, Sec. 70: original contingency

- Type: public act
- Issuing body: Vermont General Assembly
- Date: July 1, 2025
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT073/ACT073%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Sec. 70(f)
- File: act073-2025.txt

Superseded wording. Use A30 for the condition now in law.

**Fact:** Original condition (since amended by Act 170, A30): July 1, 2028.

> (f) The following sections shall take effect on July 1, 2028, provided that the new school districts contemplated by this act have assumed responsibility for the education of all resident students and that the expert tasked with

### A30. Act 170 of 2026: amended contingency, transition and caps

- Type: public act
- Issuing body: Vermont General Assembly
- Date: June 18, 2026
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT170/ACT170%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Sec. 18 (amending Act 73 Sec. 70(f), (g)); Secs. 80-82; Sec. 86(6)
- File: act170-2026.txt

The opening sentence of the amended § 70(f)(1) has struck and inserted text run together ("July 1, 2028 2029"), so it is not quoted; Sec. 86(6) gives the 2029 date cleanly.

**Fact:** Conditions, part (A): two reports. Act 73 § 70(f)(1)(A) as amended.

> (A) the General Assembly has received the following reports: (i) the foundation formula report submitted pursuant to Sec. 45a of this act; and

> (ii) the facilitator report on the results of the merger committee process submitted pursuant to Sec. 15 of legislation enacted by the General Assembly in 2026 that requires each school board to participate in a merger committee to study the advisability of forming a unified union school district;

**Fact:** Conditions, part (B): what the legislature still has to enact.

> (B) legislation has been enacted that expresses clear legislative intent to satisfy this condition by addressing: (i) each of the following components of the report submitted

> pursuant to Sec. 45a of this act: CTE, special education funding, sparsity measures, empirically supported secondary student weighting, and geographic cost differences; (ii) the implementation of a pre-K funding mechanism; and (iii) measures for satisfying legacy collective bargaining agreements and capital indebtedness held by school districts.

**Fact:** Act 170 provisions take effect July 1, 2029 only if the conditions are met. Sec. 86(6).

> take effect on July 1, 2029, provided that the conditions under 2025 Acts and Resolves No. 73, Sec. 70(f)(1), as amended by this act, have been met.

**Fact:** Payment transition FY2030-2033. Sec. 80(a).

> (a) Notwithstanding 16 V.S.A. § 4001(17), in each of fiscal years 2030– 2033, the educational opportunity payment for a school district shall equal the educational opportunity payment for the school district as calculated pursuant to 16 V.S.A. § 4010(f) plus a yearly adjustment equal to: (1) in fiscal year 2030, the transition gap multiplied by 0.80; (2) in fiscal year 2031, the transition gap multiplied by 0.60; (3) in fiscal year 2032, the transition gap multiplied by 0.40; and (4) in fiscal year 2033, the transition gap multiplied by 0.20.

**Fact:** Supplemental district spending cap transition FY2030-2038 (10 percent first). Sec. 81.

> Notwithstanding 32 V.S.A. § 5401(22), in each of fiscal years 2030–2038, the voters of a school district other than an interstate school district shall not approve spending in excess of the following percentage of the product of the base amount, as defined in 16 V.S.A. § 4001(16), and the school district’s long-term membership, as defined in 16 V.S.A. § 4001(7): (1) in fiscal years 2030–2034, 10 percent;

### A31. 16 V.S.A. ch. 133: foundation formula, NOT IN EFFECT ("Effective July 1, 2029 if contingency met")

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/133 (accessed 2027-01-01)
- Pinpoint: § 4001(16)-(17); § 4010(d), (f) (contingent version); § 4019
- File: t16c133.txt

Codified contingency wording is only "if contingency met"; the conditions are enacted in session law (Act 73 § 70(f) as amended by Act 170 § 18, A30).

**Fact:** Base amount $15,033 (FY2025 dollars), inflated. § 4001(16).

> (16) “Base amount” means a per pupil cost-factor amount of $15,033.00, which shall be adjusted for inflation annually on or before November 15 by the Secretary of Education. As used in this subdivision, “adjusted for inflation” means adjusting the base dollar amount by the National Income and Product Accounts (NIPA) implicit price deflator for state and local government consumption expenditures and gross investment published by the U.S. Department of Commerce, Bureau of Economic Analysis, from fiscal year 2025 through the fiscal year for which the amount is being determined, and rounding upward to the nearest whole dollar amount.

**Fact:** Educational opportunity payment. § 4001(17).

> (17) “Educational opportunity payment” means the base amount multiplied by the school district’s weighted long-term membership as determined under section 4010 of this title.

**Fact:** Foundation weights. § 4010(d)(1)-(6), contingent version.

> (1) Prekindergarten weight. Each pupil included in long-term membership who is enrolled in prekindergarten shall receive an additional weighting amount of negative 0.54. (2) Economic disadvantage weight. Each pupil included in long-term membership whose family is at or below 185 percent of FPL shall receive an additional weighting amount of 1.02. (3) EL proficiency weights. Each EL pupil included in long-term membership shall receive an additional weighting amount, based on the EL pupil’s English language proficiency level, of: (A) 2.11, if assessed as Level 1; (B) 1.41, if assessed as Level 2 or 3; (C) 1.20, if assessed as Level 4; or (D) 0.12, if assessed as Level 5 or 6. (4) EL Newcomer/SLIFE weight. Each EL pupil included in long-term membership who is a Newcomer or SLIFE shall receive an additional weighting amount of 0.42. (5) Special education weights. Each child with a disability included in long-term membership shall receive an additional weighting amount, based on the categorization of the child’s disability, of: (A) 0.79, if the disability is identified as Category A; (B) 1.89, if the disability is identified as Category B; or (C) 2.49, if the disability is identified as Category C.

**Fact:** Small and sparse school grants (contingent; not current law). § 4019(b)-(c).

> (b) Small schools support grant. Annually, the Secretary shall pay a small schools support grant to each school district for each small school operated by the school district in an amount determined by multiplying the two-year average enrollment in the small school by $3,157.00. (c) Sparse schools support grant. Annually, the Secretary shall pay a sparse schools support grant to each school district for each sparse school operated by the school district in an amount determined by multiplying the two-year average enrollment in the sparse school by $1,954.00.

### A32. 32 V.S.A. § 5401(22) and § 5402(f): supplemental district spending, NOT IN EFFECT

- Type: statute
- Issuing body: Vermont General Assembly, Vermont Statutes Online
- Date: Current codification including the 2026 session
- URL: https://legislature.vermont.gov/statutes/fullchapter/32/135 (accessed 2027-01-01)
- Pinpoint: §§ 5401(22), 5402(f)(1) ("Effective July 1, 2029 if contingency met")
- File: t32c135.txt

**Fact:** Definition and 5 percent cap. § 5401(22).

> (22) “Supplemental district spending” means the spending that the voters of a school district approve in excess of the school district’s educational opportunity payment, as defined in 16 V.S.A. § 4001(17), for the fiscal year, plus the annual debt service costs on any legacy school construction debt not covered by legacy debt aid pursuant to 16 V.S.A. § 4033, provided that the voters of a school district other than an interstate school district shall not approve spending in excess of five percent of the product of the base amount, as defined in 16 V.S.A. § 4001(16), and the school district’s long-term membership, as defined in 16 V.S.A. § 4001(7). The cap on supplemental district spending shall not apply to school construction expenditures.

**Fact:** Supplemental district spending tax. § 5402(f)(1).

> (f)(1) A supplemental district spending tax is imposed on all homestead and nonhomestead property in each member municipality of a school district that approves spending pursuant to a budget presented to the voters of a school district under 16 V.S.A. § 563. The Commissioner of Taxes shall determine the supplemental district spending tax rate for each school district by dividing the school district’s per pupil supplemental district spending as certified by the Secretary of Education by the supplemental district spending yield.

### A33. Act 73 of 2025: homestead exemption replacing the credit, NOT IN EFFECT

- Type: public act
- Issuing body: Vermont General Assembly
- Date: July 1, 2025
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT073/ACT073%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: amendment to 32 V.S.A. § 6066(a)(1), pp. 114-115
- File: act073-2025.txt

The codified contingent version of chapter 154 was not in the saved chapter file.

**Fact:** Exemption for household income up to $115,000 against the first $425,000 of housesite value; amounts inflated. Contingent; Act 169 Sec. 13 later amends related subsections.

> (1) An eligible claimant who owned the homestead on April 1 of the claim year and whose household income does not exceed $115,000.00 shall be entitled to a homestead property tax exemption in the claim year in an amount determined as follows: If household income (rounded then the claimant is entitled to a to the nearest dollar) is: homestead property tax exemption against the first $425,000.00 in housesite value

> $0.00 — 25,000.00 95.00 $25,001.00 — 40,000.00 90.00 $40,001.00 — 50,000.00 80.00 $50,001.00 — 60,000.00 70.00 $60,001.00 — 70,000.00 60.00 $70,001.00 — 80,000.00 50.00 $80,001.00 — 90,000.00 40.00

> $90,001.00 — 100,000.00 30.00 $100,001.00 — 110,000.00 20.00 $110,001.00 — 115,000.00 10.00

### A34. Funding Distribution Mechanisms in the Education Transformation Acts

- Type: agency document
- Issuing body: Vermont Legislative Joint Fiscal Office (JFO)
- Date: December 18, 2026
- URL: https://ljfo.vermont.gov/files/1001177/funding-distribution-in-the-education-transformation-acts-per-act-170-report_1797861111 (accessed 2027-01-01)
- Pinpoint: pages 1-2, 4-9, 13
- File: a-act170-dist.txt

Footnote 7 of the report says the transition cap reaches 5 percent in fiscal year 2038 but does not give the start year; Act 170 Sec. 81 (A30) gives 10 percent in FY2030-2034 through 6 percent in FY2038.

**Fact:** Account of the new structure. Part I.

> Under the new financing system, Vermont’s school districts would receive funding allocations through a foundation formula, providing districts with a fixed or “base” amount of funding per student that is adjusted annually for inflation. Students and schools with additional needs would receive funding adjustments or “weights”. Beyond the foundation formula, additional funds would be distributed to school districts through categorical aid and grants for specific activities and school needs. Finally, school districts would be permitted to spend above the base amount if local voters approve additional spending. This “supplemental district spending” would be subject to an additional tax rate.

**Fact:** Contingent, with outstanding policy decisions.

> Importantly, the implementation of this financing structure will only occur if a set of contingencies are met. There are also several outstanding policy decisions that need to be made prior to implementation.

**Fact:** Educational Opportunity Payment and base.

> The EOP would be calculated by multiplying the foundation formula’s inflation-adjusted base amount by the school district’s weighted student count. Act 73 set the base amount in statute as $15,033 per pupil in fiscal year 2025 dollars and would be adjusted annually by inflation.

**Fact:** Foundation weights are not comparable to current weights.

> It is important to note that these are funding weights to be used in the foundation formula and cannot be compared to the tax capacity weights that are used in the current law funding formula. Under the foundation formula, these different weights impact the amount of funding a school district receives through its Education Opportunity Payment and would replace all of the tax capacity weights that currently exist.

**Fact:** Supplemental district spending and the 5 percent cap.

> Under the financing structure created by Act 73 and Act 170, school districts would be permitted to spend above their educational opportunity payment if such spending is approved by local voters. This is referred to as “supplemental district spending”. Upon approval, a school district would be permitted supplemental district spending of up to 5% of its long-term membership (unweighted) multiplied by the base amount of the same fiscal year.

**Fact:** Small and sparse school grants.

> A school district would be eligible for a small schools support grant for each school it operates that meets the definition of ‘small school’, which means that the school has an average number of students per grades K-12 operated at the school of less than 12 and is deemed “small by necessity.”

**Fact:** Special education census grant replaced by weights if implemented; extraordinary reimbursement unchanged.

> Once implemented, the new education financing structure would repeal the Special Education Census Block Grant and replace it with Special Education pupil weights.

> Act 73 and Act 170 did not make any changes to the extraordinary reimbursement grant.

**Fact:** FY2027 categorical appropriations: transportation, technical education, universal meals.

> In fiscal year 2027, $26.9 million was appropriated from the Education Fund for transportation aid.

> In fiscal year 2027, $19.6 million was appropriated from the Education Fund for technical education aid.

> In fiscal year 2027, $18.3 million was appropriated from the Education Fund for the universal school meals supplement.

**Fact:** Current law: the state funds the whole voted budget.

> Currently, school districts build budgets that must be approved by local voters. Once these budgets are approved, the State is required to fund the entirety of the school budget (less federal funds).

---

# Vermont source packet, part B: revenue and reform history

Compiled 2027-01-01. Vermont fiscal year (FY) 2027 runs July 2026 to June 2027. Act texts extracted from PDF run struck and inserted words together; each such quote is marked "mixed text". Current law should be quoted from the codified chapters.

## 1. Education Fund, FY 2027

Use B1 (December 1, 2026) as the newest outlook consistent with Act 169 yields and rate. B2 (July 28, 2026) is the first one after enactment. They differ (see Conflicts). No later outlook was seen on the Joint Fiscal Office (JFO) education page on 2027-01-01. All amounts are in millions of dollars and are preliminary or projected, not actual.

### B1 Education Fund Outlook for FY 2028, consensus forecast for the December 1 Letter

- Title: Education Fund Outlook for FY 2028, consensus forecast for the December 1 Letter
- Type: agency document
- Issuing body: Vermont Legislative Joint Fiscal Office (JFO)
- Date: December 1, 2026
- URL: https://ljfo.vermont.gov/files/1001108/fy28-dec-1-outlook-v3_1797270492 (accessed 2027-01-01)
- Pinpoint: one-page table, columns FY2026 Actual, FY2027 Preliminary, FY2028 Projected
- File: jfo-outlook-dec2026.txt

**Fact:** Column order, rates, yields, weighted membership (FY2027 is the middle column; FY2028 is a projection).

> Education Fund Outlook for FY 2028
> Consensus forecast for the December 1 Letter
> December 1, 2026

> FY2026
> Actual
> FY2027
> Preliminary
> FY2028

> a Average Homestead Property Tax Rate1 $1.593 $1.538 $1.453
> b Average Tax Rate on Household Income 2.27% 2.25% 2.33%
> c Uniform Non-Homestead Property Tax Rate1 $1.703 $1.643 $1.553
> d Property Yield Per Pupil1 $8,596 $9,401 $10,613
> e Income Yield Per Pupil1 $12,172 $12,960 $13,275
> f Total Long Term Weighted Average Daily Membership (LTWADM) 142,564 141,362 140,170
> g Average Percentage Bill Change Compared to Prior Year (HS/Inc/NHS) Uniform 1.1% increase Uniform 3.5% increase Uniform 7.8% increase
> h Statewide Education Spending Growth 5.5% 3.8% 4.5%
> i Statewide Education Grand List Growth 14.1% 10.4% 6.1%

**Fact:** Sources. FY2027 preliminary: homestead tax 792.6, property tax credit (134.4), nonhomestead tax 943.7, sales and use 650.6, purchase and use 41.4, meals and rooms 89.0, lottery 31.3, Medicaid 9.5, one-time General Fund transfer 100.9, other 4.9, total 2,529.5.

> Sources
> 1a Homestead Education Property Tax2,3 762.9 792.6 862.7
> 1b Property Tax Credit (140.5) (134.4) (125.0)
> 2 NonHomestead Education Property Tax2,3 910.5 943.7 998.2
> 3 Sales & Use Tax 631.0 650.6 671.7
> 4 Purchase & Use Tax4 49.8 41.4 33.2
> 5 Meals & Rooms Tax5 75.5 89.0 102.0
> 6 Lottery Transfer 31.0 31.3 31.8
> 7 Medicaid Transfer 12.5 9.5 8.7
> 8 One-time GF transfer 77.8 100.9 -
> 9 Other Sources (Wind & Solar, Fund Interest, LUCT) 5.8 4.9 5.3

> 10 Total Sources 2,416.3 2,529.5 2,588.6

**Fact:** Uses. FY2027 preliminary: education payment 2,067.6, special education 276.7, total 2,528.1.

> Appropriations
> 11 Education Payment 1,991.1 2,067.6 2,161.6
> 12 Special Education Aid 270.7 276.7 281.2
> 13 State-Placed Students 17.2 18.3 21.2
> 14 Transportation Aid 26.1 26.9 26.7
> 15 Technical Education Aid 18.7 19.6 20.6
> 16 Small School Support/Merger Support 1.8 1.8 1.8
> 17 Essential Early Education Aid 9.0 9.6 9.2
> 18 Flexible Pathways 10.6 10.9 10.9
> 19 Universal School Meals 17.5 18.3 19.2
> 20 English Learners Services 2.3 2.5 2.5
> 21 VSTRS Pension Normal Cost 38.8 42.2 41.9
> 22 VSTRS OPEB Normal Cost 22.0 28.2 25.3
> 23 Other Uses (Accounting & Auditing, CMF transfer, Financial Systems, etc.) 5.7 5.6 5.4
> 24 Total Uses 2,431.6 2,528.1 2,627.4

**Fact:** Balance and reserve.

> Allocation of Revenue
> 25 Revenue Surplus/(Deficit) (15.2) 1.3 (38.8)
> 26 Prior-Year Reversions 13.2 10.9 -
> 27 Transfer (to)/from Stabilization Reserve (2.5) (4.2) (2.6)
> 28 Transfer (to)/from Unreserved/Unallocated 4.5 (8.0) 41.3

> 27 Transfer (to)/from Stabilization Reserve (2.5) (4.2) (2.6)
> 28 Transfer (to)/from Unreserved/Unallocated 4.5 (8.0) 41.3
> Stabilization Reserve
> 29 Prior-Year Stabilization Reserve 52.1 54.5 58.7
> 30 Current-Year Stabilization Reserve 54.5 58.7 61.3

> Available Funds
> 33 Prior-Year Unreserved/Unallocated 38.50 34.02 42.07
> 34 Current-Year Unreserved/Unallocated 34.02 42.07 0.72

**Fact:** Revenue shares moved between funds in FY2027 and FY2028.

> 4) FY 2027 is the first year of the reallocation of the Purchase & Use Tax. The Education fund will receive 27% of revenue in FY 2027 and 21% in FY 2028 (down from 33.3%
> in FY 2026).
> 5) FY 2027 is the first year of the reallocation of the Meals & Rooms Tax. The Education fund will receive 29% of revenue in FY 2027 and 32.5% in FY 2028 (up from 25% in
> FY 2026).

### B2 Education Fund Outlook for FY 2027, Emergency Board Meeting

- Title: Education Fund Outlook for FY 2027, Emergency Board Meeting
- Type: agency document
- Issuing body: JFO
- Date: July 28, 2026
- URL: https://ljfo.vermont.gov/files/12104/fy27efoutlook_eboard_072826-id-407381_final (accessed 2027-01-01)
- Pinpoint: one-page table, columns FY 2025 Actual, FY 2026 Preliminary, FY 2027 Projected
- File: jfo-outlook-jul2026.txt

**Fact:** FY2027 projected (third column): rates, yields, membership, statewide adjustment.

> Education Fund Outlook for FY 2027 Emergency Board Meeting July 28, 2026
> July 28, 2026
> (millions of dollars)

> a Average Homestead Property Tax Rate1 $1.303 $1.593 $1.538
> b Average Tax Rate on Household Income 2.33% 2.27% 2.25%
> c Uniform Nonhomestead Property Tax Rate1 $1.391 $1.703 $1.643
> d Property Yield Per Pupil1 $9,893 $8,596 $9,401
> e Income Yield Per Pupil1 $10,110 $12,172 $12,960
> f Total Long Term Weighted Average Daily Membership (LTWADM) 142,810 142,564 141,362
> g Average Percentage Bill Change Compared to Prior Year (HS/Inc/NHS) Uniform: 13.8% Uniform: 1.1% Uniform: 3.5%
> h Statewide Education Spending Growth 10.7% 5.5% 3.8%
> i Statewide Education Grand List Growth 14.3% 14.1% 10.4%
> j Statewide Adjustment 100.0% 72.4% 70.3%

**Fact:** FY2027 projected sources (third column).

> Sources
> 1a Homestead Education Property Tax2,3 759.7 762.9 787.7
> 1b Property Tax Credit (167.3) (140.5) (134.2)
> 2 Nonhomestead Education Property Tax2 891.6 910.5 939.0
> 3 Sales & Use Tax 609.7 631.0 650.6
> 4 Purchase & Use Tax 48.3 49.8 41.4
> 5 Meals & Rooms Tax 71.6 75.5 89.0
> 6 Lottery Transfer 30.6 31.0 31.3
> 7 Medicaid Transfer 11.0 12.5 9.5
> 8 One-time GF transfer 25.0 77.8 100.9
> 9 Other Sources (Wind & Solar, Fund Interest) 6.2 5.8 4.9

> 10 Total Sources 2,286.5 2,416.3 2,520.0

**Fact:** FY2027 projected uses and balance (third column).

> Appropriations
> 11 Education Payment 1,882.3 1,991.1 2,067.6
> 12 Special Education Aid 264.6 270.7 276.7
> 13 State-Placed Students 19.0 17.2 18.3
> 14 Transportation Aid 25.3 26.1 26.9
> 15 Technical Education Aid 17.9 18.7 19.6
> 16 Small School Support/Merger Support 1.8 1.8 1.8
> 17 Essential Early Education Aid 8.7 9.0 9.6
> 18 Flexible Pathways 10.7 10.6 10.9
> 19 Universal School Meals 17.5 17.5 18.3
> 20 English Learners Services 2.3 2.3 2.5
> 21 VSTRS Pension Normal Cost 36.0 38.8 42.2
> 23 VSTRS OPEB Normal Cost 19.1 22.0 28.2
> 24 Other Uses (Accounting & Auditing, CMF transfer, Financial Systems, etc.) 6.2 5.7 5.6
> 25 Total Uses 2,311.3 2,431.6 2,528.1

> 26 Revenue Surplus/(Deficit) (24.8) (15.2) (8.1)
> 27 Prior-year Reversions 24.3 13.2 -
> 28 Transfer (to)/from Stabilization Reserve (5.0) (2.5) (4.2)
> 29 Transfer (to)/from Additional Reserves 13.0 - -
> 30 Transfer (to)/from Unreserved/Unallocated (7.4) 4.5 12.3

> 37 Current-year Unreserved/Unallocated 38.5 34.0 21.7

### B3 July 2026 Fiscal Officers’ Report

- Title: July 2026 Fiscal Officers’ Report
- Type: agency document
- Issuing body: JFO
- Date: July 28, 2026
- URL: https://ljfo.vermont.gov/files/12096/july-2026-fiscal-officers-report-id-406374 (accessed 2027-01-01)
- Pinpoint: section 3, Education Fund Outlook (PDF pp. 3)
- File: jfo-july2026-fiscal-officers.txt

**Fact:** Act 169 yields and rate; about 3.5% average bill increase (estimate).

> For fiscal year 2027, Act 169 (2026) set the homestead property yield at $9,401, the
> income yield at $12,960, and the statewide nonhomestead property tax rate at $1.643.
> The Joint Fiscal Office estimates that these yields and rates will correspond with an
> approximately 3.5% increase in average homestead property tax bills, income education
> tax bills, and nonhomestead property tax bills.
> The increase in average property tax bills was primarily driven by statewide Education

**Fact:** The General Fund transfer was made in Act 144; estimated surplus (FY2027 forecast, July 2026).

> In fiscal year 2027, approximately $123 million will be used to uniformly reduce
> property tax bill increases. This includes over $100 million from a one-time General
> Fund transfer to the Education Fund made in Act 144 and an estimated $22 million of
> previously unallocated monies in the Education Fund. With updated information and the
> revised revenue forecast, the Joint Fiscal Office estimates the Education Fund will have a
> forecasted surplus of approximately $21.7 million in fiscal year 2027.
> 4. Medicaid Year End Report:

### B4 An Annotated Guide to the Education Fund Outlook (marked JFO Draft, 12/2/2026)

- Title: An Annotated Guide to the Education Fund Outlook (marked JFO Draft, 12/2/2026)
- Type: agency document
- Issuing body: JFO
- Date: December 2026
- URL: https://ljfo.vermont.gov/files/1001107/annotated-guide-to-ef-outlook-2027-fy28-id-428181_1797270067 (accessed 2027-01-01)
- Pinpoint: one page, line descriptions
- File: jfo-annotated-guide.txt
- Note: The page is marked "JFO Draft". The layout extracts out of order.

**Fact:** What the lines mean: credit is negative revenue; all sales and use tax goes to the fund; education payment is the sum of district budgets less offsetting revenues.

> Total Property Tax Credits issued statewide. Property Tax Credits are considered a negative revenue.

> 3 Sales & Use Tax All revenue from statewide Sales & Use Tax is deposited into the EF.

> Total education spending for all school districts statewide. Calculated as the sum of all school district budgets less all offsetting revenues.

**Fact:** Lottery, Medicaid and transfer lines.

> 6 Lottery Transfer All net proceeds from State lotteries and multi-jurisdictional lottery games is deposited into EF.
> 7 Medicaid Transfer Earned federal receipts for qualified services provided to Medicaid enrolled students.
> 8 One-time General Fund (GF) transfer A one-time transfer of funds from the GF to the EF.

## 2. FY 2028 forecast (not enacted)

### B5 December 1 letter: forecast of yields and nonhomestead rate

- Title: December 1 letter: forecast of yields and nonhomestead rate
- Type: agency document
- Issuing body: Vermont Department of Taxes (copy posted by JFO)
- Date: December 1, 2026
- URL: https://ljfo.vermont.gov/files/1001103/2026-education-tax-rate-letter-2026-education-tax-rate-letter_1797012146 (accessed 2027-01-01)
- Pinpoint: pp. 1-3
- File: jfo-dec2026-letter.txt
- Note: Part D of this packet may hold the Department of Taxes copy; this one is the ljfo.vermont.gov copy.

**Fact:** Forecast 7.8% average increase in FY2028 bills if there is no legislative action (forecast).

> Vermonters face yet another significant education property tax increase in Fiscal Year 2028
> (FY28). Based on preliminary school spending estimates and current Education Fund
> projections, the consensus forecast projects an average 7.8 percent increase in property tax bills.

> This reflects an estimated $125 million gross property tax increase in a single year if there is no
> legislative intervention. Between FY19 and FY27, property taxes have increased by 45 percent.
> Meanwhile, K-12 public school enrollment continues to decline, decreasing by 11.5 percent over

**Fact:** FY2028 recommended yields and nonhomestead rate beside FY2027 enacted.

> (for reference)
> FY28
> Homestead Property Yield $9,401 $10,613

> Homestead Property Yield $9,401 $10,613
> Income Yield $12,960 $13,275
> Statewide Non-homestead Property Rate $1.643 $1.553

**Fact:** Average actual rates (a different measure from the outlook’s average homestead rate).

> Average Actual Education Tax Rates

> Average Homestead Property Rate $1.46 $1.57
> Average Non-homestead Property Rate $1.52 $1.65
> Average Income Rate 2.25% 2.33%

**Fact:** FY2027 and FY2028 education spending, weighted membership, per weighted pupil (FY2028 forecast).

> Total Education Spending ($Millions) $2,067.5 $2,160.6 4.5%
> FY27
> (for comparison) FY28 Rate of Growth
> Long Term Weighted Average Daily
> Membership (LTWADM) 141,362 140,170-0.84%

## 3. NCES revenue, FY 2024 (school year 2023-24)

### B6 Revenues and Expenditures for Public Elementary and Secondary Education: School Year 2023-24 (FY 2024), First Look (NCES 2026-008)

- Title: as above
- Type: agency document
- Issuing body: National Center for Education Statistics (NCES)
- Date: April 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf (accessed 2027-01-01; text copied from the New Hampshire packet's extraction, research/new-hampshire/source-text/d-nces-fy24.txt)
- Pinpoint: Tables 1, 2 and 4 (PDF pp. 11-14, 17-18)
- File: nces-fy24.txt

**Fact:** Table 1 columns and amounts, in thousands of dollars (Total, Local, State, Federal, then expenditures).

> Table 1. Source of revenues and type of expenditures for public elementary and secondary education, by state or jurisdiction: FY 2024
> Revenues [in thousands of dollars] Expenditures [in thousands of dollars]
> State or jurisdiction Total Local1 State Federal2 Total Total current3 Capital outlay4 Other5
> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060 $1,014,384,966 7, 8, 9 $869,620,176 7, 8 $109,015,607 7, 8 $35,749,182 7, 9

> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060 $1,014,384,966 7, 8, 9 $869,620,176 7, 8 $109,015,607 7, 8 $35,749,182 7, 9

> Vermont 2,667,064 70,051 2,320,420 276,593 2,680,601 2,484,906 167,313 28,382

**Fact:** Table 1 footnotes on the U.S. total and on local and federal revenue.

> 1 Local revenues include intermediate revenues from education agencies with fundraising capabilities that operate between the state and local government levels.
> 2 Revenues from federal sources include amounts received from funds authorized by the Coronavirus Aid, Relief, and Economic Security (CARES) Act of 2020, the Coronavirus Response and Relief

> 6 United States totals include the 50 states and the District of Columbia.

> NOTE: Detail may not sum to totals because of rounding. Total revenues do not include proceeds from bond sales or the sale of property or equipment, nor do they include the use of existing assets or
> securities. Expenditures made from these funds are included. Therefore, in some instances, total expenditures may exceed total revenues.

**Fact:** Table 2, total revenue per pupil (FY22, FY23 in FY24 dollars; FY24). U.S. $21,065; Vermont $32,346.

> United States3 $20,273 $20,548 4 1.4 $21,065 4 2.5

> Vermont 27,029 30,348 12.3 32,346 6.6

**Fact:** Table 4, student membership and current spending per pupil.

> United States6 49,286,224 $17,644 7, 8 $10,329 7, 8 $6,623 7, 8 $1,215 7, 8 $919 7, 8 $366 7, 8 $974 7, 8 $1,689 7, 8 $728 7, 8 $732 7, 8 $663 7, 8 $30 8

> Vermont 82,455 30,137 17,138 7 12,038 7 3,105 7 1,561 7 551 7 1,995 7 2,568 7 1,006 7 1,251 7 948 7 13

**Fact:** Table 4 footnote 7, which marks some Vermont spending figures (not the total).

> 7 Value affected by redistribution of reported expenditure values to correct for missing data items and/or to distribute state direct support expenditures.
> 8 California did not report prekindergarten membership in the State Nonfiscal Public Elementary/Secondary Education Survey. California reported prekindergarten expenditures separately, and these expenditures

Computed from Tables 1, 2 and 4 (not printed in the report):

| FY 2024 | Total | State | Local | Federal |
|---|---|---|---|---|
| Vermont amount | $2,667,064,000 | $2,320,420,000 | $70,051,000 | $276,593,000 |
| Vermont share | 100% | 87.0% | 2.6% | 10.4% |
| Vermont per student | $32,346 | $28,142 | $850 | $3,354 |
| U.S. amount | $1,038,226,203,000 | $475,652,201,000 | $441,329,942,000 | $121,244,060,000 |
| U.S. share | 100% | 45.8% | 42.5% | 11.7% |
| U.S. per student | $21,065 | $9,651 | $8,954 | $2,460 |

No footnote is attached to Vermont's row in Tables 1 or 2. The report text saved here does not say how Vermont's statewide education property tax is classified. The figures show local revenue at 2.6%; that the property tax is counted as state revenue is an inference, not an NCES statement.

## 4. Shanker Institute profile (secondary)

### B7 Vermont School Finance Profile 2022-23

- Title: Vermont School Finance Profile 2022-23
- Type: secondary
- Issuing body: Albert Shanker Institute, University of Miami, Rutgers (School Finance Indicators Database)
- Date: published 2026
- URL: https://www.schoolfinancedata.org/sites/default/files/data/profiles26_vt.pdf (accessed 2027-01-01)
- Pinpoint: p. 1
- File: shanker-vt.txt
- Note: The link opened (HTTP 200) on 2027-01-01.

**Fact:** The profile exists and covers 2022-23; no overall score for Vermont.

> 2022-23 SCHOOL YEAR
> VERMONT

> Summary: This 2022-23 profile of Vermont's public K-12 school finance system focuses on three core
> indicators: fiscal effort, statewide adequacy, and equal opportunity. We cannot calculate an overall state
> score for Vermont, as data are not available for one or more of the measures we use in calculating
> those overall scores (see below).
> Child (5-17yo) poverty rate (%) 9.3 15.3

## 5. Constitution

### B8 Constitution of the State of Vermont

- Title: Constitution of the State of Vermont
- Type: statute (constitution)
- Issuing body: Vermont General Assembly
- Date: current text
- URL: https://legislature.vermont.gov/statutes/constitution-of-the-state-of-vermont (accessed 2027-01-01)
- Pinpoint: ch. II, § 68; ch. I, arts. 7 and 9
- File: constitution.txt

**Fact:** Chapter II, section 68: schools.

>  § 68. [Laws to encourage virtue and prevent vice; schools; religious activities]
> Laws for the encouragement of virtue and prevention of vice and immorality ought to be constantly kept in force, and duly executed; and a competent number of schools ought to be maintained in each town unless the general assembly permits other provisions for the convenient instruction of youth. All religious societies, or bodies of people that may be united or incorporated for the advancement of religion and learning, or for other pious and charitable purposes, shall be encouraged and protected in the enjoyment of the privileges, immunities, and estates, which they in justice ought to enjoy, under such regulations as the general assembly of this state shall direct.

**Fact:** Chapter I, article 7: common benefits.

> Article 7. [Government for the people; they may change it]
> That government is, or ought to be, instituted for the common benefit, protection, and security of the people, nation, or community, and not for the particular emolument or advantage of any single person, family, or set of persons, who are a part only of that community; and that the community hath an indubitable, unalienable, and indefeasible right, to reform or alter government, in such manner as shall be, by that community, judged most conducive to the public weal.

**Fact:** Chapter I, article 9: taxation clause (relevant to taxes; not an education clause).

> Article 9. [Citizens’ rights and duties in the State; bearing arms; taxation]
> That every member of society hath a right to be protected in the enjoyment of life, liberty, and property, and therefore is bound to contribute the member’s proportion towards the expence of that protection, and yield personal service, when necessary, or an equivalent thereto, but no part of any person’s property can be justly taken, or applied to public uses, without the person’s own consent, or that of the Representative Body, nor can any person who is conscientiously scrupulous of bearing arms, be justly compelled thereto, if such person will pay such equivalent; nor are the people bound by any law but such as they have in like manner assented to, for their common good: and previous to any law being made to raise a tax, the purpose for which it is to be raised ought to appear evident to the Legislature to be of more service to community than the money would be if not collected.

## 6. History and reform acts

### B9 Short History of Education Finance in Vermont

- Title: Short History of Education Finance in Vermont
- Type: agency document (secondary summary of the history)
- Issuing body: JFO (VT LEG #356877 v.1)
- Date: posted for a June 29, 2021 task force meeting
- URL: https://ljfo.vermont.gov/files/7607/general-356877-v1-short_history_of_education_finance_in_vermont (accessed 2027-01-01)
- Pinpoint: pp. 2-4
- File: jfo-short-history.txt

**Fact:** Foundation Formula (1988): base per-pupil cost, weights, local resources at a standard tax rate.

> The Foundation Formula (1988)
> • The Foundation Formula was enacted with the goal of assuring that every school district has
> the ability to provide its students with a good basic education regardless of the school
> district’s fiscal resources.
> • Unlike previous formulas, which based state aid on the amount each school district spent, the
> Foundation Formula based aid on a set per-pupil level of spending. This “foundation cost” was
> based on the actual median per-pupil expenditures for students.
> • The formula was based on the principle that state aid should equal each school district’s need
> minus its resources. “Need” equaled the foundation cost multiplied by the count of pupils
> weighted for secondary students, students in poverty, and student transportation.
> “Resources” equaled each school district’s equalized property value multiplied by a standard
> tax rate. This uniform tax rate was modified slightly to account for differences in each
> municipality’s adjusted gross income per exemption.

**Fact:** Before Act 60: state share fell; property-rich districts could spend more at lower rates.

> • Fluctuations in the state’s fiscal status led the Legislature to adjust the standard tax rate so
> that state aid was reduced. Consequently, the share of education spending covered by aid
> varied between 20% and 37% and was falling in the period immediately prior to the landmark
> Brigham ruling that led to the enactment of Act 60.
> • Property-rich school districts were able to increase spending above the foundation cost with a
> lower incremental tax rate than property-poor school districts. This allowed property-rich

**Fact:** Act 60 (1997): two tiers; statewide property tax at $1.10; $5,200 base.

> • Act 60 established a two-tiered funding system. The first component was a base amount of
> per-pupil spending for all school districts, financed in part by a statewide property tax. The
> property tax rate was set at $1.10; the base amount was set at $5,200 per pupil and indexed
> to inflation.
> • The second component, for education spending above the base amount, was funded by an
> additional property tax. The above-base property tax rate was set in proportion to the level of

**Fact:** Act 60: the above-base tier (the "sharing pool") and the income adjustment.

> • The second component, for education spending above the base amount, was funded by an
> additional property tax. The above-base property tax rate was set in proportion to the level of
> each school district’s per-pupil spending and set high enough to fully fund spending above the
> base amount.
> • Setting proportionate above-base property tax rates meant that property wealthy school

> • An income adjustment was enacted to limit the tax liability of individual households. In school
> districts spending only the base amount, tax liability was limited to the lesser of the property
> tax or two percent of household income; in school districts spending more than the base
> amount, the percentage of income was increased proportionally.

**Fact:** Act 68 (2003): one pot, no sharing pool, homestead and nonhomestead split.

> • Act 68, which has been the basis for our education finance system since FY2005, modified Act
> 60 in several ways. First, Act 68 eliminated the two-tiered system of funding education
> combining all funds for education into one large pot and eliminating the sharing pool.
> • In addition, Act 68 split the property tax base between homestead and non-homestead
> property. The non-homestead tax rate is now set by the state and is uniform across all
> municipalities. Under Act 60, this tax rate had varied between municipalities based on per-
> pupil spending.
> • Regardless of the level of per-pupil spending approved by the voters of each municipality,

### B10 2023 Report on Vermont’s Education Financing

- Title: 2023 Report on Vermont’s Education Financing
- Type: agency document
- Issuing body: JFO (VT LEG #366459 v.2)
- Date: 2023 (posted February 17, 2023)
- URL: https://ljfo.vermont.gov/assets/Subjects/2023-Session-Documents/5c1b5b9886/GENERAL-366459-v2-2023_Report_on_Education_Financing.pdf (redirects to a /files/ address) (accessed 2027-01-01)
- Pinpoint: pp. 3-4, 12; note 50
- File: jfo-report-2023.txt

**Fact:** Foundation program before Act 60 and why it was struck down.

> Prior to Act 60, Vermont relied on a “foundation” program to fund its education system. A
> foundation formula ensures a base level of revenue for each school district. State aid is provided to
> districts that are unable to raise the full foundation amount on their own. Fluctuations in Vermont’s
> fiscal status led to underfunding of the system, which forced school districts to make up the funding
> through local taxation. This generally meant that districts with high property wealth benefitted from
> low tax rates and high per pupil spending, while districts with low property wealth faced high tax
> rates and low per pupil spending.
> In 1997, the Vermont Supreme Court found this funding system to be unconstitutional in the
> Brigham decision.1 The Court ruled that, because a town’s property wealth affected its education tax
> rate, the foundation formula violated the Vermont Constitution.2 The Court stated that the State is
> responsible for providing a public education to its citizens and for ensuring substantial equality of
> educational opportunity.3 The Court further clarified that the Vermont Constitution is silent on how
> these constitutional rights must be financed and does not mandate any specific system of education
> funding. In particular, the Vermont Constitution does not require an education funding system to be

**Fact:** Acts 60 and 68 in one sentence.

> In response to the Brigham decision, the Legislature passed Act 60 in 1997. This law, and further
> reforms with Act 68 in 2003, adjusted the education funding formula so that a town’s property
> wealth would not affect its education tax rate. Act 60 is the foundation of the current education

**Fact:** Changes "over the last five years" (that is, about 2018-2023): the General Fund transfer was removed and other revenue shares raised. This is the available evidence for Act 11 of the 2018 Special Session; the passage does not name the act.

> Legislative amendments over the last five years have changed the sources of EF revenue by
> removing the General Fund transfer and adding larger percentages of existing revenue source
> allocations or expanding the tax base of existing revenue sources. These include changes to funding
> sources and revenue stream allocations, as well as increases to the tax bases of the revenue streams
> dedicated in whole or in part to the EF (notably to Sales and Use tax following the U.S. Supreme

**Fact:** Act 11 of the 2018 Special Session exists and its URL (the act text was not retrieved).

> 50 Act 11 of the Special Session of 2018, Sec. H.16:
> https://legislature.vermont.gov/Documents/2018.1/Docs/ACTS/ACT011/ACT011%20As%20Enacted.pdf

### B11 16 V.S.A. § 4025 (Education Fund), current codified text

- Title: 16 V.S.A. § 4025 (Education Fund), current codified text
- Type: statute
- Issuing body: Vermont General Assembly
- Date: current
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/133 (accessed 2027-01-01)
- Pinpoint: § 4025(a) and history note
- File: t16c133.txt
- Note: Bracketed editor notes show which version is in force.

**Fact:** Present non-property sources: lottery, 29% meals and rooms and 27% purchase and use (until July 1, 2027), all sales and use.

> (3) revenues from State lotteries under 31 V.S.A. chapter 14 and from any multijurisdictional lottery game authorized under that chapter;
> [Subdivision (a)(4) effective until July 1, 2027; see also subdivision (a)(4) effective July 1, 2027 set out below.] 
> (4) 29 percent of the revenues from the meals and rooms taxes imposed under 32 V.S.A. chapter 225;
> [Subdivision (a)(4) effective July 1, 2027; see also subdivision (a)(4) effective until July 1, 2027 set out above.] 
> (4) 32.5 percent of the revenues from the meals and rooms taxes imposed under 32 V.S.A. chapter 225;
> [Subdivision (a)(5) effective until July 1, 2027; see also subdivision (a)(5) effective July 1, 2027 set out below.] 
> (5) 27 percent of the revenues raised from the purchase and use tax imposed by 32 V.S.A. chapter 219, notwithstanding 19 V.S.A. § 11(1);
> [Subdivision (a)(5) effective July 1, 2027; see also subdivision (a)(5) effective until July 1, 2027 set out above.] 
> (5) 21 percent of the revenues raised from the purchase and use tax imposed by 32 V.S.A. chapter 219, notwithstanding 19 V.S.A. § 11(1);
> (6) revenues raised from the sales and use tax imposed by 32 V.S.A. chapter 233;
> (7) Medicaid reimbursement funds pursuant to subsection 2959a(f) of this title.

**Fact:** History line shows the 2018 special session amendment (section H.8) and later amendments.

> (d) Upon withdrawal of funds from the Education Fund for any purpose other than those authorized by this section, 32 V.S.A. chapter 135 (education property tax) is repealed. (Added 1997, No. 60, § 18, eff. July 1, 1998; amended 1997, No. 71 (Adj. Sess.), § 4, eff. March 11, 1998, § 68; 1997, No. 147 (Adj. Sess.), § 159(a); 1999, No. 1, § 102, eff. March 31, 1999; 1999, No. 62, § 127; 1999, No. 66 (Adj. Sess.), § 52, eff. Feb. 8, 2000; 1999, No. 152 (Adj. Sess.), § 166b; 2001, No. 63, § 277; 2001, No. 102 (Adj. Sess.), § 35a, eff. May 15, 2002; 2003, No. 19, § 50, eff. May 6, 2003; 2003, No. 68, § 36, eff. July 1, 2004; 2005, No. 38, § 4a, eff. June 2, 2005; 2005, No. 215 (Adj. Sess.), § 285; 2007, No. 65, § 184; 2009, No. 1 (Sp. Sess.), § E.513.1, eff. June 2, 2009; 2009, No. 67 (Adj. Sess.), § 63, eff. Feb. 25, 2010; 2009, No. 156 (Adj. Sess.), § E.139; 2011, No. 63, § E.513.1, eff. July 1, 2012; 2011, No. 63, § E.513.2; 2011, No. 143 (Adj. Sess.), § 56, eff. July 1, 2013; 2013, No. 179 (Adj. Sess.), § E.513.1; 2015, No. 48, § 7; 2015, No. 172 (Adj. Sess.), § E.513; 2017, No. 85, § E.500.2; 2017, No. 85, § H.3, eff. July 1, 2018; 2018, No. 11 (Sp. Sess.), § H.8; 2019, No. 72, § E.500.1; 2019, No. 88 (Adj. Sess.), § 66, eff. March 4, 2020; 2021, No. 114 (Adj. Sess.), § 25, eff. July 1, 2022; 2023, No. 87 (Adj. Sess.), § 74, eff. July 1, 2023; 2023, No. 183 (Adj. Sess.), § 6, eff. July 1, 2024; 2025, No. 73, § 38, contingently eff. July 1, 2029; 2025, No. 164 (Adj. Sess.), § 62, eff. July 1, 2026; 2025, No. 164 (Adj. Sess.), § 63c, eff. July 1, 2027.) 

### Act 60 of 1997 and Act 68 of 2003, act texts

Not retrieved (both downloads returned 404). See B9, B10 and "Needed from legislature". The history note in § 4025 (B11) shows the dates: 1997, No. 60, § 18 "eff. July 1, 1998"; 2003, No. 68, § 36 "eff. July 1, 2004".

### B12 Act 46 of 2015 (H.361), education funding, spending and governance

- Title: Act 46 of 2015 (H.361), education funding, spending and governance
- Type: public act
- Issuing body: Vermont General Assembly
- Date: signed June 2, 2015; effective dates vary by section (Sec. 52)
- URL: https://legislature.vermont.gov/Documents/2016/Docs/ACTS/ACT046/ACT046%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 5, 6, 22, 52
- File: act046-2015.txt
- Note: Mixed text in amended sections.

**Fact:** Preferred governance: one prekindergarten-12 district of at least 900 students.

> (b) Preferred structure: prekindergarten–grade 12 supervisory district
> (Education District). The preferred education governance structure in Vermont
> is a school district that:
> (1) is responsible for the education of all resident prekindergarten
> through grade 12 students;
> (2) is its own supervisory district;
> (3) has a minimum average daily membership of 900; and
> (4) is organized and operates according to one of the four most common

**Fact:** Merger incentive: lower homestead tax rate for a new unified district (first two years shown).

> (1) Decreased equalized homestead property tax rate.
> (A) Subject to the provisions of this subdivision (1) and
> notwithstanding any other provision of law, the new district’s equalized
> homestead property tax rate shall be:
> (i) decreased by $0.10 in the first fiscal year of operation;
> (ii) decreased by $0.08 in the second fiscal year of operation;
> VT LEG #309717 v.1

**Fact:** Declining enrollment protection limited to 96.5 percent of the prior year.

> Sec. 22. 16 V.S.A. § 4010(f) is amended to read:
> (f) For purposes of the calculation under this section, a district’s equalized
> pupils shall in no case be less than 96 and one-half percent of the district’s
> actual number of equalized pupils in the district in the previous year, prior to
> making any adjustment under this subsection.

**Fact:** Signed date.

> Date Governor signed bill: June 2, 2015

### B13 Act 173 of 2018 (H.897), special education and students who require additional support

- Title: Act 173 of 2018 (H.897), special education and students who require additional support
- Type: public act
- Issuing body: Vermont General Assembly
- Date: signed May 25, 2018
- URL: https://legislature.vermont.gov/Documents/2018/Docs/ACTS/ACT173/ACT173%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 2, 5, 11, 23
- File: act173-2018.txt
- Note: The act names fiscal year 2021 as the first census year. Later acts delayed it; see B14.

**Fact:** Reimbursement replaced by a census-based grant.

> (b)(1) To support the enhanced delivery of these services, the State funding
> model for special education shall change for all supervisory unions in fiscal
> year 2021, for school year 2020-2021, from a reimbursement model to a
> census-based model, which will provide more flexibility in how the funding
> can be used, is aligned with the State’s policy priorities of serving students
> who require additional support across the general and special education
> service-delivery systems, and will simplify administration.

**Fact:** Census grant per supervisory union; from FY2025 a uniform base amount times long-term membership (as enacted in 2018).

> (2) For fiscal year 2025 and subsequent fiscal years, the amount of the
> census grant for a supervisory union shall be the uniform base amount
> multiplied by the supervisory union’s long-term membership.
> (3) For fiscal years 2022, 2023, and 2024, the amount of the census

**Fact:** Dates.

> Date Governor signed bill: May 25, 2018

> (b) Sec. 5 (16 V.S.A. chapter 101) shall take effect on July 1, 2020.

### B14 16 V.S.A. § 2961 (census grant), current codified text

- Title: 16 V.S.A. § 2961 (census grant), current codified text
- Type: statute
- Issuing body: Vermont General Assembly
- Date: current
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/101 (accessed 2027-01-01)
- Pinpoint: § 2961(a)(4) and history note
- File: t16c101.txt

**Fact:** Current uniform base amount.

> (4) “Uniform base amount” means $2,350.00, as adjusted for inflation. The uniform base amount shall be adjusted for inflation each fiscal year beginning in fiscal year 2028 by adjusting the uniform base amount for the preceding fiscal year by the most recent three-year average annual percentage change in the National Income and Product Accounts (NIPA) implicit price deflator for state and local government consumption expenditures and gross investment published by the U.S. Department of Commerce, Bureau of Economic Analysis, and rounding upward to the nearest whole dollar amount. 

**Fact:** Amendment history shows the census model’s effective date moved (2019, No. 112, eff. July 1, 2022).

> It is the policy of the State to ensure equal educational opportunities for all children in Vermont. This means that children with disabilities are entitled to receive a free appropriate public education. The purpose of this chapter is to enable the Agency to ensure the provision of special education services and supports in accordance with individualized education programs necessary to meet the needs of children with disabilities. (Amended 1965, No. 152, § 1; 1987, No. 235 (Adj. Sess.), § 2; 1995, No. 157 (Adj. Sess.), § 22; 1997, No. 60, § 29a, eff. July 1, 1998; 2013, No. 92 (Adj. Sess.), § 195, eff. Feb. 14, 2014; 2017, No. 173 (Adj. Sess.), § 5, eff. July 1, 2022.) 

### B15 Pupil Weighting Factors Report (Act 173 of 2018, Sec. 11)

- Title: Pupil Weighting Factors Report (Act 173 of 2018, Sec. 11)
- Type: secondary (academic study contracted by the Agency of Education)
- Issuing body: T. Kolbe (University of Vermont), B. Baker, D. Atchison, J. Levin; copy posted by JFO
- Date: December 24, 2019; updated January 18, 2020
- URL: https://ljfo.vermont.gov/files/7437/edu-pupil-weighting-factors-report-act173-sec11-011820 (accessed 2027-01-01)
- Pinpoint: Executive summary, report pp. 3-5
- File: jfo-weights-report.txt

**Fact:** Finding on the old weights.

>  The cost factors incorporated in the calculation do not reflect current educational
> circumstances. Stakeholders viewed the existing approach as “outdated.” Neither the factors
> considered by the formula nor the value of the weights reflect contemporary educational
> circumstances and costs.
>  The values for the existing weights have weak ties, if any, with evidence describing

**Fact:** Old weights and factors.

>  Vermont’s existing school funding formula accounts for differences in educational costs
> across school districts by recognizing three cost factors – student poverty, limited English
> proficiency, and secondary-level education – and assigning weights to these factors it its
> equalized pupil calculations. In addition, the State operates categorical funding programs for
> special education, small schools, and transportation.

### B16 Act 127 of 2022 (S.287), pupil weights

- Title: Act 127 of 2022 (S.287), pupil weights
- Type: public act
- Issuing body: Vermont General Assembly
- Date: signed May 23, 2022; new weights effective July 1, 2024
- URL: https://legislature.vermont.gov/Documents/2022/Docs/ACTS/ACT127/ACT127%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 1(e), 4, 7, 30
- File: act127-2022.txt
- Note: Mixed text in amended sections. Sec. 7 was later repealed by Act 84 of 2024.

**Fact:** It followed the 2019 report.

> (e) On December 24, 2019, the Agency issued its Pupil Weighting Factors
> Report, which was produced by a University of Vermont-Rutgers University
> team of researchers. The Report found that neither the cost factors
> incorporated in the weighting formula nor the values of the current weights
> reflect contemporary educational circumstances and costs and that stakeholders

**Fact:** New grade, poverty and English learner weights.

> (1) The Secretary shall first apply grade level weights. Each pupil
> included in long-term membership from subsection (b) of this section shall
> count as one, multiplied by the following amounts:
> (A) prekindergarten—negative 0.54;
> (B) grades six through eight—0.36; and
> (C) grades nine through 12—0.39.

> (2) The Secretary shall next apply a weight for pupils whose family is at
> or below 185 percent of FPL. Each pupil included in long-term membership
> whose family is at or below 185 percent of FPL shall receive an additional
> weighting amount of 1.03.
> (3) The Secretary shall next apply a weight for EL pupils. Each EL

**Fact:** Original transition: a 5 percent yearly limit on homestead rate increases, FY2025-2029.

> (a) Notwithstanding 16 V.S.A. chapter 133, 32 V.S.A. chapter 135, and any
> other provision of law to the contrary, if, in fiscal year 2025 when applying the
> funding formula created under this act, a school district’s homestead property
> tax rate increases by five percent or more over the school district’s homestead
> VT LEG #363603 v.1

> property tax rate in fiscal year 2024, then the school district’s homestead
> property tax rate shall be increased by not more than five percent over the prior
> fiscal year in each fiscal year for five fiscal years, from fiscal year 2025
> through fiscal year 2029. In fiscal years 2026–2029, this subsection shall only

**Fact:** Effective date of the weights.

> (b) The following sections shall take effect on July 1, 2024:
> (1) Sec. 4 (amendment to 16 V.S.A. § 4010; determination of weighted
> long-term membership and per pupil education spending);

### B17 Act 84 of 2024 (H.850), transition to new pupil weighting

- Title: Act 84 of 2024 (H.850), transition to new pupil weighting
- Type: public act
- Issuing body: Vermont General Assembly
- Date: signed February 22, 2024; effective on passage
- URL: https://legislature.vermont.gov/Documents/2024/Docs/ACTS/ACT084/ACT084%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 2, 3, 5
- File: act084-2024.txt

**Fact:** Repealed Act 127’s 5 percent limit (Sec. 7), retroactively.

> Sec. 2. REPEAL
> Notwithstanding 1 V.S.A. § 214, 2022 Acts and Resolves No. 127, Sec. 7
> (calculation of tax rates and tax rate review) is repealed retroactively on June
> 1, 2022.

**Fact:** Replaced it with a homestead rate discount of $0.01 per relative percent of lost weighted-membership share.

> (c) Notwithstanding 16 V.S.A. chapter 133, 32 V.S.A. chapter 135, or any
> other provision of law to the contrary, a school district shall receive a decrease
> to its homestead property tax rate in fiscal year 2025 equal to $0.01 for every
> relative percent decrease calculated under subsection (b) of this section,
> rounded to the nearest whole cent. The tax rate decrease shall phase out in the
> following manner:

**Fact:** Discount phases out through FY2029.

> (1) A district shall receive a decrease to its homestead property tax rate
> in fiscal year 2026 equal to 80 percent of the rate decrease it received under
> subsection (b) of this section.

> (2) A district shall receive a decrease to its homestead property tax rate
> in fiscal year 2027 equal to 60 percent of the rate decrease it received under
> subsection (b) of this section.
> (3) A district shall receive a decrease to its homestead property tax rate
> in fiscal year 2028 equal to 40 percent of the rate decrease it received under
> subsection (b) of this section.
> (4) A district shall receive a decrease to its homestead property tax rate
> in fiscal year 2029 equal to 20 percent of the rate decrease it received under
> subsection (b) of this section.

**Fact:** Dates. The check requested: confirmed that Act 84 replaced the 5 percent limit with a discount.

> This act shall take effect on passage.
> Date Governor signed bill: February 22, 2024

### B18 Act 183 of 2024 (H.887), yields, rates and education finance policy

- Title: Act 183 of 2024 (H.887), yields, rates and education finance policy
- Type: public act
- Issuing body: Vermont General Assembly
- Date: became law June 17, 2024 by veto override; effective dates vary (Sec. 25)
- URL: https://legislature.vermont.gov/Documents/2024/Docs/ACTS/ACT183/ACT183%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 1, 2, 5, 13a-15, 25
- File: act183-2024.txt
- Note: Mixed text in amended sections.

**Fact:** Created the Commission on the Future of Public Education.

> Sec. 1. THE COMMISSION ON THE FUTURE OF PUBLIC
> EDUCATION; REPORTS
> (a) Creation. There is hereby created the Commission on the Future of
> Public Education in Vermont. The right to education is fundamental for the

**Fact:** FY2025 yields and nonhomestead rate.

> yield shall be $9,893.00.

> shall be $10,110.00.

> (3) Notwithstanding 32 V.S.A. § 5402(a)(1) and any other provision of
> law to the contrary, the nonhomestead property tax rate shall be $1.391 per
> $100.00 of equalized education property value.

**Fact:** Added a 3 percent short-term rental surcharge to the Education Fund.

> (a) An operator shall collect a surcharge of three percent of the rent of each
> occupancy that is a short-term rental. As used in this subchapter, “short-term

**Fact:** Introduced the statewide adjustment.

> (17) “Statewide adjustment” means the ratio of the aggregate education
> property tax grand list of all municipalities to the aggregate value of the

**Fact:** Effective date of the statewide adjustment and veto override.

> (b) Secs. 13a–16 (CLA effect on tax rates and statewide adjustment) and
> 19 (repeal of excess spending suspension) shall take effect July 1, 2025.

> Became law by the June 17, 2024 legislative override of Governor’s veto.

### B19 Act 73 of 2025 (H.454), education transformation, as enacted

- Title: Act 73 of 2025 (H.454), education transformation, as enacted
- Type: public act
- Issuing body: Vermont General Assembly
- Date: signed July 1, 2025
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT073/ACT073%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 1, 3, 34-35, 45a, 70
- File: act073-2025.txt
- Note: Mixed text. Sec. 70 was later amended by Act 170 (B21); the 2028 dates below are superseded.

**Fact:** Stated aim: move from locally varying budgets to a foundation formula.

> (F) stabilizing education property taxes by transitioning from an
> education funding system that funds locally varying budgets to a foundation
> formula that funds predictable educational opportunity payments;

**Fact:** Original plan: new boundaries in the 2026 session; new districts responsible July 1, 2028.

> (A) in the 2026 session:
> (i) enact new, larger school district boundaries that would be

> (C) provide or enable the provision of the necessary staffing,
> resources, and support to the Agency of Education, State Board of Education,
> and other integral parties to ensure that the necessary guidance and funding is
> in place to allow for a smooth and successful transition between the operation
> of Vermont’s current 119 school districts to the new, larger school districts,
> with new school districts assuming responsibility for the education of all
> resident students on July 1, 2028.

**Fact:** Base amount and educational opportunity payment (FY2025 dollars).

> (16) “Base amount” means a per pupil cost-factor amount of
> $15,033.00, which shall be adjusted for inflation annually on or before
> November 15 by the Secretary of Education. As used in this subdivision,
> “adjusted for inflation” means adjusting the base dollar amount by the National
> Income and Product Accounts (NIPA) implicit price deflator for state and local
> government consumption expenditures and gross investment published by the

> (17) “Educational opportunity payment” means the base amount
> multiplied by the school district’s weighted long-term membership as
> determined under section 4010 of this title.

**Fact:** Original contingency (superseded by Act 170).

> (f) The following sections shall take effect on July 1, 2028, provided that
> the new school districts contemplated by this act have assumed responsibility
> for the education of all resident students and that the expert tasked with

> developing a cost-factor foundation formula has provided to the General
> Assembly the report pursuant to Sec. 45a to provide the General Assembly an
> opportunity to enact legislation in consideration of the report:

### B20 Act 169 of 2026 (H.949), yields, nonhomestead rate and technical changes

- Title: Act 169 of 2026 (H.949), yields, nonhomestead rate and technical changes
- Type: public act
- Issuing body: Vermont General Assembly
- Date: signed June 18, 2026; effective dates vary (Sec. 16)
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT169/ACT169%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 1, 2, 5, 16
- File: act169-2026.txt

**Fact:** FY2027 yields and nonhomestead rate.

> Sec. 1. PROPERTY DOLLAR EQUIVALENT YIELD, INCOME
> DOLLAR EQUIVALENT YIELD, AND NONHOMESTEAD
> PROPERTY TAX RATE FOR FISCAL YEAR 2027
> For fiscal year 2027 only:
> (1) Pursuant to 32 V.S.A. § 5402b(b), the property dollar equivalent
> yield shall be $9,401.00.
> (2) Pursuant to 32 V.S.A. § 5402b(b), the income dollar equivalent yield
> shall be $12,960.00.
> (3) Notwithstanding 32 V.S.A. § 5402(a)(1) and any other provision of
> law to the contrary, the nonhomestead property tax rate shall be $1.643 per
> $100.00 of equalized education property value.
> * * * Excess Spending Exemption * * *
> Sec. 2. 16 V.S.A. § 4001(6) is amended to read:
> (6) “Education spending” means the amount of the school district
> budget, any assessment for a joint contract school, career technical center
> payments made on behalf of the district under subsection 1561(b) of this title,
> and any amount added to pay a deficit pursuant to 24 V.S.A. § 1523(b) that is

**Fact:** Census grant base set (mixed text: "the statewide long-term membership" is apparently struck and $2,350.00 inserted; quote current law from B14).

> (B) the statewide long-term membership $2,350.00, as adjusted for
> inflation. The uniform base amount shall be adjusted for inflation each fiscal

> year beginning in fiscal year 2028 by adjusting the uniform base amount for
> VT LEG #390262 v.1

**Fact:** Effective dates of the other changes: excess spending, renter credit, circuit breaker, tuition FY2028-2032.

> (b) Secs. 8 and 9 (one-year renter credit expansion) shall take effect on July
> 1, 2026, and apply to claim year 2027.
> (c) Sec. 2 (excess spending exemption) shall take effect on July 1, 2027,
> and apply to fiscal year 2028 and after.
> (d) Secs. 6 and 7 (excess spending penalty transition) shall take effect on
> July 1, 2027, and apply to fiscal year 2028 and after.
> (e) Secs. 10 and 11 (circuit breaker expansion) shall take effect on July 1,
> 2027, and apply to fiscal year 2028 and after, except that amendments to the
> renter credit shall apply to claim year 2028 and after.
> (f) Sec. 15 (tuition for fiscal years 2028–2032) shall take effect on July 1,
> 2027, and apply to fiscal years 2028–2032.
> (g) Sec. 12 (excess spending repeal) shall take effect on June 30, 2029.
> (h) Secs. 13 and 14 (conforming changes for foundation formula) shall take
> effect on July 2, 2029.

> Date Governor signed bill: June 18, 2026

### B21 Act 170 of 2026, education transformation amendments (amends Act 73)

- Title: Act 170 of 2026, education transformation amendments (amends Act 73)
- Type: public act
- Issuing body: Vermont General Assembly
- Date: signed June 18, 2026; July 1, 2026 effective except as listed in Sec. 86
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT170/ACT170%20As%20Enacted.pdf (accessed 2027-01-01)
- Pinpoint: Secs. 1, 13, 13a, 15, 18, 79-82, 86
- File: act170-2026.txt
- Note: Mixed text, especially Sec. 18: old dates and list numbers run into new ones. "2028 2029" means 2028 struck, 2029 inserted. Quote the codified chapters or check the PDF marking before quoting on the page.

**Fact:** New contingency for the foundation formula: July 1, 2029, after two reports and further legislation (mixed text).

> (f)(1) The following sections enumerated in subdivision (2) of this
> subsection shall take effect on July 1, 2028 2029, provided that the new school
> VT LEG #390263 v.1

> districts contemplated by this act have assumed responsibility for the education
> of all resident students and that the expert tasked with developing a cost-factor
> foundation formula has provided to the General Assembly the report pursuant
> to Sec. 45a to provide the General Assembly an opportunity to enact legislation
> in consideration of the report following conditions have been met:

> (A) the General Assembly has received the following reports:
> (i) the foundation formula report submitted pursuant to Sec. 45a of
> this act; and
> (ii) the facilitator report on the results of the merger committee
> process submitted pursuant to Sec. 15 of legislation enacted by the General
> Assembly in 2026 that requires each school board to participate in a merger
> committee to study the advisability of forming a unified union school district;
> and
> (B) legislation has been enacted that expresses clear legislative intent
> to satisfy this condition by addressing:

> (B) legislation has been enacted that expresses clear legislative intent
> to satisfy this condition by addressing:

> (i) each of the following components of the report submitted
> pursuant to Sec. 45a of this act: CTE, special education funding, sparsity
> measures, empirically supported secondary student weighting, and geographic
> cost differences;

> (ii) the implementation of a pre-K funding mechanism; and
> (iii) measures for satisfying legacy collective bargaining
> agreements and capital indebtedness held by school districts.

**Fact:** Merger committees study unified districts (no new boundaries are enacted here).

> (a) Facilitator. On or before September 1, 2026, the Vermont Learning
> Collaborative (VTLC), a CESA formed pursuant to 16 V.S.A. chapter 10, shall
> employ or contract for the services of seven union school district formation
> facilitators (facilitators) who shall be responsible for organizing and facilitating
> merger committees to study the advisability of forming a unified union school
> district. The VTLC shall also hire one lead facilitator who, in addition to

> (b) Merger committees.

**Fact:** Facilitator report due December 1, 2028.

> On or before December 1, 2028, the lead facilitator employed or contracted
> by the Vermont Learning Collaborative (VTLC) shall submit a written report
> to the House and Senate Committees on Education with the following:

**Fact:** A merger proposal takes effect only when the General Assembly enacts it.

> (d) The merger proposal shall become effective upon affirmative enactment
> of the proposal, either as proposed or as amended, by the General Assembly.

**Fact:** Updating the formula after the reports is left to later sessions.

> (5) It is further the intent of the General Assembly in the upcoming
> legislative sessions to leverage the insights of the foundation formula report
> submitted pursuant to 2025 Acts and Resolves No. 73, Sec. 45a; the
> prekindergarten education funding reports submitted pursuant to Sec. 21 of this

> act to update the foundation formula enacted in 2025 Acts and Resolves No. 73
> to account for the funding of all components of Vermont’s education system.

**Fact:** Transition: part of each district’s gap is added back, FY2030-2033.

> (a) Notwithstanding 16 V.S.A. § 4001(17), in each of fiscal years 2030–
> 2033, the educational opportunity payment for a school district shall equal the
> educational opportunity payment for the school district as calculated pursuant
> to 16 V.S.A. § 4010(f) plus a yearly adjustment equal to:
> (1) in fiscal year 2030, the transition gap multiplied by 0.80;
> (2) in fiscal year 2031, the transition gap multiplied by 0.60;
> (3) in fiscal year 2032, the transition gap multiplied by 0.40; and
> (4) in fiscal year 2033, the transition gap multiplied by 0.20.

**Fact:** Cap on supplemental district spending, FY2030-2038.

> Notwithstanding 32 V.S.A. § 5401(22), in each of fiscal years 2030–2038,
> the voters of a school district other than an interstate school district shall not
> approve spending in excess of the following percentage of the product of the

> approve spending in excess of the following percentage of the product of the
> base amount, as defined in 16 V.S.A. § 4001(16), and the school district’s
> long-term membership, as defined in 16 V.S.A. § 4001(7):

> (1) in fiscal years 2030–2034, 10 percent;

> (2) in fiscal year 2035, 9 percent;

**Fact:** Conditional effective date for the transition sections.

> spending definition), and Secs. 80–82 (foundation formula transitions) shall
> take effect on July 1, 2029, provided that the conditions under 2025 Acts and
> Resolves No. 73, Sec. 70(f)(1), as amended by this act, have been met.

For "What to watch", from B21: the legislature has not, in the acts saved here, enacted new school district boundaries. Under amended Sec. 70(f) it still must enact legislation addressing career and technical education, special education funding, sparsity, secondary weighting, geographic cost differences, prekindergarten funding, and legacy bargaining agreements and capital debt.

## 7. Act 73 foundation formula report, December 2026

### B22 Education Finance in Vermont: Refining the Act 73 Foundation Formula, Executive Summary

- Title: Education Finance in Vermont: Refining the Act 73 Foundation Formula, Executive Summary
- Type: secondary (consultant report commissioned by the legislature through JFO; recommendations, not law)
- Issuing body: American Institutes for Research (AIR), D. Atchison and C. Brooks
- Date: December 2026
- URL: https://ljfo.vermont.gov/files/1001067/00-air-study-overall-executive-summary-final-id-428204-copy_1797004039 (accessed 2027-01-01)
- Pinpoint: pp. 1-3
- File: jfo-air-exec.txt
- Note: The JFO education page also lists an all-volumes file and Volumes 1-8.

**Fact:** Purpose.

> In accordance with Act 73 of 2025, the Joint Fiscal Office (JFO) contracted with the American Institutes
> for Research® (AIR®) to conduct a study of education finance in Vermont and make recommendations
> regarding the base and weights included in the new foundation formula. The study was asked to do the
> following:

**Fact:** Finding on economic disadvantage.

> • Vermont’s existing (pre-Act 73) funding system does not provide sufficiently more resources for
> schools and districts on the basis of economic disadvantage. The education cost model results,
> when compared to actual spending, indicate the current system does not provide equal
> educational opportunity to succeed in high-poverty schools and districts. Our recommended
> weights model indicates that additional funding needed for economically disadvantaged students is
> almost equivalent to the base cost per pupil.

**Fact:** Overarching recommendation and base (2025 dollars).

> Our overarching recommendation is to adjust the Act
> 73 foundation funding formula according to our
> recommended weighted funding model (see table).

> The model includes a base amount of $12,988 per
> student (in 2025 dollars), an economic disadvantage
> weight of 0.99, a series of special education weights
> ranging from 0.65 to 4.92, and an English learner
> weight of 1.40. The model also includes grade-level
> weights of 0.22 for Grades 6–8 and 0.49 for Grades 9–
> 12. Two CTE weights distinguish between standard-

**Fact:** Finding on adequacy and distribution.

> • Providing adequate funding in Vermont does not require substantial increases to statewide
> funding levels, but does require stronger targeting of dollars to high-need students. Our
> recommended weighted funding model distributes comparable funding levels overall but provides
> more funding to districts with greater percentages of economically disadvantaged students and
> students with disabilities compared to district funding under the existing pre-Act 73 approach and
> current district configurations.

## 8. Secondary context

### B23 Education Finance in Vermont (legislative briefing)

- Title: Education Finance in Vermont (legislative briefing)
- Type: agency document (explainer)
- Issuing body: JFO, J. Richter
- Date: January 10, 2025
- URL: https://ljfo.vermont.gov/files/10760/wjulia-richtereducation-finance-in-vermont1-10-2025 (accessed 2027-01-01)
- Pinpoint: slides 3-4, 9, 17
- File: jfo-explainer-2025.txt
- Note: Describes law before Act 73 takes effect.

**Fact:** How the system works.

> • Statewide funding formula coupled with local property tax administration
> • School district spending is determined at the local level
> • School boards set budgets that must be approved by voters
> • The General Assembly sets yields and property tax rates annually at the
> level necessary to fund education expenditures
> • There are two types of property taxes – homestead and nonhomestead

**Fact:** History slide: foundation program, Brigham, Act 60.

> Prior to 1997, Vermont relied on a foundation program to fund its education system
> • A foundation formula relies on a base level of State funding for each school district
> • State aid is provided to districts that are unable to raise the full foundation amount on their own
> Inequities in towns’ tax rates and per pupil spending

> Passage of Act 60 (1997)
> • The combination of reduced State appropriations and property tax rate inequities across towns led to the
> Brigham decision in 1997
> • In response, the General Assembly passed Act 60 the same year

**Fact:** Education payment is about 80% of appropriations.

> The education payment is generally about 80% of all appropriations from the Education Fund*

## Conflicts

1. **FY 2027 outlook figures, July vs. December 2026 (B2, B1).** Homestead tax 787.7 vs. 792.6; property tax credit (134.2) vs. (134.4); nonhomestead 939.0 vs. 943.7; total sources 2,520.0 vs. 2,529.5; balance (8.1) deficit vs. 1.3 surplus; year-end unreserved 21.7 vs. 42.07. Education payment (2,067.6), special education (276.7) and the transfer (100.9) match. B3's "$21.7 million" surplus is the July figure.
2. **Average homestead rate.** Outlook: $1.538 for FY2027 (B1). December letter: "Average Homestead Property Rate" $1.46 (B5), listed under average actual rates. Nonhomestead likewise: $1.643 uniform equalized vs. $1.52 average actual.
3. **First census grant year.** Act 173 says fiscal year 2021 (B13); the § 2961 history shows later effective dates (B14).
4. **Act 68 year.** 2003, No. 68 (B9, B11); B15 writes "Act 68 (2004)", apparently the effective year.
5. **Education payment size.** B23 says about 80% of appropriations; B1 gives 2,067.6 of 2,528.1 (81.8%). Consistent.
6. **Foundation report vs. Act 73 base.** Act 73 base $15,033 (FY2025 dollars, B19); AIR recommends $12,988 (2025 dollars) with different weights (B22). The AIR figure is a recommendation, and the two are not like for like.
7. **Unallocated money used in FY 2027.** B3 says an estimated $22 million of previously unallocated money; B2 shows a transfer from unreserved/unallocated of 12.3 (34.0 to 21.7). The sources do not reconcile the two.

## Not found

- Texts of Act 60 of 1997 and Act 68 of 2003 (404).
- Text of Act 11 of the 2018 Special Session. The file downloaded as act011-2018.pdf is the wrong act (2017, No. 11, court time periods). Do not use it.
- NCES statement on how Vermont's statewide education property tax is classified.
- Vermont Public, December 21, 2026 article on the AIR report: https://www.vermontpublic.org/local-news/2026-12-21/researchers-recommend-dramatic-vermont-school-funding-reallocation. Disallowed by the site's robots.txt, so not fetched or quoted. Blocked, check by hand.
- A 2019 Vermont Treasurer official statement that appeared in search results (on the 2018 tax changes): vermonttreasurer.gov refused (robots.txt 403).
- The legislature.vermont.gov address of the December 2026 foundation report: not located by search. Not needed, since JFO hosts it (B22).

## Needed from legislature

1. https://legislature.vermont.gov/Documents/2018.1/Docs/ACTS/ACT011/ACT011%20As%20Enacted.pdf (Act 11, 2018 Special Session; address as printed in B10)
2. Act 60 of 1997 (1997-1998 session) text: the address tried, /Documents/1998/Docs/ACTS/ACT060/ACT060%20As%20Enacted.pdf, returned 404. The correct address is not known.
3. Act 68 of 2003 (2003-2004 session) text: /Documents/2004/Docs/ACTS/ACT068/ACT068%20As%20Enacted.pdf returned 404. The correct address is not known.

---

# Vermont source packet, part C: court cases

Gathered 2027-01-01. Pinpoints: "¶" is the opinion's paragraph; "PDF p." is the page of the saved file. Labels describe what each court or party said in the past tense. Rulings that are preliminary or on appeal are marked.

## Not found or not saved (read first)

**Chittenden Town School District v. Department of Education, 169 Vt. 310 (1999): the opinion was NOT saved.** Its holding below rests on later federal courts quoting it (C7, C8). No memorable passage from the opinion itself, vote or remedy paragraph was checked against the opinion.

| Tried | Result |
|---|---|
| https://caselaw.findlaw.com/court/vt-supreme-court/1396322.html | robots.txt request answered 403; not fetched |
| https://libraries.vermont.gov/sites/libraries/files/supct/169/97-275op.txt (guessed path) | robots.txt request answered 403; not fetched |
| https://www.leagle.com/decision/19991277738a2d53911272 | disallowed by robots.txt |
| https://law.justia.com/cases/vermont/supreme-court/1999/97-275op.html | seen in search results only; Justia refuses scripts, not fetched |
| CourtListener, static.case.law | not fetched (refuse or disallow scripts) |

**Boyd v. State (2022 VT 12): saved** (C4) from https://www.vtcourts.gov/sites/default/files/documents/op21-177.pdf. https://www.vtcourts.gov/media/14605 redirected (302) to the 2021 superior court decision, which was not fetched.

Other gaps:
- **Brigham v. State, 2005 VT 105:** opinion not fetched. Only later descriptions of it (C4 ¶ 28, C5 ¶ 38).
- **Brigham (1997) official copy:** static.case.law disallows scripts. The texts used are Westlaw-style prints hosted by NCES (C1) and Harvard YLAB (C2); neither is the Harvard Caselaw Access Project copy.
- **Caspers appeal:** docket number, notice-of-appeal date, briefing schedule and status not found. The appellants' brief (December 8, 2026) was not saved: https://ljcwpoffload-758808001264-us-east-2-an.s3.us-east-2.amazonaws.com/wp-content/uploads/2026/02/09131849/Appellate-Opening-Brief_Caspers-v.-Vermont_12-8-26.pdf (host answered 403 to robots.txt; a guessed libertyjusticecenter.org path returned 404).
- **Mid Vermont appeal:** docket number and any decision not found. A second Second Circuit opinion on Act 73 was not found.
- **Act 127 and Boyd:** no source found that connects them. Boyd's opinion does not discuss pupil weights (the parts read concern spending, courses, taxes and the excess spending penalty); the saved Act 127 text (source-text/act127-2022.txt) does not name Boyd. The task's description of Boyd as a claim about pupil weights is not supported by the opinion.
- **Agency of Education guidance of September 13, 2022:** on education.vermont.gov, which refuses automated requests; not fetched. Only ADF's description (C9).

**Later-history searches (web search, 2027-01-01):** Brigham 1997 and 2005; Chittenden; Boyd; A.H. v. French and settlement; Mid Vermont appeal; Caspers appeal; suits against Act 73 or Act 170; Athens and Act 46. No suit against Act 73 or Act 170 other than Mid Vermont and Caspers surfaced; no suit naming Act 170 surfaced. This is a search result, not proof none exists.

## Conflicts and cautions

1. **Caspers prints "Section 808"** (PDF p. 4) for the tuition statute it quotes. The codified text is 16 V.S.A. § 828 (C14), and the same ruling says § 828 elsewhere.
2. **Caspers dates:** signed September 18, 2026; stamped filed September 21, 2026. The Liberty Justice Center page gives the complaint date as both February 27 and February 26, 2026, and still shows "Status: Pending" (C12).
3. **Vermont Principals Association payment:** one ADF page says $566,000, another $556,000 (athletics part of Mid Vermont, not funding).
4. **Mid Vermont has two separate appeals:** the 2025 Second Circuit ruling was about athletics (C10), not tuition.
5. **Whether Chittenden is still good law:** no court was found saying it was overruled. C11 says state constitutional provisions may not be used to exclude religious schools; C8 describes the settlement-era change. Quote them; do not conclude.


## Brigham v. State (1997)

### C1. Brigham v. State, 166 Vt. 246, 692 A.2d 384 (1997) (per curiam), NCES copy

- Type: court opinion. Vermont Supreme Court, No. 96-502, February 5, 1997. Copy hosted by NCES (U.S. Department of Education).
- URL: https://nces.ed.gov/EDFIN/pdf/lawsuits/Brigham_v_vt.pdf (accessed 2027-01-01)
- Vt. Reports page pinpoints taken from the star pages in the C2 copy. Bench: Allen, C.J., Gibson, Dooley, Morse, Johnson, JJ.; per curiam, no separate opinion in the copy read.
- File: c-brigham-nces.txt

**Fact:** Holding, as stated at the opening; remedy left to the Legislature (166 Vt. at 249, PDF p. 1)

> In this appeal, we decide that the current system for funding public education in Vermont, with its substantial dependence on local property taxes and resultant wide disparities in revenues available to local school districts, deprives children of an equal educational opportunity in violation of the Vermont Constitution. In reaching this conclusion, we acknowledge the conscientious and ongoing efforts of the Legislature to achieve equity in educational financing and intend no intrusion upon its prerogatives to define a system consistent with constitutional requirements. In this context, the Court's duty today is solely to define the impact of the State Constitution on educational funding, not to fashion and impose a solution. The remedy at this juncture properly lies with the Legislature.

**Fact:** The two constitutional clauses (166 Vt. at 249; Vt. Const. ch. I, art. 7 and ch. II, § 68, PDF p. 1)

> When we consider the evidence in the record before us, and apply the Education and Common Benefits Clauses of the Vermont Constitution to that evidence, see Vt. Const. ch. I, art. 7 and ch. II, § 68, the conclusion becomes inescapable that the present system has fallen short of providing every school- age child in Vermont an equal educational opportunity.

**Fact:** Parties (PDF p. 2)

> This declaratory judgment action against the State of Vermont was filed in the Lamoille Superior Court by three sets of plaintiffs alleging both distinct and overlapping claims: (1) two students from the Whiting and Hardwick School Districts, respectively, who claimed that the State's method of financing public education deprived them of their right under the Vermont and federal constitutions to the same educational opportunities as students who reside in wealthier school districts;

**Fact:** Parties, continued: property owners and two school districts (PDF p. 2)

> (2) several property owners from "property poor" school districts, who claimed that the current school financing scheme compels them to contribute more than their just proportion of money to fund education, in violation of these constitutions; and (3) two school districts, Brandon and Worcester, which claimed that the current financing scheme deprives them of the ability to raise sufficient money to provide their students with educational opportunities equal to those afforded students in wealthier school districts, andcompels them to impose disproportionate tax rates in violation of the United States and Vermont Constitutions.

**Fact:** Funding system before the ruling (PDF p. 3)

> Public schools in Vermont are financed principally by two means: funds raised by cities and towns solely through assessments on property within them, as authorized by 16 V.S.A. § 511, and funds distributed by the state under a complex aid formula, currently known as the Foundation Plan. See id. §§ 3441-3449. The purpose of a foundation formula is to enable each school district to spend an amount per pupil that will provide at least a minimum-quality education program, known as the foundation cost.

**Fact:** Local share in fiscal year 1994 (PDF p. 5)

> In fiscal year 1994, public education revenues raised through local property taxes represented over 60% of the total cost of public education, one of the highest local shares in the nation.

**Fact:** Spending gap, fiscal year 1995 (PDF p. 5)

> At the extremes, in fiscal year 1995 the Town of Eden spent $2979 per student, compared with the Town of Winhall, which spent $7726, or 160% more than Eden.

**Fact:** Richford and Peru tax bases (PDF p. 5)

> In fiscal year 1995, for example, the Town of Richford's property tax base was approximately $140,000 per student, second lowest in the state, and its average student expenditure was also among the lowest at $3743.

**Fact:** Tax rate difference at similar spending (PDF p. 6)

> Stannard's property tax base in fiscal year 1995 was somewhat over $118,000 per student, compared with Sherburne's of $2.5 million. Notwithstanding the vast disparity in property wealth, Stannard's average expenditure per pupil, $5684, was nearly equal to Sherburne's of $5731. Not surprisingly, however, there was a huge disparity in their effective tax rates: on an $85,000 home, the tax in Sherburne was $247; in Stannard, it was $2040.

**Fact:** Education is a state obligation; property tax funding is not (166 Vt. at 259-60, PDF p. 9)

> Public education is a constitutional obligation of the state; funding of education through locally-imposed property taxes is not.

**Fact:** Memorable passage: the state cannot pass the responsibility to towns (166 Vt. at 264, PDF p. 12)

> The state may delegate to local towns and cities the authority to finance and administer the schools within their borders; it cannot, however, abdicate the basic responsibility for education by passing it on to local governments, which are themselves creations of the state.

**Fact:** Memorable passage: residence (166 Vt. at 265, PDF p. 13)

> The distribution of a resource as precious as educational opportunity may not have as its determining force the mere fortuity of a child's residence. It requires no particular constitutional expertise to recognize the capriciousness of such a system.

**Fact:** Memorable passage: Londonderry and Lowell (166 Vt. at 266, PDF p. 14)

> We do not believe that the voters of Londonderry necessarily care more about education than their counterparts in Lowell simply because they spend nearly twice as much per student ($6005 as compared to $3207 in fiscal year 1995). On the contrary, if commitment to learning is measured by the rate at which residents are willing to tax themselves, then Lowell, with a property base of less than one-third per student than that of Londonderry, and a property tax nearly twice as high, should be considered the more devoted to education.

**Fact:** Holding (166 Vt. at 267, PDF p. 15)

> Therefore, we hold that the student and school district plaintiffs are entitled to judgment as a matter of law that the current educational financing system in Vermont violates the right to equal educational opportunities under Chapter II, § 68 and Chapter I, Article 7 of the Vermont Constitution.

**Fact:** What it did not require (166 Vt. at 268, PDF p. 15)

> In so holding we emphasize that absolute equality of funding is neither a necessary nor a practical requirement to satisfy the constitutional command of equal educational opportunity. As plaintiffs readily concede, differences among school districts in terms of size, special educational needs, transportation costs, and other factors will invariably create unavoidable differences in per-pupil expenditures. Equal opportunity does not necessarily require precisely equal per-capita expenditures, nor does it necessarily prohibit cities and towns from spending more on education if they choose, but it does not allow a system in which educational opportunity is necessarily a function of district wealth.

**Fact:** The standard announced (166 Vt. at 268, PDF p. 15)

> Equal educational opportunity cannot be achieved when property-rich school districts may tax low and property-poor districts must tax high to achieve even minimum standards. Children who live in property-poor districts and children who live in property-rich districts should be afforded a substantially equal opportunity to have access to similar educational revenues. Thus, as other state courts have done, we hold only that to fulfill its constitutional obligation the state must ensure substantial equality of educational opportunity throughout Vermont.

**Fact:** Means left to the Legislature (166 Vt. at 268, PDF p. 16)

> Finally, we underscore the limited reach of our holding. Although the Legislature should act under the Vermont Constitution to make educational opportunity available on substantially equal terms, the specific means of discharging this broadly defined duty is properly left to its discretion.

**Fact:** Tax-rate claim not decided (PDF p. 16)

> Without explanation, the trial court denied summary judgment on this point, thereby allowing the claim to proceed to trial.

**Fact:** Tax-rate claim not decided, continued (PDF p. 16)

> Accordingly, we decline to rule on this issue at this time.

**Fact:** Remedy: declaratory judgment and remand with jurisdiction retained (PDF p. 16)

> Declaratory judgment entered for the student and school-district plaintiffs on their claim that the current educational funding system denies equal educational opportunities in violation of the Vermont Constitution; remanded so that jurisdiction may be retained until valid legislation is enacted and in effect, and for any further proceedings on plaintiffs' remaining claim, if necessary.

### C2. Brigham v. State, Harvard YLAB copy (star-paged)

- Type: court opinion (third-party print with publisher headnotes; do not quote headnotes). Same case as C1.
- URL: https://ylab.law.harvard.edu/wp-content/uploads/2026/02/Brigham-v-State.pdf (accessed 2027-01-01)
- Use: source of the *249 to *268 page numbers. The star marks sit inside sentences.
- File: c-brigham-ylab.txt

**Fact:** Opening of the opinion carries reporter page 249 (PDF p. 2)

> **385 *249 Robert A. Gensburg,

## Later history of Brigham

### C3. Mid Vermont order of May 12, 2026, on Brigham and Act 60

- Type: court opinion (federal district court; background narrative, not a holding). Same document as C11.
- URL: https://www.govinfo.gov/content/pkg/USCOURTS-vtd-2_23-cv-00652/pdf/USCOURTS-vtd-2_23-cv-00652-2.pdf (accessed 2027-01-01)
- File: c-midvt-2026.txt

**Fact:** Act 60 followed Brigham (PDF p. 9)

> The immediate result of the Brigham decision was the passage of Act 60 in 1997. The statute redistributed the funds available for school funding by requiring relatively wealthy school districts to share property tax revenues with less affluent districts.

**Fact:** Act 68 and Act 130 (PDF p. 9)

> Two more school funding laws, Act 68 in 2003, and Act 130 in 2004, sought to address the problem of inequality between towns through state aid to augment local school district property taxes.

## Boyd v. State (2022)

### C4. Boyd v. State, 2022 VT 12, No. 2021-177

- Type: court opinion. Vermont Supreme Court (slip opinion subject to revision), decided 2022 (the Vitale opinion reports it at 275 A.3d 155). Carroll, J.; panel Reiber, C.J., Eaton, Carroll, JJ., Johnson, J. (Ret.), Bent, Supr. J. (Ret.). No dissent.
- URL: https://www.vtcourts.gov/sites/default/files/documents/op21-177.pdf (accessed 2027-01-01)
- File: c-boyd.txt

**Fact:** Parties and claims (¶ 1, PDF p. 1)

> Plaintiffs are Sadie Boyd, a student at Twin Valley Middle High School in Whitingham, Vermont; Madeleine Klein, a resident and property owner in Whitingham; and the Town of Whitingham. In October 2017, plaintiffs filed a complaint for declaratory and injunctive relief against defendant State of Vermont, arguing that the education funding and property taxation system set forth in 16 V.S.A. ch. 133 and 32 V.S.A. ch. 135 violated the Education Clause, the Proportional Contribution Clause, and the Common Benefits Clause of the Vermont Constitution.

**Fact:** Disposition below and on appeal (¶ 1, PDF p. 2)

> The civil division granted the State’s motion for summary judgment, concluding that plaintiffs had failed to demonstrate that the alleged inequities were caused by the statutes in question or that the education property taxation system lacked a rational basis. We affirm.

**Fact:** Statutory purpose naming Brigham (¶ 2, PDF p. 2)

> Vermont’s education funding and property taxation statutes are intended “to make educational opportunity available to each student in each town on substantially equal terms, in accordance with the Vermont Constitution and the Vermont Supreme Court decision of February 5, 1997, Brigham v. State of Vermont.” 16 V.S.A. § 4000(a).

**Fact:** Law after Brigham (¶ 5, PDF p. 3)

> After Brigham I was decided, the Legislature made major changes to the education funding and property taxation scheme, and it has continued to make refinements in subsequent years. See, e.g., 1997, No. 60; 2003, No. 68.

**Fact:** How the system then worked (as of the opinion) (¶ 6, PDF p. 4)

> The State sets homestead property tax rates using universal statewide formulas to address differences in property wealth between districts, so that voters in districts with the same spending per equalized pupil pay approximately the same homestead property tax rate without regard to whether property values in each district are relatively high or low.

**Fact:** Facts: Twin Valley spending (¶ 9, PDF p. 5)

> In fiscal years 2016-2019, the Twin Valley district had between 400 and 500 equalized pupils. During that period, Twin Valley’s education spending per equalized pupil exceeded the Vermont statewide average by nineteen to thirty percent. The district spent, on average, $3621 more per equalized pupil than the overall statewide average.

**Fact:** Facts: spending and performance, undisputed expert view (¶ 14, PDF p. 7)

> He agreed that at the current level of spending in Vermont, more spending did not create higher levels of educational opportunity.

**Fact:** Holding in summary (¶ 20, PDF p. 9)

> As discussed below, we agree with the civil division that plaintiffs failed to present evidence sufficient for a jury to find that the current statewide education funding system deprived plaintiff Boyd of a substantially equal educational opportunity. We conclude that plaintiffs likewise failed to demonstrate that the property education taxation system arbitrarily discriminates against plaintiff Klein. Because plaintiffs have not met their burden of proving that the current education taxation scheme is unconstitutional, the Town’s claims that it is being compelled to collect an unconstitutional tax and is deprived of revenue by that tax necessarily fail as well.

**Fact:** Level of scrutiny not decided (¶ 22, PDF p. 9)

> We need not resolve this dispute because we conclude that under any standard, plaintiffs have failed to provide evidence sufficient to show that the existing statewide education funding and taxation scheme is to blame for the number of courses and sports offered at Twin Valley or its students’ relatively poor performance in testing and attendance.

**Fact:** Holding on equal educational opportunity: causation not shown (¶ 25, PDF p. 10)

> Assuming for the purposes of summary judgment that these facts are sufficient to establish a claim that plaintiff Boyd or her fellow students were denied substantially equal educational opportunities, plaintiffs have failed to demonstrate that the deprivation was caused by the State’s current educational funding and taxation system.

**Fact:** Memorable passage (¶ 25, PDF p. 10)

> The facts of this case are a far cry from Brigham I, where there was overwhelming evidence that school districts in property-poor towns spent far less per pupil than districts in wealthy areas, resulting in vast inequality of educational opportunities between students in rich and poor towns.

**Fact:** Brigham II (2005), as described (¶ 28, PDF p. 11)

> Plaintiffs argue that in Brigham v. State (Brigham II), 2005 VT 105, ¶ 13, 179 Vt. 525, 889 A.2d 715 (mem.), we held that the plaintiff students adequately stated a claim that they were being denied equal educational opportunities by alleging that the State provided inadequate funding to the Whitingham school, resulting in a limited curriculum compared to students at larger high schools.

**Fact:** Holding on proportional contribution (¶ 31, PDF p. 13)

> We conclude that the trial court properly granted summary judgment to the State on plaintiffs’ proportional-contribution claim because they failed to demonstrate that plaintiff Klein was treated differently than other similarly situated taxpayers.

**Fact:** Excess spending penalty: interests the court named (¶ 32, PDF p. 14)

> The Legislature may have properly concluded that the excess-spending penalty was necessary to allow districts to continue to exercise local control over their budgets, while at the same time equalizing inter-district spending by requiring high- spending districts to contribute to districts that could not afford to spend as much.

**Fact:** Town’s claims (¶ 35, PDF p. 16)

> Because plaintiffs did not establish their underlying claims that the education property taxation scheme is unconstitutional, the Town’s derivative claims likewise fail.

## The 2023 tuition ruling

### C5. Vitale v. Bellows Falls Union High School, 2023 VT 15, No. 22-AP-059

- Type: court opinion. Vermont Supreme Court (slip opinion subject to revision). Eaton, J.; Reiber, C.J., Eaton, Carroll, Cohen and Waples, JJ. No dissent. The slip copy read does not print the decision date.
- URL: https://www.vtcourts.gov/sites/default/files/documents/op22-059_0.pdf (accessed 2027-01-01)
- File: c-vitale.txt

**Fact:** Parties, claim and disposition (¶ 1, PDF p. 1)

> Plaintiffs are three sets of parents of schoolchildren who reside in school districts which maintain a public school for at least some grades and do not provide the opportunity for children to attend the public or independent school of their parents’ choice for all grades at the state’s expense. They raise a facial constitutional challenge to Vermont statutes that allow school districts to choose whether to maintain a public school, permit children to attend an out-of-district public school or an independent school at the state’s expense, or some combination of both. The civil division dismissed parents’ complaint for failure to state a claim upon which relief could be granted. We affirm.

**Fact:** Fundamental right to education, expressly held (¶ 11, PDF p. 6)

> We expressly hold now what has only been implicit before: Vermont children have a fundamental right to education under the Education Clause of the Vermont Constitution.

**Fact:** Holding: Education Clause (¶ 13, PDF p. 8)

> Within this framework, school choice itself is not an educational opportunity but rather a means to provide for educational opportunities. As such, school choice is permitted but not required by the Education Clause; there is no entitlement to school tuitioning at the state’s expense derived from the Education Clause itself.

**Fact:** Holding: Education Clause, short form (¶ 13, PDF p. 8)

> In sum, the Education Clause does not require the state to provide Vermont children with school choice at its expense to meet its fundamental obligation to provide for education.

**Fact:** Holding: state stays responsible for the method it picks (¶ 15, PDF p. 9)

> If the method the state selects to provide for education results in substantially different educational opportunities, the state is responsible for those inequities even if the statutes themselves seemingly treat all school districts the same.

**Fact:** Holding: equal opportunity claim requires showing different opportunities (¶ 17, PDF p. 10)

> Similarly, here, we conclude that differences in the availability of school choice alone do not constitute a substantial inequality of educational opportunity.

**Fact:** Memorable passage (¶ 18, PDF p. 11)

> School choice is a means to meet educational ends.

**Fact:** Common Benefits test stays Baker, not federal tiers (¶ 25, PDF p. 15)

> In conclusion, we reject parents’ invitation to apply “strict” or “heightened” scrutiny to their Common Benefits Clause claim and instead reaffirm the flexible standard set forth in Baker. To state a claim for a Common Benefits Clause violation under Baker, a complaint must demonstrate, on its face, that the challenged law excluding some part of the community from a government benefit does not bear a reasonable and just relation to a governmental purpose.

**Fact:** Brigham II (2005), as described (¶ 38, PDF p. 21)

> In Brigham II, the plaintiffs alleged in their complaint that their school had substantially fewer curricular choices compared to other schools and that this disparity was caused by inadequate funding. 2005 VT 105, ¶ 13. We concluded that these allegations were sufficient to survive a motion to dismiss under a Rule 12(b)(6) standard.

**Fact:** Holding: complaint insufficient (¶ 47, PDF p. 26)

> The complaint is comprised of conclusory allegations that statutes permitting some parents of children to have school choice while other parents of children do not have school choice violate the Common Benefits Clause.

**Fact:** Limit of the ruling; remedy was dismissal affirmed (¶ 48, PDF p. 26)

> It also does not foreclose the possibility that a plaintiff could bring a challenge that satisfies the legal standards stated in this opinion.

## Tuition to religious schools

### C7. A.H. v. French, No. 20-1772 (2d Cir. Jan. 15, 2021), on Chittenden

- Type: court opinion (federal appeals; preliminary injunction posture). 985 F.3d 165 (reporter citation as given in the Mid Vermont order, C11). Walker and Menashi, JJ. (the third member died before decision).
- URL: https://www.govinfo.gov/content/pkg/USCOURTS-ca2-20-01772/pdf/USCOURTS-ca2-20-01772-0.pdf (accessed 2027-01-01)
- File: c-ah-gov.txt

**Fact:** Compelled Support Clause text as quoted (slip p. 9, PDF p. 9)

> Nothing in the legislation establishing the Town Tuition Program prohibits Sending Districts from paying tuition to religious schools, but the Compelled Support Clause in Article 3 of Vermont’s Constitution imposes limits. That clause provides, in pertinent part, that “no person ought to, or of right can be compelled to . . . erect or support any place of worship, or maintain any minister, contrary to the dictates of conscience.”11

**Fact:** Chittenden, as quoted: compelled support and religious instruction (slip p. 9, PDF p. 9)

> In Chittenden Town School District v. Department of Education, the Vermont Supreme Court interpreted this clause to “prohibit[] compelled taxpayer support of religious worship, ” which includes “religious instruction.”12

**Fact:** Chittenden holding, as quoted (slip p. 10, PDF p. 10)

> school district violates the Compelled Support Clause when it uses public funds to “reimburse[] tuition for a sectarian school under [16 V.S.A.] § 822 in the absence of adequate safeguards against the use of such funds for religious worship.”13

**Fact:** Chittenden result for the district, as quoted (slip p. 10, PDF p. 10)

> Applying the rule it announced, the Court held Chittenden Town’s tuition-payment policy “unconstitutional . . . to the extent that it authorize[d] tuition reimbursement to sectarian schools without appropriate restrictions.”15

**Fact:** No safeguards adopted as of 2021 (slip p. 10, PDF p. 10)

> But in the more than twenty years since Chittenden Town was decided, Vermont has neither amended the Town Tuition Program nor identified adequate safeguards to ensure that Sending Districts do not use public funds to support worship at religious schools.

**Fact:** Ruling: likely success on the First Amendment claim (PDF p. 36)

> We conclude that Appellants have demonstrated a clear or substantial likelihood of success on the merits of their First

**Fact:** Same sentence continued, and relief: preliminary injunction (not a final judgment) (PDF p. 37)

> Amendment claim, and that the remaining factors merit preliminary injunctive relief. Therefore, we REVERSE the judgment of the district court and grant the motion for a preliminary injunction. Notwithstanding A.H.’s inability to satisfy the “publicly funded” requirement, Secretary French is ordered to permit A.H. to participate in the DEP pending final adjudication of the merits of this case.

### C8. Mid Vermont order of May 12, 2026: history of town tuition and religious schools

- Type: court opinion (federal district court; background narrative). Same document as C11.
- URL: https://www.govinfo.gov/content/pkg/USCOURTS-vtd-2_23-cv-00652/pdf/USCOURTS-vtd-2_23-cv-00652-2.pdf (accessed 2027-01-01)
- File: c-midvt-2026.txt

**Fact:** Swart (1961) and Campbell (1994) (PDF p. 10)

> Prior to the decision of the Vermont Supreme Court in Swart v. South Burlington Town School Dist., 122 Vt 177, cert. denied, 366 U.S. 925 (1961), towns that did not operate their own high schools ( or join supervisory unions that did) paid tuition to Catholic high schools as well as public schools and other approved independent schools. Id. at 179. In the Swart decision, the court held that these payments violated the Establishment Clause of the U.S. Constitution.

**Fact:** Chittenden (1999), as quoted (PDF p. 10)

> In Chittenden Town Sch. Dist. v. Dept of Educ., 169 Vt. 310, 312 (1999), the Court held that "a school district violates [the Compelled Support Clause] when it reimburses tuition for a sectarian school under [16 V.S.A.] § 822 in the absence of adequate safeguards against the use of such funds for religious worship.

**Fact:** Agency change after Carson (2022) (PDF p. 11)

> Following the Carson decision, the State of Vermont announced that the town tuition program would be open to students attending religious schools that met state educational standards.

**Fact:** Court’s summary of the sequence (PDF p. 23)

> It is the state and federal courts that have forbidden Vermont to provide financial support to religious schools on Establishment Clause grounds, restored it on the same basis, subsequently removed it on state constitutional grounds, and, most recently, restored it once again through operation of the Free Exercise Clause.

### C9. Alliance Defending Freedom: settlement of E.W. v. French and A.H. v. French

- Type: secondary (press release by plaintiffs’ counsel, an advocacy group), late 2022; the ADF case page dates the settlement November 2022.
- URL: https://adflegal.org/press-release/after-20-years-religious-discrimination-families-win-settlement-against-vermont/ (accessed 2027-01-01)
- File: c-adf-settle.txt

**Fact:** Stipulated judgment

> The U.S. District Court for the District of Vermont entered a stipulated judgment enforcing the settlement agreement and the parties moved to settle the cases Wednesday.

**Fact:** Agreed terms and the September 13 letter

> As part of the settlements, state and local government officials agreed that based on the Carson decision, Vermont’s requirement is unconstitutional and unenforceable. Vermont’s Agency of Education issued a letter to local school districts on September 13, informing them that the First Amendment requires districts to treat tuition requests for religious schools the same as secular school tuition requests.

**Fact:** Reimbursement and fees

> The settlement also means that the plaintiff families who requested tuition but were wrongly denied by their school districts will be reimbursed for the tuition they paid out-of-pocket. The school districts will reimburse the plaintiff families directly; other families will have the opportunity to request reimbursement from the school districts. The state of Vermont and the school districts will also pay the families’ attorneys’ fees.

### C10. Carson v. Makin, 596 U.S. 767 (2022)

- Type: court opinion. U.S. Supreme Court, No. 20-1088, June 21, 2022 (a Maine case). U.S. Reports citation as given in C11.
- URL: https://www.supremecourt.gov/opinions/21pdf/20-1088_dbfi.pdf (accessed 2027-01-01)
- File: c-carson.txt

**Fact:** Holding (about Maine) (slip op. at 22, PDF p. 22)

> Maine’s “nonsectarian” requirement for its otherwise generally available tuition assistance payments violates the Free Exercise Clause of the First Amendment.

### C10a. Espinoza v. Montana Department of Revenue, 591 U.S. 464 (2020)

- Type: court opinion. U.S. Supreme Court, No. 18-1195, June 30, 2020 (a Montana case).
- URL: https://www.supremecourt.gov/opinions/19pdf/18-1195_g314.pdf (accessed 2027-01-01)
- File: c-espinoza.txt

**Fact:** Rule stated (PDF p. 23)

> A State need not subsidize private education. But once a State decides to do so, it cannot disqualify some private schools solely because they are religious.

### C10b. Mid Vermont Christian School v. Saunders, 151 F.4th 86 (2d Cir. Sept. 9, 2025): athletics, not tuition

- Type: court opinion (preliminary injunction posture), No. 24-1704. Reporter citation as given in C11.
- URL: https://adflegal.org/wp-content/uploads/2025/09/mid-vermont-christian-school-v-saunders-2025-09-09-second-circuit-opinion.pdf (copy hosted by plaintiffs’ counsel; accessed 2027-01-01)
- File: c-midvt-ca2.txt

**Fact:** Preliminary ruling: likely to show hostility in the athletics expulsion (PDF p. 2)

> We conclude that Plaintiffs are likely to succeed in showing that the VPA’s expulsion of Mid Vermont was not neutral because it displayed hostility toward the school’s religious beliefs; Plaintiffs are therefore likely to prevail on their Free Exercise claim.

## Mid Vermont and Act 73 tuition limits (PRELIMINARY; on appeal)

### C11. Mid Vermont Christian School v. Saunders, No. 2:23-cv-652 (D. Vt. May 12, 2026), order denying preliminary injunction

- Type: court opinion, preliminary. U.S. District Court (Crawford, J.). Doc. 143.
- URL: https://www.govinfo.gov/content/pkg/USCOURTS-vtd-2_23-cv-00652/pdf/USCOURTS-vtd-2_23-cv-00652-2.pdf (accessed 2027-01-01)
- File: c-midvt-2026.txt

**Fact:** What is challenged (PDF p. 2)

> The amended complaint challenges the constitutionality of Section 21 of Act 73 - a statute enacted in 2025 that imposes broad changes on many aspects of public education in Vermont. (Doc. 100).1

**Fact:** What Act 73 § 21 changed (PDF p. 2)

> One feature of Act 73 is a marked reduction in tuition payments to independent high schools by school districts that do not operate high schools of their own.

**Fact:** Eligibility counts before and after (PDF p. 15)

> On September 9, 2025, following the effective date for Act 73, the Agency of Education published a new Independent School Directory. Excluding therapeutic schools, 18 independent schools remain eligible for town tuition payments.

**Fact:** Religious and secular schools both lost eligibility (PDF p. 16)

> What is undisputable is that Section 21 disqualifies religious and secular schools alike and in similar numbers.

**Fact:** Court on the text (PDF p. 28)

> The text of Act 73 contains no reference to religious belief or religious education.

**Fact:** Court on effect (PDF p. 30)

> Its effect on eligibility falls on religious and secular independent schools alike as recipients of public aid. It disfavors both in equal measure.

**Fact:** Finding at this stage (not a final judgment) (PDF p. 32)

> The court concludes that the Plaintiffs are not likely to succeed in meeting their burden of proving that Act 73 as a whole or Section 21 alone is an unconstitutional infringement on the free exercise of religion.

**Fact:** Policy choice (PDF p. 33)

> The legislative choice that resulted in ineligibility for 15 religious schools and a somewhat higher number of secular independent schools was the preference for favoring the public school system over independent schools. That is the type of policy decision that state legislators are entitled to make.

**Fact:** Irreparable harm not reached (PDF p. 33)

> Because the court finds no reasonable likelihood of success, it does not reach the issues of irreparable harm and public interest.

**Fact:** Order (PDF p. 34)

> The court DENIES the motion for preliminary injunction on the ground that Plaintiffs have failed to make the required showing of a likelihood of success on the merits.

### C11a. Notice of appeal, May 20, 2026

- Type: court filing (a party’s document). Copy hosted by plaintiffs’ counsel.
- URL: https://adflegal.org/wp-content/uploads/2026/05/mid-vermont-christian-school-v-saunders-2026-05-20-notice-of-appeal.pdf (accessed 2027-01-01)
- File: c-midvt-noa.txt

**Fact:** Appeal to the Second Circuit (PDF p. 1)

> Plaintiffs Mid Vermont Christian School, O.P., and Nathan Partington, hereby appeal to the United States Court of Appeals for the Second Circuit from the Order

### C11b. ADF media advisory on oral argument

- Type: secondary (plaintiffs’ counsel), published September 21, 2026.
- URL: https://adflegal.org/press-release/christian-school-family-barred-from-vts-benefit-programs-appeal-to-2nd-circuit/ (accessed 2027-01-01)
- File: c-adf-appeal.txt

**Fact:** Argument set for Tuesday, September 22, 2026

> NEW YORK – Alliance Defending Freedom attorneys representing Mid Vermont Christian School and one of its families will be available for media interviews Tuesday following oral arguments in Mid Vermont Christian School v. Saunders.

### C11c. ADF explainer article

- Type: secondary (plaintiffs’ counsel), October 2026.
- URL: https://adflegal.org/article/mid-vermont-christian-school-explainer/ (accessed 2027-01-01)
- File: c-adf-explainer.txt

**Fact:** Argument held; no decision reported

> After the district court denied our motion for preliminary injunction, ADF appealed to the 2nd Circuit. Oral arguments were heard in September.

## Caspers v. State (superior court dismissal; appeal brief filed)

### C12. Liberty Justice Center case page, Caspers v. State of Vermont

- Type: secondary (plaintiffs’ counsel; argument, not findings).
- URL: https://libertyjusticecenter.org/cases/caspers-v-state-of-vermont/ (accessed 2027-01-01)
- File: c-ljc.txt

**Fact:** Claims (plaintiffs’ description)

> The Liberty Justice Center’s complaint asserts three claims under Vermont’s Common Benefits Clause, which requires the State to distribute public benefits on equal terms and prohibits arbitrary exclusions from government programs.

**Fact:** Status shown and later filings listed

> Status Pending

**Fact:** Dismissal and appellate brief listed

> Order Granting Motion to Dismiss September 21, 2026 Appellate Opening Brief December 8, 2026

### C13. Caspers v. State of Vermont, No. 26-CV-01324, Entry Regarding Motion

- Type: court opinion (trial court). Vermont Superior Court, Washington Unit, Judge Daniel Richardson; signed September 18, 2026; filed September 21, 2026.
- URL: https://www.vtcourts.gov/sites/default/files/documents/caspers%20v%20state%20richardson%2026-cv-1324%209-21-26.pdf (accessed 2027-01-01)
- File: c-caspers.txt

**Fact:** Claim (PDF p. 2)

> Plaintiffs claim that Act 73’s modifications to Vermont’s tuition system violates the Common Benefits Clause of the Vermont Constitution, Vt. Const. art. I, § 7, both facially and as applied to them.2

**Fact:** No Education Clause claim (PDF p. 4)

> Accordingly, Plaintiffs claim no violation of the Education Clause of the Vermont Constitution, Vt. Const. ch. II, § 68, and their Common Benefits claim is not predicated on any claimed inequality of educational opportunity.

**Fact:** Holding: no prima facie case on the final Baker element (PDF p. 8)

> The final element, however, goes entirely unsatisfied by the allegations of the complaint.

**Fact:** Reasons the court gave (PDF p. 9)

> Disallowing an independent school from receiving tuitioned students in a district with a public school option helps keep public school dollars and students in public schools, which presumably improves efficiencies and sustainability for those public schools.

**Fact:** Memorable passage (PDF p. 10)

> Plaintiffs still have school choice. They just do not have the same set of options or breadth of choice they had before Act 73.

**Fact:** Order (PDF p. 10)

> For the foregoing reasons, the State’s motion to dismiss is Granted. Plaintiffs’ motion for a preliminary injunction is denied as moot.

**Fact:** Signature date (PDF p. 10)

> Electronically signed on 9/18/2026 6:01 PM

## Current tuition statute

### C14. 16 V.S.A. § 828, Tuition to approved schools; age; appeal

- Type: statute (codified; saved by the main session from legislature.vermont.gov).
- URL: https://legislature.vermont.gov/statutes/fullchapter/16/021 (chapter page; as saved for this project, accessed 2027-01-01)
- The section as codified contains no clause about religious schools in subsection (a). Subsection (e) is contingent (effective July 1, 2029 if contingencies are met). History line cites 2025, No. 73, § 21 and 2025, No. 170 (Adj. Sess.), § 29b.
- File: t16c021.txt

**Fact:** Subsection (a): eligible schools (§ 828(a))

> § 828. Tuition to approved schools; age; appeal (a) A school district shall not pay the tuition of a student except to: (1) a public school located in Vermont; (2) an approved independent school that: (A) is located in Vermont; (B) is approved under section 166 of this title on or before July 1, 2025; (C) is located within either: (i) a supervisory district that does not operate a public school for some or all grades as of July 1, 2024; or (ii) a supervisory union with one or more member school districts that does not operate a public school for some or all grades as of July 1, 2024; (D) had at least 25 percent of its student enrollment composed of students attending on a district-funded tuition basis pursuant to chapter 21 of this title during the 2023–2024 school year; and (E) complies with the minimum class size requirements contained in subdivision 165(a)(9)(A) of this title and State Board rule; provided, however, that if a school is unable to comply with the class size minimum standards due to geographic isolation or a school has developed an implementation plan to meet the class size minimum requirements, the school may ask the State Board to grant it a waiver from this subdivision (E), which decision shall be final; (3) an independent school meeting education quality standards; (4) a tutorial program approved by the State Board; (5) an approved education program; (6) a public school located in another state; or (7) a therapeutic approved independent school located in Vermont or another state or country that is approved under the laws of that state or country.

## Timeline only: other ruling

### C15. Athens School District v. Vermont State Board of Education, 2020 VT 52, Nos. 2019-185 and 2019-241

- Type: court opinion. Vermont Supreme Court (slip opinion subject to revision), 2020. Reiber, C.J., for the majority (Robinson and Carroll, JJ.); Eaton, J., dissented, joined by Cohen, J. (3-2).
- URL: https://www.vtcourts.gov/sites/default/files/documents/op19-185.pdf (accessed 2027-01-01)
- File: c-athens.txt

**Fact:** Subject: Act 46 involuntary district mergers (¶ 1, PDF p. 1)

> Plaintiffs—a number of independent school districts, school boards, parents, students, and citizens—challenge the implementation of Act 46, as amended by Act 49, regarding the involuntary merger of school districts.

**Fact:** Holding (¶ 1, PDF p. 2)

> We conclude that the Agency’s and Board’s implementation of the law was consistent with the challenged Acts and other statutes in Title 16, did not result from an unlawful delegation of legislative authority, and did not violate any other constitutional provisions. Accordingly, we affirm the civil division’s decisions.

**Fact:** Dissent (¶ 65 (Eaton, J., dissenting), PDF p. 35)

> Given the Legislature’s clear directive that involuntary changes to school district structure should be made only “where necessary,” I would reverse the Board’s decision and remand for findings of necessity.

**Fact:** Dissent joined (¶ 69, PDF p. 36)

> I am authorized to state that Justice Cohen joins in this dissent.

---

## Part D. Pages read in the owner's Chrome

Read by the main session on January 1, 2027, with the owner's permission, because tax.vermont.gov and education.vermont.gov refuse scripts. The saved texts hold the passages copied from each page, not whole pages; D5 is the whole letter. Spreadsheet rows were read with a script that rounds to four decimals. Fiscal year 2027 is July 2026 to June 2027.

**Atlas check, all districts (January 1, 2027).** For 118 of the 128 rows in D6 (all but the nine gores and Barre, which had no budget), education spending per weighted pupil divided by $9,401 was compared with the published equalized rate. It matches in 78. In 33 the published rate is lower by 60 percent of a whole number of cents, divided by 0.7033, the discount in Act 84 of 2024 as amended by Act 183. The other seven (Thetford, Canaan, Hartland, Weathersfield, Jay, Mountain Views, Mount Ascutney) all spend more than $16,470.

### D1. FY2027 Education Property Tax Rate Table, summary as of December 3, 2026 (file dated December 7, 2026)

- Type: agency document; primary
- Issued by: Vermont Department of Taxes
- URL: https://tax.vermont.gov/ed-rates
- Accessed: 2027-01-01
- File: source-text/d-tax-rates.txt

**Fact:** Columns are CLA, SA, CLA ÷ SA, 2026 Reappraisal, District Rate, Homestead Rate, State Rate, Nonhomestead Rate

> School Code Town CLA SA CLA ÷ SA 2026 Reappraisal District Rate Homestead Rate State Rate Nonhomestead Rate

**Fact:** Burlington

> 035 Burlington 76.25% 70.33% 1.0842 1.6793 1.5489 1.643 1.5154

**Fact:** Winooski

> 246 Winooski 96.37% 70.33% 1.3703 1.5845 1.1563 1.643 1.199

**Fact:** Georgia

> 076 Georgia 58.88% 70.33% 0.8372 1.5612 1.8648 1.643 1.9625

**Fact:** Stratton

> 197 Stratton 83.23% 70.33% 1.1834 1.1174 0.9442 1.643 1.3884

**Fact:** Mountain Views towns: Woodstock

> 250 Woodstock 52.57% 70.33% 0.7475 2.0113 2.6907 1.643 2.198

**Fact:** Mountain Views towns: Killington

> 185 Killington 100.00% 70.33% 1.4219 Yes 2.0113 1.4145 1.643 1.1555

**Fact:** Mountain Views towns: Barnard

> 009 Barnard 94.10% 70.33% 1.3380 2.0113 1.5032 1.643 1.228

**Fact:** Mountain Views towns: Bridgewater

> 026 Bridgewater 100.86% 70.33% 1.4341 2.0113 1.4025 1.643 1.1457

**Fact:** Mountain Views towns: Plymouth

> 153 Plymouth 45.44% 70.33% 0.6461 2.0113 3.1130 1.643 2.543

**Fact:** Mountain Views towns: Pomfret

> 154 Pomfret 81.54% 70.33% 1.1594 2.0113 1.7348 1.643 1.4171

**Fact:** Mountain Views towns: Reading

> 160 Reading 92.25% 70.33% 1.3117 2.0113 1.5334 1.643 1.2526

### D2. Education Tax Rate Calculations: Frequently Asked Questions (FY27)

- Type: agency document; primary
- Issued by: Vermont Department of Taxes
- URL: https://tax.vermont.gov/property/education-property-tax-rates/faqs
- Accessed: 2027-01-01
- File: source-text/d-tax-faq.txt

**Fact:** Rates and yields, FY 2027

> The FY27 (2026 – 2027 property tax year) nonhomestead education tax rate, income yield, and homestead property yield were set by the Legislature during the 2026 legislative session.

**Fact:** What the yields were set to do

> The nonhomestead tax rate and homestead yields were set to generate enough property tax revenue to support the school budgets approved by voters after all other sources of revenue to the education fund revenue were accounted for.

**Fact:** The yield is not a spending amount the state supports

> Despite their name, the yields are not related to how much per pupil spending would be supported by a homestead property tax rate of $1.00 or an income rate of 2%.

**Fact:** Common level of appraisal: how measured

> The equalization study compares the ratio of the grand list listed value to the sale price for all the arm’s length sales in the town over the prior three-year period.

**Fact:** Common level of appraisal: direction

> If grand list values are generally less than sale prices for the recent sales, the town will end up with a CLA less than one hundred percent.

**Fact:** It changes rates, not values

> The CLA doesn’t change property values, only the education tax rate in a town

**Fact:** Statewide adjustment

> Starting with FY26 (the 2025 – 2026 property tax year) an additional factor, the Statewide Adjustment (SA), is applied to a town’s homestead and nonhomestead education property tax rates. Each town’s CLA is divided by the state average CLA on the tax bill and will be shown as “CLA ÷ SA.” The Statewide Adjustment does not impact how much education property tax towns send to the education fund or what property owners will owe.

**Fact:** Towns in more than one district

> In those cases, the town gets a tax rate that is a prorated blend of the rates from any districts where the town sends students, based on the proportion of students going to each district.

**Fact:** Nonhomestead rate does not follow local spending

> No. The base rate for nonhomestead property is the same for all towns in Vermont. It is adjusted only by the common level of appraisal (CLA) of the town and the statewide adjustment (SA).

**Fact:** Spending at which the two rates are equal, FY 2027

> Therefore, beyond some per-pupil spending amount, the homestead rate will be higher. That amount is $15,446 for FY27.

**Fact:** No town pays for its schools from its own homesteads

> Importantly, there are no Vermont towns that can pay for their education spending through the revenue generated from their homestead grand list alone.

**Fact:** Same spending, same rate

> The current system is designed to ensure that approved budgets are fully funded and that towns that spend the same amount per pupil will have the same tax rate (before the CLA is applied), irrespective of how much property value the towns have.

**Fact:** Excess spending, FY 2027

> for the 2026-2027 school year (FY27) the per pupil spending amount that triggers the penalty is $16,470. This figure is calculated as 118% of the average FY25 Vermont per pupil spending then adjusted for inflation to FY27. This means if your district approves $17,000 in per pupil spending, $17,000 – $16,470 = $530 would get double counted in the tax rate calculation process.

**Fact:** Excess spending and bonds

> Bond payments for bonds approved prior to July 1, 2024, are excluded from the penalty calculation.

**Fact:** Reappraisal year

> In the year of the reappraisal, CLA of a reappraisal town is automatically set at 100%, per Sec. 8 of Act 164 of 2026.

**Fact:** Credit: income limit for the FY27 bill

> Resident households with 2025 income under $115,400 may be eligible for a property tax credit

**Fact:** Credit: how it works

> The property tax credit claim compares education property taxes for FY26 against the town’s household income percentage which is calculated from its per pupil spending. If education property taxes exceeded that percentage of income, the difference (with some limitations) will be applied as a credit to the FY27 property tax bill, reducing the total amount due. About two-thirds of all resident homeowners in Vermont receive an income-based property tax credit each year.

**Fact:** Credit: maximums

> The maximum education property tax credit is $5,600 and the maximum municipal property tax credit is $2,400.

**Fact:** Credit: the limit is calculated, not in law

> The income limit for property tax credit eligibility is not in law but is instead the result of a calculation done by analysts from the Tax Department and Joint Fiscal Office every year.

**Fact:** Credit: the lag

> If the tax rates in your town change a lot, your property substantially changes in value, or your income situation changes, you will have to wait a year to get the property tax credit that reflects those changes because the credit is based on the prior year.

**Fact:** Housesite

> the housesite which is the house and up to two surrounding acres

### D3. Statewide Adjustment

- Type: agency document; primary
- Issued by: Vermont Department of Taxes
- URL: https://tax.vermont.gov/statewide-adjustment
- Accessed: 2027-01-01
- File: source-text/d-tax-sa.txt

**Fact:** Enacted

> In 2024 the Vermont Legislature passed Act 183, which updates the education funding formula starting with the 2025-2026 property tax year, beginning on July 1, 2025.

**Fact:** Homestead and nonhomestead

> All Vermont towns have two education property tax rates, a “homestead” rate that applies to the homes of the town’s residents and a “nonhomestead” rate that applies to all other properties including businesses, rentals, and second homes. The homestead rate reflects the amount that the community has voted to spend for education, while the nonhomestead rate is a uniform, statewide rate.

**Fact:** What it is

> The statewide adjustment can be thought of as the average level of appraisal of the entire state.

### D4. Property Tax Credit

- Type: agency document; primary
- Issued by: Vermont Department of Taxes
- URL: https://tax.vermont.gov/ptc
- Accessed: 2027-01-01
- File: source-text/d-tax-ptc.txt

**Fact:** Maximum credit

> The maximum credit is $5,600 for the State education property tax portion and $2,400 for the municipal property tax portion.

### D5. Education tax rate letter, December 1, 2026 (fiscal year 2028 forecast)

- Type: agency document; primary
- Issued by: Vermont Department of Taxes
- URL: https://ljfo.vermont.gov/files/1001103/2026-education-tax-rate-letter-2026-education-tax-rate-letter_1797012146
- Accessed: 2027-01-01
- File: source-text/d-tax-letter.txt

**Fact:** Forecast, FY 2028

> Based on preliminary school spending estimates and current Education Fund
> projections, the consensus forecast projects an average 7.8 percent increase in property tax bills.
> This reflects an estimated $125 million gross property tax increase in a single year if there is no
> legislative intervention.

**Fact:** Forecast yields and rate, FY 2027 then FY 2028

> Homestead Property Yield $9,401 $10,613
> Income Yield $12,960 $13,275
> Statewide Non-homestead Property Rate $1.643 $1.553

**Fact:** Average only

> Please note that the 7.8% increase is only a statewide average and there is always
> considerable variation from town to town based on district (per-pupil) education spending
> levels and town grand list levels of appraisal.

**Fact:** Discount continues

> Also, those districts that received a penny discount because of the FY25 pupil re-weighting will
> continue to receive a penny discount in FY28. The approximate amount will be the FY25
> discount reduced by 60%, then divide that number by 75% to reflect the statewide adjustment.

**Fact:** Statewide spending and pupils, FY 2027 then FY 2028

> Total Education Spending ($Millions) $2,067.5 $2,160.6 4.5%

**Fact:** Average per pupil spending

> Average Per Pupil Spending $14,626 $15,414 5.4%

**Fact:** Range, FY 2027

> For the current 2026-2027 school year (FY27), the range of per (weighted) pupil
> spending among districts that operate at least one school is $11,430.26 to $20,647.43.

### D6. School District Spending Per Pupil, FY2027, October 22, 2026

- Type: agency document; primary
- Issued by: Vermont Agency of Education
- URL: https://education.vermont.gov/document/edu-fy27-cohort-spending-by-school-type
- Accessed: 2027-01-01
- File: source-text/d-aoe-spending.txt

**Fact:** Preliminary

> This report is preliminary since we have not received a budget from Barre. Once that is finalized this report will be updated and reposted

**Fact:** Columns

> District Name | LEA | County | Grades Operated | FY2027 LTW ADM | FY2027 Budgets per LTW ADM | Budget per LTW ADM Group Rank (High to Low) | ** State Rank of Budgets per LTW ADM | FY2027 Education Spending per LTW ADM | ** State Rank of Education Spending Per LTW ADM | Equalized Homestead Tax Rate | Size Detail

**Fact:** Burlington

> Burlington | T037 | Chittenden | 3 | PK-12 | 6909.4 | 20379.17 | 4 | 9 | 15787.02 | 30 | 1.6793 | 1000 < very large

**Fact:** Winooski

> Winooski ID | T249 | Chittenden | 3 | PK-12 | 2157.36 | 17173.24 | 11 | 38 | 14896.28 | 54 | 1.5845 | 1000 < very large

**Fact:** Georgia

> Georgia | T079 | Franklin | PK-8 | 1163.42 | 16108.86 | 8 | 63 | 15719.92 | 34 | 1.5612 | 1000 < very large

**Fact:** Stratton

> Stratton | T200 | Windham | none | 63.88 | 16446.2 | 1 | 56 | 11623.83 | 113 | 1.1175 | Small < 100

**Fact:** Mountain Views (the report uses its older name, Windsor Central)

> Windsor Central UUSD 76 | U076 | Windsor | PK-12 | 1486.95 | 21836.31 | 2 | 3 | 18055.89 | 3 | 2.0113 | 1000 < very large

**Fact:** Jay

> Jay | T105 | Orleans | none | 75.99 | 16571.9 | 1 | 52 | 16571.25 | 9 | 1.7735 | Small < 100

**Fact:** Districts that run no school

> Do not operate a school, tuition all students grades K-12 | 4 | 3 | 0 | 0 | 7

**Fact:** Districts that run an elementary school and pay high school tuition

> Operate elementary school, tuition high school students | 0 | 11 | 4 | 2 | 17

### D7. FY27 Long-Term Weighted Average Daily Membership, October 22, 2026

- Type: agency document; primary
- Issued by: Vermont Agency of Education
- URL: https://education.vermont.gov/document/fy27-long-term-weighted-average-daily-membership
- Accessed: 2027-01-01
- File: source-text/d-aoe-ltwadm.txt

**Fact:** Columns

> SU/SD | SU/SD Name | LEA | LEA Name | 2 Year Average ADM | Grade Levels | Economically Disadvantaged + English Language Learners | Sparsity | Small Schools | LTWADM (Long-Term Weighted ADM)

**Fact:** Statewide

> Totals: | 81113.93 | 11623.74 | 42795.69 | 4414.44 | 1413.97 | 141361.77

**Fact:** Burlington

> SU015 | BURLINGTON SD | T037 | Burlington | 3384.72 | 409.16 | 3115.52 | 0 | 0 | 6909.4

**Fact:** Winooski

> SU017 | WINOOSKI SD | T249 | Winooski ID | 784.91 | 77.1 | 1295.35 | 0 | 0 | 2157.36

**Fact:** Georgia

> SU022 | FRANKLIN WEST SU | T079 | Georgia | 829.34 | 99.95 | 234.13 | 0 | 0 | 1163.42

**Fact:** Stratton (parts suppressed by the agency)

> SU046 | WINDHAM CENTRAL SU | T200 | Stratton | 41.71 | Suppressed | Suppressed | Suppressed | 0 | 63.88

**Fact:** Mountain Views

> SU051 | MOUNTAIN VIEWS SU | U076 | Mountain Views USD | 910.64 | 107.4 | 261.33 | 136.6 | 70.98 | 1486.95

### D8. FY 2027 Announced Tuition Data Table, February 17, 2026

- Type: agency document; primary
- Issued by: Vermont Agency of Education
- URL: https://education.vermont.gov/documents/edu-fy27-announced-tuition-data-table
- Accessed: 2027-01-01
- File: source-text/d-aoe-tuition.txt

**Fact:** Average for union schools, elementary then secondary, before rounding

> Average Announced Tuition of Union Schools: | 20285.7059 | 22603.4375

**Fact:** Burr and Burton Academy

> 2027 | PA002 | BURR AND BURTON ACADEMY | PA002 | P | BURR AND BURTON ACADEMY | 9-12 | 0 | 0 | 0 | 23050 | 0

**Fact:** St. Johnsbury Academy

> 2027 | PA004 | ST JOHNSBURY ACADEMY | PA004 | P | ST JOHNSBURY ACADEMY | 9-12 | 0 | 0 | 0 | 25635 | 25635

**Fact:** Fairfax, secondary

> 2027 | SU022 | FRANKLIN WEST SU | T071 | T | FAIRFAX | PK-12 | 15950 | 17000 | 17000 | 20000 | 0

**Fact:** Colchester, secondary

> 2027 | SU007 | COLCHESTER SD | T050 | T | COLCHESTER | PK-12 | 0 | 18100 | 18100 | 25500 | 0

### D9. Tuition Rates

- Type: agency document; primary
- Issued by: Vermont Agency of Education
- URL: https://education.vermont.gov/accountability-data/financial-reports/tuition-rates
- Accessed: 2027-01-01
- File: source-text/d-aoe-tuition-page.txt

**Fact:** Who pays tuition and how much

> Vermont school districts that do not operate schools for some or all of the grades K through 12, nor belong to union school districts for those grades are required to pay tuition to other public or approved independent schools for students in the grades indicated. Vermont law requires these school districts to pay full tuition to public schools and tuition up to the Average Announced Tuition for Union Schools to approved independent schools.

### D10. Excess Spending Threshold

- Type: agency document; primary
- Issued by: Vermont Agency of Education
- URL: https://education.vermont.gov/accountability-data/financial-reports/excess-spending-threshold
- Accessed: 2027-01-01
- File: source-text/d-aoe-excess.txt

**Fact:** Exemption

> The single exemption for excess spending is districts with voter-approved bonds, approved before July 1, 2024. The amount of principal and interest payments for the voter-approved bonds shall not be included in education spending for purposes of excess spending calculations.

### D11. Education Transformation (Act 73 and Act 170)

- Type: agency document; primary
- Issued by: Vermont Agency of Education
- URL: https://education.vermont.gov/schools/school-governance/education-transformation
- Accessed: 2027-01-01
- File: source-text/d-aoe-transformation.txt

**Fact:** Not in effect

> Under Act 170, the funding formula will now take effect for the 2029-2030 school year, but only if certain conditions are met.

**Fact:** Conditions

> Before implementation can occur, the General Assembly must receive the foundation formula report required under Act 73 and the facilitator report required under Act 170. The General Assembly must also enact legislation addressing the following areas:
> Career and technical education (CTE)
> Special education funding
> Sparsity measures
> Empirically supported secondary student weighting
> Geographic cost differences
> Implementation of a prekindergarten funding mechanism
> Measures for satisfying legacy collective bargaining agreements and capital indebtedness held by school districts

**Fact:** If the formula is not enacted

> if a foundation formula is not enacted, the excess spending threshold will remain in effect according to the following schedule:
> Fiscal Year 2027: 118%
> Fiscal Year 2028: 115.5%
> Fiscal Year 2029: 114.5%
> Fiscal Year 2030: 113.5%
> Fiscal Year 2031: 113%
> Fiscal Year 2032 and thereafter: 112.5%

**Fact:** Merger votes

> The voters of each school district identified as “necessary” or “advisable” to a proposed unified union school district will vote on the merger on March 7, 2028.

**Fact:** Independent schools

> Although the new eligibility criteria took effect on July 1, 2025, they do not affect students who were already receiving publicly funded tuition.
> Any student who received publicly funded tuition at an approved independent school during the 2024-2025 school year will remain eligible to continue receiving publicly funded tuition until graduation, even if the school no longer meets the new criteria.
> This protection also applies to students accepted for enrollment for the 2025-2026 school year before July 1, 2025.

**Fact:** Eligible schools (the agency lists 18)

> List of Non-Therapeutic Independent Schools Eligible to Receive Public Tuition
> Thaddeus Stevens School
> Maple Street School
> Killington Mountain School
> Burke Mountain Academy
> Thetford Academy
> Stratton Mountain School
> Expeditionary School of Black River
> Southshire Community School
> Riverside School
> Burr & Burton Academy
> St. Johnsbury Academy
> Mountain School at Winhall
> Long Trail School
> East Burke School
> Sharon Academy
> Lyndon Institute
> Village School of North Bennington
> Okemo Mountain School

**Fact:** Exceptions

> The new eligibility criteria do not apply to therapeutic schools, public schools located in another state, or independent schools that meet education quality standards.

**Fact:** School construction

> The General Assembly has not yet selected a funding source or appropriated funding for the School Construction Aid Special Fund.

### D12. Act 11 of the 2018 Special Session, Education Fund revenue

- Type: public act; primary
- Issued by: Vermont General Assembly
- URL: https://legislature.vermont.gov/Documents/2018.1/Docs/ACTS/ACT011/ACT011%20As%20Enacted.pdf
- Accessed: 2027-01-01
- File: source-text/act011-2018ss.txt

**Fact:** Sec. H.8 ends the general fund transfer. These words are struck through in the act, and [Repealed.] is inserted (checked against the page image)

> (2) For each fiscal year, the amount of the general funds appropriated
> and transferred to the Education Fund shall be $305,900,000.00, to be
> increased annually beginning for fiscal year 2018

**Fact:** Meals and rooms tax, inserted

> (4) 25 percent of the revenues from the meals and rooms taxes imposed
> under 32 V.S.A. chapter 225;

**Fact:** Sales and use tax. The words Thirty-six percent of the are struck, which leaves all of it (checked against the page image)

> (6) Thirty-six percent of the revenues raised from the sales and use tax
> imposed by 32 V.S.A. chapter 233.; and

### D13. Act 164 of 2026, Sec. 8, appraisal level in a reappraisal year

- Type: public act; primary
- Issued by: Vermont General Assembly
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT164/ACT164%20As%20Enacted.pdf
- Accessed: 2027-01-01
- File: source-text/act164-2026.txt

**Fact:** Set at 100 percent after a townwide reappraisal (mixed text: the clause before 100 percent is struck)

> by its most recent equalized grand list value 100 percent, for purposes of
> determining education property tax rates.

### D14. Act 170 of 2026, Secs. 13, 13a and 82

- Type: public act; primary
- Issued by: Vermont General Assembly
- URL: https://legislature.vermont.gov/Documents/2026/Docs/ACTS/ACT170/ACT170%20As%20Enacted.pdf
- Accessed: 2027-01-01
- File: source-text/act170-2026.txt

**Fact:** Vote on March 7, 2028

> the
> voters of each school district that is identified as “necessary” or “advisable”
> shall vote whether to form the proposed unified union school district, in
> accordance with 16 V.S.A. § 710, on March 7, 2028.

**Fact:** Enactment by the legislature is required only for the later proposals of districts that have not merged by July 1, 2028 (Sec. 13a)

> (a) As used in this section, “eligible school district” means a school district
> that has not successfully merged with a neighboring school district on or
> before July 1, 2028, pursuant to Sec. 13 of this act.

**Fact:** One statewide homestead rate under the new formula

> subtracting the uniform homestead
> property tax rate for fiscal year 2030 were it calculated assuming no tax rate
> transition under this section from the homestead property tax rate for the
> school district in fiscal year 2029.

### D15. Boyd v. State, 2022 VT 12, added passage

- Type: court opinion; primary
- Issued by: Vermont Supreme Court
- URL: https://www.vtcourts.gov/sites/default/files/documents/op21-177.pdf
- Accessed: 2027-01-01
- File: source-text/c-boyd.txt

**Fact:** No link between the funding system and the school's shortcomings (¶ 25)

> The record reveals no clear link between the way the
> State currently funds public education and Twin Valley’s alleged deficiencies.
