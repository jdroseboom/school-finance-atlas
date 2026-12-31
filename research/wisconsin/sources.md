# Wisconsin source packet

State: Wisconsin (WI)
Packet compiled: 2026-12-28 (all sources accessed that day)
Compiled by: three source-researcher runs (Part A, formula, revenue limit and separate aids; Part B, taxes, choice, charter, history; Part C, courts) and the main session (Part D, district data). No page text is drafted here.

## How these sources were retrieved

- Plain requests only, after reading each site's robots.txt. The site table is in `claims.md`.
- **Access error.** After a first 403, one batched script in part B asked www.madison.k12.wi.us and www.waterforduhs.k12.wi.us a second time. Nothing came back and nothing was used. Do not request them again.
- **Older opinions:** Harvard Caselaw Access Project, under the owner's standing rule. Pinpoints are reporter pages or paragraphs.
- `File:` names the text in `research/wisconsin/source-text/` that each quote was checked against.

## Cautions for drafting

- **Scanning errors.** Opinion texts have misread words. Never carry one onto the page.
- **Struck language.** Extracted act texts print deleted and inserted words together. Quote current law from the statutes.
- **Fiscal Bureau papers of January 2025** describe 2024-25 and predate 2025 Act 15.
- **Part D** writes workbook rows out as sentences. The numbers are the state's; labels are shortened. Lines headed "State total" are sums by the Atlas.
- **Stages.** General aid is the October 15, 2026 certification. Revenue limits use November 2026 data, before the audit. Special education rates for 2026-27 are interim. Choice costs are unaudited estimates.
- **Beloit**, the district worked in full, is a plaintiff in the pending funding suit (C13).
- **Conflicts.** Each part ends with what was not found and where sources disagree. Settled points are in `claims.md`.

## Verification

- `node scripts/sources/check-quotes.mjs research/wisconsin/sources.md`: 566 matched, 0 missing (A 180, B 178, C 95, D 113), 2026-12-28.
- `rebuild.py` and `check_rl.py` rebuild both formulas from the statute for all 421 districts; results are in `claims.md`.

---

# Wisconsin source packet, part A: equalization aid, revenue limit, separate aids

Built December 28, 2026. Current year is 2026-27.

Note on files: `a-stat121-joined.txt` is `stat-ch121.txt` with line-end hyphens joined and running page headers removed, so quotes read as printed. The other `a-` PDF texts were cleaned the same way. Cite sections; the section page pattern is https://docs.legis.wisconsin.gov/statutes/statutes/121/ii/07.

# 1. Equalization aid

### A1. Wis. Stat. ss. 121.004, 121.05, 121.06 (definitions, membership counts, equalized value)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: ss. 121.004(2), (5), (7)(cm); 121.05(1)(a), (2); 121.06(1)
- File: a-stat121-joined.txt

**Fact:** Equalized valuation is the prior-year full value

> (2) EQUALIZED VALUATION. The “equalized valuation” of a school district is the full value of the taxable property of the territory in the school district as certified for the prior year under s. 121.06 (2), excluding value adjustments made under s. 70.57 (1) resulting from appeals made under s. 70.995.

**Fact:** Value in a tax incremental district is capped at the base

> The “equalized valuation” of any taxable property in a tax incremental district shall not exceed its equalized value determined for the purpose of obtaining the tax incremental base of that district under s. 66.1105.

**Fact:** Membership is enrolled pupils plus summer equivalent

> (5) MEMBERSHIP. “Membership” for any school district is the sum of pupils enrolled as reported under s. 121.05 (1) or (2), as appropriate, and the summer average daily membership equivalent for those academic summer classes, interim session classes, and laboratory periods approved for necessary academic purposes under s. 121.14 (1) (a) 1. and 2. and those online classes described in s. 121.14 (1) (a) 3.

**Fact:** A four-year-old kindergarten pupil counts 0.6

> (cm) A pupil enrolled in a 4-year-old kindergarten program that provides the required number of hours of direct pupil instruction under s. 121.02 (1) (f) shall be counted as 0.6 pupil.

**Fact:** General aid count is the average of the September and January counts of the prior year

> (a) The average of the number of pupils enrolled on the 3rd Friday of September and the 2nd Friday of January of the previous school year, including all of the following:

**Fact:** Milwaukee uses the highest of September, January or May

> (2) Notwithstanding sub. (1), the school district clerk of the school district operating under ch. 119 shall include, as part of the annual report under s. 119.44 (2), the number of pupils enrolled on the 3rd Friday of September, the 2nd Friday of January, or the first Friday of May, whichever is highest, including the pupils specified in sub. (1) (a)

**Fact:** The Department of Revenue certifies values by October 1

> 121.06 Determination and certification of equalized valuation. (1) Annually on or before October 1, the full value of the taxable property in each part of each city, village and town in each school district shall be determined by the department of revenue according to its best judgment from all sources of information available to it and shall be certified by the department of revenue to the state superintendent.

### A2. Wis. Stat. s. 121.07 (state aid computation)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 121.07(1), (2), (6)-(10)
- File: a-stat121-joined.txt

**Fact:** Prior-year membership and shared cost are used

> (1) BASIS FOR STATISTICS. (a) The membership of the school district in the previous school year and the shared cost for the previous school year shall be used in computing general aid.

**Fact:** Aid membership adds choice, special needs scholarship and some charter pupils who live in the district

> (2) MEMBERSHIP. For the purposes of ss. 121.08, 121.09, 121.095, 121.105, and 121.137, a school district’s membership is the sum of all of the following: (a) The school district’s membership, as defined in s. 121.004 (5), in the previous school year. (b) The number of pupils residing in the school district in the previous school year who were incoming choice pupils, as defined in s. 118.60 (4d) (a), and for whom a payment was made under s. 118.60 (4) (bg) in the previous school year. (c) The number of pupils residing in the school district in the previous school year for whom a payment was made under s. 115.7915 (4m) (a) or (e) in the previous school year. (d) The number of pupils residing in the school district in the previous school year for whom a payment was made under s. 118.40 (2r) (e) to an operator of a charter school established under contract with an entity under s. 118.40 (2r) (b) 1. e. to h. in the previous school year. (f) The number of pupils residing in the school district in the previous school year for whom a payment was made under s. 118.40 (2x) (e) in the previous school year.

**Fact:** Shared cost is net cost of the general and debt service funds

> (6) SHARED COST. (a) “Shared cost” is the sum of the net cost of the general fund and the net cost of the debt service fund

**Fact:** Primary ceiling is $1,000

> (b) The “primary ceiling cost per member” is $1,000.

**Fact:** Secondary ceiling is 90 percent of the prior-year state average

> (d) The “secondary ceiling cost per member” in the 2001-02 school year and in each school year thereafter is an amount determined by dividing the state total shared cost in the previous school year by the state total membership in the previous school year and multiplying the result by 0.90.

**Fact:** Tertiary shared cost is everything above the secondary ceiling

> (dr) The “tertiary shared cost” is that portion of a school district’s shared cost which is greater than the secondary ceiling cost per member multiplied by its membership.

**Fact:** Primary guaranteed valuation is set in statute

> (a) The “primary guaranteed valuation per member” is $1,930,000.

**Fact:** Secondary guarantee is solved to spend the appropriation

> (b) The “secondary guaranteed valuation per member” is an amount, rounded to the next lower dollar, that, after subtraction of payments under ss. 121.09 and 121.85 (6) (b) 2. and 3. and (c), fully distributes an amount equal to the amount remaining in the appropriation under s. 20.255 (2) (ac).

**Fact:** Tertiary guarantee is the state average value per member

> (bm) The “tertiary guaranteed valuation per member” is the amount rounded to the next lower dollar determined by dividing the equalized valuation of the state by the state total membership.

**Fact:** Union high school guarantees are tripled

> (c) For districts operating only high school grades, the amounts in pars. (a) to (bm) shall be multiplied by 3 and rounded to the next lower dollar.

**Fact:** K-8 guarantees are multiplied by 1.5

> (d) For districts operating only elementary grades, the amounts in pars. (a) to (bm) shall be multiplied by 1.5 and rounded to the next lower dollar.

**Fact:** Required levy rates: shared cost in each tier divided by that guarantee

> (10) REQUIRED LEVY RATE. (a) The “required levy rate” is the sum of the rates derived in pars. (b) to (d). (b) The “primary required levy rate” is the primary shared cost divided by the primary guaranteed valuation. (c) The “secondary required levy rate” is the secondary shared cost divided by the secondary guaranteed valuation. (d) The “tertiary required levy rate” is the tertiary shared cost divided by the tertiary guaranteed valuation.

### A3. Wis. Stat. s. 121.08(1)-(2) (payment formula, negative aid, primary floor)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 121.08(1), (2)
- File: a-stat121-joined.txt

**Fact:** Aid is the sum of three tiers: (guarantee minus district value) times required rate

> 121.08 Payment of state aids; reductions. (1) The state shall pay to the school district the sum of the following amounts: (a) The amount by which the primary guaranteed valuation exceeds the school district equalized valuation, multiplied by the primary required levy rate. (b) The amount by which the secondary guaranteed valuation exceeds the school district equalized valuation multiplied by the secondary required levy rate. (c) The amount by which the tertiary guaranteed valuation exceeds the school district equalized valuation multiplied by the tertiary required levy rate.

**Fact:** Negative secondary and tertiary aid reduce the total, but not below primary aid

> (2) The aid computed under sub. (1) shall be reduced by the sum of the amount by which the school district equalized valuation exceeds the secondary guaranteed valuation, multiplied by the secondary required levy rate, and the amount by which the school district equalized valuation exceeds the tertiary guaranteed valuation, multiplied by the tertiary required levy rate. In no case may the aid under this section be less than the amount under sub. (1) (a).

### A4. Wis. Stat. ss. 121.105 and 121.15 (special adjustment aid, payment dates, October 15 certification)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: ss. 121.105(2)(am)1., (b); 121.15(1)(a), (4)(b)
- File: a-stat121-joined.txt

**Fact:** Special adjustment aid guarantees 85 percent of prior-year state aid

> (am) 1. Except as provided in subd. 2., if a school district would receive less in state aid in the current school year before any adjustment is made under s. 121.15 (4) (b) than an amount equal to 85 percent of the amount of state aid that it received in the previous school year, as adjusted under s. 121.15 (4) (b) in the current school year, its state aid for the current school year shall be increased to an amount equal to 85 percent of the state aid received in the previous school year.

**Fact:** It cannot push aid above shared cost

> (b) A school district is eligible to receive additional aid under par. (am) only if additional aid does not result in a state aid payment greater than the school district’s shared cost.

**Fact:** Four payments

> (a) Each school district shall receive 15 percent of its total aid entitlement in September, 25 percent of its total aid entitlement in December, 25 percent of its total aid entitlement in March and 35 percent of its total aid entitlement in June.

**Fact:** October 15 calculation; corrections are paid the following September

> On October 15, using the most accurate data available, the state superintendent shall calculate the total amount of state aid that each school district will receive in the current school year. Any adjustments to that calculation shall be made by increasing or decreasing the payment made in September of the following school year.

### A5. Wis. Stat. s. 20.255(2)(ac) and s. 20.005(3) schedule (appropriations)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/20.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 20.255(2)(ac); s. 20.005(3) schedule; s. 20.002(1). Act: 2025 Wisconsin Act 15 (A9)
- File: a-stat20.txt

**Fact:** General equalization aids appropriation, 2025-26 and 2026-27 (general purpose revenue, sum certain)

> (ac) General equalization aids GPR A 5,581,190,000 5,581,190,000

**Fact:** What the (ac) appropriation pays

> General equalization aids. The amounts in the schedule for the payment of educational aids under ss. 121.08, 121.09, 121.095, 121.105, 121.137 and subch. VI of ch. 121.

**Fact:** Existing appropriations carry forward if no new budget is passed

> If the legislature does not amend or eliminate any existing appropriation on or before July 1 of the odd-numbered years, such existing appropriations provided for the previous fiscal year shall be in effect in the new fiscal year and all subsequent fiscal years until amended or eliminated

### A6. 2026-27 General School Aids Amounts for All School Districts

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: December 2, 2026
- URL: https://docs.legis.wisconsin.gov/misc/lfb/misc/190_2026_27_general_school_aids_amounts_for_all_school_districts_12_2_26.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 1-4; data are the October 15, 2026 DPI calculation (certified, not final)
- File: a-gsa27.txt

**Fact:** General aid = equalization, integration and special adjustment; 2026-27 amounts

> The general school aids appropriation funds equalization, integration (Chapter 220), and special adjustment aids. In 2026-27, $5,581.2 million from the general fund is provided in the general school aids appropriation. Of the total amount of funding provided, 367 of the state's 421 school districts are eligible for $5,485.5 million in equalization aid, 10 districts are eligible for $6.3 million in integration aid, and 90 districts are eligible for $89.4 million in special adjustment aid.

**Fact:** Why the formula exists

> The formula operates under the principle of equal tax rate for equal per pupil expenditures. In pure form, this means that a school district's property tax rate does not depend on the property tax base of the district, but rather on the level of expenditures. The provision of state aid through the formula allows a district to support a given level of per pupil expenditures with a similar local property tax rate as other districts with the same level of per pupil expenditures, regardless of property tax wealth.

**Fact:** Prior-year data

> The equalization aid formula is calculated using school district data (pupil membership, shared costs, and equalized valuations) from the prior school year.

**Fact:** Primary tier and primary hold harmless

> Primary Tier. The first tier is for shared costs up to the primary cost ceiling of $1,000 per member. State aid on these primary shared costs is calculated using the primary guaranteed valuation of $1,930,000 per member. Both the primary cost ceiling and the primary guarantee are set in statute. Primary aid is based on a comparison of the school district's equalized valuation per member to the $1,930,000. Primary aid equals the amount of costs that would be funded by the missing portion of the guaranteed tax base. Every district whose equalized valuation per member is below $1,930,000 receives at least the primary aid amount. Primary aid cannot be reduced by negative aid generated at the secondary or tertiary aid levels. This feature of the formula is referred to as the primary aid hold harmless.

**Fact:** 2026-27 secondary ceiling and secondary guarantee

> Secondary Tier. The second tier is for shared costs that exceed $1,000 per member but are less than the secondary cost ceiling, which is equal to $13,363 per member in 2026-27. By law, the secondary cost ceiling is set equal to 90% of the prior year statewide shared cost per member. The state's sharing of secondary costs is calculated using the secondary guaranteed valuation. By law, the secondary guarantee is set at the amount that generates equalization aid entitlements that are equal to the total amount of funding available for distribution. In 2026-27, the secondary guaranteed valuation is $2,290,124.

**Fact:** 2026-27 tertiary guarantee; negative tertiary aid

> Tertiary Tier. The third tier is for shared costs that exceed the secondary cost ceiling of $13,363 per member in 2026-27. State aid on tertiary shared costs is calculated using the tertiary guarantee, which, by law, is set at the statewide average equalized valuation per member. The tertiary guarantee is $1,157,514 in aid year 2026-27. If a school district's tertiary aid is a negative number, this amount is deducted from its secondary aid. As noted above, if the sum of a district's secondary and tertiary aid is a negative number, this amount is not deducted from its primary aid amount.

**Fact:** Special adjustment aid

> Special Adjustment Aid. Special adjustment aid is also fully funded as a first draw from the general school aids appropriation. Under the main type of special adjustment aid, the state provides additional general aid to districts as a hold harmless to limit any year-to-year decline in a district's general aid payment. An eligible district receives a payment equal to the amount needed to make the district's total general aid eligibility equal to 85% of its prior year's general aid payment.

**Fact:** Choice, scholarship and charter deductions do not let the district levy to replace aid

> Statutes specify that these aid reductions do not affect the amount determined to be received by the district as general aid for any other purpose. Thus, these aid reductions are not shown in DPI's October 15 aid calculation and the district is not able to levy property taxes to make up for, or Page 3 backfill, that aid reduction under revenue limits.

**Fact:** 2026-27 deductions

> The 2026-27 aid reductions associated with the other programs are: (a) $338.3 million for the Racine and statewide private school choice programs; (b) $60.3 million for the special needs scholarship program; and (c) $40.3 million for the post-Act 55 independent charter school program.

### A7. Informational Paper 30, State Aid to School Districts

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: January 2025 (describes 2024-25; predates 2025 Act 15)
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0030_state_aid_to_school_districts_informational_paper_30.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 1, 5-6, 9-11, 43
- File: a-lfb30.txt

**Fact:** General aid and categorical aid

> First, general aids are provided primarily through a formula that distributes aid on the basis of the relative fiscal capacity of each school district as measured by the district's per pupil value of taxable property. This formula is known as either the "general school aid formula" or the "equalization aid formula." In addition, the Legislature has also established other smaller general school aid programs. General aids are subject to revenue limits.

**Fact:** Categorical aids are outside revenue limits

> The second means of state support are categorical aids that in most cases partially fund specific program costs such as special education, achievement gap reduction, pupil transportation, and bilingual education. Categorical aid is either paid on a formula basis, on a per pupil basis, or awarded as grants. Categorical aids are outside of revenue limits.

**Fact:** Why negative aid exists in the tertiary tier: purposes

> The tertiary guarantee feature of the equalization formula is intended to serve two purposes. First, it can serve as a disincentive for higher spending levels by causing districts to be taxed at higher rates for costs above the ceiling. Second, it can attempt to narrow the per pupil spending disparities among school districts by redistributing state aid to districts that spend at lower levels.

**Fact:** Negative aid history

> While the Wisconsin Supreme Court ruled that the payment of "negative aid" by school districts to the state for distribution to other districts was unconstitutional, the current formula retains a negative aid aspect with regard to the tertiary tier.

**Fact:** A negative tertiary district loses aid at the margin (LFB example, 2024-25 factors)

> This disincentive is even stronger for negative tertiary aid districts, such as District C, because the district actually loses aid if it increases its costs. Although on average, District C receives 31.13% of its shared costs in equalization aid, at the margin it actually loses nearly 23 cents for each dollar of additional costs because of its -22.98% tertiary aid rate.

**Fact:** How many districts had negative tertiary aid in 2024-25

> In the 2024-25 aid year, 102 school districts (24.2% of all districts) are negative tertiary aid districts.

**Fact:** The 2003 budget ended the two-thirds commitment

> The 2003-05 budget (2003 Act 33) eliminated the state's two-thirds funding commitment and the associated statutory provisions. General school aids funding is now provided in a sum-certain appropriation, with the funding level determined through the budget process similar to most other state appropriations.

### A8. Equalization Aid Formula and Special Adjustment Aid pages

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/aid/general/equalization/formula
- Accessed: 2026-12-28
- Pinpoint: sections "How it Works", "Negative Aid", "Differing Configuration Accommodations"
- File: a-dpi-equalization_formula.txt

**Fact:** The percentage method is a teaching approximation, not the statutory calculation

> This methodology, known as the "percentage method," is not the actual calculation specified in state statutes but it's a very close approximation and an effective pedagogical tool for those seeking to understand how the formula works.

**Fact:** Negative aid and the hold harmless

> If a district's value per member exceeds the state guarantee at the secondary or tertiary tiers, negative aid is generated. Negative aid at any tier can reduce, or in some cases, eliminate a district's positive aid from another tier. A hold-harmless provision in state statutes entitles a district to receive at least the positive aid generated at its primary tier, regardless if the sum of all three tiers is a negative number. Districts not generating positive aid at the primary tier do not get any Equalization Aid from the state.

**Fact:** K-8 and union high school guarantees

> For elementary school districts (grades K-8), the guaranteed valuation is adjusted to one-and-a-half times the K-12 guaranteed valuation, and for high school districts (grades 9-12), the guaranteed valuation is adjusted to three times the K-12 guaranteed valuation.

Difference between the terms: "general aid" is the appropriation and everything paid from it (equalization, integration, special adjustment); "equalization aid" is the three-tier formula, nearly all of it (A6).

# 2. The act that set 2026-27 amounts

### A9. 2025 Wisconsin Act 15 (2025-27 budget act)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: enacted July 3, 2025; vetoed in part; 2025 Senate Bill 45
- URL: https://docs.legis.wisconsin.gov/2025/related/acts/15
- Accessed: 2026-12-28
- Pinpoint: title page
- File: a-acts-2025.txt

**Fact:** Act 15 is the budget act

> 2025 Wisconsin Act 15 (PDF: ) - Relating to: state finances and appropriations, constituting the executive budget act of the 2025 legislature.

### A10. Comparative Summary of Provisions, 2025 Act 15

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: August 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2025_27_biennial_budget/102_comparative_summary_of_provisions_2025_act_15_august_2025_entire_document.pdf
- Accessed: 2026-12-28
- Pinpoint: Public Instruction, pp. 734-756
- File: a-act15sum.txt

**Fact:** State support under the historic definition

> Using the traditional definition of state support of K-12 education, total funding would increase from $8,539,338,000 in 2024-25 to $8,826,040,300 in 2025-26 and $8,869,386,200 in 2026-27. These funding levels would represent annual changes to the prior year of 3.4% in 2025- 26 and 0.5% in 2026-27. With the changes to K-12 school finance adopted by Joint Finance, it is estimated that state support of partial school revenues would be 66.3% in 2025-26 and 64.5% in 2026-27.

**Fact:** General school aids, base and both years (Table 1)

> General School Aids $5,581,190,000 $6,074,990,000 $6,281,090,000 $5,581,190,000 $5,581,190,000 $5,581,190,000 $5,581,190,000

**Fact:** Categorical and general totals (Table 3; columns are 2024-25, 2025-26, 2026-27, change, percent)

> Total Categorical Aid--All Funds $1,519,815,600 $1,805,070,900 $1,848,166,800 $613,606,500 20.2% Total School Aid--All Funds $7,101,005,600 $7,386,260,900 $7,429,356,800 $613,606,500 4.3%

**Fact:** Special education funding

> Joint Finance/Legislature: Provide $207,631,100 in 2025-26 and $297,049,200 in 2026- 27, a change of -$335,318,000 in 2025-26 and -$290,609,000 in 2026-27 relative to the amounts in the bill. It is estimated that this funding would increase the proration rate to 42% in 2025-26 and 45% in 2026-27.

**Fact:** High-cost special education funding and estimated rates

> Joint Finance/Legislature: Provide $14,606,700 GPR in 2025-26 and $39,970,300 GPR in 2026-27, a change of $5,817,700 in 2025-26 and $30,250,300 in 2026-27 relative to the amounts in the bill. It is estimated that this funding would increase the proration rate to 50% in 2025-26 and 90% in 2026-27.

**Fact:** Sparsity: rates not raised; funding meant to fully fund current law

> Joint Finance/Legislature: Provide $896,000 GPR in 2025-26 and $1,116,000 GPR in 2026-27, a change of -$9,120,800 annually relative to the amounts in the bill. It is estimated that this funding would fully fund eligibility under current law.

**Fact:** Transportation rate over 12 miles raised to $450

> 25. PUPIL TRANSPORTATION AID Governor/Legislature: Modify statutory language to increase the reimbursement rate for pupils transported over 12 miles to and from school in the regular school year from $400 to $450 beginning in the 2025-26 school year. It is estimated that the current funding level ($24.0 million GPR annually) would fully fund payments at the increased rate.

**Fact:** High-cost transportation threshold lowered to 135 percent

> Governor/Legislature: Modify the eligibility threshold for the high cost transportation aid program from 140% of the statewide average transportation costs to 135% of the statewide average beginning in the 2025-26 school year.

**Fact:** Four-year-old kindergarten counts 0.6 for all

> Senate/Legislature: Specify that all pupils enrolled in a four-year-old kindergarten program be counted as 0.6 pupil for membership purposes.

**Fact:** Personal property aid moved inside the revenue limit

> Legislature: Modify the definition of revenue under revenue limits to include the personal property tax repeal aid provided under current law. Specify that this provision would first apply to the calculation of school district revenue limits for the 2025-26 school year.

**Fact:** Not adopted: per pupil adjustment indexing, $12,000 low revenue ceiling, special adjustment at 90 percent

> Joint Finance/Legislature: Provision not included. (Removed from budget consideration pursuant to Joint Finance Motion #4.)

**Fact:** Low revenue ceiling unchanged: table

> Current Law $11,000 $11,000 $11,000 Bill 11,000 12,000 12,400 Joint Finance/Legislature: Provision not included.

# 3. Revenue limit

### A11. Wis. Stat. s. 121.90 (revenue limit definitions)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 121.90(1)(intro), (dr), (g), (1m), (2)(am), (bm), (3)
- File: a-stat121-joined.txt

**Fact:** Count is third Friday of September

> (1) “Number of pupils enrolled” means the number of pupils enrolled on the 3rd Friday of September,

**Fact:** Plus 40 percent of summer enrollment

> (dr) In determining a school district’s revenue limit in the 2003-04 school year and in each school year thereafter, a number equal to 40 percent of the summer enrollment shall be included in the number of pupils enrolled on the 3rd Friday of September of each appropriate school year.

**Fact:** Some independent charter pupils stay in the resident count

> (g) In the 2017-18 school year and in each school year thereafter, the “number of pupils enrolled” shall include the total number of pupils residing in the school district who on the 3rd Friday of September of each appropriate school year attend a charter school established under a contract with an entity under s. 118.40 (2r) (b) 1. e. to h. or a charter school established under a contract with the director under s. 118.40 (2x).

**Fact:** Revenue means state aid plus property tax levy

> (1m) “Revenue” means the sum of state aid and the property tax levy.

**Fact:** State aid inside the limit: general aid and exempt property aids

> (2) (am) “State aid” means all of the following: 1. Aid under ss. 121.08, 121.09, 121.105, and 121.136 and subch. VI, as calculated for the current school year on October 15 under s. 121.15 (4) and including adjustments made under s. 121.15 (4). 2. Amounts under ss. 79.095 (4), 79.096, and 79.0965 for the current school year, not including payments received under s. 79.096 (3) or 79.0965 (3) for a tax incremental district that has been terminated.

**Fact:** Excluded: consolidation and reorganization extra aid; Milwaukee high poverty aid

> (bm) “State aid” excludes all of the following: 1. Any additional aid that a school district receives as a result of ss. 121.07 (6) (e) 1. and (7) (e) 1. and 121.105 (3) for school district consolidations that are effective on or after July 1, 1995, as determined by the department. 2. Any additional aid that a school district receives as a result of s. 121.07 (6) (e) 2. and (7) (e) 2. for school district reorganizations under s. 117.105, as determined by the department. 3. For the school district operating under ch. 119, aid received under s. 121.136.

### A12. Wis. Stat. s. 121.905 (low revenue ceiling; base revenue; the $325)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 121.905(1)(a), (b)2.-3., 7.-8., (2), (3)
- File: a-stat121-joined.txt

**Fact:** Base ceiling amount $9,800 from 2022-23

> (b), in this section, “revenue ceiling” means $9,100 in the 2017- 18 school year, $9,400 in the 2018-19 school year, $9,500 in the 2019-20 school year, $9,600 in the 2020-21 school year, $9,700 in the 2021-22 school year, and $9,800 in the 2022-23 school year and in any subsequent school year.

**Fact:** Plus $200

> 7. In the 2022-23 school year and each subsequent school year, “revenue ceiling” means the amount under par. (a) for that school year plus $200.

**Fact:** Plus $1,000 (total $11,000 = 9,800 + 200 + 1,000; no later step is printed)

> 8. Notwithstanding subd. 7., “revenue ceiling” means the amount under subd. 7. plus $1,000.

**Fact:** Failed referendum holds the ceiling down for three years, at amounts under par. (a) and subds. 4 to 7

> 2. Except as provided in subd. 3., if a referendum on a resolution adopted by a school board under s. 121.91 (3) (a) is held during the 2018-19 school year or any school year thereafter and a majority of those voting reject the resolution, for the 3 school years following the school year during which the referendum is held, that school district’s “revenue ceiling” is the applicable amount under par. (a) plus the increase under subds. 4. to 7. for the school year during which the referendum is held.

**Fact:** A later approved referendum restores it

> 3. If, during the 3-school-year period during which a school district’s revenue ceiling is an amount determined under subd. 1. or 2., a referendum on a resolution adopted by the school board under s. 121.91 (3) (a) is held and a majority of those voting approve the resolution, beginning in the school year immediately following the school year during which the referendum is held, the school district’s “revenue ceiling” is the amount under par. (a) plus any applicable increase under subds. 4. to 7.

**Fact:** Districts below the ceiling are exempt from the limit up to it

> (2) The revenue limit under s. 121.91 does not apply to any school district in any school year in which its base revenue per member, as calculated under sub. (3), is less than its revenue ceiling.

**Fact:** Base revenue starts with prior-year state aid plus levy, less community service and excluded funds

> (3) A school district’s base revenue per member is determined as follows: (a) 1. Except as provided under subds. 2. and 3., calculate the sum of the amount of state aid received in the previous school year and property taxes levied for the previous school year, excluding property taxes levied for the purpose of s. 120.13 (19) and excluding funds described under s. 121.91 (4) (c)

**Fact:** Divided by the three-year average

> (b) 1. Except as provided under subds. 2. and 3., divide the result in par. (a) 1. by the sum of the average of the number of pupils enrolled in the 3 previous school years

**Fact:** Partial veto text: $325

> 9. For the limit for 2023-2425, add $325 to the result under par. (b).

### A13. Wis. Stat. s. 121.91(2m) (limit formula)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 121.91(2m)(i), (j)
- File: a-stat121-joined.txt

**Fact:** General formula: prior revenue divided by three-year average, times current three-year average

> (i) Except as provided in subs. (3), (4), and (8), no school district may increase its revenues for the 2015-16 school year or for any school year thereafter to an amount that exceeds the amount calculated as follows: 1. Divide the sum of the amount of state aid received in the previous school year and property taxes levied for the previous school year, excluding property taxes levied for the purpose of s. 120.13 (19) and excluding funds described under sub. (4) (c), by the average of the number of pupils enrolled in the 3 previous school years. 2. Multiply the result under subd. 1. by the average of the number of pupils enrolled in the current and the 2 preceding school years.

**Fact:** The veto text in par. (j), as printed

> (j) Notwithstanding par. (i) and except as provided in subs. (3), (4), and (8), a school district cannot increase its revenues for the 2020-21 school year-year 2425

**Fact:** Par. (j): $179 plus $146 (equals $325)

> 2. Add $179. 2m. In 2023-2425, add $146.

### A14. Wis. Stat. s. 121.91(3) (referendums)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 121.91(3)(a)1., (c)
- File: a-stat121-joined.txt

**Fact:** Resolution states recurring or nonrecurring

> (3) (a) 1. If a school board wishes to exceed the limit under sub. (2m) otherwise applicable to the school district in any school year, it shall promptly adopt a resolution supporting inclusion in the final school district budget of an amount equal to the proposed excess revenue. The resolution shall specify whether the proposed excess revenue is for a recurring or nonrecurring purpose, or, if the proposed excess revenue is for both recurring and nonrecurring purposes

**Fact:** Held at regular election dates, at least 70 days after filing

> the school board shall schedule the referendum to be held at the next regularly scheduled spring primary or election or partisan primary or general election, provided such election is to be held not sooner than 70 days after the filing of the resolution of the school board.

**Fact:** No more than two a year

> A school board may proceed under this subdivision and under s. 67.05 (6a) (a) 2. a. no more than 2 times in any calendar year.

**Fact:** Ballot question and effect

> The question submitted shall be whether the limit under sub. (2m) may be exceeded by a specified amount. If the resolution provides that any of the excess revenue will be used for a nonrecurring purpose, the ballot in the election shall so state and shall specify the amount that will be used for a nonrecurring purpose. The limit otherwise applicable to the school district under sub. (2m) is increased by the amount approved by a majority of those voting on the question.

### A15. Wis. Stat. s. 121.91(4)-(8) (exemptions, recurring rule, hold harmless)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 121.91(4)(a), (c), (d), (f), (n), (o), (7), (8)
- File: a-stat121-joined.txt

**Fact:** Transfer of service decreases the limit

> (4) (a) 1. If a school board transfers to another governmental unit responsibility for providing any service that it provided in the preceding school year, the limit otherwise applicable under sub. (2m) in the current school year is decreased by the cost that it would have incurred to provide that service, as determined by the state superintendent.

**Fact:** Debt service outside the limit when approved by referendum

> 2. Funds needed for the payment of any general obligation debt service, including debt service on debt issued or reissued to fund or refund outstanding municipal obligations, interest on outstanding municipal obligations or the payment of related issuance costs or redemption premiums, authorized on or after August 12, 1993, by a referendum and secured by the full faith and credit of the school district.

**Fact:** Unused authority carries forward

> (d) If a school district’s revenue in the preceding school year was less than the limit under sub. (2m) in the preceding school year, the limit otherwise applicable to the school district’s revenue in the current school year under sub. (2m) is increased by an amount equal to the difference between the amount of its revenue in the preceding school year and the amount of the limit in the preceding school year under sub. (2m).

**Fact:** Declining enrollment exemption

> (f) 1. Except as provided in subd. 1m., for the 2007-08 school year or any school year thereafter, if the average of the number of pupils enrolled in the current and the 2 preceding school years is less than the average of the number of pupils enrolled in the 3 previous school years, the limit otherwise applicable under sub. (2m) is increased by the additional amount that would have been calculated had there been no decline in average enrollment.

**Fact:** Declining enrollment amount is nonrecurring

> 2. Any additional revenue received by a school district as a result of subds. 1. and 1m. shall not be included in the base for determining the school district’s limit under sub. (2m) for the following school year.

**Fact:** Voucher and special needs scholarship aid deductions are added back

> (n) 1. The limit otherwise applicable to a school district under sub. (2m) in any school year is increased by an amount equal to the amount determined for that school district under ss. 115.7915 (4m) (f) and 118.60 (4d) (b) 1.

**Fact:** Energy efficiency exemption

> (o) 1. Except as provided in subd. 1m., if a school board adopts a resolution to do so, the limit otherwise applicable to a school district under sub. (2m) in any school year is increased by the amount spent by the school district in that school year on a project to implement energy efficiency measures or to purchase energy efficiency products, including the payment of debt service on a bond or note issued, or a state trust fund loan obtained, to finance the project, if the project results in the avoidance of, or reduction in, energy costs or operational costs, the project is governed by a performance contract entered into under s. 66.0133, and the bond or note issued or state trust fund loan obtained to finance the project is issued for a term not exceeding 20 years.

**Fact:** New energy efficiency resolutions barred until after December 3018

> 4. Unless the resolution is adopted before January 1, 2018, subd. 1. applies only to a resolution adopted after December 3018.

**Fact:** Recurring amounts stay in the base; nonrecurring do not

> (7) Except as provided in subs. (4) (f) 2. and (n) to (qe) and (8), if an excess revenue is approved under sub. (3) for a recurring purpose or allowed under sub. (4), the excess revenue shall be included in the base for determining the limit for the next school year for purposes of this section.

**Fact:** Prior-year base hold harmless

> (8) If a school district’s initial revenue limit for the current school year, as calculated under s. 121.905 or sub. (2m), whichever is appropriate, before making any adjustments under sub. (3) or (4), is less than the amount determined by multiplying the amount under sub. (2m) (i) 1. by the average of the number of pupils enrolled in the 3 preceding school years, the school district’s initial revenue limit for the current school year, before making any adjustments under sub. (3) or (4), is the amount determined by multiplying the amount under sub. (2m) (i) 1. by the average of the number of pupils enrolled in the 3 preceding school years.

### A16. Wis. Stat. s. 121.92 (penalty)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 121.92(2)
- File: a-stat121-joined.txt

**Fact:** Aid is deducted first

> (a) Deduct from the state aid payment to a school district under s. 121.08 in the school year in which the school district exceeded the revenue ceiling or limit an amount equal to the excess revenue for the school district or the amount of those aids, whichever is less.

**Fact:** Then other aid, then a refund order

> (c) If the amount of the deductions under pars. (a) and (b) is insufficient to cover the excess revenue, order the school board to reduce the property tax obligations of its taxpayers by an amount that represents the remainder of the excess revenue. The school district’s refunds to taxpayers who have already paid their taxes shall be increased by interest at the rate of 0.5 percent per month.

### A17. Informational Paper 29, School District Revenue Limits and Referenda

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: January 2025 (predates 2025 Act 15)
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0029_school_district_revenue_limits_and_referenda_informational_paper_29.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 1-9
- File: a-lfb29.txt

**Fact:** Outside the limit

> Revenues that districts receive from state categorical aids (such as special education aid, transportation aid, and per pupil aid) and from federal aid are not subject to revenue limits. Also, any revenue that districts receive from other local nonproperty tax sources (such as student fees, ticket sales, or interest income) is outside of revenue limits.

**Fact:** Limit less general aid and exempt aid gives the levy

> The difference between a district's revenue limit and the October 15th general school aid amount, less the district's computer aid and exempt personal property aid under the limit, determines the maximum amount of revenue that the district is allowed to raise through the property tax levy.

**Fact:** Inflation indexing from 1998-99 and its end

> Beginning in 1998-99, the per pupil adjustment was indexed for inflation each year. The inflation increase was the percentage change, if not negative, in the consumer price index for all urban consumers between the preceding March and second-preceding March. Under the 2009-11 budget act, the inflation adjustment was deleted and the per pupil adjustment was set at $200 in 2009-10 and 2010-11.

**Fact:** The 2023 veto

> As passed by the Legislature, the 2023-25 biennial budget bill would have set the per pupil adjustment under revenue limits at $325 in 2023- 24 and 2024-25, and there would have been no per pupil adjustment in 2025-26 and each year thereafter. The Governor's partial veto under the budget act modified the language of the per pupil adjustment that set the $325 amount "in the 2023- 24 school year and the 2024-25 school year" by deleting words and digits to instead set the $325 amount "in 2023-2425."

**Fact:** Low revenue ceiling history and referendum condition

> Under 2017 Act 141, the low revenue adjustment amount was set at $9,100 per pupil in 2017- 18 and $9,400 per pupil in 2018-19. Under the 2019-21 budget act, the amount was increased to $9,700 per pupil in 2019-20 and $10,000 per pupil beginning in 2020-21. The amount was increased under 2023 Act 11 to $11,000 per pupil in 2023- 24 and each year thereafter. However, under Act 141, if the voters in a district that would otherwise have been eligible for the increased low revenue adjustment amounts rejected an operating referendum, the low revenue adjustment amount for the district remained at the amount for the school year during which the referendum was held for the three following school years. If the voters in such a district subsequently approved an operating referendum during the three-year period, however, the district's low revenue adjustment was set at the increased amount that applied beginning in the school year after the referendum was held.

**Fact:** Declining enrollment

> Declining Enrollment. If a school district's current year three-year average pupil enrollment is less than the prior year three-year average, the district receives a nonrecurring adjustment to its revenue limit in a dollar amount equal to 100% of what the decline in the enrollments would have generated in revenue limit authority.

### A18. Veto message, 2023 Wisconsin Act 19

- Type: agency document
- Issuing body: Office of Governor Tony Evers
- Date: July 5, 2023
- URL: https://docs.legis.wisconsin.gov/2023/related/veto_messages/2023_wisconsin_act_19.pdf
- Accessed: 2026-12-28
- Pinpoint: item A.1 (Per Pupil Revenue Limit Adjustment); cover letter p. vii
- File: a-veto2023.txt

**Fact:** Text of the veto item on the $325

> 1. Per Pupil Revenue Limit Adjustment Sections 402, 403, 404, and 408 These sections provide the formula resulting in per pupil revenue limit adjustments of $325 in fiscal year 2023-24 and fiscal year 2024-25 for public school districts. I am partially vetoing sections 402, 403, 404, and 408 to provide a $325 per pupil revenue limit adjustment in each year from 2023 through 2425. I object to the failure of the Legislature to address the long-term financial needs of school districts. This veto makes no changes to the per pupil revenue limit adjustment provided in the 2023-24 and 2024-25 school years and provides school districts with predictable long-term spending authority increases. I have repeatedly recommended restoring the inflationary indexing of the per pupil revenue limit adjustment, which was in place prior to fiscal year 2009-10. Providing increased and continuing resources to school districts through the per pupil revenue limit adjustment, as recommended by the Legislature's 2019 Blue Ribbon Commission on School Funding, should be something all Wisconsinites can support.

**Fact:** Instruction to DPI: $179 plus $146

> As a result of this veto, I am requesting the Department of Public Instruction provide and account for this per pupil revenue limit adjustment authority of $179 plus $146 for a total of $325 in each year from 2023-24 until 2425.

**Fact:** Governor on indexing and duration

> Through my veto, in future biennia and effectively in perpetuity, school districts will have continued, additive per pupil revenue adjustments of $325 every year, sustaining school district spending for years to come. This veto provides school districts with a level of budgeting certainty that they have not experienced since the statutory indexing mechanism for the adjustments was deleted in 2009-10.

### A19. Revenue limit pages: formula, recurring and nonrecurring exemptions

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/limits/revenue-limit-formula
- Accessed: 2026-12-28
- Pinpoint: Steps 1-4; "Potential Additional Increases"
- File: a-dpi-limits_revenue-limit-formula.txt

**Fact:** Levies inside the limit (base)

> The revenue base is created by summing the district's General Aid amounts and local levies for General Operations (Fund 10), Capital Projects (Fund 41) and Non-Referendum Debt (Fund 38) from the previous year.

**Fact:** Summer 40 percent

> Districts are also allowed to add 40 percent of their FTE summer school membership to the September FTE membership before computing the three year average.

**Fact:** Levies outside the limit

> Referendum-Approved Debt (Fund 39); Community Service (Fund 80); and prior-year levy chargebacks.

**Fact:** This page still says the increase is $0 (stale; see Conflicts)

> Since 2015-16, the inflationary increase has been $0 per member.

### A20. Non-Recurring Exemptions page

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/limits/exemptions/nonrecurring
- Accessed: 2026-12-28
- Pinpoint: Lines 10A-10I
- File: a-dpi-limits_exemptions_nonrecurring.txt

**Fact:** Declining enrollment line

> Line 10B. Declining Enrollment. §121.91(4)(f) Wis. Stats. If the current three-year average of pupils enrolled is less than the prior three-year average of pupils enrolled, a district's revenue limit is increased by the additional amount that would have been calculated had there been no decline in average enrollment.

**Fact:** Voucher and scholarship deduction lines

> Line 10H. WPCP and RPCP Private School Voucher Aid Deduction. §121.91(4)(n), 118.60(4d)(b)1 Wis. Stats. Districts are allowed to increase their revenue limit for the aid deduction related to Racine and Statewide Parental Choice "incoming" pupils. Line 10I. SNSP Private School Voucher Aid Deduction. §121.91(4)(n), 115.7915(4m)(f) Wis. Stats. Districts are allowed to increase their revenue limit for the aid deduction related to Special Needs Students.

# 4. How aid and the limit combine

### A21. Informational Paper 29, Relationship Between Revenue Limit, General Aid, and Levy

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0029_school_district_revenue_limits_and_referenda_informational_paper_29.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 2-3
- File: a-lfb29.txt

**Fact:** The three are tied

> Because of the way school district revenue limits are structured, revenue limits, state general aid, and the local property tax levy are closely interrelated, both on a statewide level and for individual districts.

**Fact:** District level: more aid lowers the allowable levy

> For example, if a district's revenue limit in a given year increases, but its general aid remains unchanged, the school board would have the authority to increase the district's levy by the amount of the revenue limit increase. Similarly, if a district's revenue limit remains unchanged, but its general aid increases, the allowable levy for the district would decrease by the amount of the aid increase.

**Fact:** New limit authority with no new aid can go on the levy

> If no additional general aid funding is provided, school boards would have the authority to increase their levy by an amount equal to the additional revenue limit authority.

### A22. 2027-29 Biennial Budget page

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: November 13, 2026
- URL: https://dpi.wi.gov/about-dpi/policy-budget/2027-29-biennial-budget
- Accessed: 2026-12-28
- Pinpoint: announcement and "Proposed General Equalization Aid by District"
- File: a-dpi-about-dpi_policy-budget_2027-29-biennial-budget.txt

**Fact:** General aid reduces levies

> General School Aid ($5.58 billion annually): refers largely to aid distributed under the equalization aid formula specified in state law; it also includes special adjustment aid for school districts with steeply decreasing aid eligibility. This aid is received by school districts under revenue limits, meaning it reduces property taxes for school district residents.

**Fact:** Per pupil aid does not

> Per-Pupil Aid: a categorical aid received by school districts outside of the revenue limit, meaning this aid does not reduce property taxes.

**Fact:** DPI announcement

> State Superintendent Dr. Jill Underly on November 13, 2026, announced the Wisconsin Department of Public Instruction's proposed 2027-29 biennial budget, including $2.75 billion in new aid for Wisconsin K-12 schools and libraries.

### A23. Property Tax Estimates Under 2025 Act 15

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: July 31, 2025 (estimates)
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2025_27_biennial_budget/283_property_tax_estimates_under_2025_act_15_7_31_25.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 1-2
- File: a-ptax.txt

**Fact:** School levies, columns 2023-24 final, 2024-25 final, 2025-26 and 2026-27 estimated (millions)

> School Districts 5,774.9 6,102.0 6,554.0 7,001.0

**Fact:** Act 15 and personal property aid

> Act 15 modified the definition of revenue limits for school districts and technical college districts to include the personal property aid payment associated with the 2023 full exemption of all personal property from taxation. These modifications were also included in SB 45/AB 50, as initially introduced. As a result of these modifications, the exempt personal property aid payment must be considered revenue for the purposes of calculating the limit. This modification will decrease school district levies by an estimated $57.4 million annually

### A24. 2025-26 State Support for School Districts

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: October 26, 2026
- URL: https://docs.legis.wisconsin.gov/misc/lfb/misc/189_2025_26_state_support_for_school_districts_10_26_26.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 1-2, Table 1
- File: a-support26.txt

**Fact:** Definition: partial school revenues

> State support of K-12 education in Wisconsin has traditionally been measured using the concept of partial school revenues, which includes only revenues received by school districts from state aid and the property tax levy.

**Fact:** Two-thirds: statutory 1996-97 to 2002-03, repealed

> From 1996-97 to 2002-03, the state had a statutory commitment to fund two-thirds of K-12 partial school revenues. The 2003-05 biennial budget act (2003 Act 33) eliminated the state's two-thirds funding commitment and the associated statutory provisions.

**Fact:** 2025-26 state share (latest published)

> Based on the funding appropriated for 2025-26 and the 2025 gross property taxes levied for school districts, the state share of K-12 education in 2025-26 was 66.43% of partial school revenues.

**Fact:** Table 1 totals, 2023-24, 2024-25, 2025-26 (millions)

> Partial School Revenues $11,938.3 $12,548.8 $13,282.9 State Share 68.84% 68.05% 66.43%

No LFB or DPI statement of actual 2026-27 partial school revenues was found; the only 2026-27 share is the Act 15 estimate of 64.5 percent (A10).

# 5. Separate (categorical) aids, 2026-27

Appropriations are in the s. 20.005 schedule (2025-26, then 2026-27).

### A25. s. 20.005(3) schedule, DPI aid appropriations

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/20.pdf
- Accessed: 2026-12-28
- Pinpoint: s. 20.255(2) lines
- File: a-stat20.txt

**Fact:** Sparsity aid

> (ae) Sparsity aid GPR A 29,510,000 29,730,000

**Fact:** Per pupil aid (sum sufficient)

> (aq) Per pupil aid GPR S 577,809,500 574,720,600

**Fact:** Special education (sum certain)

> (b) Aids for special education and school age parents programs GPR A 782,408,800 871,826,900

**Fact:** High poverty aid: zero

> (bb) Aid for high poverty school districts GPR A -0- -0-

**Fact:** High-cost special education (sum certain)

> (bd) Additional special education aid GPR A 29,086,700 54,450,300

**Fact:** Bilingual-bicultural

> (cc) Bilingual-bicultural education aids GPR A 10,089,800 10,089,800

**Fact:** High-cost transportation

> (cq) High cost transportation aid GPR A 22,800,000 22,800,000

**Fact:** Pupil transportation

> (cr) Aid for pupil transportation GPR A 24,000,000 24,000,000

**Fact:** School mental health programs

> (da) Aid for school mental health programs GPR A 12,000,000 12,000,000

**Fact:** School-based mental health grants: $40,000,000 then $10,000,000

> (dt) School-based mental health services grants GPR C 40,000,000 10,000,000

**Fact:** Early literacy (biennial, shown in 2025-26 only)

> (fc) Early literacy initiatives; support GPR B 37,100,000 -0-

**Fact:** School library aids (Common School Fund income, segregated)

> (s) School library aids SEG C 70,000,000 70,000,000

### A26. Wis. Stat. ss. 115.437, 115.436, 115.88, 115.882, 115.881, 115.995, 115.367

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/115.pdf
- Accessed: 2026-12-28
- Pinpoint: sections named
- File: a-stat115.txt

**Fact:** Per pupil aid: paid on three-year average, outside the limit formula ($679 and $63 = $742, as printed)

> an amount equal to the average of the number of pupils enrolled in the school district in the current and 2 preceding school years multiplied by $75 in the 2013-14 school year, by $150 in the 2014-15 and 2015-16 school years, by $250 in the 2016-17 school year, by $450 in the 2017-18 school year, by $654 in the 2018-19 school year, by $679 and $63 in each school year thereafter.

**Fact:** Sparsity tier 1 eligibility

> (2) A school district is eligible for sparsity aid under sub. (3) (a) if it satisfies all of the following criteria: (a) The school district’s membership in the previous school year was no more than 745. (c) The school district’s membership in the previous school year divided by the school district’s area in square miles is less than 10.

**Fact:** Sparsity tier 2 eligibility

> (2m) A school district is eligible for sparsity aid under sub. (3) (c) if it satisfies all of the following criteria: (a) The school district’s membership in the previous school year was between 745 and 1,000.

**Fact:** Tier 1 is $400 per member

> $400 multiplied by the membership in the previous school year.

**Fact:** Loss of eligibility: 50 percent

> 50 percent of the amount received by the school district under par. (a) in the previous school year.

**Fact:** Sparsity is prorated if short

> (b) If the appropriation under s. 20.255 (2) (ae) in any fiscal year is insufficient to pay the full amount under pars. (a), (am), (ap), and (c), the department shall prorate the payments among the school districts entitled to aid under this subsection.

**Fact:** Tier 2 is $100 per member

> $100 multiplied by the school district’s membership in the previous school year.

**Fact:** Special education: rate is whatever the appropriation covers (no statutory percentage)

> 115.882 Payment of state aid. Funds appropriated under s. 20.255 (2) (b) shall be used first for the purpose of s. 115.88 (4). Costs eligible for reimbursement from the appropriation under s. 20.255 (2) (b) under ss. 115.88 (1m) to (3), (6) and (8), 115.93, and 118.255 (4) shall be reimbursed at a rate set to distribute the full amount appropriated for reimbursement for the costs, not to exceed 100 percent.

**Fact:** High-cost: 90 percent of cost above $30,000, prorated

> (2) For each child whose costs exceeded $30,000 under sub. (1), the department shall, from the appropriation under s. 20.255 (2) (bd), pay an eligible applicant in the current school year an amount equal to 0.90 multiplied by that portion of the cost under sub. (1) that exceeded $30,000. (3) If the appropriation under s. 20.255 (2) (bd) is insufficient to pay the full amount of costs under sub. (2), the department shall prorate payments among eligible applicants.

**Fact:** Bilingual aid formula

> (1) From the appropriation under s. 20.255 (2) (cc), divide proportionally, based upon costs reported under s. 115.993, an annual payment of $250,000 among school districts whose enrollments in the previous school year were at least 15 percent limited-English proficient pupils.

**Fact:** School-based mental health grants are shared by enrollment

> (c) Multiply the quotient under par. (b) by the total amount appropriated under s. 20.255 (2) (dt) for the current school year.

### A27. Wis. Stat. ss. 121.58, 121.59, 121.136 (transportation and high poverty aid)

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: Updated through 2025 Wis. Act 247; published December 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- Pinpoint: ss. 121.58(2)(a); 121.59(1)-(2); 121.136(2)
- File: a-stat121-joined.txt

**Fact:** Flat per-pupil transportation rates by distance

> 1. For each pupil so transported whose residence is at least 2 miles and not more than 5 miles from the school attended, $30 per school year in the 2005-06 school year and $35 per school year thereafter. 2. For each pupil so transported whose residence is more than 5 miles and not more than 8 miles from the school attended, $45 per school year in the 2005-06 school year and $55 per school year thereafter. 3. For each pupil so transported whose residence is more than 8 miles and not more than 12 miles from the school attended, $82 per school year in the 2005 school year and $110 per school year thereafter. 4. For each pupil so transported whose residence is more than 12 miles from the school attended, $300 per school year in the 2016-17 school year and $365 for the 2020-21 school year. The amount for the 2021-22 school year and the 2022-23 school year is $375. The amount for the 2023-24 and 2024-25 school years is $400. For the 2025-26 school year and each school year thereafter, the amount is four hundred fifty dollars.

**Fact:** High-cost transportation eligibility by density

> (a) “Eligible school district” means a school district the membership of which in the previous school year, when divided by the school district’s area in square miles, is 50 or less.

**Fact:** Threshold 1.35 times statewide average

> (a) Divide the statewide school district transportation costs in the previous school year by the statewide membership in the previous school year and multiply 1.35 by the quotient.

**Fact:** High poverty aid remains in statute (with a zero appropriation)

> (2) (a) In the 2009-10 school year and annually thereafter, the department shall pay additional state aid to a school district if at least 50 percent of the district’s enrollment on the 3rd Friday of September in the immediately preceding even-numbered year, as rounded to the nearest whole percentage point, satisfied the income eligibility criteria for a free or reduced-price lunch in the federal school lunch program under 42 USC 1758 (b) (1).

### A28. Per-Pupil Aid page

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/aid/categorical/per-pupil-aid
- Accessed: 2026-12-28
- Pinpoint: Funding; Eligibility; Payment Details
- File: a-dpi-categorical_per-pupil-aid.txt

**Fact:** $742 in 2025-26 and 2026-27

> In 2025-26 and 2026-27 the Per-Pupil Aid program will provide $742 multiplied by the current three-year average membership from the district's Revenue Limit worksheet, per s. 115.437 (2)(a).

**Fact:** No proration; paid in March

> There are no eligibility criteria for this aid program and no proration of aid.

**Fact:** Payment date

> Per-Pupil Aid is paid on the fourth Monday in March.

### A29. Special Education and School-Age Parents aid worksheets page

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated; shows rates through March 2027
- URL: https://dpi.wi.gov/sfs/aid/special-ed/sped-sap/worksheets
- Accessed: 2026-12-28
- Pinpoint: 2026-2027 and 2025-2026 payment data
- File: a-dpi-sped-ws.txt

**Fact:** 2026-27 interim rate 39.00 percent (not final)

> Prorated Aid Rate for November 2026-March 2027 Aid Payments: 39.00%

**Fact:** 2025-26 final rate 38.39 percent

> Final Prorated Aid Rate: 38.39% June 2026 Final Aid Payment Summary based on FY2024-25 expenditures

### A30. 2025-26 Estimated Special Education Proration Rate

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: November 20, 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/misc/188_2025_26_estimated_special_education_proration_rate_11_20_25.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 1-2
- File: a-sped26.txt

**Fact:** Sum certain; rate = appropriation over prior-year costs

> Payments are made from a sum certain appropriation, with the dollar amount set by the Legislature during the budget process. The actual proration rate in each year is calculated by dividing the amount of appropriated funding by the total prior year aidable costs reported by districts.

**Fact:** Why the rate fell below 42 and 45 percent

> While this estimated proration rate is lower than the rate estimated at the time of the budget, the total increase in dollars for special education remains the same. Districts and other eligible entities will receive an increase in special education dollars compared to the 2024-25 base year totaling $207.6 million GPR in 2025-26 and $297.0 million in 2026-27, but the additional dollars will reimburse a lower percentage of costs than estimated because of higher than anticipated growth in prior year aidable costs.

**Fact:** 2024-25 final rate

> The final proration rate for the 2024-25 school year was 30.64%.

### A31. High Cost Special Education Aid page

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/aid/special-ed/high-cost
- Accessed: 2026-12-28
- Pinpoint: "Payment Details for June 2026"
- File: a-dpi-special-ed_high-cost.txt

**Fact:** 2025-26 actual rate 31.02 percent, against an Act 15 estimate of 50 percent

> The High-Cost Special Education Aid is a sum-certain appropriation in the state's biennial budget. The FY2025-26 appropriation was $29,086,700. The prorated reimbursement aid rate was 31.02% of each student's cost above $30,000.

**Fact:** 2026-27 appropriation

> The FY2026-27 appropriation is $54,450,300.

### A32. Sparsity Aid Program page

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/aid/categorical/sparsity-aid-program
- Accessed: 2026-12-28
- Pinpoint: Aid Funding; Funding History
- File: a-dpi-categorical_sparsity-aid-program.txt

**Fact:** Two tiers and stop-gap

> The first tier is for districts with membership of no more than 745 and fewer than 10 members per square mile, and aid eligibility is equal to $400 times the eligible school district’s membership. The second tier is for districts with membership between 746 and 1,000 and fewer than 10 members per square mile, with eligibility being $100 per member. Finally, there is a "stop-gap" provision for any school district that received sparsity aid in the previous school year but is not eligible in the current school year, equal to 50 percent of the sparsity aid that district received in the prior year. If funding is insufficient, payments are prorated.

**Fact:** Funding history, including a 2026-27 figure that differs from the statute schedule

> 2026-27 - $29,627,400 2025-26 - $29,510,000

### A33. Transportation aid pages

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/aid/categorical/pupil-transportation-aid
- Accessed: 2026-12-28
- Pinpoint: Amount of Funds Available
- File: a-dpi-categorical_pupil-transportation-aid.txt

**Fact:** $24,000,000 each year

> The State of Wisconsin Pupil Transportation aid allocation for 2025-26 and 2026-27 continues to be $24,000,000 annually.

### A34. Categorical Aid Proration page

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/aid/categorical/proration
- Accessed: 2026-12-28
- Pinpoint: rate history table (2025-26 and 2024-25 share one row in the HTML: special education 38.39% then 30.64%; transportation 100%; bilingual 8.55% and library $62.38 shown once, for 2024-25)
- File: a-dpi-categorical_proration.txt

**Fact:** What proration is

> A number of categorical aid programs are funded in the state budget as "sum-certain" appropriations, meaning that aid is paid from a fixed pot of money. When the total claims for an aid program exceeds the appropriation, aid payments are prorated as a percentage of claims.

### A35. Common School Fund (library aid) and School Mental Health aid pages

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sfs/aid/categorical/common-school-fund
- Accessed: 2026-12-28
- Pinpoint: Distribution Details
- File: a-dpi-categorical_common-school-fund.txt

**Fact:** Library aid is paid per resident child aged 4 to 20

> This distribution is based on the number of residents ages four to twenty and the district census count as of June 30 is reported annually.

### A36. Aid for School Mental Health Programs page

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: undated web page
- URL: https://dpi.wi.gov/sspw/mental-health/aid-school-mental-health-programs
- Accessed: 2026-12-28
- Pinpoint: Aid Computation
- File: a-dpi-mental-health_aid-school-mental-health-programs.txt

**Fact:** 50 percent of the increase in social worker spending, then a share of the rest

> Aid is calculated by multiplying by 50% the increase in expenditures from the prior school year compared to the immediately preceding school year. If monies remain in the appropriation, after initial calculations, eligible entities will receive an amount equal to expenditures in the preceding school year less the amount of increased expenditures for which the entity was reimbursed in the first calculations. If funds are insufficient the state superintendent shall prorate state aid payments.

### A37. Estimated Effects of K-12 Funding Provisions, 2025-27

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: July 30, 2025 (estimate)
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2025_27_biennial_budget/284_estimated_effects_of_k_12_funding_provisions_for_school_districts_in_the_2025_27_biennium_7_30_25.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 1-2
- File: a-k12eff.txt

**Fact:** The mental health increase was one-time, 2025-26 only

> Act 15 provides a one-time increase of $30 million GPR in 2025-26 for school-based mental health services grants. Funding in 2025-26 will total $40 million. For 2026-27, total funding will again be $10 million.

### A38. Computer aid and exempt personal property aid (in LFB 2027-29 request overview)

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: December 2026
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2027_29_biennial_budget/601_overview_of_state_agency_major_request_items_december_2026.pdf
- Accessed: 2026-12-28
- Pinpoint: Public Instruction, pp. 179-183
- File: a-req27.txt

**Fact:** 2026-27 exempt property and computer aid (inside the limit)

> Computer aid and exempt personal property aid are defined as state aid for revenue limit purposes. Under these aid programs, the state makes annual payments to local units of government, including school districts, to hold local governments and property taxpayers harmless from the impacts of exempting specified equipment from the property tax. Exempt property aid ($90.5 million) is paid on a current-year basis in May, while computer aid ($36.0 million) is paid on a delayed basis in July.

School mental health, computer aid and personal property aid: the last two are not categorical; they count as state aid under the limit (A11, A38). No new school categorical aid other than those above was identified in the Act 15 summary's Table 3 (A10).

# 6. After Act 15

Of 2025 Acts 1 to 247, only Act 15 has a relating clause that changes K-12 aid or revenue limits (keyword screen of the official act index, `a-acts-2025.txt`; acts were not each opened).

### A39. May 2026 Special Session Assembly Bill 1 (failed)

- Type: bill
- Issuing body: Wisconsin Legislature
- Date: passed Assembly May 13, 2026; Senate refused concurrence May 13, 2026
- URL: https://docs.legis.wisconsin.gov/2025/proposals/my6/ab1
- Accessed: 2026-12-28
- Pinpoint: Status; History
- File: a-ss-ab1-history.txt

**Fact:** Status

> Status: S - Refused concurrence

**Fact:** Senate vote

> Refused concurrence, Ayes 15, Noes 18

**Fact:** Subject

> An Act to amend 71.52 (6), 115.437 (1), 121.07 (7) (b), 121.105 (title) and 121.105 (1); to create 20.835 (2) (cd), 38.16 (4) (c), 71.05 (6) (b) 60., 71.05 (6) (b) 61. and 121.105 (5) of the statutes; Relating to: an income tax subtraction for qualified tips and for qualified overtime compensation; state aid for school districts; surplus refund payments; increasing funding for special education and school age parents programs; state aid to technical colleges and the technical college district revenue limit; and making an appropriation. (FE)

### A40. Estimated 2027-29 Out-Year Commitment under May 2026 Special Session AB 1

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: May 20, 2026
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2025_27_biennial_budget/091_estimated_2027_29_out_year_commitment_under_may_2026_special_session_assembly_bill_1_5_20_26.pdf
- Accessed: 2026-12-28
- Pinpoint: p. 2 table (millions; 2025-26, 2026-27, 2027-28, 2028-29, total)
- File: a-ss1.txt

**Fact:** What the failed bill would have added

> General School Aid $0.0 $302.5 $302.5 $302.5 $907.5 Special Education Aid 85.0 230.0 230.0 230.0 775.0 Choice/Charter Payments 4.3 12.0 12.0 12.0 40.3

### A41. 2025-27 and 2027-29 General Fund Budget Under 2025 Acts 1 to 247

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: May 20, 2026
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2025_27_biennial_budget/090_2025_27_and_2027_29_general_fund_budget_under_2025_acts_1_to_247_5_20_26.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 1, 4, Table 5
- File: a-gfb.txt

**Fact:** LFB 2027-29 estimate is commitments only

> No assumptions are made regarding revenue modifications in 2027-29 due to such unknowns as future law changes or economic factors.

**Fact:** Estimated balances

> Table 5 shows that, for 2027-28, the general fund would have an estimated balance of $1,428 million after meeting commitments under legislation enacted during the 2025-26 legislative session. In 2028-29, there would be an estimated balance of $525 million.

### A42. DPI 2027-29 Budget Proposal (overview)

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: November 2026 (a request, not law)
- URL: https://dpi.wi.gov/media/56599/download?inline
- Accessed: 2026-12-28
- Pinpoint: pp. 1-2
- File: a-dpi-bud56599.txt

**Fact:** Total request

> The proposal provides $2.75 billion in new aid for Wisconsin schools and libraries without increasing the statewide property tax levy.

**Fact:** Special education request

> The DPI's proposal increases the reimbursement rate to 60% by FY29

### A43. DPI 2027-29 request: Fixing the Funding Formula

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: November 2026
- URL: https://dpi.wi.gov/media/56585/download?inline
- Accessed: 2026-12-28
- Pinpoint: p. 2
- File: a-dpi-bud56585.txt

**Fact:** Revenue limit requests

> Help districts catch up with inflation: Provide all districts with base-building per-pupil revenue limit increases of $366 in FY28 and $374 in FY29. • Keep pace with rising costs: Link future annual revenue limit increases to the Consumer Price Index (CPI).

**Fact:** Shift into equalization aid

> Shift approximately $1.98 billion in existing funding into the general/ equalization aid formula, including $1.275 billion from the School Levy Tax Credit, $574.7 million from Per Pupil Aid, and $126.5 million in state aid for tax-exempt computers and personal property.

### A44. Overview of State Agency Major Request Items, Public Instruction

- Type: agency document
- Issuing body: Wisconsin Legislative Fiscal Bureau (LFB)
- Date: December 2026
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2027_29_biennial_budget/601_overview_of_state_agency_major_request_items_december_2026.pdf
- Accessed: 2026-12-28
- Pinpoint: pp. 179-182
- File: a-req27.txt

**Fact:** General aid request

> Request $2,405,594,000 in 2027-28 and $2,776,751,600 in 2028-29 above base level funding of $5,581,190,000 for general school aids.

**Fact:** Formula requests: primary ceiling, secondary ceiling, primary guarantee

> a. Increase the primary cost ceiling from $1,000 per member to $2,200 per member, and specify that the primary cost ceiling be set at 15% of the prior year statewide shared cost per member in 2028-29 and each year thereafter.

**Fact:** Primary guarantee request

> c. Increase the primary guarantee from $1,930,000 per member to $16,300,000 per member

**Fact:** Low revenue ceiling today, per LFB

> The low revenue adjustment amount in 2026-27 and each year thereafter is $11,000 per pupil, with the three-year exception for districts with failed referenda.

## What ends with the 2025-27 budget

- No 2026-27 general aid, revenue limit or credit amount found labeled one-time. The one-time school item in Act 15 is the $30 million mental health increase in 2025-26 (A37). Recovery high school grants have a $250,000 one-time increase in each year (A10 saved text, PDF page 810; not quoted).
- Appropriations continue into 2027-29 unless amended (A5). The $742 per pupil aid, the $11,000 ceiling and the $325 adjustment are in statute and do not end with the budget (A12, A26). Special education rates are not in statute; they result from the appropriation (A26).

## Not found

- DPI or LFB statement of 2026-27 actual partial school revenues or state share.
- A January 2027 set of LFB informational papers (the index lists none with "2027" other than budget documents).
- A DPI revenue limit page stating the $325 or $11,000 (the formula page is stale). Statute, veto message and LFB cover it.
- 2026-27 rates for high-cost special education, sparsity, bilingual, transportation: not yet determined or not published on pages opened.
- Common School Fund 2025-26 or 2026-27 per-child amount (DPI table stops at $62.38, 2024-25).
- A DPI statement of why negative tertiary aid exists; LFB gives it (A7).

## Needed from the owner

- Nothing required. sfs.dpi.wi.gov and apps DPI hosts were not requested.

## Conflicts

1. Sparsity 2026-27: statute schedule and Act 15 show $29,730,000 (A25); DPI page shows $29,627,400 (A32).
2. Per pupil aid 2025-26: statute schedule $577,809,500 (A25); Act 15 summary Table 3 $579,526,500 (A10, p. 737). Both show $574,720,600 for 2026-27. Sum sufficient, so an estimate.
3. Inflationary increase: DPI formula page says $0 per member since 2015-16 (A19); statute, veto message and LFB show $325 from 2023-24 (A12, A13, A17, A18). The DPI page is stale.
4. Failed-referendum ceiling: s. 121.905(1)(b)2. reaches only par. (a) plus subds. 4 to 7, which leaves out the $1,000 in subd. 8 (so $10,000, by my reading; A12). LFB 29 says the ceiling stays at the amount for the referendum year (A17), which for a 2023-24 or later referendum would read as $11,000. Confirm before stating a figure.
5. Exempt property aid: LFB 29 (January 2025) says 2023 Act 12 aid is not revenue under the limit; Act 15 changed that from 2025-26 (A10, A23, A11). Current law governs.
6. High poverty aid: DPI page still shows $16,830,000 for 2021-22 and 2022-23 and describes the program; the appropriation is now zero (A25, A27).
7. Special education: Act 15 estimated 42 and 45 percent; actual 2025-26 final 38.39 percent, 2026-27 interim 39 percent (A10, A29, A30). High-cost: estimated 50 percent, actual 31.02 percent in 2025-26 (A10, A31).
8. The Governor's 2023 cover letter refers to a continuing "two-thirds funding commitment" (page 55 of the file, in the signing letter); the statutory commitment was repealed in 2003 (A24).

---

# Wisconsin source packet, part B (taxes, choice, charter, history, other money)

Gathered 2026-12-28. Quotes are copied from the saved texts in source-text/. Act PDF text does not keep strikethrough or underscore, so a quoted amendment can show deleted and inserted words together; read the PDF before relying on such a passage. For items quoted from another part's file, the File line names it.

## 1. Constitution

### B1. Wisconsin Constitution, art. VIII s. 1 and art. X ss. 2 to 4

- Type: statute
- Issuing body: Wisconsin Legislative Reference Bureau (official copy)
- Date: Published December 4, 2026; last amended at the November 2026 election
- URL: https://docs.legis.wisconsin.gov/constitution/wi.pdf (accessed 2026-12-28)
- Pinpoint: Art. VIII s. 1; art. X ss. 2, 3, 4
- File: b-constitution.txt

The 1848 wording of art. X s. 3 is not shown in this copy. The April 1972 amendment is shown only as the bracketed note and the joint resolution line quoted below.

**Fact:** Art. VIII s. 1, uniform taxation and its exceptions (headnote and amendment brackets included as printed).

> The rule of taxa- tion shall be uniform but the legislature may empower cities, villages or towns to collect and return taxes on real estate lo- cated therein by optional methods. Taxes shall be levied upon such property with such classifications as to forests and miner- als including or separate or severed from the land, as the legisla- ture shall prescribe. Taxation of agricultural land and undevel- oped land, both as defined by law, need not be uniform with the taxation of each other nor with the taxation of other real prop- erty. Taxation of merchants’ stock-in-trade, manufacturers’ ma- terials and finished products, and livestock need not be uniform with the taxation of real property and other personal property, but the taxation of all such merchants’ stock-in-trade, manufac- turers’ materials and finished products and livestock shall be uniform, except that the legislature may provide that the value thereof shall be determined on an average basis. Taxes may also be imposed on incomes, privileges and occupations, which taxes may be graduated and progressive, and reasonable exemp- tions may be provided.

**Fact:** Art. X s. 2, school fund (as far as the statement of its use).

> School fund created; income applied. SECTION 2. [As amended Nov. 1982] The proceeds of all lands that have been or hereafter may be granted by the United States to this state for educational purposes (except the lands heretofore granted for the purposes of a university) and all moneys and the clear pro- ceeds of all property that may accrue to the state by forfeiture or escheat; and the clear proceeds of all fines collected in the sev- eral counties for any breach of the penal laws, and all moneys arising from any grant to the state where the purposes of such grant are not specified, and the 500,000 acres of land to which the state is entitled by the provisions of an act of congress, enti- tled “An act to appropriate the proceeds of the sales of the pub- lic lands and to grant pre-emption rights,” approved September 4, 1841; and also the 5 percent of the net proceeds of the public lands to which the state shall become entitled on admission into the union (if congress shall consent to such appropriation of the 2 grants last mentioned) shall be set apart as a separate fund to be called “the school fund,” the interest of which and all other revenues derived from the school lands shall be exclusively ap- plied to the following objects, to wit: (1) To the support and maintenance of common schools, in each school district, and the purchase of suitable libraries and apparatus therefor.

**Fact:** Art. X s. 3, uniform district schools, with the April 1972 amendment note.

> [As amended April 1972] The legis- lature shall provide by law for the establishment of district schools, which shall be as nearly uniform as practicable; and such schools shall be free and without charge for tuition to all children between the ages of 4 and 20 years; and no sectarian instruction shall be allowed therein; but the legislature by law may, for the purpose of religious instruction outside the district schools, authorize the release of students during regular school hours. [1969 J.R. 37, 1971 J.R. 28, vote April 1972]

**Fact:** Art. X s. 4, local school tax.

> Each town and city shall be required to raise by tax, annually, for the support of common schools therein, a sum not less than one-half the amount re- ceived by such town or city respectively for school purposes from the income of the school fund.

## 2. School property tax and credits

### B2. Wis. Stat. ss. 121.004(2) and 121.06(1), equalized valuation

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf (accessed 2026-12-28)
- Pinpoint: ss. 121.004(2), 121.06(1)
- File: stat-ch121.txt

**Fact:** Definition of equalized valuation; tax incremental district value above the base is excluded.

> EQUALIZED VALUATION. The “equalized valuation” of a school district is the full value of the taxable property of the terri- tory in the school district as certified for the prior year under s. 121.06 (2), excluding value adjustments made under s. 70.57 (1) resulting from appeals made under s. 70.995. The “equalized valuation” of any taxable property in a tax incremental district shall not exceed its equalized value determined for the purpose of obtaining the tax incremental base of that district under s. 66.1105.

**Fact:** The Department of Revenue certifies it annually by October 1.

> Annually on or before October 1, the full value of the taxable property in each part of each city, village and town in each school district shall be determined by the department of revenue

### B3. Wis. Stat. ch. 70, state equalized valuation

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/70.pdf (accessed 2026-12-28)
- Pinpoint: s. 70.57(1)(a)
- File: b-stat-ch70.txt

**Fact:** The Department of Revenue values all taxable property before August 15.

> (1) (a) The department of revenue before August 15 of each year shall complete the valuation of the prop- erty of each county and taxation district of the state. From all the sources of information accessible to it the department shall deter- mine and assess by class the value of all property subject to gen- eral property taxation in each county and taxation district. If the department is satisfied that the assessment by a county assessor under s. 70.99 is at full value, it may adopt that value as the state’s full value.

### B4. Wis. Stat. ch. 120, tax levy by common and union high school districts

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/120.pdf (accessed 2026-12-28)
- Pinpoint: ss. 120.10(8), 120.12(3)(a), 120.17(8)(a)
- File: b-stat-ch120.txt

Union high school areas: the K-8 district and the union high school district each certify their own levy on the territory they cover. That is an inference from ch. 120 and the Department of Revenue certification in B10; no quoted sentence says it in those words.

**Fact:** The annual meeting votes the operations tax.

> (8) TAX FOR OPERATION. Vote a tax for the operation of the schools of the school district.

**Fact:** The school board sets it by November 1 if the meeting does not.

> (3) TAX FOR OPERATION AND MAINTENANCE. (a) Annually on or before November 1, determine the amount necessary to be raised to operate and maintain the schools of the school district and public library facilities operated by the school district under s. 43.52, if the annual meeting has not voted a tax sufficient for such purposes for the school year. Annually on or before Novem- ber 10, the school district clerk shall certify the appropriate amount so determined to each appropriate municipal clerk who shall assess the amount certified and enter it on the tax rolls as other school district taxes are assessed and entered.

**Fact:** The district clerk apportions taxes among municipalities by the territory in each.

> trict a certified statement showing that proportion of the amount of taxes voted and not before reported, and that proportion of the amount of tax to be collected in such year, if any, for the annual payment of any loan to be assessed on that part of the school dis- trict territory lying within the municipality. Such proportion

### B5. DPI, Property Value (equalized and assessed; which year's value is used)

- Type: agency document
- Issuing body: Wisconsin Department of Public Instruction (DPI)
- Date: Undated web page
- URL: https://dpi.wi.gov/sfs/finances/property-valuation (accessed 2026-12-28)
- Pinpoint: Property Value overview
- File: b-dpi-sfs_finances_property-valuation.txt

**Fact:** Equalized value is set by the Department of Revenue (DOR).

> Equalized valuation results when the Department of Revenue (DOR) applies an adjustment factor to the assessed value. The adjustment factor incorporates, among other elements, actual property sales in the municipality during the past year and is meant to ensure each type of property has comparable value regardless of local assessment practices.

**Fact:** October values apportion levies; May values feed the next aid year.

> The October 1 Tax Apportionment Value Certification is used to apportion levies and determine municipal tax bills. After October 1, DOR may refine this same set of numbers until a "final" version is issued the following May (almost 1 1/2 years after the original assessment). This final version is known as the School Aid Value Certification and will be used in the FOLLOWING year's Equalization Aid formula.

### B6. DPI, Equalized School District Levy Rates (definition)

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/sfs/statistical/basic-facts/district-tax-levy-rates (accessed 2026-12-28)
- Pinpoint: Introduction
- File: b-dpi-levy-rates.txt

**Fact:** Levy types and the equalized rate, TIF excluded.

> School district property taxes include levies for general operations, debt service, capital expansion and community services. Property values are equalized to reflect market value rather than local assessed value. The equalized levy rate is the total property tax levy divided by the current year equalized property value with tax incremental financing (TIF) values excluded. Levy rates are shown in "mills" or property tax dollars levied per $1,000 of equalized property value.

### B7. DPI, Fund Information overview and Fund 80

- Type: agency document
- Issuing body: DPI
- Date: Undated web pages
- URL: https://dpi.wi.gov/sfs/finances/fund-info/overview (accessed 2026-12-28)
- Pinpoint: Fund list
- File: b-dpi-sfs_finances_fund-info_overview.txt

**Fact:** General fund (10).

> Instructional Funds (Funds 10, 21, 23, 27, 29, 91, 93 and 99) Instructional funds are funds where elementary and secondary instruction (i.e. K - 12) activities (100 000 function series), pupil support activities (210 000 function series) or instructional staff support (220 000 function series) are recorded.

**Fact:** Debt service funds 38 and 39.

> Debt Service Funds (Funds 38 and 39) These funds are used for recording transactions related to repayment of the following general obligation debt: promissory notes (issued per statute 67.12(12)), bonds, state trust fund loans and TEACH loans. Also included in these funds are transactions pertaining to land contract payments and refinancing of debt issues and other district obligations as

**Fact:** Capital projects funds, including Fund 41.

> Capital Projects Funds (Funds 41, 44, 45, 46, 48 and 49) These funds are used to account for the acquisition or construction of capital facilities financed through the use of bonds, promissory notes issued per statute 67.12(12), state trust fund loans, land contracts, an expansion fund tax levy established per statute 120.10(10m) or projects funded with a TIF capital improvement levy (Kenosha School District only).

### B8. DPI, Community Service (Fund 80)

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/sfs/finances/fund-info/community-service/fund-80 (accessed 2026-12-28)
- Pinpoint: Levy paragraph and note
- File: b-dpi-sfs_finances_fund-info_community-service_fund-80.txt

Conflict check: part A's LFB paper 29 describes Fund 80 as outside revenue limits.

**Fact:** Separate levy.

> The district may adopt a separate tax levy for this Fund.

**Fact:** No levy limit on Fund 80.

> The Fund 80 levy no longer has a levy limit. The limit on Fund 80 levy expired as of June 30, 2015.

### B9. LFB memo, Property Tax Estimates Under 2025 Wisconsin Act 15

- Type: agency document
- Issuing body: Legislative Fiscal Bureau (LFB)
- Date: July 31, 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2025_27_biennial_budget/283_property_tax_estimates_under_2025_act_15_7_31_25 (accessed 2026-12-28)
- Pinpoint: School district levy table and notes
- File: b-act15-proptax.txt

Stage: estimates made July 2025, not actual levies.

**Fact:** Statewide school district levies, estimates in millions (2025(26) and 2026(27) were projections).

> School Districts 5,774.9 6,102.0 6,554.0 7,001.0 Technical College Districts 499.4 516.0 524.4 538.1 Tax Increment Districts 677.4 701.0 736.4 768.2 Special

**Fact:** Act 15 personal property aid and school levies.

> personal property aid payment must be considered revenue for the purposes of calculating the limit. This modification will decrease school district levies by an estimated $57.4 million annually

### B10. DPI/DOR, Fall School District Certification of 2026 Values - Tax Apportionment

- Type: agency document
- Issuing body: Wisconsin Department of Revenue, posted by DPI
- Date: September 30, 2026
- URL: https://dpi.wi.gov/media/56078/download?inline= (accessed 2026-12-28)
- Pinpoint: Report LGSCEV307WI: pp. 3, 87, 287, 289
- File: b-dpi-fall2026-values.txt

The text extraction lists columns one under another; municipality types (T town, V village) and names are in matching order within each block.

**Fact:** Report title.

> Fall School District Certification of 2026 Values - Tax Apportionment With Exempt Computers

**Fact:** Waterford Union High: seven municipalities.

> 0309 Waterford Union High 1357 T Dover 1359 1362 1360 1366 1369 1820 T T V V V V Norway Waterford Raymond Rochester Waterford Vernon Waterford Union High Total 7 Taxation Districts

**Fact:** Waterford Graded J1: five municipalities.

> Waterford Graded J 1 (V) Dover T T V V Norway Waterford Rochester Waterford Waterford Graded J 1 (V) Total 5 Taxation Districts

**Fact:** Gibraltar Area: seven municipalities.

> 0106 Gibraltar Area Reg 0442 T 0445 0448 0450 0456 0457 0459 T T T V V V Baileys Harbor Egg Harbor Gibraltar Liberty Grove Egg Harbor Ephraim Sister Bay Gibraltar Area Total 7 Taxation Districts

**Fact:** Butternut: four municipalities.

> 0019 Butternut Reg 0022 T 0024 0035 1344 T V T Butternut Total 4 Taxation Districts

### B11. Wis. Stat. ss. 79.10, 79.11, 79.14 and 79.15, school levy tax credit and first dollar credit

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/79.pdf (accessed 2026-12-28)
- Pinpoint: ss. 79.10(1)(b), (1)(e), (4), (5m), (7m); 79.14; 79.15
- File: b-stat-ch79.txt

**Fact:** Levy credit goes to municipalities by share of school levies (s. 79.10(4)).

> distributed to municipalities in proportion to their share of the sum of average school tax levies

**Fact:** Appropriation amount (s. 79.14).

> Beginning in fiscal year 2024-25, the appropri- ation under s. 20.835 (3) (b), for the payments under s. 79.10 (4), is $1,275,000,000.

**Fact:** First dollar credit amount (s. 79.15).

> $150,000,000 in 2011 and in each year thereafter

**Fact:** Payment dates and split from 2024-25 on (s. 79.10(7m)).

> 2024-25 fiscal year, on the first Monday in May 2025, the depart- ment of administration shall distribute $335,000,000, related to the 2024 property tax levies. In each fiscal year thereafter, on the 4th Monday in July, the department of administration shall dis- tribute $940,000,000 related to the property tax levies of the cal- endar year immediately preceding the distribution. In each fiscal year thereafter, on the first Monday in May, the department of ad- ministration shall distribute $335,000,000 related to the property

### B12. Wis. Stat. s. 20.835(3)(b) appropriation schedule, levy and first dollar credits

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/20.pdf (accessed 2026-12-28)
- Pinpoint: s. 20.005 schedule line 20.835(3)(b)
- File: b-stat-ch20.txt

**Fact:** 2025-26 and 2026-27 schedule amounts (see Conflicts).

> School levy tax credit and first dollar credit GPR S 1,424,181,500 1,424,181,500

### B13. LFB Informational Paper 27, State Property Tax Credits

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0027_state_property_tax_credits_school_levy_first_dollar_and_lottery_and_gaming_credits_informational_paper_27 (accessed 2026-12-28)
- Pinpoint: Introduction; School Levy Tax Credit; First Dollar Credit
- File: b-lfb27.txt

**Fact:** The credits are paid to municipalities and shown on tax bills.

> Wisconsin currently has three tax credit programs where credits are paid to municipalities and shown on property tax bills: the school levy tax credit, the first dollar credit, and the lottery and gaming tax credit.

**Fact:** How the levy credit is distributed; funding.

> School levy tax credits are distributed based on each municipality's share of statewide levies for school purposes, and are extended to all taxable properties. The credit is apportioned within mu- nicipalities based on each property's assessed value as a percentage of the corresponding munic- ipality's assessed value. Annual funding currently available for the school levy tax credit is $1,275,000,000.

**Fact:** How the first dollar credit is computed; funding.

> The first dollar credit is extended to each taxa- ble parcel of real estate on which improvements are located. First dollar credits are calculated by multiplying the school tax rate for such properties by a statewide fixed amount of value, certified an- nually by the Department of Revenue (DOR). An- nual funding currently available for the credit is $150.0 million.

**Fact:** Not a municipal revenue; bills show school levies net of the credit.

> Since the credit is meant to reduce individual owners' property tax bills and is not to be considered a source of revenue in deter- mining the municipal budget, the notification date has been set at a point after most local govern- ments have established their budgets. Municipalities prepare tax bills after they re- ceive notice of the credit amount. They compute the mill rate reduction produced by the credit and reduce each taxpayer's bill by that amount. In ef- fect, each individual taxpayer in a municipality shares in the tax credits paid to the municipality, based on their share of the municipality's total as- sessed value. On property tax bills, school tax lev- ies are reported net of school levy tax credits. In addition, the tax bill reports the school levy tax credit for the current year in a separate box.

**Fact:** One appropriation funds both.

> The same general fund appropriation funds payments for both the school levy credit and the first dollar credit.

### B14. LFB Informational Paper 30, State Aid to School Districts (credits as state support; two-thirds)

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0030_state_aid_to_school_districts_informational_paper_30 (accessed 2026-12-28)
- Pinpoint: "State Support" discussion, pp. 2-4
- File: a-lfb30.txt

**Fact:** Credits are the third method of state support.

> The third method of state support is through property tax credits. The school levy tax credit and the first dollar credit are paid to municipalities to offset the property tax. The appropriation through which these credits are funded was statutorily included in the definition of state support when the

**Fact:** Gross levy and credits, 2022-23.

> In 2022-23, the state provided $1,090.0 million in school levy and first dollar property tax credits to reduce the gross amount of school property taxes shown in Table 2 ($5,477.1 million) paid by taxpayers

**Fact:** Partial school revenues under the two-thirds commitment.

> categorical school aid appropriations and the school levy tax credit. The denominator, or partial school revenues, was the sum of state school aids and, with certain exceptions, property taxes levied for school districts.

**Fact:** Levy credit statutorily included in state support.

> The school levy tax credit appropriation was statutorily included in the definition of state support when the state moved to two-thirds funding. The first dollar credit, created in 2007 Act 20, is funded through the same appropriation.

### B15. LFB, Comparative Summary of 2025 Wisconsin Act 15, Public Instruction (state support)

- Type: agency document
- Issuing body: LFB
- Date: August 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2025_27_biennial_budget/101_comparative_summary_of_provisions_2025_act_15_august_2025_by_agency/public_instruction.pdf (accessed 2026-12-28)
- Pinpoint: pp. 734-736, Table 1
- File: b-act15-dpi.txt

Stage: enacted appropriations; shares are estimates.

**Fact:** State support share estimates under Act 15.

> Estimated state support under Act 15 would remain at 66.3% in 2025-26 and 64.5% in 2026-27.

**Fact:** Partial school revenues definition.

> historic definition of partial school revenues (the sum of state school aids and property taxes levied for school districts, less community service levies and a portion of the referenda-approved debt levy), the Administration estimates that state support of partial school revenues would increase

### B16. LFB, Comparative Summary of 2025 Wisconsin Act 15, Shared Revenue and Tax Relief (credits)

- Type: agency document
- Issuing body: LFB
- Date: August 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget/2025_27_biennial_budget/101_comparative_summary_of_provisions_2025_act_15_august_2025_by_agency/shared_revenue_and_tax_relief.pdf (accessed 2026-12-28)
- Pinpoint: School levy tax credit and first dollar credit entries
- File: b-act15-srtr.txt

**Fact:** No change to the levy credit appropriation (biennial).

> School Levy Tax Credit 2,550,000,000 2,925,000,000 2,550,000,000 0 0.0 First Dollar Credit 296,456,000 294,029,100

**Fact:** First dollar credit estimates.

> $148,434,000 in 2025-26 and $149,139,100 in 2026-27

**Fact:** Governor's levy credit increase was not enacted.

> Provision not included

### B17. LFB Informational Papers 16 and 17 (equalized value)

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0017_tax_incremental_financing_informational_paper_17 (accessed 2026-12-28)
- Pinpoint: Paper 17, equalized value
- File: b-lfb17.txt

**Fact:** Equalized value defined.

> Equalized value is defined as "the estimated value of all taxable real and personal property in each taxation district, by class of property, as of January 1, and certified by DOR on August 15 of each year."

## 3. Private school choice and special needs scholarship

### B18. Wis. Stat. ch. 119, Milwaukee Parental Choice Program

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/119.pdf (accessed 2026-12-28)
- Pinpoint: s. 119.23(2)(a), (3m), (4)(bg)
- File: b-stat-ch119.txt

**Fact:** Income limit (s. 119.23(2)(a)1.a).

> The pupil is a member of a family that has a total family income that does not exceed an amount equal to 3.0 times the poverty level

**Fact:** Payment rule opening (s. 119.23(4)(bg)3).

> In the 2015-16 school year and in each school year there- after, upon receipt from the pupil’s parent or guardian of proof of the pupil’s enrollment in the private school during a school term, except as provided in subd. 5., the state superintendent shall pay to the private school in which the pupil is enrolled on behalf of 2023-24 Wisconsin Statutes updated through 2025 Wis. Act 247 and through all Supreme Court Orders and Controlled Sub- stances Board Orders filed before and in effect on December 4, 2026. Published and certified under s. 35.18. Changes effective after December 4, 2026, are designated by NOTES. (Published 12-4-26) Updated 2023-24 Wis. Stats. Published and certified under s. 35.18. December 4, 2026. 119.23 FIRST CLASS CITY SCHOOL SYSTEM the pupil’s parent or guardian, from the appropriation under s. 20.255 (2) (fu), an amount equal to the sum of the maximum amount per

### B19. Wis. Stat. ch. 118, choice (s. 118.60), charter (s. 118.40) and open enrollment (s. 118.51)

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/118.pdf (accessed 2026-12-28)
- Pinpoint: ss. 118.60(2), (4), (4d); 118.40(2r), (2x); 118.51(17)
- File: b-stat-ch118.txt

**Fact:** Statewide program: no participation limit from 2026-27 (s. 118.60(2)(be)3).

> 3. Beginning with the 2026-27 school year, there is no limit on the number of pupils who may attend private schools under this section.

**Fact:** Racine (eligible district) income limit (s. 118.60(2)(a)1.a).

> family income that does not exceed an amount equal to 3.0 times the poverty level

**Fact:** Statewide program income limit (s. 118.60(2)(bm)).

> (bm) No pupil who resides in a school district, other than an eligible school district or a 1st class city school district, may at- tend a participating private school under this section unless the pupil is a member of a family that has a total family income that does not exceed an amount equal to 2.2 times the poverty level

**Fact:** Aid decrease for incoming choice pupils (s. 118.60(4d)).

> (4d) (a) In this subsection, “incoming choice pupil” means a pupil who resides in a school district, other than a 1st class city school district, who begins participating in the program under this section in the 2015-16 school year or any school year there- after, and who is enrolled in a private school under this section. (b) 1. Beginning in the 2015-16 school year, subject to s. 121.085 (1), the department shall decrease a school district’s state aid payment under s. 121.08 by an amount calculated as follows: a. Identify the incoming choice pupils residing in the school district for whom a

**Fact:** Independent charter payment (s. 118.40(2r)(e)2p).

> 2p. a. c. Subtract the sum under subd. 2p. b. from the sum under subd. 2p. a. d. Divide the remainder under subd. 2p. c. by the average of the number of pupils enrolled statewide in the 3 previous school years. In this subd. 2p. d., “number of pupils enrolled” has the meaning given in s. 121.90 (1) (intro.) and includes 40 percent of the summer enrollment. 3m. The department shall pay 25 percent of the total amount in September, 25 percent in December, 25 percent in February, and 25 percent in June. The department shall send the check to the operator of the charter school. The department shall include the entire amount under par. (fm) 1. in the December installment, but the payment shall be

**Fact:** Aid decrease for independent charter pupils (s. 118.40(2r)(g)).

> (g) 1. Beginning in the 2016-17 school year, subject to s. 121.085 (1), the department shall decrease a school district’s GENERAL SCHOOL OPERATIONS 118.40 state aid payment under s. 121.08 by an amount calculated as follows: a. Determine the number of pupils residing in the school dis- trict for whom a payment is made under par. (e) to an operator of a charter school established under contract with an entity under par. (b) 1. e. to h. in that school year. b. Multiply the number of pupils under subd. 1. a. by the per pupil amount calculated under par. (e) 2p. for that school year. bf. Identify

**Fact:** Open enrollment disability transfer amount (s. 118.51(17)).

> if a nonresident school board submitted a financial statement for a child with a disability under sub. (12) (a) in the previous school year, the per pupil transfer amount for that child is the amount shown on the fi- nancial statement for that child for the previous school year, up to $30,000. (bm) 1. Beginning in the 2019-20 school year, the department shall determine all of the following for

### B20. Wis. Stat. ch. 115, Special Needs Scholarship Program

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/115.pdf (accessed 2026-12-28)
- Pinpoint: s. 115.7915(2), (4m)
- File: b-stat-ch115.txt

**Fact:** Payment amount and indexing (s. 115.7915(4m)(a)).

> (4m) SCHOLARSHIP PAYMENTS; STATE AID REDUCTION. (a) Subject to par. (c), from the appropriation under s. 20.255 (2) (az), the department shall pay the private school a child attends under the scholarship program under this section, on behalf of a child’s parent or guardian, the following amount: 1. In the 2016-17 school year, $12,000.

**Fact:** State aid to the district of residence is reduced (s. 115.7915(4m)(f)).

> (f) 1. Beginning in the 2016-17 school year, subject to s. 121.085 (1), the department shall decrease a school district’s state aid payment under s. 121.08 by an amount calculated as follows: a. Determine the sum of the amount paid for each child resid- ing in the school district for whom a payment is made under par. (a) in that school year. c. Determine the number of pupils residing in the school dis- trict for whom a payment is made under par. (e) in that school year. d. Multiply the number

### B21. Wis. Stat. ss. 121.07(2), 121.08(4), 121.137, 121.91(4)(n) (membership, Milwaukee reduction, choice exemption)

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf (accessed 2026-12-28)
- Pinpoint: ss. 121.07(2), 121.08(4)(b), 121.137(2)-(3), 121.91(4)(n)
- File: stat-ch121.txt

**Fact:** Incoming choice pupils are counted in membership for general aid (s. 121.07(2)).

> (b) The number of pupils residing in the school district in the previous school year who were incoming choice pupils, as de- fined in s. 118.60 (4d) (a), and for whom a payment was made un- der s. 118.60 (4) (bg) in the previous school year.

**Fact:** Milwaukee reduction: subd. 1 ended after 2024-25 (s. 121.08(4)(b)1).

> does not apply after the 2024-25 school year

**Fact:** Subd. 2 still states a 6.6 percent reduction (see Conflicts).

> 2. Multiply the amounts paid under s. 119.23 (4) and (4m) in the 2009-10 school year by 3.4 percent, and multiply the amounts paid under s. 119.23 (4) and (4m) in the 2010-11 school year and in each school year thereafter by 6.6 percent.

**Fact:** Revenue limit increase for choice and scholarship aid reductions (s. 121.91(4)(n)).

> (n) 1. The limit otherwise applicable to a school district un- der sub. (2m) in any school year is increased by an amount equal to the amount determined for that school district under ss. 115.7915 (4m) (f) and 118.60 (4d) (b) 1. 2. Any additional revenue received by a school district under this paragraph shall not be included in the base for determining the school district’s limit under sub. (2m) for the following school year. (o) 1. Except as provided in subd. 1m., if a school board adopts a resolution to do so, the limit otherwise applicable to a school district under sub. (2m) in any

### B22. LFB Informational Paper 31, Private School Choice and Special Needs Scholarship Programs

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0031_private_school_choice_and_special_needs_scholarship_programs_informational_paper_31 (accessed 2026-12-28)
- Pinpoint: Historical overview; Program funding
- File: b-lfb31.txt

**Fact:** Milwaukee reduction phased out, ended 2024-25.

> The aid reduction was phased out over a 12-year period and ended in 2024-25, so that the program is fully state funded beginning in 2024-25.

**Fact:** Racine and statewide: revenue limit adjustment offsets the aid reduction; pupils counted in membership.

> To make up for the aid reduction for pupils who first participated in the Racine or statewide program in 2015-16 or later, school districts re- ceive a revenue limit adjustment for each pupil in the current year equal to the aid reduction. If a school district chooses to levy to the maximum, its total resources are unaffected by the choice aid re- duction, because it replaced the aid reduction with local levy. School districts also include these pu- pils in their pupil count for membership in calculating state general aid in the following aid year.

### B23. DPI, 2026-27 Education Options Funding Table (July 10, 2026)

- Type: agency document
- Issuing body: DPI
- Date: July 10, 2026
- URL: https://dpi.wi.gov/media/55216/download?inline= (accessed 2026-12-28)
- Pinpoint: Whole table and notes
- File: b-dpi-options2627.txt

**Fact:** 2026-27 payment amounts and aid and levy treatment (whole table as extracted, first part).

> 2026-27 Full Time Equivalent (FTE) Payment | State/Local Funding Sources | Counted in Resident District’s State Aid | Counted in Resident District’s Revenue Limit | Nonrecurring Revenue Limit Exemption | Other | Milwaukee Parental Choice Program (MPCP) | $11,305 K-8 $13,799 9-12 | 100% GPR general fund | No | No | No | The partial reduction to MPS state general aid to fund the MPCP ended in the 2024-25 school year. | Racine Parental Choice Program (RPCP) | $11,305 K-8 $13,799 9-12 | 100% GPR (for students participating prior to 15-16) | No | No | No | | RPCP | $11,305 K-8 $13,799 9-12 | Aid transfer equal to voucher payment from Racine (for students first participating in 15-16) | Yes | No | Yes, equal to state aid deduction | One-year delay for state aids membership | Wisconsin Parental Choice Program (WPCP) | $11,305 K-8 $13,799 9-12 | 100% GPR (for students participating prior to 15-16) | No | No | No | | WPCP | $11,305 K-8 $13,799 9-12 | Aid transfer equal to voucher payment from resident school districts (for students first participating in 15-16) | Yes | No | Yes, equal to state aid deduction | One-year delay for state aids membership | Continued on next page. Program | 2026-27 Full Time Equivalent (FTE) Payment | State/Local Funding Sources | Counted in Resident District’s State Aid | Counted in Resident District’s Revenue Limit | Nonrecurring Revenue Limit Exemption | Other | Special Needs Scholarship Program (SNSP) | $16,477 K-12 (full scholarship) $11,305 K-8 (partial scholarship) $13,799 9-12 (partial scholarship) or | Aid transfer equal to SNSP payment from resident school district Partial scholarship payments are made for pupils who were counted as an SNSP pupil in a prior school year and were subsequently determined to no longer have a disability in any previous school year while participating in the SNSP. | Yes | No | Yes, equal to state aid deduction | One-year delay for state aids membership 2016-17: counted in district’s revenue limit FTE and no

**Fact:** Milwaukee reduction ended.

> ended in the 2024-25 school year

### B24. DPI, Private school voucher finance (aid and revenue limit effect)

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/sfs/finances/private-school-vouchers (accessed 2026-12-28)
- Pinpoint: WPCP/RPCP funding; legacy and new independent charter funding
- File: b-dpi-voucher-finance.txt

**Fact:** No statewide enrollment limit from 2026-27.

> Beginning in 2026-27, no student enrollment limit would apply.

**Fact:** Funding rules page.

> Private School Choice Programs, Special Needs Scholarship Program and Independent Charter Schools School Finance Resources Funding Comparison Resources - These resources provide information about how different education options and programs are funded. 2026-27 Parental Choice Options 2025-26 Parental Choice Options 2024-25 Parental Choice Options Fiscal Impacts - The sheets below provide projected impacts based on unaudited 3rd Friday in September count data. Final impacts are based on audited 3rd Friday in September and 2nd Friday in January data. 2026-27 Voucher ImpactsWisconsin Parental Choice Program (WPCP) and Racine Parental Choice Program (RPCP) Impacts and Total FTE Special Needs Scholarship Program (SNSP) Impacts 2026-27 New Independent Charter Schools Impacts For information on the longitudinal fiscal impacts of these programs, please visit this link. Bureau of Education Options Resources Private School Choice Programs Data and ReportsWPCP Enrollment and Payment History Milwaukee Parental Choice Program (MPCP) Enrollment and Payment History RPCP Enrollment and Payment History SNSP Data and Reports Independent Charter Schools-Membership Information & Historical Data

### B25. DPI, Choice payment amounts FAQ

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/parental-education-options/choice-programs/payment-amounts-frequently-asked-questions (accessed 2026-12-28)
- Pinpoint: Payment table
- File: b-dpi-choice-programs_payment-amounts-frequently-asked-questions.txt

**Fact:** 2025-26 and 2026-27 per pupil payments.

> K4 | $6,526.20 | $6,783.00 | 5-year-old kindergarten (0.5 FTE) Less than full-time but at least 437 hours a school year | $5,438.50 | $5,652.50 | 5-year-old kindergarten (0.6 FTE) 3 full days of instruction each week | $6,526.20 | $6,783.00 | 5-year-old kindergarten (0.8 FTE) 4 full days of instruction each week | $8,701.60 | $9,044.00 | 5-year-old kindergarten (1.0 FTE) 5 full days of instruction each week | $10,877.00 | $11,305.00 | Grades 1-8 (1.0 FTE) | $10,877.00 | $11,305.00 | Grades 9-12 (1.0 FTE) | $13,371.00 | $13,799.00 | The Choice program payment amounts for the 2027-28 school

### B26. DPI, Choice student applications (2026-27 income limits)

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/parental-education-options/choice-programs/student-applications (accessed 2026-12-28)
- Pinpoint: Income limit table
- File: b-dpi-choice-programs_student-applications.txt

The bare figures are quoted because the table extracts one cell per line; column assignment (family of 4: MPCP/RPCP $96,450, WPCP $70,730; family of 1: $46,950 and $34,430; married reduced by $7,000) was read from the saved page.

**Fact:** Family income limits for 2026-27 (table as extracted).

> $46,950

**Fact:** Milwaukee and Racine, family of four.

> $96,450

**Fact:** Statewide program, family of four.

> $70,730

### B27. DPI, Milwaukee Parental Choice Program facts and figures, 2026-27

- Type: agency document
- Issuing body: DPI
- Date: October 2026 (unaudited)
- URL: https://dpi.wi.gov/media/56106/download?inline= (accessed 2026-12-28)
- Pinpoint: Participation and cost
- File: b-dpi-facts-56106.txt

Stage: unaudited estimates.

**Fact:** 2026-27 schools and enrollment.

> private schools participating in the MPCP, with a total enrollment of 30,091 students or 29,358.1 FTE in the program. The 2026-27 MPCP state aid payment for a student enrolled full-time in the MPCP in grade kindergarten through eight is $11,305 and

**Fact:** 2026-27 estimated cost.

> estimated to cost $351,542,680 in 2026-27. The program is fully funded by state general purpose revenue (GPR). The table below shows the MPCP enrollment by grade level. The number of students listed

### B28. DPI, Racine Parental Choice Program facts and figures, 2026-27

- Type: agency document
- Issuing body: DPI
- Date: October 2026 (unaudited)
- URL: https://dpi.wi.gov/media/56103/download?inline= (accessed 2026-12-28)
- Pinpoint: Participation and cost
- File: b-dpi-facts-56103.txt

Stage: unaudited estimates.

**Fact:** 2026-27 schools and enrollment.

> private schools participating in the RPCP, with a total enrollment of 4,029 students or 3,938.3 FTE in the program. The 2026-27 RPCP state aid payment for a student enrolled full-time in the RPCP in grade kindergarten through eight is $11,305 and

**Fact:** 2026-27 estimated cost.

> estimated to cost $47,200,000 in 2026-27. Act 55 (Wisconsin 2015-17 Biennial Budget) changed the manner in which the RPCP is funded. Students that participated in the program prior to the 2015-16

### B29. DPI, Wisconsin (statewide) Parental Choice Program facts and figures, 2026-27

- Type: agency document
- Issuing body: DPI
- Date: October 2026 (unaudited)
- URL: https://dpi.wi.gov/media/56111/download?inline= (accessed 2026-12-28)
- Pinpoint: Participation and cost
- File: b-dpi-facts-56111.txt

Stage: unaudited estimates.

**Fact:** 2026-27 schools and enrollment.

> private schools participating in the WPCP, with a total enrollment of 25,338 students or 24,727.8 FTE in the program. The 2026-27 WPCP state aid payment for a student enrolled full-time in the WPCP in grade kindergarten through eight is $11,305 and

**Fact:** 2026-27 estimated cost.

> estimated to cost $293,400,000 in 2026-27. Act 55 (Wisconsin 2015-17 Biennial Budget) changed the manner in which the WPCP is funded. Students that participated in the program prior to the 2015-16

### B30. DPI, WPCP historical data (enrollment limits)

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/parental-education-options/choice-programs/data/wpcp-historical (accessed 2026-12-28)
- Pinpoint: WPCP Prior School Year Enrollment Limits
- File: b-dpi-wpcp-historical.txt

**Fact:** Limits ended.

> The enrollment limits under state law for students participating in the WPCP ended in the 2025-26 school year. Starting with the 2026-27 school year, there are no longer any limits under state law on the number of students that may participate in the WPCP, and students with an eligible application may participate in the WPCP as long as there is space available at the private school.

### B31. DPI, Special Needs Scholarship payments

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/parental-education-options/special-needs-scholarship/payments (accessed 2026-12-28)
- Pinpoint: Payment amounts
- File: b-dpi-special-needs-scholarship_payments.txt

**Fact:** Full scholarship amount, 2025-26 and 2026-27.

> $16,049 | $16,477 | 3. What is an actual cost payment and how does a school receive an actual cost payment for a SNSP

District deductions and FTE totals for 2026-27 are in part D's files (d-choice27.txt, d-snsp27.txt, d-ics27.txt; DPI media 56164, 56165, 56166). Computed there, not quoted here: WPCP and RPCP aid deduction total $338,256,909.60; special needs scholarship deduction $60,272,247.20; new independent charter deduction $40,255,208.42.

## 4. Charter schools and open enrollment

### B32. LFB Informational Paper 33, Charter Schools

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0033_charter_schools_informational_paper_33 (accessed 2026-12-28)
- Pinpoint: Independent charter schools; funding
- File: b-lfb33.txt

**Fact:** Independent charters are authorized by listed entities; funding depends on the authorizer.

> Statutes also allow certain entities to con- tract to operate a charter school. Table 1 shows the entities that are allowed to authorize independent charter schools and the budget act in which the en- tity was granted that authority. As described in a subsequent section, the method by which a partic- ular independent charter school is funded depends in part on the authorizing entity.

**Fact:** Legacy authorizers: aid reduction, not offset by revenue limit, until 2021-22.

> Prior to the 2021-23 budget act, DPI was required by law to proportionally reduce the 10 general school aid for which each school district was eligible by an amount totaling the estimated payments for schools chartered by legacy authorizers who had that authority prior to 2015 Act 55 (UW-Milwaukee, the City of Milwaukee, and UW-Parkside). A school district's revenue limit calculation was not affected by the aid reduction for independent charter schools established by these legacy authorizers. Thus, a school district could increase its property tax levy to offset this aid reduction.

**Fact:** Legacy reduction deleted.

> The general school aid reduction associated with these legacy authorizers was deleted in the 2021-23 budget act, beginning in the 2021-22 school year.

### B33. DPI, Independent Charter Schools page

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/parental-education-options/charter-schools/independent (accessed 2026-12-28)
- Pinpoint: Payment; authorizers; legacy and new
- File: b-dpi-charter-schools_independent.txt

**Fact:** 2026-27 payment.

> $12,797

**Fact:** Legacy and new authorizer treatment.

> legacy or new independent charter schools. Legacy independent charter schools are schools that are chartered by authorizers who had the authority prior to 2015 Act 55 (UW-Milwaukee, the City of Milwaukee, UW-Parkside, and the Milwaukee Area Technical College), and new independent charter schools are those chartered by an authorizer who received authority to authorize in or after 2015 Act 55 (Waukesha County Executive, College of Menominee Nation, Lac Courte Oreilles Ojibwe University, Office of Educational Opportunity, any UW Chancellor (other than UW-Milwaukee and UW-Parkside), and any

### B34. DPI, 2026-27 Independent Charter School headcount and FTE

- Type: agency document
- Issuing body: DPI
- Date: 2026-27 (projected membership)
- URL: https://dpi.wi.gov/media/56185/download?inline= (accessed 2026-12-28)
- Pinpoint: Totals row
- File: b-dpi-ics-count2627.txt

**Fact:** Payment per FTE.

> Payment Per FTE = $12,797

**Fact:** Totals row (summer headcount, third Friday headcount, FTE).

> Totals | 2153 | 16730 | 16272.8

### B35. LFB Informational Paper 32, Open Enrollment (history of transfer amounts)

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0032_open_enrollment_program_informational_paper_32 (accessed 2026-12-28)
- Pinpoint: Table 1
- File: b-lfb32.txt

The 2026-27 amounts ($11,030; disability $14,882 or actual cost up to $30,000) are in B23.

**Fact:** 2024-25 transfer amount (regular/disability).

> 2024-25 8,962/13,814

## 5. Referendums and debt

### B36. Wis. Stat. s. 121.91(3), referendum to exceed revenue limit

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf (accessed 2026-12-28)
- Pinpoint: s. 121.91(3)(a)-(c)
- File: stat-ch121.txt

No 2025 act appears in the history note of s. 121.91; the two-per-year rule took effect January 1, 2018 (B38).

**Fact:** Election dates and twice-a-year limit.

> regularly scheduled spring primary or elec- tion or partisan primary or general election, provided such elec- tion is to be held not sooner than 70 days after the filing of the resolution of the school board. A school board may proceed un- der this subdivision and under s. 67.05 (6a) (a) 2. a. no more than 2 times in any calendar year

**Fact:** Natural disaster exception.

> natural disaster, including a fire, that causes the school district’s costs to increase may call a special referendum to be held within the 6-month period immediately following the natural disaster, provided the special referendum is to be held not sooner than 70 days after the filing of the

### B37. Wis. Stat. ch. 67, municipal borrowing limits and school referendum

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/67.pdf (accessed 2026-12-28)
- Pinpoint: ss. 67.03(1)(a), 67.05(6a)
- File: b-stat-ch67.txt

**Fact:** Debt limit 5 percent, and 10 percent for K-12 districts eligible for aid (s. 67.03(1)(a)).

> 67.03 Grant of power to borrow; general limitations of indebtedness. (1) (a) Except as provided in s. 67.01 (9), mu- nicipalities may borrow money and issue municipal obligations therefor only for the purposes and by the procedure specified in this chapter. The aggregate amount of indebtedness, including existing indebtedness, of any municipality shall not exceed 5 per- cent of the value of the taxable property located in the municipal- ity as equalized for state purposes except that the aggregate amount of indebtedness of any school district that offers no less than grades 1 to 12 and that at the time of incurring the debt is el- igible to receive state aid under s. 121.08 shall not exceed 10 per- cent of the equalized value of the taxable property located in the school district. (b) Any school district about to incur indebtedness may apply to the state superintendent of public

**Fact:** Borrowing above $1,000,000 or the computed amount requires referendum (s. 67.05(6a)(b)).

> $1,000,000 or an amount determined as fol- lows, whichever is less: 1. Divide the full value of all taxable property in all school districts operating a high school, as determined under s. 121.06 (1), by the total membership, as defined in s. 121.004 (5), of all school districts. 2. Multiply the quotient under subd. 1. by 0.015. 3. Multiply the product under subd. 2. by the school district membership, as defined in s. 121.004 (5). (bg) For a school district from which territory is detached to

### B38. DPI, Referenda information

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/sfs/reporting/safr/referenda-info (accessed 2026-12-28)
- Pinpoint: Referenda limitations; low revenue ceiling
- File: b-dpi-referenda-info.txt

**Fact:** Two resolutions per calendar year, spring or fall election days, since January 1, 2018.

> Referenda (operations or to issue debt) Limitations to Exceed Revenue Limits: Wisconsin State Statutes §67.05(6a)(a)2.a. and §121.91(3)(a)1 limit a school board to approving no more than two board resolutions authorizing referendums (operations or to issue debt) to exceed a district’s state imposed revenue limit per calendar year.

### B39. LFB Informational Paper 29, Appendix III referendum counts

- Type: agency document
- Issuing body: LFB
- Date: January 2025 (data through December 2024)
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0029_school_district_revenue_limits_and_referenda_informational_paper_29 (accessed 2026-12-28)
- Pinpoint: Appendix III, Tables 6-8
- File: a-lfb29.txt

**Fact:** Nonrecurring: passed, failed, percent, amounts in millions.

> Table 6: Nonrecurring Referenda Number of Referenda Referenda Amounts ($ in Millions) Passed Failed Percent Passed Passed Failed Percent Passed 2010-11 21 15 58.3% $53.1 $83.0 39.0% 2011-12 16 6 72.7 25.4 23.9 51.5 2012-13 28 12 70.0 95.5 33.6 74.0 2013-14 20 8 71.4 102.5 15.0 87.2 2014-15 47 14 77.0 240.8 32.4 88.1 2015-16 29 5 85.3 171.3 26.4 86.6 2016-17 30 10 75.0 379.1 50.9 88.2 2017-18 27 4 87.1 148.1 9.6 93.9 2018-19 45 7 86.5 255.1 91.0 73.7 2019-20 21 1 95.5 1,157.9 8.0 99.3 2020-21 35 12 74.5 347.6 60.0 85.3 2021-22 36 3 92.3 192.0 15.6 92.5 2022-23 45 29 60.8 507.7 231.8 68.7 2023-24 28 17 62.2 200.4 148.5 57.4 2024-25* 41 19 68.3 414.0 135.5 75.3 Total 469 162 74.3% $4,290.5 $965.2 81.6%

**Fact:** Recurring.

> Table 7: Recurring Referenda Number of Referenda Referenda Amounts ($ in Millions) Passed Failed Percent Passed Passed Failed Percent Passed 2010-11 5 2 71.4% $7.1 $0.8 89.9% 2011-12 2 2 50.0 1.4 1.1 56.0 2012-13 4 4 50.0 4.7 2.6 64.4 2013-14 4 2 66.7 3.3 2.5 56.9 2014-15 8 5 61.5 5.4 2.8 65.9 2015-16 10 3 76.9 11.3 8.9 55.9 2016-17 18 7 72.0 45.1 10.4 81.3 2017-18 5 2 71.4 2.8 3.5 44.4 2018-19 20 1 95.2 36.2 0.6 98.4 2019-20 6 4 60.0 97.2 4.3 95.8 2020-21 14 4 77.8 51.4 13.5 79.2 2021-22 5 3 62.5 9.9 3.6 73.3 2022-23 18 7 72.0 74.4 26.6 73.7 2023-24 12 11 52.2 293.3 47.1 86.2 2024-25* 17 5 77.3 171.4 17.1 90.9 Total 148 62 70.5% $814.9 $145.4 84.9%

**Fact:** Debt.

> Table 8: Debt Referenda Number of Referenda Referenda Amounts ($ in Millions) Passed Failed Percent Passed Passed Failed Percent Passed 2010-11 15 20 42.9% $122.4 $303.8 28.7% 2011-12 20 13 60.6 184.6 151.6 54.9 2012-13 32 22 59.3 377.6 327.5 53.6 2013-14 21 9 70.0 352.6 138.1 71.9 2014-15 41 28 59.4 685.1 421.6 61.9 2015-16 33 13 71.7 579.2 244.0 70.4 2016-17 51 23 68.9 1,274.6 573.0 69.0 2017-18 37 9 80.4 564.8 233.7 70.7 2018-19 61 12 83.6 1,885.6 390.2 82.9 2019-20 25 3 89.3 484.7 22.1 95.6 2020-21 37 20 64.9 1,082.1 636.8 63.0 2021-22 25 10 71.4 676.1 376.4 64.2 2022-23 50 18 73.5 1,768.3 610.2 74.3 2023-24 21 14 60.0 534.2 454.4 54.0 2024-25* 51 7 87.9 2,810.1 730.8 79.4 Total 520 221 70.2% $13,382.0 $5,614.2 70.4%

### B40. DPI 2027-29 budget request, school funding formula

- Type: agency document
- Issuing body: DPI
- Date: 2026 (proposed budget request)
- URL: https://dpi.wi.gov/media/56585/download?inline= (accessed 2026-12-28)
- Pinpoint: Introduction
- File: b-dpi-budget-formula.txt

Stage: advocacy text in a proposed budget. No pass/fail result for 2025 or 2026 elections.

**Fact:** November 2026 referendum count; share of districts.

> In the past nine years, 90% of school districts have had to go to referendum, and in November 2026 alone, voters considered 79 school referendum questions.

### B41. Dane County official canvass page, Madison Metropolitan referendums, November 5, 2024

- Type: agency document
- Issuing body: Dane County Clerk
- Date: November 2024
- URL: https://elections.countyofdane.com/Election-Result/172 (accessed 2026-12-28)
- Pinpoint: MMSD referendum blocks
- File: b-dane-results.txt

The page is headed as an official canvass but also says school district election results are unofficial (see Conflicts). Question text was not on the page.

**Fact:** Operating referendum result (rows as extracted).

> Yes (NON) 69.4% 114,260

**Fact:** No votes.

> 50,390

**Fact:** Debt referendum of $507,000,000.

> 507,000,000) - Official Canvass Candidate Vote Percentage Number of Votes Yes (NON) 71.9% 117,158 No (NON) 28.1% 45,851

### B42. City of Milwaukee official ward results, April 2, 2024

- Type: agency document
- Issuing body: City of Milwaukee Election Commission
- Date: April 2024
- URL: https://city.milwaukee.gov/ImageLibrary/Groups/electionAuthors/Election-Results/2024/2024April2SpringElectionandPresidentialPrimary (accessed 2026-12-28)
- Pinpoint: Ward blocks "Milwaukee Public School District Referendum"
- File: b-mke-city.txt

Computed by me by summing the 354 ward blocks: Yes 41,589, No 39,866. That total is not printed in the document.

**Fact:** Heading of the report.

> OFFICIAL RESULTS

**Fact:** Contest name.

> Milwaukee Public School District Referendum

### B43. Milwaukee County summary results, April 2, 2024

- Type: agency document
- Issuing body: Milwaukee County Election Commission
- Date: April 2024 (unofficial)
- URL: https://county.milwaukee.gov/files/county/county-clerk/Election-Commission/ElectionResultsCopy-1/2024/4-2-24-Spring-Election--Presidential-Preference--Summary.pdf (accessed 2026-12-28)
- Pinpoint: p. 23
- File: b-mke-summary.txt

Stage: unofficial summary.

**Fact:** Yes.

> Yes 41,586 51.06%

**Fact:** No.

> No 39,866 48.94%

### B44. DPI 2026-27 Prepopulated Revenue Limit Worksheet (referendum amounts and district figures)

- Type: agency document
- Issuing body: DPI
- Date: Data as of November 25, 2026
- URL: https://dpi.wi.gov/sfs/limits/overview (accessed 2026-12-28)
- Pinpoint: Rows for 413, 840, 2114, 3269, 3619, 6083, 6113
- File: d-revlim27.txt

Part D gathered this file; see part D for its exact download URL.

**Fact:** Butternut: $500,000 nonrecurring.

> Butternut (840): 2025-26 general aid 732,233; 2025-26 computer aid 162; 2025-26 personal property aid 3,180; 2025-26 Fund 10 levy 915,340; 2025-26 Fund 38 levy 0; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 65,762; 2023 membership 139; 2024 membership 137; 2025 membership 126; 2026 membership 115; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 0; recurring referendum 0; nonrecurring referendum 500,000

**Fact:** Waterford Graded: $3,000,000 nonrecurring.

> Waterford Graded (6113): 2025-26 general aid 9,350,345; 2025-26 computer aid 23,020; 2025-26 personal property aid 56,743; 2025-26 Fund 10 levy 10,409,370; 2025-26 Fund 38 levy 59,096; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 3,519,535; 2023 membership 1,363; 2024 membership 1,369; 2025 membership 1,303; 2026 membership 1,293; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 67,729; recurring referendum 0; nonrecurring referendum 3,000,000

**Fact:** Madison: $20,000,000 recurring.

> Madison Metropolitan (3269): 2025-26 general aid 49,368,259; 2025-26 computer aid 2,230,337; 2025-26 personal property aid 4,912,811; 2025-26 Fund 10 levy 403,019,501; 2025-26 Fund 38 levy 0; 2025-26 Fund 41 levy 7,000,000; 2025-26 levied nonrecurring exemptions 7,895,112; 2023 membership 26,190; 2024 membership 26,287; 2025 membership 26,194; 2026 membership 25,877; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 1,289,856; recurring referendum 20,000,000

**Fact:** Milwaukee: $47,000,000 recurring.

> Milwaukee (3619): 2025-26 general aid 692,065,625; 2025-26 computer aid 7,518,751; 2025-26 personal property aid 6,259,031; 2025-26 Fund 10 levy 325,108,406; 2025-26 Fund 38 levy 27,310,535; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 34,120,160; 2023 membership 66,800; 2024 membership 66,481; 2025 membership 64,817; 2026 membership 58,491; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 0; recurring referendum 47,000,000

**Fact:** Gibraltar Area: no general aid.

> Gibraltar Area (2114): 2025-26 general aid 0

## 6. Retirement and CESAs

### B45. Wis. Stat. ch. 40, Wisconsin Retirement System contributions

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/40.pdf (accessed 2026-12-28)
- Pinpoint: s. 40.05(1)(a)1, (1)(b), (2)(a)
- File: b-stat-ch40.txt

**Fact:** Employee pays one-half of the total actuarially required rate.

> one-half of the total actuarially required contribution rate, as approved by the board under s. 40.03 (1) (e). 2. For each participating employee whose formula rate is de- termined under s. 40.23 (2m) (e) 2., a percentage of each payment of earnings equal to one-half of the total actuarially required con- tribution rate, as approved by the board under s. 40.03 (1) (e). 3. For each participating

**Fact:** Employer may not pay the employee share.

> may not pay, on behalf of a participating employee, any of the contributions required by par. (a). Except as provided in subd. 1a., the contributions re- quired by par. (a) shall be made by a reduction in salary and, for tax purposes, shall be considered employer contributions under section 414 (h)

### B46. DOA, 2026 Wisconsin Retirement System rate chart memo

- Type: agency document
- Issuing body: Department of Administration, Division of Personnel Management
- Date: November 21, 2025
- URL: https://dpm.wi.gov/Documents/Central%20Benefits/2026_Retirement_Contributions_Memo.pdf (accessed 2026-12-28)
- Pinpoint: p. 1
- File: b-dpm-wrs2026.txt

State-agency memo; the WRS rates are system-wide by category, but its sick leave line applies to state agencies only. Employer general rate 7.2% appears in the chart.

**Fact:** 2026 employee rate.

> The employee required contribution is 7.2% for all general, executive, and protective employees (including employees hired on or after 7/1/11 into protective services at DOT). The protective service

### B47. DOA, 2027 Wisconsin Retirement System rate chart memo

- Type: agency document
- Issuing body: Department of Administration, Division of Personnel Management
- Date: December 1, 2026
- URL: https://dpm.wi.gov/Documents/Central%20Benefits/2027_Retirement_Contributions_Memo.pdf (accessed 2026-12-28)
- Pinpoint: p. 1
- File: b-dpm-wrs2027.txt

**Fact:** 2027 employee rate.

> The employee required contribution is 7.25% for all general, executive, and protective employees

### B48. LFB Informational Paper 87, Wisconsin Retirement System

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0087_wisconsin_retirement_system_informational_paper_87 (accessed 2026-12-28)
- Pinpoint: Employee-required contributions
- File: b-lfb87.txt

**Fact:** Act 10 half-and-half rule.

> Act 10 modified the statu- tory employee-required contribution rates by providing that a WRS general participant and an executive or elected official participant are re- quired to make an employee contribution to the WRS in an amount equal to one-half of all actuar- ially-required contributions, as approved by the ETF Board.

### B49. Wis. Stat. ch. 116, cooperative educational service agencies

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/116.pdf (accessed 2026-12-28)
- Pinpoint: ss. 116.01, 116.02, 116.03(4), 116.08
- File: b-stat-ch116.txt

**Fact:** Purpose.

> 116.01 Purpose. The organization of school districts in Wisconsin is such that the legislature recognizes the benefit of a service unit between the school district and the state superinten- dent. The cooperative educational service agencies are designed to serve educational needs in all areas of Wisconsin by serving as a link both between school districts

**Fact:** No taxing power; costs prorated.

> no board of control may levy any taxes

**Fact:** State payment provision (s. 116.08(1)); the appropriation is zero (B50).

> (1) An amount not to exceed $25,000 annually shall be paid to each agency to match any fed- EDUCATIONAL SERVICE AGENCIES 116.10 eral funds received by the agency for vocational education

### B50. Wis. Stat. ch. 20, aid for CESAs appropriation s. 20.255(2)(fg); charter and choice appropriations

- Type: statute
- Issuing body: Wisconsin Legislature (Legislative Reference Bureau)
- Date: Published December 4, 2026; current through 2025 Wis. Act 247
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/20.pdf (accessed 2026-12-28)
- Pinpoint: s. 20.005 schedule, 20.255(2)(fg), (fm), (fr), (fu)
- File: b-stat-ch20.txt

**Fact:** CESA aid: zero in both years.

> Aid for cooperative educational service agencies GPR A -0- -0- (fk) Grant program for peer review and mentoring GPR A

**Fact:** Charter schools, 2025-26 and 2026-27.

> Charter schools GPR S 125,956,600 136,947,400 (fp) Charter schools; office of educational

**Fact:** Parental choice, eligible and other districts.

> for eligible school districts and other school dis- tricts; financial audits. All moneys received under ss. 118.60 (2) (a) 3. and (ag) 1. c. and

**Fact:** Milwaukee parental choice.

> Milwaukee parental choice program GPR S 340,021,000 370,312,000 (fv) Milwaukee Parental Choice Program and the parental

### B51. DPI, Cooperative Educational Service Agencies

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/about-dpi/cesa (accessed 2026-12-28)
- Pinpoint: CESA list
- File: b-dpi-cesa.txt

LFB paper 30 (part A file) also states there are 12 CESAs.

**Fact:** Listing begins at CESA 1 with its district count (12 agencies are listed).

> CESA 1 Sue Doyle [45 Districts]

### B52. LFB Informational Paper 30, CESAs

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0030_state_aid_to_school_districts_informational_paper_30 (accessed 2026-12-28)
- Pinpoint: Introduction
- File: a-lfb30.txt

**Fact:** Twelve CESAs, fiscally dependent on districts.

> In addition, 12 cooperative educational service agencies (CESAs), which are fiscally dependent on school districts, provide programs and services to local districts.

## 7. Reform history

### B53. LFB Informational Paper 30, history of the equalization formula

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0030_state_aid_to_school_districts_informational_paper_30 (accessed 2026-12-28)
- Pinpoint: Equalization background, pp. 6-7
- File: a-lfb30.txt

**Fact:** Formula since 1949; flat aid for high-value districts 1949-1972; 1973-75 changes; negative aid; Buse.

> since 1949. The fiscal capacity measure used by the formula is per pupil property valuations, as equalized by DOR. From 1949 through 1972, school districts that had extremely high per pupil property values were not subject to the equalization formula. Instead, they received flat aid payments based on the number of pupils enrolled. In the 1973-75 biennial budget, the Legislature made substantial revisions to the formula, including the elimination of flat aid, the application of the equalization formula to all school districts, the establishment of a twotiered formula (which became a three-tiered formula in the 1995-97 biennial budget), and the requirement that districts with valuations above the state guarantee pay negative aid to the state for distribution to other districts. The purpose of these changes was to apply the concept of equalization to all school districts. That concept could not be fully implemented without the negative aid provision. However, under a 1976 State Supreme Court decision (Busé v. Smith), the negative aid provision was ruled unconstitutional, thus exempting high-valuation districts from full equalization.

**Fact:** 1993 Act 437 and 1995 Act 27 two-thirds funding.

> Under the provisions of 1995 Act 27, state support for K-12 education increased from $3.032 billion in 1995-96 to $4.035 billion in 1996-97. The purpose of this increase in state funding was to fulfill the commitment established in 1993 Act 437

**Fact:** 2003 Act 33 ended two-thirds.

> The 2003-05 budget (2003 Act 33) eliminated the state's two-thirds funding commitment and the associated statutory provisions. General school aids

### B54. Chapter 90, Laws of 1973 (two-tier formula and negative aid)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Published August 4, 1973
- URL: https://docs.legis.wisconsin.gov/1973/related/acts/90 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-1973-90.txt

Scanned text with OCR errors. The Supreme Court struck negative aid in Buse v. Smith (part C; B53).

**Fact:** Title.

> CHAPTER 90 , Laws of 1973 ( Vetoed in Part) AN ACT to amend and revise chapter 20 of the statutes, and to make diverse other changes in the statutes relating to state finances and appropriations constituting the executive budget bill of the 1973 legislature, and making appropriations.' The people of the state of Wisconsin, represented in senate

**Fact:** New s. 121.08: districts pay the state when the net computation is negative.

> (3) If the net amount computed under subs. (1) and (2) results in a negative sum, that amount shall constitute the negative aid payment due.

**Fact:** No negative aid before 1976-77.

> No negative aid payment shall be required under this subsection prior to the 1976-77 school year.

### B55. Chapter 39, Laws of 1975 (1975-77 budget: guaranteed valuations)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Published July 30, 1975; vetoes overruled October 3, 1975
- URL: https://docs.legis.wisconsin.gov/1975/related/acts/39 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-1975-39.txt

OCR text; deleted and inserted figures appear together. The footnotes in Buse (part C file c-buse-1976.txt) say ch. 39 raised the primary guarantee from $75,500 to $102,700.

**Fact:** Title.

> CHAPTER 39, Laws of 1975 (Vetoed in Part) AN ACT to amend and revise chapter 20 of the statutes, and to make diverse other changes in the statutes, relating to state finances and appropriations constituting the executive budget bill of the' 1975 legislature, and making appropriations.

**Fact:** s. 121.07(7)(a) primary guaranteed valuation amended.

> 121.07 (7) (a) The primary guaranteed valuation shall be $71,298 $90,20 0 in the 19 :7-3-74 1975-76 school year and $599 $102,70 0 thereafter.

### B56. 1989 Wisconsin Act 336 (Milwaukee Parental Choice Program)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted April 27, 1990; published May 10, 1990
- URL: https://docs.legis.wisconsin.gov/1989/related/acts/336 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-1989-336.txt

**Fact:** Creates s. 119.23, starting 1990-91, nonsectarian private schools.

> SECTION 228. 119.23 of the statutes is created to read: 119.23 Milwaukee parental choice program. (1) In this section, "membership" has the meaning given in s. 121 .004 (5). (2) (a) Subject to par. (b), beginning in the 1990-91 school year, any pupil in grades kindergarten to 12 who resides within the city may attend, at no charge, any nonsectarian private school located in the city

### B57. 1993 Wisconsin Act 16 (revenue limits)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted August 10, 1993; published August 11, 1993
- URL: https://docs.legis.wisconsin.gov/1993/related/acts/16 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-1993-16.txt

Revenue limit history is stated in LFB paper 29 (B58).

**Fact:** Title page.

> 1993 Wisconsin Act 16 (Vetoed in Part) ANACTrelating to state finances andappropriations, constituting the executive budget act ofthe 1993 legisla- ture, and making appropriations.

**Fact:** Milwaukee choice cap raised.

> 119.23 (2) (b) I . No more than 1% of the school district's membership may attend private schools under par. -{a} this section in a*y the 1993-94 school year. Beginning in the 1994-95 school year, no

### B58. LFB Informational Paper 29, revenue limit and per pupil adjustment history

- Type: agency document
- Issuing body: LFB
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0029_school_district_revenue_limits_and_referenda_informational_paper_29 (accessed 2026-12-28)
- Pinpoint: School District Revenue Limits; Table 1
- File: a-lfb29.txt

**Fact:** 1993 Act 16 imposed limits; 1995 Act 27 made them permanent.

> The 1993-95 budget (1993 Act 16) imposed revenue limits on school districts for the five-year period 1993-94 through 1997-98. The revenue limits were modified and made permanent in the 1995-97 budget (1995 Act 27).

**Fact:** 2009 budget ended inflation indexing.

> Beginning in 1998-99, the per pupil adjustment was indexed for inflation each year. The inflation increase was the percentage change, if not negative, in the consumer price index for all urban consumers between the preceding March and second-preceding March. Under the 2009-11 budget act, the inflation adjustment was deleted and the per pupil adjustment was set at $200 in 2009-10 and 2010-11.

**Fact:** 2011-13: 5.5 percent cut, then $50.

> Under the 2011-13 budget act, the per pupil adjustment in 2011-12 was set at a 5.5% reduction, 4 rather than a flat dollar amount. While the per pupil reduction amount varied among districts, the statewide average reduction was $554 per pupil. In 2012-13, the per pupil adjustment was set at $50.

**Fact:** 2013-15: $75, none after.

> Under the 2013-15 budget act, the per pupil adjustment was set at $75 in 2013-14 and 2014- 15, with no per pupil adjustment allowed in 2015- 16 and in each year thereafter.

**Fact:** 2023-25 partial veto.

> As passed by the Legislature, the 2023-25 biennial budget bill would have set the per pupil adjustment under revenue limits at $325 in 2023- 24 and 2024-25, and there would have been no per pupil adjustment in 2025-26 and each year thereafter. The Governor's partial veto under the budget act modified the language of the per pupil adjustment that set the $325 amount "in the 2023- 24 school year and the 2024-25 school year" by deleting words and digits to instead set the $325 amount "in 2023-2425."

### B59. 1993 Wisconsin Act 437 (two-thirds commitment machinery)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted April 25, 1994; published May 9, 1994
- URL: https://docs.legis.wisconsin.gov/1993/related/acts/437 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-1993-437.txt

The new subsection (PDF pages around p. 36-37) sets up an annual report and Joint Committee on Finance determination that feeds the general aid appropriation; the two-column extraction interleaves it with other sections, so read the PDF before quoting it.

**Fact:** Title page.

> Date of enactment: April 25,1994 Date of publication: May 9, 1994 1993 Wisconsin Act 437

**Fact:** Creates s. 121.15(3).

> SECTION 208t. 121.15 (3) of the statutes is created

### B60. 1995 Wisconsin Act 27 (66.7 percent funding, third tier, choice expansion)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted July 26, 1995; published July 28, 1995
- URL: https://docs.legis.wisconsin.gov/1995/related/acts/27 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-1995-27.txt

LFB paper 31 (part of B22 file) says Act 27 also admitted sectarian schools.

**Fact:** Partial school revenues and state school aids defined.

> 1. “Partial school revenues” means the sum of state school aids and property taxes levied for school districts. 2. “State school aids” means those aids appropriated under s. 20.255 (2), other than s. 20.255 (2) (fu), (k) and (m), and under s. 20.505 (4) (er).

**Fact:** 66.7 percent target including the levy credit.

> By June 15, 1996, and annually by June 15 there- after, the department, the department of administration and the legislative fiscal bureau shall jointly certify to the joint committee on finance an estimate of the amount necessary to appropriate under s. 20.255 (2) (ac) in the following school year to ensure that the sum of state 1995 Assembly Bill 150 school aids and the school levy tax credit under s. 79.10 (4) equals 66.7% of partial school revenues.

**Fact:** Third tier (tertiary guaranteed valuation).

> 121.07 (7) (bm) The “tertiary guaranteed valuation per member” is the amount rounded to the next lower dol- lar determined by dividing the equalized valuation of the state by the state total membership.

**Fact:** Choice cap raised to 7% then 15% (page break inside the passage).

> 119.23 (2) (b) In the 1995−96 school year, no more than 7% of the school district’s membership may attend private schools under this section. Beginning in the 1996−97 school year, no more than 15%

### B61. 2003 Wisconsin Act 33 (repeal of two-thirds)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted July 24, 2003; published July 25, 2003
- URL: https://docs.legis.wisconsin.gov/2003/related/acts/33 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-2003-33.txt

**Fact:** Repeals s. 121.15(3m).

> SECTION 2042. 121.15 (3m) of the statutes is repealed.

### B62. 2009 Wisconsin Act 28 (end of indexing)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted and published June 29, 2009
- URL: https://docs.legis.wisconsin.gov/2009/related/acts/28 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-2009-28.txt

See B58 for the statement that the inflation adjustment was deleted.

**Fact:** Flat $200 adjustment for 2009-10 and 2010-11.

> 121.91 (2m) (f) Except as provided in subs. (3), (4), and (8), no school district may increase its revenues for the 2009−10 school year or for the 2010−11 school year to an amount that exceeds the amount calculated as fol- lows: 1. Divide the sum of the amount of state aid received in the previous school year and property taxes levied for the previous school year, excluding property taxes levied for the purpose of s. 120.13 (19) and excluding funds described under sub. (4) (c), by the average of the number of pupils enrolled in the 3 previous school years. 2. Add $200 to the result under subd. 1.

### B63. 2011 Wisconsin Act 32 (revenue limit cut; choice expansion)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted June 26, 2011; published June 30, 2011
- URL: https://docs.legis.wisconsin.gov/2011/related/acts/32 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-2011-32.txt

Veto status of other choice changes: see B22 (LFB history).

**Fact:** 5.5 percent reduction computation.

> 121.91 (2m) (g) 4. Multiply the result under subd. 3. by 0.055.

**Fact:** Milwaukee enrollment limit repealed.

> SECTION 2539. 119.23 (2) (b) of the statutes is repealed.

### B64. 2013 Wisconsin Act 20 (statewide choice; $75)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted June 30, 2013; published July 1, 2013
- URL: https://docs.legis.wisconsin.gov/2013/related/acts/20 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-2013-20.txt

**Fact:** Statewide program cap of 500 in 2013-14.

> 118.60 (2) (be) 1. a. Subject to subd. 1. b., in the 2013−14 school year, no more than 500 pupils, as counted under s. 121.004 (7), who reside in a school district, other than an eligible school district or a 1st class city school district, may attend private schools under this section.

**Fact:** $75 per pupil for 2013-14 and 2014-15.

> 121.91 (2m) (hm) Except as provided in subs. (3), (4), and (8), no school district may increase its revenues for the 2013−14 school year or for the 2014−15 school year to an amount that exceeds the amount calculated as follows: 1. Divide the sum of the amount of state aid received in the previous school year and property taxes levied for the previous school year, excluding property taxes levied for the purpose of s. 120.13 (19) and excluding funds described under sub. (4) (c), by the average of the number of pupils enrolled in the 3 previous school years. 2. Add $75 to the result under subd. 1.

### B65. 2023 Wisconsin Act 11 (choice and scholarship payments, low revenue ceiling)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted June 20, 2023; published June 21, 2023
- URL: https://docs.legis.wisconsin.gov/2023/related/acts/11 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-2023-11.txt

The $11,000 low revenue ceiling under this act is stated in B38 and B58.

**Fact:** Title.

> AN ACT to amend 115.7915 (4m) (a) 2. b., 118.40 (2r) (e) 2p. (intro.), 118.60 (4) (bg) 3., 118.60 (4) (bg) 5. a., 118.60 (4) (bg) 5. b., 119.23 (4) (bg) 3., 119.23 (4) (bg) 5. a. and 119.23 (4) (bg) 5. b.; and to create 121.905 (1) (b) 8. of the statutes; relating to: increasing the per pupil payments in parental choice programs and the Special Needs Schol

### B66. 2023 Wisconsin Act 19 (2023-25 budget; $325 per pupil, partial veto)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted July 5, 2023; published July 6, 2023
- URL: https://docs.legis.wisconsin.gov/2023/related/acts/19 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-2023-19.txt

See B58 for the veto wording ("2023-2425"); vetoed text does not extract reliably.

**Fact:** s. 121.91(2m)(j) as it appears in the act text.

> 121.91 (2m) (j) (intro.) Notwithstanding par. (i) and except as provided in subs. (3), (4), and (8), a school dis- trict cannot increase its revenues for the 2020-21 school year, the 2023-24 school year , and the 2024-25 school year to an amount that exceeds the amount calculated as follows:

### B67. 2025 Wisconsin Act 15 (2025-27 budget)

- Type: public act
- Issuing body: Wisconsin Legislature
- Date: Enacted and published July 3, 2025
- URL: https://docs.legis.wisconsin.gov/2025/related/acts/15 (accessed 2026-12-28)
- Pinpoint: As quoted
- File: b-act-2025-15.txt

For its school funding amounts see B15, B16 and B9. 2025 Act 15 added no general per pupil revenue limit provision that I quote here; the $325 in s. 121.91 comes from 2023 Act 19.

**Fact:** Title page.

> 2025 Senate Bill 45 Date of enactment: July 3, 2025 Date of publication*: July 3, 2025

## 8. NCES revenue shares and Shanker profile

### B68. Revenues and Expenditures for Public Elementary and Secondary Education: School Year 2023-24 (FY 2024) (NCES 2026-008)

- Type: agency document
- Issuing body: National Center for Education Statistics
- Date: April 2026
- URL: https://nces.ed.gov/sites/default/files/nces/document/2026/05/2026008_FY24NPEFS_FirstLook.pdf (accessed 2026-12-28)
- Pinpoint: Tables 1, 2 and 4
- File: b-nces24.txt

**Fact:** Table 1 columns.

> Table 1. Source of revenues and type of expenditures for public elementary and secondary education, by state or jurisdiction: FY 2024 Revenues [in thousands of dollars] Expenditures [in thousands of dollars] State or jurisdiction Total Local1 State Federal2 Total Total current3 Capital outlay4 Other5

**Fact:** Table 1, United States and Wisconsin (thousands of dollars).

> United States6 $1,038,226,203 7 $441,329,942 7 $475,652,201 $121,244,060 $1,014,384,966 7, 8, 9 $869,620,176 7, 8 $109,015,607 7, 8 $35,749,182 7, 9

**Fact:** Wisconsin, Table 1.

> Wisconsin 15,680,578 6,789,399 7,012,663 1,878,517 16,343,945 13,300,706 1,953,412 1,089,827

**Fact:** Table 2, inflation-adjusted total revenue per pupil.

> United States3 $20,273 $20,548 4 1.4 $21,065 4 2.5

**Fact:** Wisconsin, Table 2.

> Wisconsin 18,611 18,876 1.4 19,259 2.0

**Fact:** Wisconsin, Table 4 (membership, current spending per pupil).

> Wisconsin 814,202 16,336 9,349 7 6,359 7

Computed from Table 1, in whole dollars (Wisconsin, FY 2024; per student uses the Table 4 membership of 814,202):

| Source | Amount | Share | Per student |
|---|---|---|---|
| Local | $6,789,399,000 | 43.3% | $8,339 |
| State | $7,012,663,000 | 44.7% | $8,613 |
| Federal | $1,878,517,000 | 12.0% | $2,307 |
| Total | $15,680,578,000 | 100.0% | $19,259 |

This is a different measure from LFB's "partial school revenues" share (B15).

### B69. Wisconsin school finance profile, 2022-23 (Shanker Institute / Rutgers)

- Type: secondary
- Issuing body: Albert Shanker Institute and Rutgers (School Finance Indicators Database)
- Date: 2022-23 data
- URL: https://www.schoolfinancedata.org/sites/default/files/data/profiles26_wi.pdf (accessed 2026-12-28)
- Pinpoint: p. 1
- File: b-shanker-wi.txt

**Fact:** It is the Wisconsin profile.

> 2022-23 SCHOOL YEAR WISCONSIN

**Fact:** State revenue share and enrollment as the profile reports them.

> Percent revenue from state sources 50.8 44.7 Total enrollment (U.S. rank) 823,040 (22)

## 9. Example districts

### B70. NCES EDGE geocodes, public school districts, 2025-26

- Type: agency document
- Issuing body: National Center for Education Statistics
- Date: Released December 2026 (file dated December 8, 2026)
- URL: https://nces.ed.gov/programs/edge/data/EDGE_GEOCODE_PUBLICLEA_2526.zip (accessed 2026-12-28)
- Pinpoint: Records for the seven districts; column LOCALE
- File: b-nces-edge2526.txt

Columns: LEAID, NAME, ... CNTY, NMCNTY, ..., SCHOOLYEAR, LOCALE, locale shares. County is that of the district office.

**Fact:** Beloit: Rock County, locale 13.

> 5501050|Beloit School District|55|1500 Fourth Street|Beloit|WI|53511|55|55105|Rock County|42.518766|-89.038549|27500|Janesville-Beloit, WI|1|357|Madison-Janesville-Beloit, WI|5501|55045|55015|2025-2026|13

**Fact:** Milwaukee: Milwaukee County, locale 11.

> 5509600|Milwaukee School District|55|5225 W Vliet St|Milwaukee|WI|53208|55|55079|Milwaukee County|43.048488|-87.979673|33340|Milwaukee-Waukesha, WI|1|376|Milwaukee-Racine-Waukesha, WI|5504|55018|55006|2025-2026|11

**Fact:** Madison: Dane County, locale 11.

> 5508520|Madison Metropolitan School District|55|545 W Dayton St|Madison|WI|53703|55|55025|Dane County|43.070589|-89.395035|31540|Madison, WI|1|357|Madison-Janesville-Beloit, WI|5502|55077|55026|2025-2026|11

**Fact:** Gibraltar Area: Door County, locale 42.

> 5505220|Gibraltar Area School District|55|3924 State Highway 42|Fish Creek|WI|54212|55|55029|Door County|45.127070|-87.230719|N|N|0|N|N|5508|55001|55001|2025-2026|42

**Fact:** Butternut: Ashland County, locale 43.

> 5501920|Butternut School District|55|312 W Wisconsin St|Butternut|WI|54514|55|55003|Ashland County|46.016500|-90.496300|N|N|0|N|N|5507|55074|55025|2025-2026|43

**Fact:** Waterford UHS: Racine County, locale 31.

> 5515600|Waterford UHS School District|55|611 W Main St|Waterford|WI|53185|55|55101|Racine County|42.763842|-88.218510|39540|Racine-Mount Pleasant, WI|1|376|Milwaukee-Racine-Waukesha, WI|5501|55084|55028|2025-2026|31

**Fact:** Waterford Graded J1: Racine County, locale 31.

> 5515660|Waterford Graded J1 School District|55|819 W Main St|Waterford|WI|53185|55|55101|Racine County|42.767476|-88.224182|39540|Racine-Mount Pleasant, WI|1|376|Milwaukee-Racine-Waukesha, WI|5501|55084|55028|2025-2026|31

### B71. NCES locale classifications and criteria

- Type: agency document
- Issuing body: National Center for Education Statistics
- Date: Undated web page
- URL: https://nces.ed.gov/programs/edge/Geographic/LocaleBoundaries (accessed 2026-12-28)
- Pinpoint: Locale definitions
- File: b-nces-locale.txt

**Fact:** City.

> Large (11) Territory inside an urban area with population of 50,000 or more and inside a principal city with population of 250,000 or more. Midsize (12) Territory inside an urban area with population of 50,000 or more and inside a principal city with population less than 250,000 and greater than or equal to 100,000. Small (13) Territory inside an urban area with population of 50,000 or more and

**Fact:** Town, fringe.

> Fringe (31) Territory inside an urban area with population less than 50,000 that is less than or equal to 10 miles from an urban area with population of 50,000 or more. Distant (32) Territory inside an urban area with

**Fact:** Rural, distant and remote.

> Distant (42) Territory outside an urban area that is more than 5 miles but less than or equal to 25 miles from an urban area with population of 50,000 or more, as well as territory outside an urban area that is more than 2.5 miles but less than or equal to 10 miles from an urban area with population less than 50,000. Remote (43) Territory outside an urban area that is more than 25 miles from an urban area with population of 50,000 or more and is also more than 10 miles from an urban area with

### B72. DPI, 2025 School Aid Values by Municipality (certified May 2026)

- Type: agency document
- Issuing body: DPI
- Date: May 8, 2026 (with reorganizations August 14, 2026)
- URL: https://dpi.wi.gov/media/55410/download?inline= (accessed 2026-12-28)
- Pinpoint: District blocks
- File: b-dpi-values-bymuni.txt

T = town, V = village, C = city. Towns and villages that share both Waterford districts: Towns of Dover, Norway and Waterford; Villages of Rochester and Waterford. The high school district also covers the Villages of Raymond and Vernon.

**Fact:** Waterford Graded J1 municipalities.

> DISTNAME=SCH D OF WATERFORD GRADED J 1 ---------------------------------------------- TOTAL VALUE TO USE FOR DISTRICT MUNICIPAL 2025 JAN TIFIN VAL 2025 JAN TIFOUT VAL 2016 COMPUTER VAL 26-27 AID CALC CODE NAME CERT MAY 2026 CERT MAY 2026 CERT MAY 2017 (TIFOUT+COMP VAL) 6113 T. DOVER 90,617,502 90,617,502 2,500 90,620,002 6113 T. NORWAY 126,870,303 126,870,303 2,700 126,873,003 6113 T. WATERFORD 890,299,821 890,299,821 21,300 890,321,121 6113 V. ROCHESTER 452,827,836 452,827,836 95,300 452,923,136 6113 V. WATERFORD 928,299,300 848,085,000 1,019,900 849,104,900 -------- ------------------ ------------------- ----------------- ----------------- DISTNAME 2,488,914,762

**Fact:** Waterford Union High municipalities.

> DISTNAME=UHS D OF WATERFORD UNION HIGH ---------------------------------------------- TOTAL VALUE TO USE FOR DISTRICT MUNICIPAL 2025 JAN TIFIN VAL 2025 JAN TIFOUT VAL 2016 COMPUTER VAL 26-27 AID CALC CODE NAME CERT MAY 2026 CERT MAY 2026 CERT MAY 2017 (TIFOUT+COMP VAL) 6083 T. DOVER 92,765,200 92,765,200 2,500 92,767,700 6083 T. NORWAY 676,949,131 676,949,131 60,100 677,009,231 6083 T. WATERFORD 1,219,082,700 1,219,082,700 82,800 1,219,165,500 6083 V. RAYMOND 87,698,110 87,698,110 0 87,698,110 6083 V. ROCHESTER 452,827,836 452,827,836 95,300 452,923,136 6083 V. VERNON 1,505,027 1,505,027 0 1,505,027 6083 V. WATERFORD 928,299,300 848,085,000 1,019,900 849,104,900 -------- ------------------ ------------------- ----------------- ----------------- DISTNAME 3,459,127,304

**Fact:** Beloit.

> DISTNAME=SCH D OF BELOIT ----------------------------------------------------- TOTAL VALUE TO USE FOR DISTRICT MUNICIPAL 2025 JAN TIFIN VAL 2025 JAN TIFOUT VAL 2016 COMPUTER VAL 26-27 AID CALC CODE NAME CERT MAY 2026 CERT MAY 2026 CERT MAY 2017 (TIFOUT+COMP VAL) 413 C. BELOIT 2,900,895,163 2,885,093,563 3,689,500 2,888,783,063 413 T. BELOIT 139,502,090 139,502,090 135,200 139,637,290 413 T. TURTLE 40,829,961 40,829,961 17,500 40,847,461 -------- ------------------ ------------------- ----------------- ----------------- DISTNAME 3,081,227,214

**Fact:** Gibraltar Area.

> DISTNAME=SCH D OF GIBRALTAR AREA ------------------------------------------------- TOTAL VALUE TO USE FOR DISTRICT MUNICIPAL 2025 JAN TIFIN VAL 2025 JAN TIFOUT VAL 2016 COMPUTER VAL 26-27 AID CALC CODE NAME CERT MAY 2026 CERT MAY 2026 CERT MAY 2017 (TIFOUT+COMP VAL) 2114 T. BAILEYS HARBOR 1,083,068,800 1,083,068,800 83,300 1,083,152,100 2114 T. EGG HARBOR 402,126,358 402,126,358 97,300 402,223,658 2114 T. GIBRALTAR 1,519,543,200 1,492,849,200 127,500 1,492,976,700 2114 T. LIBERTY GROVE 2,005,832,900 2,005,832,900 139,100 2,005,972,000 2114 V. EGG HARBOR 811,366,600 811,366,600 108,800 811,475,400 2114 V. EPHRAIM 643,087,300 643,087,300 47,000 643,134,300 2114 V. SISTER BAY 919,131,200 783,223,900 134,200 783,358,100 -------- ------------------ ------------------- ----------------- ----------------- DISTNAME 7,384,156,358

**Fact:** Butternut.

> DISTNAME=SCH D OF BUTTERNUT ---------------------------------------------------- TOTAL VALUE TO USE FOR DISTRICT MUNICIPAL 2025 JAN TIFIN VAL 2025 JAN TIFOUT VAL 2016 COMPUTER VAL 26-27 AID CALC CODE NAME CERT MAY 2026 CERT MAY 2026 CERT MAY 2017 (TIFOUT+COMP VAL) 840 T. AGENDA 70,943,600 70,943,600 1,000 70,944,600 840 T. CHIPPEWA 78,447,800 78,447,800 2,600 78,450,400 840 T. LAKE 16,807,637 16,807,637 100 16,807,737 840 V. BUTTERNUT 14,559,300 14,559,300 12,000 14,571,300 -------- ------------------ ------------------- ----------------- ----------------- DISTNAME 180,758,337

**Fact:** Madison Metropolitan.

> DISTNAME=SCH D OF MADISON METROPOLITAN ---------------------------------------------- TOTAL VALUE TO USE FOR DISTRICT MUNICIPAL 2025 JAN TIFIN VAL 2025 JAN TIFOUT VAL 2016 COMPUTER VAL 26-27 AID CALC CODE NAME CERT MAY 2026 CERT MAY 2026 CERT MAY 2017 (TIFOUT+COMP VAL) 3269 C. FITCHBURG 2,983,919,544 2,811,984,144 19,595,800 2,831,579,944 3269 C. MADISON 45,264,836,648 42,534,890,448 117,928,100 42,652,818,548 3269 C. MONONA 1,178,721 1,178,721 55,600 1,234,321 3269 T. BLOOMING GROVE 168,204,411 168,204,411 48,200 168,252,611 3269 T. BURKE 14,835,426 14,835,426 400 14,835,826 3269 T. MIDDLETON 339,052 339,052 0 339,052 3269 T. WESTPORT 0 0 0 0 3269 V. MAPLE BLUFF 784,632,900 769,364,200 20,900 769,385,100 3269 V. SHOREWOOD HILLS 1,049,774,100 920,806,800 3,583,400 924,390,200 -------- ------------------ ------------------- ----------------- ----------------- DISTNAME 50,221,452,805

### B73. DPI, Union High School system

- Type: agency document
- Issuing body: DPI
- Date: Undated web page
- URL: https://dpi.wi.gov/sfs/statistical/basic-facts/uhs-system (accessed 2026-12-28)
- Pinpoint: Waterford UHS entry
- File: b-dpi-uhs.txt

**Fact:** Union high districts draw from underlying K-8 districts.

> Each of Wisconsin's ten UHS districts receives incoming ninth graders from several of the 46 underlying elementary (K-8) districts, as shown below. Three of the K-8 districts send students to more than one UHS district (because their boundaries overlap).

**Fact:** Waterford UHS and its four underlying districts.

> 6083 - Waterford UHS 4690 - North Cape 4011 - Norway J7 6104 - Washington-Caldwell 6113 - Waterford J1

## Not found

- Question text and official vote results for Butternut (nonrecurring $500,000) and Waterford Graded J1 ($3,000,000): searched district, county clerk and elections sources. The Waterford town page (www.tn.waterford.wi.gov) and both Waterford district sites (www.waterford.k12.wi.us, www.waterforduhs.k12.wi.us) returned 403; www.butternut.k12.wi.us returned 406; racinecounty.gov returned 403; Ashland County domains tried did not resolve. Only the amounts are confirmed (B44). The election dates were not confirmed either.
- Question text for Madison (November 2024) and Milwaukee (April 2024): www.madison.k12.wi.us and milwaukeepublicschools.org returned 403. The City of Madison election media kit had no question text. The Dane County "What's on the Ballot" PDF returned 404.
- Honest note: in one batched script a second request was made to www.madison.k12.wi.us and to www.waterforduhs.k12.wi.us after their first 403. Those hosts should not be requested again.
- 2025 and 2026 referendum pass/fail counts: LFB January 2025 paper stops at December 2024 (no January 2027 papers on the LFB index); the DPI report is on a barred host; wispolicyforum.org answered with a bot check (511); ballotpedia.org refused (403); wisconsinexaminer.com and wpr.org disallow this crawler in robots.txt. Only DPI's count of 79 questions in November 2026 (B40).
- A 1949 session law for the first equalization formula: https://docs.legis.wisconsin.gov/1949/related/sessionlaws returned 404. LFB's statement (B53) is the only source.
- Statewide average school levy rate for 2025-26 and 2026-27: DPI lists 2025-26 rate files (B6), not opened. Latest rate quoted is LFB paper 30 Table 13 (part A file a-lfb30.txt): 2024-25 average 7.05 mills. Statewide 2025-26 and 2026-27 school levies here are July 2025 estimates (B9), not actual.
- A 2025 change to CESAs: none identified. The 2025 Act 15 text has no mention of ch. 116; other 2025 acts were not each read. The 1993 Act 437 extracted text does not contain the words two-thirds, although LFB attributes the commitment to it.
- A statement in so many words that the DPI or LFB "two-thirds" figure for 2026-27 includes the first dollar credit: B15 and B14 give the figures and the history; no new 2025 act change to the credits was found (B16).

## Needed from the owner

- DPI School District Referenda Report (results and question text for Butternut, Waterford Graded J1, Madison, Milwaukee; 2025 and 2026 counts): https://sfs.dpi.wi.gov/wisfpr/SchoolDistrictReferendaReport?moduleId=11
- Wisconsin Policy Forum, "Voter enthusiasm wanes for school referenda": https://wispolicyforum.org/research/voter-enthusiasm-wanes-for-school-referenda/ (secondary)
- District pages refused to automated requests: Madison, Milwaukee, Waterford Graded, Waterford UHS and Butternut referendum pages.

## Conflicts

1. Milwaukee choice reduction. LFB (B22) and DPI (B23) say it ended in 2024-25. Section 121.08(4)(b)2 still states a 6.6 percent reduction (B21), and s. 121.137 routes that amount to the City of Milwaukee, which pays it to the school board. The page should not say the statute was repealed.
2. Levy and first dollar credit appropriation. Sections 79.14 and 79.15 sum to $1,425,000,000 (B11); the ch. 20 schedule shows $1,424,181,500 for each year (B12).
3. First dollar credit. LFB paper 27 says $150.0 million (B13); Act 15 estimates are $148,434,000 and $149,139,100 (B16). Appropriation level versus estimated payments.
4. Milwaukee April 2024 yes votes. Sum of official city wards is 41,589 (computed, B42); county unofficial summary prints 41,586 (B43).
5. Dane County page is labelled official canvass but says school district results are unofficial (B41).
6. Milwaukee choice 2026-27 cost: DPI facts sheet estimate (B27) is below the sum sufficient appropriation estimate for 20.255(2)(fu) of $370,312,000 (B50).

---

# Wisconsin source packet, part C: courts

Researched 2026-12-28. Page numbers for HCAP opinions are the reporter page marks in the saved text; for PDFs they are PDF pages. HCAP text has scanning errors ("Busé", "see." for "sec."): correct against the sense before quoting on the page. Counts marked "count" are the researcher's tally from the opinions' own join statements, not a sentence in any opinion.

static.case.law's robots.txt disallows all agents. It was used only for the opinions below, one file per request, under the standing rule in `CLAUDE.md` and `dl/BRIEF.md`.

## Summary table

| Case | Result | Ordered | Provision |
|---|---|---|---|
| Buse v. Smith (1976) | Negative aid struck down | Declaration only | Art. VIII, s. 1 (uniform taxation) |
| Kukor v. Grover (1989) | Formula upheld | Affirmed dismissal; nothing | Art. X, s. 3; art. I, s. 1 |
| Davis v. Grover (1992) | Milwaukee choice upheld | Reversed court of appeals; no funding order | Art. IV, s. 18; art. X, s. 3; public purpose |
| Jackson v. Benson (1998) | Choice with religious schools upheld | Injunction dissolved | Federal Establishment Clause; art. I, s. 18; art. IV, s. 18; art. X, s. 3; public purpose |
| Vincent v. Voight (2000) | Finance system upheld; standard announced | Affirmed; nothing | Art. X, s. 3; art. I, s. 1 |
| LeMieux v. Evers (2025) | 2023 partial veto upheld | Relief denied | Art. V, s. 10(1)(b), (c) |
| Legislature v. DPI (2025) | 2023 Act 100 partial veto struck | No release of the $50 million | Art. V, s. 10(1)(b) |

## Supreme Court decisions

### C1. Buse v. Smith, 74 Wis. 2d 550, 247 N.W.2d 141, No. 75-552 (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: argued May 5 and Sept. 8, 1976; decided Nov. 30, 1976
- URL: https://static.case.law/wis-2d/74/html/0550-01.html (accessed 2026-12-28)
- Pinpoint: pp. 554-581 (majority); 581-583 (concurrence); 583ff. (dissent)
- File: c-buse-1976.txt

Lineup: Connor T. Hansen, J., wrote for the court. Robert W. Hansen, J., concurred, joined by Beilfuss, C.J. Abrahamson, Day and Heffernan, JJ., dissented together. The saved text does not list who else joined the majority, so give the vote as "three justices dissented" unless another source states 4-3.

Question: whether the negative-aid provisions of ss. 121.07 and 121.08 (districts with property value above the guarantee paid property tax revenue to the state for other districts) were constitutional.

What was struck: only the negative-aid provisions. The court did not strike equalization aid, and it rejected the due process and equal protection challenge to the classification.

**Fact:** Holding, stated at the outset. (p. 554)

> It is our conclusion that the negative-aid provisions of school district financing, as mandated by secs. 121.07 and 121.08, Stats., are violative of the rule of uniform taxation set forth in art. VIII, sec. 1, of the Wisconsin Constitution.

**Fact:** What negative aid was: the statute as quoted by the court. (p. 556)

> “(8) If the net amount computed under subs. (1) and (2) results in a negative sum, that amount shall constitute the negative aid payment due. The negative aid payment due shall be certified to the school district by the state superintendent on or before March 15.

**Fact:** No payment was due before 1976-77 (the quoted statute). (p. 556)

> No negative aid payment shall be required under this subsection prior to the 1976-77 school year.

**Fact:** Core reasoning on uniform taxation. (p. 579)

> Regardless of the merits of the legislative enactments or the worthiness of the cause, we conclude that the state cannot compel one school district to levy and collect a tax for the direct benefit of other school districts, or for the sole benefit of the state. The statutes here under consideration are violative of art. VIII, sec. 1, of the WiscoiasirTCon^titution.

**Fact:** The judgment. (p. 581)

> By the Court. — The negative-aid provisions of secs. 121.07 and 121.08 of the Wisconsin statutes are declared unconstitutional as violative of art. VIII, sec. 1, of the Wisconsin Constitution.

**Fact:** Equal opportunity for education is a fundamental right. (p. 567)

> The involvement of the legislature from the framing of the constitution to the present and the many cases which have come before this court, emphasize that the equal opportunity for education as defined by art. X, sec. 3, is a fundamental right.

**Fact:** Art. X, s. 3 does not require absolute uniformity. (p. 568)

> Whether absolute uniformity of an equal opportunity for education in all school districts of the state is socially desirable, is not for this court to decide. We can only conclude that the plain meaning of sec. 3, art. X does not mandate it.

**Fact:** Robert W. Hansen, J., concurring: he would have treated negative aid as a state tax. (p. 581)

> Since the tax is mandated and the amount of the tax to be locally collected is determined by the state, the writer, unlike the majority, would see the negative state aid tax as a state tax. As such, it is clearly unconstitutional since it violates the first requirement of uniformity — 1 the tax imposed being unequal as to similarly situated real estate in the state.

**Fact:** Dissent (Abrahamson, Day and Heffernan, JJ.). (p. 583)

> However the majority erroneously concludes that the school district financing system set forth in secs. 121.07 and 121.08, Stats., violates art. VIH, sec. 1 of the Wisconsin Constitution which provides that “the rule of taxation shall be uniform.”

### C2. Kukor v. Grover, 148 Wis. 2d 469, 436 N.W.2d 568, No. 86-1544 (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: argued Nov. 1, 1988; decided Feb. 22, 1989; reconsideration denied Apr. 12, 1989
- URL: https://static.case.law/wis-2d/148/html/0469-01.html (accessed 2026-12-28)
- Pinpoint: pp. 473-510 (Ceci, J.); 510-515 (Steinmetz, J.); 516ff. (Bablitch, J.)
- File: c-kukor-1989.txt

Lineup: Ceci, J., wrote the lead opinion (later called a plurality: see C3, para. 46). Steinmetz, J., concurred in the result on different grounds. Bablitch, J., dissented, joined by Heffernan, C.J., and Abrahamson, J. (count: result 4-3; Ceci's reasoning, 3 or fewer).

Had a majority (Ceci opinion plus Steinmetz), as stated in Vincent para. 46 (C3): a basic education is guaranteed; education need not be absolutely uniform; deference to the legislature's fiscal decisions; no strict scrutiny. Do not present as majority holdings: the "local control" rational basis (Steinmetz said local control was not relevant) or the reading of "character of instruction" as the s. 121.02 standards.

Ordered: nothing. Affirmed the dismissal of the complaint. Appellants challenged the failure of the formula to account for differing pupil needs and municipal and educational overburden.

**Fact:** The question. (p. 474)

> The issue presented concerns the constitutionality of the statutory school finance system set forth under ch. 121, Stats.

**Fact:** Lead opinion (Ceci): art. X, s. 3 holding. (p. 494)

> Consequently, we hold that the school finance system as set forth in ch. 121, Stats., does not unconstitutionally impinge upon the uniformity requirements of Wis. Const, art. X, sec. 3.

**Fact:** Lead opinion: rational basis, not strict scrutiny. (p. 498)

> Therefore, notwithstanding our recognition that education is, to a certain degree, a fundamental right, we apply, as did the United States Supreme Court in Rodriguez, a rational basis standard because the rights at issue in the case before the court are premised upon spending disparities and not upon a complete denial of educational opportunity within the scope of art. X.

**Fact:** Lead opinion: the rational basis was local control (plurality only). (p. 504)

> that in the present case there is a rational basis justifying any disparities in per-pupil expenditures resulting from the operation of ch. 121, Stats., the rational basis being the preservation of local control over education as mandated by art. X of the Wisconsin Constitution.

**Fact:** Lead opinion: needs-based demands go to the legislature. (p. 509-510)

> What has been challenged in the case at bar is not that less affluent schools have insufficient funds to provide for basic education, but that they have inade quate funds to provide specialized programs and to meet the particularized needs of students related to the effects of poverty. We recognize that more and improved programs are needed in the less affluent or overburdened districts but find that these legitimate demands may not be correctly described as claims for uniformity under Wis. Const, art. X, sec. 3 or equal treatment under Wis. Const, art. I, sec. 1, but rather constitute demands for that amount of resources necessary to meet the additional costs imposed by the student constituency of these districts. Such demands cannot be remedied by claims of constitutional discrepancies, but rather must be made to the legislature and, perhaps, also to the community.

**Fact:** Judgment. (p. 510)

> By the Court — The judgment of the circuit court is affirmed.

**Fact:** Steinmetz, J., concurring: agrees in result, not on local control. (p. 505)

> I agree with the result reached by the majority; however, in coming to this conclusion, I find the appellants have not met their burden of proving the school finance system unconstitutional. The majority devotes attention to the protection of local control. I do not find local control arguments relevant to whether the formula contravenes either the uniformity provision or the guarantee of equal protection.

**Fact:** Steinmetz, J., concurring: his test. (p. 514)

> As long as the level of education funded is reasonably acceptable, the funding system is not unconstitutional.

**Fact:** Dissent joinder. (p. 531)

> I am authorized to state that CHIEF JUSTICE NATHAN S. HEFFERNAN and JUSTICE SHIRLEY S. ABRAHAMSON join in this dissent.

### C3. Vincent v. Voight, 2000 WI 93, 236 Wis. 2d 588, 614 N.W.2d 388, No. 97-3174 (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: argued Feb. 8, 2000; decided July 11, 2000
- URL: https://static.case.law/wis-2d/236/html/0588-01.html (accessed 2026-12-28)
- Pinpoint: paragraphs as marked; pp. 598-682
- File: c-vincent-2000.txt

Lineup and count. Opinion by Crooks, J. The majorities shift from point to point.

| Point | For | Against |
|---|---|---|
| The standard (paras. 3, 51, 87): equal opportunity for a sound basic education | Crooks, Abrahamson, Bablitch, A.W. Bradley (4; para. 89) | Wilcox, Prosser, Sykes (3) |
| The finance system is constitutional (result, affirmed) | Crooks, Wilcox, Prosser, Sykes (4; para. 89) | Abrahamson, Bablitch, Bradley would remand (3) |

Only Crooks is in both majorities. Details: Abrahamson, C.J. (joined by Bablitch and Bradley) joined only paras. 3, 51, 87 and footnote 2. Bablitch joined paras. 3, 87, footnote 2 and Section II (his list omits para. 51, although para. 89 lists him as joining it). Wilcox joined all but paras. 3, 48-53 and 87. Sykes (joined by Prosser) joined Sections I and III and the decision to affirm, not II and V (her text does not mention Section IV, equal protection, by number, though para. 180 agrees there is no equal protection violation). Prosser (joined by Sykes) joined in affirming and holding the system constitutional, otherwise dissented. Sykes and Prosser would have held that art. X, s. 3 questions of adequacy are not for courts.

So "a fundamental right" is supported by four votes, and three of those four dissented from the result. The court ordered nothing.

Challenged: ch. 121 and ss. 79.10 and 79.14 (including revenue limits), under art. X, s. 3 and art. I, s. 1. Burden: beyond a reasonable doubt.

**Fact:** Questions presented (para. 1). (p. 599)

> Two main issues are presented for our review: 1) whether the state school finance system is unconstitutional under Wis. Const, art. X, § 3 — the uniformity clause of the education article; and 2) whether the state school finance system is unconstitutional under Wis. Const, art. I, § 1 — the Equal Protection Clause.

**Fact:** Result (para. 2). (p. 599-600)

> We agree that the Petitioners have not proved beyond a reasonable doubt that the current state school finance system violates either art. X, § 3 or art. I, § 1 of the Wisconsin Constitution.

**Fact:** The standard (para. 87; repeated from paras. 3 and 51). (p. 640-641)

> A majority of this court holds that Wisconsin students have a fundamental right to an equal opportunity for a sound basic education. An equal opportunity for a sound basic education is one that will equip students for their roles as citizens and enable them to succeed economically and personally. The legislature has articulated a standard for equal opportunity for a sound basic education in Wis. Stat. §§ 118.30(lg)(a) and 121.02(L) as the opportunity for students to be proficient in mathematics, science, reading and writing, geography, and history, and to receive instruction in the arts and music, vocational training, social sciences, health, physical education and foreign language, in accordance with their age and aptitude.

**Fact:** The standard, continued: needs (para. 87). (p. 601)

> An equal opportunity for a sound basic education acknowledges that students and districts are not fungible and takes into account districts with disproportionate numbers of disabled students, economically disadvantaged students, and students with limited English language skills. So long as the legislature is providing sufficient resources so that school districts offer students the equal opportunity for a sound basic education as required by the constitution, the state school finance system will pass constitutional muster.

**Fact:** Vote statement (para. 89). (p. 641)

> I am authorized to state that Chief Justice SHIRLEY S. ABRAHAMSON, Justice WILLIAM A. BABLITCH, and Justice ANN WALSH BRADLEY join in the standard we have set forth in ¶ 3, ¶ 51, and ¶ 87. I am further authorized to state that Justice JON P. WILCOX, Justice DAVID T. PROSSER, and Justice DIANE S. SYKES join in our decision as to the constitutionality of the present school finance system.

**Fact:** Holding on art. X, s. 3 (para. 54). (p. 626)

> We conclude the Petitioners have not proved beyond a reasonable doubt that the statutory school finance system violates art. X, § 3. The state adequately funds each school district to provide for a basic education, and any disparity between districts is a result of district revenue-raising capacity above the state's guaranteed tax base. The right to an equal opportunity for a sound basic education has not been shown to be violated by the present school finance system.

**Fact:** No absolute uniformity (para. 68). (p. 632)

> The cases from other jurisdictions support our conclusion that the uniformity clause under Wis. Const, art. X, § 3 does not require absolute uniformity in either educational offerings or per-pupil expenditures among school districts.

**Fact:** Revenue limits upheld (para. 76). (p. 635)

> We do not agree that revenue limits adversely affect the constitutionality of the school finance system. Revenue limits were included in the 1848 statutes, as we noted earlier. Revenue limits do not absolutely bar school districts from increased spending — they merely require a voter referendum to do so.

**Fact:** Rational basis, equal protection (para. 83). (p. 639)

> Since the Petitioners' argument rests on wealth-based classifications and not classifications based on art. X, § 3, we apply the rational basis test.

**Fact:** What Kukor had a majority on (para. 46). (p. 620)

> More recently, in Kukor v. Grover, the plurality and concurrence agreed that under art. X, § 3 of the Wisconsin Constitution each student is guaranteed a basic education.

**Fact:** Kukor majority points, continued (para. 46). (p. 621)

> The plurality and concurrence further agreed that education does not have to be absolutely uniform to satisfy art. X, § 3.

**Fact:** Kukor majority points, continued (para. 46). (p. 621)

> Second, the plurality and concurrence held that the legislature's fiscal decisions regarding education are entitled to great deference.

**Fact:** Kukor majority points, continued (para. 46). (p. 621)

> Third, the plurality and concurrence held that it is not necessary to analyze the school funding system under strict scrutiny, because equal allocation of state resources is not a fundamental right

**Fact:** Wilcox, J., concurring (para. 91). (p. 621)

> However, I do not agree with the test that the majority opinion sets forth for examining whether the state school financing system violates art. X, § 3 of the Wisconsin Constitution. Therefore, I do not join ¶¶ 3, 48-53, or 87 of the majority opinion.

**Fact:** Abrahamson, C.J., concurring in part and dissenting in part (para. 94). (p. 643)

> I join only paragraphs 3, 51, 87 and footnote 2 of Justice Crooks' opinion.

**Fact:** Abrahamson, C.J. (para. 95). (p. 644)

> Accordingly, I would remand the cause to the circuit court for further proceedings.

**Fact:** Abrahamson joinder (para. 124). (p. 656)

> ¶ 124. I am authorized to state that Justices WILLIAM A. BABLITCH and ANN WALSH BRADLEY join this opinion.

**Fact:** Bablitch, J. (para. 126). (p. 644)

> Unfortunately, a different majority concludes that the present system meets constitutional muster. I disagree.

**Fact:** Bablitch, J. (para. 127). (p. 644)

> Accordingly, I join paragraphs 3, 87, footnote 2, and Section II of the majority opinion,

**Fact:** Prosser, J. (para. 158). (p. 664)

> A majority of the court holds that it does not. Three justices, however, would rule otherwise. Moreover, these three justices and Justice Crooks interpret art. X, § 3 in a manner that encourages future litigation and will plunge the judiciary into the legislature's domain.

**Fact:** Prosser, J. (para. 178). (p. 673)

> I join the majority opinion in affirming the court of appeals and in holding the present school finance system constitutional. In other respects, I dissent.

**Fact:** Sykes, J. (para. 180). (p. 673)

> Therefore, I join sections I and III of the opinion, as well as the decision to affirm. However, I cannot agree with sections II and V of the majority opinion, which announce

**Fact:** Sykes joinder by Prosser (para. 204). (p. 685)

> I am authorized to state that Justice DAVID T. PROSSER, joins this opinion.

### C4. Davis v. Grover, 166 Wis. 2d 501, 480 N.W.2d 460, No. 90-1807 (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: argued Oct. 4, 1991; decided Mar. 3, 1992
- URL: https://static.case.law/wis-2d/166/html/0501-01.html (accessed 2026-12-28)
- Pinpoint: pp. 512ff. (Callow, J.); 546 (Ceci, J.); 548ff. (dissents)
- File: c-davis-1992.txt

Lineup: Callow, J., wrote for the court; Ceci, J., concurred and joined the majority. Heffernan, C.J., Abrahamson, J., and Bablitch, J., each dissented (count: 4-3; the other two majority justices are not named in the saved text).

Question: whether the original Milwaukee Parental Choice Program (s. 119.23) was a private or local bill (art. IV, s. 18), violated school uniformity (art. X, s. 3), or violated the public purpose doctrine. Ordered: reversed the court of appeals, so the program stood; no funding order.

**Fact:** Art. IV, s. 18 holding. (p. 512)

> We hold that the MPCP is not a private or local bill and, thus, is not subject to the procedural requirements of Wis. Const, art. IV, sec. 18.

**Fact:** Uniformity holding. (p. 539)

> Therefore, we hold that the private schools participating in the MPCP do not constitute "district schools" for purposes of the uniformity clause.

**Fact:** Public money then in issue: $2,500 per pupil. (p. 545)

> The amount of money allocated to a private school participating in the MPCP to educate a participating student is less than 40 percent of the full cost of educating that same student in the MPS.

**Fact:** Public purpose holding. (p. 546)

> Therefore, we hold that the MPCP does not violate the public purpose doctrine because the MPCP contains sufficient and reasonable controls to attain its public purpose.

**Fact:** Ceci, J., concurring. (p. 548)

> I join the majority opinion, with which I am in full accord.

### C5. Jackson v. Benson, 218 Wis. 2d 835, 578 N.W.2d 602, No. 97-0270 (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: argued Mar. 4, 1998; decided June 10, 1998
- URL: https://static.case.law/wis-2d/218/html/0835-01.html (accessed 2026-12-28)
- Pinpoint: paras. 7, 11, 85-101, 111-117
- File: c-jackson-1998.txt

Lineup: Steinmetz, J., wrote for the court. Bablitch, J., dissented, joined by Abrahamson, C.J. (art. I, s. 18 only). A.W. Bradley, J., did not participate (count: 4-2).

Question: whether the program as amended by 1995 Wis. Act 27 (which admitted religious schools) violated the federal Establishment Clause, art. I, s. 18, art. IV, s. 18, art. X, s. 3, or the public purpose doctrine; also an NAACP equal protection claim. Ordered: summary judgment for the State and dissolution of the injunction.

Uniform taxation (art. VIII, s. 1) is not among the issues and the opinion text does not mention it. The "uniformity" holding is the school uniformity clause, art. X, s. 3.

**Fact:** How the original program was paid for (para. 7). (p. 847)

> For each student attending a private school under the program, the State paid to each participating private school an amount equal to the state aid per student to which MPS would have been entitled under state aid distribution formulas.

**Fact:** The reduction in Milwaukee Public Schools aid (para. 7). (p. 848)

> of state aid MPS received each year was reduced by the amount the State paid to private schools participating in the original program.

**Fact:** The 1995 payment change (para. 11). (p. 849)

> Under the amended MPCP, the State will pay the lesser of the MPS per student state aid under Wis. Stat. § 121.08 or the private school's "operating and debt service cost per

**Fact:** Art. I, s. 18 (para. 53). (p. 876)

> Upon review, we conclude that the amended MPCP violates neither provision.

**Fact:** Uniformity (para. 87): public money does not make a private school a district school. (p. 894)

> As in Davis, we conclude that the mere appropriation of public monies to a private school does not transform that school into a district school under art. X, § 3. This conclusion is not affected by the amount of public funds a private school receives.

**Fact:** Art. X, s. 3 is met by providing district schools (para. 90). (p. 895)

> the amended MPCP in no way deprives any student of the opportunity to attend a public school with a uniform character of education.

**Fact:** Holding and order (para. 114). (p. 906)

> In conclusion, based upon our review of both the statute now before us and the stipulated facts, we conclude that the amended MPCP does not violate the Establishment Clause of the First Amendment; Wis. Const, art. I, § 18; art. IV, § 18; art. X, § 3; or the Wisconsin public purpose doctrine. We therefore reverse the decision of the court of appeals and remand the matter to the circuit court with directions to grant the State's motion for summary judgment, to dismiss the NAACP's facial equal protection claim, and to dissolve the injunction barring the implementation of the amended MPCP.

**Fact:** Dissent (Bablitch, J., para. 116). (p. 903)

> that the amended Milwaukee Parental Choice Program violates the prohibition contained in Wis. Const, art. I, § 18, against state expenditures for the benefit of religious societies or seminaries.

**Fact:** Dissent joinder (para. 117). (p. 903)

> I am authorized to state that Chief Justice Shirley S. Abrahamson joins in this dissent.

### C6. LeMieux v. Evers, 2025 WI 12, No. 2024AP729-OA

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: decided Apr. 18, 2025
- URL: https://www.wicourts.gov/sc/opinion/DisplayDocument.pdf?content=pdf&seqNo=944606 (accessed 2026-12-28)
- Pinpoint: paras. 1-3, 5-8, 16, 29-32, 44
- File: c-lemieux.txt

Lineup: Karofsky, J., majority for paras. 1-19 and 25-31 (joined by A.W. Bradley, Dallet, Protasiewicz); paras. 20-24 are a plurality (Karofsky, A.W. Bradley, Protasiewicz). Dallet, J., concurred, joining only paras. 1-19 and 25-31. Hagedorn, J., dissented, joined by Ziegler, C.J., and R.G. Bradley, J. (4-3).

What the veto did: the enrolled bill raised the per pupil revenue limit by $325 for 2023-24 and 2024-25; the veto made it "2023-2425". Result: relief denied, so no remedy was ordered. The court listed legislative options (para. 29) and took no position on them.

**Fact:** Lineup. (p. 1)

> KAROFSKY, J., delivered the majority opinion of the Court with respect to ¶¶1–19 and 25–31, in which ANN WALSH BRADLEY, DALLET, and PROTASIEWICZ, JJ., joined, and an opinion with respect to ¶¶20–24, in which ANN WALSH BRADLEY and PROTASIEWICZ, JJ., joined.

**Fact:** Question and holding (para. 1). (p. 1)

> Using his partial veto authority, the governor expanded the provision from two fiscal years to 402 fiscal years by striking words and digits from the bill. We conclude that those 2023 partial vetoes do not violate the constitution.

**Fact:** What passed the legislature (para. 6). (p. 3)

> Senate Bill 70 provided for a $325 per pupil revenue limit increase for both 2023–24 and 2024–25, without a subsequent inflationary index.

**Fact:** What the veto produced (para. 7). (p. 3)

> The result, published as 2023 Wisconsin Act 19, authorized a $325 per pupil revenue limit increase from 2023–2425, extending the provision by 400 additional years.

**Fact:** Override failed (para. 8). (p. 4)

> The senate subsequently voted to override the partial vetoes, but the assembly declined to vote on the override. Consequently, the effort to override the governor’s vetoes failed.

**Fact:** Relief (para. 3). (p. 2)

> Consequently, we deny petitioners’ requested relief. But in doing so, we set forth multiple options available to the legislature—one of which specifically addresses the 400-year modification at issue here.

**Fact:** Recourse: future budgets (para. 29). (p. 11)

> Accordingly, the legislature may address those partial vetoes during the 2025–27 biennial budget process, or in a subsequent biennial budget.

**Fact:** No position taken (para. 30). (p. 12)

> The court takes no position regarding these measures.

**Fact:** Conclusion (para. 31). (p. 12)

> We conclude that Sections 402, 403, 404, and 408 of 2023 Wisconsin Act 19 were vetoed consistent with Article V Sections 10(1)(b) and (c) of the Wisconsin Constitution.

**Fact:** Dissent (Hagedorn, J., para. 44). (p. 17)

> Here, the legislature passed a proposal that permitted school districts to increase taxes during the two years of the 2023–25 biennial budget. The governor then used his “veto” pen to rewrite this proposal to permit a tax increase every year until 2425—a nifty 400-year tax increase.

### C7. Wis. Stat. s. 121.905(3)(c)9, updated through 2025 Wis. Act 247

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: published Dec. 4, 2026
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121/vii/905 (accessed 2026-12-28)
- Pinpoint: s. 121.905(3)(c)9
- File: stat-ch121.txt

What changed after LeMieux: nothing in this sentence. The 2025-27 budget left the $325 in place. (s. 121.91(2m)(j)2m, the $146 figure, carries the same "2023-2425".)

**Fact:** Current text.

> 9. For the limit for 2023-2425, add $325 to the result under par. (b).

### C7a. 2025 Wisconsin Act 15, Comparative Summary of Budget Provisions (Public Instruction)

- Type: agency document
- Issuing body: Legislative Fiscal Bureau
- Date: 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/budget (accessed 2026-12-28)
- Pinpoint: Public Instruction, general school aids and revenue limits
- File: a-act15sum.txt

Saved by part A. The Governor proposed indexing the amount; the provision was removed from budget consideration.

**Fact:** Current law described. (p. 764)

> Under current law, in 2024-25 and each year thereafter until 2425 (due to a gubernatorial veto), a $325 per pupil adjustment is made to base revenue per pupil to determine a district's current year revenue per pupil.

### C8. Wisconsin Constitution, annotated, "last amended at the November 2026 election"

- Type: statute
- Issuing body: Wisconsin Legislature
- Date: published Dec. 4, 2026
- URL: https://docs.legis.wisconsin.gov/constitution/wi (accessed 2026-12-28)
- Pinpoint: art. V, s. 10(1)(c)
- File: b-constitution.txt

The file was saved by part B. Art. V, s. 10(1)(c) now bars using the partial veto to create or increase a tax or fee. The annotation credits "2023 J.R. 16, 2025 J.R. 14, vote Nov. 2026". The clause does not mention the 2023 veto; this packet found no source saying it changes the $325 statute. Vote totals: see "Needed from the owner".

**Fact:** Art. V, s. 10(1)(c) as amended.

> (c) In approving an appropriation bill in part, the governor may not create a new word by rejecting individual letters in the words of the enrolled bill, may not create a new sentence by combining parts of 2 or more sentences of the enrolled bill, and may not create or increase or authorize the creation or increase of any tax or fee.

### C9. Wisconsin State Legislature v. Wisconsin Department of Public Instruction, 2025 WI 27, No. 2024AP1713

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: decided June 25, 2025
- URL: https://www.wicourts.gov/sc/opinion/DisplayDocument.pdf?content=pdf&seqNo=974608 (accessed 2026-12-28)
- Pinpoint: paras. 1-3
- File: c-legislature-dpi-2025.txt

The only post-2023 decision found besides LeMieux on partial vetoes that touches school money (literacy programs, including grants to school boards). R.G. Bradley, J., for a unanimous court. Affirmed in part, reversed in part. It does not concern general aid or revenue limits. (Evers v. Marklein, 2024 and 2025, concerned legislative committee powers and was not used.)

**Fact:** Holding (para. 1). (p. 2)

> We hold the governor breached his constitutional boundaries because the bill he partially vetoed was not an appropriation bill.

**Fact:** Funds (para. 1). (p. 2)

> We also hold JCF did not improperly withhold funds the legislature appropriated to JCF.

**Fact:** Amount (para. 2). (p. 2)

> Of these funds, JCF earmarked $50 million to support future literacy programs.

**Fact:** Unanimity (caption). (p. 1)

> REBECCA GRASSL BRADLEY, J., delivered the majority opinion for a

### C10. Zweifel v. Joint District No. 1, Belleville, 76 Wis. 2d 648, 251 N.W.2d 822, No. 76-141 (via Harvard Caselaw Access Project)

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: decided Mar. 29, 1977
- URL: https://static.case.law/wis-2d/76/html/0648-01.html (accessed 2026-12-28)
- Pinpoint: pp. 653-659
- File: c-zweifel-1977.txt

Marginal to funding: an early-admission to kindergarten case. Useful only for what art. X, s. 3 does and does not require. Ordered no change in funding. Vote not checked. Recommend leaving off the page.

**Fact:** Uniformity clause is directed to the legislature. (p. 653)

> The uniformity clause of art. X, sec. 3, is a mandate directed to the legislature to provide for the establishment of district schools, which shall be as nearly uniform as practicable. It is not a mandate directed toward specific district schools or school districts in the sense that they and not the legislature establish the character or extent of uniformity required. That different services, procedures, opportunities or rules exist between districts may well be evidence of a lack of uniformity; but those differences standing alone do not mandate the establishment of identical services, procedures, opportunities or rules in all districts.

**Fact:** Holding. (p. 659)

> We conclude that art. X, sec. 3 of the Wisconsin Constitution does not require all school districts in the state to afford exceptional four-year old children the right to early entry into kindergarten; that the respondents did not abuse their discretion denying the child of the appellants admission; and that the constitution does not require that every child in Wisconsin be able to enter public school upon attaining the age of four years.

### C11. Underwood v. Vos, No. 2023AP1896-OA, order

- Type: court opinion
- Issuing body: Supreme Court of Wisconsin
- Date: Dec. 13, 2023
- URL: https://www.wicourts.gov/sc/order/DisplayDocImage.pdf?docId=741397 (accessed 2026-12-28)
- Pinpoint: pp. 1-2
- File: c-underwood.txt

Result: petition for original action denied, without stated reasons; no ruling on the merits. The order names the parties but does not describe the claims. The petition was not opened; do not describe its claims from this source. No later circuit court filing was found in two searches.

**Fact:** Filing. (p. 1)

> On October 12, 2023, petitioners Julie Underwood et al., filed a petition for leave to commence an original action under Wis. Stat. § (Rule) 809.70.

**Fact:** Result. (p. 2)

> IT IS ORDERED that the petition for leave to commence an original action is denied;

### C12. Informational Paper 30, State Aid to School Districts

- Type: agency document
- Issuing body: Legislative Fiscal Bureau
- Date: January 2025
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025 (accessed 2026-12-28)
- Pinpoint: history of the equalization formula; district examples
- File: a-lfb30.txt

Saved by part A. What followed Buse: the formula kept a negative element inside the aid calculation (negative tertiary aid reduces secondary aid), but no district pays the state.

**Fact:** Effect of Buse. (p. 13)

> However, under a 1976 State Supreme Court decision (Busé v. Smith), the negative aid provision was ruled unconstitutional, thus exempting high-valuation districts from full equalization.

**Fact:** Negative aid survives inside the formula. (p. 49)

> While the Wisconsin Supreme Court ruled that the payment of "negative aid" by school districts to the state for distribution to other districts was unconstitutional, the current formula retains a negative aid aspect with regard to the tertiary tier.

**Fact:** Summary of Vincent. (p. 13)

> The most recent decision by the State Supreme Court on the constitutionality of the school aid formula was issued in July, 2000, in the case of Vincent v. Voight. In that decision, the Court concluded that the state school finance system did not violate either the uniformity clause or the equal protection clause of the Wisconsin Constitution.

## Pending and recent suits

### C13. Wisconsin PTA v. Wisconsin State Assembly, No. 2026CV000103, amended complaint (Dkt. 145)

- Type: court opinion (party pleading; allegations, not findings)
- Issuing body: Eau Claire County Circuit Court; filed by Law Forward and WEAC counsel
- Date: filed Aug. 3, 2026 (original complaint Feb. 23, 2026)
- URL: https://www.lawforward.org/wp-content/uploads/2026/08/Dkt.-145-Amended-Complaint-2026.08.03.pdf (accessed 2026-12-28)
- Pinpoint: caption; counts one to six (pp. 82-97); prayer (pp. 97-98)
- File: c-pta-amended-complaint.txt

Parties: plaintiffs include the Wisconsin PTA; the Adams-Friendship, Beloit, Eau Claire, Green Bay and Necedah school districts; four local teachers' organizations; the Wisconsin Public Education Network; and individuals. Defendants include the Assembly, Senate, legislative leaders and the Joint Committee on Finance and its members. Beloit is the page's worked district. Original complaint: https://www.lawforward.org/wp-content/uploads/2026/03/Dkt.-023-Summons-and-Compl-2026.02.23_Redacted.pdf (saved as c-pta-complaint.txt).

Counts: (1) art. X, s. 3, sound basic education; (2) art. X, s. 3, uniformity; (3) high-needs students; (4) special education reimbursement rate; (5) art. I, s. 1, equal protection; (6) art. I, s. 22. Figures in the complaint are the plaintiffs' allegations.

**Fact:** Count one heading. (p. 82)

> The Legislature’s current public school finance system and the insufficiency of state funding contributed to the system denies students an equal opportunity to obtain a sound basic education, as guaranteed by the Wisconsin Constitution article X, section 3.

**Fact:** Count two heading. (p. 84)

> The Legislature’s public school finance system does not provide a character of instruction for all Wisconsin students that is as nearly uniform as practicable, as guaranteed by the Wisconsin Constitution article X, section 3.

**Fact:** Count three heading. (p. 87)

> The constitutional rights of students with high needs cannot be met unless the Legislature changes the public school finance system and provides greater state funding for high needs students.

**Fact:** Count four heading. (p. 89)

> The Legislature’s deficient special education reimbursement rate for Wisconsin public schools precludes them from providing all students an equal opportunity for a sound basic education, as guaranteed by the Wisconsin Constitution article X, section 3.

**Fact:** Count five heading. (p. 92)

> The Legislature’s school finance system deprives students with high needs an equal opportunity for a sound basic education that meets their needs, in violation of the Wisconsin Constitution’s equal protection guarantee.

**Fact:** Count six heading. (p. 94)

> The Legislature’s school finance system violates the guarantee that the State will maintain a free government with recurrence to first principles, as set forth in the Wisconsin Constitution article I, section 22.

**Fact:** Relief sought: a court-set schedule. (p. 97)

> D. Establish a schedule that will enable the Court—in the absence of a superseding state law,

### C14. Eau Claire County judge rules school funding challenge will move forward

- Type: secondary (news)
- Issuing body: Civic Media
- Date: Dec. 8, 2026
- URL: https://civicmedia.us/news/2026/12/08/eau-claire-county-judge-rules-school-funding-challenge-will-move-forward (accessed 2026-12-28)
- Pinpoint: body text
- File: c-civicmedia-ruling.txt

The only quotable source found that says which count was dismissed. No written order was obtained.

**Fact:** Count six dismissed.

> Harless dismissed one of the six claims — that the school finance system “violates the guarantee that the State will maintain a free government with recurrence to first principles.” She said there wasn’t prior case law to provide a path forward, but said if case law changes in the near future then the plaintiffs could seek to bring it back to court.

**Fact:** School districts' standing is open.

> While the case will move forward, it’s unclear whether the school districts themselves will continue to be plaintiffs. Tsetlin argued that as an arm of the state they do not have standing to sue the Legislature. The judge asked for additional briefing on whether the school districts will remain a party in the case.

**Fact:** Judge on Vincent.

> “It established a standard that must be met, but it’s not, at least not for this court, a model of clarity for exactly what must be proven to meet that standard,”

### C15. Wisconsin Public Education Funding Case Moves Forward; and statement on denial of intervention

- Type: secondary (plaintiffs' campaign site)
- Issuing body: Fund Wisconsin Public Schools (statements of Law Forward)
- Date: Dec. 8, 2026; intervention statement undated on the page
- URL: https://www.fundwipublicschools.org/press-statements/wisconsin-public-education-funding-case-moves-forward ; https://www.fundwipublicschools.org/press-statements/statement-on-court-denying-intervention-requests-keeping-focus-of-lawsuit-on-wisconsins-constitutional-obligation-to-adequately-fund-public-schools (accessed 2026-12-28)
- Pinpoint: body text
- File: c-fund-ruling.txt, c-fund-intervention.txt



**Fact:** Ruling from the bench, Dec. 7, 2026.

> On December 7, 2026, an Eau Claire County Circuit Court judge ruled from the bench, denying the motion to dismiss in Wisconsin PTA, et al. v. Wisconsin State Assembly, allowing the lawsuit challenging the constitutionality of Wisconsin’s public education funding system to move forward.

**Fact:** Intervention: charter and voucher interests denied; other parents remain.

> Today in Wisconsin PTA v. Wisconsin State Assembly, the Court denied a motion to intervene filed by independent charter school advocates. Combined with the Court's earlier decision denying intervention by private voucher school interests, today's ruling keeps the case focused on its central question: whether Wisconsin is meeting its constitutional obligation to adequately fund public district schools. Public school parents, represented by the Wisconsin Institute for Law & Liberty (WILL), remain intervenors in the case.

### C16. Law Forward case page, Wisconsin PTA v. Wisconsin State Assembly

- Type: secondary (party website)
- Issuing body: Law Forward
- Date: undated; entries through Aug. 3, 2026
- URL: https://www.lawforward.org/wisconsin-pta-v-wisconsin-state-assembly/ (accessed 2026-12-28)
- Pinpoint: case timeline
- File: c-lf-pta.txt



**Fact:** Case number.

> No. 2026CV000103

**Fact:** Aim of the suit.

> Law Forward is suing the Legislature on behalf of 18 plaintiffs, led by the Wisconsin PTA, who want a declaration that the current system for funding public schools is unconstitutional and must be replaced.

### C17. Board of Commissioners of Public Lands board packets (minutes): Stueland v. Cullen

- Type: agency document
- Issuing body: Board of Commissioners of Public Lands
- Date: packets dated Sept. 1 and Dec. 1, 2026
- URL: https://bcpl.wisconsin.gov/SharedDocuments/Board%20Meeting%20Docs/2026/2026-12-01%20BoardMtgPacket.pdf ; https://bcpl.wisconsin.gov/SharedDocuments/Board%20Meeting%20Docs/2026/2026-09-01%20BoardMtgPacket.pdf (accessed 2026-12-28)
- Pinpoint: Executive Secretary reports
- File: c-bcpl-2026-12-01.txt, c-bcpl-2026-09-01.txt

A second 2025-26 school money suit: Waukesha County Circuit Court, brought by the Wisconsin Institute for Law & Liberty (per the Sept. packet) over a 2025 budget provision that redirected Milwaukee County fines and forfeitures away from the Common School Fund (which pays school library aid). Minor; a circuit court ruling. Case number, order text and any appeal not obtained.

**Fact:** Ruling and follow-up order. (p. 3)

> Earlier this year, the court ruled unconstitutional a recent state budget provision that redirected fines and forfeitures from the Board of Commissioners of Public Lands (BCPL) to District Attorneys' offices in Milwaukee County. Most recently, the court issued an order affirming that Milwaukee County must remit all fines and forfeitures that were withheld since the budget passed, rather than only paying amounts collected after the ruling.

**Fact:** Who brought it (Sept. 1 packet). (p. 3)

> lawsuit filed in Waukesha County by WILL against Milwaukee County for the diversion of fines, fees and forfeitures.

## Cases looked at and left out

- State ex rel. Zilisch v. Auer, 197 Wis. 284 (1928): about school district formation and "character of instruction"; not opened. It is quoted inside Kukor and Vincent (para. 57).
- Thompson v. Craney, 199 Wis. 2d 674 (1996) (saved as c-thompson-1996.txt): voided 1995 Act 27 provisions moving the State Superintendent's powers to appointed officers. It is about who administers education, not about funding.

## What changed in funding afterward (for the drafter)

- Buse: districts above the guarantee make no payment to the state (C12).
- Kukor, Vincent: nothing was ordered. No source found says either decision changed an appropriation or formula. Vincent paras. 73-74 describe changes made before the decision (third tier in 1995; state aid growth).
- Davis, Jackson: the programs went ahead; current payment and aid deduction rules belong to part B.
- LeMieux: the $325 stays in statute (C7).
- Wisconsin PTA: pending; no finding and no funding change.

## Not found

- Written order on the motion to dismiss in 2026CV000103. The plaintiffs' statement says the judge ruled from the bench (C15). Searched by case number, judge and party names; Law Forward's case page had no entry after Aug. 3.
- Any suit on the general aid formula, revenue limits, referendums, integration aid, school levy tax credit, tax incremental districts or the Special Needs Scholarship that bears on funding and is not listed above (two searches, not exhaustive). The Special Needs Scholarship appears in Wisconsin PTA only as a comparison (paras. 427-440).
- Any separate 2025-26 suit on the $325 veto or on special education reimbursement (count four of C13 is the only one).
- Any federal decision since 2023 on partial vetoes or school appropriations: none surfaced in the searches; not searched in federal dockets.
- The vote counts in Buse and Davis as a stated number.

## Needed from the owner

- Circuit court docket, Eau Claire County 2026CV000103: https://wcca.wicourts.gov/caseDetail.html?caseNo=2026CV000103&countyNo=18 (county number not verified; if it fails, search the case number at https://wcca.wicourts.gov/). Needed: the order on the motion to dismiss, any scheduling order, standing ruling on the districts. wcca and wscca have no robots.txt (404); only each home page was requested.
- Waukesha County, Stueland v. Cullen: search the party name at https://wcca.wicourts.gov/. Needed: case number, final order, any appeal.
- Appellate docket for Underwood: https://wscca.wicourts.gov/ (appeal number 2023AP1896), if the petition's claims are wanted.
- Official result of the Nov. 2026 partial veto amendment: https://elections.wi.gov/election-result/november-3-2026-general-election-results (the site answered 403; not retried).
- WisPolitics pages also answered 403 and were not used.

## Conflicts

- Which count was dismissed in Wisconsin PTA: Civic Media says count six, art. I, s. 22 (C14). Some other news summaries seen in search results (not opened, not quoted) say the equal protection count (five). Confirm against the docket.
- The plaintiffs' statement (C15) says the motion to dismiss was denied and does not mention a dismissed count.
- Vincent: para. 89 lists Bablitch as joining para. 51; his own para. 127 lists paras. 3 and 87 only (C3).
- The complaint's 18 plaintiffs (Law Forward page, C16) against "19" in some news; the amended caption, on the researcher's count, lists 18.

---

# Part D: district data (main session, 2026-12-28)

Workbook rows are written out as sentences by `dl/make_d.py`; the numbers are DPI's, the labels are the worksheet's line names shortened.

### D1. 2026-27 October 15 certification of general aid, worksheet by district (October 14, 2026)

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56167/download?inline
- Accessed: 2026-12-28
- File: d-aid-oct15.txt

**Fact:** Every line of the aid worksheet: Beloit

> Beloit (413): September 2025 membership 5,417; January 2026 membership 5,358; membership used, line A4 5,388; summer 2025 membership 95; part-time and foster group home pupils 0; statewide and Racine choice program pupils 151; special needs scholarship pupils 6; new independent charter school pupils 628; aid membership 6,268; net cost of general fund 74,212,695.18; net cost of debt service funds 3,136,107.97; total shared cost 77,348,803.15; primary cost ceiling per member 1,000; primary shared cost 6,268,000; secondary cost ceiling per member 13,363; secondary shared cost 71,080,803.15; tertiary shared cost 0; equalized property value 3,069,267,814; primary guaranteed value per member 1,930,000; primary required rate 0.00051813; primary aid 4,677,663.23; secondary guaranteed value per member 2,290,124; secondary required rate 0.00495181; secondary aid 55,882,311.88; tertiary guaranteed value per member 1,157,514; tertiary required rate 0; tertiary aid 0; equalization aid 60,559,975.11; Milwaukee choice deduction 0; payment from City of Milwaukee 0; prior-year equalization adjustment -23,600; special adjustment and Chapter 220 aid 0; special adjustment and Chapter 220 aid, certified 0; general aid certified 60,536,375; prior-year general aid 58,433,564.86; 85 percent of prior-year general aid 49,668,530.13.

**Fact:** Every line of the aid worksheet: Butternut

> Butternut (840): September 2025 membership 126; January 2026 membership 127; membership used, line A4 127; summer 2025 membership 0; part-time and foster group home pupils 0; statewide and Racine choice program pupils 2; special needs scholarship pupils 0; new independent charter school pupils 0; aid membership 129; net cost of general fund 1,539,141.03; net cost of debt service funds 0; total shared cost 1,539,141.03; primary cost ceiling per member 1,000; primary shared cost 129,000; secondary cost ceiling per member 13,363; secondary shared cost 1,410,141.03; tertiary shared cost 0; equalized property value 180,774,037; primary guaranteed value per member 1,930,000; primary required rate 0.00051813; primary aid 35,334.37; secondary guaranteed value per member 2,290,124; secondary required rate 0.00477325; secondary aid 547,262.46; tertiary guaranteed value per member 1,157,514; tertiary required rate 0; tertiary aid 0; equalization aid 582,596.83; Milwaukee choice deduction 0; payment from City of Milwaukee 0; prior-year equalization adjustment -11,415; special adjustment and Chapter 220 aid 57,160.84; special adjustment and Chapter 220 aid, certified 57,161; general aid certified 628,343; prior-year general aid 752,656.08; 85 percent of prior-year general aid 639,757.67.

**Fact:** Every line of the aid worksheet: Gibraltar Area

> Gibraltar Area (2114): September 2025 membership 510; January 2026 membership 503; membership used, line A4 507; summer 2025 membership 0; part-time and foster group home pupils 0.14000000; statewide and Racine choice program pupils 2; special needs scholarship pupils 0; new independent charter school pupils 0; aid membership 509; net cost of general fund 14,427,853.13; net cost of debt service funds 3,756,683.42; total shared cost 18,184,536.55; primary cost ceiling per member 1,000; primary shared cost 509,000; secondary cost ceiling per member 13,363; secondary shared cost 6,292,767; tertiary shared cost 11,382,769.55; equalized property value 7,222,292,258; primary guaranteed value per member 1,930,000; primary required rate 0.00051813; primary aid 0; secondary guaranteed value per member 2,290,124; secondary required rate 0.00539840; secondary aid -32,696,052.78; tertiary guaranteed value per member 1,157,514; tertiary required rate 0.01931986; tertiary aid -128,150,904; equalization aid 0; Milwaukee choice deduction 0; payment from City of Milwaukee 0; prior-year equalization adjustment 0; special adjustment and Chapter 220 aid 0; special adjustment and Chapter 220 aid, certified 0; general aid certified 0; prior-year general aid 0; 85 percent of prior-year general aid 0.

**Fact:** Every line of the aid worksheet: Madison Metropolitan

> Madison Metropolitan (3269): September 2025 membership 25,560; January 2026 membership 25,531; membership used, line A4 25,546; summer 2025 membership 398; part-time and foster group home pupils 1.20; statewide and Racine choice program pupils 578; special needs scholarship pupils 51; new independent charter school pupils 463; aid membership 27,037; net cost of general fund 457,777,530.70; net cost of debt service funds 59,200,888.47; total shared cost 515,688,585.93; primary cost ceiling per member 1,000; primary shared cost 27,037,000; secondary cost ceiling per member 13,363; secondary shared cost 334,258,431; tertiary shared cost 154,393,154.93; equalized property value 47,380,662,661; primary guaranteed value per member 1,930,000; primary required rate 0.00051813; primary aid 2,487,411.22; secondary guaranteed value per member 2,290,124; secondary required rate 0.00539840; secondary aid 78,478,807.73; tertiary guaranteed value per member 1,157,514; tertiary required rate 0.00493337; tertiary aid -79,353,042.55; equalization aid 2,487,411.22; Milwaukee choice deduction 0; payment from City of Milwaukee 0; prior-year equalization adjustment -140,451; special adjustment and Chapter 220 aid 39,851,510.75; special adjustment and Chapter 220 aid, certified 39,991,962; general aid certified 42,338,922; prior-year general aid 49,810,496.43; 85 percent of prior-year general aid 42,338,921.97.

**Fact:** Every line of the aid worksheet: Milwaukee

> Milwaukee (3619): September 2025 membership 64,653; January 2026 membership 64,982; membership used, line A4 64,982; summer 2025 membership 295; part-time and foster group home pupils -0.43000000; statewide and Racine choice program pupils 0; special needs scholarship pupils 1,035; new independent charter school pupils 41; aid membership 66,353; net cost of general fund 1,041,480,136.40; net cost of debt service funds 24,046,345.60; total shared cost 1,062,137,975.30; primary cost ceiling per member 1,000; primary shared cost 66,353,000; secondary cost ceiling per member 13,363; secondary shared cost 820,322,139; tertiary shared cost 175,462,836.29; equalized property value 44,917,839,800; primary guaranteed value per member 1,930,000; primary required rate 0.00051813; primary aid 43,079,115.85; secondary guaranteed value per member 2,290,124; secondary required rate 0.00539840; secondary aid 577,838,031.04; tertiary guaranteed value per member 1,157,514; tertiary required rate 0.00228454; tertiary aid 72,846,411.10; equalization aid 693,763,557.99; Milwaukee choice deduction -23,201,817; payment from City of Milwaukee 23,201,817; prior-year equalization adjustment 3,938,426; special adjustment and Chapter 220 aid 4,825,657.94; special adjustment and Chapter 220 aid, certified 4,857,821; general aid certified 702,559,805; prior-year general aid 688,545,216.33; 85 percent of prior-year general aid 585,263,433.88.

**Fact:** Every line of the aid worksheet: Waterford Graded

> Waterford Graded (6113): September 2025 membership 1,293; January 2026 membership 1,294; membership used, line A4 1,294; summer 2025 membership 25; part-time and foster group home pupils 0.06000000; statewide and Racine choice program pupils 18; special needs scholarship pupils 2; new independent charter school pupils 0; aid membership 1,340; net cost of general fund 19,322,023.93; net cost of debt service funds 2,026,508.99; total shared cost 21,348,532.92; primary cost ceiling per member 1,000; primary shared cost 1,340,000; secondary cost ceiling per member 13,363; secondary shared cost 16,566,420; tertiary shared cost 3,442,112.92; equalized property value 2,409,842,162; primary guaranteed value per member 2,895,000; primary required rate 0.00034542; primary aid 507,580.13; secondary guaranteed value per member 3,435,186; secondary required rate 0.00359893; secondary aid 7,893,558.64; tertiary guaranteed value per member 1,736,271; tertiary required rate 0.00147946; tertiary aid -123,148.80; equalization aid 8,277,989.97; Milwaukee choice deduction 0; payment from City of Milwaukee 0; prior-year equalization adjustment -4,709; special adjustment and Chapter 220 aid 0; special adjustment and Chapter 220 aid, certified 0; general aid certified 8,273,281; prior-year general aid 9,360,553.09; 85 percent of prior-year general aid 7,956,470.13.

**Fact:** Every line of the aid worksheet: Waterford UHS

> Waterford UHS (6083): September 2025 membership 863; January 2026 membership 867; membership used, line A4 865; summer 2025 membership 19; part-time and foster group home pupils 0.52000000; statewide and Racine choice program pupils 7; special needs scholarship pupils 0; new independent charter school pupils 6; aid membership 898; net cost of general fund 13,931,636.44; net cost of debt service funds 2,325,414.51; total shared cost 16,257,050.95; primary cost ceiling per member 1,000; primary shared cost 898,000; secondary cost ceiling per member 13,363; secondary shared cost 11,101,974; tertiary shared cost 4,257,076.95; equalized property value 3,380,173,604; primary guaranteed value per member 5,790,000; primary required rate 0.00017271; primary aid 314,202.05; secondary guaranteed value per member 6,870,372; secondary required rate 0.00179947; secondary aid 5,019,478.42; tertiary guaranteed value per member 3,472,542; tertiary required rate 0.00136517; tertiary aid -357,443.67; equalization aid 4,976,236.80; Milwaukee choice deduction 0; payment from City of Milwaukee 0; prior-year equalization adjustment -3,325; special adjustment and Chapter 220 aid 0; special adjustment and Chapter 220 aid, certified 3,326; general aid certified 4,976,238; prior-year general aid 4,617,294.10; 85 percent of prior-year general aid 3,924,699.98.

### D2. 2026-27 prepopulated revenue limit worksheet (data as of November 25, 2026)

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56747/download?inline
- Accessed: 2026-12-28
- File: d-revlim27.txt

**Fact:** Revenue limit inputs: Beloit

> Beloit (413): 2025-26 general aid 58,427,083; 2025-26 computer aid 95,212; 2025-26 personal property aid 512,840; 2025-26 Fund 10 levy 15,284,669; 2025-26 Fund 38 levy 963,629; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 2,807,675; 2023 membership 6,261; 2024 membership 6,280; 2025 membership 6,087; 2026 membership 5,877; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 49,661; recurring referendum 0; nonrecurring referendum 0; prior-year open enrollment 217,476; choice program deduction exemption 2,263,885; special needs scholarship deduction exemption 273,518; 2026-27 general aid 60,536,375; 2026-27 computer aid 95,212; 2026-27 personal property aid 512,840; 2026-27 Fund 10 levy 15,190,141; 2026-27 Fund 38 levy 963,629; 2026-27 Fund 41 levy 0; 2026-27 Fund 39 levy 0; 2026-27 Fund 80 levy 0; 2026-27 other levy 0; 2026-27 chargeback levy 0; 2026 equalized value, TIF out 3,418,996,286.

**Fact:** Revenue limit inputs: Butternut

> Butternut (840): 2025-26 general aid 732,233; 2025-26 computer aid 162; 2025-26 personal property aid 3,180; 2025-26 Fund 10 levy 915,340; 2025-26 Fund 38 levy 0; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 65,762; 2023 membership 139; 2024 membership 137; 2025 membership 126; 2026 membership 115; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 0; recurring referendum 0; nonrecurring referendum 500,000; prior-year open enrollment 0; choice program deduction exemption 0; special needs scholarship deduction exemption 0; 2026-27 general aid 628,343; 2026-27 computer aid 162; 2026-27 personal property aid 3,180; 2026-27 Fund 10 levy 1,550,704; 2026-27 Fund 38 levy 0; 2026-27 Fund 41 levy 0; 2026-27 Fund 39 levy 0; 2026-27 Fund 80 levy 125,000; 2026-27 other levy 0; 2026-27 chargeback levy 0; 2026 equalized value, TIF out 194,800,321.

**Fact:** Revenue limit inputs: Gibraltar Area

> Gibraltar Area (2114): 2025-26 general aid 0; 2025-26 computer aid 2,225; 2025-26 personal property aid 52,750; 2025-26 Fund 10 levy 13,017,627; 2025-26 Fund 38 levy 0; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 132,155; 2023 membership 512; 2024 membership 514; 2025 membership 510; 2026 membership 510; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 0; recurring referendum 0; nonrecurring referendum 0; prior-year open enrollment 0; choice program deduction exemption 11,305; special needs scholarship deduction exemption 0; 2026-27 general aid 0; 2026-27 computer aid 2,225; 2026-27 personal property aid 52,750; 2026-27 Fund 10 levy 13,064,443; 2026-27 Fund 38 levy 0; 2026-27 Fund 41 levy 0; 2026-27 Fund 39 levy 3,602,350; 2026-27 Fund 80 levy 108,682; 2026-27 other levy 0; 2026-27 chargeback levy 0; 2026 equalized value, TIF out 7,909,825,408.

**Fact:** Revenue limit inputs: Madison Metropolitan

> Madison Metropolitan (3269): 2025-26 general aid 49,368,259; 2025-26 computer aid 2,230,337; 2025-26 personal property aid 4,912,811; 2025-26 Fund 10 levy 403,019,501; 2025-26 Fund 38 levy 0; 2025-26 Fund 41 levy 7,000,000; 2025-26 levied nonrecurring exemptions 7,895,112; 2023 membership 26,190; 2024 membership 26,287; 2025 membership 26,194; 2026 membership 25,877; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 1,289,856; recurring referendum 20,000,000; nonrecurring referendum 0; prior-year open enrollment 377,359; choice program deduction exemption 7,215,000; special needs scholarship deduction exemption 797,437; 2026-27 general aid 42,338,922; 2026-27 computer aid 2,230,337; 2026-27 personal property aid 4,912,811; 2026-27 Fund 10 levy 440,579,651; 2026-27 Fund 38 levy 0; 2026-27 Fund 41 levy 7,000,000; 2026-27 Fund 39 levy 44,229,213; 2026-27 Fund 80 levy 20,477,618; 2026-27 other levy 0; 2026-27 chargeback levy 0; 2026 equalized value, TIF out 49,131,120,565.

**Fact:** Revenue limit inputs: Milwaukee

> Milwaukee (3619): 2025-26 general aid 692,065,625; 2025-26 computer aid 7,518,751; 2025-26 personal property aid 6,259,031; 2025-26 Fund 10 levy 325,108,406; 2025-26 Fund 38 levy 27,310,535; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 34,120,160; 2023 membership 66,800; 2024 membership 66,481; 2025 membership 64,817; 2026 membership 58,491; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 0; recurring referendum 47,000,000; nonrecurring referendum 0; prior-year open enrollment 2,453,230; choice program deduction exemption 0; special needs scholarship deduction exemption 19,503,516; 2026-27 general aid 702,559,805; 2026-27 computer aid 7,528,937; 2026-27 personal property aid 6,309,681; 2026-27 Fund 10 levy 399,144,436; 2026-27 Fund 38 levy 26,264,519; 2026-27 Fund 41 levy 0; 2026-27 Fund 39 levy 0; 2026-27 Fund 80 levy 26,000,000; 2026-27 other levy 0; 2026-27 chargeback levy 0; 2026 equalized value, TIF out 48,243,370,900.

**Fact:** Revenue limit inputs: Waterford Graded

> Waterford Graded (6113): 2025-26 general aid 9,350,345; 2025-26 computer aid 23,020; 2025-26 personal property aid 56,743; 2025-26 Fund 10 levy 10,409,370; 2025-26 Fund 38 levy 59,096; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 3,519,535; 2023 membership 1,363; 2024 membership 1,369; 2025 membership 1,303; 2026 membership 1,293; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 67,729; recurring referendum 0; nonrecurring referendum 3,000,000; prior-year open enrollment 5,949; choice program deduction exemption 230,622; special needs scholarship deduction exemption 16,477; 2026-27 general aid 8,273,281; 2026-27 computer aid 23,020; 2026-27 personal property aid 56,743; 2026-27 Fund 10 levy 11,724,795; 2026-27 Fund 38 levy 59,097; 2026-27 Fund 41 levy 0; 2026-27 Fund 39 levy 1,898,163; 2026-27 Fund 80 levy 150,000; 2026-27 other levy 0; 2026-27 chargeback levy 0; 2026 equalized value, TIF out 2,487,937,182.

**Fact:** Revenue limit inputs: Waterford UHS

> Waterford UHS (6083): 2025-26 general aid 4,617,293; 2025-26 computer aid 12,852; 2025-26 personal property aid 58,219; 2025-26 Fund 10 levy 9,322,837; 2025-26 Fund 38 levy 0; 2025-26 Fund 41 levy 0; 2025-26 levied nonrecurring exemptions 628,236; 2023 membership 890; 2024 membership 855; 2025 membership 877; 2026 membership 870; low revenue ceiling 11,000; per member change 325; prior-year carryover 0; transfer of service 257,853; recurring referendum 0; nonrecurring referendum 0; prior-year open enrollment 13,244; choice program deduction exemption 96,593; special needs scholarship deduction exemption 0; 2026-27 general aid 4,976,238; 2026-27 computer aid 12,852; 2026-27 personal property aid 58,219; 2026-27 Fund 10 levy 8,987,639; 2026-27 Fund 38 levy 0; 2026-27 Fund 41 levy 0; 2026-27 Fund 39 levy 4,807,962; 2026-27 Fund 80 levy 779,014; 2026-27 other levy 0; 2026-27 chargeback levy 0; 2026 equalized value, TIF out 3,508,154,043.

### D3. Survey of revenue limit formula components (as of November 16, 2026)

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56656/download?inline
- Accessed: 2026-12-28
- File: d-revlim-survey.txt

**Fact:** Revenue limit results: Beloit (413) 2026-27

> Beloit (413) 2026-27: base revenue 72,475,757; base average membership 6,209; base revenue per member 11,672.69; per member change 325; maximum revenue per member 11,997.69; current average membership 6,081; limit before exemptions 72,957,953; hold harmless 0; declining enrollment exemption 1,535,704; recurring referendum 0; nonrecurring referendum 0; choice deduction exemption 2,263,885; special needs deduction exemption 273,518; limit with all exemptions 77,298,197; aid counted under the limit 61,144,427; maximum limited levy 16,153,770; limited levy 16,153,770; levies outside the limit 0; equalized value 3,418,996,286.

**Fact:** Revenue limit results: Butternut (840) 2026-27

> Butternut (840) 2026-27: base revenue 1,585,153; base average membership 134; base revenue per member 11,829.50; per member change 325; maximum revenue per member 12,154.50; current average membership 126; limit before exemptions 1,531,467; hold harmless 53,686; declining enrollment exemption 97,236; recurring referendum 0; nonrecurring referendum 500,000; choice deduction exemption 0; special needs deduction exemption 0; limit with all exemptions 2,182,389; aid counted under the limit 631,685; maximum limited levy 1,550,704; limited levy 1,550,704; levies outside the limit 125,000; equalized value 194,800,321.

**Fact:** Revenue limit results: Gibraltar Area (2114) 2026-27

> Gibraltar Area (2114) 2026-27: base revenue 12,940,447; base average membership 512; base revenue per member 25,274.31; per member change 325; maximum revenue per member 25,599.31; current average membership 511; limit before exemptions 13,081,247; hold harmless 0; declining enrollment exemption 25,599; recurring referendum 0; nonrecurring referendum 0; choice deduction exemption 11,305; special needs deduction exemption 0; limit with all exemptions 13,119,418; aid counted under the limit 54,975; maximum limited levy 13,064,443; limited levy 13,064,443; levies outside the limit 3,711,032; equalized value 7,909,825,408.

**Fact:** Revenue limit results: Madison Metropolitan (3269) 2026-27

> Madison Metropolitan (3269) 2026-27: base revenue 458,635,796; base average membership 26,224; base revenue per member 17,489.16; per member change 325; maximum revenue per member 17,814.16; current average membership 26,119; limit before exemptions 465,288,045; hold harmless 0; declining enrollment exemption 1,870,487; recurring referendum 20,000,000; nonrecurring referendum 0; choice deduction exemption 7,215,000; special needs deduction exemption 797,437; limit with all exemptions 497,061,721; aid counted under the limit 49,482,070; maximum limited levy 447,579,651; limited levy 447,579,651; levies outside the limit 64,706,831; equalized value 49,131,120,565.

**Fact:** Revenue limit results: Milwaukee (3619) 2026-27

> Milwaukee (3619) 2026-27: base revenue 1,024,142,188; base average membership 66,033; base revenue per member 15,509.55; per member change 325; maximum revenue per member 15,834.55; current average membership 63,225; limit before exemptions 1,001,139,424; hold harmless 23,002,764; declining enrollment exemption 44,463,416; recurring referendum 47,000,000; nonrecurring referendum 0; choice deduction exemption 0; special needs deduction exemption 19,503,516; limit with all exemptions 1,141,807,378; aid counted under the limit 716,398,423; maximum limited levy 425,408,955; limited levy 425,408,955; levies outside the limit 26,000,000; equalized value 48,243,370,900.

**Fact:** Revenue limit results: Waterford Graded (6113) 2026-27

> Waterford Graded (6113) 2026-27: base revenue 16,379,039; base average membership 1,345; base revenue per member 12,177.72; per member change 325; maximum revenue per member 12,502.72; current average membership 1,322; limit before exemptions 16,528,596; hold harmless 0; declining enrollment exemption 287,563; recurring referendum 0; nonrecurring referendum 3,000,000; choice deduction exemption 230,622; special needs deduction exemption 16,477; limit with all exemptions 20,136,936; aid counted under the limit 8,353,044; maximum limited levy 11,783,892; limited levy 11,783,892; levies outside the limit 2,048,163; equalized value 2,487,937,182.

**Fact:** Revenue limit results: Waterford UHS (6083) 2026-27

> Waterford UHS (6083) 2026-27: base revenue 13,382,965; base average membership 874; base revenue per member 15,312.32; per member change 325; maximum revenue per member 15,637.32; current average membership 868; limit before exemptions 13,573,194; hold harmless 0; declining enrollment exemption 93,824; recurring referendum 0; nonrecurring referendum 0; choice deduction exemption 96,593; special needs deduction exemption 0; limit with all exemptions 14,034,948; aid counted under the limit 5,047,309; maximum limited levy 8,987,639; limited levy 8,987,639; levies outside the limit 5,586,976; equalized value 3,508,154,043.

**Fact:** Revenue limit results: Beloit (413) 2025-26

> Beloit (413) 2025-26: base revenue 71,108,768; base average membership 6,276; base revenue per member 11,330.27; per member change 325; maximum revenue per member 11,655.27; current average membership 6,209; limit before exemptions 72,367,571; hold harmless 0; declining enrollment exemption 780,903; recurring referendum 0; nonrecurring referendum 0; choice deduction exemption 1,755,327; special needs deduction exemption 96,294; limit with all exemptions 75,283,432; aid counted under the limit 59,035,135; maximum limited levy 16,248,297; limited levy 16,248,298; levies outside the limit 0; equalized value 3,066,492,163.

**Fact:** Revenue limit results: Butternut (840) 2025-26

> Butternut (840) 2025-26: base revenue 1,576,117; base average membership 137; base revenue per member 11,504.50; per member change 325; maximum revenue per member 11,829.50; current average membership 134; limit before exemptions 1,585,153; hold harmless 0; declining enrollment exemption 35,489; recurring referendum 0; nonrecurring referendum 0; choice deduction exemption 24,248; special needs deduction exemption 0; limit with all exemptions 1,650,915; aid counted under the limit 735,575; maximum limited levy 915,340; limited levy 915,340; levies outside the limit 130,000; equalized value 180,758,337.

**Fact:** Revenue limit results: Gibraltar Area (2114) 2025-26

> Gibraltar Area (2114) 2025-26: base revenue 12,873,844; base average membership 516; base revenue per member 24,949.31; per member change 325; maximum revenue per member 25,274.31; current average membership 512; limit before exemptions 12,940,447; hold harmless 0; declining enrollment exemption 101,097; recurring referendum 0; nonrecurring referendum 0; choice deduction exemption 24,248; special needs deduction exemption 0; limit with all exemptions 13,072,602; aid counted under the limit 54,975; maximum limited levy 13,017,627; limited levy 13,017,627; levies outside the limit 3,674,676; equalized value 7,216,948,038.

**Fact:** Revenue limit results: Madison Metropolitan (3269) 2025-26

> Madison Metropolitan (3269) 2025-26: base revenue 418,167,419; base average membership 26,237; base revenue per member 15,938.08; per member change 325; maximum revenue per member 16,263.08; current average membership 26,225; limit before exemptions 426,499,273; hold harmless 0; declining enrollment exemption 195,157; recurring referendum 30,000,000; nonrecurring referendum 0; choice deduction exemption 6,600,625; special needs deduction exemption 836,531; limit with all exemptions 466,530,908; aid counted under the limit 56,511,407; maximum limited levy 410,019,501; limited levy 410,019,501; levies outside the limit 68,599,289; equalized value 47,191,702,419.

**Fact:** Revenue limit results: Milwaukee (3619) 2025-26

> Milwaukee (3619) 2025-26: base revenue 962,692,559; base average membership 66,797; base revenue per member 14,412.21; per member change 325; maximum revenue per member 14,737.21; current average membership 66,033; limit before exemptions 973,142,188; hold harmless 0; declining enrollment exemption 11,259,228; recurring referendum 51,000,000; nonrecurring referendum 0; choice deduction exemption 0; special needs deduction exemption 15,973,035; limit with all exemptions 1,058,262,348; aid counted under the limit 705,843,407; maximum limited levy 352,418,941; limited levy 352,418,941; levies outside the limit 74,628,650; equalized value 44,287,649,100.

**Fact:** Revenue limit results: Waterford Graded (6113) 2025-26

> Waterford Graded (6113) 2025-26: base revenue 16,125,987; base average membership 1,368; base revenue per member 11,788; per member change 325; maximum revenue per member 12,113; current average membership 1,345; limit before exemptions 16,291,985; hold harmless 0; declining enrollment exemption 278,599; recurring referendum 0; nonrecurring referendum 3,000,000; choice deduction exemption 208,838; special needs deduction exemption 32,098; limit with all exemptions 19,898,574; aid counted under the limit 9,430,108; maximum limited levy 10,468,466; limited levy 10,468,466; levies outside the limit 1,918,463; equalized value 2,407,636,946.

**Fact:** Revenue limit results: Waterford UHS (6083) 2025-26

> Waterford UHS (6083) 2025-26: base revenue 13,040,109; base average membership 902; base revenue per member 14,456.88; per member change 325; maximum revenue per member 14,781.88; current average membership 874; limit before exemptions 12,919,363; hold harmless 120,746; declining enrollment exemption 413,893; recurring referendum 0; nonrecurring referendum 0; choice deduction exemption 93,597; special needs deduction exemption 0; limit with all exemptions 14,011,201; aid counted under the limit 4,688,364; maximum limited levy 9,322,837; limited levy 9,322,837; levies outside the limit 4,712,673; equalized value 3,378,063,455.

### D4. Equalization aid guarantees and ceilings, history through 2026-27 (October 14, 2026)

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56141/download?inline
- Accessed: 2026-12-28
- File: d-guarantees.txt

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 1995-96 | 2324607100 | 406435 | 230064 | N/A | 5786 | N/A

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 1996-97 | 3182215800 | 2000000 | 569738 | 232988 | 1000 | 5936

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2002-03 | 4200945900 | 1930000 | 956233 | 353172 | 1000 | 7230

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2010-11 | 4652500000 | 1930000 | 1243710 | 581087 | 1000 | 9299

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2011-12 | 4261954000 | 1930000 | 968209 | 564023 | 1000 | 9498

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2024-25 | 5581190000 | 1930000 | 2195439 | 975807 | 1000 | 11970

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2025-26 | 5581190000 | 1930000 | 2173047 | 1055782 | 1000 | 12690

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 1995-96 | 0.12345253898725073 | 0.13637570982416203 | 6.2872190524589477E-2

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2002-03 | 3.6868748348788172E-2 | -3.5000000000000031E-2 | 5.8317220801269665E-2 | 8.6205146658547172E-2 | 0 | 5.5782710280373848E-2

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2010-11 | 0 | 0 | -9.541360095756013E-3 | -2.576434804699046E-3 | 0 | 1.0102107321312115E-2

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2024-25 | 4.1988017825771218E-2 | 0 | 8.0517127078349127E-2 | 0.13249965182674894 | 0 | 7.8087003512564257E-2

**Fact:** Year | general aid appropriation | K-12 primary, secondary, tertiary guarantee | primary, secondary ceiling

> 2025-26 | 0 | 0 | -1.019932687722136E-2 | 8.1957805180737475E-2 | 0 | 6.0150375939849621E-2

### D5. History of revenue limit adjustments (June 30, 2026)

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/54849/download?inline
- Accessed: 2026-12-28
- File: d-perpupil-history.txt

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 1993-94 | $190.00 or CPI,  whichever was greater | ---- | ---- | ----

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 1995-96 | 200 | 2.8965375315120667E-2 | 5.6299999999999955 | 5300

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2008-09 | 274.68 | 3.9981826442526236E-2 | 10.560000000000002 | 9000 | 3.4482758620689655E-2 | 300

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2009-10 | 200 | -0.27188000582495997 | -74.680000000000007 | 9000 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2011-12* | -528.80999999999995 | -5.5E-2 | * | 9000 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2012-13 | 50 | * | * | 9000 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2014-15 | 75 | 0 | 0 | 9100 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2015-16 | 0 | -1 | -75 | 9100 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2018-19 | 0 | 0 | 0 | 9400 | 3.2967032967032968E-2 | 300

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2019-20 | 175 | 1 | 175 | 9700 | 3.1914893617021274E-2 | 300

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2020-21 | 179 | 2.2857142857142909E-2 | 4 | 10000 | 3.0927835051546393E-2 | 300

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2021-22 | 0 | -1 | -179 | 10000 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2022-23 | 0 | 0 | 0 | 10000 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2023-24 | 325 | 1 | 325 | 11000 | 0.1 | 1000

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2024-25 | 325 | 0 | 0 | 11000 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2025-26 | 325 | 0 | 0 | 11000 | 0 | 0

**Fact:** Year | per pupil adjustment | changes | low revenue ceiling

> 2026-27 | 325 | 0 | 0 | 11000 | 0 | 0

### D6. Choice program aid deductions 2026-27 (October 14, 2026)

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56164/download?inline
- Accessed: 2026-12-28
- File: d-choice27.txt

**Fact:** Row, in the workbook's column order

> 413 | Beloit School District | 153.6 | 38 | 191.6 | 3075.33 | 2263885.33 | 153.6 | 38 | 191.6

**Fact:** Row, in the workbook's column order

> 840 | Butternut School District | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0

**Fact:** Row, in the workbook's column order

> 2114 | Gibraltar Area School District | 1 | 0 | 1 | 0 | 11305 | 1 | 0 | 1

**Fact:** Row, in the workbook's column order

> 3269 | Madison Metropolitan School District | 513.79999999999995 | 99 | 612.79999999999995 | 40389.929999999949 | 7214999.9299999988 | 513.79999999999995 | 100 | 613.79999999999995

**Fact:** Row, in the workbook's column order

> 3619 | Milwaukee School District1 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A

**Fact:** Row, in the workbook's column order

> 5439 | South Milwaukee School District | 133.19999999999999 | 27 | 160.19999999999999 | 1631.5500000000002 | 1880030.5499999998 | 133.19999999999999 | 27 | 160.19999999999999

**Fact:** Row, in the workbook's column order

> 6113 | Waterford Graded J1 School District | 20.399999999999999 | 0 | 20.399999999999999 | 0 | 230621.99999999997 | 20.399999999999999 | 0 | 20.399999999999999

**Fact:** Row, in the workbook's column order

> 6083 | Waterford UHS School District | 0 | 7 | 7 | 0 | 96593 | 0 | 7 | 7

**Fact:** Row, in the workbook's column order

> 6300 | West Allis-West Milwaukee School District | 626.20000000000005 | 250 | 876.2 | 41029.739999999969 | 10569970.74 | 626.20000000000005 | 250 | 876.2

**Fact:** Row, in the workbook's column order

> 1The Milwaukee Parental Choice Program is fully funded by GPR.

**Fact:** Row, in the workbook's column order

> Total | 22260.100000000006 | 6237 | 28497.099999999991 | 542116.1 | 338256909.59999996 | 22260.100000000006 | 6406 | 28666.099999999991

### D7. Special Needs Scholarship aid deductions 2026-27

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56165/download?inline
- Accessed: 2026-12-28
- File: d-snsp27.txt

**Fact:** Row, in the workbook's column order

> 413 | Beloit School District | 17 | 16.600000000000001 | 0 | 0 | 0 | 0 | 17 | 16.600000000000001 | 0 | 0 | 0 | 0 | 273518.2

**Fact:** Row, in the workbook's column order

> 840 | Butternut School District | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0

**Fact:** Row, in the workbook's column order

> 2114 | Gibraltar Area School District | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0

**Fact:** Row, in the workbook's column order

> 3269 | Madison Metropolitan School District | 40 | 39.200000000000003 | 13 | 13 | 0 | 0 | 53 | 52.2 | 7 | 1 | 0 | 4573.3399999999992 | 797436.74

**Fact:** Row, in the workbook's column order

> 3619 | Milwaukee School District | 1133 | 1122.4999999999995 | 60 | 60 | 14 | 14 | 1207 | 1196.4999999999995 | 159 | 9 | 3 | 124893.75999999983 | 19503516.259999994

**Fact:** Row, in the workbook's column order

> 5439 | South Milwaukee School District | 6 | 5.6 | 0 | 0 | 0 | 0 | 6 | 5.6 | 1 | 0 | 0 | 802.45 | 93073.65

**Fact:** Row, in the workbook's column order

> 6113 | Waterford Graded J1 School District | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 16477

**Fact:** Row, in the workbook's column order

> 6083 | Waterford UHS School District | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0

**Fact:** Row, in the workbook's column order

> 6300 | West Allis-West Milwaukee School District | 48 | 48 | 4 | 4 | 1 | 1 | 53 | 53 | 5 | 1 | 0 | 3967.63 | 853882.63

**Fact:** Row, in the workbook's column order

> Totals | 3324 | 3265.2999999999975 | 473 | 473 | 62 | 62 | 3859 | 3800.2999999999975 | 243 | 16 | 4 | 190523.09999999995 | 60272247.200000018

### D8. New independent charter school deductions 2026-27

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56166/download?inline
- Accessed: 2026-12-28
- File: d-ics27.txt

**Fact:** Row, in the workbook's column order

> 413 | Beloit | 633.6 | 8108179.2000000002 | 46796.049999999967 | 8154975.25

**Fact:** Row, in the workbook's column order

> 840 | Butternut | 0 | 0 | 0 | 0

**Fact:** Row, in the workbook's column order

> 2114 | Gibraltar Area | 0 | 0 | 0 | 0

**Fact:** Row, in the workbook's column order

> 3269 | Madison Metropolitan | 456.2 | 5837991.3999999994 | 0 | 5837991.3999999994

**Fact:** Row, in the workbook's column order

> 3619 | Milwaukee | 38.800000000000004 | 496523.60000000003 | 0 | 496523.60000000003

**Fact:** Row, in the workbook's column order

> 5439 | South Milwaukee | 1 | 12797 | 0 | 12797

**Fact:** Row, in the workbook's column order

> 6113 | Waterford Graded J1 | 1 | 12797 | 0 | 12797

**Fact:** Row, in the workbook's column order

> 6083 | Waterford UHS | 5 | 63985 | 0 | 63985

**Fact:** Row, in the workbook's column order

> 6300 | West Allis-West Milwaukee | 25.8 | 330162.60000000003 | 0 | 330162.60000000003

**Fact:** Row, in the workbook's column order

> Totals | 3138.8 | 40167223.600000001 | 87984.819999999949 | 40255208.419999994

**Fact:** Row, in the workbook's column order

> Total FTE By District | Deduction By District | Total Summer School Deduction | Total Deduction By District  (with summer school)

### D9. Sparsity aid eligibility 2026-27 (October 2026)

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56542/download?inline
- Accessed: 2026-12-28
- File: d-sparsity27.txt

**Fact:** Row, in the workbook's column order

> 840 | Butternut | 127 | 233.34199520000001 | 0.54426550990595113 | 1 | 50800 | 127 | 0 | 0 | 0 | 1 | 50800 | 127 | 0 | 0 | 0 | 0 | 0 | 50800 | 50800 | 50800 | 48260 | 2540

**Fact:** Row, in the workbook's column order

> 2114 | Gibraltar Area | 507 | 138.95100400000001 | 3.6487681657917346 | 1 | 202800 | 507 | 0 | 0 | 0 | 1 | 202800 | 507 | 0 | 0 | 0 | 0 | 0 | 202800 | 202800 | 202800 | 192660 | 10140

**Fact:** Row, in the workbook's column order

> TOTALS/STATEWIDE AVE | 92011 | 30091.914297300002 | 162 | 27235200 | 68088 | 28 | 2392300 | 23922 | 190 | 29627400 | 92010 | 2198903 | 0 | 0 | 0 | 0 | 29627500 | 29627500 | 29627500 | 28146030 | 1481470

### D10. Referendum amounts by year and state totals, from the survey (November 16, 2026)

- Type: agency document (primary), Department of Public Instruction (DPI)
- URL: https://dpi.wi.gov/media/56656/download?inline
- Accessed: 2026-12-28
- File: d-referenda-by-year.txt

**Fact:** Beloit (413) recurring referendum amounts

> Beloit (413) recurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Beloit (413) nonrecurring referendum amounts

> Beloit (413) nonrecurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Milwaukee (3619) recurring referendum amounts

> Milwaukee (3619) recurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 57,000,000; 2021-22 20,000,000; 2022-23 7,000,000; 2023-24 3,000,000; 2024-25 140,000,000; 2025-26 51,000,000; 2026-27 47,000,000.

**Fact:** Milwaukee (3619) nonrecurring referendum amounts

> Milwaukee (3619) nonrecurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Madison Metropolitan (3269) recurring referendum amounts

> Madison Metropolitan (3269) recurring referendum amounts: 2018-19 8,000,000; 2019-20 8,000,000; 2020-21 6,000,000; 2021-22 8,000,000; 2022-23 9,000,000; 2023-24 10,000,000; 2024-25 30,000,000; 2025-26 30,000,000; 2026-27 20,000,000.

**Fact:** Madison Metropolitan (3269) nonrecurring referendum amounts

> Madison Metropolitan (3269) nonrecurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Gibraltar Area (2114) recurring referendum amounts

> Gibraltar Area (2114) recurring referendum amounts: 2018-19 0; 2019-20 1,400,000; 2020-21 1,400,000; 2021-22 1,400,000; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Gibraltar Area (2114) nonrecurring referendum amounts

> Gibraltar Area (2114) nonrecurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Butternut (840) recurring referendum amounts

> Butternut (840) recurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Butternut (840) nonrecurring referendum amounts

> Butternut (840) nonrecurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 500,000.

**Fact:** Waterford UHS (6083) recurring referendum amounts

> Waterford UHS (6083) recurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Waterford UHS (6083) nonrecurring referendum amounts

> Waterford UHS (6083) nonrecurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Waterford Graded (6113) recurring referendum amounts

> Waterford Graded (6113) recurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 0; 2026-27 0.

**Fact:** Waterford Graded (6113) nonrecurring referendum amounts

> Waterford Graded (6113) nonrecurring referendum amounts: 2018-19 0; 2019-20 0; 2020-21 0; 2021-22 0; 2022-23 0; 2023-24 0; 2024-25 0; 2025-26 3,000,000; 2026-27 3,000,000.

**Fact:** State total (Atlas sum of 421 districts), revenue limit with all exemptions

> State total (Atlas sum of 421 districts), revenue limit with all exemptions: 2024-25 10,562,833,906; 2025-26 11,019,365,665; 2026-27 11,391,564,462.

**Fact:** State total (Atlas sum of 421 districts), aid counted under the limit

> State total (Atlas sum of 421 districts), aid counted under the limit: 2024-25 5,646,237,763; 2025-26 5,704,953,474; 2026-27 5,707,668,242.

**Fact:** State total (Atlas sum of 421 districts), limited levies

> State total (Atlas sum of 421 districts), limited levies: 2024-25 4,906,707,279; 2025-26 5,298,768,130; 2026-27 5,619,245,496.

**Fact:** State total (Atlas sum of 421 districts), levies outside the limit

> State total (Atlas sum of 421 districts), levies outside the limit: 2024-25 1,195,329,229; 2025-26 1,279,326,092; 2026-27 1,270,548,829.

**Fact:** State total (Atlas sum of 421 districts), nonrecurring referendum amounts

> State total (Atlas sum of 421 districts), nonrecurring referendum amounts: 2024-25 402,336,002; 2025-26 486,073,500; 2026-27 544,893,500.

**Fact:** State total (Atlas sum of 421 districts), new recurring referendum amounts

> State total (Atlas sum of 421 districts), new recurring referendum amounts: 2024-25 238,040,000; 2025-26 129,770,000; 2026-27 83,730,000.

**Fact:** State total (Atlas sum of 421 districts), declining enrollment exemption

> State total (Atlas sum of 421 districts), declining enrollment exemption: 2024-25 91,545,700; 2025-26 121,484,710; 2026-27 190,176,858.

---

# Part E: extra passages for the page (main session, 2026-12-28)

### E1. Wis. Stat. s. 121.004(6) and s. 121.91(4)(a)2.

- Type: statute
- URL: https://docs.legis.wisconsin.gov/statutes/statutes/121.pdf
- Accessed: 2026-12-28
- File: a-stat121-joined.txt

**Fact:** Net cost: cost less other revenue, except property tax and general aid

> “net cost” of a fund means the gross cost of that fund minus all nonduplicative revenues and other financing sources of that fund except property taxes, general aid, and aid received under ss. 79.095 (4) and 79.096

**Fact:** Transfer of service raises the limit

> If a school board increases the services that it provides by adding responsibility for providing a service transferred to it from another governmental unit in the previous school year, the limit otherwise applicable under sub. (2m) in the current school year is increased by the cost of that service, as determined by the state superintendent.

### E2. Informational Paper 33, Charter Schools (LFB, January 2025)

- Type: agency document
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0033_charter_schools_informational_paper_33
- Accessed: 2026-12-28
- File: b-lfb33.txt

**Fact:** District charters are counted by the district

> School District Charters. For a charter school authorized by a school district, the contract between the school board and the person operating the char- ter school must specify the amount to be paid to the charter school during each school year of the con- tract. The contract costs are aidable under the equal- ization formula. Resident pupils enrolled in a charter school are counted by the school district for revenue limits and general aid purposes.

**Fact:** Legacy charter pupils are counted by no district

> Pupils in inde- pendent charter schools established by legacy au- thorizers are not counted by any school district for revenue limit and general aid purposes.

**Fact:** New authorizers: counted by district of residence, aid reduced, no backfill

> Pupils that attend a charter school authorized by any of the new authorizers who were given that authority under 2015 Act 55 or later (in 2023-24, the Director of the OEO, the Lac Courte Oreilles Ojibwe College, and the Waukesha County Executive) are counted by their district of residence for revenue limit and general aid purposes. DPI must reduce the district's general aid payment (and categorical aid, if necessary) in an amount equal to the total of the per pupil payments made for pupils residing in the district. Districts are not allowed to levy to backfill

### E3. Informational Paper 31, Private School Choice (LFB, January 2025)

- Type: agency document
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0031_private_school_choice_and_special_needs_scholarship_programs_informational_paper_31
- Accessed: 2026-12-28
- File: b-lfb31.txt

**Fact:** Start years of the three programs

> Pupils began attending private schools under the Mil- waukee program in 1990-91, the Racine program in 2011-12, and the statewide program in 2013-14.

**Fact:** 1995 Act 27 admitted sectarian schools

> The Milwaukee program expanded in 1995 Act 27, which allowed sectarian schools to participate in the program

**Fact:** 2013 Act 20 created the statewide program

> The private school choice program was further expanded under 2013 Act 20, which created a statewide private school choice program for pupils with a family income of less than 185% of the fed- eral poverty level who reside in a Wisconsin school district other than Milwaukee or Racine

### E4. 2025-26 State Support for School Districts (LFB, October 26, 2026), Table 1 and referendum debt

- Type: agency document
- URL: https://docs.legis.wisconsin.gov/misc/lfb/misc/189_2025_26_state_support_for_school_districts_10_26_26.pdf
- Accessed: 2026-12-28
- File: a-support26.txt

**Fact:** What is counted: Table 1 in millions

> State Funding: General School Aids $5,356.3 $5,581.2 $5,581.2 Categorical Aids 1,504.0 1,519.8 1,803.4 School Levy Tax Credit 1,195.0 1,275.0 1,275.0 First Dollar Credit 150.0 150.0 150.0 State Residential Schools 13.3 13.3 14.5 Total $8,218.6 $8,539.3 $8,824.1 Partial School Revenues $11,938.3 $12,548.8 $13,282.9 State Share 68.84% 68.05% 66.43%

**Fact:** Referendum-approved debt levy, 2025-26

> The statewide total levy for referenda-approved debt in 2025-26 was $1,050.7 million.

### E5. Recurring and nonrecurring exemption pages (DPI, undated)

- Type: agency document
- URL: https://dpi.wi.gov/sfs/limits/exemptions/nonrecurring
- Accessed: 2026-12-28
- File: a-dpi-limits_exemptions_nonrecurring.txt

**Fact:** Open enrollment line

> Line 10E. Prior Year Open Enrollment. §121.91(4)(p) Wis. Stats. The district's limit is increased by the amount of any aid reduction for the Open Enrollment program for which the district did not count the student.

### E7. Education options funding table (DPI, July 2026): open enrollment

- Type: agency document
- URL: https://dpi.wi.gov/media/55216/download?inline
- Accessed: 2026-12-28
- File: b-dpi-options2627.txt

**Fact:** Open enrollment payment, who pays and what is counted

> Public School Open Enrollment (OE) | $11,030 K-12 SwD: $14,882 or prior year actual costs up to $30,000 | Aid transfer equal to OE payment from resident school district | Yes | Yes | No In situation where an OE student begins attending the nonresident district after 3rd Friday in September and was not counted in the resident district’s membership, the resident district is entitled to a nonrecurring revenue limit exemption in the following fiscal year for the amount of the OE transfer the prior year. | One-year delay for state aids membership Three-year phase-in for revenue limits

### E8. Informational Paper 30, State Aid (LFB, January 2025): net cost and integration aid

- Type: agency document
- URL: https://docs.legis.wisconsin.gov/misc/lfb/informational_papers/january_2025/0030_state_aid_to_school_districts_informational_paper_30.pdf
- Accessed: 2026-12-28
- File: a-lfb30.txt

**Fact:** What is subtracted from cost

> The primary deductions are state categorical aid, federal aid, and local nonproperty

**Fact:** Integration aid is being phased out

> Under the integration aid program (commonly called Chapter 220 after the 1975 session law), the state provides funds as an incentive for districts to voluntarily improve racial balance within and between school districts. The program is being phased out under the provisions of 2015 Act 55 (the 2015-17 biennial budget act), with participation limited to pupils who were in the program in the 2015-16 school year.

### E6. Choice and scholarship deduction totals 2026-27 (DPI, October 2026)

- Type: agency document
- URL: https://dpi.wi.gov/media/56164/download?inline
- Accessed: 2026-12-28
- File: d-choice27.txt

**Fact:** Choice: Beloit row

> 413 | Beloit School District | 153.6 | 38 | 191.6

**Fact:** Choice: total row

> Total | 22260.100000000006 | 6237 | 28497.099999999991 | 542116.1 | 338256909.59999996 | 22260.100000000006 | 6406 | 28666.099999999991

## Part Z. Added 2026-12-30 (open questions)

### Z1. Wisconsin Elections Commission, canvass statements

- Type: state agency; a scan, read by OCR; no vote totals in the file
- Date: November 30, 2026
- URL: https://elections.wi.gov/sites/default/files/documents/November%203%202026%20General%20Election%20Canvass%20Statements_Signed.pdf (accessed 2026-12-30)
- File: z-wec-canvass.txt

**Fact:** The amendment was approved.

> "Partial veto" was approved by a majority of the electors voting thereon.
