# Colorado source packet

Built 2026-12-27 by three `source-researcher` runs (parts A, B, C) and the main session (part D). Edit this file directly; the part files have been deleted.

## Retrieval notes

- **Statutes and constitution:** the Office of Legislative Legal Services' 2026 files at olls.info/crs/ (posted October 2, 2026). The Legislature's page sends the public to LexisNexis, which was not used.
- **S.B. 26-023 final fiscal note (A17):** supplied by the owner, who opened it by hand on 2026-12-27, because leg.colorado.gov's robots.txt disallows its download path to automated clients. An earlier copy fetched by mistake was identical and has been deleted. The act itself is not quoted; the current statutes are.
- static.case.law disallows all agents in robots.txt. It was used for opinions under the owner's standing rule in `CLAUDE.md`. Its text has scanning errors: correct them against the sense before quoting on the page.
- Not used: www.cde.state.co.us (robots.txt), ed.cde.state.co.us, treasury, dpt and cdola.colorado.gov, law.justia.com, www.courtlistener.com, ij.org (refused), and www.sos.state.co.us (robots.txt). The simulator bars automated clients; the owner allowed it to be read in their own Chrome on 2026-12-28 (D10). Its old address, co-lcs.shinyapps.io, now leads to co-school-finance.shiny.coleg.gov.

## Cautions

1. **The 2026 statutes control.** The 2026 handbook (A27, B21, C10) describes FY 2025-26 and predates S.B. 26-023. It is out of date on the guarantee where the 2024 amount is lower, and on the total program reserve fund (B4).
2. **FY 2026-27 totals have three stages:** Long Bill $10,182,392,436 (A16); S.B. 26-023 $10,178,856,871 (A17, A20), the figure to use; December forecast about $10.126 billion (A21, D3), an expectation not yet enacted.
3. **State share by fund:** use the September memo (A15) and the December briefing (A20), which include H.B. 26-1359. The Long Bill table (A16, B42) does not.
4. **FY 2024-25 total:** $9,778,950,899 is the actual (A18, A20). $9,773,152,749 is the floor in statute (A5).
5. **Proposition NN's positive factor is outside total program** (B12, D1). Do not add it to total program or to a district's amount.
6. **Pause:** quote the statute (A1) and the forecast (A21) together. No source says a pause is in effect.
7. **1994 cost of living factor for FY 2026-27:** the statute's words (A5) and staff's description (D4) do not match. The act's own summary (D6) says the FY 2025-26 factor applies again under both formulas. Describe it that way, citing D6 and D4, and keep the statute's wording as an open question.
8. **Pueblo City is on the guarantee and Aspen is paid its 1994 amount:** worked out from D10 by `check-sim.py`, which applies the law's rule to both formula totals and gets the amount paid in all six districts.
9. **District levies and assessed values:** use D10 (FY 2026-27, June 2026 forecast). A26 and B47 are older estimates for FY 2024-25.
10. **Residential rate:** schools 7.05 percent (6.95 if statewide growth exceeds 5 percent); other local governments use lower rates (B16). The forecast's wording (B55) blurs this.
11. **Balancing report:** qualified revenue is $4,111,729,624, from its Table 3, not the figure in its text (B25).
12. **Kids Matter Account, FY 2026-27:** $212.3 million is the amount appropriated (A15); $235 million is forecast revenue (B55). They measure different things.
13. **Amendment 73 percentages** (B36) sum to 101. Do not use them.
14. **Courts:** see the cautions at the end of part C. Dwyer is 2015 CO 58. Lobato (2013) did not say funding is adequate. The 2015 voucher ruling was a plurality and was vacated.
15. **NCES local revenue** (B54) includes overrides and bond levies, so it is not the formula's local share.

## Verification

`check-quotes.mjs` was run on each part and on the joined packet.

# Part A: formula and current figures


Built 2026-12-27. Current law is quoted from the 2026 C.R.S. file. Figures carry the act, stage and fiscal year in each Fact line. Page-break lines and blank lines are dropped inside quotes; the words are otherwise as saved. Text extracted from PDF tables keeps each row on one line, without column rules.

### A1. C.R.S. 22-54-103.3, phase-in, 2025-26 through 2030-31

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-54-103.3 (1)-(6) and source note
- File: crs2026-title-22.txt

**Fact:** Department determines total program under this section for 2025-26 through 2030-31

> (1) (a) Notwithstanding any provision of law to the contrary, for the 2025-26 budget year through the 2030-31 budget year, the department of education shall determine each district's total program pursuant to this section. The district's total program is available to the district to fund the costs of providing public education, and, except as otherwise provided in section 22-54-105, the district has the discretion to determine the amounts and purposes for budgeting and expending its district total program money.

**Fact:** Both formulas are calculated

> (2) For the 2025-26 budget year through the 2030-31 budget year, the department of education shall calculate each district's total program pursuant to sections 22-54-103.5 and 22-54-104.

**Fact:** 2025-26: 15 percent, greater of 2024-25 total program

> (3) (a) (I) For the 2025-26 budget year, a district's total program is the greater of the district's total program determination for the 2024-25 budget year, or the amount calculated pursuant to section 22-54-104 plus an amount equal to fifteen percent of the difference between the district's total program calculation pursuant to section 22-54-103.5 and the district's total program calculation pursuant to section 22-54-104.
> (II) When determining a district's total program pursuant to subsection (3)(a)(I) of this section, if the district's total program calculation pursuant to section 22-54-103.5 is less than the district's total program calculation pursuant to section 22-54-104, then notwithstanding subsection (3)(a)(I) of this section, the district's total program is the greater of the district's total program determination for the 2024-25 budget year or the amount calculated pursuant to section 22-54-104.

**Fact:** 2026-27: greater of 2024-25 total program or 1994 amount plus 30 percent of the difference

> (b) (I) For the 2026-27 budget year, a district's total program is the greater of the district's total program determination for the 2024-25 budget year or the amount calculated pursuant to section 22-54-104 plus an amount equal to thirty percent of the difference between the district's total program calculation pursuant to section 22-54-103.5 and the district's total program calculation pursuant to section 22-54-104.

**Fact:** 2026-27 rule where the 2024 formula amount is lower (S.B. 26-023)

> (II) When determining a district's total program pursuant to subsection (3)(b)(I) of this section, if the district's total program calculation pursuant to section 22-54-103.5 is less than the district's total program calculation pursuant to section 22-54-104, then notwithstanding subsection (3)(b)(I) of this section, the district's total program is the greater of the district's total program determination for the 2024-25 budget year or the amount calculated pursuant to section 22-54-104.

**Fact:** 2027-28 through 2030-31: greater of 1994 amount plus one percent, or 45, 60, 75, 90 percent of the difference

> (c) For the 2027-28 budget year through the 2030-31 budget year, a district's total program is the greater of the district's total program calculation pursuant to section 22-54-104 plus one percent of the district's total program calculation pursuant to section 22-54-104, or:
> (I) For the 2027-28 budget year, the amount calculated pursuant to section 22-54-104 plus an amount equal to forty-five percent of the difference between the district's total program calculation pursuant to section 22-54-103.5 and the district's total program calculation pursuant to section 22-54-104;
> (II) For the 2028-29 budget year, the amount calculated pursuant to section 22-54-104 plus an amount equal to sixty percent of the difference between the district's total program calculation pursuant to section 22-54-103.5 and the district's total program calculation pursuant to section 22-54-104;
> (III) For the 2029-30 budget year, the amount calculated pursuant to section 22-54-104 plus an amount equal to seventy-five percent of the difference between the district's total program calculation pursuant to section 22-54-103.5 and the district's total program calculation pursuant to section 22-54-104; and
> (IV) For the 2030-31 budget year, the amount calculated pursuant to section 22-54-104 plus an amount equal to ninety percent of the difference between the district's total program calculation pursuant to section 22-54-103.5 and the district's total program calculation pursuant to section 22-54-104.

**Fact:** Joint Budget Committee monitoring and sustainability plan

> (4) For the 2024-25 budget year through the 2030-31 budget year, the joint budget committee shall monitor the fiscal impact of the district total program determinations pursuant to this section and the fiscal impact of the transition to the total program formula pursuant to section 22-54-103.5. At a minimum, the joint budget committee shall consider immediate and forecasted economic conditions, the impact or trend of the statewide total local share of total program funding, the impact or trend of the state education fund, and any other data-driven considerations necessary to ensure the sustainable transition to and implementation of a new total program formula. The joint budget committee and the general assembly may take action necessary to ensure the sustainable transition to and implementation of a new total program formula. On or after January 1, 2025, when the department of education makes mid-year adjustments, the joint budget committee shall develop a sustainability plan that makes findings and recommendations regarding how the general assembly can fully fund total program determinations pursuant to sections 22-54-103.3 and 22-54-103.5. On or after January 1, 2026, and on or after January 1 each year thereafter, when the department of education makes mid-year adjustments, the joint budget committee shall review the sustainability plan and update it as necessary.

**Fact:** Definitions of assessment year, inflation, non-assessment year

> (5) (a) As used in this subsection (5), unless the context otherwise requires:
> (I) "Assessment year" means a budget year when the latter half of the budget year occurs during an even-numbered calendar year.
> (II) "Inflation" means, for any budget year, the annual percentage change in the United States department of labor statistics consumer price index for Denver-Boulder, or its applicable successor index, for all items paid by all urban consumers for the calendar year before the applicable budget year.
> (III) "Non-assessment year" means a budget year when the latter half of the budget year occurs during an odd-numbered calendar year.

**Fact:** If a condition occurs, the calculation of that year continues for later years

> (b) (I) Notwithstanding any provision of this article 54, for the 2024-25 budget year through the 2030-31 budget year, if the joint budget committee determines that any one of the conditions described in subsection (5)(c) of this section occurred:
> (A) For the next budget year, and for each budget year thereafter, the department of education shall calculate and determine each district's total program pursuant to the calculation and determination required for the budget year when the condition described in subsection (5)(c) of this section occurred; and
> (B) The joint budget committee shall promptly notify the speaker of the house of representatives; the president of the senate; the minority leaders of the house of representatives and the senate; the education committees of the house of representatives and the senate, or any successor committees; and the commissioner of the department of education that the condition described in subsection (5)(c) of this section occurred, and that each district's total program will be calculated and determined pursuant to subsection (5)(b)(I) of this section for the next budget year, and for each budget year thereafter.
> (II) Notwithstanding any provision of this article 54, during the 2024-25 budget year, if the joint budget committee determines that any one of the conditions described in subsection (5)(c) of this section occurred, for the 2025-26 budget year, the department of education shall calculate and determine each district's total program pursuant to the calculation and determination required pursuant to section 22-54-104.

**Fact:** The three conditions

> (c) (I) The requirements described in subsection (5)(b) of this section are initiated if:
> (A) In an assessment year, the percent change in the statewide total local share of total program funding for the current budget year to the statewide total local share of the total program funding for the prior budget year is an amount that is less than inflation minus two percent;
> (B) In a non-assessment year, the statewide total local share of total program funding for the current budget year compared to the statewide total local share of the total program funding for the prior budget year is an amount that decreased by two percent or more; or
> (C) In either an assessment year or a non-assessment year, the March revenue forecast relied on by the general assembly in setting the budget for the next state fiscal year estimates that the income tax deposit to the state education fund, as required pursuant to section 17 of article IX of the state constitution, will decrease by five percent or more in either the current budget year or the next budget year. If the joint budget committee determines based on forecast estimates, as described in this subsection (5)(c)(I)(C), that the income tax deposit to the state education fund will decrease by five percent or more in either the current budget year or the next budget year as a result of a correction to an error in the total amount of state education fund revenues deposited as set forth in section 22-55-103 (2), then this subsection (5)(c)(I)(C) does not initiate the requirements of subsection (5)(b) of this section.

**Fact:** Conditions are also met when a December forecast or a fiscal note estimates they will occur

> (II) The requirements described in subsection (5)(b) of this section are initiated if any of the following estimate that the conditions described in subsection (5)(c)(I)(A) or (5)(c)(I)(B) of this section will occur:
> (A) Information concerning local share of total program funding relevant to this article 54 contained in a December revenue forecast prepared by the legislative council staff;
> (B) Information contained in the final fiscal note prepared by the legislative council staff concerning the estimated impact of an act of the general assembly that becomes law that reduces property taxes; or
> (C) Information contained in the fiscal impact statement in the ballot information booklet prepared by the director of research of the legislative council of the general assembly pursuant to section 1-40-124.5, concerning the estimated impact of an initiative or referred measure that is approved by the people and becomes law upon official declaration of the vote by the governor, that reduces property taxes.

**Fact:** Section repeal

> (6) This section is repealed, effective July 1, 2032.

**Fact:** Source note

> Source: L. 2024: Entire section added, (HB 24-1448), ch. 236, p. 1494, § 6, effective May 23. L. 2025: (1)(a), (1)(c), (2), (3), (4), IP(5)(b)(I), (5)(c)(I)(C), and (6) amended, (HB 25-1320), ch. 236, p. 1160, § 13, effective May 23. L. 2026: (3)(a) amended, (HB 26-1174), ch. 18, p. 87, § 3, effective March 26; (3)(b) amended, (SB 26-023), ch. 181, p. 1055, § 16, effective May 28.

### A2. C.R.S. 22-54-103.5, the 2024 formula

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-54-103.5 (1)-(14) and source note
- File: crs2026-title-22.txt

**Fact:** For 2031-32 on, this formula alone applies

> (1) (a) For the 2031-32 budget year and each budget year thereafter, the department of education shall use this section to determine each district's total program. The district's total program is available to the district to fund the costs of providing public education, and, except as otherwise provided in section 22-54-105, the district has the discretion to determine the amounts and purposes for budgeting and expending its district total program money.

**Fact:** For 2025-26 through 2030-31 it is calculated for use in the phase-in

> (c) (I) Notwithstanding any provision of law to the contrary, for the 2025-26 budget year through the 2030-31 budget year, the department of education shall calculate each district's total program pursuant to this section for the purpose of determining each district's total program pursuant to section 22-54-103.3. The district's total program is available to the district to fund the costs of providing public education, and, except as otherwise provided in section 22-54-105, the district has the discretion to determine the amounts and purposes for budgeting and expending its district total program money.

**Fact:** Formula parts

> (2) District total program formula. A district's total program is:
> District foundation funding
> + District at-risk funding
> + District English language learner funding
> + District special education funding
> + District cost of living factor funding
> + District locale factor funding
> + District size factor funding
> + District extended high school funding
> + District online funding.

**Fact:** Statewide base per pupil funding, 2025-26

> (3) Statewide base per pupil funding.
> (a) (I) For the 2025-26 budget year, the statewide base per pupil funding is eight thousand six hundred ninety-one dollars and eighty cents ($8,691.80), which is an amount equal to eight thousand four hundred ninety-six dollars and thirty-eight cents ($8,496.38), supplemented by one hundred ninety-five dollars and forty-two cents ($195.42) to account for inflation.

**Fact:** Statewide base per pupil funding, 2026-27

> (b) (I) For the 2026-27 budget year, the statewide base per pupil funding is eight thousand nine hundred dollars and forty cents ($8,900.40), which is an amount equal to eight thousand six hundred ninety-one dollars and eighty cents ($8,691.80), supplemented by two hundred eight dollars and sixty cents ($208.60) to account for inflation.

**Fact:** Funded pupil count, 2026-27: current year or two- or three-year average, plus online, supplemental kindergarten and extended high school

> (4) Funded pupil count. Funded pupil count is:
> (a) Repealed.
> (b) (I) For the 2026-27 budget year, and each budget year thereafter, the district's online pupil enrollment for the applicable budget year plus the district's supplemental kindergarten enrollment for the applicable budget year plus the district's extended high school pupil enrollment for the applicable budget year plus the greater of:
> (A) The district's pupil enrollment for the applicable budget year;
> (B) The average of the district's pupil enrollment for the applicable budget year and the district's pupil enrollment for the immediately preceding budget year; or
> (C) The average of the district's pupil enrollment for the applicable budget year and the district's pupil enrollment for the two immediately preceding budget years.

**Fact:** Minimum funded pupil count under the 2024 formula is 60

> (B) Notwithstanding any provision of this subsection (4)(b) to the contrary, for the purposes of this subsection (4)(b), if a district's funded pupil count calculated pursuant to this subsection (4)(b) for a budget year is fewer than sixty students, the district's funded pupil count for the budget year is sixty students.

**Fact:** Smoothing replaces averaging once the phase-in reaches 45 percent with the one percent guarantee (2027-28 on as scheduled)

> (d.5) (I) Notwithstanding subsection (4)(b) of this section, for a budget year when total program is the greater of the district's total program calculation pursuant to section 22-54-104 plus one percent of the district's total program calculation pursuant to section 22-54-104 or the amount calculated pursuant to section 22-54-104 plus an amount equal to at least forty-five percent of the difference between the district's total program calculation pursuant to section 22-54-103.5 and the district's total program calculation pursuant to section 22-54-104, and for each budget year thereafter, the district's online pupil enrollment for the applicable budget year plus the district's supplemental kindergarten enrollment for the applicable budget year plus the district's extended high school pupil enrollment for the applicable budget year plus the greater of:
> (A) The district's pupil enrollment for the applicable budget year;
> (B) An amount equal to fifty percent of the district's pupil enrollment for the applicable budget year plus an amount equal to thirty percent of the district's pupil enrollment for the immediately preceding budget year plus an amount equal to twenty percent of the district's pupil enrollment for the budget year that is two years immediately preceding the applicable budget year; or
> (C) An amount equal to ninety-seven percent of the district's pupil enrollment for the immediately preceding budget year.

**Fact:** Foundation funding

> (5) District foundation funding. A district's foundation funding is:
> (Statewide base per pupil funding x (District funded pupil count - District extended high school pupil enrollment - District online pupil enrollment)).

**Fact:** At-risk funding: 25 percent weight

> (6) District at-risk funding.
> (a) A district's at-risk funding is:
> (Statewide base per pupil funding x Twenty-five percent) x District at-risk pupil enrollment.

**Fact:** At-risk concentration: 32 percent weight

> (b) Notwithstanding subsection (6)(a) of this section, if a district's funded pupil count is less than seven thousand pupils and the district percentage of at-risk pupils is seventy percent or greater, the district's at-risk funding is:
> (Statewide base per pupil funding x Thirty-two percent) x District at-risk pupil enrollment.

**Fact:** English language learner funding

> (7) District English language learner funding. A district's English language learner funding is:
> (Statewide base per pupil funding x Twenty-five percent) x District English language learner pupil enrollment.

**Fact:** Extended high school funding and ASCENT and TREP rates

> (8) District extended high school funding.
> (a) A district's extended high school funding is:
> (District extended high school pupil enrollment x $10,480, or an amount determined pursuant to subsection (8)(b) of this section).
> (b) The dollar amount in subsection (8)(a) of this section must increase by the same percentage that the statewide base per pupil funding for the applicable budget year is increased. The amount must be rounded to the nearest dollar.
> (c) (I) Notwithstanding subsections (8)(a) and (8)(b) of this section, for the 2025-26 budget year, the dollar amount that is multiplied by the number of full-time equivalent students included in the district's high school pupil enrollment who are the district's ASCENT program participants is seven thousand one hundred four dollars ($7,104).
> (II) This subsection (8)(c) is repealed, effective July 1, 2028.
> (d) (I) Notwithstanding subsections (8)(a) and (8)(b) of this section, for the 2026-27 budget year, the dollar amount that is multiplied by the number of full-time equivalent students included in the district's high school pupil enrollment who are the district's TREP program participants is seven thousand one hundred four dollars ($7,104).
> (II) This subsection (8)(d) is repealed, effective July 1, 2027.

**Fact:** Online funding

> (9) District online funding.
> (a) A district's online funding is:
> (District online pupil enrollment x $9,588, or an amount determined pursuant to subsection (9)(b) of this section).
> (b) The dollar amount in subsection (9)(a) of this section must increase by the same percentage that the statewide base per pupil funding for that budget year is increased. The amount must be rounded to the nearest dollar.

**Fact:** Special education funding (inside total program)

> (10) District special education pupil funding. A district's special education pupil funding is:
> (Statewide base per pupil funding x Twenty-five percent) x District special education pupil enrollment.

**Fact:** Cost of living funding and 23 percent cap

> (11) District cost of living factor funding - rules.
> (a) A district's cost of living factor funding is:
> (Statewide base per pupil funding x (District funded pupil count - District extended high school pupil enrollment - District online pupil enrollment) x District cost of living factor).
> (b) (I) A district's cost of living factor is determined pursuant to subsection (11)(c) of this section; except that, notwithstanding this subsection (11) to the contrary, a district's cost of living factor must not exceed twenty-three percent.
> (II) The cost of living factor allowed for each district pursuant to this subsection (11) reflects the differences in the costs of housing, goods, and services among regions in which districts are located. The factor does not reflect any annual increase in the costs of housing, goods, and services caused by inflation.

**Fact:** Cost of living factor: 2025-26 and 2026-27 use the 2023 analysis; 2027-28 the 2025 analysis; then every two years

> (c) (I) For the 2025-26 and 2026-27 budget years, a district's cost of living factor is the district's cost of living amount identified in the 2023 cost of living analysis adjusted for labor pool areas, divided by the minimum cost of living amount for a district identified in the 2023 cost of living analysis adjusted for labor pool areas, minus one.
> (II) For the 2027-28 budget year, a district's cost of living factor is the district's cost of living amount identified in the 2025 cost of living analysis adjusted for labor pool areas, divided by the minimum cost of living amount for a district identified in the 2025 cost of living analysis adjusted for labor pool areas, minus one.
> (III) For every two-year budget year period thereafter, a district's cost of living factor is the district's cost of living amount, identified in the biennial cost of living analysis adjusted for labor pool areas, divided by the minimum cost of living amount for a district identified in the most recent cost of living analysis adjusted for labor pool areas, minus one.

**Fact:** Certification of factors

> (IV) The cost of living factor for each district must be certified to the department of education by legislative council staff for each two-year period thereafter based upon a new cost of living analysis. Legislative council staff shall complete its cost of living analysis no later than January 1 of the applicable year. The certification must be made by the department of education no later than January 31 of the applicable year and is effective for the budget year beginning on July 1 of that year and the budget year thereafter. For each district, the department of education shall send to each school district the school district's cost of living factor no later than fourteen days after the certification.

**Fact:** Locale factor: formula, all twelve categories, and the $100,000

> (12) District locale factor funding.
> (a) A district's locale factor funding is:
> (Statewide base per pupil funding x (District funded pupil count - District extended high school pupil enrollment - District online pupil enrollment) x District locale factor).
> (b) A district's locale factor is:
> (I) Twenty-five percent, if the district is classified as rural remote;
> (II) Twenty percent, if the district is classified as rural distant;
> (III) Fifteen percent, if the district is classified as rural fringe;
> (IV) Ten percent, if the district is classified as town remote;
> (V) Five percent, if the district is classified as town distant;
> (VI) Two and one-half percent, if the district is classified as town fringe;
> (VII) Zero percent, if the district is classified as suburban small;
> (VIII) Zero percent, if the district is classified as suburban midsize;
> (IX) Zero percent, if the district is classified as suburban large;
> (X) Zero percent, if the district is classified as city small;
> (XI) Zero percent, if the district is classified as city midsize; or
> (XII) Zero percent, if the district is classified as city large.
> (c) Notwithstanding subsection (12)(a) of this section, if a district is classified as rural remote or town remote, the district's locale factor funding is the amount determined pursuant to subsection (12)(a) of this section plus one hundred thousand dollars.

**Fact:** Which locale classification is used

> (d) A district's classification, as described pursuant to subsection (12)(b) or (12)(c) of this section, is determined by the national center for education statistics in the institute of education sciences of the United States department of education's latest classification criteria or the classification criteria issued immediately prior to the latest classification criteria, whichever is the greater percentage.

**Fact:** Districts without a classification; multi-district online pupils

> (e) (I) Notwithstanding subsection (12)(d) of this section, if a district does not align with a classification issued by the national center for education statistics, the department of education shall designate the district's locale factor based on considerations that align it with a similarly situated district that has a classification issued by the national center for education statistics. If the department of education is required to designate the district's locale factor pursuant to this subsection (12)(e), the department of education shall consult with legislative counsel staff concerning the adjustment for any information necessary to make an appropriate designation.
> (II) For purposes of this subsection (12)(e), the department may exclude from the district's funded pupil count that is used to determine a district's locale factor pursuant to subsection (12)(b) of this section the number of pupils on the pupil enrollment count day within the applicable budget year enrolled in, attending, and actively participating in a multi-district online school, as defined in section 22-30.7-102, created pursuant to article 30.7 of this title 22.

**Fact:** Size factor: formula and every enrollment band

> (13) District size factor funding.
> (a) A district's size factor funding is:
> (Statewide base per pupil funding x (District funded pupil count - District extended high school pupil enrollment - District online pupil enrollment) x District size factor).
> (b) A district's size factor is:
> (I) If the district's funded pupil count is less than two hundred seventy-six:
> 0.5457 + (0.00376159 x The difference between the funded pupil count and two hundred seventy-six).
> (II) If the district's funded pupil count is two hundred seventy-six or more but less than four hundred fifty-nine:
> 0.2385 + (0.00167869 x The difference between the funded pupil count and four hundred fifty-nine).
> (III) If the district's funded pupil count is four hundred fifty-nine or more but less than one thousand twenty-seven:
> 0.1215 + (0.00020599 x The difference between the funded pupil count and one thousand twenty-seven).
> (IV) If the district's funded pupil count is one thousand twenty-seven or more but less than two thousand two hundred ninety-three:
> 0.0533 + (0.00005387 x The difference between the funded pupil count and two thousand two hundred ninety-three).
> (V) If the district's funded pupil count is two thousand two hundred ninety-three or more but less than three thousand five hundred:
> 0.0368 + (0.00001367 x The difference between the funded pupil count and three thousand five hundred).
> (VI) If the district's funded pupil count is three thousand five hundred or more but less than six thousand five hundred:
> 0.0297 + (0.00000473 x The difference between the funded pupil count and six thousand five hundred).
> (VII) If the district's funded pupil count is six thousand five hundred or more:
> 0.00.

**Fact:** Multi-district online pupils are left out of the count for the size bands

> (b.5) For purposes of subsection (13)(b)(I) through (13)(b)(VI) of this section, a district's funded pupil count does not include the number of pupils, on the pupil enrollment count day within the applicable budget year, the number of pupils enrolled in, attending, and actively participating in a multi-district online school, as defined in section 22-30.7-102, created pursuant to article 30.7 of this title 22.

**Fact:** 2025-26 statewide total program floor

> (14) Total program funding.
> (a) (I) For the 2025-26 budget year, the department of education and the staff of the legislative council shall determine, based on budget projections, the amount to ensure that for the 2025-26 budget year, the sum of total program funding for all districts, including funding for institute charter schools, is at least nine billion nine hundred ninety-eight million fifty-eight thousand sixty-three dollars ($9,998,058,063); except that the department of education and the staff of the legislative council shall make mid-year revisions to replace projections with actual figures, including actual pupil enrollment, assessed valuations, and specific ownership tax revenue from the prior year to determine any necessary changes in the amount to maintain total program funding for the applicable budget year.

**Fact:** 2026-27 statewide total program floor, with mid-year revisions

> (b) (I) For the 2026-27 budget year, the department of education and the staff of the legislative council shall determine, based on budget projections, the amount to ensure that for the 2026-27 budget year, the sum of total program funding for all districts, including funding for institute charter schools, is at least ten billion one hundred seventy-eight million eight hundred fifty-six thousand eight hundred seventy-one dollars ($10,178,856,871); except that the department of education and the staff of the legislative council shall make mid-year revisions to replace projections with actual figures, including actual pupil enrollment, assessed valuations, and specific ownership tax revenue from the prior year to determine any necessary changes in the amount to maintain total program funding for the applicable budget year.

**Fact:** Source note

> Source: L. 2024: Entire section added, (HB 24-1448), ch. 236, p. 1498, § 7, effective May 23. L. 2025: (1)(a), (1)(c)(I), (1)(c)(III), (4), (12)(d), and (12)(e) amended and (3), (13)(b.5), and (14) added, (HB 25-1320), ch. 236, pp. 1163, 1169, §§ 14, 16, effective May 23; (8)(a) amended and (8)(c) added, (SB 25-315), ch. 237, p. 1195, § 15, effective May 23. L. 2026: (14)(a)(I) amended, (HB 26-1174), ch. 18, p. 86, § 2, effective March 26; (3)(b), (4)(a)(VII), (4)(d)(VI), (4)(d.5), and (14)(b) added, (4)(c) repealed, and (11)(c)(I), (11)(c)(II), and (11)(c)(IV) amended, (SB 26-023), ch. 181, pp. 1038, 1041, §§ 1, 2, effective May 28; (8)(d) added, (HB 26-1357), ch. 392, p. 2461, § 2, effective June 4.

### A3. C.R.S. 22-54-103, definitions (pupil counts)

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-54-103 (1.5), (5.2), (5.5), (5.7), (6.5), (8.3), (8.5), (10), (10.5), (10.7), (10.8), (12), (14), (15)
- File: crs2026-title-22.txt

**Fact:** At-risk pupils: free or reduced-price lunch count, or district percentage in grades 1-8 applied to all pupils, whichever is greater

> (1.5) (a) "At-risk pupils" means:
> (I) to (V) Repealed.
> (VI) For the 2021-22 budget year and budget years thereafter, the greater of:
> (A) The number of district pupils eligible for free or reduced-price lunch; or
> (B) The number of pupils calculated in accordance with the following formula:

**Fact:** The formula line and definitions behind it

> District percentage of pupils eligible for free or reduced-price lunch x District pupil enrollment.
> (b) Repealed.
> (c) For purposes of subsection (1.5)(a)(VI) of this section:
> (I) "District percentage of pupils eligible for free or reduced-price lunch" means the district pupils eligible for free or reduced-price lunch in grades one through eight divided by the district pupil enrollment in grades one through eight.
> (II) (A) Repealed.
> (B) "District pupil enrollment" means, for the 2023-24 budget year and each budget year thereafter, the pupil enrollment of the district, as determined in accordance with subsection (10) of this section.
> (III) "District pupils eligible for free or reduced-price lunch" means the number of pupils included in the district pupil enrollment who are eligible for free or reduced-price lunch pursuant to the provisions of the federal "Richard B. Russell National School Lunch Act", 42 U.S.C. sec. 1751 et seq.

**Fact:** Eligibility may be shown by any means, including direct certification through Medicaid

> (e) For purposes of this subsection (1.5), a pupil's eligibility for free or reduced-price lunch may be demonstrated by any means, including identification through an application for free or reduced-price lunch pursuant to the federal "Richard B. Russell National School Lunch Act", 42 U.S.C. sec. 1751 et seq. or Colorado's participation in the demonstration project operated pursuant to 42 U.S.C. sec. 1758 (b)(15) for direct certification for children receiving benefits through medicaid.

**Fact:** Extended high school pupils (version in effect until July 1, 2027)

> (5.2) [Editor's note: This version of subsection (5.2) is effective until July 1, 2027.] "District extended high school pupil enrollment" means the number of pupils, on the pupil enrollment count day within the applicable budget year, who are concurrently enrolled in a postsecondary course, including an academic course or a career and technical education course, as a participant in the TREP program and the number of pupils, on the pupil enrollment count day within the applicable budget year, who are enrolled in grade thirteen or fourteen in a p-tech school. A pupil enrolled in a p-tech school pursuant to article 35.3 of this title 22 must be included in the district extended high school pupil enrollment as a full-time student. A TREP program participant who is enrolled in at least twelve credit hours of postsecondary courses, including academic courses and career and technical education courses, as of the pupil enrollment count day of the applicable budget year must be included in the district extended high school pupil enrollment as a full-time pupil. A TREP program participant who is enrolled in less than twelve credit hours of postsecondary courses, including academic courses and career and technical education courses, as of the pupil enrollment count day of the applicable budget year must be included in the district extended high school pupil enrollment as a part-time pupil.

**Fact:** District percentage of at-risk pupils

> (b) "District percentage of at-risk pupils" means, for the 2023-24 budget year and each budget year thereafter, the number of at-risk pupils in the district, as determined in accordance with subsection (1.5) of this section, divided by the pupil enrollment of the district, as determined in accordance with subsection (10) of this section.

**Fact:** English language learner pupils

> (6.5) "English language learner pupils" means the number of district pupils who are English language learners, as defined in section 22-24-103 (4), and for whom the district receives funding for the applicable budget year pursuant to section 22-24-104 (3)(b)(I).

**Fact:** Large rural district

> (8.3) "Large rural district" means a district that the department of education determines is a rural district, based on the geographic size of the district and the distance of the district from the nearest large, urbanized area, and that has a funded pupil count of at least one thousand but fewer than six thousand five hundred pupils in kindergarten through twelfth grade.

**Fact:** Online pupil enrollment

> (8.5) (a) "Online pupil enrollment" means:
> (I) (Deleted by amendment, L. 2009, (SB 09-292), ch. 369, p. 1964, § 64, effective August 5, 2009.)
> (II) The number of pupils, on the pupil enrollment count day within the applicable budget year, enrolled in, attending, and actively participating in a multi-district online school, as defined in section 22-30.7-102 (6), created pursuant to article 30.7 of this title 22.

**Fact:** Pupil enrollment and the October count

> (10) (a) (I) "Pupil enrollment" means the number of pupils enrolled on the pupil enrollment count day within the applicable budget year, as evidenced by the actual attendance of such pupils prior to said date, except as otherwise provided in subsections (10)(a)(II) and (10)(h) of this section, plus the number of pupils expelled prior to the pupil enrollment count day within the applicable budget year who are receiving educational services pursuant to section 22-33-203 as of the pupil enrollment count day of the applicable budget year.

**Fact:** Kindergarten counted as full-time

> (b) (I) A pupil who is enrolled in a kindergarten educational program pursuant to section 22-32-119 is counted as a full-time pupil, except as otherwise provided in subsection (10)(e.5)(I) of this section. A district shall count and receive funding only for pupils enrolled in a kindergarten educational program who are:
> (A) Five years old as of October 1 of the applicable budget year; or
> (B) Four years old as of October 1 of the applicable budget year and who have been identified by an administrative unit to be highly advanced gifted children for whom early access to kindergarten is appropriate, as provided in section 22-20-204.5.

**Fact:** Count day

> (10.5) (a) "Pupil enrollment count day" means October 1 of each year; except that:

**Fact:** Small rural district

> (10.7) "Small rural district" means a district that the department of education determines is a rural district, based on the geographic size of the district and the distance of the district from the nearest large, urbanized area, and that has a funded pupil count of fewer than one thousand pupils in kindergarten through twelfth grade.

**Fact:** Special education pupils

> (10.8) "Special education pupils" means the number of district pupils who are children with disabilities, as defined in section 22-20-103 (5).

**Fact:** State average per pupil revenues and statewide at-risk percentage

> (12) "State average per pupil revenues" means the total program of all districts for any budget year divided by the total funded pupil count of all districts for said budget year.

**Fact:** Statewide average percentage of at-risk pupils

> (14) "Statewide average percentage of at-risk pupils" means the total number of at-risk pupils in all districts, as determined in accordance with subsection (1.5) of this section, divided by the pupil enrollment of all districts, as determined in accordance with subsection (10) of this section.

**Fact:** Supplemental kindergarten enrollment (half-day pupils; full-day factor 0.58)

> (15) "Supplemental kindergarten enrollment" means the number calculated by subtracting five-tenths from the full-day kindergarten factor for the applicable budget year and then multiplying that number by the number of pupils in the district who are enrolled part-time in a kindergarten educational program for the applicable budget year. For the purposes of this subsection (15), the full-day kindergarten factor is fifty-eight hundredths of a full-day pupil.

### A4. C.R.S. 22-54-104.6, at-risk measure

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-54-104.6 (1), (1.5) and source note
- File: crs2026-title-22.txt

**Fact:** Intent to improve the at-risk measure

> (b) Therefore, it is the intent of the general assembly to continuously improve the construction and implementation of the at-risk measure for use in the state's public school funding formula.

**Fact:** Census block group data collection; no new weighted measure is in the section

> (1.5) (a) In order to account for students who are at risk of below-average academic performance and education outcomes because of socioeconomic disadvantages or poverty, but who may not qualify for free or reduced-price lunch, the department of education shall collect data necessary to identify individual student census block groups.
> (b) Notwithstanding subsection (1.5)(a) of this section, the state board may promulgate rules that direct the department of education to suspend the collection of data pursuant to subsection (1.5)(a) of this section, if the collected data indicates that the student population identified in subsection (1.5)(a) of this section is substantially similar to the at-risk student population that is identified through free and reduced-price lunch and direct certification. The state board may also promulgate rules that direct the department of education to re-start the collection of data pursuant to subsection (1.5)(a) of this section, after a suspension of data collection.

**Fact:** Former subsections repealed

> (2) to (12) Repealed.

**Fact:** Source note and editor's note

> Source: L. 2022: Entire section added, (HB 22-1202), ch. 150, p. 960, § 1, effective May 3. L. 2023: IP(3), (4), (10)(b), and (12) amended and (11.3), (11.5), and (11.7) added (SB 23-287), ch. 189, p. 927, § 13, effective May 15. L. 2024: IP(3) amended, (SB 24-188), ch. 235, p. 1473, § 6, effective May 23. L. 2025: IP(1)(a), (1)(b), and (12) amended and (1.5) added, (HB 25-1320), ch. 236, p. 1170, § 18, effective May 23. L. 2026: (12) repealed, (SB 26-169), ch. 311, p. 1802, § 19, effective August 12.
> Editor's note: Subsection (12) provided for the repeal of subsections (2) to (11.7), effective July 1, 2025. (See L. 2025, p. 1170.)

### A5. C.R.S. 22-54-104, the 1994 formula

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-54-104 (1), (2), (3), (3.5), (4), (4.3), (4.5), (4.7), (4.9), (5), (7)
- File: crs2026-title-22.txt

**Fact:** Calculated for 2025-26 through 2030-31 for the phase-in

> (c) (I) Notwithstanding any provision of law to the contrary, for the 2025-26 budget year through the 2030-31 budget year, the department of education shall calculate each district's total program pursuant to this section for the purpose of determining each district's total program pursuant to section 22-54-103.3. The district's total program is available to the district to fund the costs of providing public education, and, except as otherwise provided in section 22-54-105, the district has the discretion to determine the amounts and purposes for budgeting and expending its district total program money.

**Fact:** Total program, 2021-22 on: greater of per pupil formula or minimum per pupil

> (X) Except as otherwise provided in this subsection (2) or section 22-54-104.3, a district's total program for the 2021-22 budget year and budget years thereafter is the greater of the following:
> (A) (District per pupil funding x (District funded pupil count - District online pupil enrollment - District extended high school pupil enrollment)) + District at-risk funding + District English language learner funding + District online funding + District extended high school funding + District rural funding; or
> (B) (Minimum per pupil funding x (District funded pupil count - District online pupil enrollment - District extended high school pupil enrollment)) + District online funding + District extended high school funding + District rural funding.

**Fact:** Limit for high at-risk districts above 459 pupils: the lesser-of test

> (b) If the district percentage of at-risk pupils is greater than the statewide average percentage of at-risk pupils and the district's funded pupil count is greater than four hundred fifty-nine, the district's total program is the lesser of:
> (I) The district's total program as calculated pursuant to paragraph (a) of this subsection (2); or

**Fact:** The alternative calculation (at-risk 12 percent, ELL 8 percent, size factor at 459)

> (A.5) For the 2021-22 budget year and budget years thereafter, the district's total program as calculated by: Adding the amount determined by multiplying the district's per pupil funding by four hundred fifty-nine to the amount determined by multiplying 12% of the district's per pupil funding by the district's at-risk pupils and the amount determined by multiplying 8% of the district's per pupil funding by the district's English language learner pupils; then dividing the sum of those three amounts by four hundred fifty-nine; then multiplying the resulting amount by the district's funded pupil count minus the district's online pupil enrollment and minus the district's extended high school pupil enrollment; and then adding the district's online funding and adding the district's extended high school funding.
> (B) For purposes of subsections (2)(b)(II)(A) and (2)(b)(II)(A.5) of this section only, a district's per pupil funding is calculated by establishing the district's per pupil funding in accordance with subsection (3) of this section except using the size factor for a district with a funded pupil count of four hundred fifty-nine and not the district's actual size factor.

**Fact:** Per pupil funding formula

> (3) A district's per pupil funding shall be determined in accordance with the following formula:
> ((Statewide base per pupil funding x District personnel costs factor x District cost of living factor) + (Statewide base per pupil funding x District nonpersonnel costs factor)) x District size factor.

**Fact:** Minimum per pupil funding: 95 percent of the minimum per pupil funding base

> (d) (I) For the 2008-09 budget year and budget years thereafter, an amount equal to ninety-five percent of the minimum per pupil funding base.

**Fact:** Minimum per pupil funding base, 2021-22 on

> (IV) (A) As used in this subsection (3.5), for the 2021-22 budget year and budget years thereafter, "minimum per pupil funding base" means the total of the calculation specified in subsection (3.5)(d)(IV)(B) of this section for all districts for the budget year divided by the statewide funded pupil count minus the statewide online pupil enrollment and minus the statewide extended high school pupil enrollment, for the applicable budget year.
> (B) The following calculation is used to determine the minimum per pupil funding base pursuant to this subsection (3.5)(d)(IV):
> (District per pupil funding x (District funded pupil count - District online pupil enrollment - District extended high school pupil enrollment)) + District at-risk funding + District English language learner funding.

**Fact:** At-risk funding, ordinary districts

> (4) A district's at-risk funding shall be determined in accordance with one of the following formulas:
> (a) (I) If the district percentage of at-risk pupils is equal to or less than the statewide average percentage of at-risk pupils or the district's funded pupil count is equal to or less than four hundred fifty-nine, the formula shall be:
> (District per pupil funding x 12%) x District at-risk pupils.

**Fact:** At-risk funding, districts above the statewide percentage with more than 459 pupils

> (b) (I) If the district percentage of at-risk pupils is greater than the statewide average percentage of at-risk pupils and the district's funded pupil count is greater than four hundred fifty-nine, the formula shall be:
> ((District per pupil funding x 12%) x (Statewide average percentage of at-risk pupils x District pupil enrollment)) + ((District per pupil funding x District at-risk factor) x (District at-risk pupils - (Statewide average percentage of at-risk pupils x District pupil enrollment))).

**Fact:** English language learner funding (8 percent)

> (4.3) A district's English language learner funding for the 2021-22 budget year and budget years thereafter is determined in accordance with the following formula:
> (District per pupil funding x 8%) x English language learner pupils.

**Fact:** Online funding: $6,135 in 2007-08, raised by the percentage increase in base

> (c) (I) For the 2007-08 budget year and budget years thereafter, a district's online funding shall be:
> (District online pupil enrollment x $6,135).
> (II) Subject to the provisions of subparagraph (III) of this paragraph (c), for the 2008-09 budget year and budget years thereafter, the dollar amount set forth in subparagraph (I) of this paragraph (c) shall be increased by the percentage by which the statewide base per pupil funding for that budget year, as specified in paragraph (a) of subsection (5) of this section, is increased over the statewide base per pupil funding for the 2007-08 budget year, as specified in subparagraph (XIV) of paragraph (a) of subsection (5) of this section. Such amount shall be rounded to the nearest dollar.

**Fact:** Budget stabilization language still printed in the online paragraph

> (III) In any budget year in which the provisions of subsection (5)(g) of this section apply, the department of education shall calculate a district's reduction amount for online funding by multiplying the budget stabilization factor calculated for the applicable budget year pursuant to subsection (5)(g)(II)(A) of this section by the district's online funding calculated pursuant to subsection (4.5)(c)(II) of this section for the applicable budget year. A district's online funding for the applicable budget year shall be the greater of:
> (A) The district's online funding amount calculated for the applicable budget year pursuant to subparagraph (II) of this paragraph (c) minus the district's reduction amount calculated for the applicable budget year pursuant to this subparagraph (III) for online funding; or
> (B) An amount equal to the base per pupil funding amount specified in paragraph (a) of subsection (5) of this section for the applicable budget year multiplied by the district's online pupil enrollment for the applicable budget year.

**Fact:** Extended high school funding

> (4.7) (a) For the 2025-26 budget year and budget years thereafter, a district's extended high school funding is:
> (District extended high school pupil enrollment x $10,480, or an amount determined pursuant to subsection (4)(d) of this section).

**Fact:** Rural funding for small and large rural districts

> (4.9) (a) For the 2024-25 budget year and budget years thereafter, a district's district rural funding, if a district is eligible, is determined in accordance with the following formulas:

**Fact:** Rural amounts indexed to inflation from 2025-26

> (b) For the 2025-26 budget year and budget years thereafter, the dollar amounts set forth in subsection (4.9)(a) of this section are annually increased by the rate of inflation, as defined in section 22-55-102.

**Fact:** Statewide base per pupil funding, 2006-07 through 2024-25 (statute text)

> (XIII) For the 2006-07 budget year, the statewide base per pupil funding shall be $4,863.87, which is an amount equal to $4,717.62 supplemented by $146.25 to account for inflation plus an additional one percentage point.
> (XIV) For the 2007-08 budget year, the statewide base per pupil funding shall be $5,087.61, which is an amount equal to $4,863.87 supplemented by $223.74 to account for inflation plus an additional one percentage point.
> (XV) For the 2008-09 budget year, the statewide base per pupil funding shall be $5,250.41, which is an amount equal to $5,087.61 supplemented by $162.80 to account for inflation plus an additional one percentage point.
> (XVI) For the 2009-10 budget year, the statewide base per pupil funding shall be $5,507.68, which is an amount equal to $5,250.41 supplemented by $257.27 to account for inflation plus an additional one percentage point.
> (XVII) For the 2010-11 budget year, the statewide base per pupil funding shall be $5,529.71, which is an amount equal to $5,507.68 supplemented by $22.03, to account for inflation plus an additional one percentage point.
> (XVIII) For the 2011-12 budget year, the statewide base per pupil funding shall be $5,634.77, which is an amount equal to $5,529.71 supplemented by $105.06 to account for inflation.
> (XIX) For the 2012-13 budget year, the statewide base per pupil funding is $5,843.26, which is an amount equal to $5,634.77 supplemented by $208.49 to account for inflation.
> (XX) For the 2013-14 budget year, the statewide base per pupil funding is $5,954.28, which is an amount equal to $5,843.26, supplemented by $111.02 to account for inflation.
> (XXI) For the 2014-15 budget year, the statewide base per pupil funding is $6,121, which is an amount equal to $5,954.28, supplemented by $166.72 to account for inflation.
> (XXII) For the 2015-16 budget year, the statewide base per pupil funding is $6,292.39, which is an amount equal to $6,121, supplemented by $171.39 to account for inflation.
> (XXIII) For the 2016-17 budget year, the statewide base per pupil funding is $6,367.90, which is an amount equal to $6,292.39, supplemented by $75.51 to account for inflation.
> (XXIV) For the 2017-18 budget year, the statewide base per pupil funding is $6,546.20, which is an amount equal to $6,367.90, supplemented by $178.30 to account for inflation.
> (XXV) For the 2018-19 budget year, the statewide base per pupil funding is $6,768.77, which is an amount equal to $6,546.20, supplemented by $222.57 to account for inflation.
> (XXVI) For the 2019-20 budget year, the statewide base per pupil funding is $6,951.53, which is an amount equal to $6,768.77, supplemented by $182.76 to account for inflation.
> (XXVII) For the 2020-21 budget year, the statewide base per pupil funding is $7,083.61, which is an amount equal to $6,951.53, supplemented by $132.08 to account for inflation.
> (XXVIII) For the 2021-22 budget year, the statewide base per pupil funding is $7,225.28, which is an amount equal to $7,083.61, supplemented by $141.67 to account for inflation.
> (XXIX) For the 2022-23 budget year, the statewide base per pupil funding is $7,478.16, which is an amount equal to $7,225.28, supplemented by $252.88 to account for inflation.
> (XXX) For the 2023-24 budget year, the statewide base per pupil funding is $8,076.41, which is an amount equal to $7,478.16, supplemented by $598.25 to account for inflation.
> (XXXI) For the 2024-25 budget year, the statewide base per pupil funding is $8,496.38, which is an amount equal to $8,076.41, supplemented by $419.97 to account for inflation.

**Fact:** Size factor table

> (I.5) A district's size factor for the 2003-04 budget year and budget years thereafter shall be determined in accordance with the following formula:
> If the district's funded pupil count is:
> The district's size factor shall be:
> Less than 276
> 1.5457 + (0.00376159 x the difference
> between the funded pupil count and 276)
> 276 or more but less than 459
> 1.2385 + (0.00167869 x the difference
> between the funded pupil count and 459)
> 459 or more but less than 1,027
> 1.1215 + (0.00020599 x the difference
> between the funded pupil count and 1,027)
> 1,027 or more but less than 2,293
> 1.0533 + (0.00005387 x the difference
> between the funded pupil count and 2,293)
> 2,293 or more but less than 3,500
> 1.0368 + (0.00001367 x the difference
> between the funded pupil count and 3,500)
> 3,500 or more but less than 5,000
> 1.0297 + (0.00000473 x the difference
> between the funded pupil count and 5,000)
> 5,000 or more
> 1.0297
> (II) (A) Except as otherwise allowed for qualified school districts pursuant to sub-subparagraph (B) of this subparagraph (II), as it existed prior to July 1, 2001, if the reorganization of any district or districts results in any district involved in the reorganization having a higher size factor than the original district or districts had for the budget year immediately preceding reorganization, the districts involved in the reorganization shall be allowed, for each budget year, the size factor the original district had prior to the reorganization or, if two or more districts reorganize into a single district, the size factor of the original district with the lowest size factor for the budget year immediately preceding reorganization. Except as otherwise allowed for qualified school districts pursuant to sub-subparagraph (B) of this subparagraph (II), as it existed prior to July 1, 2001, no district involved in the reorganization shall, for any budget year, be allowed the size factor that would otherwise be provided by this paragraph (b).

**Fact:** Size factor charter school adjustment for districts of 500 or fewer

> (IV) The funded pupil count used to calculate a district's size factor pursuant to this subsection (5)(b) is the funded pupil count reduced by sixty-five percent of the number of pupils included in the funded pupil count that are enrolled in charter schools in the district; except that this subsection (5)(b)(IV) only applies to those districts with a funded pupil count of five hundred or fewer.

**Fact:** Cost of living factor: what it measures

> (c) (I) The cost of living factor allowed for each district pursuant to this paragraph (c) reflects the differences in the costs of housing, goods, and services among regions in which districts are located. Such factor does not reflect any annual increase in the costs of housing, goods, and services caused by inflation.

**Fact:** Cost of living factor from 2014-15: ratchet

> (II.5) Except as provided in subparagraph (IV) of this paragraph (c), for the 2014-15 budget year and budget years thereafter, a district's cost of living factor is the district's cost of living factor for the prior budget year; except that:
> (A) If the percent increase in the income level used in the cost of living study is one percent or less and if the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study is greater than one percent, a district's cost of living factor is determined by dividing the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study by one percent, dividing said amount by one thousand and rounding to the nearest thousandth of one percent and adding the result obtained to the district's cost of living factor for the prior budget year; or
> (B) If the percent increase in the income level used in the cost of living study is more than one percent and if the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study is greater than the percent increase in the income level used in the cost of living study, a district's cost of living factor is determined by dividing the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study by the percent increase in the income level used in the cost of living study, dividing said amount by one thousand and rounding to the nearest thousandth of one percent and adding the result obtained to the district's cost of living factor for the prior budget year.

**Fact:** Cost of living factor for 2025-26 and 2026-27: the 2024-formula method applies to this formula too

> (II.7) (A) Notwithstanding any provision of this subsection (5)(c) to the contrary, for the 2025-26 and 2026-27 budget years, a district's cost of living factor is the district's cost of living amount identified in the 2023 cost of living analysis adjusted for labor pool areas, divided by the minimum cost of living amount for a district identified in the 2023 cost of living analysis adjusted for labor pool areas, minus one.
> (B) For the 2027-28 budget year, a district's cost of living factor is the district's cost of living amount identified in the 2025 cost of living analysis adjusted for labor pool areas, divided by the minimum cost of living amount for a district identified in the 2025 cost of living analysis adjusted for labor pool areas, minus one.

**Fact:** Personnel costs factor table

> (d) A district's personnel costs factor for the 1994-95 budget year and budget years thereafter shall be determined in accordance with the following formula:
> If the district's funded pupil count is:
> The district's personnel
> costs factor shall be:
> Less than 453.5
> 0.8250 - (0.0000639 x the difference
> between the funded pupil count and 453.5)
> 453.5 or more but less than 1,567.5
> 0.8595 - (0.0000310 x the difference
> between the funded pupil count
> and 1,567.5)
> 1,567.5 or more but less than 6,682
> 0.8850 - (0.0000050 x the difference
> between the funded pupil count and 6,682)
> 6,682 or more but less than 30,000
> 0.9050 - (0.0000009 x the difference
> between the funded pupil count and 30,000)
> 30,000 or more
> 0.9050

**Fact:** Nonpersonnel costs factor

> (e) A district's nonpersonnel costs factor for the 1994-95 budget year and budget years thereafter shall be the difference between 1.00 and the district's personnel costs factor.

**Fact:** At-risk factor for high-poverty districts, capped at 30 percent

> (f) (I) Notwithstanding subsections (4.7)(a) and (4.7)(d) of this section, for the 2026-27 budget year, the dollar amount that is multiplied by the number of full-time equivalent students included in the district's high school pupil enrollment who are the district's TREP program participants is seven thousand one hundred four dollars ($7,104).
> (II) This subsection (4.7)(f) is repealed, effective July 1, 2027.
> (4.9) (a) For the 2024-25 budget year and budget years thereafter, a district's district rural funding, if a district is eligible, is determined in accordance with the following formulas:
> (I) For a small rural district, district rural funding is the greater of:
> (A) (District funded pupil count x $470.75); or
> (B) One hundred thousand dollars; or
> (II) For a large rural district, district rural funding is the greater of:
> (A) (District funded pupil count x $177.80); or
> (B) One hundred thousand dollars.
> (b) For the 2025-26 budget year and budget years thereafter, the dollar amounts set forth in subsection (4.9)(a) of this section are annually increased by the rate of inflation, as defined in section 22-55-102.
> (5) For purposes of the formulas used in this section:
> (a) (I) to (XII) Repealed.
> (XIII) For the 2006-07 budget year, the statewide base per pupil funding shall be $4,863.87, which is an amount equal to $4,717.62 supplemented by $146.25 to account for inflation plus an additional one percentage point.
> (XIV) For the 2007-08 budget year, the statewide base per pupil funding shall be $5,087.61, which is an amount equal to $4,863.87 supplemented by $223.74 to account for inflation plus an additional one percentage point.
> (XV) For the 2008-09 budget year, the statewide base per pupil funding shall be $5,250.41, which is an amount equal to $5,087.61 supplemented by $162.80 to account for inflation plus an additional one percentage point.
> (XVI) For the 2009-10 budget year, the statewide base per pupil funding shall be $5,507.68, which is an amount equal to $5,250.41 supplemented by $257.27 to account for inflation plus an additional one percentage point.
> (XVII) For the 2010-11 budget year, the statewide base per pupil funding shall be $5,529.71, which is an amount equal to $5,507.68 supplemented by $22.03, to account for inflation plus an additional one percentage point.
> (XVIII) For the 2011-12 budget year, the statewide base per pupil funding shall be $5,634.77, which is an amount equal to $5,529.71 supplemented by $105.06 to account for inflation.
> (XIX) For the 2012-13 budget year, the statewide base per pupil funding is $5,843.26, which is an amount equal to $5,634.77 supplemented by $208.49 to account for inflation.
> (XX) For the 2013-14 budget year, the statewide base per pupil funding is $5,954.28, which is an amount equal to $5,843.26, supplemented by $111.02 to account for inflation.
> (XXI) For the 2014-15 budget year, the statewide base per pupil funding is $6,121, which is an amount equal to $5,954.28, supplemented by $166.72 to account for inflation.
> (XXII) For the 2015-16 budget year, the statewide base per pupil funding is $6,292.39, which is an amount equal to $6,121, supplemented by $171.39 to account for inflation.
> (XXIII) For the 2016-17 budget year, the statewide base per pupil funding is $6,367.90, which is an amount equal to $6,292.39, supplemented by $75.51 to account for inflation.
> (XXIV) For the 2017-18 budget year, the statewide base per pupil funding is $6,546.20, which is an amount equal to $6,367.90, supplemented by $178.30 to account for inflation.
> (XXV) For the 2018-19 budget year, the statewide base per pupil funding is $6,768.77, which is an amount equal to $6,546.20, supplemented by $222.57 to account for inflation.
> (XXVI) For the 2019-20 budget year, the statewide base per pupil funding is $6,951.53, which is an amount equal to $6,768.77, supplemented by $182.76 to account for inflation.
> (XXVII) For the 2020-21 budget year, the statewide base per pupil funding is $7,083.61, which is an amount equal to $6,951.53, supplemented by $132.08 to account for inflation.
> (XXVIII) For the 2021-22 budget year, the statewide base per pupil funding is $7,225.28, which is an amount equal to $7,083.61, supplemented by $141.67 to account for inflation.
> (XXIX) For the 2022-23 budget year, the statewide base per pupil funding is $7,478.16, which is an amount equal to $7,225.28, supplemented by $252.88 to account for inflation.
> (XXX) For the 2023-24 budget year, the statewide base per pupil funding is $8,076.41, which is an amount equal to $7,478.16, supplemented by $598.25 to account for inflation.
> (XXXI) For the 2024-25 budget year, the statewide base per pupil funding is $8,496.38, which is an amount equal to $8,076.41, supplemented by $419.97 to account for inflation.
> (b) (I) to (I.4) Repealed.
> (I.5) A district's size factor for the 2003-04 budget year and budget years thereafter shall be determined in accordance with the following formula:
> If the district's funded pupil count is:
> The district's size factor shall be:
> Less than 276
> 1.5457 + (0.00376159 x the difference
> between the funded pupil count and 276)
> 276 or more but less than 459
> 1.2385 + (0.00167869 x the difference
> between the funded pupil count and 459)
> 459 or more but less than 1,027
> 1.1215 + (0.00020599 x the difference
> between the funded pupil count and 1,027)
> 1,027 or more but less than 2,293
> 1.0533 + (0.00005387 x the difference
> between the funded pupil count and 2,293)
> 2,293 or more but less than 3,500
> 1.0368 + (0.00001367 x the difference
> between the funded pupil count and 3,500)
> 3,500 or more but less than 5,000
> 1.0297 + (0.00000473 x the difference
> between the funded pupil count and 5,000)
> 5,000 or more
> 1.0297
> (II) (A) Except as otherwise allowed for qualified school districts pursuant to sub-subparagraph (B) of this subparagraph (II), as it existed prior to July 1, 2001, if the reorganization of any district or districts results in any district involved in the reorganization having a higher size factor than the original district or districts had for the budget year immediately preceding reorganization, the districts involved in the reorganization shall be allowed, for each budget year, the size factor the original district had prior to the reorganization or, if two or more districts reorganize into a single district, the size factor of the original district with the lowest size factor for the budget year immediately preceding reorganization. Except as otherwise allowed for qualified school districts pursuant to sub-subparagraph (B) of this subparagraph (II), as it existed prior to July 1, 2001, no district involved in the reorganization shall, for any budget year, be allowed the size factor that would otherwise be provided by this paragraph (b).
> (B) Repealed.
> (III) If the reorganization of any district or districts results in any district involved in the reorganization having a lower size factor than the original district or districts had for the budget year immediately preceding reorganization, the new district or districts shall be allowed a size factor determined as follows:
> (A) For the first budget year following reorganization, the size factor of the original district for the budget year immediately preceding reorganization or, if two or more districts are involved in the reorganization, the weighted average size factor of the original districts for the budget year immediately preceding reorganization. For purposes of this sub-subparagraph (A), the weighted average size factor shall be the sum of the amounts calculated by multiplying the funded pupil counts of the original districts by the size factor of the original districts and dividing that sum by the total funded pupil count of the original districts.
> (B) For the second budget year following reorganization, the size factor for the prior budget year minus an amount equal to one-fifth of the difference between the size factor for the prior budget year and the size factor determined pursuant to subparagraph (I) of this paragraph (b);
> (C) For the third budget year following reorganization, the size factor for the prior budget year minus an amount equal to one-fourth of the difference between the size factor for the prior budget year and the size factor determined pursuant to subparagraph (I) of this paragraph (b);
> (D) For the fourth budget year following reorganization, the size factor for the prior budget year minus an amount equal to one-third of the difference between the size factor for the prior budget year and the size factor determined pursuant to subparagraph (I) of this paragraph (b);
> (E) For the fifth budget year following reorganization, the size factor for the prior budget year minus an amount equal to one-half of the difference between the size factor for the prior budget year and the size factor determined pursuant to subparagraph (I) of this paragraph (b);
> (F) For the sixth budget year following reorganization and budget years thereafter, the size factor determined pursuant to subparagraph (I) of this paragraph (b).
> (IV) The funded pupil count used to calculate a district's size factor pursuant to this subsection (5)(b) is the funded pupil count reduced by sixty-five percent of the number of pupils included in the funded pupil count that are enrolled in charter schools in the district; except that this subsection (5)(b)(IV) only applies to those districts with a funded pupil count of five hundred or fewer.
> (c) (I) The cost of living factor allowed for each district pursuant to this paragraph (c) reflects the differences in the costs of housing, goods, and services among regions in which districts are located. Such factor does not reflect any annual increase in the costs of housing, goods, and services caused by inflation.
> (II) (A) and (B) Repealed.
> (B.1) Except as provided in subparagraph (IV) of this paragraph (c), for the 2000-01 budget year and budget years thereafter through the 2013-14 budget year, a district's cost of living factor is the district's cost of living factor for the prior budget year, but, if the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study is greater than the percent increase in the income level used in the cost of living study, a district's cost of living factor is determined by dividing the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study by the percent increase in the income level used in the cost of living study, dividing said amount by one thousand and rounding to the nearest one-thousandth of one percent, and adding the result obtained to the district's cost of living factor for the prior budget year.
> (C) For purposes of this subparagraph (II) and subparagraph (II.5) of this paragraph (c), a district's cost of living amount refers to the values as adjusted for district labor pool areas.
> (II.5) Except as provided in subparagraph (IV) of this paragraph (c), for the 2014-15 budget year and budget years thereafter, a district's cost of living factor is the district's cost of living factor for the prior budget year; except that:
> (A) If the percent increase in the income level used in the cost of living study is one percent or less and if the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study is greater than one percent, a district's cost of living factor is determined by dividing the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study by one percent, dividing said amount by one thousand and rounding to the nearest thousandth of one percent and adding the result obtained to the district's cost of living factor for the prior budget year; or
> (B) If the percent increase in the income level used in the cost of living study is more than one percent and if the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study is greater than the percent increase in the income level used in the cost of living study, a district's cost of living factor is determined by dividing the percentage change in the district's cost of living amount from the previous cost of living study to the current cost of living study by the percent increase in the income level used in the cost of living study, dividing said amount by one thousand and rounding to the nearest thousandth of one percent and adding the result obtained to the district's cost of living factor for the prior budget year.
> (II.7) (A) Notwithstanding any provision of this subsection (5)(c) to the contrary, for the 2025-26 and 2026-27 budget years, a district's cost of living factor is the district's cost of living amount identified in the 2023 cost of living analysis adjusted for labor pool areas, divided by the minimum cost of living amount for a district identified in the 2023 cost of living analysis adjusted for labor pool areas, minus one.
> (B) For the 2027-28 budget year, a district's cost of living factor is the district's cost of living amount identified in the 2025 cost of living analysis adjusted for labor pool areas, divided by the minimum cost of living amount for a district identified in the 2025 cost of living analysis adjusted for labor pool areas, minus one.
> (III) (A) Based upon the cost of living analysis conducted pursuant to the SB 93-87 setting category study, the staff of the legislative council shall certify the cost of living factor for each district to the department of education no later than ten days following April 27, 1994. Such cost of living factors shall be effective for the 1994-95 budget year and the budget year thereafter. The cost of living factor for each district shall be certified to the department by the staff of the legislative council for each two-year period thereafter based upon a new cost of living analysis. The certification shall be made no later than April 15 of the applicable year and shall be effective for the budget year beginning on July 1 of such year and the budget year thereafter. If the income level used in a cost of living analysis does not increase above the income level used in the previous cost of living analysis, the cost of living factor for each district remains the same as the cost of living factor derived from the previous cost of living analysis.
> (B) For the 2003-04 budget year and each budget year thereafter in which a new cost of living analysis is required pursuant to sub-subparagraph (A) of this subparagraph (III), the department of education shall transfer a portion of the total amount appropriated by the general assembly in the annual general appropriation bill for that budget year for assistance to public schools, public school finance, state share of districts' total program funding to the legislative council to fund the cost of living analysis required by sub-subparagraph (A) of this subparagraph (III). The amount transferred by the department shall not exceed the maximum amount specified in a footnote related to this appropriation in the annual general appropriation bill for that budget year. The remainder of the amount appropriated for assistance to public schools, public school finance, state share of districts' total program funding shall be distributed to school districts in the manner provided in section 22-54-106 (4)(c).
> (IV) (A) The department of education shall promulgate rules and regulations for the assignment of a cost of living factor to any new district organized pursuant to article 30 of this title, except for new districts that are created as the result of a deconsolidation as described in section 22-30-102 (2)(a), until the cost of living factor for such district is certified by the staff of the legislative council pursuant to subparagraph (III) of this paragraph (c).
> (B) The rules and regulations promulgated pursuant to this subparagraph (IV) shall be designed to provide neither an incentive nor a disincentive to the organization of new districts pursuant to article 30 of this title and shall include provisions to ensure that the cost of living factor within a new district is not reduced solely because the new district is the result of a consolidation of existing districts. Such rules and regulations shall consider the cost of living factors assigned to the districts that are affected by the organization of the new district and the circumstances of the new district based on the most recent cost of living analysis performed by the legislative council.
> (C) New districts that are created as the result of a deconsolidation as described in section 22-30-102 (2)(a) shall retain the cost of living factor of the district from which they were separated until the cost of living factor for the new district is certified by the staff of the legislative council pursuant to subparagraph (III) of this paragraph (c).
> (d) A district's personnel costs factor for the 1994-95 budget year and budget years thereafter shall be determined in accordance with the following formula:
> If the district's funded pupil count is:
> The district's personnel
> costs factor shall be:
> Less than 453.5
> 0.8250 - (0.0000639 x the difference
> between the funded pupil count and 453.5)
> 453.5 or more but less than 1,567.5
> 0.8595 - (0.0000310 x the difference
> between the funded pupil count
> and 1,567.5)
> 1,567.5 or more but less than 6,682
> 0.8850 - (0.0000050 x the difference
> between the funded pupil count and 6,682)
> 6,682 or more but less than 30,000
> 0.9050 - (0.0000009 x the difference
> between the funded pupil count and 30,000)
> 30,000 or more
> 0.9050
> (e) A district's nonpersonnel costs factor for the 1994-95 budget year and budget years thereafter shall be the difference between 1.00 and the district's personnel costs factor.
> (f) (I) If the district percentage of at-risk pupils is greater than the statewide average percentage of at-risk pupils and the district's funded pupil count is greater than four hundred fifty-nine but not in excess of fifty thousand, the district's at-risk factor shall be 12% plus a 0.30 percentage point for each percentage point that the district percentage of at-risk pupils exceeds the statewide average percentage of at-risk pupils; except that no district's at-risk factor shall exceed 30%.
> (II) If the district percentage of at-risk pupils is greater than the statewide average percentage of at-risk pupils and the district's funded pupil count is greater than fifty thousand, the district's at-risk factor shall be 12% plus a 0.36 percentage point for each percentage point that the district percentage of at-risk pupils exceeds the statewide average percentage of at-risk pupils; except that no district's at-risk factor shall exceed 30%.

**Fact:** Budget stabilization factor subsection is repealed

> (g) Repealed.

**Fact:** 2024-25 statewide total program floor

> (5.5) For the 2024-25 budget year, and each budget year thereafter, the department of education and the staff of the legislative council shall determine, based on budget projections, the amount to ensure that, for the 2024-25 budget year, the sum of total program funding for all districts, including funding for institute charter schools, is not less than nine billion seven hundred seventy-three million one hundred fifty-two thousand seven hundred forty-nine dollars ($9,773,152,749); except that the department of education and the staff of the legislative council shall make mid-year revisions to replace projections with actual figures, including, but not limited to, actual pupil enrollment, assessed valuations, and specific ownership tax revenue from the prior year, to determine any necessary changes in the amount of the reduction to maintain total program funding for the applicable budget year that is consistent with this subsection (5.5).

**Fact:** Funded pupil count: up to five-year averaging

> (7) (a) For purposes of this section, "funded pupil count" means the district's online pupil enrollment for the applicable budget year plus the district's supplemental kindergarten enrollment for the applicable budget year plus the district's extended high school pupil enrollment for the applicable budget year plus the greater of:
> (I) The district's pupil enrollment for the applicable budget year;
> (II) The average of the district's pupil enrollment for the applicable budget year and the district's pupil enrollment for the immediately preceding budget year;
> (III) The average of the district's pupil enrollment for the applicable budget year and the district's pupil enrollment for the two immediately preceding budget years;
> (IV) The average of the district's pupil enrollment for the applicable budget year and the district's pupil enrollment for the three immediately preceding budget years; or
> (V) The average of the district's pupil enrollment for the applicable budget year and the district's pupil enrollment for the four immediately preceding budget years.

**Fact:** Minimum funded pupil count is 50 under this formula

> (g) Notwithstanding any provision of this subsection (7) to the contrary, for the purposes of this subsection (7), if a district's funded pupil count calculated pursuant to this subsection (7) for a budget year is fewer than fifty pupils, the district's funded pupil count for the budget year is fifty pupils.

**Fact:** From 2027-28 both formulas use the same count

> (i) Notwithstanding any provision of this subsection (7), for the 2027-28 budget year and each budget year thereafter, when calculating each district's total program pursuant to this section for the purpose of determining a district's total program pursuant to section 22-54-103.3, the department of education shall use the same funded pupil count that it uses pursuant to section 22-54-103.5 (4) for the purpose of determining a district's total program pursuant to section 22-54-103.3.

**Fact:** Repeal date of the section

> (8) This section is repealed, effective July 1, 2032.

**Fact:** Editor's note: budget stabilization factor repealed July 1, 2024

> (6) Subsection (5)(g)(I)(N) was amended in HB 24-1207. Those amendments were superseded by the repeal of subsection (5)(g) in SB 23-287, effective July 1, 2024. For the amendments to subsection (5)(g)(I)(N) in HB 24-1207 in effect from March 8, 2024, to July 1, 2024, see chapter 19, Session Laws of Colorado 2024. (L. 2024, p. 48.)
> (7) Subsection (5)(g)(VIII) provided for the repeal of subsection (5)(g), effective July 1, 2024. (See L. 2023, p. 917.)

Note: Part of the 1994 formula text still refers to the repealed subsection (5)(g) (online funding here; 22-54-106 (2.1)(b)(I)(C)).

### A6. C.R.S. 22-54-106, local and state shares

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-54-106 (1), (3), (4), (6), (9), (11); 22-54-104.3 (2.7)
- File: crs2026-title-22.txt

**Fact:** Local share: the total program levy (less credit) plus specific ownership tax

> (III) For the 2020 property tax year and property tax years thereafter, each district shall levy the number of mills determined pursuant to subsection (2.1) of this section. The amount of property tax revenue that a district is entitled to receive from the levy, less the amount of revenue attributable to the property tax credit described in subsection (2.1)(d) of this section, assuming one hundred percent collection, along with the amount of specific ownership tax revenue paid to the district is the district's share of its total program.

**Fact:** State share is the difference

> (b) (I) Except as provided in subsections (11) and (12) of this section, the state's share of a district's total program is the difference between the district's total program and the district's share of its total program.

**Fact:** Property tax collected counts toward the budget year beginning July 1

> (3) The property tax revenue a district is entitled to receive from the levy made pursuant to subsection (2) or (2.1) of this section for the 1994 property tax year and property tax years thereafter must be used to fund the district's share of its total program for the budget year beginning on July 1 of such property tax year, and the total amount of such revenue, less the amount of revenue that would be attributable to any mill levy tax credit granted pursuant to subsection (2.1)(d) of this section, is considered to be collected during such budget year for purposes of determining the state's share of the district's total program.

**Fact:** Annual appropriation and supplemental

> (4) (a) The general assembly shall make annual appropriations to fund the state's share of the total program of all districts and to fund all institute charter schools.
> (b) In the event that the appropriation for the state's share of the total program of all districts, including funding for institute charter schools, under this article for any budget year, as established in the general appropriation act, is not sufficient to fully fund the state's share including funding for institute charter schools, the department of education shall submit a request for a supplemental appropriation in an amount which will fully fund the state's share including funding for institute charter schools. Such request shall be made to the general assembly during the fiscal year in which such underfunding occurs.

**Fact:** Rescission: proportional cut if the appropriation is short

> (c) If a supplemental appropriation is not made by the general assembly to fully fund the state's share of the total program of all districts including funding for institute charter schools or a supplemental appropriation is made to reduce the state's share of the total program of all districts including funding for institute charter schools, the state aid of each district and the funding for each institute charter school shall be reduced in accordance with the provisions of this paragraph (c). The total program of each district that receives state aid shall be reduced by a percentage determined by dividing the deficit in the appropriation or the reduction in the appropriation, whichever is applicable, by the total program of all districts that receive state aid. The state aid of each district shall be reduced by the amount of the reduction in the district's total program or the amount of state aid, whichever is less. The funding for each institute charter school shall be reduced in proportion to the reduction in the total program of the district from which the institute charter school's funding is withheld. The department of education shall see that the reduction in state aid required by this paragraph (c) is accomplished prior to the end of the budget year.

**Fact:** Department reduces state aid if a district does not certify the required levy

> (6) If a district does not certify at least the mill levy required by subsection (2) or (2.1) of this section, the department shall determine what the state's percentage share of the district's total program would have been had the district certified the required mill levy. The department of education shall reduce the district's state aid in an amount that will result in the state's percentage share of the district's total program remaining the same as if the district had certified the required mill levy.

**Fact:** Institute charter school withholding from state share

> (11) Pursuant to the provisions of section 22-54-115, for each institute charter school, the department of education shall withhold from the state share of the institute charter school's accounting district the lesser of:
> (a) An amount equal to one hundred percent of the adjusted district per pupil revenues, as defined in section 22-30.5-513 (1)(b), multiplied by the number of pupils enrolled in the institute charter school who are not online pupils plus one hundred percent of the district per pupil online funding multiplied by the number of online pupils enrolled in the institute charter school; or
> (b) The total amount of the state share payable to the district.

Note: No minimum state aid provision appears in 22-54-106 as printed; subsection (1)(b)(I) makes the state share the difference. Subsection (8) is marked deleted in the section's history. Fully locally funded districts show a state share of zero or a small amount in A18.

**Fact:** Separate cap: total program may not grow faster than allowed fiscal year spending

> (2.7) (a) Notwithstanding the provisions of this article 54, a district's total program for the applicable budget year must not exceed the district's total program for the prior budget year multiplied by one hundred percent plus the district's maximum annual percentage change in the applicable fiscal year spending.

### A7. C.R.S. 22-20-114, special education categorical funding

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-20-114 (1), (1.3), (2)
- File: crs2026-title-22.txt

**Fact:** Out-of-home placement reimbursements, $1,000,000

> (a) (I) For the 2026-27 budget year and each budget year thereafter, one million dollars to fund reimbursements for administrative units that pay tuition or education expenses that ensure a free appropriate public education for a student in out-of-home placement, as defined in section 22-32-138 (1)(h), if:

**Fact:** Tier A: $1,750 per child (before inflation adjustment)

> (b) Except as specified in subsection (1.3) of this section, an amount equal to one thousand seven hundred fifty dollars for each child with disabilities receiving special education services from the administrative unit; and

**Fact:** Tier B: up to $6,000 per child with listed disabilities

> (c) (I) If any amount of the total annual appropriation remains after the distributions specified in subsections (1)(a) and (1)(b) of this section have been made, and after the distribution of the portion of the total annual appropriation designated for high-cost grants pursuant to subsection (2) of this section has been made, six thousand dollars per child with one or more disabilities, as described in subsection (1)(c)(II) of this section, for a percentage of such children receiving special education services from the administrative unit. The department shall annually determine the percentage of such children for which an administrative unit may receive additional funding pursuant to this subsection (1)(c) based on the amount of the remaining appropriation, the money available pursuant to subsection (1)(c)(III) of this section, and the per pupil amount of six thousand dollars.
> (II) An administrative unit that provides special education services to children who have one or more of the following disabilities may receive funding pursuant to this paragraph (c):
> (A) A visual impairment, including blindness, as defined by the state board;
> (B) A hearing impairment, including deafness, as defined by the state board;
> (C) Deaf-blindness, as defined by the state board;
> (D) A serious emotional disability as defined by the state board;
> (E) Autism spectrum disorders as defined by the state board;
> (F) A traumatic brain injury as defined by the state board;
> (G) Multiple disabilities as defined by the state board; or
> (H) An intellectual disability as defined by the state board.

**Fact:** Amounts rise with inflation

> (1.3) The dollar amounts set forth in subsections (1)(b) and (1)(c)(III) of this section are annually increased by the rate of inflation. The amounts must be rounded to the nearest dollar. As used in this subsection (1.3), "inflation" means the annual percentage change in the United States department of labor bureau of labor statistics consumer price index for Denver-Aurora-Lakewood for all items paid by all urban consumers, or its applicable successor index.

**Fact:** High-cost grants, $4,000,000

> (II) (A) In addition to the amount appropriated for distribution pursuant to subsection (1) of this section, for the 2008-09 budget year and each budget year thereafter, subject to available appropriations, the general assembly shall appropriate four million dollars from the general fund or from any other source to the department to fund grants to administrative units as provided in section 22-20-114.5 for reimbursement of high costs incurred in providing special education services in the preceding budget year.

### A8. C.R.S. 22-24-104, English language proficiency program

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-24-104 (2)-(3)
- File: crs2026-title-22.txt

**Fact:** Five-year funding limit per student

> (2) (a) A student who is identified for inclusion in an English language proficiency program may receive funding pursuant to this section for up to a total of five budget years regardless of whether the student transfers enrollment among local education providers during the five years. The five budget years in which a student receives funding pursuant to this section are not required to be consecutive if a student exits an English language proficiency program and is subsequently re-identified for inclusion in an English language proficiency program. A student is not eligible for funding in a school year in which the student does not receive educational support through an English language proficiency program. The department shall allocate state moneys pursuant to this section on the student's behalf to the local education provider that enrolls the student.

**Fact:** Allocation per pupil and the two tiers with their ceilings

> (3) (a) The general assembly shall annually appropriate money to the department to implement this section. The department shall allocate the money annually appropriated to local education providers on a per-pupil basis using the number of English language learners certified pursuant to section 22-24-105, subject to the time limit specified in subsection (2) of this section. The local education providers shall use the allocated amount to provide services to the certified English language learners.
> (b) (I) The department shall distribute a portion of the amount annually appropriated to the department pursuant to subsection (3)(a) of this section to local education providers based on the percentage of certified English language learners who:
> (A) Speak a language other than English and do not comprehend or speak English;
> (B) Comprehend or speak some English but whose primary comprehension or speech is in a language other than English; and
> (C) Are eligible for funding pursuant to the time limit specified in subsection (2) of this section.
> (II) A student shall not be funded pursuant to this paragraph (b) for more than four hundred dollars per year or an amount equal to twenty percent of the state average per pupil revenues, as defined in section 22-54-103 (12), for the preceding budget year as determined by the department, whichever is greater.
> (c) (I) The department shall distribute a portion of the amount annually appropriated pursuant to subsection (3)(a) of this section to local education providers based on the percentage of certified English language learners who are eligible for funding pursuant to the time limit specified in subsection (2) of this section and who comprehend and speak English and one or more other languages but whose English language development and comprehension is:
> (A) At or below the mean of students enrolled in the local education provider or below the mean or equivalent on a nationally standardized test; or
> (B) Below the acceptable proficiency level based on the assessments identified by the department pursuant to section 22-24-106 (1)(a).
> (II) A student shall not be funded pursuant to this paragraph (c) for more than two hundred dollars per year or an amount equal to ten percent of the state average per pupil revenues, as defined in section 22-54-103 (12), for the preceding budget year as determined by the department, whichever is greater.

### A9. C.R.S. 22-51-104 and 22-51-106, public school transportation reimbursement

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-51-104 (1)-(2); 22-51-106 (2)(a)
- File: crs2026-title-22.txt

**Fact:** Per-mile and excess-cost reimbursement

> (1) Except as otherwise provided in subsection (1.5) of this section, for financial aid in providing pupil transportation, for entitlement periods ending on June 30, 1988, and thereafter, each school district, the state charter school institute, and each facility school shall have a reimbursement entitlement in an amount determined as follows:
> (a) Thirty-seven and eighty-seven one-hundredths cents for each mile traveled by vehicles operated by or for the school district, the institute, or the facility school in providing pupil transportation during the entitlement period. The number of miles traveled shall be determined by the state board of education based upon information submitted pursuant to section 22-51-105.
> (b) Thirty-three and eighty-seven one-hundredths percent of any amount by which the school district's, the institute's, or the facility school's current operating expenditures for pupil transportation during the entitlement period exceeded the school district's, institute's, or facility school's reimbursement entitlement under the provisions of paragraph (a) of this subsection (1); and

**Fact:** Hold harmless to prior entitlement and 90 percent cap

> (b) Notwithstanding the provisions of subsection (1) of this section, for entitlement periods ending on June 30, 1989, and thereafter, a school district, the state charter school institute, and a facility school shall not receive a reimbursement entitlement in an amount which is less than its reimbursement entitlement for the preceding entitlement period. For purposes of this paragraph (b), the reimbursement entitlement for the preceding entitlement period shall be the amount to which the school district, the institute, or the facility school would have been entitled under the formula in subsection (1) of this section, and not the amount it actually received for the preceding entitlement period, if different from the amount under said formula.
> (2) In no event shall the reimbursement entitlement of a school district, the institute, or a facility school under the provisions of subsection (1) of this section for any entitlement period exceed ninety percent of the total amount expended by the school district, the institute, or the facility school during said entitlement period for current operating expenditures for pupil transportation.

**Fact:** Proration when the appropriation is short

> (2) (a) In the event the amount of money appropriated by the general assembly to the public school transportation fund is less than the amount of the total reimbursement entitlements of all of the school districts, of the state charter school institute, and of all of the facility schools authorized by this section, the amount to be distributed to each school district, the institute, and each facility school shall be in the same proportion as the amount which the appropriation made bears to the total amount of the reimbursement entitlements of all school districts, of the state charter school institute, and of all facility schools.

### A10. C.R.S. 22-54-122 small attendance center aid; 22-33-205 expelled and at-risk student services

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-54-122 (1)(b), (2)(a), (3); 22-33-205 (1)
- File: crs2026-title-22.txt

**Fact:** Eligibility (only districts that received the aid before 2008-09)

> (b) For the 2008-09 budget year and budget years thereafter, a district shall be eligible for aid pursuant to this section if:
> (I) The district has more than one elementary or secondary school attendance center;
> (II) The district operates one or more elementary or secondary attendance centers that have pupil enrollments of less than two hundred and that are located twenty or more miles from any similar school attendance center in the same district; and
> (III) The district received aid pursuant to this section prior to the 2008-09 budget year.

**Fact:** Formula

> (2) (a) A district meeting the eligibility requirements of subsection (1) of this section is eligible to receive aid for each small attendance center as calculated by: Multiplying the pupil enrollment of the small attendance center by an amount equal to thirty-five percent of the difference between the district per pupil funding and the district per pupil funding, except using the size factor calculated using the funded pupil count of the small attendance center; and then multiplying the amount by the percentage determined by dividing the difference between two hundred and the funded pupil count of the small attendance center by two hundred.

**Fact:** Proration

> (3) The general assembly shall appropriate annually an amount for small attendance center aid to be distributed pursuant to the formulas in subsection (2) of this section. In the event the amount of money appropriated by the general assembly is less than the amount of aid authorized by this section to all eligible districts and eligible institute charter schools, the amount to be distributed to each eligible school district and eligible institute charter school shall be in the same proportion as the amount that the appropriation bears to the total amount of aid for all eligible districts and eligible institute charter schools.

**Fact:** Expelled and at-risk student services is a grant program

> (1) (a) There is established in the department of education the expelled and at-risk student services grant program, referred to in this section as the "program". The program provides grants to school districts, to charter schools, to alternative schools within school districts, to nonpublic schools, to boards of cooperative services, and to facility schools to assist them in providing educational services, and other services provided pursuant to section 22-33-204; to expelled students pursuant to section 22-33-203 (2); to students who are identified as at risk of dropping out of school due to chronic absenteeism or disciplinary action as identified pursuant to section 22-33-202 (1); and to truant students pursuant to sections 22-33-107 (3) and 22-33-108 (5). Nonpublic schools may apply for a grant pursuant to this section only to fund educational services that have been approved by the state board pursuant to section 22-2-107.

### A11. C.R.S. 22-30.5-112, district charter school funding (and 112.6, 112.7)

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-30.5-112 (2)(a)(III), (2)(a.5), (2)(c.5), (2)(c.7), (3)(a)(III); 22-30.5-112.6; 22-30.5-112.7
- File: crs2026-title-22.txt

**Fact:** Central administrative overhead cap of five percent

> (III) The chartering school district may choose to retain the actual amount of the charter school's per pupil share of the central administrative overhead costs for services actually provided to the charter school, up to five percent of the district per pupil revenues for each pupil who is not an online pupil enrolled in the charter school, and up to five percent of the district per pupil online funding for each online pupil enrolled in the charter school.

**Fact:** What central administrative overhead costs are

> (a.5) As used in this subsection (2):
> (I) "Central administrative overhead costs" means indirect costs incurred in providing:
> (A) Services listed under the heading of support services - general administration in the school district chart of accounts as specified by rule of the state board; and
> (B) Salaries and benefits for administrative job classifications listed under the headings of support services - business and support services - central in the school district chart of accounts as specified by rule of the state board.

**Fact:** 2026-27: each charter school gets its own phase-in calculation

> (c.5) (I) For the 2026-27 budget year, a school district shall determine each of its charter schools' phase-in amounts of district total program. Each charter school's phase-in amount of district total program is the amount calculated by the school district using the calculation described in section 22-54-103.3 (3)(b); except that, when making the calculations, the school district shall:
> (A) Use the charter school's pupil enrollment for the 2026-27 budget year instead of funded pupil count as determined pursuant to sections 22-54-103.5 (4) and 22-54-104 (7);
> (B) Use the charter school's at-risk pupil enrollment for the 2026-27 budget year instead of district at-risk pupil enrollment and use the charter school's percentage of at-risk pupils instead of district percentage of at-risk pupils as used pursuant to sections 22-54-103.5 (6)(a) and 22-54-104 (4); except that the school district shall use the charter school's at-risk pupil enrollment for the 2026-27 budget year instead of district at-risk pupil enrollment as used in the formula in section 22-54-103.5 (6)(b) if: The district's funded pupil count is less than seven thousand, the district percentage of at-risk pupils is seventy percent or greater, and the charter school's at-risk pupil enrollment for the 2026-27 budget year is seventy percent or greater;
> (C) Use the charter school's English language learner pupil enrollment for the 2026-27 budget year instead of district English language learner pupil enrollment as used funding pursuant to sections 22-54-103.5 (7) and 22-54-104 (4.3); and
> (D) Use the charter school's special education pupil enrollment for the 2026-27 budget year instead of district special education pupil enrollment as used pursuant to section 22-54-103.5 (10).

**Fact:** 2026-27: locale and rural amounts pass through per pupil

> (II) (A) In addition to the distribution described in subsection (2)(c.5)(III) of this section, a charter school in a district described in section 22-54-103.5 (12)(c) must receive a per pupil amount of the amount described in section 22-54-103.5 (12)(c) for each student in the charter school's pupil enrollment for the 2026-27 budget year.
> (B) In addition to the distribution described in subsection (2)(c.5)(III) of this section, a charter school in a district described in section 22-54-104 (4.9) must receive a per pupil amount of the amount described in section 22-54-104 (4.9) for each student in the charter school's pupil enrollment for the 2026-27 budget year.

**Fact:** 2026-27 charter hold harmless: greater of 2025-26 amount plus one percent or phase-in amount (S.B. 26-023)

> (III) For the 2026-27 budget year, a school district shall distribute to each of its charter schools an amount equal to the greater of:
> (A) The amount of district total program received by the charter school for the 2025-26 budget year plus one percent of the amount of district total program received by the charter school for the 2025-26 budget year; or
> (B) The charter school's phase-in amount of district total program for the 2026-27 budget year determined pursuant to subsection (2)(c.5)(I) of this section.

**Fact:** 2027-28 through 2030-31: greater of phase-in amount or 1994 amount plus one percent

> (IV) For each budget year beginning with the 2027-28 budget year through the 2030-31 budget year, a school district shall distribute to each of its charter schools an amount equal to the greater of:
> (A) The charter school's phase-in amount of district total program for the applicable budget year determined pursuant to subsection (2)(c.7)(I) of this section; or
> (B) The charter school's old formula amount of district total program for the applicable budget year determined pursuant to subsection (2)(c.7)(II) of this section, plus one percent of the charter school's old formula amount of district total program for the applicable budget year.

**Fact:** Special education formula money is excepted from the categorical pass-through

> (III) (A) The proportionate share of money generated under federal or state categorical aid programs, other than federally required educational services, is directed to charter schools serving students eligible for such aid; except for district special education pupil funding calculated pursuant to section 22-54-103.5 (10).

**Fact:** 2025-26 only: incremental funding

> (1) (a) A district's one-year incremental funding is:
> Fifteen percent x (the difference between the district's total program calculation pursuant to section 22-54-103.5 and the district's total program calculation pursuant to section 22-54-104).
> (b) A district's adjusted one-year incremental per pupil revenue is:
> District one-year incremental funding / district funded pupil count pursuant to section 22-54-103.5.
> (c) (I) For the 2025-26 budget year, in addition to charter school funding pursuant to section 22-30.5-112 or 22-30.5-112.1, as applicable, a district charter school must receive an amount that is equal to:
> District's adjusted one-year incremental per pupil revenue x district charter school funded pupil count pursuant to section 22-54-103.5.
> (II) For the 2025-26 budget year, in addition to charter school funding received pursuant to section 22-30.5-513, an institute charter school must receive an amount that is equal to:
> Accounting district's adjusted one-year incremental per pupil revenue x institute charter school funded pupil count pursuant to section 22-54-103.5.
> (2) This section is repealed, effective July 1, 2027.

**Fact:** A district may pay more than the minimum

> An authorizing district or accounting district may provide funding that is greater than the minimum amount determined pursuant to section 22-30.5-112, 22-30.5-112.6, or 22-30.5-513.

### A12. C.R.S. 22-30.5-513 and 513.1, Charter School Institute funding and mill levy equalization

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-30.5-513 (1)(b), (2)(b), (2)(g), (4)(a), (4.5)(b.5); 22-30.5-513.1 (2)
- File: crs2026-title-22.txt

**Fact:** Accounting district's adjusted per pupil revenues

> (b) (I) "Accounting district's adjusted per pupil revenues" means the greater of:
> (A) The accounting district's per pupil funding plus the accounting district's at-risk per pupil funding plus the accounting district's English language learner per pupil funding; or
> (B) Minimum per pupil funding as calculated pursuant to section 22-54-104 (3.5)(d).

**Fact:** Institute may retain three percent

> (b) The institute may retain three percent of the accounting district's adjusted per pupil revenues for each pupil, who is not an online pupil, enrolled in the institute charter school and three percent of the accounting district's per pupil online funding for each online pupil enrolled in the institute charter school.

**Fact:** 2026-27: greater of 2025-26 amount plus one percent or phase-in amount

> (III) For the 2026-27 budget year, the institute shall distribute to each of its charter schools an amount equal to the greater of:
> (A) The amount of total program received by the charter school for the 2025-26 budget year plus one percent of the amount of total program received by the charter school for the 2025-26 budget year; or
> (B) The charter school's phase-in amount of total program for the 2026-27 budget year determined pursuant to subsection (2)(g)(I) of this section.

**Fact:** Withholding from the accounting district; Department may keep up to one percent

> (4) (a) (I) For each institute charter school, the department shall withhold from the state equalization payments of the institute charter school's accounting district an amount equal to one hundred percent of the accounting district's adjusted per pupil revenues multiplied by the number of pupils enrolled in the institute charter school who are not online pupils plus an amount equal to one hundred percent of the accounting district's per pupil online funding multiplied by the number of online pupils enrolled in the institute charter school. The department shall forward to the institute the amount withheld minus an amount not to exceed one percent of the amount withheld that the department may retain as reimbursement for the reasonable and necessary costs to the department to implement the provisions of this part 5.

**Fact:** At-risk supplemental aid in its last years

> (b.5) For the 2025-26 budget year, each institute charter school's at-risk supplemental aid is the same amount that it received in the 2024-25 budget year. For the 2026-27 budget year, each institute charter school's at-risk supplemental aid is fifty percent of the amount that it received in the 2024-25 budget year.

**Fact:** Mill levy equalization appropriation and formula

> (a.5) (I) Beginning in the 2024-25 budget year and each budget year thereafter, the general assembly shall appropriate from the general fund or the state education fund to the institute the amount necessary each budget year to fund full mill levy equalization for all institute charter schools for the applicable budget year.
> (II) The amount required to fund mill levy equalization for all institute charter schools is determined in accordance with the following formula:
> (The accounting district's total additional mill levy revenue / the accounting district's funded pupil count) x Each institute charter school's funded pupil count

### A13. C.R.S. 22-5-115, 22-5-122 and 22-5-124, boards of cooperative services (BOCES)

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-5-115 (1)(a), (4); 22-5-122 (5)(b); 22-5-124
- File: crs2026-title-22.txt

**Fact:** Basic grant of at least $10,000 per eligible BOCES

> (1) (a) No later than July 1, 1973, and July 1 of each year thereafter prior to July 1, 2007, the state board shall determine the number of eligible boards of cooperative services and, subject to available appropriations, award a ten-thousand-dollar grant to each such eligible board. For budget years commencing on or after July 1, 2007, the state board, subject to available appropriations, shall award at least ten thousand dollars to each eligible board of cooperative services.

**Fact:** Use of the grant

> (4) For budget years commencing on or after July 1, 1996, any amount received by a board of cooperative services pursuant to this section must be used to fund professional educator development in standards-based education, as implemented through part 10 of article 7 of this title, in each school district that is a member of such board and in any nonmember school district that chooses to participate in a professional educator development program with any board of cooperative services.

**Fact:** State priorities money: 45/45/10 distribution

> (b) The department of education shall distribute the remaining amount appropriated by the general assembly for the purposes of this section, after subtracting the amounts specified in paragraph (a) of this subsection (5), as follows:
> (I) Equally distribute forty-five percent to the BOCES that submit plans pursuant to subsection (1) of this section;
> (II) Distribute forty-five percent based on the total number of member school districts of the participating BOCES and nonmember school districts that participate with the BOCES as detailed in a memorandum of understanding entered into pursuant to subsection (3) of this section; and
> (III) Distribute ten percent based on the total number of students enrolled in the member school districts of the participating BOCES and enrolled in the nonmember school districts that participate with the BOCES as detailed in a memorandum of understanding entered into pursuant to subsection (3) of this section.

**Fact:** 2026 limits (S.B. 26-023)

> (1) A BOCES is not a statewide authorizer of programs or schools, except as permitted in section 22-33-104.3 or 22-30.7-106. A BOCES is a public entity, and a school or program operated by a BOCES is considered public.
> (2) Starting with the 2026-27 fiscal year, a BOCES shall not operate a school, program, subprogram, or campus outside the geographic boundaries of its school district members, except as permitted through the processes set forth in section 22-33-104.3 or 22-30.7-106.
> (3) Upon request from the department of education, a BOCES shall provide a copy of any agreement that demonstrates current membership or terms of service for the BOCES to the department of education.
> (4) This section does not impact the statewide supplemental online and blended learning program created in section 22-5-119.
> Source: L. 2026: Entire section added, (SB 26-023), ch. 181, p. 1063, § 24, effective May 28.

### A14. C.R.S. 22-7-1210.5 READ Act per-pupil money; 22-82.9-204 Healthy School Meals for All

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: Colorado Revised Statutes 2026 (posted October 2, 2026)
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: 22-7-1210.5 (1)(a); 22-82.9-204 (1)(a)
- File: crs2026-title-22.txt

**Fact:** READ Act per-pupil intervention money

> (1) (a) To distribute the money appropriated pursuant to section 22-7-1210 (4) for per-pupil intervention money, the department shall annually calculate the per-pupil amount by dividing the amount of money available by the total number of students enrolled in kindergarten and first, second, and third grades in public schools in the state who were identified as having significant reading deficiencies and received instructional services pursuant to READ plans in the budget year preceding the year in which the money is distributed. Subject to the requirements of this section, a local education provider may receive per-pupil intervention money in an amount equal to the calculated per-pupil amount multiplied by the number of students enrolled in kindergarten and first, second, and third grades in public schools operated by the local education provider who were identified as having significant reading deficiencies and received instructional services pursuant to READ plans in the budget year preceding the year in which the money is distributed.

**Fact:** Healthy School Meals for All

> (1) (a) There is created in the department the healthy school meals for all program through which each school food authority that chooses to participate in the program:
> (I) Offers eligible meals, without charge, to all students enrolled in the public schools that are served by the participating school food authority, participate in the national school lunch program or national school breakfast program, and for which the department may reimburse the participating school food authority pursuant to subsection (1)(b) or (1)(b.3) of this section;
> (II) Receives reimbursement for the meals as described in this subsection (1);

### A15. Financing Public Schools for FY 2026-27

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-09-03
- URL: https://content.leg.colorado.gov/publications/financing-public-schools-fy-2026-27
- Accessed: 2026-12-27
- Pinpoint: pages 1-9
- File: lcs-financing-fy27.txt

**Fact:** FY 2026-27 total about $10.2 billion, 54.7 percent state; initial appropriation

> Total program funding for public schools is expected to be about $10.2 billion in FY 2026-27. Of
> this amount, the state provides 54.7 percent, or about $5.6 billion, while local property and
> specific ownership taxes are projected to provide about $4.6 billion (45.3 percent). These totals
> reflect all bills adopted during the 2026 legislative session, and the changes discussed below.

**Fact:** Base $8,900.40; average per pupil $11,876 to $12,325

> Base per pupil funding was set at $8,900.40 for FY 2026-27, which reflects a 2.4 percent
> inflationary increase, as required by Amendment 23 and discussed below.
> Statewide average per pupil funding is expected to increase from $11,876 in FY 2025-26 to
> $12,325 in FY 2026-27.

**Fact:** State share funds: General Fund

> The General Fund is the primary source
> of state aid to schools, accounting for
> 78 percent of the state share, or
> $4.3 billion in FY 2026-27. The General
> Fund contribution to school finance
> decreased by $70 million compared to

**Fact:** State Education Fund and Kids Matter Account

> The State Education Fund (SEF) provides the next largest share at 18 percent, or $1.01 billion in
> FY 2026-27. This fund was created by Amendment 23 and receives a portion of state income tax
> that is exempt from the state’s TABOR limit. Money in the fund can only be spent for certain
> educational purposes specified in the state constitution.

**Fact:** Kids Matter Account amount

> The SEF appropriation also includes $212.3 million from the Kids Matter Account in the SEF. This
> account was created in House Bill 25-1320 and receives an amount equal to 65 percent of
> one-tenth of one percent of federal taxable income, beginning in FY 2026-27. Money in the
> account must only be used for total program funding and categorical programs and is subject to
> annual appropriation by the General Assembly.

**Fact:** State Public School Fund

> The State Public School Fund (SPSF) provides the remaining 4 percent, or $238.2 million, in
> FY 2026-27. This fund consists of interest earned by the Public School Fund (Permanent Fund),
> federal mineral leasing revenue dedicated by state law for public education, a portion of
> marijuana tax revenue, and any revenue that exceeds the cap on revenue to the Public School
> Capital Construction Assistance Fund.

**Fact:** Online and extended high school rate $10,732; TREP $7,104

> foundation funding under the new formula. The per pupil rate for online students and those in
> the P-TECH extended high school program increases by the same inflation rate, to $10,732, in FY
> 2026-27. Under HB 26-1357, the per pupil rate for students in the TREP program is set at $7,104

**Fact:** FY 2026-27 parameters, including five-year averaging in the 1994 formula

> ● phasing in 30 percent of the new formula;
> ● holding districts harmless to FY 2024-25 funding levels;
> ● utilizing three-year student count averaging in the new formula and five-year averaging in
> the old formula;
> ● elimination of the ASCENT program; and
> ● the formula changes made in SB 26-023 and HB 26-1357, as discussed below.

**Fact:** Cost of living factors delayed one year

> SB 26-023 delayed the implementation of the new district cost of living factors by one year. As a
> result, district total program for FY 2026-27 is calculated using the FY 2025-26 cost of living
> factors.

**Fact:** Categorical appropriations table, FY 2025-26 and FY 2026-27, dollars in millions

> Appropriations for Categorical Programs
> FY 2026-27
> Dollars in Millions
> Percent
> Categorical Program FY 2025-26 FY 2026-27 Change
> Change
> Special Education $388.7 $400.5 $11.8 3.0%
> English Language Proficiency $35.9 $36.5 $0.7 1.8%
> Transportation $73.0 $74.8 $1.8 2.5%
> Vocational Education $32.7 $32.7 $0.0 0.0%
> Gifted & Talented $16.8 $17.9 $1.1 6.3%
> Expelled & At-Risk Student Services $9.5 $9.5 $0.0 0.0%
> Small Attendance Center Aid $1.6 $1.6 $0.0 0.0%
> Comprehensive Health Education $1.1 $1.1 $0.0 0.0%
> Total $559.2 $574.6 $15.4 2.7%
> Source: Joint Budget Committee Staff.

### A16. Appropriations Report, Fiscal Year 2026-27

- Type: agency document
- Issuing body: Joint Budget Committee
- Date: FY 2026-27 (2026; no day printed in the pages read)
- URL: https://content.leg.colorado.gov/sites/default/files/FY26-27ApprRept_0.pdf
- Accessed: 2026-12-27
- Pinpoint: Department of Education summary, pages 36-41
- File: a-FY26-27ApprRept_0.txt

**Fact:** H.B. 26-1410 Long Bill: state share increase

> State share of total program: The bill includes an increase of $206.7 million for the state share of districts’ total
> program funding, including $109.2 million from the State Education Fund and $97.6 million from the State Public
> School Fund. Total program funding details are shown below.

**Fact:** FY 2026-27 Long Bill total program table (before S.B. 26-023 and H.B. 26-1364): FY 2025-26 adjusted, FY 2026-27, change

> FY 2026-27 School Finance Total Program Funding
> FY 2025-26 Adjusted
> FY 2026-27 Long Bill
> Item
> Appropriation
> (Current Law) Annual Change
> Local Share $4,633,283,691 $4,610,872,240 -$22,411,451
> State Share [1] $5,364,774,372 $5,571,520,196 $206,745,824
> General Fund 4,388,686,861 4,388,686,861 0
> Cash Funds - State Education Fund [2] 905,420,579 1,014,610,241 109,189,662
> Cash Funds - State Public School Fund 70,666,932 168,223,094 97,556,162
> Total Program $9,998,058,063 $10,182,392,436 $184,334,373
> [1] Includes $4,084,701 for Extended High School programs in FY 2026-27, which is calculated as part of the formula but
> shown in the Long Bill as a separate line item.
> [2] Of this amount, an estimated $213.3 million will be from the Kids Matter Account within the State Education Fund.

**Fact:** Categorical appropriations, exact dollars: FY 2025-26, FY 2026-27 Long Bill, change, percent

> Categorical Programs Increase (State Funding Only)
> FY 2025-26
> FY 2026-27 Long
> Change in State
> Percent
> Long Bill Line Item
> Appropriation
> Bill
> Funding
> Change
> Special Education - Children with Disabilities $388,694,798 $400,527,729 $11,832,931 3.0%
> English Language Proficiency Program 35,866,264 36,517,259 650,995 1.8%
> Public School Transportation 72,973,821 74,781,913 1,808,092 2.5%
> Career and Technical Education Programs 32,689,057 32,689,057 0 0.0%
> Special Education - Gifted and Talented Children 16,793,762 17,851,877 1,058,115 6.3%
> Expelled and At-risk Student Services Grant Program 9,473,039 9,473,039 0 0.0%
> Small Attendance Center Aid 1,606,548 1,606,548 0 0.0%
> Comprehensive Health Education 1,115,829 1,115,829 0 0.0%
> Total $559,213,118 $574,563,251 $15,350,133 2.7%

**Fact:** Healthy School Meals for All appropriation increase

> Year 1: The increase is $37.9 million cash funds from the Healthy School Meals for All Program Fund.
> The program adds $32.1 million to implement local school food purchasing grants, local school food purchasing
> technical assistance grants, and wage increases for school-based food service workers that take effect in FY
> 2026-27. The bill also increases funding for school meal reimbursements by $5.7 million, providing a total of
> $148.2 million for meals based on projected expenses. Finally, the bill adds $0.8 million and 1.7 FTE for related
> state administration, bringing the total appropriation for administration to $1.3 million to support 4.9 FTE,
> related operating and indirect costs, and a biennial audit.

**Fact:** Early literacy (READ Act): at least $34.0 million from the State Education Fund

> S.B. 26-1175 (State Education Fund READ Act & Teacher of the Year) repeals the Early Literacy Fund, which
> previously received a $34.0 million annual transfer from the State Education Fund. Beginning in FY 2026-27,
> statute requires appropriations of at least $34.0 million from the State Education Fund for early literacy
> programs.

**Fact:** Universal Preschool Program sits in the Department of Early Childhood; increased appropriation (line as printed)

> from the Preschool Programs Cash Fund for additional Universal Preschool Program caseload and a $7.3 million

### A17. S.B. 26-023 Final Fiscal Note, with Appendix A (district funding)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-07-17 (act signed; effective May 28, 2026)
- URL: https://leg.colorado.gov/bills/SB26-023
- Accessed: 2026-12-27
- Pinpoint: pages 8-15; Table 3; Appendix A
- File: sb26-023-final-fiscal-note.txt

**Fact:** Table 3: FY 2025-26 actual and FY 2026-27 estimated, whole dollars

> School Finance Funding Under SB 26-023
> Fiscal Year Pupil
> Count
> Per Pupil
> Funding Total Program State Share Local Share
> -16,014 FY 2025-26 Actual 841,862 $11,876 $9,998,058,063 $5,368,529,930 $4,629,528,133
> FY 2026-27 Estimated 825,849 $12,325 $10,178,856,871 $5,571,219,463 $4,607,637,409
> Change $449 $180,798,809 $202,689,533 -$21,890,724
> Percent Change -1.9% 3.8% 1.8% 3.8% -0.5%

**Fact:** FY 2027-28 preliminary estimate at enactment

> For FY 2027-28, total program is preliminarily estimated to be about $10.3 billion, of which
> $5.6 billion is state share and $4.7 billion is local share. This represents an increase of
> $115.7 million over FY 2026-27 funding, including increases of $75.1 million in state share and
> $43.7 million in local share.

**Fact:** Guarantee clarification: cost and the four districts affected

> • The clarification to the school district hold harmless provision increases total program by
> about $2.1 million, which impacts total program for four districts: Mesa ($1.5 million), Aspen
> ($605,000, primarily locally funded), Liberty ($10,500), and Hinsdale ($1,402).

**Fact:** Charter hold harmless estimates

> The hold harmless funding, paid by the state, is estimated at $3.4 million for 35 charter schools
> in FY 2026-27 and $6.5 million for 125 charter schools in FY 2027-28. Appendix B shows
> estimated hold harmless funding amounts for 35 charter schools in FY 2026-27.

**Fact:** Appendix A column headings (FY 2025-26: count, total, state, local, per pupil; FY 2026-27 the same; then changes)

> FY 2026-27 School Finance Act Funding Under SB26-023
> Compared to FY 2025-26
> County District
> Pupil
> FY 2025-26 Count Total Program State Share Local Share PPR
> FY 2026-27 Under SB26-023 Year Over Year Change
> Pupil
> Pupil
> Count Total Program State Share Local Share PPR
> Count Total Program State Share Local Share PPR

**Fact:** Appendix A row, PUEBLO PUEBLO CITY

> PUEBLO PUEBLO CITY 13,599 $163,687,034 $120,626,356 $43,060,679 $12,036 12,822 $163,687,034 $121,074,179 $42,612,855 $12,766 -777.3 $0 $447,823 -$447,823 $730

**Fact:** Appendix A row, DENVER DENVER

> DENVER DENVER 84,509 $1,030,737,221 $264,781,943 $765,955,278 $12,197 83,700 $1,053,958,949 $305,987,676 $747,971,273 $12,592 -809.0 $23,221,728 $41,205,733 -$17,984,005 $395

**Fact:** Appendix A row, SAGUACHE CENTER

> SAGUACHE CENTER 567 $8,077,824 $6,584,643 $1,493,181 $14,237 558 $8,429,327 $6,979,973 $1,449,355 $15,117 -9.8 $351,503 $395,330 -$43,827 $881

**Fact:** Appendix A row, PITKIN ASPEN

> PITKIN ASPEN 1,538 $23,605,261 $0 $23,605,261 $15,353 1,534 $23,851,144 $1,469 $23,849,675 $15,553 -4.0 $245,883 $1,469 $244,414 $200

**Fact:** Appendix A row, WELD PLATTE VALLEY

> WELD PLATTE VALLEY 1,126 $13,784,431 $0 $13,784,431 $12,246 1,123 $14,400,959 $1,077 $14,399,881 $12,823 -2.5 $616,527 $1,077 $615,450 $576

**Fact:** Appendix A row, ROUTT STEAMBOAT

> ROUTT STEAMBOAT SPRING 2,622 $31,421,093 $19,726,377 $11,694,716 $11,984 2,516 $31,727,969 $20,183,092 $11,544,877 $12,611 -106.1 $306,876 $456,715 -$149,839 $627

**Fact:** Appendix A row, STATE TOTAL

> STATE TOTAL 841,862 $9,998,058,063 $5,368,529,930 $4,629,528,133 $ 11,876 825,849 $10,178,856,871 $5,571,219,463 $4,607,637,409 $12,325 -16,013.6 $180,798,809 $202,689,533 -$21,890,724 $449

### A18. H.B. 25-1320 Final Fiscal Note, Appendix B (FY 2024-25 actual total program by district)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2025-07-11
- URL: https://leg.colorado.gov/sites/default/files/documents/2025A/bills/fn/2025a_hb1320_f1.pdf
- Accessed: 2026-12-27
- Pinpoint: Appendix B
- File: a-2025a_hb1320_f1.txt

**Fact:** Appendix B column headings

> FY 2025-26 School Finance Funding Comparison with FY 2024-25
> HB25-1320 Enacted Bill
> District total program amounts include any state Charter School Institute schools geographically located in the district.
> District total program with both HB25-1320 and SB25-315 is available here: https://leg.colorado.gov/agencies/legislative-
> council-staff/school-finance
> FY 2025-26
> FY 2024-25 Total Program Change from
> County District Actual Total Program Under HB25-1320 FY 2024-25

**Fact:** Row, PUEBLO PUEBLO CITY: FY 2024-25 actual, FY 2025-26, change

> PUEBLO PUEBLO CITY $163,687,034 $163,687,034 $0

**Fact:** Row, DENVER DENVER: FY 2024-25 actual, FY 2025-26, change

> DENVER DENVER $1,002,592,495 $1,029,428,091 $26,835,596

**Fact:** Row, SAGUACHE CENTER: FY 2024-25 actual, FY 2025-26, change

> SAGUACHE CENTER $7,821,202 $8,201,588 $380,385

**Fact:** Row, PITKIN ASPEN: FY 2024-25 actual, FY 2025-26, change

> PITKIN ASPEN $23,259,673 $23,689,245 $429,571

**Fact:** Row, WELD PLATTE VALLEY: FY 2024-25 actual, FY 2025-26, change

> WELD PLATTE VALLEY $13,151,937 $13,846,354 $694,417

**Fact:** Row, ROUTT STEAMBOAT SPRINGS: FY 2024-25 actual, FY 2025-26, change

> ROUTT STEAMBOAT SPRINGS $30,596,906 $31,163,752 $566,846

**Fact:** Row, STATE TOTAL: FY 2024-25 actual, FY 2025-26, change

> STATE TOTAL $9,778,950,899 $10,036,070,748 $257,119,849

### A19. S.B. 25-113 Initial Fiscal Note, Appendix A (FY 2024-25 mid-year funding by district)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2025-02-03 (appendix prepared 2025-01-30); introduced-bill version
- URL: https://leg.colorado.gov/sites/default/files/documents/2025A/bills/fn/2025a_sb113_00.pdf
- Accessed: 2026-12-27
- Pinpoint: Appendix A
- File: a-2025a_sb113_00.txt

**Fact:** Column headings

> FY 2024-25 School Finance Funding with Mid Year Adjustment
> Funded Pupil
> County District

**Fact:** Row, PUEBLO PUEBLO CITY

> PUEBLO PUEBLO CITY 14,153 $163,687,034 $126,810,337 $36,876,698 $11,565

**Fact:** Row, DENVER DENVER

> DENVER DENVER 85,191 $1,002,592,495 $282,834,019 $719,758,476 $11,769

**Fact:** Row, SAGUACHE CENTER

> SAGUACHE CENTER 577 $7,821,202 $6,527,428 $1,293,774 $13,553

**Fact:** Row, PITKIN ASPEN

> PITKIN ASPEN 1,569 $23,259,673 $357 $23,259,317 $14,822

**Fact:** Row, WELD PLATTE VALLEY

> WELD PLATTE VALLEY 1,113 $13,151,937 $933 $13,151,004 $11,815

**Fact:** Row, ROUTT STEAMBOAT SPRINGS

> ROUTT STEAMBOAT SPRINGS 2,661 $30,596,906 $18,854,940 $11,741,966 $11,497

**Fact:** Row, STATE TOTAL

> STATE TOTAL 853,384 $9,773,152,749 $5,586,413,876 $4,186,738,872 $11,452

### A20. Staff Budget Briefing FY 2027-28, Department of Education, Public School Finance and Categorical Programs

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-12-03
- URL: https://content.leg.colorado.gov/sites/default/files/fy2027-28_edubrf2.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 7-28
- File: a-fy2027-28_edubrf2.txt

**Fact:** Old and new formula structure: multiplicative and additive

> 2025-26 and phased in over several years. The biggest difference between the old and new formulas is that the
> 1994 formula structure is multiplicative, meaning that the district adjustments made to the base for the cost of
> living and size factors flow through to the amount of funding that districts receive for the other factors. The new
> formula is additive, meaning that each factor is calculated directly using the base per pupil amount in the new
> formula, and then funding for each factor is additively summed to calculate district total program funding.

**Fact:** Old formula factors; budget stabilization factor FY 2008-09 through FY 2023-24

> underlying structure of the formula was not changed until the passage of HB 24-1448 (New Public School
> Finance Formula). For FY 2024-25, the old formula included the following factors: cost of living, size, at-risk,
> English language learner (ELL), and rural. Additionally, from FY 2008-09 through FY 2023-24 the General
> Assembly used the budget stabilization factor (BSF) to reduce districts’ total program funding to a specified total
> amount based on available state revenues.

**Fact:** Minimum per pupil $10,792 and nine districts, FY 2024-25

> The old formula required a minimum level of per-pupil funding ($10,792 per pupil for FY 2024-25 after the
> application of the budget stabilization factor), regardless of the impact of the above factors. Nine districts
> received funding based on minimum per-pupil funding in FY 2024-25.

**Fact:** Guarantee: twenty-nine districts held harmless in FY 2026-27

> • For FY 2025-26 and FY 2026-27, districts receive the greater of their actual FY 2024-25 total program or their
> phased-in total program under the new formula. Twenty-nine districts are being held harmless in FY 2026-
> 27; this number may change with mid-year adjustment data.

**Fact:** Key data: funded pupils, base, average, total program, FY 2024-25, FY 2025-26, FY 2026-27 initial

> Total Program Funding: Key Data
> FY 2026-27 Initial
> Description FY 2024-25 Total Program Funding FY 2025-26
> Approp.
> Funded Pupil Count 853,934 841,862 825,849
> Annual Percent Change -0.7% -1.4% -1.9%
> Statewide Base Per Pupil Funding $8,496 $8,692 $8,900
> Annual Percent Change 5.2% 2.3% 2.4%
> Statewide Average Per Pupil Funding $11,452 $11,876 $12,325
> Annual Percent Change 7.3% 3.7% 3.8%
> $9,778,950,899 $9,998,058,063 $10,178,856,871
> Annual Percent Change 6.6% 2.2% 1.8%

**Fact:** Local and state share, whole dollars

> Local Share of Total Program Funding $4,186,738,872 $4,629,528,133 $4,607,637,408
> Annual Percent Change 0.2% 10.6% -0.5%
> State Share of Total Program Funding $5,592,212,027 $5,368,529,930 $5,571,219,463
> Annual Percent Change 11.9% -4.0% 3.8%

**Fact:** Governor's FY 2027-28 request by fund; also prints the FY 2026-27 fund split

> FY 2027-28 Governor's Request
> FY 2026-27
> FY 2027-28 R1
> Total FY 2027-28
> Item
> Funded Pupil Count 825,849 810,915 Local Share $4,607,637,409 $4,665,000,000 State Share 5,571,219,462 5,725,939,818 General Fund 4,318,686,861 4,443,686,861 Total Program Funding $10,178,856,871 $10,390,939,818 Appropriation
> Requested Change
> SEF Ending Balance Request

**Fact:** Categorical minimum increase for FY 2026-27 at 2.4 percent

> by at least the rate of inflation. For example, the calendar year 2025 percentage change in the Denver-Aurora-
> Lakewood consumer price index was 2.4 percent, so the General Assembly was required to increase state
> funding for categorical programs in FY 2026-27 by at least $13.4 million. The FY 2026-27 appropriation actually
> totaled $15.4 million, exceeding the minimum requirement by $1.9 million.

**Fact:** Special education: Tier A per pupil rate $1,928 (FY 2026-27), $2,005 (FY 2027-28)

> CDE’s response to an annual request for information correctly calculates a required Tier A increase of $15.7
> million and Tier B increase of $4.8 million, for a total of $20.5 million. The Tier A increase is based on a per pupil
> rate of $2,005 for FY 2027-28 (increased by 4.0 percent from $1,928) and an estimated 2.6 percent increase in
> the number of Tier A students. The Tier B increase is calculated by increasing amounts provided in Section 22-

**Fact:** Special education: Tier B prorated to $5,637 in FY 2026-27

> multiplied by the total current year special education appropriation. In FY 2026-27, Tier B funding was prorated

### A21. December 2026 Economic and Revenue Forecast, School Finance Outlook

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-12-18
- URL: https://content.leg.colorado.gov/sites/default/files/2026-12/dec2026-forecast-for-web-accessible.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 4-5 and 34-40
- File: a-dec2026-forecast-for-web-accessible.txt

**Fact:** Enrollment FY 2026-27: 801,581 student full-time equivalent

> Enrollment in the current school year totaled 801,581 student FTE, a decrease of 2.2 percent, or
> 18,012 student FTE, compared to the prior year. Enrollment decreased due to declining net

**Fact:** Current-year state aid requirement about $14 million lower

> FY 2026-27 state share. Relative to last year’s appropriation, the FY 2026-27 requirement for
> state aid has decreased by just over $14 million. This is because:
> ● total program requirements have decreased by nearly $53 million; and
> ● revenue available for the local share decreased by nearly $39 million.

**Fact:** FY 2027-28 state aid up about $196 million

> FY 2027-28 state share. For FY 2027-28, the state aid requirement is expected to increase by
> about $196 million on a year-over-year basis because:
> ● total program requirements are projected to increase by nearly $125 million relative to
> current year levels, due to updated inflation, enrollment estimates, and policy changes; this
> estimate incorporates an increase in the phase-in percentage for the 2024 school finance
> formula; and
> ● revenue available for the local share is projected to decrease by just over $71 million relative
> to the current year.

**Fact:** Total program now $10.126 billion against $10.179 billion appropriated; shares (chart labels, dollars in millions)

> Change in Expectations for School Finance Funding, FY 2026-27
> Dollars in Millions
> FY 2026-27 Appropriation
> Total Program: $10.179 billion
> Current Expectations
> Total Program: $10.126 billion
> State Aid
> $6,000
> $5,000
> $4,000
> $3,000
> $2,000
> $1,000
> $-
> State Aid
> $14 million
> $5,571 $5,557
> Local Share
> $4,608 Local Share
> $39 million

**Fact:** Three-year averaging effect

> The accelerating enrollment decline has significantly increased the impact of multi-year
> enrollment averaging on the funded pupil count. For FY 2026-27, the new formula uses
> three-year student count averaging. At the time of the initial appropriation, the impact of
> averaging was about 12,760 student FTE, meaning that the projected funded pupil count was
> more than 12,760 FTE above projected FY 2026-27 FTE enrollment. With actual student counts,
> the estimated impact of averaging has increased to nearly 19,930 student FTE, a 56 percent
> increase. This increase tempers the decline in funded pupil count.

**Fact:** FY 2027-28: base inflation 3.9 percent; funded pupil count down about 21,000

> Total program funding requirements are expected to increase by about $125 million between
> FY 2026-27 and FY 2027-28, nearly a $480 increase in per pupil funding. Inflation expectations
> for 2026 have increased to 4.0 percent; however, the inflationary increase in the base per pupil
> funding amount will be 3.9 percent under House Bill 26-1364. The estimated funded pupil count
> is expected to decrease by just over 21,000 pupils on a year-over-year basis, due to both
> declining enrollment and the shift from three-year student count averaging to the new
> smoothing calculation created in Senate Bill 26-023.

**Fact:** Pause conditions and the FY 2027-28 finding

> House Bill 24-1448 created a new school finance formula to distribute funding to school
> districts. As amended by House Bill 25-1320 and Senate Bill 26-023, the new formula is phased
> in over seven years through FY 2031-32. Implementation of the formula is paused if any of the
> following conditions are met:
> ● the change in local share of total program is less than inflation minus 2 percent over the
> prior year in a property tax assessment year;
> ● the local share decreases by at least 2 percent in a property tax non-assessment year; or
> ● the March revenue forecast used by the JBC for the budget predicts that the income tax
> diversion to the SEF will decrease by 5 percent or more in the current or next budget year.
> Based on current local share totals, the local share declined by 1.3 percent in the 2026
> non-reassessment year, and thus, does not trigger an implementation pause. The year-over-year
> change in local share for FY 2027-28 (the 2027 reassessment year), however, is projected to
> be -1.6 percent, well below the projected 1.9 percent trigger threshold (3.9 percent inflation
> December 2026 School Finance Outlook Page 36
> minus 2 percent). Local share totals for FY 2027-28 will be updated as part of the December
> 2027 forecast to determine if a freeze in implementation is required.
> Additionally, the income tax diversion to the SEF is expected to increase by 3.2 percent in
> FY 2026-27 and 3.1 percent in FY 2027-28. As a result, these changes are not expected to require
> a pause in the implementation of the new formula. Expectations for SEF diversions will be

**Fact:** Three state share scenarios include a freeze at 45 percent

> Scenario 2 (Formula Freeze). Scenario 2 contemplates a freeze in new formula implementation
> at the 45 percent level beginning in FY 2027-28 because of the projected year-over-year decline
> in the local share in that fiscal year. Scenario 2 assumes the General Fund contribution to school
> finance is grown by 2.6 percent annually, translating to an average annual increase of about
> $118 million over four years.

**Fact:** Locale corrections for Delta, Steamboat and Lake; FY 2027-28 parameters

> ● 45 percent implementation;
> ● student count smoothing;
> ● use of the same funded pupil count in both the old and new formulas;
> ● holding districts harmless to their old formula total program plus one percent;
> ● cost of living factors determined using the 2025 cost of living study completed by LCS and
> the methodology established in HB 24-1448;
> ● correction of locale designations for three districts (Delta, Steamboat, and Lake) beginning in
> FY 2026-27.

**Fact:** No FY 2026-27 mid-year change yet; true-up by supplemental bill

> This data combines to provide the best estimate for the state’s obligation for state equalization
> payments for both the current and subsequent fiscal years. Final true up for the FY 2026-27
> appropriation for state aid will occur through passage of a mid-year supplemental bill for CDE.
> The appropriation for state aid in FY 2027-28 will be made through passage of the 2027 Long
> Bill and the 2027 School Finance Act.

### A22. Staff Figure Setting FY 2026-27, Public School Finance and Categorical Programs

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-02-19 (staff recommendation, not enacted figures)
- URL: https://content.leg.colorado.gov/sites/default/files/FY2026-27_edufig2.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 11-13, 26-45 (line item descriptions)
- File: a-FY2026-27_edufig2.txt

**Fact:** Special education tiers as administered

> • "Tier A": Administrative units receive $1,750 for each child with a disability who was reported on the prior
> year special education count. Senate Bill 22-127 (Special Education Funding) increased Tier A funding from
> $1,250 to $1,750 per student beginning in FY 2022-23. In addition, that bill requires Tier A funding to
> increase annually based on inflation beginning in FY 2024-25. For FY 2025-26, districts received $1,883 per
> identified student.

**Fact:** English language learner funding share, old and new formula

> factor accounted for 0.6 percent of total formula funding in FY 2024-25 under the old formula. When the
> new formula is fully implemented, the ELL factor is estimated to account for 1.6 percent of formula funding.

**Fact:** Transportation reimbursement

> This line item provides state funding to reimburse school districts for a portion of the costs incurred to transport
> students. Pursuant to statute, and subject to available appropriations, each district is eligible to receive
> reimbursement equal to $0.3787 per-mile-traveled plus 33.87 percent of its total transportation-related costs
> (excluding capital outlay expenses) in excess of the per-mile-traveled reimbursement. Districts are authorized to

**Fact:** Career and technical education reimbursement (article 8 of title 23)

> The State Board for Community Colleges and Occupational Education is responsible for approving career and
> technical education programs, as well as distributing state funds to school districts with students enrolled in
> approved programs [see Article 8 of Title 23, C.R.S.]. The state funds are distributed to school districts to
> partially reimburse costs related to personnel, books and supplies, and equipment for approved programs.
> Specifically, state funding is available to a district if its approved program cost per full-time equivalent student
> exceeds 70 percent of the district's per pupil operating revenues for the same fiscal year. A district is eligible to
> receive reimbursement for 80 percent of the first $1,250 in "excess costs" incurred, and 50 percent of any excess
> costs above $1,250.

**Fact:** Gifted and talented distributions

> State distributions may be used for universal screening of students, employing a gifted education coordinator,
> teacher salaries for appropriately licensed and endorsed personnel, programming options and counseling
> related to serving gifted children, materials used in serving gifted children, professional development for
> personnel who serve gifted children, and direct administrative costs incurred in implementing the gifted
> education program. In order to receive funding, an administrative unit (district, multi-district administrative unit,
> or board of cooperative service) must submit a comprehensive program plan and annual proposed budget for
> gifted education identification, programming, personnel, and accountability. The Department uses the
> appropriation: (a) for administrative unit per pupil distributions; (b) for "hold-harmless" allocations for certain
> rural school districts and boards of cooperative services that provide services to multiple school/rural districts;
> (c) to support ten regional grants for gifted education consultants and professional development; and (d) for
> state administration.
> Statutory Authority: Sections 22-20-204 and 22-20-205, C.R.S.

**Fact:** Comprehensive health education grants

> This line item provides funding for grants to school districts, facility schools, and boards of cooperative services
> to implement local comprehensive health education and student wellness programs, and for 1.0 FTE to
> administer the program and perform the duties required by the act. The Department of Education works with
> the Department of Public Health and Environment to review applications for state funding, and the State Board
> of Education allocates available funds.

**Fact:** Extended high school line, FY 2026-27 (rate before the later inflation revision)

> This line item was first included in the FY 2024-25 Long Bill to split out the portion of the state share of districts’
> total program funding that is attributable to extended high school programs. Extended high school pupils are
> funded at a flat rate ($10,721 per pupil for FY 2026-27) that increases by inflation every year. The estimated FY
> 2026-27 cost of this line is $4.1 million. Of this amount, $2.7 million is for Teacher Recruitment Education and
> Preparation (TREP) and $1.4 million is for Pathways in Technology Early College High Schools (P-TECH). Senate

### A23. H.B. 24-1448 School Finance Formula Sustainability Plan

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-02-19 (staff working document)
- URL: https://content.leg.colorado.gov/sites/default/files/fy2026-27_Sustainability%20Plan_0.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 2-5
- File: a-fy2026-27_Sustainability-Plan_0.txt

**Fact:** Staff finding on sustainability

> In staff’s opinion, the General Assembly should assume that implementing the new school finance formula
> pursuant to current law will not be sustainable unless the outlook for the rest of the budget improves
> significantly. Staff recommends the General Assembly pass legislation to implement one or more cost reduction

**Fact:** Scenario summary

> Scenario Summary Comparison
> Avg GF Increase
> Avg GF Increase
> Lowest Ending
> Scenario Description
> ($ millions)
> (%)
> SEF Balance
> 1 Current law $171.4 3.1% $100.0
> 2 6-year timeline, take SOT, 2-year averaging starting FY28 $158.3 2.9% $348.9
> 3 6-year timeline, take SOT, continue 3-year averaging $158.3 2.9% $286.2
> 4 Current law timeline, no extra SOT, 1-year pause FY28 $144.5 2.7% $100.0
> 5 Current law timeline, no extra SOT, 2-year averaging FY28 $157.5 2.9% $100.0

### A24. 2023 School District Cost of Living Study memo, appendix

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2024 (cover page text did not extract legibly; file name says 2024)
- URL: https://content.leg.colorado.gov/sites/default/files/2024_cost_of_living_study_memo_with_map_and_appendix-accessible.pdf
- Accessed: 2026-12-27
- Pinpoint: Appendix, pages 6 on
- File: a-2024_cost_of_living_study_memo_with_map_and_appendix-accessible.txt

**Fact:** Column headings (as extracted: housing, transportation, goods, taxes, cost of living, 2023 based on where employees live, 2021 same, percent change, factor increase)

> 2023 School District Cost-of-Living Study Results
> 2023 Cost of
> Living Based
> 2021 Cost of
> on Where
> Living Based
> Districts with Cost
> Housing
> Transportation
> Goods &
> Taxes &
> Cost of
> Employees Live
> on Where
> Percent
> of Living Factor
> ID County School District
> Costs /1

**Fact:** Row 40 Denver Denver

> 40 Denver Denver $ 26,043 $ 12,021 $ 16,673 $ 13,736 $ 68,473 $ 66,895 $ 62,209 7.53% increase

**Fact:** Row 132 Pitkin Aspen

> 132 Pitkin Aspen $ 45,454 $ 11,452 $ 20,421 $ 10,978 $ 88,305 $ 80,514 $ 69,655 15.59% increase

**Fact:** Row 137 Pueblo Pueblo City

> 137 Pueblo Pueblo City $ 17,656 $ 11,347 $ 18,205 $ 13,684 $ 60,892 $ 61,421 $ 56,533 8.65% increase

**Fact:** Row 145 Routt Steamboat

> 145 Routt Steamboat Springs $ 25,842 $ 11,400 $ 19,962 $ 13,684 $ 70,887 $ 70,473 $ 63,513 10.96% increase

**Fact:** Row 149 Saguache Center

> 149 Saguache Center $ 10,477 $ 10,596 $ 17,508 $ 13,684 $ 52,265 $ 55,347 $ 52,980 4.47% no change

**Fact:** Row 169 Weld Platte Valley

> 169 Weld Platte Valley RE-7 $ 17,388 $ 11,906 $ 17,523 $ 13,684 $ 60,500 $ 61,649 $ 57,510 7.20% increase

**Fact:** Row 20 Baca Springfield (lowest 2023 labor-pool-adjusted amount of the 178 rows)

> 20 Baca Springfield $ 10,636 $ 9,978 $ 17,812 $ 13,684 $ 52,110 $ 52,598 $ 50,415 4.33% no change

Note: 22-54-103.5 (11)(c)(I) makes the FY 2026-27 factor = the district amount (second-to-last dollar column) divided by the minimum district amount, minus one, capped at 23 percent. The memo does not print the factors.

### A25. 2025 School District Cost of Living Study memo

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-02-05
- URL: https://content.leg.colorado.gov/sites/default/files/2026-03/2026-cost-of-living-study-memo-with-appendix-accessible.pdf
- Accessed: 2026-12-27
- Pinpoint: pages 1-2 and appendix (used from FY 2027-28; see S.B. 26-023)
- File: a-2026-cost-of-living-study-memo-with-appendix-accessible.txt

**Fact:** 1994-formula factors ratchet; 2024-formula factors can fall

> increased in all 178 school districts in the state. In 125 of these districts, the change in the cost
> of living from 2023 to 2025 was large enough to increase the cost of living factor used in the old
> school finance funding formula. Factors used in the new formula are re-normalized every two
> years to the minimum total district cost, and may increase, decrease, or remain unchanged.
> Factors under the new formula increased for 94 districts, decreased for 64 districts and were
> unchanged in 20 districts.

**Fact:** Row 40 Denver Denver (2025 study; for FY 2027-28)

> 40 Denver Denver $ 26,043 $ 12,021 $ 16,673 $ 13,736 $ 68,473 $ 75,973 $ 66,895 13.57% no change No Change

**Fact:** Row 132 Pitkin Aspen (2025 study; for FY 2027-28)

> 132 Pitkin Aspen $ 45,454 $ 11,452 $ 20,421 $ 10,978 $ 88,305 $ 97,196 $ 80,514 20.72% increase No Change

**Fact:** Row 137 Pueblo Pueblo City (2025 study; for FY 2027-28)

> 137 Pueblo Pueblo City $ 17,656 $ 11,347 $ 18,205 $ 13,684 $ 60,892 $ 68,524 $ 61,421 11.56% no change Decrease

**Fact:** Row 145 Routt Steamboat (2025 study; for FY 2027-28)

> 145 Routt Steamboat Springs $ 25,842 $ 11,400 $ 19,962 $ 13,684 $ 70,887 $ 79,919 $ 70,473 13.40% no change No Change

**Fact:** Row 149 Saguache Center (2025 study; for FY 2027-28)

> 149 Saguache Center $ 10,477 $ 10,596 $ 17,508 $ 13,684 $ 52,265 $ 64,956 $ 55,347 17.36% increase Increase

**Fact:** Row 169 Weld Platte Valley (2025 study; for FY 2027-28)

> 169 Weld Platte Valley RE-7 $ 17,388 $ 11,906 $ 17,523 $ 13,684 $ 60,500 $ 70,970 $ 61,649 15.12% no change Decrease

### A26. Year Over Year district run, introduced S.B. 24-188 (1994 formula inputs)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2024-03-25 (estimates for FY 2024-25; introduced bill, not final)
- URL: https://content.leg.colorado.gov/sites/default/files/images/year_over_year_district_run.pdf
- Accessed: 2026-12-27
- Pinpoint: district rows
- File: lcs-district-run-fy25.txt

**Fact:** Parameters and column headings

> Introduced Senate Bill 24-188
> FY 2023-24 (current year actual) Compared with FY 2024-25 (next year proposed)
> Base Per Pupil Increase
> $419.97 Minimum per pupil $10,792 (95% of state avg per pupil funding)
> Base
> $8,496.38 Online/ASCENT Per Pupil $10,244
> (1) (2) (3) (4) (5) (6) (7) (8) (9) (10) (11) (12)
> FUNDED COST OF PERSONNEL GRAND TOTAL PROPERTY +
> PUPIL SIZE LIVING COSTS AT-RISK TOTAL FUNDING STATE PROPERTY SPECIFIC MILL ASSESSED
> COUNTY DISTRICT COUNT FACTOR FACTOR FACTOR COUNT FUNDING PER PUPIL AID TAX OWNER TAX LEVY VALUE

**Fact:** PUEBLO PUEBLO CITY: FY 2023-24 actual and FY 2024-25 proposed

> PUEBLO PUEBLO CITY
> 1. FY 2023-24 ACTUAL 14,492.9 1.0297 1.177 89.10% 11,953.1 $157,246,913 $10,850 $120,831,851 $33,282,608 $36,415,062 27.000 $1,232,689,189
> 2. FY 2024-25 PROPOSED 14,178.9 1.0297 1.178 89.08% 11,759.2 $164,616,324 $11,610 $121,186,199 $40,203,697 $43,430,125 27.000 $1,489,025,810

**Fact:** DENVER DENVER: FY 2023-24 actual and FY 2024-25 proposed

> DENVER DENVER
> 1. FY 2023-24 ACTUAL 84,847.5 1.0297 1.245 90.50% 53,053.6 $931,535,280 $10,979 $216,156,221 $679,843,069 $715,379,059 27.000 $25,179,372,911
> 2. FY 2024-25 PROPOSED 83,844.0 1.0297 1.246 90.50% 52,550.9 $984,605,908 $11,743 $204,868,666 $743,135,172 $779,737,242 27.000 $27,523,524,873

**Fact:** SAGUACHE CENTER: FY 2023-24 actual and FY 2024-25 proposed

> SAGUACHE CENTER
> 1. FY 2023-24 ACTUAL 577.5 1.2141 1.092 82.88% 535.7 $7,055,012 $12,216 $5,765,705 $1,110,803 $1,289,307 27.000 $41,140,841
> 2. FY 2024-25 PROPOSED 574.6 1.2147 1.092 82.87% 527.2 $7,751,230 $13,490 $6,314,551 $1,252,819 $1,436,679 27.000 $46,400,712

**Fact:** PITKIN ASPEN: FY 2023-24 actual and FY 2024-25 proposed

> PITKIN ASPEN
> 1. FY 2023-24 ACTUAL 1,586.6 1.0914 1.650 85.95% 103.5 $22,022,860 $13,881 $0 $21,451,185 $22,022,860 4.007 $5,353,427,630
> 2. FY 2024-25 PROPOSED 1,562.4 1.0927 1.652 85.93% 103.1 $23,147,063 $14,815 $0 $22,558,237 $23,147,063 3.926 $5,746,041,090

**Fact:** WELD PLATTE VALLEY: FY 2023-24 actual and FY 2024-25 proposed

> WELD PLATTE VALLEY
> 1. FY 2023-24 ACTUAL 1,093.0 1.1179 1.176 84.48% 595.7 $12,131,574 $11,099 $0 $11,538,515 $12,131,574 2.763 $4,176,082,130
> 2. FY 2024-25 PROPOSED 1,089.1 1.1182 1.177 84.47% 592.9 $12,923,250 $11,866 $0 $12,312,399 $12,923,250 4.262 $2,889,173,310

**Fact:** ROUTT STEAMBOAT SPRINGS: FY 2023-24 actual and FY 2024-25 proposed

> ROUTT STEAMBOAT SPRINGS
> 1. FY 2023-24 ACTUAL 2,695.5 1.0478 1.270 86.51% 547.5 $28,509,663 $10,577 $17,634,593 $9,909,600 $10,875,070 5.772 $1,716,839,876
> 2. FY 2024-25 PROPOSED 2,658.9 1.0483 1.272 86.49% 531.0 $30,565,461 $11,496 $19,280,488 $10,290,538 $11,284,972 5.501 $1,870,666,729

### A27. School Finance in Colorado 2026 (handbook)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026 (describes FY 2025-26; predates S.B. 26-023)
- URL: https://content.leg.colorado.gov/publications/2026-school-finance-handbook
- Accessed: 2026-12-27
- Pinpoint: phase-in section
- File: lcs-handbook-2026.txt

**Fact:** Handbook statement of the phase-in and guarantee (superseded in part)

> 2) Apply Phase In and Hold Harmless
> Districts receive the greater of either their phased in total program (a portion of the difference between
> the total funding amounts calculated under the 2024 Act and 1994 Act) or their hold harmless amount
> (see page 17).
> 3) Determine the Local Share of Funding
> The local government share of funding comes from property tax and specific owner tax collections from

## Not found

- District-level inputs for FY 2026-27 or FY 2025-26 under either formula (funded pupils by part, at-risk, English language learner and special education counts, size factor, certified cost of living factor, locale designation, rural funding) and each district's 1994-formula total and 2024-formula total. Checked: the S.B. 26-023, H.B. 25-1320, H.B. 24-1448 and S.B. 25-113 fiscal notes (totals only), the December 2026 briefing, February 2026 figure setting, the December 2026 forecast, the handbook and both cost of living memos.
- A final-version district appendix for S.B. 25-113 (the final note refers to Appendix A; none extracted). A18 gives FY 2024-25 actuals from H.B. 25-1320.
- H.B. 26-1174 fiscal note: the guessed address returned 404; no other address tried. S.B. 25-113's district appendix used here is the introduced version.
- Statewide cost of each formula by component for FY 2026-27. Only the English language learner shares (A22) were found.
- FY 2026-27 inflation-adjusted rural funding rates and online rate under 22-54-104 (the $10,732 in A15 is the only FY 2026-27 rate printed).
- A current source for FY 2026-27 English language proficiency and transportation per-pupil or per-district amounts.
- ArcGIS "Colorado School Finance FY26" map (linked from the school finance data page): experience.arcgis.com has no robots.txt (404) and www.arcgis.com allows; services3.arcgis.com answered its robots.txt request with 403, so no data was taken from it. The layer's field list shows only funded pupil count, per-pupil funding, state share, at-risk percentage, override revenue and assessed value per pupil, not the formula inputs.

## Needed from the owner

1. From the Colorado Department of Education (www.cde.state.co.us, not requested): the FY 2026-27 district-by-district total program calculation under both formulas (the School Finance funding worksheets), with each district's funded pupil count, pupil enrollment for three years, at-risk, English language learner and special education counts, size and cost of living factors, locale designation, 1994 total, 2024 total and resulting total program. I have not seen the file name. Needed most for Pueblo City; also Denver, Center, Aspen, Platte Valley (Weld County) and Steamboat Springs.
2. Or an export from the Legislative Council Staff simulator, https://co-lcs.shinyapps.io/co_school_finance/ (robots.txt disallows automated clients), for the same six districts.
3. The certified FY 2025-26 cost of living factors (both formulas), if the files above do not include them.

## Conflicts

1. **FY 2026-27 total program.** Long Bill table (A16): $10,182,392,436, state $5,571,520,196. S.B. 26-023 (A17, A20): $10,178,856,871, state $5,571,219,463 (A20 prints $5,571,219,462 in one table), local $4,607,637,409 ($4,607,637,408 in another). December forecast (A21): $10.126 billion current expectation, not yet enacted. Statute floor (A2) is $10,178,856,871.
2. **FY 2024-25 statewide total.** $9,773,152,749 (statute floor and S.B. 25-113 introduced appendix) against $9,778,950,899 (H.B. 25-1320 "actual", A18, A20). The six district rows agree between A18 and A19.
3. **Pause condition for FY 2027-28.** A1 says the conditions apply when a December forecast "estimate[s]" they "will occur". A21 projects a local share change of -1.6 percent against a 1.9 percent threshold, yet says the December 2027 forecast "will be updated ... to determine if a freeze in implementation is required". A21 does not say the pause is now in effect. Check before stating either way.
4. **Handbook** (A27) predates S.B. 26-023; the statute (A1) controls on the guarantee where the 2024 amount is lower.
5. **Extended high school rate FY 2026-27:** $10,721 (A22; also in A20's line-item detail) against $10,732 (A15; also A20's formula description) after H.B. 26-1364 changed the inflation figure.
6. **Special education inflation basis:** A15 and A20 treat FY 2026-27 inflation as 2.4 percent; A16 says the categorical minimum used 2.3 percent ($12.9 million), A20 says $13.4 million at 2.4 percent.
7. **Averaging under the 1994 formula:** statute and A15 allow five years; A20's table of averaging rules (four-year and fewer) concerns the 2024 formula.
8. **22-54-103.5 (4)(d.5)(III)** refers to "subsection (4)(b)(II)" where the context is (4)(d.5)(II). Quoted law is left as printed.

## Leads for the writer (checked in the sources above)

- Pueblo City's FY 2026-27 total ($163,687,034) equals its FY 2025-26 and FY 2024-25 totals (A17, A18, A19), while its count fell. 22-54-103.3 (3)(b) is the guarantee. That the guarantee sets the amount is an inference from these equal figures; no source read names Pueblo City as a guarantee district.
- There is no 95 percent charter funding rule in the current text of 22-30.5-112; charter amounts are now set by the phase-in calculation (A11).

# Part B: revenue, property tax and reform history


Gathered 2026-12-27. Current year is FY 2026-27. Statutes and constitution are quoted from the 2026 Colorado Revised Statutes (C.R.S.) text files of the Office of Legislative Legal Services (OLLS). Statements marked "computed" or "Researcher note" are mine, not the source's. LCS = Legislative Council Staff; JBC = Joint Budget Committee. News sources are labeled secondary.


## Constitution

### B1. Colorado Constitution, article IX (education)

- Type: statute
- Issuing body: Office of Legislative Legal Services (C.R.S. 2026)
- Date: 2026
- URL: https://olls.info/crs/crs2026-title-00.htm (accessed 2026-12-27)
- Pinpoint: art. IX, sections 2, 3, 15 and 17
- File: crs2026-title-00.txt

**Fact:** Section 2, thorough and uniform.

> The general assembly shall, as soon as practicable, provide for the establishment and maintenance of a thorough and uniform system of free public schools throughout the state, wherein all residents of the state, between the ages of six and twenty-one years, may be educated gratuitously. One or more public schools shall be maintained in each school district within the state, at least three months in each year; any school district failing to have such school shall not be entitled to receive any portion of the school fund for that year.

**Fact:** Section 3, public school fund.

> The public school fund of the state shall, except as provided in this article IX, forever remain inviolate and intact and the interest and other income thereon, only, shall be expended in the maintenance of the schools of the state, and shall be distributed amongst the several counties and school districts of the state, in such manner as may be prescribed by law. No part of this fund, principal, interest, or other income shall ever be transferred to any other fund, or used or appropriated, except as provided in this article IX. The state treasurer shall be the custodian of this fund, and the same shall be securely and profitably invested as may be by law directed. The state shall supply all losses thereof that may in any manner occur. In order to assist public schools in the state in providing necessary buildings, land, and equipment, the general assembly may adopt laws establishing the terms and conditions upon which the state treasurer may (1) invest the fund in bonds of school districts, (2) use all or any portion of the fund or the interest or other income thereon to guaranty bonds issued by school districts, or (3) make loans to school districts. Distributions of interest and other income for the benefit of public schools provided for in this article IX shall be in addition to and not a substitute for other moneys appropriated by the general assembly for such purposes.

**Fact:** Section 15, local control.

> The general assembly shall, by law, provide for organization of school districts of convenient size, in each of which shall be established a board of education, to consist of three or more directors to be elected by the qualified electors of the district. Said directors shall have control of instruction in the public schools of their respective districts.

**Fact:** Section 17 (Amendment 23), subsection (1), purpose.

> (1) Purpose. In state fiscal year 2001-2002 through state fiscal year 2010-2011, the statewide base per pupil funding, as defined by the Public School Finance Act of 1994, article 54 of title 22, Colorado Revised Statutes on the effective date of this section, for public education from preschool through the twelfth grade and total state funding for all categorical programs shall grow annually at least by the rate of inflation plus an additional one percentage point. In state fiscal year 2011-2012, and each fiscal year thereafter, the statewide base per pupil funding for public education from preschool through the twelfth grade and total state funding for all categorical programs shall grow annually at a rate set by the general assembly that is at least equal to the rate of inflation.

**Fact:** Section 17 (2), definitions of categorical programs and inflation.

> (2) Definitions. For purposes of this section:
> (a) "Categorical programs" include transportation programs, English language proficiency programs, expelled and at-risk student programs, special education programs (including gifted and talented programs), suspended student programs, vocational education programs, small attendance centers, comprehensive health education programs, and other current and future accountable programs specifically identified in statute as a categorical program.
> (b) "Inflation" has the same meaning as defined in article X, section 20, subsection (2), paragraph (f) of the Colorado constitution.

**Fact:** Section 17 (3), base and categorical increases.

> (3) Implementation. In state fiscal year 2001-2002 and each fiscal year thereafter, the general assembly may annually appropriate, and school districts may annually expend, monies from the state education fund created in subsection (4) of this section. Such appropriations and expenditures shall not be subject to the statutory limitation on general fund appropriations growth, the limitation on fiscal year spending set forth in article X, section 20 of the Colorado constitution, or any other spending limitation existing in law.

**Fact:** Section 17 (4), State Education Fund and the one-third of one percent diversion.

> (4) State Education Fund Created.
> (a) There is hereby created in the department of the treasury the state education fund. Beginning on the effective date of this measure, all state revenues collected from a tax of one third of one percent on federal taxable income, as modified by law, of every individual, estate, trust and corporation, as defined in law, shall be deposited in the state education fund. Revenues generated from a tax of one third of one percent on federal taxable income, as modified by law, of every individual, estate, trust and corporation, as defined in law, shall not be subject to the limitation on fiscal year spending set forth in article X, section 20 of the Colorado constitution. All interest earned on monies in the state education fund shall be deposited in the state education fund and shall be used before any principal is depleted. Monies remaining in the state education fund at the end of any fiscal year shall remain in the fund and not revert to the general fund.
> (b) In state fiscal year 2001-2002, and each fiscal year thereafter, the general assembly may annually appropriate monies from the state education fund. Monies in the state education fund may only be used to comply with subsection (1) of this section and for accountable education reform, for accountable programs to meet state academic standards, for class size reduction, for expanding technology education, for improving student safety, for expanding the availability of preschool and kindergarten programs, for performance incentives for teachers, for accountability reporting, or for public school building capital construction.

**Fact:** Section 17 (5), maintenance of effort.

> (5) Maintenance of Effort. Monies appropriated from the state education fund shall not be used to supplant the level of general fund appropriations existing on the effective date of this section for total program education funding under the Public School Finance Act of 1994, article 54 of title 22, Colorado Revised Statutes, and for categorical programs as defined in subsection (2) of this section. In state fiscal year 2001-2002 through state fiscal year 2010-2011, the general assembly shall, at a minimum, annually increase the general fund appropriation for total program under the "Public School Finance Act of 1994," or any successor act, by an amount not below five percent of the prior year general fund appropriation for total program under the "Public School Finance Act of 1994," or any successor act. This general fund growth requirement shall not apply in any fiscal year in which Colorado personal income grows less than four and one half percent between the two previous calendar years.

**Fact:** Adoption.

> Source: Initiated 2000: Entire section added, effective upon proclamation of the Governor, L. 2001, p. 2387, December 28, 2000.

### B2. Colorado Constitution, article X, sections 3 and 20 (uniform taxation; TABOR)

- Type: statute
- Issuing body: Office of Legislative Legal Services (C.R.S. 2026)
- Date: 2026
- URL: https://olls.info/crs/crs2026-title-00.htm (accessed 2026-12-27)
- Pinpoint: art. X, sections 3 and 20; art. XVIII, section 16(5)(d)
- File: crs2026-title-00.txt
- Note: TABOR = Taxpayer's Bill of Rights.

**Fact:** Uniform taxation as it now reads, after Amendment B removed the Gallagher ratio.

> (1) (a) Each property tax levy shall be uniform upon all real and personal property not exempt from taxation under this article located within the territorial limits of the authority levying the tax. The actual value of all real and personal property not exempt from taxation under this article shall be determined under general laws, which shall prescribe such methods and regulations as shall secure just and equalized valuations for assessments of all real and personal property not exempt from taxation under this article. Valuations for assessment shall be based on appraisals by assessing officers to determine the actual value of property in accordance with provisions of law, which laws shall provide that actual value be determined by appropriate consideration of cost approach, market approach, and income approach to appraisal. However, the actual value of residential real property shall be determined solely by consideration of cost approach and market approach to appraisal; and, however, the actual value of agricultural lands, as defined by law, shall be determined solely by consideration of the earning or productive capacity of such lands capitalized at a rate as prescribed by law.
> (b) Residential real property, which shall include all residential dwelling units and the land, as defined by law, on which such units are located, and mobile home parks, but shall not include hotels and motels, shall be valued for assessment. All other taxable property shall be valued for assessment. The valuation for assessment for producing mines, as defined by law, and lands or leaseholds producing oil or gas, as defined by law, shall be a portion of the actual annual or actual average annual production therefrom, based upon the value of the unprocessed material, according to procedures prescribed by law for different types of minerals. Non-producing unpatented mining claims, which are possessory interests in real property by virtue of leases from the United States of America, shall be exempt from property taxation.

**Fact:** TABOR definitions: district, fiscal year spending, inflation and local growth (school district local growth is enrollment change).

> (b) "District" means the state or any local government, excluding enterprises.

> (e) "Fiscal year spending" means all district expenditures and reserve increases except, as to both, those for refunds made in the current or next fiscal year or those from gifts, federal funds, collections for another government, pension contributions by employees and pension fund earnings, reserve transfers or expenditures, damage awards, or property sales.
> (f) "Inflation" means the percentage change in the United States Bureau of Labor Statistics Consumer Price Index for Denver-Boulder, all items, all urban consumers, or its successor index.
> (g) "Local growth" for a non-school district means a net percentage change in actual value of all real property in a district from construction of taxable real property improvements, minus destruction of similar improvements, and additions to, minus deletions from, taxable real property. For a school district, it means the percentage change in its student enrollment.

**Fact:** TABOR elections required for taxes and debt.

> (4) Required elections. Starting November 4, 1992, districts must have voter approval in advance for:
> (a) Unless (1) or (6) applies, any new tax, tax rate increase, mill levy above that for the prior year, valuation for assessment ratio increase for a property class, or extension of an expiring tax, or a tax policy change directly causing a net tax revenue gain to any district.
> (b) Except for refinancing district bonded debt at a lower interest rate or adding new employees to existing district pension plans, creation of any multiple-fiscal year direct or indirect district debt or other financial obligation whatsoever without adequate present cash reserves pledged irrevocably and held for payments in all future fiscal years.

**Fact:** TABOR emergency reserve.

> (5) Emergency reserves. To use for declared emergencies only, each district shall reserve for 1993 1% or more, for 1994 2% or more, and for all later years 3% or more of its fiscal year spending excluding bonded debt service. Unused reserves apply to the next year's reserve.

**Fact:** TABOR spending and property tax revenue limits; refunds.

> (7) Spending limits.
> (a) The maximum annual percentage change in state fiscal year spending equals inflation plus the percentage change in state population in the prior calendar year, adjusted for revenue changes approved by voters after 1991. Population shall be determined by annual federal census estimates and such number shall be adjusted every decade to match the federal census.
> (b) The maximum annual percentage change in each local district's fiscal year spending equals inflation in the prior calendar year plus annual local growth, adjusted for revenue changes approved by voters after 1991 and (8)(b) and (9) reductions.
> (c) The maximum annual percentage change in each district's property tax revenue equals inflation in the prior calendar year plus annual local growth, adjusted for property tax revenue changes approved by voters after 1991 and (8)(b) and (9) reductions.
> (d) If revenue from sources not excluded from fiscal year spending exceeds these limits in dollars for that fiscal year, the excess shall be refunded in the next fiscal year unless voters approve a revenue change as an offset. Initial district bases are current fiscal year spending and 1991 property tax collected in 1992. Qualification or disqualification as an enterprise shall change district bases and future year limits. Future creation of district bonded debt shall increase, and retiring or refinancing district bonded debt shall lower, fiscal year spending and property tax revenue by the annual debt service so funded. Debt service changes, reductions, (1) and (3)(c) refunds, and voter-approved revenue changes are dollar amounts that are exceptions to, and not part of, any district base. Voter-approved revenue changes do not require a tax rate change.

**Fact:** TABOR revenue limits (rates and valuation).

> (8) Revenue limits.
> (a) New or increased transfer tax rates on real property are prohibited. No new state real property tax or local district income tax shall be imposed. Neither an income tax rate increase nor a new state definition of taxable income shall apply before the next tax year. Any income tax law change after July 1, 1992 shall also require all taxable net income to be taxed at one rate, excluding refund tax credits or voter-approved tax credits, with no added tax or surcharge.
> (b) Each district may enact cumulative uniform exemptions and credits to reduce or end business personal property taxes.
> (c) Regardless of reassessment frequency, valuation notices shall be mailed annually and may be appealed annually, with no presumption in favor of any pending valuation. Past or future sales by a lender or government shall also be considered as comparable market sales and their sales prices kept as public records. Actual value shall be stated on all property tax bills and valuation notices and, for residential real property, determined solely by the market approach to appraisal.

**Fact:** Recreational marijuana excise tax to school construction.

> (d) The general assembly shall enact an excise tax to be levied upon marijuana sold or otherwise transferred by a marijuana cultivation facility to a marijuana product manufacturing facility or to a retail marijuana store at a rate not to exceed fifteen percent prior to January 1, 2017 and at a rate to be determined by the general assembly thereafter, and shall direct the department to establish procedures for the collection of all taxes levied. Provided, the first forty million dollars in revenue raised annually from any such excise tax shall be credited to the Public School Capital Construction Assistance Fund created by article 43.7 of title 22, C.R.S., or any successor fund dedicated to a similar purpose. Provided further, no such excise tax shall be levied upon marijuana intended for sale at medical marijuana centers pursuant to section 14 of this article and the Colorado Medical Marijuana Code.

## School property tax levies and overrides (statute)

### B3. C.R.S. 22-54-106, local and state shares of district total program

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-54-106 (1), (2), (2.1), (3), (5)
- File: crs2026-title-22.txt

**Fact:** Local share rule and repeal of subsection (2).

> (III) For the 2020 property tax year and property tax years thereafter, each district shall levy the number of mills determined pursuant to subsection (2.1) of this section. The amount of property tax revenue that a district is entitled to receive from the levy, less the amount of revenue attributable to the property tax credit described in subsection (2.1)(d) of this section, assuming one hundred percent collection, along with the amount of specific ownership tax revenue paid to the district is the district's share of its total program.
> (b) (I) Except as provided in subsections (11) and (12) of this section, the state's share of a district's total program is the difference between the district's total program and the district's share of its total program.

> (2) Repealed.

**Fact:** Subsection (2.1): 2020 reset; 27-mill cap; levies for districts with and without voter approval under TABOR.

> (I) A district that has obtained voter approval to retain and spend revenue in excess of the property tax revenue limitation imposed on the district by section 20 of article X of the state constitution shall levy the lesser of:
> (A) Twenty-seven mills;
> (B) The number of mills that the district would have been required to levy under subsection (2)(a) of this section for the 2020 property tax year if not for the unauthorized reductions in the district's mill levy in property tax years following the property tax year in which the district obtained voter approval to retain and spend revenue in excess of the property tax revenue limitation imposed on the district by section 20 of article X of the state constitution, which reductions resulted from the unauthorized application of subsection (2)(a)(III) of this section as it existed before May 9, 2007; or
> (C) The number of mills that will generate property tax revenue in an amount equal to the district's total program for the applicable budget year minus the amount of specific ownership tax revenue paid to the district. Regardless of the applicability of section 22-54-104 (5)(g), for the purposes of this subsection (2.1)(b)(I)(C), a district's total program is the amount calculated pursuant to section 22-54-104 (2).
> (II) A district that has not obtained voter approval to retain and spend revenue in excess of the property tax revenue limitation imposed on the district by section 20 of article X of the state constitution shall levy the lesser of:
> (A) Twenty-seven mills;
> (B) The number of mills the district levied in the preceding property tax year; or
> (C) The number of mills that the district may levy under the property tax revenue limitation imposed on the district by section 20 of article X of the state constitution. In calculating local growth for purposes of determining the property tax revenue limitation imposed on a district by section 20 of article X of the state constitution, a district's student enrollment is the district's funded pupil count.

**Fact:** Subsection (2.1)(c): 2021 and later levies.

> (c) For the 2021 property tax year and each property tax year thereafter, except as otherwise provided in subsection (2.1)(e) of this section for reorganized districts, each district shall levy the lesser of:
> (I) The number of mills that will generate property tax revenue in an amount equal to the district's total program for the applicable budget year minus the amount of specific ownership tax revenue paid to the district.
> (II) For a district that has not obtained voter approval to retain and spend revenue in excess of the property tax revenue limitation imposed on the district by section 20 of article X of the state constitution, the number of mills that the district may levy under the property tax revenue limitation imposed on the district by section 20 of article X of the state constitution. In calculating local growth for purposes of determining the property tax revenue limitation imposed on a district by section 20 of article X of the state constitution, a district's student enrollment is the district's funded pupil count.
> (III) The number of mills levied in the preceding property tax year; or
> (IV) Twenty-seven mills.

**Fact:** Subsection (2.1)(d): temporary tax credits, correction schedule of no more than one mill a year, ends by 2040.

> (d) (I) For the 2020 property tax year, if a district, pursuant to this subsection (2.1), is required to levy a greater number of mills than it levied in the 2019 property tax year, the district board of education by resolution shall grant a temporary property tax credit equal to the number of mills levied in the applicable property tax year that exceeds the number of mills levied in the 2019 property tax year.
> (II) Beginning in the 2021 property tax year and for each property tax year thereafter through the 2039 property tax year, if a district, pursuant to subsection (2.1)(c) of this section, is required to levy a greater number of mills than it levied in the 2019 property tax year, the school district board of education shall grant a temporary property tax credit equal to the number of mills required for the applicable property tax year by the correction schedule adopted by the department of education pursuant to subsection (2.1)(d)(III) of this section.
> (III) The department of education shall adopt a correction schedule to incrementally reduce the temporary property tax credits required in this subsection (2.1)(d) beginning in the 2021 property tax year. The correction schedule must apply in the same manner to each district and must ensure that:
> (A) Each district is required to reduce its temporary property tax credit as quickly as possible but by no more than one mill each property tax year; and
> (B) By the 2040 property tax year, each district is levying the number of mills required in subsection (2.1)(c) of this section without granting a temporary property tax credit.
> (IV) Beginning in the 2021-22 budget year and for each budget year thereafter until the general assembly determines that the stabilization of the state budget no longer requires a reduction in the amount of the annual appropriation to fund the state's share of total program, the general assembly shall ensure that any amount of savings to the state share of total program that occurs as a result of the decrease in the district property tax credits pursuant to subsections (2.1)(d)(II) and (2.1)(d)(III) of this section continues to be appropriated as a portion of the state share of total program pursuant to this section.

**Fact:** Subsection (2.1)(e).

> (e) Notwithstanding any other provision of this subsection (2.1) to the contrary, for the 2020 property tax year and each property tax year thereafter, if there is a reorganization pursuant to article 30 of this title 22 that results in the creation of a new district, then in the first year of operation the new district shall levy the lesser of:
> (I) Twenty-seven mills; or
> (II) The number of mills that will generate property tax revenue in an amount equal to the district's total program for the first year of operation minus the amount of specific ownership tax revenue paid to the district.

**Fact:** Limits on levies.

> (5) (a) Except as otherwise provided in sections 22-54-107, 22-54-108, and 22-54-108.5, no district may certify a levy for its general fund in excess of that authorized by this section.
> (b) No district is authorized to seek voter approval to impose additional mill levies for its general fund in excess of that authorized by this section and sections 22-54-107, 22-54-108, and 22-54-108.5. Therefore, voter approval obtained by any district in order to be capable of receiving additional revenues within the limitations on the district's fiscal year spending for any budget year under section 20 of article X of the state constitution does not constitute voter approval for such district to certify a levy for its general fund in excess of that authorized by this section and sections 22-54-107, 22-54-108, and 22-54-108.5.

**Fact:** Session law history.

> Source: L. 94: Entire article added with relocations, p. 791, § 2, effective April 27; (8)(a) amended and (8)(d) added, p. 2832, § 2, effective January 1, 1995. L. 95: (1)(a)(I) and (2) amended, p. 617, § 18, effective May 22. L. 96: (1)(a)(I), (2)(a)(IV), (2)(b)(III), and (5) amended, pp. 1793, 1798, §§ 6, 17, effective June 4; (2)(a) amended and (2)(c) and (10) added, pp. 64, 65, §§ 20, 21, effective July 1. L. 97: (5) amended, p. 581, § 6, effective April 30. L. 2000: (5) amended, p. 485, § 7, effective April 28. L. 2003: (8)(a) amended, p. 2138, § 37, effective May 22. L. 2004: (1)(b) and (4) amended and (11) added, p. 1638, § 44, effective July 1. L. 2005: (4)(d) and (8)(e) added, p. 439, §§ 16, 17, effective April 29. L. 2006: (1)(a)(II) and (2)(a)(IV) repealed, p. 625, § 47, effective August 7. L. 2007: (5) and (7) amended, p. 39, § 7, effective March 7; (2)(a) amended, p. 736, § 5, effective May 9. L. 2009: (1)(b) amended and (12) added, (SB 09-291), ch. 368, p. 1936, § 1, effective June 1. L. 2010: (1)(b) and (4)(c) amended, (HB 10-1318), ch. 34, p. 126, § 1, effective March 22; (2)(a)(II) amended, (HB 10-1369), ch. 246, p. 1099, § 5, effective May 21; (1)(b), (4)(d), and (8) amended, (HB 10-1013), ch. 399, p. 1902, § 12, effective June 10. L. 2011: (1)(b)(I) amended, (SB 11-238), ch. 300, p. 1446, § 2, effective June 8. L. 2015: (1)(b)(I), (2)(a)(II)(A), and (4)(c) amended and (1)(b)(II) repealed, (SB 15-267), ch. 295, p. 1201, § 2, effective June 5. L. 2020: (1)(a)(I), IP(2)(a), (3), and (6) amended and (1)(a)(III) and (2.1) added, (HB 20-1418), ch. 197, p. 950, § 33, effective June 30. L. 2021: (2.1)(a) and (2.1)(d) amended, (HB 21-1164), ch. 223, p. 1197, § 1, effective June 11. L. 2024: (2.1)(c)(I) and (2.1)(e)(II) amended and (2) repealed, (HB 24-1448), ch. 236, p. 1516, § 18, effective May 23.

### B4. C.R.S. 22-54-107, categorical buyout and total program reserve

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-54-107 (1), (5)
- File: crs2026-title-22.txt

**Fact:** Categorical buyout.

> (1) (a) If a district levies the number of mills calculated pursuant to section 22-54-106 (2)(a)(II) for property tax years before the 2020 property tax year, or the number of mills calculated pursuant to section 22-54-106 (2.1)(c)(I) for the 2021 property tax year and property tax years thereafter, the district shall make an additional levy to generate property tax revenue in an amount equal to the amount of categorical support funds; except that the total of the two levies cannot exceed the lesser of the district's levy for the immediately preceding year, the district's allowable levy under the property tax revenue limitation imposed on the district by section 20 of article X of the state constitution if the district has not obtained voter approval to retain and spend revenues in excess of such property tax revenue limitation, or twenty-seven mills.
> (b) If a district levies the number of mills calculated pursuant to section 22-54-106 (2.1)(b)(I)(C) for the 2020 property tax year, the district shall make an additional levy to generate property tax revenue in an amount equal to the amount of categorical support funds; except that the total of the two levies cannot exceed the lesser of twenty-seven mills or the number of mills described in section 22-54-106 (2.1)(b)(I)(B).

**Fact:** Total program reserve fund through 2024-25, and the rule from 2025-26.

> (5) (a) For the 2016-17 budget year through the 2024-25 budget year, if a district levies the number of mills calculated pursuant to section 22-54-106 (2)(a)(II), (2.1)(b)(I)(C), or (2.1)(c)(I), whichever is applicable, and the additional mill levy described in subsection (1) of this section for categorical support funds, and the combined total of the two levies is less than the number of mills that the district levied in the preceding budget year, the district, in addition to the two levies, shall assess a number of mills equal to the difference between the combined total of the two levies and the number of mills levied in the preceding budget year. The district shall deposit the property tax revenue collected from the mills levied pursuant to this subsection (5) in the total program reserve fund created in section 22-45-103 (1)(k).
> (b) For the 2025-26 budget year and each budget year thereafter, if a district levies the number of mills calculated pursuant to section 22-54-106 (2.1)(c)(I) and the additional mill levy described in subsection (1) of this section for categorical support funds, and the combined total of the two levies is less than the number of mills that the district levied in the preceding budget year, the district, in addition to the two levies, shall assess a number of mills equal to the difference between the combined total of the two levies and the number of mills levied in the preceding budget year. The revenue collected from the mills levied pursuant to this subsection (5)(b) must be available to the district to fund the costs of providing public education, and, except as otherwise provided in section 22-54-105, the amounts and purposes for which the money is budgeted and expended must be in the district's discretion.

### B5. C.R.S. 22-54-108, override revenue (25, 30 percent and H.B. 24-1448 limits)

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-54-108 (1), (3), (5)
- File: crs2026-title-22.txt

**Fact:** Voter approval.

> (1) Effective July 1, 1994, a district which desires to raise and expend local property tax revenues in excess of the district's total program may submit the question of whether the district should be authorized to raise and expend additional local property tax revenues, subject to the limitations of subsection (3) of this section, thereby authorizing an additional levy in excess of the levy authorized under section 22-54-106 for the district's general fund for the then current budget year and each budget year thereafter. The question authorized by this subsection (1) must be submitted at an election held in accordance with section 20 of article X of the state constitution and title 1.

**Fact:** Base limit.

> (b) (I) Except as otherwise provided in subsections (3)(b)(II), (3)(b)(III), (3)(b)(IV), (3)(b)(V), and (3)(b)(VI) of this section, the total additional local property tax revenues that may be received pursuant to elections held pursuant to this section must not exceed under any circumstances twenty percent of the district's total program or two hundred thousand dollars, whichever is greater.
> (II) (A) Effective July 1, 2002, the total additional local property tax revenues that may be received pursuant to elections held pursuant to this section must not exceed under any circumstances twenty percent of the district's total program or two hundred thousand dollars, whichever is greater, plus an amount equal to the maximum dollar amount of property tax revenue that the district could have generated for the 2001-02 budget year if, in accordance with the provisions of section 22-54-107.5, the district submitted a question to and received approval of the eligible electors of the district at an election held in November 2001.

**Fact:** Small rural limit and higher limit under H.B. 24-1448, including the July 1, 2030 cutoff.

> (V) (A) On and after July 1, 2023, the total additional local property tax revenues that a district may receive pursuant to an election held pursuant to this section must not exceed under any circumstances: Twenty-five percent of the district's total program or two hundred thousand dollars, whichever is greater; plus an amount equal to the maximum dollar amount of property tax revenue that the district could have generated for the 2001-02 budget year if, in accordance with the provisions of section 22-54-107.5, the district submitted a question to and received approval of the eligible electors of the district at an election held in November 2001.
> (B) On and after July 1, 2023, the total additional local property tax revenues that a small rural district may receive pursuant to an election held pursuant to this section must not exceed under any circumstances: Thirty percent of the small rural district's total program or two hundred thousand dollars, whichever is greater; plus an amount equal to the maximum dollar amount of property tax revenue that the small rural district could have generated for the 2001-02 budget year if, in accordance with the provisions of section 22-54-107.5, the small rural district submitted a question to and received approval of the eligible electors of the small rural district at an election held in November 2001.
> (VI) (A) On or after July 1, 2024, the total additional local property tax revenues that a district or small rural district may receive pursuant to an election held pursuant to this section must not exceed under any circumstance: The amount determined pursuant to subsection (3)(b)(V) of this section for the 2023-24 budget year, or the amount determined pursuant to subsection (3)(b)(VI)(D) of this section, whichever is greater.

> (F) On or after July 1, 2030, a district shall not submit a question to the eligible electors of the district pursuant to this subsection (3)(b)(VI).

**Fact:** Definition of small rural district.

> (a) "Small rural district" means a district in Colorado that the department of education determines is rural, based on the geographic size of the district and the distance of the district from the nearest large, urbanized area, and that enrolls fewer than one thousand students in kindergarten through twelfth grade.

### B6. C.R.S. 22-54-108.5 and 108.7, full-day kindergarten and capital, technology and maintenance overrides

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-54-108.5 (1)(a); 22-54-108.7
- File: crs2026-title-22.txt

**Fact:** Full-day kindergarten override.

> (1) (a) Notwithstanding any law to the contrary, effective July 1, 2007, any district that chooses to raise and expend local property tax revenues in excess of the district's total program, and in addition to any property tax revenues levied pursuant to sections 22-54-107 and 22-54-108, may submit the question of whether the district should be authorized to raise and expend additional local property tax revenues, thereby authorizing an additional levy in excess of the levy authorized under sections 22-54-106, 22-54-107, and 22-54-108, to provide funding for excess full-day kindergarten program costs in the district for the then-current budget year and each budget year thereafter. The question authorized by this subsection (1)(a) may also include a question of whether to impose an additional mill levy of a stated amount and limited duration to meet the initial capital construction needs of the district associated with the establishment of a full-day kindergarten program. If a mill levy for capital construction needs associated with the district's full-day kindergarten program is approved for more than one year, the board of education of the district may, without calling an election, decrease the amount or duration of the mill levy in subsequent years. The questions authorized by this subsection (1)(a) must be submitted at an election held in accordance with section 20 of article X of the state constitution and title 1.

**Fact:** Capital, technology and maintenance override.

> (1) (a) Notwithstanding any law to the contrary, any district that chooses to raise and expend local property tax revenue in excess of the district's total program, and in addition to any revenue generated by property tax levied pursuant to sections 22-54-106, 22-54-107, 22-54-107.5, 22-54-108, and 22-54-108.5, may submit the question of whether the district should be authorized to raise and expend additional local property tax revenue, thereby authorizing an additional levy in excess of the levy authorized under sections 22-54-106, 22-54-107, and 22-54-108, to provide ongoing cash funding for the capital construction, new technology, existing technology upgrade, and maintenance needs of the district. A question authorized by this subsection (1)(a) must be submitted at an election held in accordance with section 20 of article X of the state constitution and title 1.
> (b) If a majority of the votes cast in an election held pursuant to paragraph (a) of this subsection (1) are in favor of the question, the district shall levy an additional mill levy each year and shall deposit the revenue received from the additional mill levy into the supplemental capital construction, technology, and maintenance fund of the district created in section 22-45-103 (1)(j).
> (2) For purposes of this section, "capital construction" has the same meaning as set forth in section 24-30-1301 (2), C.R.S.

### B7. C.R.S. 22-32-108.5, sharing override revenue with charter schools

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-32-108.5 (2)(a), (3)
- File: crs2026-title-22.txt

**Fact:** Definition of additional mill levy revenue.

> (a) "Additional mill levy revenue" means the amount of property tax revenue that a school district collects from mills that are authorized by voters before, on, or after June 2, 2017, and that a school district levies in addition to the school district's total program mill levy established in section 22-54-106 (2) or (2.1), whichever is applicable, not including mills that a school district may levy for purposes of incurring or repaying bonded indebtedness or for paying amounts due pursuant to installment sales agreements, financed purchase of an asset agreements, or certificate of participation agreements entered into as of June 2, 2017, for which additional mill levy revenue was contractually committed as of June 2, 2017.

**Fact:** Plan or per-pupil share requirement.

> (3) For the 2019-20 budget year and for each budget year thereafter, the local school board of each participating school district shall either implement a plan for using and distributing the additional mill levy revenue that the participating school district collects for each budget year, as described in subsection (4) of this section, or distribute to each charter school and innovation school of the participating school district an amount equal to at least ninety-five percent of the participating school district's per pupil mill levy share for the applicable budget year multiplied by the number of students enrolled in the charter school or the innovation school for the applicable budget year, as described in subsection (5) of this section. (4) (a) A local school board that chooses to adopt a plan must adopt the plan by July 1, 2018. Subject to statutory limits or requirements that apply to specific mill levy authorizations and any purposes specifically approved by voters in approving additional mill levy revenue, the plan must ensure that the additional mill levy revenue is distributed to, or otherwise used for programs that benefit, the schools of the participating school district based on meeting the needs of and equitably supporting the education of all of the students enrolled in all of the schools of the participating school district, regardless of the type of school in which each student is enrolled. For each program included in the plan, a charter school or innovation school may choose to receive the per pupil program share in lieu of participating in the program, in which case the participating school district shall distribute to the charter school or innovation school the per pupil program share. The charter school or innovation school shall use the per pupil program share to provide a program or services, as selected by the charter school or innovation school, to benefit the students for whom it received the per pupil program share. The local school board shall ensure that the determination of the amount of additional mill levy revenue that a school of the participating school district receives as a distribution or through participation in a program is not based on and does not take into account the school's type. The local school board shall ensure that equitable distribution of the additional mill levy revenue is fully implemented in the 2019-20 budget year and in each budget year thereafter. (b)

### B8. C.R.S. 22-54-107.9, override mill levy match

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-54-107.9 (1), (2), (4)-(8)
- File: crs2026-title-22.txt

**Fact:** Eligible district, maximum override mills and capacity.

> (e) "Eligible district" means a district for which the override mill capacity is less than the maximum number of override mills calculated for the district.

> (g) "Maximum number of override mills" means the number of override mills calculated for a district pursuant to subsection (3) of this section.
> (h) "Override mill capacity" means the number of override mills calculated pursuant to subsection (4) of this section that a district may be expected to levy toward the district's maximum number of override mills.

**Fact:** Match program and amount.

> (2) (a) Beginning in the 2022-23 budget year and for each budget year thereafter, the department, in June of each budget year, shall calculate and distribute as a lump sum to each eligible district and each eligible institute charter school an override mill match amount as provided in this section. The department shall distribute the override mill match amount from money annually appropriated from the mill levy override match fund created in subsection (6) of this section. In a budget year in which the general assembly does not appropriate a sufficient amount to fully fund the distributions calculated pursuant to this section, the department shall reduce the amount of each eligible district's and each eligible institute charter school's distribution by the same percentage that the deficit bears to the amount required to fully fund the distributions calculated pursuant to this section.
> (b) The override mill match amount that an eligible district receives pursuant to this section is deemed to be additional mill levy revenue that is subject to distribution to the charter schools of the district in the same manner that the district distributes other additional mill levy revenue that it collects to the charter schools of the district pursuant to section 22-32-108.5.

**Fact:** Capacity formula.

> (4) (a) For the 2022-23 budget year and each budget year thereafter, the department shall identify the five-year average median household income for each district in the state, referred to in this section as the "average median income", using the information reported by the United States census bureau's American community survey for the applicable budget year. The department shall determine the amount of the difference between the highest average median income and lowest average median income among all districts in the state, referred to in this section as the "median income gap".
> (b) Using the average median income for each district, the department shall annually determine for each district the district's override mill capacity, which is the number of override mills the district may be expected to levy toward the district's maximum number of override mills, using the following formula:
> (((District average median income - lowest district average median income) ÷ median income gap) x 20) + 15

**Fact:** Match percentage and proration.

> (5) (a) For the 2022-23 budget year and each budget year thereafter, the department shall calculate the state match percentage for each eligible district by subtracting the eligible district's override mill capacity from the eligible district's maximum number of override mills, then dividing the remainder by the eligible district's override mill capacity. The department shall annually distribute to each eligible district an override mill match amount equal to the eligible district's state match percentage multiplied by the amount of property tax revenue generated by the number of override mills that the eligible district levies for the applicable property tax year.
> (b) For the 2022-23 budget year and each budget year thereafter, the department shall distribute to each eligible institute charter school an override mill match amount equal to the override mill per pupil match amount for the eligible institute charter school's accounting district multiplied by the eligible institute charter school's pupil enrollment for the applicable budget year; except that the department shall ensure that the total per pupil amount distributed to an eligible institute charter school pursuant to this section and section 22-30.5-513.1 in a single budget year does not exceed the combined total of the additional mill levy revenue per pupil amount and override mill per pupil match amount of the eligible institute charter school's accounting district for the applicable budget year.

**Fact:** Transfers into the match fund. No FY 2026-27 transfer appears in the section.

> (b) On July 1, 2022, the state treasurer shall transfer ten million dollars from the general fund to the mill levy override match fund.
> (7) (a) On July 1, 2023, the state treasurer shall transfer twenty-three million three hundred seventy-six thousand five hundred thirty-six dollars from the state education fund to the mill levy override match fund.
> (a.5) On July 1, 2024, the state treasurer shall transfer fifteen million seven hundred fifteen thousand five hundred thirty-nine dollars ($15,715,539) from the state education fund to the mill levy override match fund.
> (b) The general assembly finds and declares that for the purposes of section 17 of article ix of the state constitution, providing eligible school districts and eligible institute charter schools an override mill match pursuant to this section is a program for accountable education reform and may therefore receive funding from the state education fund created in section 17 (4) of article IX of the state constitution.
> (8) Notwithstanding any provision of this section to the contrary, for the 2022-23 budget year and budget years thereafter, the department of education shall not calculate and distribute to an eligible district or an eligible institute charter school an override mill match amount as provided in this section if the sum of the district's override mills is equal to or greater than the district's override mill capacity.

### B9. C.R.S. 22-42-104, limit of bonded indebtedness

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-42-104 (1), (1.3)
- File: crs2026-title-22.txt

**Fact:** General limit and growth-district limit.

> (1) Except as provided in subsections (1.3), (1.4), and (1.6) of this section, the limit on bonded indebtedness of a school district is the greater of the following:
> (a) Twenty percent of the latest valuation for assessment of the taxable property in such district, as certified by the county assessor to the board of county commissioners; or
> (b) Six percent of the most recent determination of the actual value of the taxable property in the district, as certified by the county assessor to the board of county commissioners.

> (1.3) Notwithstanding the provisions of paragraph (a) of subsection (1) of this section and except as provided in subsection (1.4) of this section, the limit on bonded indebtedness of a school district is the greater of the limit determined pursuant to paragraph (b) of subsection (1) of this section or twenty-five percent of the latest valuation for assessment of the taxable property in the district, as certified by the county assessor to the board of county commissioners, for any bonded indebtedness approved at any election held on or after July 1, 1994, but before July 1, 2014, if the commissioner of education or the commissioner's designee certifies that for each of the preceding three fiscal years, or for three consecutive fiscal years that include the fiscal year in which the certification is made, the pupil enrollment or the funded pupil count of the district as of the pupil enrollment count day, whichever is applicable, has increased:
> (a) By two and one-half percent or more over the preceding year, if the district has a pupil enrollment or funded pupil count, whichever is applicable, of at least one thousand pupils;
> (b) By twenty-five or more pupils over the preceding year, if the district has a pupil enrollment or funded pupil count, whichever is applicable, of less than one thousand pupils.

## State funds (statute)

### B10. C.R.S. 22-55-103, State Education Fund and Kids Matter Account

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-55-103 (6)
- File: crs2026-title-22.txt

**Fact:** Kids Matter Account: 65 percent of one-tenth of one percent of federal taxable income from July 1, 2026.

> (b) (I) The kids matter account is created in the state education fund. Beginning in the July 1, 2026, state fiscal year, the state treasurer must deposit in the account all state revenues collected from an existing tax on sixty-five percent of one-tenth of one percent on federal taxable income, as modified by law, of every individual, estate, trust, and corporation, as defined in law.

### B11. C.R.S. 22-55-105, 106 and 107, maintenance of effort, base and categorical increases

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-55-105 (1), 106 (1), 107 (1)
- File: crs2026-title-22.txt

**Fact:** General Fund maintenance of effort.

> (1) (a) In accordance with section 17 (5) of article IX of the state constitution, for state fiscal years 2001-02 through 2010-11, the general assembly shall annually appropriate from the general fund for total program under the "Public School Finance Act of 1994", article 54 of this title, an amount equal to the maintenance of effort base plus an amount as determined annually by the general assembly that is equal to at least five percent of the maintenance of effort base, unless Colorado personal income grows less than four and one-half percent between the two calendar years preceding the state fiscal year in which an appropriation is made.

**Fact:** Base per pupil increases.

> (1) (a) For school district budget years 2001-02 through 2010-11, the general assembly shall annually increase the statewide base per pupil funding for public education from preschool through the twelfth grade by at least the rate of inflation for the calendar year ending in the immediately preceding school district budget year plus one percentage point.
> (b) For the school district budget year 2011-12 and each school district budget year thereafter through the 2022-23 budget year, the general assembly shall annually increase the statewide base per pupil funding for public education from preschool through the twelfth grade by at least the rate of inflation for the calendar year ending in the immediately preceding school district budget year.
> (c) For the school district budget year 2023-24 and for each budget year thereafter, the general assembly shall annually increase the statewide base per pupil funding for public education from kindergarten through the twelfth grade by at least the rate of inflation for the calendar year ending in the immediately preceding school district budget year.

**Fact:** Categorical increases.

> (1) (a) For school district budget years 2001-02 through 2010-11, the general assembly shall annually increase the total state funding for all categorical programs by at least the rate of inflation for the calendar year ending in the immediately preceding school district budget year plus one percentage point.
> (b) For the school district budget year 2011-12 and each school district budget year thereafter, the general assembly shall annually increase the total state funding for all categorical programs by at least the rate of inflation for the calendar year ending in the immediately preceding school district budget year.

### B12. C.R.S. 22-54-103.7, positive factor (Proposition NN)

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026; S.B. 26-135
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-54-103.7
- File: crs2026-title-22.txt
- Note: Effective only if the voters approved S.B. 26-135; see the Proposition NN sources. I did not check the Governor's proclamation.

**Fact:** Effective condition.

> [Editor's note: This section takes effect only if Senate Bill 26-135 is approved by the voters at the 2026 statewide election and becomes law.]

**Fact:** Amount of the positive factor.

> (c) "Positive factor" means:
> (I) For the 2026-27 budget year, two percent of program foundation calculated for the 2025-26 budget year;
> (II) For the 2027-28 budget year through the 2034-35 budget year, the sum of:
> (A) Two percent of program foundation for the immediately preceding budget year; and
> (B) The positive factor for the immediately preceding budget year; and
> (III) For the 2035-36 budget year and each budget year thereafter:
> (A) Two percent of program foundation for the 2034-35 budget year; and
> (B) The positive factor for the 2034-35 budget year.

**Fact:** District share, not part of total program, permitted uses.

> (2) For the 2026-27 budget year and each budget year thereafter, a district's share of positive factor is equal to:

> (5) A district's positive factor is in addition to, but is not included in, the district's total program determined pursuant to this article 54. The positive factor must be distributed in the same form and manner in which payments of total program are distributed under law to all public schools.
> (6) A district shall only expend its positive factor to:
> (a) Increase teacher pay;
> (b) Improve teacher retention;
> (c) Lower class sizes; and
> (d) Increase access to career and technical courses.

### B13. C.R.S. 22-41-101 and 102, public school (permanent) fund

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-41-101 (2), 102 (1)
- File: crs2026-title-22.txt

**Fact:** What the fund consists of.

> (2) The public school fund of the state shall consist of the proceeds of such lands as have been, or may be, granted to the state by the federal government for educational purposes; all estates that may escheat to the state; all other grants, gifts, or devises that may be made to the state for educational purposes; and such other moneys as the general assembly may appropriate or transfer.

**Fact:** The fund is inviolate; income goes to schools.

> (1) The public school fund shall forever remain inviolate and intact; the interest and income earned on the deposit and investment of the fund only shall be expended in the maintenance of the schools of the state and shall be distributed to the several school districts of the state in such manner as may be prescribed by law. No part of said fund, principal or interest and income, shall ever be transferred to any other fund or used or appropriated, except as provided in this article and article 43.7 of this title. The state treasurer shall be custodian of the fund, and the same shall be securely

### B14. C.R.S. 22-43.7-104, 109 and 110, Building Excellent Schools Today (BEST) fund, match and caps

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm (accessed 2026-12-27)
- Pinpoint: 22-43.7-104 (1)(b), (2)(b)(I)(A); 109 (9)
- File: crs2026-title-22.txt

**Fact:** Annual revenue cap of $150,000,000, inflation-adjusted, excess to the State Public School Fund.

> (b) (I) (A) For the 2024-25 state fiscal year, and each state fiscal year thereafter, the total amount of revenue credited in the state fiscal year to the assistance fund pursuant to this section must not exceed one hundred fifty million dollars, which amount must be annually adjusted for inflation for each state fiscal year thereafter.
> (B) For the 2024-25 state fiscal year, and each state fiscal year thereafter, the state treasurer shall credit to the state public school fund created in section 22-54-114 (1) any amount of revenue that exceeds in the state fiscal year one hundred fifty million dollars, as adjusted annually for inflation for state fiscal years commencing on or after July 1, 2025, that otherwise would be credited to the assistance fund pursuant to this section.

**Fact:** School lands income: greater of 35 percent or $40,000,000.

> (I) (A) Unless and until the state treasurer, pursuant to subsection (2)(b)(I)(B) of this section, provides written notice to the joint budget committee of the general assembly that the state treasurer has determined that the use of interest or income earned on the deposit and investment of money in the public school fund to make payments under a financed purchase of an asset or certificate of participation agreement entered into pursuant to section 22-43.7-110 (2) will prevent the interest component of the payments from qualifying for exemption from federal income taxation, the greater of thirty-five percent of the gross amount of public school lands income received during the fiscal year or forty million dollars.

**Fact:** Match percentage factors for school districts.

> (a) With respect to a school district's application for financial assistance:
> (I) The school district's assessed value per pupil relative to the state average;
> (II) The school district's median household income relative to the state average;
> (III) The total dollar amount of all school district mills, per capita, relative to the statewide average;
> (IV) The percentage of pupils enrolled in the school district who are eligible for free or reduced-cost lunch;
> (V) The school district's current available bond capacity remaining; and

**Fact:** Certificate of participation annual payment cap, 2024-25 and after.

> (IX) One hundred fifty million dollars for the 2024-25 fiscal year and for each fiscal year thereafter.

## Assessed value, assessment rates and property tax limits (statute)

### B15. C.R.S. 39-1-104, nonresidential valuation for assessment

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-39.htm (accessed 2026-12-27)
- Pinpoint: 39-1-104 (1.9)
- File: crs2026-title-39.txt
- Note: Residential rates are in 39-1-104.2 (next source).

**Fact:** 2025: 27 percent; 2026: 26 percent, improved commercial and agricultural 25 percent; 2027 on: 25 percent. Producing mines and oil and gas are valued separately.

> (1.9) (a) For the property tax year commencing on January 1, 2025, the valuation for assessment for personal property and nonresidential real property is twenty-seven percent of the actual value thereof.
> (b) For the property tax year commencing on January 1, 2026, the valuation for assessment for personal property and nonresidential real property is twenty-six percent of the actual value thereof; except that, for all property listed by the assessor under any improved commercial subclass codes and all real or personal property that is classified as agricultural property, the valuation for assessment is twenty-five percent of the actual value thereof.
> (c) For property tax years commencing on or after January 1, 2027, the valuation for assessment for personal property and nonresidential real property is twenty-five percent of the actual value thereof.

### B16. C.R.S. 39-1-104.2, residential valuation for assessment

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-39.htm (accessed 2026-12-27)
- Pinpoint: 39-1-104.2 (1)(a.5), (3)(t)-(v), (8)
- File: crs2026-title-39.txt
- Note: For school district levies the rate is 7.05 percent (6.95 percent if growth exceeds 5 percent) in 2025 and after; other local governments have their own, lower rates.

**Fact:** Residential rates, 2025 (local governments and school districts).

> (t) (I) For the property tax year commencing on January 1, 2025, if the state board of equalization determines that the statewide actual value growth is less than or equal to five percent, the valuation for assessment for all residential real property other than qualified-senior primary residence real property is:
> (A) For the purpose of a levy imposed by a local governmental entity, 6.25 percent of the actual value of the property; and
> (B) For the purpose of a levy imposed by a school district, 7.05 percent of the actual value of the property; except that the valuation for assessment for the purpose of a levy imposed by a school district may be temporarily reduced for a property tax year as set forth in section 29-1-1702.5.
> (II) If it is administratively infeasible to calculate two different valuations for assessment for the same property based on the same actual value, but with two different percentages of that actual value, an assessor may determine the value of a property under subsection (3)(t)(I)(B) of this section by calculating 112.8 percent of an amount equal to 6.25 percent of the actual value of the property.
> (III) The general assembly finds and declares that any modification to the valuation for assessment established in this subsection (3)(t), exclusive of the termination of any temporary reduction pursuant to section 29-1-1702.5, that would result in a property tax increase would require prior voter approval under section 20 (4)(a) of article X of the state constitution.
> (t.5) (I) For the property tax year commencing on January 1, 2025, if the state board of equalization determines that the statewide actual value growth is greater than five percent, the valuation for assessment for all residential real property other than qualified-senior primary residence real property is:
> (A) For the purpose of a levy imposed by a local governmental entity, 6.15 percent of the actual value of the property; and
> (B) For the purpose of a levy imposed by a school district, 6.95 percent of the actual value of the property; except that the valuation for assessment for the purpose of a levy imposed by a school district may be temporarily reduced for a property tax year as set forth in section 29-1-1702.5.
> (II) If it is administratively infeasible to calculate two different valuations for assessment for the same property based on the same actual value, but with two different percentages of that actual value, an assessor may determine the value of a property under subsection (3)(t.5)(I)(B) of this section by calculating 113.00813 percent of an amount equal to 6.15 percent of the actual value of the property.

**Fact:** 2026 and later rates: school districts 7.05 percent or 6.95 percent.

> (u) (I) For property tax years commencing on or after January 1, 2026, if the state board of equalization determines that the statewide actual value growth is less than or equal to five percent, the valuation for assessment for all residential real property other than qualified-senior primary residence real property is:
> (A) For the purpose of a levy imposed by a local governmental entity, 6.8 percent of the amount equal to the actual value of the property minus the lesser of ten percent of the actual value of the property, seventy thousand dollars as increased for inflation in the first year of each subsequent reassessment cycle, or the amount that causes the valuation for assessment of the property to be one thousand dollars; and
> (B) For the purpose of a levy imposed by a school district, 7.05 percent of the amount equal to the actual value of the property; except that the valuation for assessment for the purpose of a levy imposed by a school district may be temporarily reduced for a property tax year as set forth in section 29-1-1702.5.

> (v) (I) For property tax years commencing on or after January 1, 2026, if the state board of equalization determines that the statewide actual value growth is greater than five percent, the valuation for assessment for all residential real property other than qualified-senior primary residence real property is:
> (A) For the purpose of a levy imposed by a local governmental entity, 6.7 percent of the amount equal to the actual value of the property minus the lesser of ten percent of the actual value of the property, seventy thousand dollars as increased for inflation in the first year of each subsequent reassessment cycle, or the amount that causes the valuation for assessment of the property to be one thousand dollars; and
> (B) For the purpose of a levy imposed by a school district, 6.95 percent of the amount equal to the actual value of the property; except that the valuation for assessment for the purpose of a levy imposed by a school district may be temporarily reduced for a property tax year as set forth in section 29-1-1702.5.

### B17. C.R.S. 29-1-1701 to 1704, school district property tax limit

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026 (S.B. 24-233, H.B. 24B-1001)
- URL: https://olls.info/crs/crs2026-title-29.htm (accessed 2026-12-27)
- Pinpoint: 29-1-1701 (2.5), 1702.5, 1703 (3)-(4), 1704 (2)
- File: b-crs2026-title-29.txt

**Fact:** Qualified local share revenue and its exclusions.

> (2.5) (a) "Qualified local share property tax revenue" means the total amount of property tax revenue estimated to be retained by all school districts in the state in connection with district total program funding from a property tax year exclusive of property tax revenue that is from any of the following sources or is used for any of the following purposes:
> (I) The increased valuation for assessment within a school district for the preceding property tax year that is attributable to new construction and personal property connected therewith, as defined by the property tax administrator in manuals prepared pursuant to section 39-2-109 (1)(e);
> (II) The increased valuation for assessment attributable to a change in law for a property tax classification or to the annexation or inclusion of additional land, the improvements thereon, and personal property connected therewith within a school district for the preceding property tax year;
> (III) Increased property tax revenue attributable to the expiration of the use of a school district's incremental tax revenues diverted for the purposes of part 1 of article 25 of title 31, part 8 of article 25 of title 31, article 31 of title 30, or other tax increment financing purposes;
> (IV) The valuation for assessment that was omitted from the assessment roll in the preceding property tax year;
> (V) Property tax revenue abated or refunded by a school district from the property tax year;
> (VI) The increase in the valuation for assessment attributable to previously legally exempt property in the previous property tax year that becomes taxable;
> (VII) The increase in the valuation for assessment from producing mines or lands or leaseholds producing oil or gas in the previous property tax year;
> (VIII) Property tax revenue attributable to a school district increasing the total number of mills it levies in connection with district total program funding and upon receiving the approval of the majority of a school district's voters voting thereon for such an increase in an election occurring on or after November 5, 2024;
> (IX) Property tax revenue attributable to any mills a school district levies that are not levied in connection with district total program funding;
> (X) Property tax revenue attributable to a change in the amount of specific ownership tax revenue paid to the district, as defined in section 22-54-103 (11), in the previous property tax year; or
> (XI) Property tax revenue attributable to a change in the amount of property tax credits issued pursuant to section 22-54-106 (2.1) in the previous property tax year.

**Fact:** Balancing percentage, correction percentage.

> (a) "Balancing percentage" means the valuation for assessment of all residential real property, for the purpose of a levy imposed by a school district, necessary for school district qualified local share property tax revenue to equal the school district property tax limit.
> (b) "Correction percentage" means the difference between the counterfactual percentage and the valuation for assessment of all residential real property for the purpose of a levy imposed by a school district for the immediately preceding property tax year.
> (c) "Counterfactual percentage" means the valuation for assessment of all residential real property for the immediately preceding property tax year for the purpose of a levy imposed by a school district that would have resulted in school district qualified local share property tax revenue equaling the school district property tax limit.
> (2) For property tax years commencing on or after January 1, 2025, qualified local share property tax revenue for all school districts from a property tax year must not increase by more than the school district property tax limit.
> (3) (a) If the qualified local share property tax revenue for school districts from a property tax year commencing on or after January 1, 2025, would otherwise exceed the school district property tax limit, the valuation for assessment for all residential real property, for the purpose of a levy imposed by a school district, is temporarily reduced for that property tax year to the total of the balancing percentage calculated by the state board of equalization pursuant to subsection (4)(d) of this section and, if the school district qualified local share property tax revenue exceeded the school district property tax limit in the immediately preceding property tax year, the correction percentage.
> (b) If the qualified local share property tax revenue for school districts from a property tax year commencing on or after January 1, 2025, is not projected to exceed the school district property tax limit, the valuation for assessment for all residential real property, for the purpose of a levy imposed by a school district, is temporarily reduced, as calculated by the state board of equalization pursuant to subsection (4)(d) of this section, for that property tax year by the correction percentage if the school district qualified local share property tax revenue exceeded the school district property tax limit in the immediately preceding property tax year.

**Fact:** Annual reports and State Board of Equalization deadline.

> (II) No later than August 25, 2025, and each August 25 thereafter, an assessor shall report to the property tax administrator in the division of property taxation in the department of local affairs the information that the administrator determines necessary to determine the amount of qualified local share property tax revenue for purposes of section 29-1-1701 (2.5)(a)(I) to (2.5)(a)(VII) for the relevant property tax year.
> (b) (I) Repealed.
> (II) No later than October 31, 2025, and each October 31 thereafter, the property tax administrator in the division of property taxation in the department of local affairs shall report to legislative council staff the information that the legislative council staff determines necessary to determine the amount of qualified local share property tax revenue for purposes of section 29-1-1701 (2.5)(a)(I) to (2.5)(a)(VII) for the relevant property tax year.
> (c) No later than January 15, 2025, and each January 15 thereafter, legislative council staff shall provide the state board of equalization with the information necessary to calculate the balancing percentage and correction percentage for the relevant property tax year and the counterfactual percentage for the immediately preceding property tax year.
> (d) No later than twenty-one days after receiving the information provided by legislative council staff pursuant to subsection (4)(c) of this section, the state board of equalization shall meet and submit a report to the general assembly that calculates, as applicable, the total of the balancing percentage and the correction percentage for the relevant property tax year or the total of the valuation for assessment that applies to that residential real property for the purpose of a levy imposed by a school district and the correction percentage for the relevant property tax year.

**Fact:** The limit formula and growth rate percentage.

> (3) A school district's property tax limit for a property tax year is equal to the amount of total local share property tax revenue increased by the total of the growth rate percentage and then increased by the carryover amount.

> (b) "Growth rate percentage" means the greater of:
> (I) Six percent multiplied by the number of property tax years in the current reassessment cycle; or
> (II) The total of the estimated school factor for the current property tax year plus the estimated school factor for any other property tax year in the same reassessment cycle.

**Fact:** Only statewide voters can waive the school limit.

> (2) (a) The voters of the state, rather than the voters of any individual school district, may waive the school district property tax revenue limit established in section 29-1-1702.5 in connection with a single property tax year, a specified number of property tax years, or all future property tax years. If the majority of the voters of the state voting thereon approve such a request, all school districts are not subject to the school district property tax revenue limit established in section 29-1-1702.5 for the period of property tax years for which voters approved waiving the property tax revenue limit. The voters of an individual school district may not elect to waive the school district property tax revenue limit established in section 29-1-1702.5 for that individual school district.

## Pensions (statute)

### B18. C.R.S. title 24, article 51, Public Employees' Retirement Association (PERA)

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-24.htm (accessed 2026-12-27)
- Pinpoint: 24-51-411 (3), (6); 24-51-413 (3); 24-51-414 (1), (4)
- File: b-crs2026-title-24.txt
- Note: The base rate tables in 24-51-401 (1.7)(a) show 10.4 percent for the School Division; the current totals are on copera.org (next sources).

**Fact:** Amortization equalization disbursement, school and Denver divisions.

> (3) For the calendar year beginning January 1, 2013, for employers in the school and Denver public schools divisions, the amortization equalization disbursement payment shall increase by four-tenths of one percent of total payroll at the start of each of the calendar years through 2015. For the calendar year 2016, for employers in the school and Denver public schools divisions, the amortization equalization disbursement payment shall increase by three-tenths of one percent of total payroll at the start of the 2016 calendar year. For purposes of this section, the employer's total payroll shall be calculated by applying the definition of salary, pursuant to section 24-51-101 (42), to the payroll for all employees working for the employer who are members of the association, or who were eligible to elect to become members of the association on or after January 1, 2006, including any amounts paid in connection with the employment of a retiree by an employer pursuant to section 24-51-1101 (2).

**Fact:** Supplemental amortization equalization disbursement, school and Denver divisions.

> (6) For the calendar year beginning January 1, 2014, for employers in the school and Denver public schools divisions, the supplemental amortization equalization disbursement payment shall increase by one-half of one percent of total payroll at the start of each of the calendar years through 2018. For purposes of this section, the employer's total payroll shall be calculated by applying the definition of salary, pursuant to section 24-51-101 (42), to the payroll for all employees working for the employer who are members of the association, or who were eligible to elect to become members of the association on or after January 1, 2006, including any amounts paid in connection with the employment of a retiree by an employer pursuant to section 24-51-1101 (2).

**Fact:** Automatic adjustment rule.

> (3) When the blended total contribution amount is less than ninety-eight percent

**Fact:** Contribution caps within that rule.

> (b) The employer contribution rate will be increased by up to one-half of one percent, but at no time will the employer contribution rate be increased to exceed the employer contribution rates under section 24-51-401 (1.7)(a)(V), plus two percent;
> (c) The member contribution rate will be increased by up to one-half of one percent, but at no time will the member contribution rate be increased to exceed the member contribution rates under section 24-51-401 (1.7)(a)(IV), plus two percent; and
> (d) The amount of the direct distribution pursuant to section 24-51-414 will be increased by up to twenty million dollars, but at no time will the amount of the direct distribution exceed two hundred twenty-five million dollars in a fiscal year.

**Fact:** $225 million direct distribution.

> (1) (a) Except as otherwise provided in subsections (6), (7), (8), and (8.5) of this section, on July 1, 2018, on July 1, 2019, on July 1, 2021, and on July 1 each year thereafter until there are no unfunded actuarial accrued liabilities of any division of the association that receives the distribution pursuant to this section, the state treasurer shall issue a warrant to the association in an amount equal to two hundred twenty-five million dollars. Such amount shall be paid to the association from the general fund, or any other fund, subject to section 24-51-413.

**Fact:** Allocation from July 1, 2026 (H.B. 26-1400); none to the Denver division before July 1, 2030.

> (c) Beginning with the direct distribution occurring on July 1, 2026, and on July 1 of each year thereafter, the association shall allocate the direct distribution to the trust funds of each division of the association on an actuarial basis to maximize the blended total contribution amount in a manner that limits, to the extent possible, adjustments required by section 24-51-413 (3). Beginning July 1, 2026, and on July 1 of each year preceding 2030, the association shall not allocate any portion of the direct distribution amount to the local government division or the Denver public schools division of the association. Beginning July 1, 2030, and on July 1 of each year thereafter, the association shall not allocate any portion of the direct distribution amount to the local government division of the association.

### B19. PERA, Employer Impacts from 2026 Legislative Session (rate changes 2027)

- Type: agency document
- Issuing body: Colorado PERA
- Date: 2026-07-28
- URL: https://copera.org/employers/employer-topics/rate-changes-2027 (accessed 2026-12-27)
- Pinpoint: School and DPS divisions
- File: b-copera-rc27.txt
- Note: PERA is the statutory administrator. DPS = Denver Public Schools.

**Fact:** School Division employer and member rates, 2025-2027.

> The employer contribution rate is 21.40% and the member contribution rate is 11%.

> | School Employer Contribution Rate | 21.40% | 21.40% | 21.40%

> | School Member Contribution Rate | 11.00% | 11.00% | 11.00%

**Fact:** DPS Division rates; DPS employer rate fell to 18.40 percent on July 1, 2025.

> The employer contribution rate is 18.40%* and the member contribution rate is 11%.

> | DPS Employer Contribution Rate* | 21.40%/18.40%** | 18.40% | 18.40%
> | DPS Member Contribution Rate | 11.00% | 11.00% | 11.00%

> **Legislation in the 2025 legislative session decreased the DPS employer rate from 21.40% to 18.40% effective July 1, 2025.

### B20. PERA, Employer Contribution Rates (effective January 1, 2026)

- Type: agency document
- Issuing body: Colorado PERA
- Date: effective 2026-01-01
- URL: https://copera.org/employers/affiliating-with-pera/employer-contribution-rates (accessed 2026-12-27)
- Pinpoint: School and DPS tables
- File: b-copera-ecr.txt

**Fact:** School Division components.

> School Division
> | Contribution | Rates
> | Employer base rate | 10.40%
> | AED | 4.50%
> | SAED | 5.50%
> | Auto adjust | 1.00%
> | TOTAL | 21.40%

**Fact:** DPS Division components.

> DPS Division*
> | Contribution | Rate
> | Employer base rate | 7.40%
> | AED | 4.50%
> | SAED | 5.50%
> | Auto adjust | 1.00%
> | TOTAL | 18.40%
> * Actual DPS Employer contributions into the DPS Division vary based upon DPS payments toward its pension obligation bonds.

## Property tax and levies: legislative explanation

### B21. 2026 Colorado School Finance Handbook (describes FY 2025-26; predates S.B. 26-023)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026
- URL: https://content.leg.colorado.gov/publications/2026-school-finance-handbook (accessed 2026-12-27)
- Pinpoint: pp. 18-28; glossary
- File: lcs-handbook-2026.txt
- Note: Statutes control where this differs from current C.R.S.

**Fact:** Levy target and 1 mill a year increases; 177 of 178 districts.

> state law requires that total program mill levies for the 177 of 178 school districts that have received voter approval to retain property tax revenue above their TABOR limit be increased by 1 mill annually, until the district levies a target number of mills. The total program mill levy target is set to the lesser of: ● 27 mills; ● the number of mills the district levied when it received voter approval; or ● the lowest number of mills necessary to fully fund the district's total program in any year since the district received voter approval.

**Fact:** Steamboat Springs remains under its TABOR limit (as of the handbook).

> Steamboat Springs School District, the only district that has not yet received voter approval, remains subject to the TABOR property tax revenue limit, effectively reducing its total program mill levy annually.

**Fact:** Specific ownership tax: what is not counted in the local share.

> The funding formula does not count all specific ownership tax revenue towards the district's local share, however. Some districts collect more specific ownership taxes than others because the voters in those districts have approved additional property taxes. The formula specifically does not count towards the local share any specific ownership tax revenue attributable to a bond redemption (debt) or override (operating) mill levy, if the mill levy was approved by the district's voters.

**Fact:** Override revenue and number of districts, FY 2024-25.

> In FY 2024-25, 113 school districts generated nearly $1.7 billion in override property taxes. Since some districts are phasing in overrides, the amount of taxes collected may be somewhat less than the amount authorized by voters. For FY 2024-25, Figure 11 shows per pupil mill levy override funding across districts, as 113 districts received mill levy override revenue, and 65 districts did not.

**Fact:** Pueblo districts have no override.

> The two Pueblo school districts are the only Front Range districts located in metropolitan areas that do not have an override.

**Fact:** Charter School Institute mill levy equalization, FY 2025-26.

> The bill also created the Mill Levy Equalization Fund to provide an annual appropriation for state Charter School Institute schools that are in school districts that have passed mill levy overrides. Any moneys in the fund must be distributed on a per pupil basis. In FY 2025-26, $53.5 million was appropriated for distribution to charter schools.

**Fact:** Bond revenue and limits, FY 2024-25.

> In FY 2024-25, 132 school districts collected about $1.4 billion from bonded debt mill levies. State law imposes a limit on the amount of bonded debt a school district may incur. Districts are prohibited from issuing bonded debt in excess of 20 percent of the district's assessed valuation School Finance in Colorado 27 or 6 percent of market value, whichever is greater.

**Fact:** How the budget stabilization factor worked.

> In an effort to generate budget savings for the state, House Bill 10-1369 included a factor called the budget stabilization factor. For most districts, after all the funding adjustments required by the school finance act were calculated, this factor reduced total funding proportionately across districts. Districts with limited state aid were instead required to contribute through a buyout of state spending on categorical programs. It remained in place through FY 2023-24 and was eliminated beginning in FY 2024-25.

### B22. FY 2027-28 School Finance briefing

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-12-03
- URL: https://content.leg.colorado.gov/sites/default/files/fy2027-28_edubrf2.pdf (accessed 2026-12-27)
- Pinpoint: pp. 11, 22-23 and appropriation history
- File: b-edubrf27.txt
- Note: Staff analysis, not enacted law.

**Fact:** Local revenues and the formula; FY 2026-27 $4.6 billion local.

> Local property and specific ownership taxes provide the first source of revenue for each district's total program funding. Property taxes are based on each district's tax rate (the mill levy) and the portion of property value that is taxable (the assessment rate). Specific ownership taxes are paid when registering a motor vehicle. These local tax revenues are collected and expended by each school district, and thus are not reflected in the state budget. The FY 2026-27 appropriation estimates a total of $4.6 billion in local tax revenues will be available to support public schools pursuant to the statutory school finance formula - this amount does not include any bond or override mills, as those are outside of the school finance formula. State appropriations fill the gap between local tax revenues and total program funding for each district.

**Fact:** Gallagher and Amendment B.

> In 1982, voters approved a property tax reform measure that included a provision (generally called the "Gallagher amendment") that initially reduced the residential assessment rate from 30.0 percent to 21.0 percent, and then capped the residential share of property taxes at approximately 45 percent, which forced continued reductions in the residential assessment rate to maintain the residential share of property taxes as residential property values rose faster than overall property values. As a result of the Gallagher amendment, the residential assessment rate declined from 30.00 percent to 7.15 percent. Voters repealed the Gallagher amendment through approval of Amendment B in the 2020 election, which resulted in the residential assessment rate remaining at 7.15 percent rather than continuing to decline based on the Gallagher formula. Assessment rates have since been altered by several different property tax related bills.

**Fact:** TABOR, uniform mill of 40.080 (1988), S.B. 07-199, H.B. 20-1418, H.B. 21-1164.

> TABOR reduced local revenues as a share of total program funding by reducing school district mill levies from the uniform mill of 40.080 (established by the General Assembly in 1988) to disparate mill levies ranging from 1.680 to 27.000. Senate Bill 07-199 (School Finance Act) froze total program mill levies in most school districts starting in FY 2007-08 and stopped most districts’ levies from continuing to decline. Two more recent bills (HB 20-1418 (School Finance) and HB 21-1164 (Total Program Mill Levy Tax Credit)) require certain school districts to increase mill levies that had been reduced in error in previous years. House Bill 20-1418 required the mill levy collections but also instituted a system of mill levy credits in affected districts that prevented any change in property taxes paid for FY 2020-21. However, with the enactment of HB 21-1164, affected districts began phasing out the mill levy credits at a rate of 1.0 mill per year in FY 2021-22, increasing the local revenues available for school finance.

**Fact:** State share effect over time.

> As a result of the aforementioned circumstances, the State’s share of total program funding increased from 43.2 percent in CY 1988 to a high of 66.6 percent in FY 2014-15, while the local share fell from 56.8 percent to 33.4

**Fact:** Override revenue is outside the formula.

> The FY 2026-27 appropriation estimates a total of $4.6 billion in local tax revenues will be available to support public schools pursuant to the statutory school finance formula - this amount does not include any bond or override mills, as those are outside of the school finance formula.

### B23. Effect of Gallagher Amendment, TABOR, Amendment 23 and Negative Factor on Public School Funding

- Type: agency document
- Issuing body: Office of Legislative Legal Services
- Date: 2016-03-02
- URL: https://content.leg.colorado.gov/sites/default/files/gallagher-tabor-a23-nf.pdf (accessed 2026-12-27)
- Pinpoint: Gallagher section
- File: b-gtab.txt
- Note: Historical summary; rates shown are pre-2020.

**Fact:** Gallagher rule and its effect on the state share.

> State must adjust the assessment rate of residential real property to ensure the percentage of the assessed value of taxable residential real property relative to the assessed value of all taxable real property remains the same as in 1985.

**Fact:** Effect on state share.

> Before 1994, school districts required to levy a uniform number of mills – 40 mills for FY1992-93. • Effect of Gallagher Amendment: Puts pressure on state resources by generally reducing local share, due to decreasing residential assessed valuation rate and uniform mill levy, and increasing state share.

### B24. Blue Book analysis of Amendment B (2020), repeal of the Gallagher Amendment

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2020
- URL: https://content.leg.colorado.gov/sites/default/files/images/lcs/scr_20-001bb.pdf (accessed 2026-12-27)
- Pinpoint: summary and analysis
- File: b-scr20.txt

**Fact:** What Amendment B did.

> Amendment B removes these provisions from the constitution, leaving the residential and nonresidential assessment rates at their current rates in state statute.

### B25. 2026 property tax balancing percentage report to the State Board of Equalization

- Type: agency document
- Issuing body: Legislative Council Staff (David Hansen)
- Date: 2026-01-15
- URL: https://content.leg.colorado.gov/sites/default/files/r26-41-report-on-2026-property-tax-balancing-percentage-accessible.pdf (accessed 2026-12-27)
- Pinpoint: pp. 1-4
- File: b-balancing-2026.txt

**Fact:** No balancing or correction percentage in 2025 or 2026.

> for property tax year 2025, qualified local share property tax revenue did not exceed the property tax limit. Therefore, a correction percentage that would lower the residential assessment rate from 7.05 percent is not required.

**Fact:** The limit for the 2025 reassessment cycle.

> The report estimates the property tax limit is equal to $4,417,419,719 for the 2025 reassessment cycle, or total local share property tax revenue for PTY 2023 increased by 12 percent.

**Fact:** Body text figure that differs from Table 3 (see Conflicts).

> For the 2025 PTY, qualified local share property tax revenue was $4,360,696,367, or $305,690,095 below the school district property tax limit.

**Fact:** Table 3.

> 1 Local Share Property Tax Revenue $4,360,696,367 $4,330,586,548 2 Less Exclusions (Table 2, Row 5) $248,966,742 $220,783,126 3 Total Qualified Local Share Property Tax Revenue $4,111,729,624 $4,109,803,422

### B26. H.B. 21-1164 bill page

- Type: bill
- Issuing body: General Assembly
- Date: signed 2021-06-11
- URL: https://leg.colorado.gov/bills/hb21-1164 (accessed 2026-12-27)
- Pinpoint: bill summary (enacted)
- File: b-hb21-1164.txt

**Fact:** Summary.

> For the 2020 property tax year, the existing statute corrects the total program mill levies for school districts that are not subject to constitutional property tax revenue restrictions but whose mill levies were erroneously reduced. Each school district that levies a higher number of mills as a result of the correction must grant a tax credit for the number of mills by which the levy is increased. The act requires the department of education to adopt a correction schedule to begin phasing out the tax credits in the 2021 property tax year. The correction schedule must apply consistently to each affected school district; must require each district's tax credit to phase out as quickly as possible, but by no more than one mill per year; and must ensure that the tax credits are fully phased out in 19 years.

**Fact:** Signing.

> 06/11/2021 | Governor | Governor Signed

### B27. H.B. 20-1418 bill page

- Type: bill
- Issuing body: General Assembly
- Date: signed 2020-06-30
- URL: https://leg.colorado.gov/bills/hb20-1418 (accessed 2026-12-27)
- Pinpoint: bill summary (enacted)
- File: b-hb20-1418.txt

**Fact:** Appropriation and BEST diversion context.

> Reduce the state fiscal year (FY) 2020-21 appropriation from the public school capital construction assistance fund (assistance fund) for "Building Excellent Schools Today Act" program cash grants for public school capital construction from $160 million to $60 million; Transfer $100 million from the assistance fund to the state public school fund on July 1, 2020; and For FY 2020-21, divert revenue above the first $40 million received from the state retail marijuana excise tax from the assistance fund to the state public school fund.

**Fact:** Signing.

> 06/30/2020 | Governor | Governor Signed

### B28. S.B. 24-233 bill page

- Type: bill
- Issuing body: General Assembly
- Date: 2024
- URL: https://leg.colorado.gov/bills/sb24-233 (accessed 2026-12-27)
- Pinpoint: bill summary (enacted)
- File: b-sb24-233.txt

**Fact:** Nonresidential rate reductions.

> Section 2 extends these temporarily reduced valuations to property tax year 2024. Section 2 also permanently reduces the valuations for commercial and agricultural property as follows: For property tax year 2025, the valuation is 27% of the actual value of the property; and For property tax years commencing on or after January 1, 2026, the valuation is 25% of the actual value of the property.

### B29. H.B. 24B-1001 bill page (August 2024 special session)

- Type: bill
- Issuing body: General Assembly
- Date: signed 2024-09-04
- URL: https://leg.colorado.gov/bills/hb24b-1001 (accessed 2026-12-27)
- Pinpoint: bill summary (enacted)
- File: b-hb24b-1001.txt

**Fact:** New school district property tax limit.

> Establishes a new property tax limit for school districts that is equal to the greatest amount of local share of statewide total program property tax revenue collected by a school district in a previous property tax year increased by the greater of 6% multiplied by the number of property tax years in a reassessment cycle or the sum of the percentage by which the general assembly annually increases the statewide base per pupil funding

**Fact:** Signing.

> 09/04/2024 | Governor | Governor Signed

## Budget stabilization factor (negative factor)

### B30. S.B. 23-287 bill page

- Type: bill
- Issuing body: General Assembly
- Date: signed 2023-05-15
- URL: https://leg.colorado.gov/bills/sb23-287 (accessed 2026-12-27)
- Pinpoint: bill summary (enacted); Session Laws 2023, ch. 189
- File: b-sb23-287.txt
- Note: Current 22-54-104(5)(g) reads "(g) Repealed."

**Fact:** Ended the factor.

> The act repeals the budget stabilization factor, effective July 1, 2024.

### B31. Colorado School Districts Fiscal Health Analysis, FY 2020-2022

- Type: agency document
- Issuing body: Office of the State Auditor
- Date: 2023
- URL: https://content.leg.colorado.gov/sites/default/files/documents/audits/2348s_colorado_school_districts_fiscal_health_analysis_fy_2020-2022_1.pdf (accessed 2026-12-27)
- Pinpoint: Exhibit 1.1 (dollars in thousands; source Colorado Department of Education)
- File: b-audit-fiscal-health.txt

**Fact:** Yearly amounts, FY 2011-2023, in thousands.

> Exhibit 1.1 Budget Stabilization Factor for the Fiscal Years Ended June 30, 2011 through 2023 (Dollars in Thousands) Year Budget Stabilization Factor 2011 $597,066 2012 $774,035 2013 $1,011,401 2014 $1,004,279 2015 $879,957 2016 $830,676 2017 $828,280 2018 $822,397 2019 $672,397 2020 $572,397 2021 $1,052,662 2022 $503,267 2023 $321,243 TOTAL $9,870,057

### B32. Financing Public Schools memo (FY 2023-24)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2023
- URL: https://content.leg.colorado.gov/sites/default/files/r23-768_financing_public_schools_memo_update-accessible.pdf (accessed 2026-12-27)
- Pinpoint: FY 2023-24 amount; history figure
- File: b-memo23.txt

**Fact:** Says implemented in FY 2009-10 (conflict).

> budget stabilization factor for all districts since it was implemented in FY 2009-10.

**Fact:** FY 2023-24 amount.

> mounts to an overall reduction in state aid of P a g e | 3 $141.2 million. The local share of school finance is not impacted.

## Reform history and ballot measures

### B33. H.B. 24-1448 bill page

- Type: bill
- Issuing body: General Assembly
- Date: signed 2024-05-23
- URL: https://leg.colorado.gov/bills/hb24-1448 (accessed 2026-12-27)
- Pinpoint: history
- File: b-hb24-1448.txt

**Fact:** Signing.

> 05/23/2024 | Governor | Governor Signed

### B34. H.B. 25-1320 bill page

- Type: bill
- Issuing body: General Assembly
- Date: signed 2025-05-23
- URL: https://leg.colorado.gov/bills/hb25-1320 (accessed 2026-12-27)
- Pinpoint: bill summary (enacted)
- File: b-hb25-1320.txt

**Fact:** Transition extended to 2031-32.

> Extends the transition period by one year, so that it is from the 2025-26 budget year through the 2030-31 budget year; and Postpones the exclusive use of the new formula to determine total program until the 2031-32 budget year.

**Fact:** Signing.

> 05/23/2025 | Governor | Governor Signed

### B35. Fiscal impact statement, Amendment 66 (and S.B. 13-213)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2013-09-24
- URL: https://content.leg.colorado.gov/sites/default/files/images/lcs/2013_fns.pdf (accessed 2026-12-27)
- Pinpoint: pp. 2-3
- File: b-fns13.txt

**Fact:** S.B. 13-213 depended on Amendment 66.

> The amendment also triggers implementation of Senate Bill 13-213, enacted during the 2013 legislative session and signed by the Governor.

**Fact:** Size.

> State revenue. Amendment 66 will increase state tax revenue beginning in fiscal year 2013-14. The amendment is estimated to increase tax revenue from individual income taxes by $452 million in fiscal year 2013-14 (a one-half year impact); $950.1 million in fiscal year 2014-15 (the first full year of increased tax collections); and $1.0 billion in fiscal year 2015-16.

### B36. Chalkbeat Colorado, Amendment 73 results

- Type: secondary
- Issuing body: Chalkbeat (news)
- Date: 2018-11-06/07
- URL: https://www.chalkbeat.org/2018/11/6/21106080/backers-of-amendment-73-look-to-the-future-as-voters-reject-school-funding-measure/ (accessed 2026-12-27)
- Pinpoint: article body
- File: b-cb-a73.txt
- Note: The two percentages sum to 101; do not use the figures without an official count.

**Fact:** Amendment 73 rejected.

> Just 45.5 percent of voters said yes, with 55.5 percent rejecting the measure. To pass, 55 percent of voters needed to say yes.

**Fact:** Amendment 66.

> Amendment 66 rejected by two-thirds of the electorate.

### B37. 2018 Blue Book, Amendment 73

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2018
- URL: https://content.leg.colorado.gov/sites/default/files/2018_english_final_for_internet_updated_language_73_0.pdf (accessed 2026-12-27)
- Pinpoint: pp. 40-41
- File: b-bb18.txt

**Fact:** What Amendment 73 proposed.

> Amendment 73 increases funding for P-12 public education by raising the individual income tax rate for some individuals, increasing the corporate income tax rate, and setting new assessment rates for property taxes levied by school districts.

## Proposition NN, Amendment 87 and 2026 measures

### B38. 2026 State Ballot Information Booklet (Blue Book)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026
- URL: https://content.leg.colorado.gov/sites/default/files/2026-blue-book-en-accessible.pdf (accessed 2026-12-27)
- Pinpoint: Amendment 87 pp. 33-38; Proposition NN pp. 41-47
- File: b-bluebook26.txt

**Fact:** Proposition NN first year.

> the first year, the measure allows the state to keep up to $4.6 billion above the current TABOR limit. However, the state is estimated to actually keep about $500 million, which is the amount of revenue the state is expected to collect above the TABOR limit.

**Fact:** Amendment 87 as proposed.

> Amendment 87 proposes amending the Colorado Constitution and Colorado statutes to: y remove the constitutional requirement that the state income tax be set at a single flat rate; y replace the current flat income tax with a graduated state income tax that sets lower rates for lower incomes and higher rates for higher incomes; y spend the additional revenue collected from these income tax rate changes on K-12 education, health care, and early childhood care and education; and y exempt additional revenue collected under the measure from the state’s constitutional revenue limit.

### B39. Economic and Revenue Forecast, December 2026

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-12
- URL: https://content.leg.colorado.gov/sites/default/files/2026-12/dec2026-forecast-for-web-accessible.pdf (accessed 2026-12-27)
- Pinpoint: pp. 9-10, 20-24, 34-38, 79-83
- File: b-dec26.txt

**Fact:** Proposition NN passed.

> Voters passed Proposition NN in November 2026. The measure includes a voter-approved revenue change permitting the state to retain and spend significantly more revenue each year than under preexisting law, beginning in the current FY 2026-27.

**Fact:** Amendment 87 and NN approved; accounts.

> Amendment 87, which creates a graduated state income tax, and Proposition NN, which permits the retention of revenue in excess of the Referendum C cap.

**Fact:** Estimates are very unreliable.

> these revenue estimates should be treated as very unreliable, as discussed in detail below.

### B40. Chalkbeat Colorado, why Proposition NN and Amendment 87 passed

- Type: secondary
- Issuing body: Chalkbeat (news)
- Date: 2026-11-13
- URL: https://www.chalkbeat.org/colorado/2026/11/13/why-proposition-nn-and-amendment-87-succeeded/ (accessed 2026-12-27)
- Pinpoint: article body
- File: b-cb-nn2.txt
- Note: Unofficial shares; official canvass is on the Secretary of State site (not requested).

**Fact:** NN 57 to 43.

> Proposition NN, which voters passed 57% to 43%, requires the state to raise by $4.6 billion the revenue cap that triggers refunds to taxpayers under the Taxpayer’s Bill of Rights, or TABOR.

**Fact:** Amendment 87 51.7 percent.

> Amendment 87, which 51.7% of voters supported, could raise up to $2 billion in 2028 through a new six-tier graduated income tax code.

## State money, FY 2026-27

### B41. Financing Public Schools for FY 2026-27

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-09-03
- URL: https://content.leg.colorado.gov/publications/financing-public-schools-fy-2026-27 (accessed 2026-12-27)
- Pinpoint: pp. 1-3
- File: lcs-financing-fy27.txt
- Note: Stage: enacted 2026 session bills; excludes Proposition NN.

**Fact:** Total program and state/local shares.

> Total program funding for public schools is expected to be about $10.2 billion in FY 2026-27. Of this amount, the state provides 54.7 percent, or about $5.6 billion, while local property and specific ownership taxes are projected to provide about $4.6 billion (45.3 percent).

**Fact:** General Fund and SEF.

> The General Fund is the primary source of state aid to schools, accounting for 78 percent of the state share, or $4.3 billion in FY 2026-27. The General Fund contribution to school finance decreased by $70 million compared to FY 2025-26. State Education Fund The State Education Fund (SEF) provides the next largest share at 18 percent, or $1.01 billion in FY 2026-27.

**Fact:** Kids Matter in the SEF appropriation.

> The SEF appropriation also includes $212.3 million from the Kids Matter Account in the SEF. This account was created in House Bill 25-1320 and receives an amount equal to 65 percent of one-tenth of one percent of federal taxable income, beginning in FY 2026-27. Money in the account must only be used for total program funding and categorical programs and is subject to annual appropriation by the General Assembly.

**Fact:** State Public School Fund amount and sources.

> The State Public School Fund (SPSF) provides the remaining 4 percent, or $238.2 million, in FY 2026-27. This fund consists of interest earned by the Public School Fund (Permanent Fund), federal mineral leasing revenue dedicated by state law for public education, a portion of marijuana tax revenue, and any revenue that exceeds the cap on revenue to the Public School Capital Construction Assistance Fund.

**Fact:** H.B. 26-1359.

> House Bill 26-1359 diverted $25.0 million in FY 2025-26 and $45.0 million in FY 2026-27 in State Land Board revenue from the Permanent Fund to the State Public School Fund. The diverted funds offset the $70 million decrease in General Fund appropriations for the state share.

**Fact:** NN not reflected.

> was referred to the voters as Proposition NN at the November 2026 election. It is not reflected in this memorandum, as it is contingent upon voter approval.

### B42. Appropriations Report, FY 2026-27

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026
- URL: https://content.leg.colorado.gov/sites/default/files/FY26-27ApprReptA.pdf (accessed 2026-12-27)
- Pinpoint: School finance pp. 32-35; Appendix G pp. 182-183
- File: b-apprept27.txt
- Note: Stage: enacted Long Bill (H.B. 26-1410).

**Fact:** State share change.

> State share of total program: The bill includes an increase of $206.7 million for the state share of districts’ total program funding, including $109.2 million from the State Education Fund and $97.6 million from the State Public School Fund. Total program funding details are shown below.

**Fact:** Total program table.

> Local Share $4,633,283,691 $4,610,872,240 -$22,411,451

**Fact:** Kids Matter estimate here (conflict).

> Of this amount, an estimated $213.3 million will be from the Kids Matter Account within the State Education Fund.

**Fact:** State Education Fund projected end balance.

> with a projected end of year balance of $627.7 million (Table 2).

**Fact:** CSI mill levy equalization.

> The bill includes total FY 2026-27 funding for CSI Mill Levy Equalization of $56.7 million from the General Fund and State Education Fund.

**Fact:** BEST cash grants.

> True-up BEST cash grants: The bill includes an adjustment to the appropriation for Building Excellent Schools Today (BEST) cash grants, based on funds available. Year 1: A reduction of $11.6 million cash funds from the Public School Capital Construction Assistance Fund, leaving an appropriation of $107.4 million. The appropriation for cash grants for FY 2026-27 ($107.4 million to be awarded in June 2026) is greater than the $105.1 million in cash grants that the Department awarded in June 2025.

### B43. H.B. 26-1359, in the 2026 Digest of Bills

- Type: agency document
- Issuing body: Office of Legislative Legal Services
- Date: 2026
- URL: https://content.leg.colorado.gov/sites/default/files/digest2026-accessible.pdf (accessed 2026-12-27)
- Pinpoint: H.B. 26-1359 entry
- File: b-digest26.txt

**Fact:** Crediting of natural resource revenue to the permanent fund.

> H.B. 26-1359 State public school fund - removal of natural resources on public school
> lands - revenue credited to the state public school fund. Under current law, with
> certain exceptions, royalties and other payments for the depletion or extraction of a
> natural resource on public school lands is credited to the state public school fund,
> which is also known as the permanent fund.
> The act requires that:
> For the 2025-26 state fiscal year, $25 million of this money be credited to the state
> public school fund; and
> For the 2026-27 state fiscal year, $45 million of this money be credited to the state
> public school fund.
> APPROVED by Governor June 1, 2026 EFFECTIVE June 1, 2026

## Mill levy override match and per-district override limits

### B44. Figure Setting FY 2026-27, Department of Education

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-02-19
- URL: https://content.leg.colorado.gov/sites/default/files/FY2026-27_edufig2.pdf (accessed 2026-12-27)
- Pinpoint: p. 23 (Mill Levy Override Matching)
- File: b-edufig27.txt
- Note: Staff recommendation. The December 2026 briefing table shows $0 for FY 2026-27.

**Fact:** History and no recommended funding.

> transferred $15.7 million (the estimated cost to fully fund the program) from the SEF to the MLO Match Fund in FY 2024-25. Payments do not go to districts until the end of the fiscal year. Statutory Authority: Section 22-54-107.9, C.R.S. Request: The Department did not request funding for this line item. Recommendation: Staff does not recommend funding for this line item.

### B45. FY 2027-28 briefing, override match line

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-12-03
- URL: https://content.leg.colorado.gov/sites/default/files/fy2027-28_edubrf2.pdf (accessed 2026-12-27)
- Pinpoint: appropriation comparison table (columns FY 2025-26 actual, FY 2026-27 appropriation, FY 2027-28 request)
- File: b-edubrf27.txt

**Fact:** Override match row.

> Mill Levy Override Matching Pursuant to Sec.
> 22-54-107.9, C.R.S. General Fund Cash Funds 15,715,539 0 0 0
> FTE 0.0 0.0 0.0 0.0
> 0 0 0 0
> 15,715,539 0 0 0

### B46. Overview of Mill Levy Override Match Program

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2024-09-03
- URL: https://content.leg.colorado.gov/sites/default/files/mlo_match_interested_persons_memo-accessible.pdf (accessed 2026-12-27)
- Pinpoint: pp. 1-2; Appendix A (limits under H.B. 24-1448)
- File: b-mlomatch.txt
- Note: Appendix columns: base limit, added limit under H.B. 24-1448, total.

**Fact:** Limits.

> Since 2015, urban and rural districts are allowed to levy enough mills to generate revenue up to 25 percent of their the level of total program

**Fact:** Worked-example districts: Denver.

> DENVER DENVER 25% 4.0% 29.0%

**Fact:** Aspen.

> PITKIN ASPEN 25% 22.0% 47.0%

**Fact:** Pueblo City.

> PUEBLO PUEBLO CITY 25% 3.0% 28.0%

**Fact:** Steamboat Springs, Center, Platte Valley (Sedgwick), Platte Valley (Weld).

> ROUTT STEAMBOAT SPRINGS 25% 2.0% 27.0%

> SAGUACHE CENTER 30% 5.0% 35.0%

> SEDGWICK PLATTE VALLEY 30% 8.0% 38.0%

> WELD PLATTE VALLEY 25% 1.0% 26.0%

## Worked-example districts: levy and assessed value

### B47. Introduced S.B. 24-188 district comparison (FY 2023-24 actual, FY 2024-25 proposed)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2024-03-25
- URL: https://content.leg.colorado.gov/sites/default/files/images/year_over_year_district_run.pdf (accessed 2026-12-27)
- Pinpoint: district rows; last two columns are mill levy and assessed value
- File: lcs-district-run-fy25.txt
- Note: Estimates; the latest district-level levy and assessed value found. FY 2024-25 is as introduced, not enacted. No target levy or override revenue by district.

**Fact:** Denver.

> DENVER DENVER
> 1. FY 2023-24 ACTUAL 84,847.5 1.0297 1.245 90.50% 53,053.6 $931,535,280 $10,979 $216,156,221 $679,843,069 $715,379,059 27.000 $25,179,372,911
> 2. FY 2024-25 PROPOSED 83,844.0 1.0297 1.246 90.50% 52,550.9 $984,605,908 $11,743 $204,868,666 $743,135,172 $779,737,242 27.000 $27,523,524,873

**Fact:** Aspen.

> PITKIN ASPEN
> 1. FY 2023-24 ACTUAL 1,586.6 1.0914 1.650 85.95% 103.5 $22,022,860 $13,881 $0 $21,451,185 $22,022,860 4.007 $5,353,427,630
> 2. FY 2024-25 PROPOSED 1,562.4 1.0927 1.652 85.93% 103.1 $23,147,063 $14,815 $0 $22,558,237 $23,147,063 3.926 $5,746,041,090

**Fact:** Pueblo City.

> PUEBLO PUEBLO CITY
> 1. FY 2023-24 ACTUAL 14,492.9 1.0297 1.177 89.10% 11,953.1 $157,246,913 $10,850 $120,831,851 $33,282,608 $36,415,062 27.000 $1,232,689,189
> 2. FY 2024-25 PROPOSED 14,178.9 1.0297 1.178 89.08% 11,759.2 $164,616,324 $11,610 $121,186,199 $40,203,697 $43,430,125 27.000 $1,489,025,810

**Fact:** Steamboat Springs.

> ROUTT STEAMBOAT SPRINGS
> 1. FY 2023-24 ACTUAL 2,695.5 1.0478 1.270 86.51% 547.5 $28,509,663 $10,577 $17,634,593 $9,909,600 $10,875,070 5.772 $1,716,839,876
> 2. FY 2024-25 PROPOSED 2,658.9 1.0483 1.272 86.49% 531.0 $30,565,461 $11,496 $19,280,488 $10,290,538 $11,284,972 5.501 $1,870,666,729

**Fact:** Center.

> SAGUACHE CENTER
> 1. FY 2023-24 ACTUAL 577.5 1.2141 1.092 82.88% 535.7 $7,055,012 $12,216 $5,765,705 $1,110,803 $1,289,307 27.000 $41,140,841
> 2. FY 2024-25 PROPOSED 574.6 1.2147 1.092 82.87% 527.2 $7,751,230 $13,490 $6,314,551 $1,252,819 $1,436,679 27.000 $46,400,712

**Fact:** Platte Valley (Weld County).

> WELD PLATTE VALLEY
> 1. FY 2023-24 ACTUAL 1,093.0 1.1179 1.176 84.48% 595.7 $12,131,574 $11,099 $0 $11,538,515 $12,131,574 2.763 $4,176,082,130
> 2. FY 2024-25 PROPOSED 1,089.1 1.1182 1.177 84.47% 592.9 $12,923,250 $11,866 $0 $12,312,399 $12,923,250 4.262 $2,889,173,310

## Buildings (BEST)

### B48. Figure Setting FY 2026-27, Department of Education (non-school-finance)

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-02-24
- URL: https://content.leg.colorado.gov/sites/default/files/FY2026-27_edufig1.pdf (accessed 2026-12-27)
- Pinpoint: pp. 62-68
- File: b-eduf1.txt

**Fact:** Giardino and the BEST Act.

> A class action lawsuit filed in 1998 (Giardino v. Colorado State Board of Education) alleged that the State had not fulfilled its constitutional responsibility to establish and maintain a through and uniform system of public schools because of the deteriorating condition of many public schools. The lawsuit was settled, and S.B. 00-181 implemented the terms of the settlement which required the General Assembly to appropriate $190 million for public school capital construction over a period of 11 years. In 2008, the General Assembly enacted H.B. 08-1335 (the BEST act) which replaced the capital construction financial assistance programs that were established as part of the Giardino lawsuit settlement with the Building Excellent Schools Today (BEST) program.

**Fact:** Grants to date and forms.

> From 2008 through 2025, BEST awarded over $3.0 billion in grants to more than 600 schools.

**Fact:** Local match.

> requires that funding recipients provide matching funding determined by the board. Match rates are based on an applicant's financial capacity, determined by the following for school districts: "the school district's assessed value per pupil relative to the state average; the school district's median household income relative to the state average; the dollar amount of all school district mills per capita, relative to the state average; the percentage of pupils enrolled in the school district who are eligible for free or reduced-cost lunch; and the district's current available bond capacity remaining." Charter schools and other entities that that are eligible for grants are also subject to match requirements. Match requirements range from as high as 72.0 percent local funds (Boulder RE-2, Littleton 6) to as little as 11.0 percent (Walsh RE-2).

**Fact:** Fund sources.

> 50 percent of the gross amount of revenues from income and mineral royalties derived from state public school lands, with a guarantee of $40.0 million per year

**Fact:** FY 2026-27 cash grant estimate.

> The preliminary estimate for BEST Cash Grants available for FY 2026-27 is $107,442,711, which staff is rounding to $107,443,000. This is a reduction of $11.6 million from the FY 2025-26 appropriation, but an increase of $2.3 million above the amount the Department actually awarded for cash grants in FY 2025-26.

**Fact:** Revenue cap.

> HB 25-1320 (School finance) capped revenue to BEST at $150 million, adjusted annually by inflation. It also exempted from the $150M cap any Permanent Fund interest that exceeds $41.0 million.

## Pensions: 2026 change

### B49. H.B. 26-1400 in the 2026 Digest of Bills

- Type: agency document
- Issuing body: Office of Legislative Legal Services
- Date: 2026
- URL: https://content.leg.colorado.gov/sites/default/files/digest2026-accessible.pdf (accessed 2026-12-27)
- Pinpoint: H.B. 26-1400 entry
- File: b-digest26.txt

**Fact:** Direct distribution allocation.

> The act changes the allocation of the direct distribution by specifying that, beginning with the direct distribution occurring on July 1, 2026, and on July 1 of each year thereafter, PERA is required to allocate the direct distribution to the trust funds of each division of PERA on an actuarial basis to maximize PERA's blended total contribution amount in a manner that limits, to the extent possible, the triggering of automatic adjustment provisions, which are triggered

## Vouchers and tax credits

### B50. Chalkbeat Colorado, Amendment 80 (2024)

- Type: secondary
- Issuing body: Chalkbeat (news)
- Date: 2024-11
- URL: https://www.chalkbeat.org/colorado/2024/11/05/amendment-80-election-results-2024/ (accessed 2026-12-27)
- Pinpoint: article body
- File: b-cb-a80.txt

**Fact:** Amendment 80 defeated (unofficial).

> A ballot measure that would enshrine school choice in Colorado’s constitution has been defeated, according to unofficial election returns.

### B51. Chalkbeat Colorado, Governor Polis on the federal education tax credit

- Type: secondary
- Issuing body: Chalkbeat (news)
- Date: 2026-05-09
- URL: https://www.chalkbeat.org/colorado/2026/05/09/colorado-governor-jared-polis-talks-federal-education-tax-credit-program/ (accessed 2026-12-27)
- Pinpoint: article body
- File: b-cb-optin.txt

**Fact:** Colorado opted in.

> Polis, the first Democratic governor to opt in, said during the event that he doesn’t want Colorado to leave money on the table that could benefit all kids in the state.

## 2027 session

### B52. H.B. 26-1331 bill page, 2026 interim suspended

- Type: bill
- Issuing body: General Assembly
- Date: signed 2026-06-02
- URL: https://leg.colorado.gov/bills/hb26-1331 (accessed 2026-12-27)
- Pinpoint: bill summary
- File: b-hb26-1331.txt
- Note: Researcher note: no 2027 interim bill package on school finance or property tax was found.

**Fact:** Interim committee limits.

> Prohibits the legislative council of the general assembly from prioritizing any requests for interim committees, including task forces, for the 2026 interim;

**Fact:** Listed committees barred from meeting and recommending.

> Prohibits meetings, field trips, and legislative recommendations and reports by, and suspends for one year certain reports required to be submitted to, existing interim committees, including the capital development committee; legislative oversight committee for Colorado jail standards; American Indian affairs interim committee; legislation inside advisory council review committee; Colorado health insurance exchange oversight committee; legislative oversight committee concerning the treatment of persons with behavioral health disorders in the criminal and juvenile justice systems; pension review commission and pension review subcommittee; legislative oversight committee concerning tax policy

### B53. FY 2027-28 briefing, Governor's request (proposed, not enacted)

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-12-03
- URL: https://content.leg.colorado.gov/sites/default/files/fy2027-28_edubrf2.pdf (accessed 2026-12-27)
- Pinpoint: mill levy correction methodology
- File: b-edubrf27.txt

**Fact:** Proposed levy reconstruction change.

> According to the request, this change in methodology would generate an estimated additional $12.0 million in local share in FY 2027-28, and $52.0 million when fully corrected. This change would increase total program mills by up to one mill a year for between 17 and 20 districts

## NCES revenues

### B54. Revenues and Expenditures for Public Elementary and Secondary Education: School Year 2023-24 (Fiscal Year 2024) (NCES 2026-008)

- Type: agency document
- Issuing body: National Center for Education Statistics
- Date: April 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf (accessed 2026-12-27)
- Pinpoint: Tables 1, 2 and 4
- File: b-nces24.txt

**Fact:** Table 1 columns.

> Table 1. Source of revenues and type of expenditures for public elementary and secondary education, by state or jurisdiction: FY 2024 Revenues [in thousands of dollars] Expenditures [in thousands of dollars] State or jurisdiction Total Local1 State Federal2 Total Total current3 Capital outlay4 Other5

**Fact:** Table 1, United States and Colorado (thousands of dollars).

> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060 $1,014,384,966 7, 8, 9 $869,620,176 7, 8 $109,015,607 7, 8 $35,749,182 7, 9

> Colorado 17,049,185 9,239,499 6,392,279 1,417,407 16,776,770 13,782,834 2,200,841 793,095

**Fact:** Table 2 title.

> Table 2. Amounts and percentage changes of inflation-adjusted total revenues per pupil, by year and state or jurisdiction: FY 2022 through FY 2024

**Fact:** Table 2, United States and Colorado.

> United States3 $20,273 $20,548 4 1.4 $21,065 4 2.5

> Colorado 17,975 18,616 3.6 19,695 5.8

**Fact:** Table 4, United States and Colorado.

> United States6 49,286,224 $17,644 7, 8 $10,329 7, 8 $6,623 7, 8 $1,215 7, 8 $919 7, 8 $366 7, 8 $974 7, 8 $1,689 7, 8 $728 7, 8 $732 7, 8 $663 7, 8 $30 8

> Colorado 865,661 15,922 8,475 6,807 1,196 917 269 1,160 1,489 471 1,305 553 88

Computed from Table 1, in whole dollars (Colorado, FY 2024; per student uses the Table 4 membership of 865,661):

| Source | Amount | Share | Per student |
|---|---|---|---|
| Local | $9,239,499,000 | 54.2% | $10,673 |
| State | $6,392,279,000 | 37.5% | $7,384 |
| Federal | $1,417,407,000 | 8.3% | $1,637 |
| Total | $17,049,185,000 | 100.0% | $19,695 |

Local revenue in NCES counts includes overrides and bond levies, so it is not the formula's local share.

**Shanker / Rutgers profile URL** (secondary; returned HTTP 200, content not read): https://schoolfinancedata.org/sites/default/files/data/profiles26_co.pdf


## Added quotes (assessed value, outlook, vote records, conflicts)

### B55. Economic and Revenue Forecast, December 2026 (school finance, assessed value, fund outlook)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-12
- URL: https://content.leg.colorado.gov/sites/default/files/2026-12/dec2026-forecast-for-web-accessible.pdf (accessed 2026-12-27)
- Pinpoint: pp. 34-38, 79-83
- File: b-dec26.txt
- Note: Forecast, not enacted law.

**Fact:** State Education Fund income and Kids Matter.

> The Colorado Constitution requires the SEF to receive one-third of 1 percent of taxable income. In FY 2026-27, the SEF is expected to receive $1.23 billion as a result of this requirement. The SEF transfer is estimated at $1.27 billion in FY 2027-28, with higher amounts in later years resulting from growth in taxable income among Colorado taxpayers. In addition, the Kids Matter Account within the SEF is expected to receive $235 million in FY 2026-27 and $247 million in FY 2027-28, and higher amounts in future years.

**Fact:** Schools and other local governments rate wording (see Conflicts).

> For residential property, the bill resulted in a lower 7.05 percent assessment rate for taxes imposed by schools and other local governmental entities.

**Fact:** Statewide school district assessed value by year (columns: residential, nonresidential, total, in millions).

> 2025 $105,950 16.1% $93,182 2.6% $199,132 9.4% 2026 $107,213 1.2% $88,188 -5.4% $195,401 -1.9% 2027f $105,867 -1.3% $87,472 -0.8% $193,339 -1.1%

**Fact:** Amendment 87 revenue estimate.

> This forecast projects that Amendment 87 will increase state revenue by $1.26 billion in FY 2026-27, $2.76 billion in FY 2027-28, and $2.89 billion in FY 2028-29 (Table 1, Line 5).

### B56. C.R.S. 39-1-104.2 editor's note (votes) and 39-3-210 (repealed local backfill)

- Type: statute
- Issuing body: General Assembly; OLLS compilation
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-39.htm (accessed 2026-12-27)
- Pinpoint: 39-1-104.2 editor's notes; 39-3-210
- File: crs2026-title-39.txt
- Note: Amendment B = Gallagher repeal (2020); Proposition 120 (2021).

**Fact:** Amendment B vote.

> FOR: 1,740,395 AGAINST: 1,285,136

**Fact:** Proposition 120 vote.

> FOR: 652,382 AGAINST: 866,197

**Fact:** Backfill section repealed.

> 39-3-210. Reporting of property tax revenue reductions - reimbursement of local governmental entities - definitions - local government backfill cash fund - creation - repeal. (Repealed)

### B57. JBC FY 2024-25 Education staff briefing and Appropriations Report SEF table

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: FY 2024-25 briefing; FY 2026-27 report
- URL: https://content.leg.colorado.gov/sites/default/files/fy2024-25_edubrf2.pdf (accessed 2026-12-27)
- Pinpoint: briefing summary table
- File: b-edubrf24.txt

**Fact:** FY 2023-24 factor as 142,211,003.

> Budget Stabilization Factor 142,211,003 (142,211,003) 0

### B58. Appropriations Report FY 2026-27, State Education Fund table

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026
- URL: https://content.leg.colorado.gov/sites/default/files/FY26-27ApprReptA.pdf (accessed 2026-12-27)
- Pinpoint: Appendix G, Table 2
- File: b-apprept27.txt

**Fact:** Kids Matter diversion in the SEF table.

> Diversion to Kids Matter Account 0.0 228.7

## Not found

- District-level target levy and override revenue, and district levy or assessed value after FY 2024-25. Checked the handbook, the LCS override-match memo and web search of content.leg.colorado.gov.
- Any Steamboat Springs TABOR retention vote after the 2026 handbook. One web search and no local election source opened.
- A legislative source describing the 1935, 1943, 1952, 1957, 1969 or 1973 school finance acts. Only the 1988 uniform mill (B22) was found. Court descriptions are Part C.
- Official vote counts for Amendments 23, 66, 73, 80, 87 and Proposition NN (Amendment B and Proposition 120 counts are in B56).
- Any separate state backfill paid to school districts for property tax reductions (the state share rises under the formula; 39-3-210 local backfill is repealed).
- A legislative source saying Amendment 66 failed (only Chalkbeat, B36).
- An enacted FY 2026-27 appropriation for the override match (staff table shows $0).
- 2027 prefiled bills: none found by search; the bill list for 2027 was not browsed.
- The S.B. 26-135 Governor's proclamation after the November 2026 election.
- Latest BEST award list (June 2026).
- Any enacted state K-12 voucher, education savings account or tax credit scholarship. No statute found; this is not a full title search.
- Whether Colorado's governor-elect will keep the federal tax credit opt-in: not checked on an open source.

## Needed from the owner

- Colorado Department of Education mill levy and override files by district (www.cde.state.co.us; not requested): total program mills, target mills, override revenue and assessed value for Aspen, Platte Valley (Weld), Steamboat Springs, Denver, Pueblo City and Center, FY 2025-26 or 2026-27.
- Official 2026 canvass for Proposition NN and Amendment 87, and official results for Amendments 73, 80 and 66 (www.sos.state.co.us; not requested).
- Routt County 2026 ballot results for any Steamboat Springs school district question.

## Conflicts

1. Kids Matter Account FY 2026-27: $212.3 million (B41) vs $213.3 million (B42, footnote); the report's SEF table shows $228.7 million (B58) and the December 2026 forecast $235 million (B55).
2. General Fund and State Public School Fund shares: the report table (B42) shows General Fund $4,388,686,861 and SPSF $168,223,094; the memo (B41) says $4.3 billion and $238.2 million after moving $70 million.
3. Balancing memo (B25): the body calls $4,360,696,367 qualified revenue; its Table 3 shows that is total local share and qualified revenue is $4,111,729,624.
4. Budget stabilization factor start: FY 2009-10 (B32) vs FY 2010-11 (State Auditor table, B31, begins 2011).
5. Total program reserve fund: the 2026 handbook describes it for FY 2025-26, while current 22-54-107(5)(b) makes it district discretion from 2025-26 (B4).
6. December 2026 forecast text applies 7.05 percent to "schools and other local governmental entities"; 39-1-104.2 sets lower rates for other local governments (B55, B16).
7. State Auditor lists no FY 2024 amount; FY 2023-24 factor is $141.2 million (B32) while a JBC FY 2024-25 briefing shows 142,211,003 (B57).
8. Chalkbeat Amendment 73 percentages sum to 101 (B36).

# Part C: court cases


Built 2026-12-27. Quotes are verbatim from the saved text, including the text-recognition errors of the Harvard Caselaw Access Project (HCAP) copies (for example "Lwjan", "finane-ing"). Correct those before any page quotes them. Each quote's label says whether it is from the lead or majority opinion, a concurrence or a dissent; unlabeled parties, claims and results come from the court's main opinion.

## The Lobato chain

| Step | Court and date | Decided | Ordered | Source |
|---|---|---|---|---|
| 0 | Denver District Court, 2006 | Claims dismissed: adequacy is nonjusticiable beyond Amendment 23; school districts lack standing | Dismissal | C2 |
| 1 | Court of Appeals, January 24, 2008 | Districts lack standing; parents' claim is a political question | Affirmed dismissal | C3 |
| 2 | Supreme Court, October 19, 2009 (4-3) | Claim is justiciable; test is rational relation to the "thorough and uniform" mandate. Did not reach district standing | Reversed; remanded for trial. No funding ordered; no finding that the system was unconstitutional | C4 |
| 3 | Denver District Court, December 2011 | System not rationally related to the Education Clause; violates the Local Control Clause | Enjoined the finance system; stayed the injunction to give the state time | C5 (¶ 6), C21 |
| 4 | Supreme Court, May 28, 2013 (4-2) | System complies with both clauses | Reversed. The 2011 injunction did not survive; no change ordered | C5 |

The Colorado Supreme Court ruled twice (2009 and 2013), not four times. "Four rulings" counts the Court of Appeals and the 2011 trial order.

## Lujan (1982)

### C1. Lujan v. Colorado State Board of Education, 649 P.2d 1005 (Colo. 1982), lead opinion and special concurrence, via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Colorado Supreme Court, No. 79SA276
- Date: May 24, 1982
- URL: https://static.case.law/p2d/649/cases/1005-01.json
- Accessed: 2026-12-27
- Pinpoint: 649 P.2d at the page given with each quote. Hodges, C.J., wrote the lead opinion; Erickson, J., specially concurred; Dubofsky, J., and Lohr, J., dissented; Quinn, J., did not participate
- File: c-lujan.txt

**Fact:** Plaintiffs, defendants, claim (lead opinion) (at 1010)

> Appellants are the Colorado State Board of Education and its members. Intervenors-Appellants are 26 school districts within Colorado who challenge the trial court’s declaration. The appellees are school children residing in 16 of the 181 school districts located within the state, who, as plaintiffs below, sought a ruling that the school finance system was unconstitutional.

**Fact:** Trial court ruling (lead opinion) (at 1010)

> The trial court determined that the school finance system, which derives approximately forty-seven percent of its operating income from local property tax levies, violates the equal protection provisions of the United States and the Colorado Constitutions, and also violates the Colorado constitutional mandate that a “thorough and uniform” system of public schools be provided. Colo. Const. Art. IX, Sec. 2. We reverse the trial court’s judgment.

**Fact:** Holding (lead opinion) (at 1011)

> Contrary to the trial court, we hold that Colorado’s school finance system does not violate Article IX, Section 2 of the Colorado Constitution, nor does it deny equal protection of the law to plaintiffs-appellees, or those similarly situated. We also hold, contrary to the trial court, that Colorado’s method of capital outlay financing is constitutional and rule that this method of capital financing, whereby each local school district is governed by a limitation on its taxing authority, is rationally related to a legitimate state purpose.

**Fact:** Meaning of article IX, section 2 (lead opinion) (at 1018-1019)

> The constitutional mandate which requires the General Assembly to establish “a thorough and uniform system of free public schools,” is not a mandate for absolute equality in educational services or expenditures. Rather, it mandates the General Assembly to provide to each school age child the opportunity to receive a free education, and to establish guidelines for a thorough and uniform system of public schools.

**Fact:** What the court did not decide or endorse (lead opinion) (at 1025)

> Thus, whether a better financing system could be devised is not material to this decision, as our sole function is to rule on the constitutionality of our state’s system. This decision should not be read to indicate that we find Colorado’s school finance system to be without fault or not requiring further legislative improvements.

**Fact:** A justice necessary to the result criticized the system (Erickson, J., special concurrence) (at 1025-1026)

> As the majority opinion implies, the Colorado school finance system is not without fault and should be revised by the General Assembly to correct the disparity in the educational opportunities which are available in the different counties and school districts in Colorado. The fact that a bare majority of the justices reviewing this case has concluded that the present system meets the minimum standards of equal protection under the United States and Colorado Constitutions should not be interpreted as an approval of the statutory plan.

**Fact:** Dissent (Lohr, J.), not the holding (at 1032)

> The majority finds no constitutional flaw in Colorado’s statutorily-created system of financing public elementary and secondary education, and reverses the judgment of the trial court. My analysis of the relevant statutes leads me to the conclusion that they fail to accord equal protection of the laws to all Colorado schoolchildren, contrary to Colo.Const. Art. II, § 25, and do not establish a “thorough and uniform” system of public schools throughout Colorado, as mandated by Colo.Const. Art. IX, § 2. Therefore, I respectfully dissent.

## Lobato v. State: four rulings, in order

### C2. Denver District Court, order dismissing Lobato v. State, No. 05 CV 4794 (2006), copy posted by NCES

- Type: court opinion (trial court order; copy on an agency site)
- Issuing body: Denver District Court (Judge Michael A. Martinez); copy hosted by the National Center for Education Statistics
- Date: 2006 (the date line in this copy is blank and unsigned)
- URL: https://nces.ed.gov/edfin/pdf/lawsuits/Lobato_v_CO_06.pdf
- Accessed: 2026-12-27
- Pinpoint: PDF pages 1-3
- File: c-lobato2006.txt

**Fact:** Case number and motion

> THIS MATTER is before the Court on the motion of Defendant’s to dismiss for lack of subject matter jurisdiction and failure to state a claim, filed August 24, 2005.

**Fact:** Ruling

> The current financing scheme is in accord with the minimum mandates of Amendment 23, does not pose a constitutional question, and is therefore non-justiciable.

**Fact:** Result

> Therefore the Defendants’ motion to dismiss Plaintiffs’ complaint is granted on all claims.

### C3. Lobato v. State, 216 P.3d 29 (Colo. App. 2008), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Colorado Court of Appeals, No. 06CA0733
- Date: January 24, 2008
- URL: https://static.case.law/p3d/216/cases/0029-01.json
- Accessed: 2026-12-27
- Pinpoint: 216 P.3d at the page given. Opinion by Webb, J.; Casebolt and Terry, JJ., concurred
- File: c-lobatoapp.txt

**Fact:** Who sued (at 32)

> Plaintiffs, Anthony Lobato, as an individual and as a parent and natural guardian of Taylor and Alexa Lobato, and forty-six other persons in their capacities as taxpayers and parents of children in various Colorado school districts (parents), together with fourteen school districts in the San Luis Valley (school districts),

**Fact:** Holding (majority) (at 32)

> We conclude that as political subdivisions, the school districts lack standing, and that the parents’ challenge to the adequacy of school financing is a nonjustieiable political question. Having so concluded, we do not decide whether the parents’ claims, if justiciable, are nevertheless precluded by Colorado Constitution article IX, section 17 (Amendment 23). Therefore, we affirm.

### C4. Lobato v. State, 218 P.3d 358 (Colo. 2009) ("Lobato I"), majority opinion, via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Colorado Supreme Court, No. 08SC185
- Date: October 19, 2009
- URL: https://static.case.law/p3d/218/cases/0358-01.json
- Accessed: 2026-12-27
- Pinpoint: 218 P.3d at the page given. Bender, J., for the court; Rice, J., dissented, joined by Coats and Eid, JJ.
- File: c-lobato2009.txt

**Fact:** Who sued (at 362)

> Plaintiffs are composed of two groups. The first group consists of parents from eight school districts across the state acting in their individual capacities and on behalf of their school age children ("plaintiff parents"). The second group consists of fourteen school districts in the San Luis Valley ("plaintiff school districts"). Plaintiffs brought suit against the State of Colorado, the Colorado State Board of Education, the Commissioner of Education, and the Governor (collectively "state defendants")

**Fact:** Claim (at 362)

> Plaintiffs claim that the system, because it is underfunded and allocates funds on an irrational and arbitrary basis, violates the education clause's mandate that the General Assembly provide a "thorough and uniform" system of public education.

**Fact:** Disposition (majority) (at 364)

> Hence, we reverse the judgment of the court of appeals We remand this case to the court of appeals to be returned to the trial court for proceedings consistent with this opinion.

**Fact:** Standard the plaintiffs had to meet (majority) (at 363-364)

> Accordingly, the plaintiffs must be provided the opportunity to prove their allegations. To be successful, they must prove that the state's current public school financing system is not rationally related to the General Assembly's constitutional mandate to provide a "thorough and uniform" system of public education. On remand, the trial court must give substantial deference to the legislature's fiscal and policy judgments. It may appropriately rely on the legislature's own pronouncements concerning the meaning of a "thorough and uniform" system of education. If the trial court finds the current system of public finance irrational and thus unconstitutional, then that court must permit the legislature a reasonable period of time to change the funding system so as to bring the system in compliance with the Colorado Constitution.

**Fact:** Claims held justiciable (majority) (at 363)

> As was the case in Lwjan, this claim triggers the court's responsibility to review the state's public school funding scheme to determine whether the existing funding system is rationally related to the General Assembly's constitutional mandate to provide a "thorough and uniform" system of public education. Treating the plaintiffs' allegations as true, we hold that plaintiffs' constitutional challenges to Colorado's public school finane-ing scheme are justiciable.

**Fact:** Amendment 23 did not bar the claim (majority) (at 363)

> Article IX, section 17 of the Colorado Constitution ("Amendment 23") does not affect our holding that the plaintiffs present a justi-ciable claim for relief. Amendment 23 pre-seribes minimum increases for state funding of education, but it was not intended to qualify, quantify, or modify the "thorough and uniform" mandate expressed in the education clause

**Fact:** School districts’ standing not reached (majority) (at 363)

> Because none of the parties contest that the plaintiff parents possess standing, we hold that it was unnecessary for the court of appeals to decide this issue, and reverse the court of appeals on this issue.

**Fact:** Relief the plaintiffs had asked for (at 366)

> Plaintiffs sought a declaration from the trial court that the existing system of public school finance is unconstitutional under the education clause and the local control clause. Plaintiffs also sought an injunction compelling the state defendants to establish, fund, and maintain a thorough and uniform system of free public schools throughout the state. They asked that the court retain continuing jurisdiction over the matter until the state defendants complied with their constitutional obligations.

**Fact:** Vote (at 376)

> Justice RICE dissents, and Justice COATS and Justice EID join in the dissent.

**Fact:** Later change in the finance act since Lujan (footnote; not attributed to Lujan) (at 376)

> We note that there have been substantial changes in the PSFA since Lujan was decided in 1982. Much of this detail is discussed in Mesa County Board of County Commissioners v. State, 203 P.3d 519, 525-26 (Colo.2009). For example, the state's share of funding for the public school total program has risen significantly from 43 percent in 1982 to 64 percent in 2007, while the local school districts' share decreased from 47 percent to 36 percent over the same period of time.

### C5. Lobato v. State, 2013 CO 30, 304 P.3d 1132 majority opinion, via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Colorado Supreme Court, No. 12SA25, direct appeal from the Denver District Court
- Date: May 28, 2013
- URL: https://static.case.law/p3d/304/cases/1132-01.json
- Accessed: 2026-12-27
- Pinpoint: Paragraph (¶) numbers. Rice, J., for the court; Bender, C.J., and Hobbs, J., dissented; Márquez, J., did not participate
- File: c-lobato2013.txt

**Fact:** What the 2011 trial court held and ordered, as the Supreme Court described it (¶ 6)

> The case proceeded to trial. Plaintiffs and Defendants presented extensive evidence addressing the constitutionality of the public school financing system. Adopting the Plaintiffs' proposed findings of fact and conclusions of law almost verbatim, the trial court held that Colorado's current public school financing system is not rationally related to the General Assembly's constitutional mandate to provide a "thorough and uniform" system of free public schools. The trial court also held that the "irrational" public school financing system violates the Local Control Clause because it deprives individual school districts of the opportunity to implement the Education Clause's "thorough and uniform" mandate. Accordingly, the trial court enjoined Defendants from continuing to execute the current public school financing system. The trial court stayed enforcement of this injunction to provide the state reasonable time to create and implement a system of public school financing that complies with the Colorado Constitution.

**Fact:** Holding and disposition (majority) (¶ 1)

> The public school financing system enacted by the General Assembly complies with the Colorado Constitution. It is rationally related to the constitutional mandate that the General Assembly provide a "thorough and uniform" system of public education. Colo. Const. art. IX, § 2 (the "Education Clause"). It also affords local school districts control over locally-raised funds and therefore over "instruction in the public schools." Colo. Const. art. IX, § 15 (the "Local Control Clause"). As such, the trial court erred when it declared the public school financing system unconstitutional. We accordingly reverse.

**Fact:** Meaning of "thorough and uniform" (majority) (¶ 16)

> We hold that the phrase "thorough and uniform" in the Education Clause describes a free public school system that is of a quality marked by completeness, is comprehensive, and is consistent across the state.

**Fact:** Burden of proof (majority) (¶ 23)

> We presume that the statutes that make up the public school financing system are constitutional, and we will uphold the legislation unless the Plaintiffs have proven beyond a reasonable doubt that the statutes fail to pass the Lobato I rational basis test, and are therefore unconstitutional.

**Fact:** Limit of the holding: money may not be optimal (majority) (¶ 33)

> The Plaintiffs did not establish beyond a reasonable doubt that the system fails to pass constitutional muster under the Lobato I rational basis test. While we sympathize with the Plaintiffs and recognize that the public school financing system might not provide an optimal amount of money to the public schools, the statutory public school financing system itself is constitutional.

**Fact:** Capital construction by bonds (majority) (¶ 32)

> This mechanism contributes to the rational relationship between the public school financing system and the "thorough and uniform" mandate because bonded indebtedness gives local school districts the authority to generate funding for capital improvements that help facilitate the implementation of a public school system that is of a quality marked by completeness, is comprehensive, and is consistent across the state.

**Fact:** Local control and mill levy overrides (majority) (¶ 44)

> The system also provides mill levy override and bonded indebtedness mechanisms which authorize school districts to raise additional revenue beyond their total programs. These mechanisms afford school districts the opportunity to exert additional local control over instruction by generating and using supplemental local funds. While we recognize that "disparities in wealth" may impair a low-wealth district's ability to pass mill levy overrides and bonded indebtedness, such a "result, by itself, does not strike down the entire school finance system" on Local Control grounds

**Fact:** Justiciability kept as law of the case (majority) (¶ 13)

> We perceive no changed conditions, - factual - errors, - intervening changes in the law, or evidence of manifest injustice that might call this prior ruling into question. Thus, we refuse to reconsider the justiciability issue and instead adhere to Lo-bato I as the law of the case.

**Fact:** Vote

> Chief Justice BENDER dissents, and Justice HOBBS joins in the dissent.

**Fact:** Non-participation

> Justice MARQUEZ does not participate.

**Fact:** Dissent (Bender, C.J.), not the holding

> Today, the majority abdicates this court's responsibility to give meaningful ef-feet to the Education Clause's guarantee that all Colorado students receive a thorough and uniform education.

### C21. Lobato v. State, No. 2005CV4794, Findings of Fact and Conclusions of Law (Denver Dist. Ct. Dec. 9, 2011), copy posted by Harvard Law School (reversed in 2013)

- Type: court opinion (trial court judgment; copy on a university site)
- Issuing body: Denver District Court (Judge Sheila A. Rappaport); copy hosted by the Youth Law and Policy project site at ylab.law.harvard.edu
- Date: December 9, 2011
- URL: https://ylab.law.harvard.edu/wp-content/uploads/2026/02/CO183-page-decision-issued-on-December-9-2011.pdf
- Accessed: 2026-12-27
- Pinpoint: Printed pages 181-183 (PDF pages 187-189), parts VIII and IX
- File: c-lobato2011.txt

**Fact:** Conclusion of the trial court (reversed) (printed page 182)

> Based upon all of the foregoing, and applying the standard enunciated by the Supreme Court, the Court concludes that the Colorado public school finance system is not rationally related to the mandate to establish and maintain a thorough and uniform system of free public schools. On the contrary, the public school finance system is irrational, arbitrary, and severely underfunded. This results in the denial of the rights of the Individual Plaintiffs guaranteed by Article IX, section 2 of the Colorado constitution and the rights and powers of the School Districts pursuant to Article IX, sections 2 and 15.

**Fact:** Remedy: money was not ordered in any amount (reversed) (printed page 182)

> The Court finds that the Colorado public school finance system is unconstitutional. Evidence establishes that the finance system must be revised to assure that funding is rationally related to the actual costs of providing a thorough and uniform system of public education. It is also apparent that increased funding will be required. These are appropriately legislative and executive functions in the first instance.

**Fact:** Injunction, paragraph 1 (reversed) (printed page 182)

> Defendants are enjoined from adopting, implementing, administering, or enforcing any and all laws and regulations that fail to establish, maintain, and fund a thorough and uniform system of free public schools throughout the state that fulfills the qualitative mandate of the Education Clause and the rights guaranteed to the Plaintiffs thereunder and that is in full compliance with the requirements of the Local Control Clause; including, without limitation the Public School Finance Act of 1994 in its entirety, categorical funding programs, and capital construction funding laws and regulations;

**Fact:** Injunction, paragraph 2 (reversed) (printed page 182)

> Defendants are further enjoined to design, enact, fund, and implement a system of public school finance that provides and assures that adequate, necessary, and sufficient funds are available in a manner rationally related to accomplish the purposes of the Education Clause and the Local Control Clause;

**Fact:** Stay (reversed) (printed pages 182-183)

> The Court hereby stays the enforcement of the injunctive relief set forth hereinabove in order to provide the State with a reasonable time to create and implement a system of public school finance that meets the mandates of the Education Clause and the Local Control Clause. This stay shall continue in effect until final action by the Colorado Supreme Court upon appeal of the Court’s decision; provided that if appeal is not perfected to the Colorado Supreme Court, this Court shall review the stay upon application of either party submitted no earlier than the conclusion of the 2012 legislative session. While this stay is in place and until further action by the Supreme Court or this Court, the present financing formula and funding may remain in effect.

## Tax cases: Mesa County (2009) and the H.B. 21-1164 interrogatory (2021)

### C6. Mesa County Board of County Commissioners v. State, 203 P.3d 519 (Colo. 2009), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Colorado Supreme Court, No. 08SA216
- Date: March 16, 2009
- URL: https://static.case.law/p3d/203/cases/0519-01.json
- Accessed: 2026-12-27
- Pinpoint: 203 P.3d at the page given. Mullarkey, C.J., for the court; Coats, J., concurred in part and in the judgment; Eid, J., dissented. Article X, section 20 (TABOR) of the Colorado Constitution
- File: c-mesa.txt

**Fact:** What was appealed (at 522)

> This is an appeal from a declaratory judgment order of the Denver District Court holding unconstitutional the amendments made by SB 07-199 to the local share of the funding formula of the School Finance Act. The district court held that SB 07-199 violated article X, section 20 of the Colorado Constitution. We reverse the district court's order and remand the case with directions to enter judgment for the defendants.

**Fact:** What S.B. 07-199 did (at 523)

> In the 2007 amendments to the Public School Finance Act at issue here, the General Assembly changed the local share of public school funding to reflect the fact that voters in 174 of the state's 178 school districts approved broadly worded ballot issues waiving the revenue limits of article X, section 20. The effect of SB 07-199 is to shift some of the burden of funding public schools from the state back to the local school districts.

**Fact:** Dollar effect in the first year, as found by the court (at 523)

> In its first year of operation, SB 07-199 shifted funding liability of approximately $117.8 million from the state to local school districts.

**Fact:** Holding (majority) (at 523)

> We conclude that the General Assembly was acting within constitutional limits when it amended the School Finance Act. SB 07-199's treatment of the school districts as the relevant taxing authorities for purposes of waiving the revenue limits is consistent with the constitutional provisions governing dual state/local funding and the constitutional provisions applicable to public education. Interpreting article X, section 20's various provisions harmoniously leads to the conclusion that only one election at the school district level was required in this case, and the local school district elections fulfilled that election requirement.

**Fact:** No statewide vote needed (majority) (at 536)

> The school districts remained the relevant taxing authority for purposes of the locally raised revenue, and a statewide vote is not required to waive a revenue limit at the local level.

**Fact:** No new tax or rate (majority) (at 536)

> SB 07-199 does not establish a new tax or increase tax rates. Rather, it allows the public school funding system to capture increased property tax revenues resulting from increased property values.

**Fact:** Vote (at 536)

> Justice COATS concurs in part and in the judgment. Justice EID dissents.

### C7. In re Interrogatory on House Bill 21-1164, 2021 CO 34

- Type: court opinion (answer to a legislative interrogatory, Colo. Const. art. VI, § 3)
- Issuing body: Colorado Supreme Court, No. 21SA97
- Date: May 24, 2021
- URL: https://www.coloradojudicial.gov/sites/default/files/2024-05/21SA97.pdf
- Accessed: 2026-12-27
- Pinpoint: Paragraph (¶) numbers. Gabriel, J., for the court (en banc); Samour, J., concurred in the answer only; Boatright, C.J., dissented
- File: c-hb1164.txt

**Fact:** Question asked (¶ 2)

> Given that most school districts obtained voter approval to retain all excess property tax revenue but were required, without legal authority, to subsequently reduce their total program mill levies, can the General Assembly, having already mandated that those school districts reset their total program mill levies to the levels that would have been in effect but for the unauthorized reductions, now require such school districts to: (a) gradually eliminate the temporary property tax credits as provided in House Bill 21-1164; and (b) do so without again obtaining voter approval?

**Fact:** Answer (majority) (¶ 3)

> In the unique circumstances now before us, we conclude that the General Assembly may require the districts at issue to gradually eliminate the temporary tax credits as provided in House Bill 21-1164 without again obtaining voter approval. Here, school district voters previously approved waivers of the applicable TABOR limits; per the erroneous advice of the Colorado Department of Education (“CDE”), the school districts did not implement those waivers; and, in House Bill 21-1164, the General Assembly seeks to eliminate the tax credits at issue simply to effectuate what the voters had previously authorized. In these circumstances, we perceive nothing in TABOR requiring further voter approval.

**Fact:** The history the court relied on (¶ 3)

> Here, school district voters previously approved waivers of the applicable TABOR limits; per the erroneous advice of the Colorado Department of Education, the school districts did not implement those waivers; and, in House Bill 21-1164, the General Assembly seeks to eliminate the tax credits at issue simply to effectuate what the voters had previously authorized.

**Fact:** Local control and coercion (majority) (¶ 54)

> House Bill 21-1164 does no more than implement, in part, this dual funding system, and, contrary to the Opposing Legislators’ position, we perceive nothing in that legislation that can be deemed as coercive.

**Fact:** What the court did not decide (¶ 55)

> Nor may the General Assembly simply label any past mill levy as “incorrect” as a cover for raising taxes without prior voter approval. Rather, we simply conclude, in the unique circumstances presented, that the General Assembly may act to effectuate mill levies that voters have previously approved but that, due to an error, were not given full effect. We express no opinion on, nor should anything in this opinion be read to condone, the type of two-step procedure for evading TABOR requirements that the Opposing Legislators and Colorado Rising State Action posit.

**Fact:** Vote

> JUSTICE SAMOUR concurs in the answer only. CHIEF JUSTICE BOATRIGHT dissents.

**Fact:** Dissent (Boatright, C.J.), not the holding (¶ 78)

> Here, without voter approval, HB 21-1164 will increase the mill levy “above that for the prior year” in 127 school districts.

### C8. Colorado Revised Statutes 2026, section 22-54-106(2.1) (mill levy correction, as current law)

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: 2026
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- Pinpoint: § 22-54-106(2.1)(a)(I)-(II)
- File: crs2026-title-22.txt

**Fact:** Finding that the 1994-2006 reductions were void

> The general assembly finds that, for property tax years 1994 through 2006, subsection (2)(a)(III) of this section, as it existed before May 9, 2007, was wrongly interpreted and applied to reduce several districts' property tax mill levies to the number of mills that a district could levy under the property tax revenue limitation imposed by section 20 of article X of the state constitution, even though the district had obtained voter approval to retain and spend revenue in excess of that property tax revenue limitation. The general assembly finds, therefore, that the reductions in district mill levies for property tax years 1994 through 2006 were not authorized by statute and are void for purposes of determining a district's correct mill levy pursuant to this subsection (2.1) for the 2020 property tax year and property tax years thereafter, and the determination and levy of the correct number of mills that a district is required to levy pursuant to this subsection (2.1) does not require action by the district other than to certify the mill levy.

**Fact:** Why a phased correction

> The general assembly further finds that immediately correcting the unauthorized reductions in mill levies by restoring the district total program mill levies to the correct numbers of mills without awarding a property tax credit would work an unacceptable hardship on district taxpayers. The general assembly finds, therefore, that it is appropriate to correct the unauthorized reductions in mill levies by requiring the department of education to adopt a correction schedule by which districts must reduce the property tax credit awarded pursuant to subsection (2.1)(d) of this section and thereby give full effect to the restoration of the correct number of mills.

## Amendment 23 and the budget stabilization factor: Dwyer (2015)

### C9. Dwyer v. State, 2015 CO 58, 357 P.3d 185, via Harvard Caselaw Access Project

- Type: court opinion (original proceeding under C.A.R. 21)
- Issuing body: Colorado Supreme Court; the HCAP copy reads "Supreme Court Case No. 15S422"
- Date: September 21, 2015
- URL: https://static.case.law/p3d/357/cases/0185-01.json
- Accessed: 2026-12-27
- Pinpoint: Paragraph (¶) numbers. Rice, C.J., for the court; Márquez, J., dissented, joined by Hood and Gabriel, JJ. Article IX, section 17 (Amendment 23)
- File: c-dwyer.txt

**Fact:** Who sued and the claim (¶ 1)

> Plaintiffs below sued the State of Colorado, the Commissioner of Education, and the Governor (collectively, "the State"), arguing that the negative factor is unconstitutional because it violates Amendment 23, a constitutional provision requiring annual increases to "statewide base per pupil funding."

**Fact:** Holding and disposition (majority) (¶ 1)

> We now conclude that Plaintiffs' complaint misconstrues the relationship between the negative factor and Amendment 23. By its plain language, Amendment 23 only requires increases to statewide base per pupil funding, not to total per pupil funding. We therefore hold that the negative factor does not violate Amendment 28: Accordingly, we make the rule absolute, and we remand the case to the trial court with instructions to dismiss Plaintiffs' complaint.

**Fact:** How the factor worked, as the court described it (¶ 11)

> Strictly speaking, the negative factor lowers neither base funding nor factor funding. Instead, the negative factor operates in concert with a hard statutory cap on total education funding.

**Fact:** Holding restated (majority) (¶ 26)

> In sum, we conclude that "statewide base per pupil funding" as articulated in Amendment 23 refers only to that single variable within the Act's school finance formula, not to total per pupil funding.

**Fact:** Questions not addressed (footnote 1)

> In its motion to dismiss, the State also argued that the trial court lacked subject matter jurisdiction and that Plaintiffs lacked standing. Because the State did not pursue these arguménts in its petition for a rule to show cause, we do not address them here.

**Fact:** Vote

> JUSTICE MARQUEZ dissents, and JUSTICE HOOD and JUSTICE GABRIEL join in the dissent.

### C10. Legislative Council Staff, School Finance in Colorado 2026 (what happened to the factor)

- Type: agency document
- Issuing body: Colorado Legislative Council Staff
- Date: 2026
- URL: https://content.leg.colorado.gov/publications/2026-school-finance-handbook
- Accessed: 2026-12-27
- Pinpoint: Section "Budget Stabilization Factor"
- File: lcs-handbook-2026.txt

**Fact:** Factor eliminated beginning FY 2024-25

> In an effort to generate budget savings for the state, House Bill 10-1369 included a factor called the budget stabilization factor. For most districts, after all the funding adjustments required by the school finance act were calculated, this factor reduced total funding proportionately across districts. Districts with limited state aid were instead required to contribute through a buyout of state spending on categorical programs. It remained in place through FY 2023-24 and was eliminated beginning in FY 2024-25. The budget stabilization factor has also been known as the negative factor.

**Fact:** Mill levy correction laws that followed

> This system was established in House Bill 20-1418, which reset total program mill levies that were erroneously reduced by CDE for districts that had already received voter approval to retain property tax revenue above their TABOR limit. The bill also required that districts approve tax credits equal to the difference between the target mill levy and the district’s current mill levy. House Bill 21-1164 then required that these credits be phased out based on a correction schedule established by CDE, beginning in the 2021 property tax year.

## Buildings: Giardino

### C11. Legislative Council Staff, Issue Brief 18-08, Building Excellent Schools Today (BEST) Program

- Type: agency document
- Issuing body: Colorado Legislative Council Staff (Kori Donaldson)
- Date: August 2018
- URL: https://content.leg.colorado.gov/sites/default/files/images/lcs/18-08_update_best_cop_ib.pdf
- Accessed: 2026-12-27
- Pinpoint: Page 1
- File: c-best1808.txt

**Fact:** The suit

> Prior to 1998, public school capital construction was largely funded from local rather than state sources. A class action lawsuit filed in 1998 changed how the state contributes to K-12 capital construction (Giardino v. Colorado State Board of Education). The Colorado Constitution requires the state to "provide for the establishment and maintenance of a thorough and uniform system of free public schools throughout the state, wherein all residents of the state, between the ages of 6 and 21 years, may be educated gratuitously." The lawsuit alleged that the state had not fulfilled its constitutional responsibility to establish and maintain a thorough and uniform system of public schools because of the deteriorating condition of many public schools and issues of overcrowding.

**Fact:** Settlement and what followed

> Senate Bill 00-181 implemented the terms of a settlement, which required the General Assembly to appropriate $190 million for public school capital construction over a period of 11 years. In 2008, the General Assembly enacted the BEST act, which replaced the financial assistance programs established pursuant to the lawsuit.

### C12. Joint Budget Committee staff, FY 2007-08 Budget Briefing, Department of Education (settlement terms)

- Type: agency document
- Issuing body: Colorado Joint Budget Committee staff
- Date: December 4, 2006
- URL: https://content.leg.colorado.gov/sites/default/files/edubrf_8.pdf
- Accessed: 2026-12-27
- Pinpoint: Section "School Capital Construction Funding", footnote 2 (PDF pages 9-10)
- File: c-edubrf8.txt

**Fact:** Settlement contingent on legislation

> The State settled the Alec Giardino, et al. v. the Colorado State Board of Education, et al. lawsuit concerning conditions existing in public school facilities. The settlement agreement was contingent upon the General Assembly adopting legislation that would provide a mechanism for funding capital construction, repair and maintenance in public schools -- a total of $190 million state funds over

**Fact:** One part of the appropriation

> total of $105.0 million is to be appropriated to the School Capital Construction Expenditures Reserve for capital expenditures of school districts that: (1) address immediate safety hazards or health concerns; (2) relieve excessive operating costs created by insufficient maintenance or construction spending; or (3) relieve conditions that detract from an effective learning environment.

## Local control and school taxes: the early cases, as later opinions state them

### C13. Owens v. Colorado Congress of Parents, Teachers & Students, 92 P.3d 933 (Colo. 2004), majority opinion, via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Colorado Supreme Court, No. 03SA364, direct appeal
- Date: June 28, 2004
- URL: https://static.case.law/p3d/92/cases/0933-01.json
- Accessed: 2026-12-27
- Pinpoint: 92 P.3d at the page given. Bender, J., for the court; Kourlis, J., dissented, joined by Rice and Coats, JJ. Article IX, section 15 (Local Control Clause)
- File: c-owens.txt

**Fact:** Who sued (at 935)

> The program was challenged in the district court by eight parents on behalf of their children as well as several concerned individuals and institutions (collectively "plaintiffs").

**Fact:** Holding (majority) (at 936)

> Given the mandates of article IX, section 15, we hold that the Pilot Program violates the local control requirements of our state constitution because it directs the school districts to turn over a portion of their locally-raised funds to nonpublic schools over whose instruction the districts have no control.

**Fact:** Disposition (at 944)

> For the reasons given above, we hold that the Colorado Opportunity Contract Pilot Program, sections 22-56-101 to -110, violates the local control provisions of article IX, seetion 15 of the Colorado Constitution. Accordingly, we affirm the judgment of the trial court and return the case to that court for further proceedings consistent with this opinion.

**Fact:** Claim not reached (at 937)

> Because resolution of this case depends only on our interpretation of article IX, section 15, we do not reach the question whether the program constitutes special legislation.

**Fact:** Belier v. Wilson (1915), as the court described it (at 939)

> In Belier, we held that taxes raised in one school district could not be used to fund a public high school in another district.

**Fact:** Hotchkiss (1928) and Craig (1931), as the court described them (at 940)

> Finally, in Craig v. People ex rel. Hazzard, we held that the General Assembly may accomplish inter-district funding without running afoul of article IX, section 15 only by drawing funds exclusively from the state-controlled public school income fund.

**Fact:** State money and local money (majority) (at 943)

> This Court has long recognized, however, that the constitutional division of power between the state and local boards is not measured by funding.

**Fact:** Vote (at 951)

> I am authorized to state that Justice RICE and Justice COATS join in this dissent.

## Charter schools

### C14. Board of Education of School District No. 1 v. Booth, 984 P.2d 639 (Colo. 1999), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Colorado Supreme Court, No. 97SC609
- Date: September 13, 1999
- URL: https://static.case.law/p2d/984/cases/0639-01.json
- Accessed: 2026-12-27
- Pinpoint: 984 P.2d at the page given. Mullarkey, C.J., for the court. Article IX, sections 1 and 15
- File: c-booth.txt

**Fact:** Question and holding (at 642)

> This ease involves a challenge to the constitutionality of the second-appeal provision of the Charter Schools Act. See § 22-30.5-108(3), 7 C.R.S. (1998). The question is whether the General Assembly constitutionally may authorize the State Board of Education to order a local school board to ap--prove a charter school application that the local board has rejected when the State Board finds approval to be in the best interests of the pupils, school district, or community. We hold that the second-appeal provision is constitutional.

### C15. Boulder Valley School District RE-2 v. Colorado State Board of Education, 217 P.3d 918 (Colo. App. 2009), via Harvard Caselaw Access Project

- Type: court opinion
- Issuing body: Colorado Court of Appeals, No. 07CA1599
- Date: February 19, 2009
- URL: https://static.case.law/p3d/217/cases/0918-01.json
- Accessed: 2026-12-27
- Pinpoint: 217 P.3d at the page given. Richman, J., for the court; Dailey, J., concurred; Criswell, J., concurred in part and dissented in part. Article IX, sections 1, 2 and 15; article V, section 35
- File: c-bouldervalley.txt

**Fact:** Who sued, claim, holding and disposition (majority) (at 921)

> Boulder Valley School District RE-2 (the school district), the Board of Education of the Boulder Valley School District RE-2, Julie Phillips, and Judy Lawson (collectively, Boulder Valley) appeal the district court's entry of summary judgment against them on their claims against the Colorado State Board of Education (the State Board), the State Charter School Institute Board (the Institute), and the State of Colorado (collectively, the State), challenging the constitutionality of Part 5 of the Charter Schools Act, §§ 22-80.5-501 to -516, C.R.98.2008 (Part 5). Boulder Valley contends that the district court erred in not finding Part 5 unconstitutional under article IX, sections 1, 2, or 15, or article V, section 35 of the Colorado Constitution. The State counters that the school district and the individual plaintiffs lack standing to bring these claims. We conclude that at least some of the plaintiffs have standing to raise the constitutional challenges and that Part 5 is constitutional. We affirm the judgment of the district court.

**Fact:** Institute charter schools used no local district money (majority) (at 922)

> However, school districts are not required to use locally-raised funds to support institute charter schools.

**Fact:** Holding (majority) (at 931)

> We conclude that Boulder Valley has failed to show beyond a reasonable doubt that the creation of institute charter schools exceeds the State Board's general supervisory powers under article IX, sections 1 and 2 or infringes on its right of local control under article IX, section 15.

**Fact:** Vote

> Judge CRISWELL concurs in part and dissents in part.

## Vouchers: Taxpayers for Public Education (2015, 2017, 2018)

### C16. Taxpayers for Public Education v. Douglas County School District, 2015 CO 50, 351 P.3d 461, via Harvard Caselaw Access Project (vacated)

- Type: court opinion
- Issuing body: Colorado Supreme Court, No. 13SC233
- Date: June 29, 2015
- URL: https://static.case.law/p3d/351/cases/0461-01.json
- Accessed: 2026-12-27
- Pinpoint: Paragraph (¶) numbers. Rice, C.J., announced the judgment (plurality on article IX, section 7, per Eid, J.); Márquez, J., concurred in the judgment on a statutory ground; Eid, J., concurred in part and dissented in part, joined by Coats and Boatright, JJ.
- File: c-tpe2015.txt

**Fact:** The case (¶ 1)

> Following a lawsuit from Douglas County taxpayers, the trial court found that the CSP violated the Public School Finance Act of 1994, §§ 22-54-101 to -185, C.R.S. (2014) ("the Act"), as well as various provisions of the Colorado Constitution. The trial court thus permanently enjoined implementation of the CSP.

**Fact:** Who sued (¶ 8)

> In June of 2011, three months after the Douglas County School Board approved the CSP, Petitioners filed suit against the Colorado Board of Education ("the State Board"), the Colorado Department of Education, the Douglas County Board of Education, and the District (collectively, "Respondents").

**Fact:** Holding and disposition (plurality on the constitutional ground) (¶ 2)

> We first hold that Petitioners lack standing to challenge the CSP under the Act. We further hold, however, that the CSP violates article IX, section 7 of the Colorado Constitution. Accordingly, we reverse the judgment of the court of appeals and remand the case to that court with instructions to return the case to the trial court so that the trial court may reinstate its order permanently enjoining the CSP.

**Fact:** Only a judgment was announced

> announced the judgment of the Court.

**Fact:** Concurrence in the judgment rested on the school finance act (Márquez, J.) (¶ 54)

> I would hold that Petitioners have alleged sufficient injury in fact to «establish taxpayer standing to challenge the alleged unlawful expenditure of funds under the Act. On the merits, I conclude that the CSP violates the Act by funneling public funds through a nonexistent charter school to finance private education. Because I would resolve this case in favor of Petitioners on statutory grounds, I respectfully concur in the judgment only.

**Fact:** The partial dissent calls it a plurality (Eid, J.) (¶ 77)

> Today, the plurality interprets article IX, section 7 as prohibiting the expenditure of any state funds that might incidentally or indirectly benefit a religious school.

### C17. Supreme Court of the United States, docket No. 15-557, Douglas County School District v. Taxpayers for Public Education

- Type: court opinion (docket entry of the order)
- Issuing body: Supreme Court of the United States
- Date: June 27, 2017
- URL: https://www.supremecourt.gov/docket/docketfiles/html/public/15-557.html
- Accessed: 2026-12-27
- Pinpoint: Proceedings entry of June 27, 2017; linked with Nos. 15-556 and 15-558
- File: c-scotus-15-557.txt

**Fact:** Order

> Petition GRANTED. Judgment VACATED and case REMANDED for further consideration in light of Trinity Lutheran Church of Columbia, Inc. v. Comer, 582 U. S. ___ (2017).

### C18. Chalkbeat Colorado, "The Douglas County voucher case is finally over" (secondary)

- Type: secondary (news)
- Issuing body: Chalkbeat
- Date: January 26, 2018
- URL: https://www.chalkbeat.org/colorado/2018/1/26/21107357/the-douglas-county-voucher-case-is-finally-over/
- Accessed: 2026-12-27
- Pinpoint: Article text
- File: c-chalkbeat-2018.txt

**Fact:** Dismissed as moot

> In practical terms, the Douglas County School Board already made this decision in December, when new members elected on an anti-voucher platform voted unanimously to end the controversial program. On Thursday, the Colorado Supreme Court dismissed Taxpayers for Public Education vs. Douglas County School District as moot at the request of both parties.

**Fact:** Earlier rulings vacated

> The ruling also vacates all previous rulings in the case by the state Supreme Court and lower courts.

## TABOR challenge with school boards among the plaintiffs (federal)

### C19. Kerr v. Polis, No. 17-1192 (10th Cir. Dec. 13, 2021) (en banc)

- Type: court opinion
- Issuing body: U.S. Court of Appeals for the Tenth Circuit
- Date: December 13, 2021
- URL: https://www.ca10.uscourts.gov/sites/ca10/files/opinions/010110617974.pdf
- Accessed: 2026-12-27
- Pinpoint: Slip opinion pages 4-5. Tymkovich, C.J., for the court; Briscoe, J., joined by Phillips, J., dissented; separate concurrences
- File: c-kerr2021.txt

**Fact:** Claim (page 4)

> In their complaint, first filed in 2011 and most recently amended in 2016, the Plaintiffs—who include school districts and other political subdivisions—allege that TABOR’s requirement of voter approval for tax increases deprives them of a Republican Form of Government protected by the United States Constitution and Colorado’s statehood Enabling Act. According to the Plaintiffs, TABOR’s constraints and voter-involvement in tax and spending policy effectively deprive them and the people of the State of Colorado of a truly representative government.

**Fact:** Holding and disposition (page 5)

> Thus, the Plaintiffs have failed to state a claim on which relief can be granted. A majority of this en banc panel agrees that we should affirm the disposition based on Plaintiff’s failure to state a claim. Thus, the dismissal below is affirmed.

## Pending or recent (2024 to December 2026)

### C20. Chalkbeat Colorado, "Conservative group files lawsuit to stop Amendment 87 alleging it won’t benefit Colorado education" (secondary)

- Type: secondary (news)
- Issuing body: Chalkbeat
- Date: November 20, 2026
- URL: https://www.chalkbeat.org/colorado/2026/11/20/advance-colorado-files-lawsuit-to-overturn-amendment-87-education-ballot-measure/
- Accessed: 2026-12-27
- Pinpoint: Article text. No court case number given
- File: c-chalkbeat-a87.txt

**Fact:** Pending suit, court and parties

> The lawsuit, filed in Denver District Court by Advance Colorado on behalf of state Republican Sens. Barbara Kirkmeyer and Byron Pelton alleges new revenue raised by the measure won’t go toward education and that the state gave voters incorrect information about how much money some taxpayers would save.

**Fact:** What the measure raises and for what

> Voters approved Amendment 87 with 51.72% of the vote. State estimates show the measure could raise up to $2 billion in 2028 through a new six-tier graduated income tax code, replacing the state’s flat income tax. The new tax code raises taxes on those with a taxable income over $500,000, but lowers tax obligations for most Coloradans. The additional state revenue collected by Amendment 87 must be spent on education, healthcare, and early childhood programs.

**Fact:** Companion measure on school money

> A separate measure, Proposition NN lifts the state’s TABOR revenue cap that triggers refunds to taxpayers and is projected to raise billions specifically for education.

## What changed in funding afterwards

| Case | Change | Source |
|---|---|---|
| Lujan (1982) | Court ordered none. No opened source attributes a change to the case. Lobato I footnote records later changes in the finance act and in shares | C1, C4 |
| Lobato (2009) | Sent the case to trial; no funding change | C4 |
| Lobato (2011 order, 2013) | Injunction stayed, then reversed; no source shows a change | C5 |
| Mesa County (2009) | S.B. 07-199 stood (its mill levy changes stayed in effect). Later, H.B. 20-1418 and H.B. 21-1164 corrected levies | C6, C10 |
| H.B. 21-1164 interrogatory (2021) | Phase-out of the temporary tax credits could proceed without new elections; now section 22-54-106(2.1) | C7, C8, C10 |
| Dwyer (2015) | Complaint dismissed; factor stayed in place through FY 2023-24 and was eliminated beginning FY 2024-25 (by the legislature, not by order) | C9, C10 |
| Giardino (settled 2000) | S.B. 00-181: $190 million over 11 years; replaced in 2008 by BEST | C11, C12 |
| Owens (2004) | Voucher pilot program held unconstitutional. No opened source shows a funding change beyond that | C13 |
| Booth (1999), Boulder Valley (2009) | Statutes upheld; no change | C14, C15 |
| Taxpayers for Public Education (2015-2018) | District ended the program; case dismissed as moot; earlier rulings vacated | C16-C18 |
| Kerr (2021) | Dismissal affirmed; no change to TABOR | C19 |

## Table of cases

| Id | Case | Year | Court | Outcome |
|---|---|---|---|---|
| C1 | Lujan v. State Board of Education | 1982 | Colo. | Finance system and capital financing upheld; trial court reversed |
| C2 | Lobato v. State, dismissal | 2006 | Denver Dist. Ct. | Dismissed |
| C3 | Lobato v. State | 2008 | Colo. App. | Affirmed |
| C4 | Lobato v. State | 2009 | Colo. | Reversed and remanded; justiciable |
| C5 | Lobato v. State | 2013 | Colo. | 2011 judgment reversed; system upheld |
| C6 | Mesa County Bd. of County Comm'rs v. State | 2009 | Colo. | S.B. 07-199 upheld |
| C7 | In re Interrogatory on H.B. 21-1164 | 2021 | Colo. | Answered yes: no new vote required |
| C21 | Lobato v. State, trial judgment | 2011 | Denver Dist. Ct. | System unconstitutional, injunction stayed; reversed 2013 |
| C9 | Dwyer v. State | 2015 | Colo. | Negative factor did not violate Amendment 23 |
| C11 | Giardino v. State Board of Education | 1998-2000 | Denver Dist. Ct. | Settled; no ruling found |
| C13 | Owens v. Colorado Congress | 2004 | Colo. | Voucher pilot unconstitutional |
| C14 | Board of Education v. Booth | 1999 | Colo. | Charter second-appeal provision upheld |
| C15 | Boulder Valley v. State Board | 2009 | Colo. App. | Institute charter schools law upheld |
| C16-C18 | Taxpayers for Public Education v. Douglas County | 2015, 2017, 2018 | Colo.; U.S. | Struck (plurality); vacated; dismissed as moot |
| C19 | Kerr v. Polis | 2021 | 10th Cir. en banc | Dismissal affirmed |
| C20 | Advance Colorado suit on Amendment 87 | filed Nov. 19, 2026 | Denver Dist. Ct. | Pending as of November 20, 2026 report |

## Cautions

1. **Lujan is a split decision.** Lobato I calls it a plurality. Erickson's special concurrence was needed for the result. It was an equality (equal protection) case, not an adequacy case, and it did not say the system was sound.
2. **Lujan did not decide justiciability expressly.** Lobato I says so (C4) and then reads Lujan to support review.
3. **Lobato 2009 found nothing unconstitutional.** It allowed a trial.
4. **The 2011 ruling is not law.** It was reversed. Its findings about underfunding should not be presented as the Supreme Court's.
5. **Lobato 2013 did not say funding is adequate.** It said the statutory system is rationally related to the clause, and that it "might not provide an optimal amount of money".
6. **Dwyer is 2015 CO 58, not 2015 CO 74** as the lead had it (HCAP citation line). It decided only the meaning of "base" under Amendment 23; it did not say the factor was good policy or lawful under any other clause. It came on a motion to dismiss, so there was no trial.
7. **Mesa County and the 2021 interrogatory are tax rulings (TABOR), not adequacy rulings.** The 2021 answer is limited to "the unique circumstances" and was given by interrogatory, not in a lawsuit between parties.
8. **Owens rests on local control (article IX, section 15), not religion.** The religion claims were not decided there.
9. **Douglas County: the 2015 ruling on article IX, section 7 is a plurality and was vacated.** Do not cite it as current law. The U.S. Supreme Court did not itself decide the Colorado clause; it vacated and remanded in light of Trinity Lutheran.
10. **Giardino ended in a settlement**, so there is no holding.
11. **Boulder Valley is a Court of Appeals decision** with a partial dissent. Whether the Supreme Court was asked to review it was not checked.
12. **C2 copy is unsigned and undated** (blank date line). Treat its exact date as unverified.
13. Lobato 2013 (HCAP copy) prints Lobato I as "(Colo.2008)"; the 2009 opinion's own date is October 19, 2009.

## Suggested key cases

- **Lujan (1982):** the first challenge to the finance system; rejected equality claim; ties local control to local taxes.
- **Lobato (2009, 2011, 2013), one entry:** the adequacy case; courts may review, and the system was upheld.
- **Mesa County (2009), with the 2021 interrogatory:** explains why many districts' mill levies changed without new votes (property tax section, per the owner's scope).
- **Dwyer (2015):** why the budget stabilization factor was lawful under Amendment 23.
- **Giardino (2000 settlement):** origin of state capital construction money (timeline; no holding).
- **Owens (2004):** local control of locally raised money; limits how state law may direct it.

## Not found

- **Any pending adequacy or equity suit (2024 to December 2026).** Four or more web searches with different wording (adequacy lawsuit, funding formula suit, district lawsuit 2025-2026, special education and budget stabilization suit) surfaced none. This is not proof that none exists; no court docket was searched (coloradojudicial.gov bars /dockets).
- **Any court ruling on mill levy override sharing with charter schools.** A search result reported a State Board of Education decision of November 2026 (Weld RE-4 and American Legacy Academy) on a secondary site; not opened, not verified.
- **Any court case on H.B. 24-1448, on state special education funding, on the Gallagher Amendment as applied to schools, or on the mill levy correction after the 2021 interrogatory.** Searched; none found.
- **A Giardino opinion, complaint or settlement agreement.** Only legislative staff descriptions (C11, C12). The audit memo tried (1925s_school_capital_construction.pdf) did not mention the case.
- **The Colorado Supreme Court's January 2018 dismissal order** in Taxpayers for Public Education. Only press (C18). ij.org refused the request (403 at robots.txt), so it was not used.
- **Official disposition of the Amendment 87 suit and its case number** (C20).
- **Early cases read directly** (Belier, Hotchkiss, Craig, Wilmore): not fetched; C13 quotes the later opinion's account. Neither "Hainlen" nor "Marrs" appears in any opinion saved for this part.
- **Page pin** for the C15 vote line.

## Needed from the owner

- Colorado Supreme Court order of January 25, 2018 (or about that date) in Taxpayers for Public Education v. Douglas County School District, No. 13SC233.
- Denver District Court docket entry and number for Advance Colorado's suit on Amendment 87, filed November 19, 2026.
- An official-host copy of the December 9, 2011 Lobato order, only if the university copy (C21) is not acceptable.

## Conflicts

- **Dwyer citation:** HCAP gives 2015 CO 58; the lead gave 2015 CO 74.
- **Lobato I year:** decided October 19, 2009 (C4); the 2013 opinion's text prints 2008 (C5).
- **Lujan's state and local shares:** Lujan gives 1977 figures of 47 percent local and 43 percent state; Lobato I's footnote gives 43 percent state in 1982 and 47 percent local. Same numbers, different year.
- **Giardino:** C11 and C12 agree on $190 million over 11 years.
- **Amendment 87 (outside this part):** C20 reports it passed and that Proposition NN also passed; claims.md says Proposition NN's result was not yet checked. Confirm from an official canvass.

# Part D: gaps filled by the main session


Built 2026-12-27 from texts already saved.

### D1. C.R.S. 22-54-103.7, positive factor (Proposition NN), full rule

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- File: crs2026-title-22.txt

**Fact:** Meaning of new formula totals

> (a) "New formula district total program calculation" means a district's total program for the applicable budget year as calculated pursuant to the district total program formula in section 22-54-103.5. The term does not include any adjustments required pursuant to section 22-54-103.3 when determining a district's total program for the 2027-28 budget year through the 2030-31 budget year.

**Fact:** Program foundation: the state share until the 2024 formula is fully in effect

> (d) "Program foundation" means:
> (I) For budget years before total program is determined pursuant to section 22-54-103.5, an amount equal to state share of total program; and
> (II) For budget years when total program is determined pursuant to section 22-54-103.5, an amount equal to new formula statewide total program calculation.

**Fact:** Two percent increase: the lesser of the factor or the money retained

> (f) "Two percent K-12 public education increase" means an amount equal to the lesser of:
> (I) The positive factor for the current budget year; or
> (II) The amount that the state is authorized to retain and spend pursuant to section 24-77-302 (1) for the budget year minus, for the 2027-28 budget year and each budget year thereafter, an amount equal to the total dollar amounts of warrants issued by the state treasurer pursuant to section 39-3-207 (4) in the current budget year.

**Fact:** District share is set by the 2024 formula amounts

> (2) For the 2026-27 budget year and each budget year thereafter, a district's share of positive factor is equal to:
> (New formula district total program calculation / New formula statewide total program calculation) x (Two percent K-12 public education increase).

### D2. December 2026 Economic and Revenue Forecast: Proposition NN and Amendment 87

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-12-18
- URL: https://content.leg.colorado.gov/sites/default/files/2026-12/dec2026-forecast-for-web-accessible.pdf
- Accessed: 2026-12-27
- File: a-dec2026-forecast-for-web-accessible.txt

**Fact:** Both measures were approved in November 2026

> fiscal policy changes approved by voters at the November 2026 election: Amendment 87, which
> creates a graduated state income tax, and Proposition NN

**Fact:** Amendment 87 money goes to a separate account

> ● Amendment 87. The amendment establishes a graduated state income tax beginning for
> tax year 2027. It requires that the amount of the net revenue increase be credited to the
> Colorado’s Future Account, a new account in the General Fund, and exempts the new
> revenue from TABOR. This forecast projects that Amendment 87 will increase state revenue
> by $1.26 billion in FY 2026-27, $2.76 billion in FY 2027-28, and $2.89 billion in FY 2028-29
> (Table 1, Line 5).

**Fact:** Proposition NN retained revenue

> ● Proposition NN. The proposition establishes a new limit (“Proposition NN limit”) above the
> Referendum C cap, and permits the state to retain and spend revenue up to the new limit. In
> most years, the retained revenue will be credited to a new Children’s Account in the General
> Fund after paying for property tax exemptions (Table 1, line 6). Revenue in the Children’s
> Account has specific defined uses (see Figure 2). This forecast projects that Proposition NN
> will allow the state to retain and spend $627.5 million in FY 2026-27, $559.5 million in
> FY 2027-28, and $1.10 billion in FY 2028-29, most of which would otherwise have been
> required to be refunded to taxpayers under TABOR.

**Fact:** How the Proposition NN limit is set

> retain and spend additional revenue above the Referendum C cap up to a newly established
> limit beginning in FY 2026-27. The Proposition NN limit is higher than the Referendum C cap by
> the highest amount spent on the state share of school finance and categorical programs from
> nonexempt sources plus the positive factor from any previous year.

**Fact:** Positive factor: uses, growth and amounts for three years

> The positive factor must be used to fund increased teacher pay, teacher retention, smaller class
> sizes, and access to career and technical courses. Until the new school finance formula is fully
> phased in, the positive factor equals 2 percent of the state share of school finance plus the prior
> year positive factor. After the new school finance formula is phased in, the positive factor will
> equal 2 percent of statewide total program plus the prior year’s positive factor. The positive
> factor payment is expected to equal $107.4 million in FY 2026-27, $218.5 million in FY 2027-28,
> and $336.8 million in FY 2028-29.

**Fact:** Other school money required from the account

> If the positive factor is less than half of the amount credited to the Children’s Account, the
> difference between the amount of the positive factor and half of the amount credited to the
> account must be spent on public K-12 education, in addition to the positive factor. This
> amount must be used for school services, disability services for students with disabilities, and
> increasing annual contact hours.

**Fact:** Not yet appropriated

> payment is required to begin in FY 2026-27, but funding for children’s programs and other
> public K-12 funding has not yet been appropriated and it is unknown when it will be distributed.

**Fact:** Amendment 87 and the rest of NN revenue not appropriated

> remaining revenue from both Amendment 87 and Proposition NN has not been appropriated,
> the forecast shows those amounts remaining, respectively, in the Colorado’s Future Account
> (Table 1, line 23) and the Children’s Account (Table 1, line 24).

### D3. December 2026 forecast: this year and next

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026-12-18
- URL: https://content.leg.colorado.gov/sites/default/files/2026-12/dec2026-forecast-for-web-accessible.pdf
- Accessed: 2026-12-27
- File: a-dec2026-forecast-for-web-accessible.txt

**Fact:** Fewer funded pupils, at-risk pupils and English learners than estimated

> Enrollment counts. Preliminary funded pupil counts are lower than estimates made last year,
> and at-risk pupil and ELL pupil counts have also declined. Specifically, the funded pupil count
> decreased by about 4,000 students, while funded at-risk and ELL enrollment decreased by about
> 3,700 and 6,000 students, respectively, from preliminary estimates. Combined, these changes
> decrease the overall total program cost by nearly $53 million relative to the initial appropriation.

**Fact:** Current year amounts

> Relative to the FY 2026-27 appropriation made during the 2026 session, the state aid
> requirement for total program funding is expected to be $14 million lower than previously
> budgeted. This reflects lower-than-expected enrollment, at-risk, and ELL populations in the
> 2026-27 school year, which combine to decrease the overall total program cost by $53 million.
> In addition, the local share is expected to be $39 million lower than previously forecast.

**Fact:** FY 2027-28 amounts by share

> Total Program: $10.251 billion
> State Aid
> $196 million
> State Aid
> $5,557 $5,753
> Local Share
> Local Share
> $ 71 million
> $4,569 $4,497

**Fact:** Assessed value outlook

> Assessed value in the state contracted in 2026 with the nonresidential assessment rate
> adjustments, and is projected to contract again in 2027 as value for property classes on a 2-year
> reassessment cycle are redetermined, including residential and commercial property. Property
> tax year 2027 is expected to be the first reassessment year where values have contracted since

> 2013. Assessed value is expected to have peaked in 2025, and is forecast to remain below peak
> levels through 2029.

### D4. Staff Budget Briefing FY 2027-28: how the two formulas differ

- Type: agency document
- Issuing body: Joint Budget Committee Staff
- Date: 2026-12-03
- URL: https://content.leg.colorado.gov/sites/default/files/fy2027-28_edubrf2.pdf
- Accessed: 2026-12-27
- File: b-edubrf27.txt

**Fact:** New factors and removed factor

> The new formula changes the way the existing factors are calculated, creates two new factors (special education
> funding and locale), and removes the rural funding factor that existed in FY 2024-25.

**Fact:** Student factors

> • At-risk: Increases from 0.12 to 0.25 for most districts.
> • ELL: Increases the ELL factor from 0.08 to 0.25.
> • Special education: New factor added at 0.25. This factor does not impact categorical funding for special
> education.

**Fact:** Cost of living under each formula

> • Cost of living: Under the old formula, district cost of living factors were applied only to the portion of the
> base associated with personnel costs, and because of the way they were calculated, could never decrease.
> Under the new formula, a district’s cost of living factor is applied to the full base. In addition, factors are
> recalculated every two years by comparing district cost of living to the cost in the lowest cost of living
> district. Cost of living factors can thus increase or decrease every two years when recalculated, but cannot
> exceed 0.23. SB 26-023 (School Finance Act) added a provision requiring total program for FY 2026-27 to be
> calculated using the same school district cost of living factors as were used in FY 2025-26 (despite the
> biennial cost of living study being prepared for FY 2026-27).

**Fact:** Size factor under each formula

> • Size: The new formula utilizes the same size factor calculation structure as the old formula, except that only
> districts with a funded pupil count of 6,500 or less receive size factor funding. The new formula does not
> include size factor smoothing or charter school subtraction provisions.

**Fact:** Phase-in slowed by H.B. 25-1320

> Due to budget constraints, certain components of HB 24-1448 were subsequently amended by HB 25-1320
> (School Finance Act). The structure of the new formula was left unchanged, but the phase-in, student averaging,
> and hold harmless provisions were amended as shown below.
> New Formula Phase-In
> Year HB 24-1448 HB 25-1320
> FY 2025-26 18% 15%
> FY 2026-27 34% 30%

> Year HB 24-1448 HB 25-1320
> FY 2027-28 50% 45%
> FY 2028-29 66% 60%
> FY 2029-30 82% 75%
> FY 2030-31 100% 90%
> FY 2031-32 100% 100%

**Fact:** Smoothing from FY 2027-28

> SB 26-023 replaced student count averaging with smoothing for the purposes of calculating a district’s funded
> pupil count. Smoothing begins in the year in which the new school finance formula is implemented at least 45
> percent. Under this new provision, district enrollment is the greater of:
> • Current year enrollment;
> • 97 percent of the prior year enrollment; or
> • a weighted average in which current year enrollment is weighted at 50 percent, prior year enrollment at 30
> percent, and enrollment from two years prior at 20 percent.

**Fact:** TABOR and school levies

> • In 1992, voters approved the Taxpayer's Bill of Rights (TABOR). Prior to TABOR, local governments could
> generally collect and spend the same amount of property tax revenue each year by periodically increasing or
> decreasing mill levies. With respect to school district property taxes, TABOR: (1) imposes a property tax
> revenue limit based on inflation and changes in student enrollment; (2) prohibits districts from increasing a
> mill levy without voter approval; and (3) requires voter approval for any increase in assessment rates (which
> are set statewide). TABOR reduced local revenues as a share of total program funding by reducing school
> district mill levies from the uniform mill of 40.080 (established by the General Assembly in 1988) to
> disparate mill levies ranging from 1.680 to 27.000.

**Fact:** State share over time

> As a result of the aforementioned circumstances, the State’s share of total program funding increased from 43.2
> percent in CY 1988 to a high of 66.6 percent in FY 2014-15, while the local share fell from 56.8 percent to 33.4

> percent. The mill levy changes instituted by H.B. 20-1418 and HB 21-1164 are increasing local revenues
> compared to what they would have been absent those statutory changes.

**Fact:** Budget stabilization factor high point

> following graphic illustrates school districts’ total program funding by fund source from FY 2008-09 through FY
> 2026-27. The segments at the top of each bar illustrate the impact of the budget stabilization factor (BSF), which
> reached a high of $1.05 billion in FY 2020-21 and was discontinued in FY 2024-25.

### D5. School Finance in Colorado 2026: ranges and small-district facts

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026 (describes FY 2025-26)
- URL: https://content.leg.colorado.gov/publications/2026-school-finance-handbook
- Accessed: 2026-12-27
- File: lcs-handbook-2026.txt

**Fact:** 1994 formula cost of living factors, range FY 2025-26

> Because of different statutory calculation
> methodologies, district cost of living factors are different under the new and old formulas, For
> FY 2025-26, the district cost of living factors under the 1994 Act range from about 1.015 to
> 1.652.

**Fact:** Levies range from 2.119 to 27 mills, FY 2025-26

> For FY 2025-26, Figure 9 shows total program mill levies for the local share of school finance
> across districts, after any tax credits, which range from a low of 2.119 mills to the cap of 27 mills.
> The districts at or near the cap include most districts in the Denver and Pueblo metro areas, and
> clusters of rural districts in the Eastern Plains, San Luis Valley, and Western Slope. The districts
> with lower total program mill levies include high property wealth districts either in the resort
> communities such as Aspen and Telluride or districts in the oil and gas producing areas of Weld
> County, the Piceance Basin in northwest Colorado, and the San Juan Basin in southwest
> Colorado.

**Fact:** State share runs from 0 to 97 percent, FY 2025-26

> Figure 10 shows the state share of total funding across school districts for FY 2025-26, ranging
> from a low of 0 percent to a high of 97 percent. Five districts are fully locally funded in
> FY 2025-26, and 13 districts receive less than $1,000 in state aid. Districts receiving a relatively
> low state share include districts in Weld County where oil production drives a large local share
> and districts containing mountain resort communities.

**Fact:** At-risk money: 75 percent for at-risk pupils

> portion of the at-risk moneys they receive for specific purposes. Seventy-five percent of at-risk
> moneys must be allocated for instructional programs or staff development efforts that relate
> directly to at-risk pupils.

**Fact:** Locale-eligible districts and concentration factor, FY 2025-26

> There are currently 148
> districts eligible for locale factor funding, with 105 classified as rural remote or town remote.

**Fact:** At-risk concentration districts

> In FY 2025-26, 23 districts received the additional at-
> risk concentration factor.

### D6. S.B. 26-023 bill summary, as enacted (pasted by the owner)

- Type: bill
- Issuing body: Colorado General Assembly
- Date: 2026 (effective May 28, 2026)
- URL: https://leg.colorado.gov/bills/SB26-023
- Accessed: 2026-12-27
- File: owner-sb26-023-summary.txt

**Fact:** Base and total program, FY 2026-27

> Increases the statewide base per pupil funding for the 2026-27 budget year by $208.60 to account for inflation;
> Sets a new statewide base per pupil funding amount for the 2026-27 budget year at $8,900.40; and
> Sets the total program funding for the 2026-27 budget year at $10,178,856,871.

**Fact:** Cost of living factors: FY 2025-26 factors used again under both formulas

> A school district's cost of living factor is a figure that is used as a part of determining a school district's total program. Under the old formula and the new formula, the act requires the cost of living factor that was used for the 2025-26 budget year to apply in the 2026-27 budget year.

**Fact:** Rule where the 2024 formula amount is lower (the summary prints 2025-26 once in error for 2026-27; the statute controls)

> The act clarifies that for the 2026-27 budget year, if the calculation under the new formula is less than the calculation under the old formula, then that district's total program for the 2025-26 budget year is the greater of:
> The district's total program amount for the 2024-25 budget year under the old formula; or
> The amount calculated for the 2026-27 budget year under the old formula.

**Fact:** Charter hold harmless appropriation

> $3,385,203 to the department of education from the state education fund for school district operations for costs associated with holding charter schools harmless for changes in the distribution of total program funding.

### D7. C.R.S. 22-54-101 and 22-54-102, short title and legislative declaration

- Type: statute
- Issuing body: Office of Legislative Legal Services
- Date: C.R.S. 2026
- URL: https://olls.info/crs/crs2026-title-22.htm
- Accessed: 2026-12-27
- File: crs2026-title-22.txt

**Fact:** Short title

> The short title of this article 54 is the "Public School Finance Act of 2025".

**Fact:** Lujan concerned the 1973 act (annotation)

> The school finance system provided in the "Public School Finance Act of 1973" did not violate § 2 of art. IX, Colo. Const., nor did it deny equal protection of the law, as it was rationally related to a legitimate state purpose. Lujan v. Colo. State Bd. of Educ., 649 P.2d 1005 (Colo. 1982).

**Fact:** One formula for all districts

> (1) The general assembly finds and declares that this article 54 is enacted in furtherance of the general assembly's duty under section 2 of article IX of the state constitution to provide for a thorough and uniform system of public schools throughout the state; that a thorough and uniform system requires that all school districts and institute charter schools operate under the same finance formula; and that equity considerations dictate that all districts and institute charter schools be subject to the expenditure and maximum levy provisions of this article 54. Accordingly, the provisions of this article 54 concerning the financing of public schools apply to all school districts and institute charter schools organized under the laws of this state.

**Fact:** Why a new formula

> (V) Colorado's total program formula, pursuant to section 22-54-104, drastically underfunds Colorado's most historically underserved students, including at-risk students, English language learners, and students with special needs. Since the COVID-19 pandemic, the achievement gap between these students and their peers has grown exponentially. Research shows that directing additional funding to these students bolsters their academic outcomes.

### D8. School Finance in Colorado 2026: local taxes, overrides and pupil counts

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2026 (describes FY 2025-26)
- URL: https://content.leg.colorado.gov/publications/2026-school-finance-handbook
- Accessed: 2026-12-27
- File: lcs-handbook-2026.txt

**Fact:** Two local sources

> A district's local share comes from two sources — property taxes and specific ownership taxes.
> Property taxes are paid on real estate, business equipment and production in the case of oil and
> gas and minerals; specific ownership taxes are paid on motor vehicles.

**Fact:** Vehicle tax, statewide

> Specific ownership taxes are expected to provide about $272.6 million for school

**Fact:** What a mill is

> Mill Levy: A property tax rate based on dollars per thousand of assessed valuation. One mill is
> the same as one tenth of 1 percent (.001). Thus, 1 mill will generate $1 when levied on $1,000 of
> a property's assessed value.

**Fact:** Smallest and largest districts

> Figure 3 shows the funded pupil count for FY 2025-26, ranging from the smallest districts
> funded at the minimum level of 60 FTE to Denver, funded at 84,508 FTE.

**Fact:** Where overrides are

> 113 school districts generated nearly $1.7 billion in override property taxes. Since
> some districts are phasing in overrides, the amount of taxes collected may be somewhat less
> than the amount authorized by voters.
> For FY 2024-25, Figure 11 shows per pupil mill levy override funding across districts, as 113
> districts received mill levy override revenue, and 65 districts did not. Districts without overrides
> are concentrated on the Eastern Plains and the southern end of the San Luis Valley. The two
> Pueblo school districts are the only Front Range districts located in metropolitan areas that do
> not have an override. Most of the other districts in metropolitan areas have overrides. The
> highest override per pupil funding levels occur in resort communities and a handful of districts
> on the Eastern Plains with low enrollment.

**Fact:** Charter School Institute students

> Online, extended high school, a portion of half-day kindergarten, and Charter School Institute
> students are not included in the district averaging formula; however, Charter School Institute
> student enrollment is averaged, using the same method as district students, at the school level.

### D9. New School Finance Formula in House Bill 24-1448 (memo)

- Type: agency document
- Issuing body: Legislative Council Staff
- Date: 2024-10-21
- URL: https://content.leg.colorado.gov/publications/new-school-finance-formula-house-bill-24-1448
- Accessed: 2026-12-27
- File: lcs-hb24-1448-memo.txt

**Fact:** 178 districts; how total program is paid

> The Public School Finance Act of 1994 established a school finance formula used to
> distribute state and local funding to Colorado’s 178 school districts. The formula determined an
> amount of funding for each school district, known as total program. Total program is paid for in
> part by local property taxes and specific ownership taxes, with the state covering the difference
> between local tax revenue and total program.

### D10. CO School Finance Simulator: six districts under both formulas, FY 2026-27

- Type: agency tool; read by hand
- Issuing body: Legislative Council Staff
- Date: July 2026 update; read 2026-12-28
- URL: https://co-school-finance.shiny.coleg.gov/
- Accessed: 2026-12-27
- File: sim-fy27-six-districts.txt

**Fact:** Settings and data date

> 2024 formula phase-in (current law). Student FTE averaging: Three years in the 2024 formula, Five years in the 1994 formula. Formula changes are 30% phased in. Districts are held harmless compared to 2024-25 funding.

**Fact:** Update note

> July 2026. Updated calculations to reflect all actions taken during the 2026 legislative session. Updated data to include the LCS June forecast.

**Fact:** Statewide totals under each formula

> Statewide total program: 2024 formula $10,460,898,119 ; 1994 formula $10,026,229,148 ; phase-in (current law) $10,178,856,871

**Fact:** District inputs. Column order: Pueblo City, Denver, Center, Aspen, Platte Valley (Weld), Steamboat Springs

> CDE Locale ; Urban ; Urban ; Small Rural ; Rural ; Rural ; Rural
> NCES Locale ; City: Midsize ; City: Large ; Rural: Remote ; Town: Remote ; Rural: Fringe ; Town: Remote
> Specific ownership taxes ; $3,093,465 ; $38,795,300 ; $160,703 ; $730,203 ; $709,845 ; $933,894
> Total assessed property value ; $1,463,681,126 ; $26,265,776,776 ; $47,727,851 ; $5,684,650,127 ; $2,684,847,290 ; $2,078,954,324
> Mill levy ; 27.0000 ; 27.0000 ; 27.0000 ; 4.4120 ; 5.6240 ; 5.1040
> Voter approved mill levy override revenue ; $0 ; $129,959,655 ; $0 ; $3,905,391 ; $1,974,045 ; $1,573,000
> At-risk student count ; 10,312.5 ; 53,758.9 ; 518.0 ; 95.1 ; 495.9 ; 453.0
> At-risk student percentage ; 83.6% ; 65.4% ; 93.4% ; 6.2% ; 44.2% ; 18.6%
> ELL students ; 370.2 ; 15,608.1 ; 94.3 ; 61.1 ; 56.1 ; 170.6
> Students with disabilities ; 2,031.0 ; 12,055.5 ; 77.0 ; 201.0 ; 123.0 ; 370.0

**Fact:** 2024 formula, same column order

> Funded pupil count ; 12,822.0 ; 83,699.5 ; 557.6 ; 1,533.5 ; 1,123.1 ; 2,515.9
> Funded pupils excl. online & extended high school ; 12,821.0 ; 83,117.5 ; 557.6 ; 1,533.5 ; 1,122.1 ; 2,515.9
> Size factor ; 0.0000 ; 0.0000 ; 0.2182 ; 0.0942 ; 0.1163 ; 0.0503
> Cost of living factor ; 0.1680 ; 0.2300 ; 0.0520 ; 0.2300 ; 0.1720 ; 0.2300
> Locale factor ; 0.0000 ; 0.0000 ; 0.2500 ; 0.1000 ; 0.1500 ; 0.1000
> Foundation funding ; $114,112,028 ; $739,778,997 ; $4,962,863 ; $13,648,763 ; $9,987,139 ; $22,392,516
> Size factor funding ; $0 ; $0 ; $1,082,897 ; $1,285,714 ; $1,161,504 ; $1,126,344
> Cost of living factor funding ; $19,170,821 ; $170,149,169 ; $258,069 ; $3,139,216 ; $1,717,788 ; $5,150,279
> Locale factor funding ; $0 ; $0 ; $1,340,716 ; $1,464,876 ; $1,498,071 ; $2,339,252
> At-risk funding ; $22,946,344 ; $119,618,928 ; $1,475,330 ; $211,607 ; $1,103,427 ; $1,007,970
> ELL funding ; $823,732 ; $34,729,583 ; $209,827 ; $135,954 ; $124,828 ; $379,602
> Special education (disability) funding ; $4,519,178 ; $26,824,693 ; $171,333 ; $447,245 ; $273,687 ; $863,339
> Online student funding ; $0 ; $5,961,626 ; $0 ; $0 ; $0 ; $0
> Extended high school student funding ; $10,656 ; $267,920 ; $0 ; $0 ; $10,656 ; $0
> Total program funding ; $161,582,759 ; $1,097,330,917 ; $9,501,034 ; $20,333,375 ; $15,877,100 ; $33,259,301
> Total program funding per pupil ; $12,602 ; $13,110 ; $17,039 ; $13,259 ; $14,137 ; $13,220

**Fact:** 1994 formula, same column order (Center: the parts shown add to $122,084 more than its total)

> Funded pupil count ; 13,334.2 ; 83,699.5 ; 564.5 ; 1,535.2 ; 1,123.1 ; 2,583.9
> Funded pupils excl. online & extended high school ; 13,333.2 ; 83,117.5 ; 564.5 ; 1,535.2 ; 1,122.1 ; 2,583.9
> Size factor ; 0.0297 ; 0.0297 ; 0.2168 ; 0.0941 ; 0.1163 ; 0.0493
> Cost of living factor ; 0.1584 ; 0.2226 ; 0.0762 ; 0.5597 ; 0.1497 ; 0.2351
> Foundation funding ; $141,553,522 ; $931,338,932 ; $6,579,469 ; $23,317,623 ; $12,817,471 ; $29,805,917
> At-risk funding ; $18,468,213 ; $83,811,274 ; $1,146,333 ; $173,333 ; $679,745 ; $627,056
> ELL funding ; $314,422 ; $13,991,211 ; $87,928 ; $74,242 ; $51,265 ; $157,433
> Online student funding ; $0 ; $5,961,626 ; $0 ; $0 ; $0 ; $0
> Extended high school student funding ; $10,656 ; $267,920 ; $0 ; $0 ; $10,656 ; $0
> Rural funding ; $0 ; $0 ; $278,378 ; $285,946 ; $209,189 ; $481,277
> Total program funding ; $160,346,813 ; $1,035,370,963 ; $7,970,024 ; $23,851,144 ; $13,768,326 ; $31,071,683

**Fact:** Amount paid, same column order

> Total program funding ; $163,687,034 ; $1,053,958,949 ; $8,429,327 ; $23,851,144 ; $14,400,959 ; $31,727,969
> Total local share ; $42,612,855 ; $747,971,273 ; $1,449,355 ; $23,849,675 ; $14,399,881 ; $11,544,877
> State share of total program ; $121,074,179 ; $305,987,676 ; $6,979,973 ; $1,469 ; $1,077 ; $20,183,092

## Part Z. Added 2026-12-30 (open questions)

### Z1. Secretary of State, abstract of votes cast, 2026 general election

- Type: state agency; a scan, transcribed by eye from page 46
- Date: November 2026
- URL: https://www.coloradosos.gov/pubs/elections/Results/2026/2026GeneralStateAbstractofResultsCast.pdf (accessed 2026-12-30)
- File: z-sos-abstract-2026.txt

**Fact:** Amendment 87 result.

> Amendment 87 (PASSED) Yes 1,372,882 51.72 % No 1,281,592 48.28 %

**Fact:** Proposition NN result.

> Proposition NN (PASSED) Yes 1,514,453 57.07 % No 1,139,300 42.93 %

### Z2. Kirkmeyer v. Humphreys, complaint

- Type: court filing by the plaintiffs; case number blank
- Date: November 2026
- URL: https://www.advancecolorado.org/wp-content/uploads/2026/11/complaint-11.18.2026_amended.pdf (accessed 2026-12-30)
- File: z-a87-complaint.txt

**Fact:** The first claim.

> First, Amendment 87 bundled a constitutional amendment, which struck multiple requirements in TABOR, together with sweeping statutory increases to individual and corporate income tax rates in a single ballot issue.
